# Dify Workflow / Chat 与 n8n Flow 搭建步骤

> 前置条件：Dify Completion（generateInquiry）已创建并测试通过。本文档梳理后续 Dify Workflow、Chatflow 以及 n8n Flow 的搭建步骤与命名规范。
>
> **已验证**：Workflow 与 Chatflow 已在本地部署并测试通过（见第五节实测记录）。

---

## 一、应用与 Flow 命名规范

### 1.1 命名对照表

| 类型 | 推荐命名（英文） | 别名/说明 |
|------|------------------|-----------|
| **Dify Completion** | `generateInquiry` | 已创建，用于生成 synthetic inquiries |
| **Dify Workflow** | `Student Inquiry Pre-Resolution Workflow` | 单次请求 → 结构化输出的工作流 |
| **Dify Chatflow** | `Student Service Chat` | 对话式预解答（可维护多轮，本场景单轮即可） |
| **n8n Workflow** | `Student Inquiry Automation` | 主自动化流：Webhook → Dify → 规则 → 响应 |
| **n8n Webhook Path** | `student-inquiry` | POST 路径 |
| **Dify Credential（n8n）** | `Dify API` | 在 n8n Credentials 中的名称 |

### 1.2 API 端点对照

| Dify 应用类型 | API Endpoint | 说明 |
|---------------|--------------|------|
| Completion | `/v1/completion-messages` | 单次文本生成，无对话 |
| Chatflow / Chat / Agent | `/v1/chat-messages` | 对话式，支持 conversation_id |
| Workflow（独立运行） | `/v1/workflows/run` | 工作流单次执行，无对话 |

### 1.3 本地 API Key 配置

已部署应用的 API Key 保存在 `config/dify_api_keys.json`（请勿提交至版本控制）：

| 应用 | API Key | Base URL | 用途 |
|------|---------|----------|------|
| **Student Inquiry Pre-Resolution Workflow** | `app-0EWdE8wbO8J7z53UJlr6fDSY` | `http://localhost/v1` | n8n 可选用 Workflow 模式 |
| **Student Service Chat** | `app-spQs6yT9KZmJU3tbGsMLzVBl` | `http://localhost/v1` | n8n 推荐，对接 `/chat-messages` |

---

## 二、Dify Workflow 搭建步骤

### 2.1 创建与命名

1. 登录 Dify：http://localhost  
2. **Studio** → **Create App** → **Create from Blank**  
3. 选择 **Workflow**  
4. 命名：`Student Inquiry Pre-Resolution Workflow`（或简称 `student-inquiry-workflow`）

### 2.2 节点配置

| 顺序 | 节点类型 | 命名 | 配置要点 |
|------|----------|------|----------|
| 1 | **Start** | start | 添加输入变量 `query`，类型 Paragraph，Required |
| 2 | **Knowledge Retrieval** | knowledge_retrieval | 选择知识库，Query 来自 `{{#start.query#}}` |
| 3 | **LLM** | llm | 开启 Structured Output，配置 schema（见 2.3） |
| 4 | **End** | end | 添加输出变量，引用 `llm.structured_output.*` |

### 2.3 LLM 节点：结构化输出配置

**重要**：必须在 LLM 节点中启用 **Structured Output**，才能让下游直接引用结构化字段。

1. 打开 LLM 节点 → 滚动到 **Output Variables** 区域  
2. 打开 **Structured** 开关  
3. 点击 **Configure** → 在 JSON Schema 中定义：

```json
{
  "type": "object",
  "properties": {
    "answer": { "type": "string" },
    "category": { "type": "string" },
    "confidence": { "type": "number" },
    "need_escalation": { "type": "boolean" },
    "reason": { "type": "string" }
  },
  "required": ["answer", "category", "confidence", "need_escalation"],
  "additionalProperties": false
}
```

> **注意**：部分模型可能将 `need_escalation` 输出为字符串 `"true"`/`"false"`，n8n 中需按字符串判断。

