# n8n + Dify 最小可交付实施方案

> 基于 PRD `hackathon_delivery_plan.md`，结合 n8n Docker + Dify 实现 Student AI Service Automation 最小可交付原型

---

## 一、整体架构定位

### 1.1 技术角色划分

| 组件 | 职责 | 对应 PRD 模块 |
|------|------|---------------|
| **Dify** | AI 能力底座：Chatbot、RAG 知识库、分类/总结、预解答 | classify、pre_resolve |
| **n8n** | 编排引擎：规则路由、升级决策、工单分发、KPI 统计 | decide、route、metrics |
| **共享存储** | SQLite/PostgreSQL（n8n 自带）或 JSON 文件 | metrics、ingest |

### 1.2 数据流闭环

```
学生提问 → Dify Chatbot/RAG（预解答+分类）
         → n8n 接收（HTTP Webhook）
         → 规则引擎（置信度/升级判断）
         → 决策：自动回复 / 建单 / 升级人工
         → 路由到部门 & 优先级
         → KPI 记录 & 看板
```

---

## 二、实现步骤（按 Hackathon 时间线）

### 阶段 0：环境准备（10:20 前）

#### Step 0.1：Docker 环境检查

```bash
docker --version
docker compose version
# 需满足：Docker 19.03+，Compose 1.28+
# macOS：Docker Desktop 建议 2 核 CPU + 8GB 内存
```

#### Step 0.2：启动 Dify

```bash
git clone --branch "$(curl -s https://api.github.com/repos/langgenius/dify/releases/latest | jq -r .tag_name)" \
  https://github.com/langgenius/dify.git
cd dify/docker
cp .env.example .env
docker compose up -d
# 访问 http://localhost/install 初始化管理员
# 访问 http://localhost 登录
```

**注意要点：**
- Dify 默认占用 80/443 端口，与本地冲突时可改 `.env` 中 `NGINX_HTTP_PORT`
- 首次启动约需 2–3 分钟，`docker compose ps` 确认 11 个容器均为 Up

#### Step 0.3：启动 n8n

```bash
docker volume create n8n_data
docker run -d --name n8n -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  docker.n8n.io/n8nio/n8n
# 访问 http://localhost:5678
```

**注意要点：**
- 务必挂载 `n8n_data`，否则重启后工作流丢失
- 若需持久化数据库：可用 `docker-compose` 搭配 PostgreSQL（见 n8n 官方文档）

---

### 阶段 1：需求冻结与架构定稿（10:20–11:00）

#### Step 1.1：定义 5 大类 taxonomy

| 类别 | 英文 | 示例 inquiry |
|------|------|-------------|
| 入学注册 | Enrollment | 截止日期、材料提交 |
| 财务 | Finance | 学费、退款、奖学金 |
| 学务管理 | Academic Admin | 选课、成绩、证书 |
| 考试 | Exams | 预约、补考、成绩复议 |
| 通用 | General | 其他 |

#### Step 1.2：定义升级矩阵（escalation_matrix）

| 条件 | 动作 |
|------|------|
| 支付争议 / 合同条款 | 升级人工 |
| 敏感个人数据 / 隐私 | 升级人工 |
| 置信度 < 阈值（如 0.7） | 升级人工 |
| 多部门交叉问题 | 建单 + 路由 |
| 标准高频问题 + 高置信度 | 自动回复，不建单 |

#### Step 1.3：确认 Demo 3 条主流程

1. **标准问题**：如 “证书什么时候可以领取？” → 自动回复 + 不建单  
2. **复杂问题**：如 “我转学后学费怎么退？” → 建单 + 路由到 Finance + Academic  
3. **敏感问题**：如 “我和室友有合同纠纷” → 命中升级规则 → 转人工队列  

---

### 阶段 2：数据与知识库准备（11:00–12:00）

#### Step 2.1：在 Dify 中建立知识库

1. 进入 Dify → **知识库** → 创建知识库  
2. 上传/导入：
   - FAQ 文档（每类至少 5 条）
   - 流程步骤说明（如 “证书领取流程”）
3. 分段策略：按段落或按长度，便于 RAG 召回

