# Dify 与 n8n 配置导出与复用指南

> 已配置好的 Dify 应用和 n8n 工作流可以保存下来，供他人或新环境直接复用。本文档说明**能导出的内容**、**操作步骤**以及**他人如何一键复现**。

---

## 一、可导出并入库的内容

| 类型 | 导出方式 | 入库路径建议 | 说明 |
|------|----------|-------------|------|
| **Dify 应用 DSL** | Studio → 应用菜单 → Export DSL | `exports/dify/` | Workflow/Chatflow 结构、节点、prompt，不含知识库内容 |
| **Dify 知识库素材** | 已由 `scripts/export_knowledge_for_dify.py` 生成 | `data/dify_export/*.md` | 他人上传到 Dify 即可，无需手写 |
| **n8n 工作流 JSON** | n8n → 右上角 ⋮ → Download | `exports/n8n/` | 节点、连线、逻辑；不含 Credential |
| **规则配置** | 已在仓库 | `config/escalation_matrix.json`、`config/routing_rules.json` | 可直接使用 |
| **API Key 模板** | 已在仓库 | `config/dify_api_keys.example.json` | 供他人填写自己的 Key |

---

## 二、不能随导出分享的（需每人自建）

| 类型 | 原因 | 处理方式 |
|------|------|----------|
| **Dify API Key** | 每次部署/每个应用不同 | 他人部署后从 Dify 复制自己的 Key，填入 `config/dify_api_keys.json` |
| **n8n Credential** | 含 Dify API Key，且 n8n 导出不含 Credential | 他人导入工作流后，在 n8n 中新建「Dify API」Credential |
| **知识库 embedding** | 在 Dify 服务端，不随 DSL 导出 | 用 `data/dify_export/*.md` 重新上传并等待 embedding 完成 |
| **dify/docker/volumes** | 数据库与运行数据，体积大、绑定部署 | 不入库；用 DSL + 知识库素材复现即可 |

---

## 三、你（配置者）需要做的导出步骤

### 3.1 导出 Dify 应用 DSL

1. 登录 Dify：http://localhost  
2. 进入 **Studio** → 找到 `Student Inquiry Pre-Resolution Workflow` 和 `Student Service Chat`  
3. 点击应用名称旁 **⋮** → **Export DSL**  
4. 下载两个 YAML 文件，保存到：
   ```
   exports/dify/Student_Inquiry_Pre-Resolution_Workflow.dsl.yaml
   exports/dify/Student_Service_Chat.dsl.yaml
   ```

> 若 `exports/dify/` 不存在，先创建：`mkdir -p exports/dify`

### 3.2 导出 n8n 工作流

1. 访问 n8n：http://localhost:5678  
2. 打开工作流 `Student Inquiry Automation`  
3. 右上角 **⋮** → **Download**  
4. 保存到：
   ```
   exports/n8n/Student_Inquiry_Automation.json
   ```

### 3.3 （可选）脱敏 n8n 导出

导入前建议检查 JSON 中是否有：

- 本地路径（如 `/Users/xxx/...`）
- 内网 URL（如 `http://192.168.x.x`）
- 硬编码的 API Key（应不存在，n8n 不导出 Credential，但需确认）

若有，用占位符替换后再提交。

---

## 四、他人如何一键复现

### 4.1 前置：启动环境

```bash
./scripts/start-env.sh
```

或按 `docs/LOCAL_ENV_SETUP.md` 手动启动 Dify 与 n8n。

### 4.2 步骤 1：导入 Dify 知识库

```bash
# 生成/更新 Dify 可导入的 .md 文件
python scripts/export_knowledge_for_dify.py
```

1. 打开 Dify → **知识库** → **创建知识库**  
2. 上传 `data/dify_export/*.md`（优先 `kb_*.md`）  
3. 等待解析与 embedding 完成  

### 4.3 步骤 2：导入 Dify 应用

1. Dify → **Studio** → **Create App** → **Import DSL**  
2. 选择 `exports/dify/Student_Service_Chat.dsl.yaml`（或 Workflow 版）  
3. 导入后在应用设置中 **关联刚创建的知识库**  
4. **发布** → **API** → 复制新的 API Key  

### 4.4 步骤 3：配置 Dify API Key

```bash
cp config/dify_api_keys.example.json config/dify_api_keys.json
# 编辑 config/dify_api_keys.json，填入步骤 4.3 的 API Key
```

### 4.5 步骤 4：导入 n8n 工作流

1. n8n → **Workflows** → **Add workflow** → **Import from File**  
2. 选择 `exports/n8n/Student_Inquiry_Automation.json`  
3. **Settings** → **Credentials** → **Add Credential** → **Header Auth**  
   - Name: `Dify API`  
   - Header: `Authorization`  
   - Value: `Bearer <你的 Dify API Key>`  
4. 打开导入的工作流，将 HTTP Request 节点的 Credential 选为刚创建的 `Dify API`  
5. **Save** → **Active** 打开  

### 4.6 步骤 5：验证

```bash
curl -X POST http://localhost:5678/webhook/student-inquiry \
  -H "Content-Type: application/json" \
  -d '{"query":"How do I download my tuition invoice?","user":"demo-001"}'
```

预期：返回含 `answer`、`decision`、`category` 的 JSON。

---

## 五、目录结构建议（入库后）

```
AIhackthon/
├── config/
│   ├── dify_api_keys.example.json
│   ├── escalation_matrix.json
│   └── routing_rules.json
├── data/
│   ├── dify_export/          # 知识库 .md，可重新生成
│   ├── datasets/
│   ├── knowledge/
│   └── scenarios/
├── docs/
│   ├── EXPORT_AND_REUSE_GUIDE.md   # 本文档
│   ├── DIFY_WORKFLOW_CHAT_AND_N8N_FLOW_SETUP.md
│   └── N8N_CONFIG_AND_DEMO_GUIDE.md
├── exports/                  # 新增：存放导出文件
│   ├── dify/
│   │   ├── Student_Inquiry_Pre-Resolution_Workflow.dsl.yaml
│   │   └── Student_Service_Chat.dsl.yaml
│   └── n8n/
│       └── Student_Inquiry_Automation.json
└── scripts/
    ├── export_knowledge_for_dify.py
    └── start-env.sh
```

---

## 六、`.gitignore` 约定

- `config/dify_api_keys.json`：已忽略（含真实 Key）  
- `exports/`：**建议入库**，便于他人复现；若 DSL/JSON 中含敏感占位符，可先脱敏再提交  

---

## 七、总结

| 问题 | 答案 |
|------|------|
| **Dify 和 n8n 配置能保存吗？** | 能。Dify 导出 DSL，n8n 导出 JSON，入库即可。 |
| **他人能直接用吗？** | 能。按上述步骤导入 DSL、知识库、n8n 工作流，自建 API Key 与 Credential 即可。 |
| **知识库内容怎么办？** | `data/dify_export/*.md` 已由脚本生成，他人上传到 Dify 即可。 |
| **API Key 能共享吗？** | 不能。每人部署后从 Dify 复制自己的 Key，本地配置。 |
