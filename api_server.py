import sys
import os

# 添加 src 目录到 Python 路径
src_dir = os.path.join(os.path.dirname(__file__), "src")
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from graphs.graph import vectorize_workflow, search_workflow, batch_vectorize_workflow
from graphs.state import VectorizeInput, SearchInput

app = FastAPI(
    title="向量数据库API",
    description="提供文档向量化和相似度检索功能",
    version="1.0.0"
)

# 挂载静态文件目录
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")


# ==================== API模型定义 ====================

class DocumentInput(BaseModel):
    """单个文档输入"""
    title: Optional[str] = Field(default=None, description="文档标题")
    content: str = Field(..., description="文档内容")
    metadata_json: Optional[Dict[str, Any]] = Field(default=None, description="文档元数据")


class VectorizeRequest(BaseModel):
    """向量化请求"""
    documents: List[DocumentInput] = Field(..., description="文档列表")
    auto_vectorize: bool = Field(default=True, description="是否自动向量化")


class VectorizeResponse(BaseModel):
    """向量化响应"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(default="", description="处理消息")
    vectorized_count: int = Field(default=0, description="已向量化的文档数量")


class SearchRequest(BaseModel):
    """检索请求"""
    query: str = Field(..., description="查询文本")
    top_k: int = Field(default=5, description="返回结果数量")
    min_score: Optional[float] = Field(default=None, description="最低相似度阈值(0-1)")


class SearchResult(BaseModel):
    """单个检索结果"""
    id: int = Field(..., description="文档ID")
    title: Optional[str] = Field(default=None, description="文档标题")
    content: str = Field(..., description="文档内容")
    similarity: float = Field(..., description="相似度分数(0-1)")
    similarity_percent: str = Field(default="", description="相似度百分比")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="文档元数据")


class SearchResponse(BaseModel):
    """检索响应"""
    results: List[SearchResult] = Field(default=[], description="检索结果列表")
    query: str = Field(..., description="原始查询")


# ==================== 页面路由 ====================

@app.get("/")
async def root():
    """根路径 - 跳转到上传页面"""
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {
        "message": "向量数据库API服务",
        "endpoints": {
            "/upload.html": "GET - 文档上传页面",
            "/search.html": "GET - 文档检索页面",
            "/vectorize": "POST - 向量化文档",
            "/search": "POST - 检索相似文档",
            "/batch-vectorize": "POST - 批量向量化未处理的文档",
            "/docs": "GET - API文档"
        }
    }


@app.get("/upload.html")
async def upload_page():
    """上传页面"""
    upload_path = os.path.join(static_dir, "upload.html")
    if os.path.exists(upload_path):
        return FileResponse(upload_path)
    raise HTTPException(status_code=404, detail="Page not found")


@app.get("/search.html")
async def search_page():
    """检索页面"""
    search_path = os.path.join(static_dir, "search.html")
    if os.path.exists(search_path):
        return FileResponse(search_path)
    raise HTTPException(status_code=404, detail="Page not found")


# ==================== API端点 ====================

@app.post("/vectorize", response_model=VectorizeResponse)
async def vectorize_documents(request: VectorizeRequest):
    """
    向量化文档
    
    接收文档列表，存储到数据库中。
    - auto_vectorize=true: 立即进行向量化
    - auto_vectorize=false: 仅存储文档，稍后批量向量化
    """
    try:
        # 转换为字典列表
        documents = [doc.dict() for doc in request.documents]
        
        # 调用向量化工作流
        result = vectorize_workflow.invoke(
            VectorizeInput(
                documents=documents,
                auto_vectorize=request.auto_vectorize
            )
        )
        
        return VectorizeResponse(
            success=result.success,
            message=result.message,
            vectorized_count=result.vectorized_count
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/search", response_model=SearchResponse)
async def search_documents(request: SearchRequest):
    """
    检索相似文档
    
    接收查询文本，返回最相似的文档列表。
    - top_k: 返回结果数量（默认5）
    - min_score: 最低相似度阈值，范围0-1（可选）
    """
    try:
        # 调用检索工作流
        result = search_workflow.invoke(
            SearchInput(
                query=request.query,
                top_k=request.top_k,
                min_score=request.min_score
            )
        )
        
        # 转换结果格式
        results = [
            SearchResult(
                id=r.id,
                title=r.title,
                content=r.content,
                similarity=r.similarity,
                similarity_percent=r.similarity_percent,
                metadata=r.metadata
            )
            for r in result.results
        ]
        
        return SearchResponse(
            results=results,
            query=result.query
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/batch-vectorize")
async def batch_vectorize():
    """
    批量向量化
    
    自动处理数据库中未向量化的文档。
    读取所有embedding为null的文档，生成向量并更新。
    """
    try:
        # 调用批量向量化工作流
        result = batch_vectorize_workflow.invoke({})
        
        return {
            "success": result.success,
            "stored_count": result.stored_count,
            "message": f"成功向量化并存储{result.stored_count}条文档"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
