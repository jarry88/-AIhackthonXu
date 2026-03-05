# 演示与说明流程 + PPT 大纲

# Demo Flow & PPT Outline

> Hackathon 现场演示的执行顺序、讲解要点及 PPT 结构参考。

---

## 精简版：4–5 页英文 PPT 大纲（Condensed 4–5 Slide Outline）

**Team:** Zhipeng Gu, Junhan Hao

---

### Slide 1 — Title

- **Title:** AI Student Service Automation — XU Welcome Center
- **Subtitle:** Demonstrable · Explainable · Migratable
- **Team:** Zhipeng Gu, Junhan Hao

---

### Slide 2 — Problem & Solution

- **Problem:** Dispersed entry points · Repetitive inquiries · Inconsistent response
- **Goal:** Automate recurring inquiries; humans handle exceptions only
- **Solution:** Configurable AI engine — Classify → Pre-resolve → Route → Escalate

---

### Slide 3 — Architecture & Highlights

- **Flow:** Student → Portal → n8n → Dify (RAG + Classification) → Rules → Decision → KPI
- **Highlights:**
  1. Explainable escalation matrix — clear human-handoff rules
  2. KPI closed-loop — automation rate, response time, ticket reduction
  3. Config-driven migration — one engine, three scenarios (Sandbox / Welcome Center / AskXu)
- **Visual:** Insert `docs/assets/architecture.png`

---

### Slide 4 — Results & Next Steps

- **Results:** Automation rate 80%+ · Seconds vs hours · Ticket reduction via deflection
- **Path:** Sandbox → Welcome Center → AskXu
- **Next:** Pilot (2 depts, 2–3 request types) → Scale → Platform (AskXu unified entry)

---

### Slide 5 — Thank you

- Thank you
- Q&A

---

## 一、整体时间分配（约 8–10 分钟）

| 环节 | 时长 | 说明 |
|------|------|------|
| Pitch 开场 | 2–3 min | 问题 → 方案 → 价值 |
| 架构概览 | 1 min | 一页架构图，说明数据流 |
| 系统演示 | 4–5 min | 三条流程 + KPI |
| 结尾总结 | 1 min | 落地计划 + Q&A 过渡 |

---

## 二、演示与说明流程（逐步执行）

### Step 0：开场前准备

- [ ] 提前打开：Streamlit/HTML Portal（http://localhost:8501 或 8503）
- [ ] 备选：n8n 执行历史页面（http://localhost:5678）
- [ ] 确保 Dify + n8n 已启动
- [ ] 准备 PPT 第一页（标题）

---

### Step 1：问题与机会（约 1 分钟）

**讲解要点：**
- 当前学生服务：入口分散、重复问答多、响应不稳定
- 我们的目标：高频问题自动化，人工只处理例外

**操作：** 播放/讲解 PPT「问题」页。

---

### Step 2：方案与亮点（约 1 分钟）

**讲解要点：**
- 一套可配置的 AI 自动化引擎
- 分类 + 预解答 + 路由 + 升级，全链路打通
- 三大亮点：可解释升级矩阵 / KPI 闭环 / 场景可迁移

**操作：** 播放 PPT「方案」页，可叠加架构图。

---

### Step 3：架构概览（约 30 秒）

**讲解要点：**
- 学生提问 → Portal 入口
- Dify：RAG 知识库 + 分类 + 预解答
- n8n：规则判断 → 自动回复 / 建单 / 升级
- KPI 记录与可观测

**操作：** 展示 `docs/assets/architecture.png` 或 PPT 中的架构图。

---

### Step 4：系统演示 — 三条主流程（约 4 分钟）

#### 4.1 开场话术（约 15 秒）

> 接下来演示三条主流程：标准问题、复杂问题、敏感问题，展示从提问到决策的完整闭环。

#### 4.2 场景 1：标准问题（DF001，约 1 分钟）

| 步骤 | 操作 | 讲解 |
|------|------|------|
| 1 | 点击 **DF001: Invoice** 或输入「How do I download my tuition invoice for this semester?」 | 学生提交高频咨询 |
| 2 | 点击 Submit，等待返回 | 系统自动分类并预解答 |
| 3 | 展示结果：✅ Auto-resolved，不建单 | 高置信度，直接回复，展示 deflection |

**结果要点：** decision=auto_resolve，ticket_created=false，KPI「Auto-resolved +1」。

#### 4.3 场景 2：复杂问题（DF002，约 1 分钟）

| 步骤 | 操作 | 讲解 |
|------|------|------|
| 1 | 点击 **DF002: Add course** 或输入「I need to add a course after deadline and my advisor has already approved by email.」 | 带上下文的复杂请求 |
| 2 | 点击 Submit，等待返回 | 系统判定需建单 |
| 3 | 展示结果：📝 Ticket created，route=academic_admin_priority_queue | 建单并路由，SLA 计时启动 |

**结果要点：** decision=create_ticket，route 到 Academic Affairs。

#### 4.4 场景 3：敏感问题（DF003，约 1 分钟）

| 步骤 | 操作 | 讲解 |
|------|------|------|
| 1 | 点击 **DF003: Payment dispute** 或输入「My card was charged twice and I want this escalated immediately.」 | 支付争议，敏感场景 |
| 2 | 点击 Submit，等待返回 | 系统命中升级规则 |
| 3 | 展示结果：🚨 Escalated to human，route=finance_escalation | 停止自动答复，转人工，可审计 |

