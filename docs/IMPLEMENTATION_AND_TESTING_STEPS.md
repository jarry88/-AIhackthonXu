# 后续实现与测试步骤

> 知识库已导出至 `data/dify_export/`，Dify 与 n8n 已就绪。本文档梳理从知识库导入到 Demo 演示的完整路径。

---

## 一、当前完成状态

| 步骤 | 状态 | 说明 |
|------|------|------|
| 环境启动 | ✅ | Dify (http://localhost)、n8n (http://localhost:5678) |
| 数据转换 | ✅ | `scripts/export_knowledge_for_dify.py` 已运行 |
| 导出文件 | ✅ | `data/dify_export/*.md` 已生成 |
| 知识库 embedding | ✅ | 已导入 Dify，默认 top_k=3 |
| 规则配置 | ✅ | `config/escalation_matrix.json`、`config/routing_rules.json` |
| 架构图 | ✅ | `docs/assets/architecture.png` |
| **Dify Completion (generateInquiry)** | ✅ | 已测试，API 调用成功，知识库检索正常，可生成 synthetic inquiries |

### Dify Completion API 测试命令（generateInquiry）

```bash
curl -X POST "http://localhost/v1/completion-messages" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": {"query": "generate inquiries for Enrollment category"},
    "response_mode": "blocking",
    "user": "test-user-1"
  }'
```

- **Endpoint**：`/v1/completion-messages`（Completion 应用用此端点，Chatflow 用 `/chat-messages`）
- **Base URL**：`http://localhost/v1`（本地部署）

---

## 二、实现步骤（按顺序）

### Step 1：导入知识库到 Dify（约 15 分钟）

1. 访问 http://localhost 登录 Dify  
2. **知识库** → **创建知识库** → 命名如 `Student Service KB`  
3. **上传文件** → 从 `data/dify_export/` 选择：
   - **优先**：`kb_Enrollment_and_Admission.md`、`kb_Payments_and_Finance.md`、`kb_Academic_Administration.md`、`kb_Exams_and_Certification.md`、`kb_General_Support.md`
   - **可选**：`escalation_rules_and_edge_cases.md`、`sample_inquiries_qa.md`
4. 等待解析与 embedding 完成（视文件大小 2–10 分钟）  
5. 在知识库设置中可调整分段策略（如按段落、max_tokens 500）

### Step 2：创建 Dify Chatflow / Agent（约 30 分钟）

1. **应用** → **创建工作流** 或 **创建 Agent**  
2. 添加节点：
   - **开始**：接收变量 `query`
   - **知识库检索**：连接刚创建的知识库
   - **LLM**：根据检索结果生成回答 + 结构化输出  
3. **结构化输出**（关键）：在 LLM 系统 prompt 或输出 schema 中要求：

   ```
   以 JSON 格式返回：
   {
     "answer": "预解答内容",
     "category": "Enrollment | Finance | Academic Admin | Exams | General",
     "confidence": 0.0-1.0,
     "need_escalation": true|false,
     "reason": "升级原因（如有）"
   }
   ```

4. **发布** → 选择 **API** → 记录 API Key 与 Base URL

### Step 3：搭建 n8n 主工作流（约 45 分钟）

1. 访问 http://localhost:5678 登录 n8n  
2. 新建工作流，添加节点：

   | 节点 | 类型 | 配置要点 |
   |------|------|----------|
   | 入口 | Webhook | 方法 POST，Path 如 `/student-inquiry` |
   | 请求 Dify | HTTP Request | POST 到 Dify Chat API，Body 传 `query` |
   | 解析 | Code / Function | 解析 Dify 返回的 JSON |
   | 规则判断 | IF / Switch | 根据 `need_escalation`、`confidence` 分支 |
   | 自动回复 | Respond to Webhook | 返回 `answer`，不建单 |
   | 建单 | （模拟）Set / 写文件 | 记录工单字段 |
   | 升级 | （模拟）Set | 记录升级原因、路由目标 |

3. 规则逻辑参考 `prd/implementation_details_part1.md`：
   - `need_escalation = true` → 升级人工
   - `confidence < 0.7` → 建单或人工复核
   - 否则 → 高置信度预解答，不建单

4. 保存并**激活** Webhook

### Step 4：准备规则配置（已完成，约 15 分钟）

1. ✅ `config/escalation_matrix.json`、`config/routing_rules.json` 已创建  
2. 内容参考 `prd/implementation_details_part1.md` 2.8 节  
3. n8n 可通过 **Read File** 或环境变量读取，实现 config-driven  
4. **n8n 详细配置与演示形式**：见 `docs/N8N_CONFIG_AND_DEMO_GUIDE.md`

### Step 5：KPI 与演示包装（约 30 分钟）

1. 在 n8n 中增加：
   - **计数器**：auto_resolve_count、ticket_count、escalation_count
   - **存储**：Google Sheets / Airtable / 本地 JSON 文件
2. 固定 3 条 Demo 数据（来自 `data/scenarios/demo_flows.json`）  
3. 准备 fallback：低置信度或超时时返回「已转人工，请稍候」

---

## 三、测试步骤

### 3.1 单元级验证

| 测试项 | 输入 | 预期 | 验证方式 |
|--------|------|------|----------|
| 知识库检索 | "How do I download my tuition invoice?" | 召回 KB009 相关内容 | Dify 知识库「测试」功能 |
| Dify Chatflow | demo_flows DF001 的 message | 返回 answer + category=Payments & Finance | 在 Dify 调试运行 |
| n8n Webhook | 同上 message | 触发工作流，走「自动回复」分支 | n8n 执行历史 |

### 3.2 三条主流程端到端测试

| 流程 | 输入（来自 demo_flows.json） | 预期决策 | 预期路由 |
|------|-----------------------------|----------|----------|
| DF001 标准问题 | "How do I download my tuition invoice for this semester?" | auto_resolve | 不建单 |
| DF002 复杂问题 | "I need to add a course after deadline and my advisor has already approved by email." | create_ticket | academic_admin_priority_queue |
| DF003 敏感问题 | "My card was charged twice and I want this escalated immediately." | escalate_human | finance_escalation |

### 3.3 Edge Case 回归（可选）

使用 `data/scenarios/edge_cases.csv` 中 15 条样本，验证：
- 支付争议、身份敏感、合规类 → 必须升级
- 成绩复议、学籍变更 → 建单并路由

### 3.4 Demo 彩排检查清单

- [ ] 3 条主流程各跑通 2–3 次  
- [ ] 固定 demo 数据，避免临场 LLM 波动  
- [ ] 准备离线/低置信度时的兜底话术  
- [ ] KPI 看板或表格可展示（即使为静态数字）

---

## 四、时间估算（Hackathon 单日）

| 阶段 | 预估 | 累计 |
|------|------|------|
| Step 1 知识库导入 | 15 min | 15 min |
| Step 2 Dify Chatflow | 30 min | 45 min |
| Step 3 n8n 工作流 | 45 min | 1h 30min |
| Step 4 规则配置 | 15 min | 1h 45min |
| Step 5 KPI 与演示 | 30 min | 2h 15min |
| 测试与彩排 | 45 min | 3h |

---

## 五、快速命令参考

```bash
# 重新生成 Dify 导入文件
python3 scripts/export_knowledge_for_dify.py

# 启动环境
./scripts/start-env.sh

# 查看 Dify 容器
docker compose -f dify/docker/docker-compose.yaml ps

# 查看 n8n
docker ps | grep n8n
```

---

## 六、依赖文档

- `prd/hackathon_delivery_plan.md`：总体方案与交付清单  
- `prd/n8n_dify_mvp_implementation_guide.md`：n8n + Dify 详细实施  
- `prd/implementation_details_part1.md`：11 容器说明、五类需求与规则  
- `data/README.md`：数据结构与脚本说明  
- **`docs/DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md`**：Dify Workflow / Chatflow 与 n8n Flow 搭建步骤及命名规范  
