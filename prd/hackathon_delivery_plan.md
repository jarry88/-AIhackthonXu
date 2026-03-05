# AI Native Hackathon 执行与交付方案（今日版）

## 0. 目标与策略

今天的目标不是做一个“功能很多但不稳”的系统，而是做一个**可演示、可解释、可迁移**的 AI 学生服务自动化原型。

建议采用三阶段推进：

1. 先完成 `Student_AI_Service_Automation_Sandbox`（能力底座）
2. 再映射到 `AI-Driven Ticket Automation System for the Welcome Center`（业务落地）
3. 最后对齐 `Ask Xu (jira) – All‑departments Implementation Brief & Slide Deck (xu)`（跨部门规模化叙事）

---

## 1. 三个场景的需求梳理（统一视角）

### 场景A：Student AI Service Automation Sandbox（先做）

**核心定位**：沙盒中验证“AI-first 自动化系统骨架”，不接触真实数据。  
**关键要求**：

- 150–300 条 synthetic inquiry（覆盖高频 + 边界）
- 结构化知识库（Q&A + 流程步骤）
- Chatbot 一级处理
- 智能工单层：分类、去重、路由、优先级
- 明确升级规则（法律/合同/支付争议/敏感个人问题等）

**成功指标**：

- 自动化率（目标可证明 80%+，基于合成数据）
- 分类与路由准确性（至少可解释）
- 升级逻辑清晰可审计
- 文档完整，可迁移到真实系统

### 场景B：Welcome Center Ticket Automation（第二步）

**核心定位**：把已验证能力装配到 Welcome Center 的业务流。  
**关键要求**：

- 分类引擎（category + urgency + complexity + escalation probability）
- 路由逻辑（部门分配、优先级、重复检测、不完整提交检测）
- 提单前预解答（降低可避免工单）
- KPI 监测（自动化率、响应时间、工单量下降、升级频次）

**成功指标**：

- 60–80% recurring inquiry 可自动分类/预解答/路由
- 工单噪音下降（重复与低价值工单减少）
- 业务方可读的指标看板

### 场景C：AskXu All-departments（第三步）

**核心定位**：跨部门 rollout 的实施框架与治理机制（JSM 导向）。  
**关键要求（抽象到今日可用）**：

- 统一入口（portal/email），统一服务目录
- 部门 Champion 机制 + RACI
- SLA 矩阵 + 升级路径
- 培训、UAT、试点退出标准、风险控制
- 隐私与合规（GDPR/DPO/retention）

**成功指标**：

- 可复制的部门上线模板（request types、SLA、queues、automation）
- 试点指标达标（如 SLA、误路由率、CSAT）
- 从“单场景 demo”升级为“平台化能力”

---

## 2. 任务重点（今天必须抓住）

1. **结构优先于模型炫技**：先把 taxonomy、字段、状态机、规则矩阵定义好。  
2. **升级规则必须可解释**：什么时候转人工，要明确、可展示、可复盘。  
3. **闭环必须跑通**：提问 -> 分类 -> 预解答 -> 建单/不建单 -> 路由/升级 -> KPI。  
4. **可迁移是亮点**：同一引擎切换配置即可适配 Welcome Center 与 AskXu 叙事。  
5. **演示要有量化价值**：展示“自动化率、响应速度、工单减少”的前后对比。

---

## 3. 今日时间切分（对齐 Hackathon 节奏）

> 可按实际时间微调，核心是“中午前完成底座，下午做业务映射和演示包装”。

### 10:20–11:00 需求冻结与架构定稿

- 明确 5 大类 inquiry taxonomy（Enrollment / Finance / Academic Admin / Exams / General）
- 定义统一数据模型与升级矩阵
- 确认 Demo 的 3 条主流程（标准问题、复杂问题、敏感问题）

### 11:00–12:00 数据与知识库准备

- 生成首批 120–150 条 synthetic inquiries（先够跑通）
- 建立 FAQ + process steps 知识库（每类至少 5 条高频）
- 标注字段：category、urgency、complexity、escalation trigger

### 12:00–13:00 自动化引擎 MVP

- 完成分类与置信度输出
- 完成预解答与 fallback
- 完成规则路由与升级决策

### 13:45–14:45 Welcome Center 适配

- 映射 Welcome Center 的 request types
- 加入重复检测 / 不完整提交检测
- 输出基础 KPI（自动化率、升级率、平均处理时长模拟值）

### 14:45–15:30 AskXu 规模化叙事包装

- 补齐跨部门配置视图（服务目录、SLA、角色）
- 准备 pilot 视角（2 部门、2–3 request types）可演示版本
- 补一页“从 hackathon 到 3 个月落地”的路线图

### 15:30–16:30 Demo 彩排 + 材料封版