**结果要点：** decision=escalate，升级原因可追溯。

#### 4.5 可选：展示 n8n 执行历史（约 30 秒）

- 打开 n8n → Executions
- 选中一次执行，展示节点输入输出
- 强调：决策路径可追溯、可解释

---

### Step 5：KPI 与结尾（约 1 分钟）

**讲解要点：**
- 展示 Portal 底部 KPI：Auto-resolved / Tickets created / Escalated
- 自动化率 = Auto-resolved / 总咨询数
- 同一引擎，切换配置即可适配 Sandbox / Welcome Center / AskXu

**操作：** 播放 PPT「结果与价值」页 + 「未来计划」页。

---

### Step 6：兜底（若 LLM 超时）

- 准备话术：「系统在低置信度时会自动转人工，保证安全」
- 若有预置回复：切换到 fallback 分支演示
- 强调：规则保底，Rule + LLM Hybrid

---

## 三、PPT 大纲（Slides 结构）

### Slide 1：封面

**标题：** AI Student Service Automation — XU Welcome Center  
**副标题：** 可演示 · 可解释 · 可迁移

---

### Slide 2：问题与机会（Problem & Opportunity）

**标题：** 当前学生服务痛点

**要点（3 条）：**
1. 入口分散 — 学生不知道去哪里问
2. 重复问答多 — 同样问题反复解答
3. 响应不稳定 — 忙时等待长，闲时浪费

**我们的目标：** 高频问题自动化，人工只处理例外

---

### Slide 3：方案概览（Solution Overview）

**标题：** 一套可配置的 AI 自动化引擎

**要点（4 步）：**
- 分类（category + urgency + complexity）
- 预解答（RAG 知识库）
- 路由（部门分配、优先级）
- 升级（敏感问题转人工）

**落地路径：** Sandbox → Welcome Center → AskXu

---

### Slide 4：三大亮点（Highlights）

**标题：** 核心亮点

| # | 亮点 | 说明 |
|---|------|------|
| 1 | 可解释升级矩阵 | 什么时候转人工，一目了然 |
| 2 | KPI 闭环 | 自动化率、响应时间、工单减少可量化 |
| 3 | 场景可迁移 | 同一引擎，切换配置，适配三场景 |

---

### Slide 5：架构图（Architecture）

**标题：** 系统架构

**内容：** 插入 `docs/assets/architecture.png`

**图下说明：**
- 学生 → Portal → n8n → Dify（RAG + 分类）→ n8n 规则 → 决策 → KPI

---

### Slide 6：技术栈（Tech Stack）

**标题：** 技术选型

| 组件 | 职责 |
|------|------|
| Dify | AI 能力：Chatbot、RAG、分类 |
| n8n | 编排：规则、路由、升级、KPI |
| 配置 | taxonomy、escalation_matrix、routing_rules |

**原则：** Rule + LLM Hybrid · Config-driven · Observable

---

### Slide 7：Demo 预告（Demo Preview）

**标题：** 三条主流程演示

| 流程 | 输入示例 | 预期决策 |
|------|----------|----------|
| DF001 | 发票下载 | auto_resolve |
| DF002 | 逾期加课（顾问已批准） | create_ticket |
| DF003 | 重复扣款 | escalate_human |

**说明：** → 现场切换到 Portal 演示

---

### Slide 8：结果与价值（Results & Value）

**标题：** 量化成果（沙盒验证）

**要点：**
- 自动化处理率：目标 80%+
- 平均响应时间：秒级 vs 人工小时级
- 工单量减少：预解答后 deflection 显著

---

### Slide 9：未来计划（Next Steps）

**标题：** 3 个月落地路线

**阶段：**
1. Pilot：2 部门、2–3 request types
2. 扩展：全 Welcome Center 铺开
3. 平台化：AskXu 跨部门统一入口

---

### Slide 10：致谢 / Q&A

**标题：** Thank you / 感谢聆听

**副标题：** Q&A

---

## 四、PPT 页数汇总

| # | 页面 | 建议时长 |
|---|------|----------|
| 1 | 封面 | 5 s |
| 2 | 问题与机会 | 30 s |
| 3 | 方案概览 | 30 s |
| 4 | 三大亮点 | 30 s |
| 5 | 架构图 | 30 s |
| 6 | 技术栈 | 20 s |
| 7 | Demo 预告 | 15 s |
| — | **切换到系统演示** | **4–5 min** |
| 8 | 结果与价值 | 30 s |
| 9 | 未来计划 | 30 s |
| 10 | 致谢 / Q&A | — |

**合计：** 约 10 页，Pitch 约 3 min + Demo 约 5 min = 8 min

---

## 五、文件索引

| 文件 | 用途 |
|------|------|
| `docs/assets/architecture.png` | PPT 架构图 |
| `docs/pitch.md` | Pitch 演讲稿（中英） |
| `docs/approach_concept.md` | 思路与概念（中英） |
| `app/portal.py` | Streamlit 演示入口 |
| `app/index.html` + `app/server.py` | HTML 演示入口 |
| `data/scenarios/demo_flows.json` | 三条 Demo 输入与预期 |
