# AI Student Service Automation — Approach & Concept

# AI 学生服务自动化 — 思路与概念

> Bilingual reference for hackathon introduction and demo
> Hackathon 介绍与演示的双语参考文档

---

## 一、核心定位 / Core Positioning

| 中文 | English |
|------|---------|
| 目标：做一个**可演示、可解释、可迁移**的 AI 学生服务自动化原型，而非功能繁多却难以落地的系统 | **Goal**: Build a **demonstrable, explainable, migratable** AI student service automation prototype — not a feature-heavy system that’s hard to deploy |
| 三阶段推进：沙盒验证 → Welcome Center 业务落地 → AskXu 跨部门规模化 | **Three phases**: Sandbox validation → Welcome Center rollout → AskXu organization-wide scale |

---

## 二、总体 Approach / Overall Approach

### 2.1 技术路径 / Technical Path

| 中文 | English |
|------|---------|
| **Dify + n8n 组合**：Dify 做 AI 能力（Chatbot、RAG、分类），n8n 做编排、规则与路由 | **Dify + n8n**: Dify for AI (Chatbot, RAG, classification); n8n for orchestration, rules, and routing |
| **Rule + LLM Hybrid**：规则兜底、LLM 增强理解，保证稳定、可控 | **Rule + LLM Hybrid**: Rules for safety; LLM for understanding; stable and controllable |
| **配置化迁移**：分类、升级、路由全配置化，三场景同一引擎，切换配置即可适配 | **Config-driven**: Classification, escalation, routing are config-driven; same engine across scenarios, different configs |
| **可观测**：每一步决策与置信度可追溯，便于演示与复盘 | **Observable**: Every decision and confidence traceable; easy to demo and review |

### 2.2 数据流闭环 / End-to-End Flow

| 中文 | English |
|------|---------|
| 学生提问 → Dify（预解答 + 分类）→ n8n（规则判断）→ 决策（自动回复 / 建单 / 升级）→ 路由 & KPI 记录 | Student inquiry → Dify (pre-resolution + classification) → n8n (rules) → Decision (auto-reply / create ticket / escalate) → Route & KPI logging |

---

## 三、核心概念 / Core Concepts

### 3.1 五大问题分类（Taxonomy）

| 中文 | English |
|------|---------|
| 入学注册 | Enrollment & Admission |
| 财务 | Finance |
| 学务管理 | Academic Admin |
| 考试 | Exams |
| 通用 | General |

### 3.2 三类决策 / Three Decision Types

| 中文 | English |
|------|---------|
| **标准问题**：高置信度 + 可预解答 → 直接回复，不建单（deflection） | **Standard**: High confidence + resolvable → Direct reply, no ticket |
| **复杂问题**：多部门、需建单 → 建单并路由到对应部门 | **Complex**: Multi-department, needs ticket → Create ticket and route |
| **敏感问题**：支付争议、合同、隐私等 → 升级人工，可审计 | **Sensitive**: Payment disputes, contracts, privacy → Escalate to human; auditable |

### 3.3 升级规则（Escalation Matrix）

| 中文 | English |
|------|---------|
| 支付争议 / 合同条款 | 强制升级人工 | Payment disputes / contract terms | Mandatory escalation |
| 敏感个人数据 / 隐私 | 强制升级人工 | Sensitive personal data / privacy | Mandatory escalation |
| 置信度 < 阈值（如 0.7） | 建单或人工复核 | Confidence below threshold (e.g. 0.7) | Create ticket or human review |
| 多部门交叉问题 | 建单 + 多部门路由 | Cross-department issues | Create ticket + multi-department routing |

### 3.4 模块分工 / Module Roles

| 模块 | 中文职责 | English |
|------|----------|---------|
| **Dify** | Chatbot、RAG 知识库、分类与置信度、预解答 | Chatbot, RAG knowledge base, classification + confidence, pre-resolution |
| **n8n** | 规则判断、升级决策、工单路由、KPI 统计 | Rule evaluation, escalation decision, ticket routing, KPI metrics |
| **配置** | taxonomy、escalation_matrix、routing_rules、sla_policy | taxonomy, escalation_matrix, routing_rules, sla_policy |

---

## 四、Demo 三条主流程 / Three Main Demo Flows

| # | 中文 | English |
|---|------|---------|
| 1 | **标准问题**：如「证书什么时候可以领取？」→ 自动回复，不建单 | **Standard**: e.g. "When can I pick up my certificate?" → Auto-reply, no ticket |
| 2 | **复杂问题**：如「转学后学费怎么退？」→ 建单，路由到 Finance + Academic | **Complex**: e.g. "How do I get a refund after transferring?" → Create ticket, route to Finance + Academic |
| 3 | **敏感问题**：如「我和室友有合同纠纷」→ 命中升级规则 → 转人工队列 | **Sensitive**: e.g. "Contract dispute with roommate" → Escalation rule → Human queue |

---

## 五、交付物清单 / Deliverables

| 类别 | 中文 | English |
|------|------|---------|
| **A** | 业务规则：taxonomy、escalation_matrix、routing_rules、sla_policy | Business rules: taxonomy, escalation_matrix, routing_rules, sla_policy |
| **B** | 数据：≥150 条 synthetic inquiries、知识库、edge-case 样本 | Data: ≥150 synthetic inquiries, knowledge base, edge-case samples |
| **C** | 可运行原型：分类、预解答、路由、升级、KPI | Working prototype: classification, pre-resolution, routing, escalation, KPI |
| **D** | 演示材料：3 分钟 pitch、5–7 分钟 demo 脚本、架构图 | Demo materials: 3-min pitch, 5–7 min demo script, architecture diagram |

---

## 六、项目结构与环境 / Project Structure & Environment

| 中文 | English |
|------|---------|
| `scripts/start-env.sh` 一键启动 Dify + n8n | One-click startup: Dify + n8n via `scripts/start-env.sh` |
| `data/datasets/inquiries.csv` 合成咨询数据 | Synthetic inquiries in `data/datasets/inquiries.csv` |
| `data/knowledge/kb_articles.json` 结构化知识库（FAQ + 流程步骤） | Structured KB in `data/knowledge/kb_articles.json` (FAQ + process steps) |
| Dify：http://localhost | Dify: http://localhost |
| n8n：http://localhost:5678 | n8n: http://localhost:5678 |

---

## 七、一句话总结 / One-Line Summary

| 中文 | English |
|------|---------|
| 先把「自动化决策闭环 + 可解释升级 + KPI 量化」做到稳定可演示，再用配置切换证明三场景复用能力，同时满足可交付性和亮点竞争力 | Achieve a **demonstrable** automation decision loop with explainable escalation and KPI quantification; then prove **config-driven migration** across three scenarios — delivering both feasibility and competitive edge |
