# Demo 示例数据说明（120 / 40 / 20）

## 文件清单

- `data/datasets/inquiries.csv`：120 条模拟学生咨询数据
- `data/knowledge/kb_articles.json`：40 条结构化知识库文章
- `data/scenarios/edge_cases.csv`：15 条高风险/复杂边界样本
- `data/scenarios/demo_flows.json`：3 条固定演示脚本（自动解决/建单路由/人工升级）
- `prd/docs/demo_data_guide.md`：本说明文档

## 数据目标

本批数据用于黑客松演示阶段，目标是稳定跑通：

1. 自动分类
2. 预解答（FAQ deflection）
3. 建单与路由
4. 人工升级
5. KPI 统计

## 1) `inquiries.csv` 字段定义

- `inquiry_id`：咨询 ID
- `channel`：渠道（portal/email）
- `student_type`：学生类型（undergraduate/graduate/international）
- `language`：语言
- `message`：用户原始问题
- `category`：目标分类（5 大类）
- `urgency`：紧急程度（low/medium/high）
- `complexity`：复杂程度（low/medium/high）
- `escalation_probability`：升级概率（0-1）
- `requires_human`：是否应人工处理
- `expected_route`：目标队列（admissions/finance/it 等）
- `duplicate_group`：重复问题分组 ID（用于重复检测演示）
- `missing_info`：是否信息缺失（用于补充信息引导）
- `contains_sensitive`：是否包含敏感信息
- `tags`：简化标签

## 2) `kb_articles.json` 字段定义

- `article_id`：文章 ID
- `category`：分类
- `title`：标题
- `intent`：意图标签
- `question_patterns`：常见问法
- `answer`：标准回答
- `steps`：步骤化处理
- `required_fields`：处理所需字段
- `escalation_trigger`：触发人工升级条件
- `related_links`：关联链接

## 3) 分类覆盖（120 条）

- Enrollment & Admission：24
- Payments & Finance：24
- Academic Administration：24
- Exams & Certification：24
- General Support：24

## 4) 知识库覆盖（40 条）

- Enrollment & Admission：8
- Payments & Finance：8
- Academic Administration：8
- Exams & Certification：8
- General Support：8

## 5) 建议用于“20 条 edge case 演示集”的 inquiry_id

以下 20 条建议作为高风险/高复杂度样本，用于升级与合规演示：

- `IQ0009`, `IQ0010`, `IQ0019`, `IQ0021`
- `IQ0028`, `IQ0032`, `IQ0037`, `IQ0040`, `IQ0044`, `IQ0045`
- `IQ0054`, `IQ0061`, `IQ0063`, `IQ0066`, `IQ0070`
- `IQ0075`, `IQ0076`, `IQ0086`, `IQ0091`
- `IQ0103`

> 这 20 条可作为“必须触发人工或优先升级”的黄金样本，便于演示系统可靠性。

## 5.1 `edge_cases.csv` 说明（已补充）

字段：

- `case_id`：边界案例 ID
- `inquiry_id`：关联 `inquiries.csv` 的咨询 ID
- `edge_type`：边界类型（payment_dispute / safeguarding / legal_exception 等）
- `expected_decision`：预期决策（escalate / ticket）
- `expected_route`：预期目标队列
- `priority`：建议优先级
- `required_human`：是否必须人工处理
- `reason`：规则解释（用于可解释演示）

用途：

- 专门用于展示“为什么系统不能自动回答、必须升级”的可解释逻辑
- 可直接作为升级规则单元测试输入

## 5.2 `demo_flows.json` 说明（已补充）

包含 3 条固定脚本：

- `DF001`：Auto Resolve（FAQ 自动闭环）
- `DF002`：Create Ticket + Smart Routing（复杂但可处理）
- `DF003`：Human Escalation（敏感或争议问题）

每条脚本提供：

- `input`：固定输入
- `expected_pipeline`：分类、决策、路由、SLA 等预期输出
- `demo_narration`：现场演示讲解顺序

## 6) Demo 运行建议

- 第一步：先用 `requires_human=false` 样本演示自动闭环（分类 + 答复）
- 第二步：用 `missing_info=true` 样本演示补充信息引导
- 第三步：用上述 20 条 edge case 演示升级路径和可解释原因
- 第四步：展示 KPI（自动化率、升级率、平均响应时间、deflection 数）

## 7) 口径说明（评委答辩可用）

- 120/40/20 是“演示期高可信版本”，优先保证稳定和可解释。
- 150–300 条是“扩展验证规模”，可在赛后或后续 1–2 天扩容完成。
- 数据全部为 synthetic，不涉及真实个人数据，符合沙盒约束。
