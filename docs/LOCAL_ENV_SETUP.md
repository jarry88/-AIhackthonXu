# 本地环境搭建说明

## 前置条件

1. **Docker Desktop** 已安装且**正在运行**
   - macOS：从启动台或 Applications 打开 Docker
   - 确认菜单栏出现 Docker 图标且显示 "Docker Desktop is running"

## 首次：克隆 Dify（必须）

本仓库不包含 `dify/` 目录，需手动克隆：

```bash
cd AIhackthon
git clone https://github.com/langgenius/dify.git
```

完成后目录结构应为 `AIhackthon/dify/docker/`。

## 快速启动

```bash
# 进入项目目录
cd /Users/irenezuo/Documents/code/AIhackthon

# 赋予执行权限并运行
chmod +x scripts/start-env.sh
./scripts/start-env.sh
```

## 手动启动（若脚本失败）

### Dify

```bash
cd dify/docker
cp .env.example .env   # 首次需要
docker compose up -d
```

- 首次会拉取镜像，约 2–5 分钟
- 访问 http://localhost/install 初始化管理员
- 访问 http://localhost 登录

### n8n

```bash
docker volume create n8n_data
docker run -d --name n8n -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  docker.n8n.io/n8nio/n8n
```

- 访问 http://localhost:5678

## 常用命令

| 操作       | 命令                         |
|------------|------------------------------|
| 查看状态   | `docker compose -f dify/docker/docker-compose.yaml ps` |
| 停止 Dify  | `cd dify/docker && docker compose down` |
| 停止 n8n   | `docker stop n8n`             |
| 查看日志   | `cd dify/docker && docker compose logs -f api` |

## 检查清单

- [ ] Docker Desktop 运行中
- [ ] `dify/` 已克隆（首次需执行 `git clone`）
- [ ] `./scripts/start-env.sh` 执行成功
