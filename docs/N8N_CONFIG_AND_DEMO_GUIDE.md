# n8n 配置与演示指南

# n8n Configuration & Demo Guide

> 基于当前本地状态：架构图已生成、知识库已 embedding（默认 top_k=3）、示例数据就绪。
> Based on current local state: architecture done, knowledge base embedded (default top_k=3), sample data ready.

---

## 一、本地现状梳理 / Local Status Summary

### 1.1 已完成 / Completed

| 项目 | 状态 | 说明 |
|------|------|------|
| **架构图** | ✅ | `docs/assets/architecture.png`、`docs/architecture.md` |
| **知识库** | ✅ | 已导入 Dify，embedding 完成（top_k=3 默认） |
| **示例数据** | ✅ | `data/dify_export/*.md`、`data/scenarios/demo_flows.json` |
| **规则配置** | ✅ | `config/escalation_matrix.json`、`config/routing_rules.json` |
| **环境** | ✅ | Dify (http://localhost)、n8n (http://localhost:5678) |

### 1.2 待配置 / To Configure

| 项目 | 说明 |
|------|------|
| **Dify Chatflow** | 需创建带结构化输出的工作流，并发布为 API |
| **n8n 主工作流** | 接 Webhook → 调 Dify → 规则分支 → 输出 |
| **Dify API 凭据** | 在 n8n Credentials 中保存 API Key |

---

## 二、n8n 配置步骤 / n8n Configuration Steps

### Step 1：获取 Dify API 信息

1. 登录 Dify：http://localhost  
2. 进入已创建的 **Chatflow/Agent** 应用  
3. **发布** → **API 访问** → 复制：
   - **API Key**：`app-xxxxxxxxxxxx`
   - **Base URL**：本地一般为 `http://localhost/v1`
4. 本地配置：API Key 保存在 `config/dify_api_keys.json`（参考 `dify_api_keys.example.json`），详见 `docs/DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md` 第一节

### Step 2：在 n8n 中创建 Credentials

1. 访问 n8n：http://localhost:5678  
2. **Settings** → **Credentials** → **Add Credential**  
3. 选择 **Header Auth**（或 **HTTP Header Auth**）  
4. 配置：
   - **Name**：`Dify API`
   - **Header Name**：`Authorization`
   - **Value**：`Bearer app-xxxxxxxxxxxx`（替换为你的 API Key）

### Step 3：新建 n8n 工作流

1. **Workflows** → **Add workflow** → 命名为 `Student Inquiry Automation`  
2. 按下列顺序添加节点：

---

### Step 4：节点详细配置

#### 4.1 Webhook（入口）

| 配置项 | 值 |
|--------|-----|
| **HTTP Method** | POST |
| **Path** | `student-inquiry` |
| **Response Mode** | 当最后一个节点完成时（Respond when workflow finishes） |

**生产 Webhook URL**（激活后可见）：
```
http://localhost:5678/webhook/student-inquiry
```
或（若使用 n8n 的 Test Webhook）：
```
http://localhost:5678/webhook-test/student-inquiry
```

**期望接收的 Body**：
```json
{
  "query": "How do I download my tuition invoice for this semester?",
  "user": "demo-user-001"
}
```

---

#### 4.2 HTTP Request（调用 Dify）

| 配置项 | 值 |
|--------|-----|
| **Method** | POST |
| **URL** | `http://localhost/v1/chat-messages`（或 Dify 提供的 Base URL + `/chat-messages`） |
| **Authentication** | 选择刚创建的 `Dify API` credential |
| **Body Content Type** | JSON |
| **Specify Body** | Using JSON |

**Body**（JSON）：
```json
{
  "inputs": {},
  "query": "={{ $json.body.query }}",
  "response_mode": "blocking",
  "user": "={{ $json.body.user || 'n8n-demo' }}"
}
```

> **重要**：`response_mode: "blocking"` 便于 n8n 直接拿到完整 `answer`。实测 blocking 可能较慢（>60s），建议 HTTP Request 超时设为 90 秒。

**Dify 返回示例**（blocking 模式）：
```json
{
  "event": "message",
  "answer": "You can download your tuition invoice from...",
  "metadata": {
    "usage": { ... }
  }
}
```

> 若 Dify 工作流输出为 **结构化 JSON**（含 `category`、`confidence`、`need_escalation`），需在 Dify 的 LLM 节点中配置相应输出 schema，并在 n8n 中解析 `answer` 字段（若为 JSON 字符串则用 Code 节点 `JSON.parse`）。

---

#### 4.3 Code 节点（解析 Dify 输出）

**Chatflow** 返回的 `answer` 一般为 JSON 字符串，需解析。且 `need_escalation` 可能为字符串 `"true"`/`"false"`：

```javascript
const items = $input.all();
const results = [];

for (const item of items) {
  const raw = item.json.answer ?? item.json.data?.outputs?.answer ?? '{}';
  let parsed = {};
  try {
    parsed = typeof raw === 'string' ? JSON.parse(raw) : raw;
  } catch (e) {
    parsed = { answer: typeof raw === 'string' ? raw : '', category: 'General Support', confidence: 0.5, need_escalation: false };
  }
  const needEscalation = parsed.need_escalation === true || parsed.need_escalation === 'true';
  results.push({
    json: {
      ...item.json,
      answer: parsed.answer,
      category: parsed.category ?? 'General Support',
      confidence: Number(parsed.confidence) ?? 0.5,
      need_escalation: needEscalation,
      reason: parsed.reason ?? '',
      query: item.json.body?.query ?? item.json.query
    }
  });
}

return results;
```

**Workflow** 若用 `/workflows/run`，直接返回 `data.outputs.structured_output`，可按 `docs/DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md` 第四节 4.5 的 Workflow 版 Code 处理。

---

#### 4.4 IF 节点（规则分支）

**第一个 IF**：是否升级？

| 配置 | 值 |
|------|-----|
| **Condition** | `{{ $json.need_escalation === true || $json.need_escalation === 'true' }}` |
| **True 分支** | 连接「升级人工」后续节点 |
| **False 分支** | 连接下一个 IF |

> **重要**：Dify 结构化输出中 `need_escalation` 可能为字符串 `"true"`/`"false"`，需同时判断布尔与字符串。

**第二个 IF**（在 False 分支）：置信度是否足够？

| 配置 | 值 |
|------|-----|
| **Condition** | `{{ $json.confidence }}` less than `0.7` |
| **True 分支** | 建单 + 人工复核 |
| **False 分支** | 自动回复，不建单 |

---

#### 4.5 分支后续节点

| 分支 | 建议节点 | 说明 |
|------|----------|------|
| **升级人工** | Set + Respond to Webhook | Set：`decision=escalate`, `route=finance_escalation`；Respond 返回「已转人工，请稍候」 |
| **低置信度** | Set + Respond | Set：`decision=create_ticket`；Respond 返回「已建单，人工将在 1 工作日内处理」 |
| **自动回复** | Respond to Webhook | 直接返回 `$json.answer` |

**Respond to Webhook 配置**：
- 选择 **Respond to Webhook** 节点（需与 Webhook 配对）
- **Respond With**：JSON
- **Response Body** 示例：
```json
{
  "decision": "{{ $json.decision || 'auto_resolve' }}",
  "answer": "{{ $json.answer }}",
  "category": "{{ $json.category }}",
  "ticket_created": false
}
```

---

#### 4.6 Switch 节点（路由，可选）

在「建单」分支中，根据 `category` 路由到不同队列：

| Rule | Condition | Output |
|------|-----------|--------|
| 1 | `category` = "Payments & Finance" | finance_queue |
| 2 | `category` = "Academic Administration" | academic_admin_priority_queue |
| 3 | 默认 | general_inquiries |

---

### Step 5：保存与激活

1. **Save** 工作流  
2. 切换右上角 **Active** 为 ON  
3. 复制 **Webhook URL**，用于 Postman / curl 测试  

---

### Step 6：本地测试

```bash
curl -X POST http://localhost:5678/webhook/student-inquiry \
  -H "Content-Type: application/json" \
  -d '{"query":"How do I download my tuition invoice for this semester?","user":"demo-001"}'
```

预期：返回 JSON，含 `answer`、`decision`、`category`。

---

## 三、演示时以何种形式展示 / Demo Presentation Format

### 3.1 推荐演示形式（ portal 优先）

| 形式 | 用途 | 操作 |
|------|------|------|
| **1. Streamlit Portal（推荐）** | 模拟学生服务入口，按 decision 展示结果与 KPI | 运行 `streamlit run app/portal.py`，打开 http://localhost:8501，使用预设按钮或输入问题 |
| **2. HTML Portal** | 轻量单页，风格类似 | 运行 `python app/server.py`，打开 http://localhost:8502 |
| **3. 双屏/分屏** | 左：portal；右：n8n 执行历史 | 左屏：Streamlit/HTML；右屏：n8n 工作流与执行详情 |

### 3.2 三条主流程演示顺序

| 顺序 | Flow | 输入 | 预期决策 | 讲解要点 |
|------|------|------|----------|----------|
| 1 | **DF001** | "How do I download my tuition invoice for this semester?" | auto_resolve | 标准 FAQ，高置信度，不建单，展示 deflection |
| 2 | **DF002** | "I need to add a course after deadline and my advisor has already approved by email." | create_ticket | 复杂、跨流程，建单并路由到 academic_admin_priority_queue |
| 3 | **DF003** | "My card was charged twice and I want this escalated immediately." | escalate_human | 支付争议命中升级规则，转 finance_escalation，可审计 |

### 3.3 演示话术模板（中英）

**开场**：
> 接下来演示三条主流程：标准问题、复杂问题、敏感问题，展示从提问到决策的完整闭环。  
> Next: three main flows — standard, complex, sensitive — showing the full loop from inquiry to decision.

**每条流程结束**：
> 可以看到系统自动分类、预解答/建单/升级，决策路径在 n8n 执行历史中可追溯。  
> You can see auto-classification, pre-resolution/ticket creation/escalation; the decision path is traceable in n8n execution history.

**结尾**：
> 最后展示 KPI：自动化率、升级率、平均响应时间。同一套引擎，切换配置即可适配 Welcome Center 与 AskXu。  
> Finally: KPI — automation rate, escalation rate, avg response time. Same engine, config switch for Welcome Center and AskXu.

### 3.4 展示内容清单

| 内容 | 展示方式 |
|------|----------|
| **架构图** | 投屏 `docs/assets/architecture.png` |
| **数据流** | n8n 工作流画布 + 执行历史（高亮每个节点输入输出） |
| **规则可解释** | 打开 `config/escalation_matrix.json`、`config/routing_rules.json`，说明阈值与路由 |
| **KPI** | 表格或简易看板：auto_resolve_count、ticket_count、escalation_count |

### 3.5 兜底方案（LLM 不稳定时）

- 提前用 Postman/curl 保存 3 条「预期响应」为示例  
- 若现场 Dify 超时：切换到「预置回复」模式（n8n 中可加 IF：若 Dify 无返回则走静态 fallback）  
- 准备话术：「系统在低置信度时会自动转人工，保证安全」

---

## 四、应用与 Flow 命名规范 / Naming Conventions

| 类型 | 推荐命名 |
|------|----------|
| Dify Chatflow | `Student Service Chat` |
| Dify Workflow | `Student Inquiry Pre-Resolution Workflow` |
| n8n Workflow | `Student Inquiry Automation` |
| n8n Webhook Path | `student-inquiry` |
| n8n Dify Credential | `Dify API` |

详见 `docs/DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md`。

---

## 五、文件索引 / File Index

| 文件 | 用途 |
|------|------|
| `config/escalation_matrix.json` | 升级阈值与规则 |
| `config/routing_rules.json` | 分类与路由映射 |
| `data/scenarios/demo_flows.json` | 三条 Demo 输入与预期 |
| `docs/pitch.md` | Pitch 演讲稿 |
| `docs/architecture.md` | 架构图 Mermaid + 说明 |
| `docs/IMPLEMENTATION_AND_TESTING_STEPS.md` | 实现与测试步骤 |
| `docs/DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md` | Dify Workflow/Chat 与 n8n Flow 搭建及命名 |

---

## 六、快速命令参考 / Quick Commands

```bash
# 启动环境
./scripts/start-env.sh

# 测试 n8n Webhook（替换为你的实际 URL）
curl -X POST http://localhost:5678/webhook/student-inquiry \
  -H "Content-Type: application/json" \
  -d '{"query":"How do I download my tuition invoice?","user":"demo-001"}'

# 查看 n8n 是否运行
docker ps | grep n8n
```
