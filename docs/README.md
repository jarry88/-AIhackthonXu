# AI Student Service Automation — 文档索引

# Documentation Index

---

## 快速开始 / Quick Start

| 文档 | 用途 |
|------|------|
| [LOCAL_ENV_SETUP.md](LOCAL_ENV_SETUP.md) | 本地环境搭建（Docker、Dify、n8n） |
| [EXPORT_AND_REUSE_GUIDE.md](EXPORT_AND_REUSE_GUIDE.md) | Dify / n8n 配置导出与复用 |

---

## 配置与搭建 / Setup & Configuration

| 文档 | 用途 |
|------|------|
| [DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md](DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md) | Dify Workflow/Chatflow 与 n8n 工作流搭建 |
| [N8N_CONFIG_AND_DEMO_GUIDE.md](N8N_CONFIG_AND_DEMO_GUIDE.md) | n8n 节点配置与演示形式 |
| [IMPLEMENTATION_AND_TESTING_STEPS.md](IMPLEMENTATION_AND_TESTING_STEPS.md) | 实现与测试步骤 |

---

## 演示材料 / Demo Materials

| 文档 | 用途 |
|------|------|
| [pitch.md](pitch.md) | 3 分钟 Pitch + 5–7 分钟 Demo 脚本 |
| [DEMO_AND_PPT_OUTLINE.md](DEMO_AND_PPT_OUTLINE.md) | 演示流程与 PPT 大纲 |
| [architecture.md](architecture.md) | 架构图（Mermaid + 图片） |
| [approach_concept.md](approach_concept.md) | 思路与概念介绍 |

---

## 演示入口 / Demo Portal

- **Streamlit**：`streamlit run app/portal.py` → http://localhost:8501
- **HTML**：`python app/server.py` → http://localhost:8503

---

## 关联文档 / Related

- PRD：`prd/hackathon_delivery_plan.md`
- 数据说明：`data/README.md`、`prd/docs/demo_data_guide.md`
- 一键启动：`scripts/start-env.sh`
