# Demo 场景参考

> 三条主流程的输入与预期输出，用于验证系统行为。

## DF001 - Auto Resolve - FAQ Deflection

**目标:** Demonstrate no-ticket automatic resolution for standard high-frequency inquiry

**输入:**
- 渠道: portal
- 学生类型: undergraduate
- 提问: How do I download my tuition invoice for this semester?

**预期:**
- 类别: Payments & Finance
- 决策: auto_resolve
- 匹配 KB: KB009

**演示话术:**
- Show incoming inquiry and model classification output.
- Show matched KB article and generated structured answer.
- Show KPI counter: deflection +1, no ticket created.

---

## DF002 - Ticket Route - Complex But Non-sensitive

**目标:** Demonstrate ticket creation and smart routing for complex operational request

**输入:**
- 渠道: email
- 学生类型: graduate
- 提问: I need to add a course after deadline and my advisor has already approved by email.

**预期:**
- 类别: Academic Administration
- 决策: create_ticket
- 路由: academic_admin_priority_queue

**演示话术:**
- Show that FAQ alone is insufficient due to deadline exception context.
- Create ticket with auto-tagging: category, urgency, complexity.
- Show queue assignment and SLA timer start.

---

## DF003 - Human Escalation - Sensitive / Dispute

**目标:** Demonstrate hard-stop escalation for sensitive payment dispute

**输入:**
- 渠道: portal
- 学生类型: undergraduate
- 提问: My card was charged twice and I want this escalated immediately.

**预期:**
- 类别: Payments & Finance
- 决策: escalate_human
- 路由: finance_escalation
- 升级原因: payment_dispute_trigger

**演示话术:**
- Show escalation rule hit: payment dispute.
- Show automated safe response: acknowledgement + human handoff notice.
- Show audit trail: trigger reason, routed team, escalation KPI +1.

---
