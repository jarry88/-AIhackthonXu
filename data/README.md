# 数据与知识库目录结构

## 目录

- `data/datasets/`：原始与标注后的咨询数据集
  - `inquiries.csv`
- `data/knowledge/`：知识库主文件
  - `kb_articles.json`
- `data/scenarios/`：演示与测试场景
  - `edge_cases.csv`
  - `demo_flows.json`
- `data/dify_export/`：**Dify 知识库可导入格式**（由脚本生成）
  - `kb_*.md`：按类别 FAQ（优先导入 Dify）
  - `escalation_rules_and_edge_cases.md`：升级规则与边界场景
  - `demo_scenarios_reference.md`：Demo 参考
  - `sample_inquiries_qa.md`：示例问法

## 约定

- `datasets` 提供分类/路由/升级的输入样本
- `knowledge` 提供 FAQ/流程步骤/升级触发条件
- `scenarios` 固化 demo 脚本与边界测试样本

## 生成 Dify 导入文件

```bash
python3 scripts/export_knowledge_for_dify.py
```

输出写入 `data/dify_export/`，可直接在 Dify 知识库中「上传文件」导入。

> 该结构用于让 pipeline 读取路径稳定，便于后续扩展到 `v2` 或真实数据适配层。
