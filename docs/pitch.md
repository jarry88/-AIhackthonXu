# AI Student Service Automation — Pitch 演讲稿

# AI 学生服务自动化 — 演讲稿

---

## 3 分钟 Pitch 模板 / 3-Minute Pitch Template

### 第 1 分钟：问题与机会 / Minute 1: Problem & Opportunity


| 中文                 | English                                                        |
| ------------------ | -------------------------------------------------------------- |
| **当前学生服务痛点**       | **Current student service pain points**                        |
| 入口分散：学生不知道去哪里问     | Dispersed entry points — students don't know where to ask      |
| 重复问答多：同样问题被反复解答    | Repetitive inquiries — same questions answered again and again |
| 响应不稳定：人工忙时等待长，闲时浪费 | Inconsistent response — long waits when busy, idle when not    |
| **我们的目标**          | **Our goal**                                                   |
| 把高频问题自动化，人工只处理例外   | Automate recurring inquiries; humans handle exceptions only    |


---

### 第 2 分钟：方案与亮点 / Minute 2: Solution & Highlights


| 中文                                     | English                                                                         |
| -------------------------------------- | ------------------------------------------------------------------------------- |
| **方案概述**                               | **Solution overview**                                                           |
| 一套可配置的 AI 自动化引擎                        | A configurable AI automation engine                                             |
| 分类 + 预解答 + 路由 + 升级，全链路打通               | Classification + pre-resolution + routing + escalation — end-to-end             |
| **落地路径**                               | ** rollout path**                                                               |
| 先在 synthetic 数据中验证，再迁移到 Welcome Center | Validate on synthetic data first, then migrate to Welcome Center                |
| 最终支持 AskXu 跨部门规模化                      | Scale across departments via AskXu                                              |
| **三大亮点**                               | **Three highlights**                                                            |
| ① 可解释升级矩阵：什么时候转人工，一目了然                 | ① Explainable escalation matrix — clear human-handoff rules                     |
| ② KPI 闭环：自动化率、响应时间、工单减少可量化             | ② KPI closed-loop — automation rate, response time, ticket reduction measurable |
| ③ 场景可迁移：同一引擎，切换配置，适配三场景                | ③ Config-driven migration — one engine, config switch, three scenarios          |


---

### 第 3 分钟：结果与价值 / Minute 3: Results & Value


| 中文                               | English                                                        |
| -------------------------------- | -------------------------------------------------------------- |
| **量化成果（基于沙盒）**                   | **Quantified results (sandbox)**                               |
| 自动化处理率：目标 80%+                   | Automation rate: target 80%+                                   |
| 平均响应时间：秒级 vs 人工小时级               | Avg response time: seconds vs hours manually                   |
| 工单量减少：预解答后，可避免工单显著下降             | Ticket reduction: fewer avoidable tickets after pre-resolution |
| **未来 3 个月落地计划**                  | **3-month rollout plan**                                       |
| Pilot：2 部门、2–3 类 request type 试点 | Pilot: 2 departments, 2–3 request types                        |
| 扩展：全 Welcome Center 铺开           | Scale: full Welcome Center rollout                             |
| 平台化：AskXu 跨部门统一入口                | Platform: AskXu as unified entry point                         |


---

## 5–7 分钟系统 Demo 脚本 / 5–7 Minute Demo Script

### 开场（约 30 秒） / Opening (~30 sec)


| 中文                                      | English                                                                                                |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| 接下来演示三条主流程：标准问题、复杂问题、敏感问题，展示从提问到决策的完整闭环 | Next: three main flows — standard, complex, sensitive — showing the full loop from inquiry to decision |


---

### 场景 1：标准问题 / Scenario 1: Standard Inquiry


| 步骤  | 中文                            | English                                                             |
| --- | ----------------------------- | ------------------------------------------------------------------- |
| 1   | 学生提交高频咨询（例：deadline / 证书领取时间） | Student submits common inquiry (e.g. deadline / certificate pickup) |
| 2   | 系统自动分类 + 返回结构化答案              | System auto-classifies + returns structured answer                  |
| 3   | 不建单或自动关闭，展示 deflection        | No ticket or auto-close — show deflection                           |


---

### 场景 2：复杂问题 / Scenario 2: Complex Inquiry


| 步骤  | 中文                        | English                                                                         |
| --- | ------------------------- | ------------------------------------------------------------------------------- |
| 1   | 学生提交带上下文的问题（例：跨部门学籍 + 支付） | Student submits contextual inquiry (e.g. cross-department enrollment + finance) |
| 2   | 系统判定复杂度较高，生成工单            | System detects high complexity → creates ticket                                 |
| 3   | 自动分配部门与优先级，显示 SLA 计时      | Auto-assign department and priority; show SLA timer                             |


---

### 场景 3：敏感问题 / Scenario 3: Sensitive Inquiry


| 步骤  | 中文                | English                                                 |
| --- | ----------------- | ------------------------------------------------------- |
| 1   | 输入支付争议 / 敏感个人事项   | Input payment dispute / sensitive personal matter       |
| 2   | 系统命中升级规则，停止自动答复   | System hits escalation rule → stops auto-reply          |
| 3   | 转人工队列并记录升级原因（可审计） | Route to human queue; log escalation reason (auditable) |


---

### 结尾展示 / Closing


| 中文                                                                       | English                      |
| ------------------------------------------------------------------------ | ---------------------------- |
| KPI 小看板                                                                  | KPI dashboard                |
| automation rate / escalation rate / avg response time / deflection count | 自动化率 / 升级率 / 平均响应时间 / 预解答成功数 |
| 一键切换「场景配置」                                                               | One-click config switch      |
| Sandbox → Welcome Center → AskXu                                         | 沙盒 → Welcome Center → AskXu  |


---

## 备用话术 / Backup Script (若 LLM 不稳定)


| 中文                              | English                                                                |
| ------------------------------- | ---------------------------------------------------------------------- |
| 若现场 LLM 响应慢或超时，可切换到预置 demo 数据回放 | If LLM is slow or times out, switch to pre-recorded demo data playback |
| 准备 3 条固定样例的「预期输出」，用于兜底演示        | Have 3 fixed examples with expected output for fallback demo           |


