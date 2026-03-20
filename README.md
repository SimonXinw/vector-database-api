# 向量数据库 API 服务

基于 Python 的向量数据库服务，提供文档向量化和语义检索功能。

## 快速开始

### 简易启动步骤

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 创建 Supabase 数据库（查看详细指南）
# 👉 DATABASE_SETUP.md - 手把手教你创建数据库

# 3. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入你的 Supabase 和智谱 API 密钥

# 4. 启动服务
python api_server.py
```

访问 http://localhost:8000 开始使用！

## 📚 文档指南

- **[SETUP.md](SETUP.md)** - 完整的快速启动指南
- **[DATABASE_SETUP.md](DATABASE_SETUP.md)** - Supabase 数据库创建详细教程（新手必看）
- **[AGENTS.md](AGENTS.md)** - 项目技术架构和节点说明

## 功能特性

- ✅ 文档向量化（智谱 Embedding-3 模型）
- ✅ 语义检索（余弦相似度）
- ✅ Web 界面（拖拽上传、可视化检索）
- ✅ RESTful API

## 技术栈

- Python 3.9+
- FastAPI
- Supabase (PostgreSQL)
- 智谱 Embedding-3

## 文档

- [快速启动指南](SETUP.md) - 详细配置和使用说明
- [项目结构](AGENTS.md) - 技术架构和节点说明

## 本地运行

### 运行流程
bash scripts/local_run.sh -m flow

### 运行节点
bash scripts/local_run.sh -m node -n node_name

# 启动HTTP服务
bash scripts/http_run.sh -m http -p 5000