### 2.4 End 节点：输出变量映射

1. 选中 **End** 节点 → **输出变量** 区域点击 **+**  
2. 为每个变量设置：
   - **变量名**：如 `answer`、`category`、`structured_output`
   - **引用来源**：选择 `{llm节点}.structured_output.answer` 等

推荐映射：`result`、`text`、`structured_output`（完整对象），便于 n8n 灵活使用。

### 2.5 发布与 API

1. **Publish** → **API**  
2. 记录 **API Key**、**Base URL**  
3. 端点：`POST {Base URL}/workflows/run`  
4. Body 示例：`{"inputs": {"query": "How do I download my tuition invoice?"}, "response_mode": "blocking", "user": "user-1"}`

---

## 三、Dify Chatflow 搭建步骤（推荐，与 n8n 对接更简单）

### 3.1 创建与命名

1. **Studio** → **Create App** → **Create from Blank**  
2. 选择 **Chatflow**  
3. 命名：`Student Service Chat`（或 `student-service-chat`）

### 3.2 节点配置

| 顺序 | 节点类型 | 命名 | 配置要点 |
|------|----------|------|----------|
| 1 | **Start** | start | 系统自带 `sys.query`（用户输入） |
| 2 | **Knowledge Retrieval** | knowledge_retrieval | 选择知识库，Query 来自 `sys.query` |
| 3 | **LLM** | llm | 连接 knowledge_retrieval，使用 `{{#context#}}` 和 `{{#query#}}`，开启 Structured Output |
| 4 | **Answer** | answer | Chatflow 自带，输出 LLM 回复 |

### 3.3 LLM 节点配置

**Context**：从 knowledge_retrieval 拖入 `result`  
**System Prompt**：与 Workflow 相同，要求 JSON 格式  
**Structured Output**：同上 2.3，必须配置 schema

### 3.4 发布与 API

1. **Publish** → **API**  
2. 端点：`POST {Base URL}/chat-messages`  
3. Body 示例：

```json
{
  "inputs": {},
  "query": "How do I download my tuition invoice for this semester?",
  "response_mode": "blocking",
  "user": "demo-user-001"
}
```

> **实测注意**：`response_mode: "blocking"` 可能因 LLM 推理较慢而超时（>90s）。推荐 n8n 使用 `streaming` 并解析 SSE 流，或在 HTTP Request 节点设置较长超时（如 90 秒）。

---

## 四、n8n Flow 搭建步骤

### 4.1 创建与命名

1. 访问 n8n：http://localhost:5678  
2. **Workflows** → **Add workflow**  
3. 工作流名称：`Student Inquiry Automation`

### 4.2 节点顺序与命名

| 顺序 | 节点类型 | 节点名称 | 配置要点 |
|------|----------|----------|----------|
| 1 | **Webhook** | Webhook - student-inquiry | Path: `student-inquiry`，Method: POST |
| 2 | **HTTP Request** | HTTP Request - Dify Chat | URL: `http://localhost/v1/chat-messages`，Body 传 `query`，超时建议 90s |
| 3 | **Code** | Code - Parse Dify Output | 解析 Dify 返回，统一为 `answer`、`category`、`confidence`、`need_escalation`（见 4.5） |
| 4 | **IF** | IF - Need Escalation | 条件：`need_escalation === true` **或** `need_escalation === "true"`（见 4.6） |
| 5 | **IF** | IF - Low Confidence | 条件：`confidence < 0.7`（在 need_escalation 为 false 的分支） |
| 6 | **Set** | Set - Escalate | decision=escalate, route 等 |
| 7 | **Set** | Set - Create Ticket | decision=create_ticket |
| 8 | **Respond to Webhook** | Respond - Final | 返回 JSON 响应 |

### 4.3 创建 Dify Credential