**注意要点：**
- 文档格式：Markdown / TXT 优先，便于结构化
- 每类（Enrollment/Finance/Academic/Exams/General）至少 5 条高频问答

#### Step 2.2：生成 synthetic inquiries（150–300 条）

- 可使用 Dify 内置的 LLM 或外部脚本生成
- 字段：`category`、`urgency`、`complexity`、`escalation_trigger`
- 保存为 JSON/CSV，供后续 n8n 回放或演示

---

### 阶段 3：Dify 应用搭建（11:30–12:30）

#### Step 3.1：创建 Chatflow / Agent

1. 新建 **工作流** 或 **Agent** 应用  
2. 添加节点：
   - **开始**：接收 `query`
   - **知识库检索**：连接已建知识库
   - **LLM**：生成回答 + 结构化输出（category、confidence、need_escalation）

#### Step 3.2：结构化输出（关键）

在 LLM 节点中要求输出 JSON，例如：

```json
{
  "answer": "预解答内容",
  "category": "Enrollment|Finance|Academic Admin|Exams|General",
  "confidence": 0.0-1.0,
  "need_escalation": true|false,
  "reason": "升级原因（如有）"
}
```

**注意要点：**
- 使用 LLM 的 **结构化输出** 或明确 prompt 要求 JSON 格式
- 便于 n8n 后续解析并做规则判断

#### Step 3.3：发布为 API

- 在应用 **发布** 中选择 **API** 模式
- 获取 **API Key** 和 **Base URL**（如 `https://api.dify.ai/v1`）
- 记录 Chat/Completion 的 endpoint（如 `/chat-messages`）

---

### 阶段 4：n8n 工作流搭建（12:00–13:00）

#### Step 4.1：主工作流设计

```
[Webhook 触发]
    ↓
[HTTP Request → Dify API]（发送 query，获取 answer + category + confidence）
    ↓
[条件分支]
    ├─ need_escalation = true → 升级人工分支
    ├─ confidence < 0.7 → 低置信度 → 建单 + 人工复核
    └─ 其他 → 高置信度
        ├─ 可预解答 → 直接返回 answer，不建单
        └─ 需建单 → 路由到部门
```

#### Step 4.2：n8n 节点配置要点

| 节点 | 配置要点 |
|------|----------|
| **Webhook** | 生产环境需 HTTPS；本地可 `http://localhost:5678/webhook/xxx` |
| **HTTP Request** | `POST` Dify API，Body 为 `{"inputs":{"query":"{{ $json.body.query }}"}, "query":"{{ $json.body.query }}", ...}` |
| **IF / Switch** | 解析 Dify 返回的 `need_escalation`、`confidence` |
| **Set** | 组装工单字段：category、urgency、department、priority |
| **Google Sheets / Airtable** | 可选：记录工单或 KPI |

#### Step 4.3：规则路由（routing_rules）

在 n8n 中用 **Switch** 或 **IF** 实现：

- `category = Finance` → 路由到 Finance 队列  
- `category = Academic Admin` → 路由到 Academic 队列  
- 多部门 → 主部门 + 抄送  
- 根据 `urgency` 设定 priority（P0/P1/P2）  

#### Step 4.4：Dify ↔ n8n 对接

- **方式 1**：n8n Webhook 作为入口，n8n 调用 Dify API  
- **方式 2**：Dify 工作流末尾加 **HTTP Request** 节点，回调 n8n Webhook  

推荐 **方式 1**：n8n 为统一入口，便于集中做路由和 KPI。

---

### 阶段 5：KPI 与演示包装（13:45–15:30）

#### Step 5.1：基础 KPI 统计

在 n8n 中增加：
- **计数器**：自动化回复数、建单数、升级数
- **存储**：用 **Redis** 或 **JSON 文件** 持久化（n8n 可写文件或调用简单 API）
- 输出到 **Google Sheets** 或 **Airtable** 做简单看板

#### Step 5.2：可配置场景切换（adapters）

- 用 n8n 的 **环境变量** 或 **全局变量** 区分：Sandbox / Welcome Center / AskXu
- 不同配置对应不同 `routing_rules`、`sla_policy` 的切换

