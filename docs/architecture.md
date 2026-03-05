# AI Student Service Automation — Architecture

# AI 学生服务自动化 — 架构图

---

## 1. 整体架构（Mermaid）

```mermaid
flowchart TB
    subgraph Input["输入层 / Input"]
        A[学生提问<br/>Student Inquiry]
    end

    subgraph Dify["Dify — AI 能力底座"]
        B[Chatbot / RAG]
        C[知识库检索<br/>Knowledge Retrieval]
        D[LLM 分类 + 预解答<br/>Classification + Pre-resolution]
        E[结构化输出<br/>category, confidence, need_escalation]
    end

    subgraph n8n["n8n — 编排引擎"]
        F[Webhook 接收]
        G[规则引擎<br/>Rule Engine]
        H{决策分支<br/>Decision}
    end

    subgraph Output["输出层 / Output"]
        I1[自动回复<br/>Auto-reply]
        I2[建单 + 路由<br/>Create Ticket + Route]
        I3[升级人工<br/>Escalate to Human]
        J[KPI 统计<br/>Metrics]
    end

    A --> F
    F --> B
    B --> C
    C --> D
    D --> E
    E --> G
    G --> H
    H -->|高置信度 + 可解答| I1
    H -->|需建单| I2
    H -->|敏感/争议| I3
    I1 --> J
    I2 --> J
    I3 --> J
```

---

## 2. 数据流详解 / Data Flow Detail

```mermaid
sequenceDiagram
    participant S as 学生 / Student
    participant n8n as n8n
    participant Dify as Dify
    participant KB as 知识库 / Knowledge Base
    participant Rules as 规则配置 / Rules

    S->>n8n: 1. 提交咨询 / Submit inquiry
    n8n->>Dify: 2. 调用 API / Call API
    Dify->>KB: 3. RAG 检索 / RAG retrieval
    KB-->>Dify: 4. 召回内容 / Retrieved content
    Dify-->>n8n: 5. answer + category + confidence + need_escalation
    n8n->>Rules: 6. 读取 escalation_matrix, routing_rules
    Rules-->>n8n: 7. 规则结果
    alt 标准问题
        n8n-->>S: 8a. 自动回复，不建单
    else 复杂问题
        n8n-->>S: 8b. 建单 + 路由到部门
    else 敏感问题
        n8n-->>S: 8c. 升级人工队列
    end
    n8n->>n8n: 9. 记录 KPI
```

---

## 3. 模块职责矩阵 / Module Responsibility Matrix

```mermaid
flowchart LR
    subgraph PRD["PRD 模块 / PRD Modules"]
        M1[ingest]
        M2[classify]
        M3[pre_resolve]
        M4[decide]
        M5[route]
        M6[metrics]
        M7[adapters]
    end

    subgraph Impl["实现组件 / Implementation"]
        D[Dify]
        N[n8n]
        C[Config]
    end

    M1 --> N
    M2 --> D
    M3 --> D
    M4 --> N
    M5 --> N
    M6 --> N
    M7 --> C
```

| PRD 模块 | 实现位置 | 说明 |
|----------|----------|------|
| ingest | n8n Webhook | 接收 inquiry |
| classify | Dify | 分类 + 置信度 |
| pre_resolve | Dify RAG | 知识库召回 + 预解答 |
| decide | n8n | 规则判断：自动回复 / 建单 / 升级 |
| route | n8n | 部门分配、优先级、SLA |
| metrics | n8n | KPI 记录与聚合 |
| adapters | JSON/YAML | Sandbox / Welcome / AskXu 配置切换 |

---

## 4. 架构图导出说明 / Diagram Export

- **Mermaid**：上述代码可在支持 Mermaid 的编辑器中渲染（如 VS Code 插件、GitHub、Notion）
- **PNG 导出**：使用 [Mermaid Live Editor](https://mermaid.live) 或 `mmdc` CLI 导出为 PNG/SVG
- **架构图文件**：`docs/assets/architecture.png` 为预渲染图，可直接用于 PPT、Slides 或静态文档
