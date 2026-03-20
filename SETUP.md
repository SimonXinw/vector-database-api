# 向量数据库 API 服务 - 快速启动指南

## 📋 目录

- [项目简介](#项目简介)
- [环境要求](#环境要求)
- [快速启动](#快速启动)
- [配置说明](#配置说明)
- [使用方法](#使用方法)
- [常见问题](#常见问题)

---

## 项目简介

这是一个基于 Python 的向量数据库 API 服务，提供以下功能：

- ✅ **文档向量化**：使用智谱 Embedding-3 模型将文档转换为向量
- ✅ **语义检索**：基于向量相似度进行语义搜索
- ✅ **Web 界面**：支持拖拽上传文档和可视化检索
- ✅ **RESTful API**：提供标准 HTTP 接口

**技术栈**：
- Python 3.9+
- FastAPI（Web 框架）
- Supabase（PostgreSQL + pgvector）
- 智谱 Embedding-3（向量模型）

---

## 环境要求

### 必需环境

- **Python**: 3.9 或更高版本
- **pip**: Python 包管理器

### 必需账号

1. **Supabase 账号**
   - 注册地址：https://supabase.com/
   - 免费套餐：500MB 数据库存储
   - 用于存储文档和向量数据

2. **智谱 AI 账号**
   - 注册地址：https://open.bigmodel.cn/
   - 用于 Embedding 向量化服务
   - 收费标准：¥0.0007/千 Token

---

## 快速启动

### 第 1 步：安装依赖

```bash
pip install -r requirements.txt
```

### 第 2 步：创建 Supabase 数据库

**📌 新手必看**：如果你还没有 Supabase 账号或不知道如何创建数据库，请查看详细指南：

👉 **[DATABASE_SETUP.md](DATABASE_SETUP.md)** - 手把手教你创建 Supabase 数据库

#### 简要步骤

1. **注册 Supabase 账号**：https://supabase.com/
2. **创建新项目**：填写项目名称，选择免费套餐
3. **获取密钥**：Settings → API → 复制 Project URL 和 anon public key
4. **创建数据库表**：在 SQL Editor 中执行建表 SQL（见下方）

#### 建表 SQL

在 Supabase 控制台的 **SQL Editor** 中执行：

```sql
-- 启用 pgvector 扩展（可选，用于向量索引）
CREATE EXTENSION IF NOT EXISTS vector;

-- 创建文档表
CREATE TABLE IF NOT EXISTS vector_documents (
    id BIGSERIAL PRIMARY KEY,
    title TEXT,
    content TEXT NOT NULL,
    embedding JSONB,
    metadata_json JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 创建索引（可选，提升查询性能）
CREATE INDEX IF NOT EXISTS idx_vector_documents_created_at 
ON vector_documents(created_at DESC);
```

**💡 提示**：详细的图文步骤请查看 [DATABASE_SETUP.md](DATABASE_SETUP.md)

---

### 第 3 步：配置环境变量

1. **复制环境变量模板**
   ```bash
   cp .env.example .env
   ```

2. **编辑 `.env` 文件，填入你的密钥**
   
   需要配置以下 3 个必填项：

   ```bash
   # Supabase 数据库配置
   COZE_SUPABASE_URL=https://your-project.supabase.co
   COZE_SUPABASE_ANON_KEY=your-anon-key-here
   
   # 智谱 AI 配置（用于 Embedding 向量化）
   # 获取方式：https://open.bigmodel.cn/ → 控制台 → API密钥
   ZHIPU_API_KEY=your-zhipu-api-key-here
   ```

---

### 第 4 步：启动服务

```bash
python api_server.py
```

服务启动后，访问：
- **主页**：http://localhost:8000/
- **上传页面**：http://localhost:8000/upload.html
- **检索页面**：http://localhost:8000/search.html
- **API 文档**：http://localhost:8000/docs

---

## 配置说明

### 获取 Supabase 密钥

1. 登录 [Supabase Dashboard](https://supabase.com/dashboard)
2. 选择你的项目（或创建新项目）
3. 点击左侧菜单 **Settings** → **API**
4. 复制以下信息：
   - **Project URL** → `COZE_SUPABASE_URL`
   - **anon public** key → `COZE_SUPABASE_ANON_KEY`

**详细步骤请查看**：[DATABASE_SETUP.md](DATABASE_SETUP.md)

### 获取智谱 API Key

1. 登录 [智谱 AI 开放平台](https://open.bigmodel.cn/)
2. 点击右上角 **控制台**
3. 左侧菜单选择 **API 密钥**
4. 创建或复制现有密钥 → `ZHIPU_API_KEY`

---

## 使用方法

### 方式 1：Web 界面

#### 上传文档

1. 访问 http://localhost:8000/upload.html
2. 拖拽或点击上传文档（支持 TXT、MD、JSON 格式）
3. 配置切片参数：
   - **换行符切片**：按换行符数量切片（如 `\n\n` 表示双换行）
   - **字符数切片**：按固定字符数切片
   - **重叠字符**：切片间的重叠字符数
4. 勾选 **自动向量化**（推荐）
5. 点击 **上传并处理**

#### 检索文档

1. 访问 http://localhost:8000/search.html
2. 输入查询文本
3. 配置检索参数：
   - **Top K**：返回结果数量（默认 5）
   - **最低相似度**：过滤低分结果（0-1）
4. 点击 **搜索** 或按 Enter

### 方式 2：API 调用

#### 向量化文档

```bash
curl -X POST http://localhost:8000/vectorize \
  -H "Content-Type: application/json" \
  -d '{
    "documents": [
      {
        "title": "文档标题",
        "content": "文档内容..."
      }
    ],
    "auto_vectorize": true
  }'
```

#### 检索文档

```bash
curl -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "搜索内容",
    "top_k": 5,
    "min_score": 0.5
  }'
```

#### 批量向量化

```bash
curl -X POST http://localhost:8000/batch-vectorize
```

---

## 常见问题

### 1. 安装依赖失败

**问题**：`pip install` 报错

**解决方案**：
```bash
# 升级 pip
python -m pip install --upgrade pip

# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. 环境变量未生效

**问题**：启动报错 `ZHIPU_API_KEY is not set`

**解决方案**：
1. 确认 `.env` 文件在项目根目录
2. 检查 `.env` 文件格式（无空格、正确引号）
3. 重启终端或 IDE

### 3. Supabase 连接失败

**问题**：`COZE_SUPABASE_URL is not set`

**解决方案**：
1. 检查 Supabase 项目是否正常运行
2. 确认 URL 和 Key 是否正确
3. 检查网络连接

**详细帮助**：查看 [DATABASE_SETUP.md](DATABASE_SETUP.md)

### 4. 智谱 API 调用失败

**问题**：`401 Unauthorized` 或 API 调用失败

**解决方案**：
1. 检查 API Key 是否正确
2. 确认账号余额是否充足
3. 查看 [智谱 AI 控制台](https://open.bigmodel.cn/overview) 使用情况

### 5. 向量化速度慢

**问题**：批量向量化耗时长

**解决方案**：
- 智谱 API 有速率限制，大批量数据建议分批处理
- 可先上传文档，再调用 `/batch-vectorize` 接口

### 6. 检索结果为空

**问题**：搜索返回 0 条结果

**解决方案**：
1. 确认数据库中有已向量化的文档
2. 降低 `min_score` 阈值（如改为 0.1）
3. 检查查询文本是否有效

---

## 成本估算

### Supabase（免费套餐）
- 存储：500MB（约 10 万条向量）
- 带宽：5GB/月
- **适合中小型项目，完全免费**

### 智谱 Embedding-3
- 价格：¥0.0007/千 Token
- 示例：10 万字书 → 1000 切片 → 约 ¥0.035
- **日常使用成本可忽略**

---

## 技术支持

- **数据库创建指南**：[DATABASE_SETUP.md](DATABASE_SETUP.md)
- **项目文档**：查看 `AGENTS.md`
- **API 文档**：http://localhost:8000/docs
- **问题反馈**：提交 GitHub Issue

---

## 下一步

- ✅ 尝试上传一份文档并检索
- ✅ 调整切片参数优化检索效果
- ✅ 集成到你的应用中

祝使用愉快！🎉