1. **Settings** → **Credentials** → **Add Credential**  
2. 类型：**Header Auth**  
3. **Name**：`Dify API`  
4. **Header Name**：`Authorization`  
5. **Value**：`Bearer app-spQs6yT9KZmJU3tbGsMLzVBl`（Student Service Chat 的 API Key，见 `config/dify_api_keys.json`）

### 4.4 HTTP Request 节点配置

**URL**：`http://localhost/v1/chat-messages`  
**Method**：POST  
**Body**：

```json
{
  "inputs": {},
  "query": "={{ $json.body.query }}",
  "response_mode": "blocking",
  "user": "={{ $json.body.user || 'n8n-demo' }}"
}
```

**超时**：建议 90000 ms（90 秒），避免 Dify 推理较慢时超时。

> 若使用 **Workflow** 而非 Chatflow：URL 改为 `http://localhost/v1/workflows/run`，Body 为 `{"inputs": {"query": "={{ $json.body.query }}"}, "response_mode": "blocking", "user": "={{ $json.body.user || 'n8n-demo' }}"}`，API Key 改为 Workflow 的 Key。

### 4.5 Code 节点：解析 Dify 输出

**Chatflow** 返回的 `answer` 一般为 **JSON 字符串**，需解析：

```javascript
const items = $input.all();
const results = [];

for (const item of items) {
  // Chatflow blocking: answer 在 item.json.answer 或 data.outputs.answer
  // streaming 模式下需从最后一个 message 事件获取
  let raw = item.json.answer ?? item.json.data?.outputs?.answer ?? '{}';
  let parsed = {};
  try {
    parsed = typeof raw === 'string' ? JSON.parse(raw) : raw;
  } catch (e) {
    parsed = {
      answer: typeof raw === 'string' ? raw : '',
      category: 'General Support',
      confidence: 0.5,
      need_escalation: false,
      reason: ''
    };
  }
  // 兼容 need_escalation 为字符串 "true"/"false"
  const needEscalation = parsed.need_escalation === true || parsed.need_escalation === 'true';
  results.push({
    json: {
      ...item.json,
      answer: parsed.answer,
      category: parsed.category ?? 'General Support',
      confidence: Number(parsed.confidence) ?? 0.5,
      need_escalation: needEscalation,
      reason: parsed.reason ?? ''
    }
  });
}

return results;
```

**Workflow** 直接返回 `data.outputs.structured_output`，可简化为：

```javascript
const item = $input.first();
const out = item.json.data?.outputs?.structured_output ?? {};
const needEscalation = out.need_escalation === true || out.need_escalation === 'true';
return [{
  json: {
    ...item.json,
    answer: out.answer,
    category: out.category,
    confidence: Number(out.confidence) ?? 0.5,
    need_escalation: needEscalation,
    reason: out.reason ?? ''
  }
}];
```

### 4.6 IF 节点：need_escalation 判断

Dify 结构化输出中 `need_escalation` 可能为 **字符串** `"true"`/`"false"`，而非布尔值。

**IF - Need Escalation** 条件建议：

- 表达式：`{{ $json.need_escalation === true || $json.need_escalation === 'true' }}`
- 或：`{{ $json.need_escalation == true }}`（非严格等于，可兼容字符串）

**IF - Low Confidence**：`{{ $json.confidence < 0.7 }}`

### 4.7 分支逻辑与 Respond

| 分支 | decision | 响应内容 |
|------|----------|----------|
| need_escalation = true | escalate | 「已转人工，请稍候」+ route |
| confidence < 0.7 | create_ticket | 「已建单，1 工作日内处理」 |
| 其他 | auto_resolve | 直接返回 `answer` |

### 4.8 保存与激活

1. **Save**  
2. 右上角 **Active** 切换为 ON  
3. Webhook URL：`http://localhost:5678/webhook/student-inquiry`

---

## 五、实测记录（本地验证）

### 5.1 Workflow 测试

