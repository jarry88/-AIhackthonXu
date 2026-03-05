#!/bin/bash
# AI Hackathon 本地环境启动脚本
# 前置条件：Docker Desktop 已启动

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$PROJECT_ROOT"

echo "=========================================="
echo "AI Hackathon 本地环境启动"
echo "=========================================="

# 检查 Docker
if ! docker info >/dev/null 2>&1; then
    echo "❌ Docker 未运行，请先启动 Docker Desktop"
    echo "   macOS: 打开 Docker.app 或从启动台启动 Docker"
    exit 1
fi
echo "✓ Docker 已就绪"

# 1. 启动 Dify
echo ""
echo ">>> 启动 Dify..."
if [ ! -d "dify/docker" ]; then
    echo "❌ dify 目录不存在，请先执行: git clone https://github.com/langgenius/dify.git"
    exit 1
fi

cd dify/docker
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "  已创建 .env"
fi
docker compose up -d
cd "$PROJECT_ROOT"
echo "✓ Dify 启动中（约 2-3 分钟首次拉取镜像）"
echo "  访问: http://localhost/install （首次需初始化管理员）"
echo "  登录: http://localhost"

# 2. 启动 n8n
echo ""
echo ">>> 启动 n8n..."
if docker ps -a --format '{{.Names}}' | grep -q '^n8n$'; then
    docker start n8n 2>/dev/null || true
else
    docker volume create n8n_data 2>/dev/null || true
    docker run -d --name n8n -p 5678:5678 \
        -v n8n_data:/home/node/.n8n \
        docker.n8n.io/n8nio/n8n
fi
echo "✓ n8n 已启动"
echo "  访问: http://localhost:5678"

echo ""
echo "=========================================="
echo "环境就绪！"
echo "  Dify: http://localhost"
echo "  n8n:  http://localhost:5678"
echo "=========================================="