#### Step 5.3：Demo 脚本与失败兜底

- 固定 3 条 demo 数据，避免现场 LLM 波动
- 准备「低置信度 / 超时」时的 fallback 回复
- 确保「升级人工」路径可演示并可解释

---

## 三、关键技术要点

### 3.1 Rule + LLM Hybrid

| 层级 | 实现位置 | 说明 |
|------|----------|------|
| 规则保底 | n8n IF/Switch | 置信度阈值、关键词（支付/合同/隐私）→ 强制升级 |
| LLM 增强 | Dify | 分类、总结、预解答、复杂语义理解 |

### 3.2 Config-driven

- taxonomy、escalation_matrix、routing_rules 建议放在 JSON/YAML 中
- n8n 可通过 **Read/Write File** 或 **Code** 节点读取配置
- 切换场景时只改配置，不改工作流结构

### 3.3 Observable

- Dify 与 n8n 均可查看执行历史
- 建议在 n8n 中增加 **日志** 节点，记录：`query` → `classification` → `decision` → `route`
- 便于演示「可解释升级」和复盘

### 3.4 网络与密钥安全

- Dify API Key 存在 n8n **Credentials** 中，不要写进代码
- 本地开发：Dify 和 n8n 可用 `localhost`；生产需配置域名和 HTTPS
- 若 Dify 与 n8n 同机部署，可用 Docker 网络 `host.docker.internal` 或服务名互访

---

## 四、最小交付清单（对照 PRD Section 5）

| 类别 | 交付物 | 实现方式 |
|------|--------|----------|
| **A. 业务规则** | taxonomy、escalation_matrix、routing_rules、sla_policy | JSON/YAML 文件 + n8n 配置 |
| **B. 数据** | synthetic inquiries ≥150 条、知识库、edge-case 样本 | Dify 知识库 + JSON/CSV |
| **C. 可运行原型** | 分类、预解答、路由、升级、KPI | Dify + n8n 工作流 |
| **D. 演示材料** | Pitch、Demo 脚本、架构图 | 文档 + 固定 demo 数据 |

---

## 五、常见问题与注意事项

### 5.1 Docker 资源

- Dify：建议 4GB+ 内存、2 核+
- n8n：轻量，1GB 即可
- 若机器紧张，可先只跑 Dify，n8n 用 `npx n8n` 本地跑

### 5.2 Dify 与 n8n 的 API 调用

- Dify Chat：`POST /v1/chat-messages`，Body 含 `inputs`、`query`、`response_mode`
- 返回为 streaming 时，n8n 需处理 SSE 或使用 blocking 模式简化解析

### 5.3 时间紧张时的裁剪

1. **必须做**：Dify 知识库 + 简单 Chatflow、n8n 主流程（收 query → 调 Dify → 规则分支 → 输出）
2. **可简化**：KPI 用静态数字或手动计算；routing 只做 2–3 个部门
3. **可延后**：多场景配置切换、完整 synthetic 数据回放

### 5.4 演示稳定性

- 提前跑通 3 条主流程 3–5 次
- 若 LLM 不稳定，可准备「预置回复」fallback
- 准备离线/断网时的备用话术

---

## 六、一键启动脚本示例（可选）

可创建 `docker-compose.yml` 统一启动 Dify + n8n：

```yaml
# 简化示例：仅 n8n，Dify 需单独 clone 启动
services:
  n8n:
    image: docker.n8n.io/n8nio/n8n
    ports:
      - "5678:5678"
    volumes:
      - n8n_data:/home/node/.n8n
    environment:
      - N8N_HOST=localhost
      - N8N_PORT=5678

volumes:
  n8n_data:
```

---

## 七、总结：一句话执行顺序

1. **先** 起 Dify + n8n 容器  
2. **再** 建 Dify 知识库 + Chatflow（含结构化输出）  
3. **然后** 在 n8n 中接 Webhook → 调 Dify API → 规则分支 → 路由/升级  
4. **最后** 补 KPI 记录、固定 demo 数据、跑通 3 条主流程  

按此顺序，可在 Hackathon 时间内完成「可演示、可解释、可迁移」的最小可交付原型。
