# 项目概述
- **名称**: 向量数据库API服务
- **功能**: 提供文档向量化和相似度检索功能，支持通过HTTP API和Web界面进行访问

## 核心功能

1. **文档上传与切片**：通过Web界面拖拽上传文档，支持自定义切片策略
2. **文档向量化**：自动生成文档向量，支持即时和批量两种模式
3. **向量检索**：基于语义相似度搜索，支持结果过滤和评分

## Web界面

### 文档上传页面 (`/upload.html`)
- 支持拖拽上传 TXT、MD、JSON 格式文件
- 支持自定义切片参数：
  - 换行符切片：支持多个换行符（如 `\n\n`, `\n`）
  - 字符数切片：按指定字符数切片
  - 重叠字符：切片间的重叠字符数
- 支持自动向量化选项

### 文档检索页面 (`/search.html`)
- 实时语义搜索
- 可配置参数：
  - Top K：返回结果数量（默认5）
  - 最低相似度：过滤低分结果（0-1）
  - 高亮匹配：高亮显示关键词
- 显示匹配度百分比

## 节点清单

| 节点名 | 文件位置 | 类型 | 功能描述 | 分支逻辑 | 配置文件 |
|-------|---------|------|---------|---------|---------|
| document_read_node | `nodes/document_read_node.py` | task | 读取未向量化的文档 | - | - |
| document_embed_node | `nodes/document_embed_node.py` | task | 为文档生成向量 | - | - |
| vector_store_node | `nodes/vector_store_node.py` | task | 存储向量到数据库 | - | - |
| query_embed_node | `nodes/query_embed_node.py` | task | 将查询文本转换为向量 | - | - |
| vector_search_node | `nodes/vector_search_node.py` | task | 执行向量相似度搜索 | - | - |
| api_vectorize_node | `nodes/api_service_node.py` | task | API接口：文档向量化 | - | - |

**类型说明**: task(任务节点)

## 工作流清单

| 工作流名 | 文件位置 | 功能描述 | 节点流程 |
|-------|---------|------|---------|
| vectorize_workflow | `graphs/graph.py` | 文档向量化工作流 | api_vectorize |
| batch_vectorize_workflow | `graphs/graph.py` | 批量向量化工作流 | document_read -> document_embed -> vector_store |
| search_workflow | `graphs/graph.py` | 向量检索工作流 | query_embed -> vector_search |

## 数据库表结构

### vector_documents表
存储文档内容和向量数据

| 字段名 | 类型 | 说明 |
|-------|------|------|
| id | Integer | 主键 |
| title | String(500) | 文档标题 |
| content | Text | 文档内容 |
| embedding | JSON | 文档向量 |
| metadata_json | JSON | 文档元数据（包含切片信息） |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

## 技能使用

- **Supabase数据库**：所有节点使用Supabase进行数据存储和检索
- **智谱 Embedding API**：document_embed_node和query_embed_node使用智谱 Embedding-3 模型生成向量
  - 模型：embedding-3
  - SDK：zhipuai
  - 配置：需要设置环境变量 ZHIPU_API_KEY

## API端点

### 1. 向量化文档
- **路径**: `POST /vectorize`
- **请求体**:
  ```json
  {
    "documents": [
      {
        "title": "文档标题",
        "content": "文档内容",
        "metadata_json": {"key": "value"}
      }
    ],
    "auto_vectorize": true
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "message": "成功插入2条文档",
    "vectorized_count": 2
  }
  ```

### 2. 检索相似文档
- **路径**: `POST /search`
- **请求体**:
  ```json
  {
    "query": "查询文本",
    "top_k": 5,
    "min_score": 0.5
  }
  ```
- **响应**:
  ```json
  {
    "results": [
      {
        "id": 1,
        "title": "文档标题",
        "content": "文档内容",
        "similarity": 0.95,
        "similarity_percent": "95.00%",
        "metadata": {"key": "value"}
      }
    ],
    "query": "查询文本"
  }
  ```

### 3. 批量向量化
- **路径**: `POST /batch-vectorize`
- **功能**: 自动处理数据库中未向量化的文档

## 文档切片功能

### 切片参数说明

