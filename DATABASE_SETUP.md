# Supabase 数据库创建指南

本指南将手把手教你创建 Supabase 数据库和配置项目所需的表。

---

## 📋 目录

- [第一步：注册 Supabase 账号](#第一步注册-supabase-账号)
- [第二步：创建新项目](#第二步创建新项目)
- [第三步：获取密钥](#第三步获取密钥)
- [第四步：创建数据库表](#第四步创建数据库表)
- [第五步：配置环境变量](#第五步配置环境变量)
- [常见问题](#常见问题)

---

## 第一步：注册 Supabase 账号

### 1.1 访问官网

访问 [https://supabase.com/](https://supabase.com/)

### 1.2 注册账号

1. 点击右上角 **Start your project** 按钮
2. 选择注册方式：
   - 使用 GitHub 账号登录（推荐）
   - 使用 Google 账号登录
   - 或使用邮箱注册

![注册页面](https://supabase.com/docs/img/supabase-signup.png)

### 1.3 验证邮箱

如果使用邮箱注册，请检查邮箱并验证账号。

---

## 第二步：创建新项目

### 2.1 进入控制台

登录后，你会看到 **Dashboard** 页面

### 2.2 创建组织（首次使用）

如果是第一次使用，需要创建一个组织：

1. 点击 **New Organization**
2. 输入组织名称（如：`My Projects`）
3. 点击 **Create Organization**

### 2.3 创建项目

1. 在组织页面，点击 **New Project**
2. 填写项目信息：
   - **Name**: 项目名称（如：`vector-database`）
   - **Database Password**: 数据库密码（**请保存好！**）
   - **Region**: 选择离你最近的区域（推荐：`Northeast Asia (Tokyo)` 或 `Southeast Asia (Singapore)`）
   - **Plan**: 选择 **Free** 免费套餐

3. 点击 **Create new project**

### 2.4 等待项目创建

项目创建需要约 1-2 分钟，请耐心等待。

创建完成后，你会看到项目控制台页面。

---

## 第三步：获取密钥

### 3.1 进入设置页面

1. 在项目控制台左侧菜单，点击 **Settings**（齿轮图标）
2. 点击 **API** 选项

### 3.2 复制项目信息

在 **Configuration** 区域，你需要复制以下信息：

#### ① Project URL

```
Project URL: https://xxxxxxxxxxxxx.supabase.co
```

- 这是你的 `COZE_SUPABASE_URL`
- 点击右侧复制按钮 📋

#### ② anon public key

在 **Project API keys** 区域：

```
anon public: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

- 这是你的 `COZE_SUPABASE_ANON_KEY`
- 点击右侧复制按钮 📋
- 注意：这个密钥是公开的，可以在前端使用

### 3.3 保存密钥

**重要**：请妥善保存这两个密钥，稍后配置需要用到！

```
COZE_SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
COZE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## 第四步：创建数据库表

### 4.1 打开 SQL Editor

1. 在项目控制台左侧菜单，点击 **SQL Editor**
2. 点击右上角 **New query** 创建新查询

### 4.2 执行建表 SQL

复制以下 SQL 语句，粘贴到编辑器中：

```sql
-- ====================================
-- 向量数据库表创建脚本
-- ====================================

-- 1. 启用 pgvector 扩展（可选，用于向量索引）
CREATE EXTENSION IF NOT EXISTS vector;

-- 2. 创建文档表
CREATE TABLE IF NOT EXISTS vector_documents (
    id BIGSERIAL PRIMARY KEY,
    title TEXT,
    content TEXT NOT NULL,
    embedding JSONB,
    metadata_json JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 3. 创建索引（提升查询性能）
CREATE INDEX IF NOT EXISTS idx_vector_documents_created_at 
ON vector_documents(created_at DESC);

-- 4. 添加表注释
COMMENT ON TABLE vector_documents IS '向量文档表，存储文档内容和向量';
COMMENT ON COLUMN vector_documents.id IS '主键ID';
COMMENT ON COLUMN vector_documents.title IS '文档标题';
COMMENT ON COLUMN vector_documents.content IS '文档内容';
COMMENT ON COLUMN vector_documents.embedding IS '文档向量（JSONB格式）';
COMMENT ON COLUMN vector_documents.metadata_json IS '文档元数据';
COMMENT ON COLUMN vector_documents.created_at IS '创建时间';
COMMENT ON COLUMN vector_documents.updated_at IS '更新时间';
```

### 4.3 执行 SQL

1. 粘贴 SQL 后，点击右下角 **Run** 按钮（或按 `Ctrl + Enter`）
2. 看到 **Success** 提示，表示表创建成功

### 4.4 验证表创建

在左侧菜单点击 **Table Editor**，你应该能看到 `vector_documents` 表。

---

## 第五步：配置环境变量

### 5.1 复制环境变量模板

在你的项目目录中：

```bash
cp .env.example .env
```

### 5.2 编辑 .env 文件

打开 `.env` 文件，填入你的密钥：

```bash
# ====================
# Supabase 数据库配置
# ====================
COZE_SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
COZE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

# ====================
# 智谱 AI 配置
# ====================
ZHIPU_API_KEY=your-zhipu-api-key-here
```

**注意**：
- 将 `https://xxxxxxxxxxxxx.supabase.co` 替换为你的实际 URL
- 将 `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...` 替换为你的实际 Key
- 将 `your-zhipu-api-key-here` 替换为你的智谱 API Key

### 5.3 验证配置

运行以下命令验证配置：

```bash
python -c "
import os
from dotenv import load_dotenv
load_dotenv()

print('配置检查：')
print(f'COZE_SUPABASE_URL: {\"✅ 已配置\" if os.getenv(\"COZE_SUPABASE_URL\") else \"❌ 未配置\"}')
print(f'COZE_SUPABASE_ANON_KEY: {\"✅ 已配置\" if os.getenv(\"COZE_SUPABASE_ANON_KEY\") else \"❌ 未配置\"}')
print(f'ZHIPU_API_KEY: {\"✅ 已配置\" if os.getenv(\"ZHIPU_API_KEY\") else \"❌ 未配置\"}')
"
```

---

## 常见问题

### Q1: 忘记数据库密码怎么办？

**A**: 数据库密码用于连接 PostgreSQL，本项目使用 anon key，无需数据库密码。

如果需要重置：
1. 进入 Settings → Database
2. 点击 **Reset Database Password**

### Q2: 如何查看表中的数据？

**A**: 
1. 进入 Table Editor
2. 点击 `vector_documents` 表
3. 可以查看、编辑、删除数据

### Q3: 如何删除表重建？

**A**: 在 SQL Editor 中执行：

```sql
DROP TABLE IF EXISTS vector_documents;
```

然后重新执行第四步的建表 SQL。

### Q4: 如何查看 SQL 执行历史？

**A**: 
1. 进入 SQL Editor
2. 点击左侧 **History** 标签
3. 可以看到所有执行过的 SQL

### Q5: 免费套餐有什么限制？

**A**: 
- 数据库大小：500 MB
- 带宽：5 GB/月
- 文件存储：1 GB
- 并发连接：60 个

对于个人项目完全够用！

### Q6: 如何获取智谱 API Key？

**A**: 
1. 访问 [https://open.bigmodel.cn/](https://open.bigmodel.cn/)
2. 注册/登录账号
3. 进入控制台 → API 密钥
4. 创建或复制现有密钥

---

## 下一步

配置完成后，运行项目：

```bash
# 启动服务
python api_server.py
```

访问 http://localhost:8000 开始使用！

---

## 视频教程

如果需要更详细的视频教程，可以参考：
- [Supabase 官方文档](https://supabase.com/docs)
- [Supabase 快速开始](https://supabase.com/docs/guides/getting-started)

---

**恭喜！你已经完成了 Supabase 数据库的创建和配置！🎉**
