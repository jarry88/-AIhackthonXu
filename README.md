# AI Student Service Automation

AI 驱动的学生服务自动化原型：分类、预解答、路由、升级。

## 快速开始

```bash
# 1. 克隆 Dify（本仓库不含 dify/ 目录）
git clone https://github.com/langgenius/dify.git

# 2. 启动环境
chmod +x scripts/start-env.sh
./scripts/start-env.sh
```

- Dify: http://localhost
- n8n: http://localhost:5678

## 文档

| 文档 | 说明 |
|------|------|
| [docs/README.md](docs/README.md) | 文档索引 |
| [docs/LOCAL_ENV_SETUP.md](docs/LOCAL_ENV_SETUP.md) | 本地环境搭建 |
| [docs/EXPORT_AND_REUSE_GUIDE.md](docs/EXPORT_AND_REUSE_GUIDE.md) | 配置导出与复用 |
| [prd/hackathon_delivery_plan.md](prd/hackathon_delivery_plan.md) | 执行与交付方案 |

## 目录

- `app/` — Streamlit / HTML 演示入口
- `config/` — 规则配置、API Key 模板
- `data/` — 示例数据、知识库、Demo 脚本
- `exports/` — Dify / n8n 导出（可复用）
- `prd/` — 需求与 PRD
- `scripts/` — 启动、导出脚本