1. **换行符切片**
   - 支持多个换行符，用英文逗号分隔
   - 示例：`\n\n, \n` 表示先按双换行切片，再按单换行切片
   - 支持转义字符：`\n` (换行), `\t` (制表符), `\r` (回车)

2. **字符数切片**
   - 按指定字符数进行切片
   - 适用于长文档
   - 示例：500 表示每500个字符切一片

3. **重叠字符**
   - 切片之间的重叠字符数
   - 用于保持上下文连贯性
   - 示例：50 表示相邻切片有50个字符重叠

### 切片流程
```
原始文档
  ↓
换行符切片（如果配置）
  ↓
字符数切片（如果配置）
  ↓
生成切片列表
  ↓
添加元数据（来源文件、切片索引等）
```

## 搜索功能增强

### 相似度阈值过滤
- min_score 参数范围：0-1
- 示例：min_score=0.5 表示只返回相似度大于0.5的结果
- 不设置则返回所有结果

### 匹配度评分
- similarity：相似度分数（0-1）
- similarity_percent：相似度百分比字符串（如 "95.00%"）
- 基于余弦相似度计算

### 高亮显示
- 在Web界面中可选择高亮匹配关键词
- 自动识别查询词并高亮显示

## 使用示例

### 启动API服务
```bash
python api_server.py
```

### 访问Web界面
- 文档上传：http://localhost:8000/upload.html
- 文档检索：http://localhost:8000/search.html
- API文档：http://localhost:8000/docs

### 通过API上传文档
```python
import requests

# 上传文档（自动切片在Web界面完成）
response = requests.post(
    "http://localhost:8000/vectorize",
    json={
        "documents": [
            {
                "title": "机器学习基础",
                "content": "机器学习是人工智能的一个分支...",
                "metadata_json": {"category": "AI"}
            }
        ],
        "auto_vectorize": True
    }
)
print(response.json())
```

### 通过API检索文档
```python
import requests

# 检索相似文档（过滤低分结果）
response = requests.post(
    "http://localhost:8000/search",
    json={
        "query": "什么是机器学习？",
        "top_k": 5,
        "min_score": 0.5
    }
)
print(response.json())
```

## 配置说明

### 环境变量
需要配置以下环境变量：
- `COZE_SUPABASE_URL`: Supabase数据库URL
- `COZE_SUPABASE_ANON_KEY`: Supabase匿名密钥
- `ZHIPU_API_KEY`: 智谱AI API密钥（用于Embedding向量化）

### 数据库配置
数据库表结构定义在 `src/storage/database/shared/model.py`

### 向量模型
默认使用 `doubao-embedding-vision-251215` 模型生成向量

## 文件结构
```
.
├── api_server.py              # FastAPI服务入口
├── static/                    # Web界面
│   ├── index.html            # 首页（跳转到上传页）
│   ├── upload.html           # 文档上传页面
│   └── search.html           # 文档检索页面
├── src/
│   ├── graphs/
│   │   ├── state.py           # 状态定义
│   │   ├── graph.py           # 工作流编排
│   │   └── nodes/             # 节点实现
│   │       ├── document_read_node.py
│   │       ├── document_embed_node.py
│   │       ├── vector_store_node.py
│   │       ├── query_embed_node.py
│   │       ├── vector_search_node.py
│   │       └── api_service_node.py
│   └── storage/
│       └── database/
│           ├── supabase_client.py    # Supabase客户端
│           └── shared/
│               └── model.py          # 数据库模型
└── AGENTS.md                  # 项目文档
```

## 最佳实践

### 文档切片建议
- 短文档（< 500字符）：不切片或使用换行符切片
- 中等文档（500-2000字符）：使用字符数切片，设置重叠50-100字符
- 长文档（> 2000字符）：使用字符数切片500-1000，重叠100字符

### 搜索参数建议
- top_k：5-10 条结果较合适
- min_score：0.3-0.5 可获得较相关结果
- 高质量数据可设置更高阈值（0.6-0.7）

### 性能优化
- 批量上传时建议关闭自动向量化
- 使用 `/batch-vectorize` 在后台批量处理
- 定期清理低质量文档
