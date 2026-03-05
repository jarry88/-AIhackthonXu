# 中间实现文档（一）：前置说明

> 补充 n8n + Dify MVP 实施过程中的两个基础问题说明

---

## 一、为什么 Dify 是 11 个容器？

Dify 采用**微服务架构**，将不同职责拆分为独立容器，便于扩展、故障隔离和资源管理。默认 `docker compose up -d` 会启动 **11 个容器**，分为两类：

### 1.1 依赖组件（6 个）

| 容器名 | 镜像 | 职责 | 与项目的关联 |
|--------|------|------|--------------|
| **db_postgres** | postgres:15-alpine | 关系型数据库，存储应用元数据、用户、工作流配置等 | 所有配置与状态持久化 |
| **redis** | redis:6-alpine | 缓存、Celery 任务队列、会话状态 | 异步任务、实时对话状态 |
| **weaviate** | semitechnologies/weaviate | 向量数据库，存储知识库文档的 embedding | **RAG 知识库检索核心** |
| **nginx** | nginx:latest | 反向代理，统一入口 80/443 | 对外暴露 Web 与 API |
| **ssrf_proxy** | ubuntu/squid | SSRF 防护代理，限制 LLM/插件可访问的外部 URL | 安全隔离 |
| **sandbox** | langgenius/dify-sandbox | 代码执行沙箱，安全运行自定义 Python 代码节点 | 工作流中的代码节点 |

### 1.2 核心服务（5 个）

| 容器名 | 镜像 | 职责 | 与项目的关联 |
|--------|------|------|--------------|
| **api** | langgenius/dify-api | 主 API 服务，处理 HTTP 请求、对话、工作流编排 | **对外提供 Chat/Completion API** |
| **worker** | langgenius/dify-api | 异步 Worker，执行耗时任务（文档解析、批量推理等） | 知识库导入、长时任务 |
| **worker_beat** | langgenius/dify-api | 定时任务调度（Celery Beat） | 定时任务、周期性逻辑 |
| **web** | langgenius/dify-web | 前端界面（Next.js） | 管理控制台、Chatbot 嵌入页 |
| **plugin_daemon** | langgenius/dify-plugin-daemon | 插件守护进程，管理第三方插件生命周期 | 插件扩展能力 |

### 1.3 数据流简述

```
用户请求 → nginx → api (或 web)
                ↓
         redis (队列/缓存)
                ↓
         worker / worker_beat (异步/定时)
                ↓
         db_postgres (元数据) + weaviate (向量检索)
                ↓
         sandbox (若执行代码) / ssrf_proxy (若调用外部 API)
```

### 1.4 对 Hackathon 的实用理解

- **不可省略**：api、web、db_postgres、redis、weaviate、nginx —— 缺一不可才能跑通 RAG + Chat
- **可简化场景**：若不做代码节点，sandbox 主要起隔离作用；ssrf_proxy 在生产更重要，本地可视为透明
- **资源占用**：11 个容器合计约 4GB+ 内存，是 Dify 功能完整性的必然代价

---

## 二、五类需求与规则（taxonomy + escalation + routing）

基于 PRD 的 5 大类 inquiry taxonomy，定义每类的**需求边界**、**升级规则**和**路由规则**，供 Dify 分类输出与 n8n 规则引擎使用。

---

### 2.1 统一字段定义

| 字段 | 类型 | 说明 |
|------|------|------|
| category | 枚举 | 五类之一 |
| urgency | 枚举 | low / medium / high |
| complexity | 枚举 | simple / moderate / complex |
| escalation_trigger | 布尔/枚举 | 是否命中升级条件，及原因 |
| confidence | 0–1 | 分类/预解答置信度 |

---

### 2.2 Enrollment（入学注册）

**需求边界**：入学申请、材料提交、截止日期、录取状态、转学相关流程、入学资格咨询。

**典型 inquiry 示例**：
- 申请截止日期是什么时候？
- 我还没收到录取通知，怎么查询？
- 转学需要提交哪些材料？
- 如何补交缺失的入学材料？

**升级规则**：
| 触发条件 | 动作 |
|----------|------|
| 涉及法律争议（如录取被拒申诉） | 升级人工 |
| 涉及个人敏感信息（身份、医疗证明） | 升级人工 |
| 跨部门（如入学+财务） | 建单 + 多部门路由 |
| 标准流程咨询 + 高置信度 | 预解答，不建单 |

**路由规则**：
- 主部门：Admissions / Enrollment Office  
- 优先级：urgency 高 → P1，否则 P2  

---

### 2.3 Finance（财务）

**需求边界**：学费、退款、奖学金、助学金、缴费方式、账单查询、财务证明。

