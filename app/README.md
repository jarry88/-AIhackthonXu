# Student Service Portal

学生服务入口 — 调用 n8n Webhook，按 decision 展示结果和 KPI。

---

## 方式一：Streamlit（推荐）

```bash
pip install -r requirements.txt
streamlit run app/portal.py
# 或
./scripts/start-portal.sh
```

访问：**http://localhost:8501**

- 支持手动输入或点击预设 Demo 按钮（DF001/DF002/DF003）
- 按 decision 类型展示：auto_resolve / create_ticket / escalate
- 实时 KPI：Auto-resolved、Tickets created、Escalated
- 无需额外服务，直接调用 n8n Webhook

---

## 方式二：轻量 HTML

```bash
pip install fastapi uvicorn httpx
python app/server.py
```

访问：**http://localhost:8503**

> 若 8503 被占用，可修改 `app/server.py` 最后一行的 `port` 参数

- 单页 HTML，通过 FastAPI 代理转发到 n8n（避免 CORS）
- 预设 3 个 Demo 按钮 + 输入框
- 结果按 decision 着色显示，KPI 同 Streamlit

---

## 前置条件

- Dify + n8n 已启动（`./scripts/start-env.sh`）
- n8n 工作流已搭建并激活，Webhook 路径：`/webhook/student-inquiry`