```bash
curl -s -X POST "http://localhost/v1/workflows/run" \
  -H "Authorization: Bearer app-0EWdE8wbO8J7z53UJlr6fDSY" \
  -H "Content-Type: application/json" \
  -d '{"inputs":{"query":"How do I download my tuition invoice?"},"response_mode":"blocking","user":"test-user-1"}'
```

**返回结构**（`data.outputs`）：

```json
{
  "result": "",
  "text": "...",
  "structured_output": {
    "answer": "To download your tuition invoice, log in to the student portal...",
    "category": "Payments & Finance",
    "confidence": 0.95,
    "need_escalation": "false",
    "reason": ""
  }
}
```

- 执行状态：`succeeded`  
- 耗时：约 1.2 秒

### 5.2 Chatflow 测试

```bash
curl -s -m 60 -X POST "http://localhost/v1/chat-messages" \
  -H "Authorization: Bearer app-spQs6yT9KZmJU3tbGsMLzVBl" \
  -H "Content-Type: application/json" \
  -d '{"inputs":{},"query":"What is 1+1?","response_mode":"streaming","user":"test-user-1"}'
```

- 执行状态：`succeeded`  
- streaming 模式下约 8 秒内有响应  
- blocking 模式可能超过 60s，需加长超时

**workflow_finished 事件中的 `outputs.answer`** 为 JSON 字符串，n8n 需用 Code 节点 `JSON.parse` 解析。

---

## 六、搭建顺序建议

```
1. Dify Completion (generateInquiry)     ✅ 已完成
2. Dify Workflow (Student Inquiry Pre-Resolution Workflow)  ✅ 已部署
   Dify Chatflow (Student Service Chat)  ✅ 已部署
3. n8n Flow (Student Inquiry Automation) ← 依赖步骤 2 的 API Key
```

---

## 七、测试命令

### 7.1 测试 Dify Workflow

```bash
curl -s -X POST "http://localhost/v1/workflows/run" \
  -H "Authorization: Bearer app-0EWdE8wbO8J7z53UJlr6fDSY" \
  -H "Content-Type: application/json" \
  -d '{"inputs":{"query":"How do I download my tuition invoice?"},"response_mode":"blocking","user":"test-user-1"}'
```

### 7.2 测试 Dify Chatflow

```bash
curl -s -m 90 -X POST "http://localhost/v1/chat-messages" \
  -H "Authorization: Bearer app-spQs6yT9KZmJU3tbGsMLzVBl" \
  -H "Content-Type: application/json" \
  -d '{"inputs":{},"query":"How do I download my tuition invoice?","response_mode":"blocking","user":"test-user-1"}'
```

> streaming 模式：将 `response_mode` 改为 `streaming`，响应为 SSE 流。

### 7.3 测试 n8n 端到端

```bash
curl -X POST http://localhost:5678/webhook/student-inquiry \
  -H "Content-Type: application/json" \
  -d '{"query":"How do I download my tuition invoice?","user":"demo-001"}'
```

---

## 八、三条 Demo 流程输入（DF001 / DF002 / DF003）

| Flow ID | message（直接用于测试） |
|---------|-------------------------|
| **DF001** | "How do I download my tuition invoice for this semester?" |
| **DF002** | "I need to add a course after deadline and my advisor has already approved by email." |
| **DF003** | "My card was charged twice and I want this escalated immediately." |

---

## 九、依赖文档索引

| 文档 | 用途 |
|------|------|
| `config/dify_api_keys.json` | 本地 Dify API Key 配置（可复制 `dify_api_keys.example.json` 填入） |
| `docs/IMPLEMENTATION_AND_TESTING_STEPS.md` | 整体实现与测试步骤 |
| `docs/N8N_CONFIG_AND_DEMO_GUIDE.md` | n8n 节点配置、Body、Code 示例、演示形式 |
| `config/routing_rules.json` | 分类与路由映射 |
| `data/scenarios/demo_flows.json` | 三条 Demo 输入与预期输出 |