**典型 inquiry 示例**：
- 学费如何缴纳？支持哪些支付方式？
- 申请退款需要多久？
- 奖学金申请截止日期？
- 如何开具在读证明用于银行？

**升级规则**：
| 触发条件 | 动作 |
|----------|------|
| 支付争议、退款纠纷 | **强制升级人工** |
| 涉及合同条款解释 | 升级人工 |
| 大额/异常交易 | 升级人工 |
| 常规查询 + 高置信度 | 预解答，不建单 |

**路由规则**：
- 主部门：Finance / Student Accounts  
- 优先级：支付争议 → P0，退款/大额 → P1，一般咨询 → P2  

---

### 2.4 Academic Admin（学务管理）

**需求边界**：选课、退课、成绩、GPA、证书/文凭领取、学籍变动、学分认定、课程安排。

**典型 inquiry 示例**：
- 成绩单如何申请？
- 证书什么时候可以领取？
- 我想退选一门课，流程是什么？
- 学分如何转到新专业？

**升级规则**：
| 触发条件 | 动作 |
|----------|------|
| 成绩复议、学术申诉 | 升级人工 |
| 涉及学位授予、学历认证 | 建单（通常需人工复核） |
| 跨专业/跨院系学籍变动 | 建单 + 多部门 |
| 标准流程（如证书领取时间） | 预解答，不建单 |

**路由规则**：
- 主部门：Academic Affairs / Registrar  
- 优先级：学术申诉 → P0，学籍/学位 → P1，一般流程 → P2  

---

### 2.5 Exams（考试）

**需求边界**：考试预约、补考、缓考、成绩复议、考试规则、考场安排。

**典型 inquiry 示例**：
- 补考如何申请？
- 考试日期和考场在哪里查？
- 因病缓考需要什么材料？
- 对成绩有异议如何申诉？

**升级规则**：
| 触发条件 | 动作 |
|----------|------|
| 成绩复议、作弊争议 | 升级人工 |
| 涉及医疗/隐私的缓考材料 | 升级人工 |
| 常规预约/规则查询 | 预解答，不建单 |
| 缓考/补考流程 + 材料清单 | 预解答或建单（视复杂度） |

**路由规则**：
- 主部门：Examinations Office / Academic Affairs  
- 优先级：申诉/争议 → P0，缓考/补考 → P1，一般咨询 → P2  

---

### 2.6 General（通用）

**需求边界**：不明确归属上述四类的咨询，如校园设施、IT 支持、宿舍、图书馆、一般政策。

**典型 inquiry 示例**：
- 图书馆开放时间？
- 如何重置密码？
- 宿舍申请流程？
- 校园地图在哪里看？

**升级规则**：
| 触发条件 | 动作 |
|----------|------|
| 涉及人身安全、紧急事件 | 升级人工 + P0 |
| 无法明确分类（低置信度） | 建单 + 人工分类 |
| 标准 FAQ（开放时间、地图等） | 预解答，不建单 |

**路由规则**：
- 主部门：按子类型（IT → Helpdesk，宿舍 → Housing，图书馆 → Library）  
- 缺省：Welcome Center / General Inquiries  

---

## 2.7 跨类别升级关键词（规则引擎用）

在 n8n 规则层可做**关键词预筛**，以下词出现时优先触发升级逻辑，再结合 LLM 的 need_escalation 做最终判断：

| 类别 | 升级关键词（示例） |
|------|--------------------|
| 通用 | 争议、纠纷、投诉、安全、紧急、合同、法律 |
| 财务 | 退款、争议、错误扣款、纠纷、大额、异常 |
| 学术/考试 | 申诉、复议、作弊、争议、投诉 |
| 入学 | 申诉、拒录、争议、法律 |

---

## 2.8 配置化结构建议（JSON 示例）

便于 n8n 与 Dify 共用同一份配置：

```json
{
  "taxonomy": ["Enrollment", "Finance", "Academic Admin", "Exams", "General"],
  "escalation_keywords": ["争议", "纠纷", "申诉", "投诉", "合同", "法律", "退款", "隐私"],
  "routing": {
    "Enrollment": {"department": "Admissions", "default_priority": "P2"},
    "Finance": {"department": "Finance", "default_priority": "P2"},
    "Academic Admin": {"department": "Academic Affairs", "default_priority": "P2"},
    "Exams": {"department": "Examinations Office", "default_priority": "P2"},
    "General": {"department": "Welcome Center", "default_priority": "P2"}
  }
}
```

---

以上两部分作为后续「数据与知识库准备」「Dify 应用搭建」「n8n 工作流搭建」的前置输入，确保分类、升级、路由规则在实现前已明确。