- 完成 3 分钟 pitch 与 5–7 分钟系统 demo 脚本
- 固定 demo 数据，避免临场波动
- 检查“失败兜底”路径是否可演示

---

## 4. Demo 脚本模板（可直接照着讲）

### 4.1 3分钟 Pitch 模板

#### 第1分钟：问题与机会

- 当前学生服务问题：入口分散、重复问答多、响应不稳定
- 我们目标：把高频问题自动化，人工只处理例外

#### 第2分钟：方案与亮点

- 一套可配置的 AI 自动化引擎：分类 + 预解答 + 路由 + 升级
- 在 synthetic 数据中先验证，再迁移到 Welcome Center，最终支持 AskXu 跨部门 rollout
- 亮点：可解释升级矩阵 + KPI 闭环 + 场景可迁移

#### 第3分钟：结果与价值

- 自动化处理率（目标/当前）
- 平均响应时间改善（模拟）
- 工单量减少（预解答后）
- 未来 3 个月可落地计划（pilot -> 扩展）

### 4.2 5–7分钟系统 Demo 模板

#### 场景1：标准问题（应自动闭环）

1. 学生提交高频咨询（例：deadline/证书）
2. 系统自动分类 + 返回结构化答案
3. 不建单或自动关闭（展示 deflection）

#### 场景2：复杂问题（应建单并路由）

1. 学生提交带上下文的问题（例：跨部门学籍+支付）
2. 系统判定复杂度较高，生成工单
3. 自动分配部门与优先级，显示 SLA 计时

#### 场景3：敏感问题（应升级人工）

1. 输入支付争议/敏感个人事项
2. 系统命中升级规则，停止自动答复
3. 转人工队列并记录升级原因（可审计）

#### 结尾展示

- KPI 小看板：automation rate / escalation rate / avg response time / deflection count
- 一键切换“场景配置”（Sandbox -> Welcome Center -> AskXu）

---

## 5. 最小交付清单（MVP 必交）

### A. 业务与规则文档

- `taxonomy`（问题分类字典）
- `escalation_matrix`（升级条件矩阵）
- `routing_rules`（部门路由规则）
- `sla_policy`（优先级与时限）

### B. 数据与知识资产

- synthetic inquiries 数据集（>=150 条）
- 结构化知识库（每类高频问答 + 流程步骤）
- demo 用 edge-case 样本（至少 10 条）

### C. 可运行原型

- 分类 + 置信度输出
- 预解答层（含 fallback）
- 工单路由/优先级/升级逻辑
- 基础 KPI 统计模块

### D. 演示材料

- 3 分钟 pitch（问题-方案-结果）
- 5–7 分钟 demo 脚本
- 1 页架构图（输入、决策引擎、知识库、工单层、KPI）

---

## 6. 最合适的实现交付技术路径（推荐）

### 6.1 架构原则

- **Rule + LLM Hybrid**：规则保底、LLM 增强理解，保证稳定可控
- **Config-driven**：分类、升级、路由全配置化，便于三场景迁移
- **Observable**：每一步都记录决策与置信度，方便展示与复盘

### 6.2 建议技术栈（黑客松友好）

- **后端**：Python `FastAPI`（快速搭 API）
- **决策层（规则引擎）**：本地 JSON/YAML 规则表
- **决策层（LLM）**：分类与总结，可接任意 API（OpenAI/Claude 等）
- **数据层（MVP）**：`CSV/JSON + SQLite`
- **数据层（后续）**：向 JSM 迁移时对接 Jira API
- **前端（MVP）**：`Streamlit` 或轻量 Web（提交问题 + 显示处理路径）
- **指标层**：先做本地统计与简看板（表格/图）

### 6.3 模块拆分（便于并行）

1. `ingest`：接收 inquiry（文本+元信息）  
2. `classify`：输出 category/urgency/complexity/confidence  
3. `pre_resolve`：知识库召回 + 候选答案  
4. `decide`：自动回复 / 建单 / 升级  
5. `route`：部门与优先级分发  
6. `metrics`：记录与聚合 KPI  
7. `adapters`：场景配置（Sandbox/Welcome/AskXu）

### 6.4 为什么这条路径最优

- 对评委：可看到“今天就能跑”的闭环效果  
- 对业务：可看到“明天能试点”的迁移能力  
- 对后续 3 个月：可顺滑接入真实数据与 JSM 工单系统

---

## 7. 明日可延续（可选）

- 接入真实匿名历史工单做离线回放验证
- 增加多语言支持（中英德）
- 建立 prompt/version 管理与 A/B 测试
- 对接 Jira Service Management API 做真实流转

---

## 8. 一句话执行建议

今天先把“自动化决策闭环 + 可解释升级 + KPI 量化”做到稳定可演示，再用配置切换证明三场景复用能力，这会同时满足**可交付性**和**亮点竞争力**。
