from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


# ==================== 全局状态定义 ====================

class GlobalState(BaseModel):
    """全局状态定义"""
    documents: List[Dict[str, Any]] = Field(default=[], description="文档列表")
    embeddings: List[List[float]] = Field(default=[], description="向量列表")
    search_results: List[Dict[str, Any]] = Field(default=[], description="检索结果")


# ==================== 图的输入输出定义 ====================

class VectorizeInput(BaseModel):
    """向量化工作流的输入"""
    documents: List[Dict[str, Any]] = Field(..., description="需要向量化的文档列表")
    auto_vectorize: bool = Field(default=True, description="是否自动向量化")


class VectorizeOutput(BaseModel):
    """向量化工作流的输出"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(default="", description="处理消息")
    vectorized_count: int = Field(default=0, description="已向量化的文档数量")


class SearchInput(BaseModel):
    """检索工作流的输入"""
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


class SearchOutput(BaseModel):
    """检索工作流的输出"""
    results: List[SearchResult] = Field(default=[], description="检索结果列表")
    query: str = Field(..., description="原始查询")


# ==================== 节点输入输出定义 ====================

# 文档读取节点
class DocumentReadInput(BaseModel):
    """文档读取节点的输入"""
    pass


class DocumentReadOutput(BaseModel):
    """文档读取节点的输出"""
    documents: List[Dict[str, Any]] = Field(default=[], description="读取的文档列表")
    count: int = Field(default=0, description="文档数量")


# 文档向量化节点
class DocumentEmbedInput(BaseModel):
    """文档向量化节点的输入"""
    documents: List[Dict[str, Any]] = Field(..., description="需要向量化的文档列表")


class DocumentEmbedOutput(BaseModel):
    """文档向量化节点的输出"""
    documents_with_embeddings: List[Dict[str, Any]] = Field(default=[], description="带向量的文档列表")
    embedding_count: int = Field(default=0, description="向量数量")


# 向量存储节点
class VectorStoreInput(BaseModel):
    """向量存储节点的输入"""
    documents_with_embeddings: List[Dict[str, Any]] = Field(..., description="带向量的文档列表")


class VectorStoreOutput(BaseModel):
    """向量存储节点的输出"""
    success: bool = Field(..., description="是否成功")
    stored_count: int = Field(default=0, description="存储数量")


# 查询向量化节点
class QueryEmbedInput(BaseModel):
    """查询向量化节点的输入"""
    query: str = Field(..., description="查询文本")
    top_k: int = Field(default=5, description="返回结果数量")
    min_score: Optional[float] = Field(default=None, description="最低相似度阈值(0-1)")


class QueryEmbedOutput(BaseModel):
    """查询向量化节点的输出"""
    query_embedding: List[float] = Field(..., description="查询向量")
    top_k: int = Field(default=5, description="返回结果数量")
    min_score: Optional[float] = Field(default=None, description="最低相似度阈值(0-1)")


# 向量检索节点
class VectorSearchInput(BaseModel):
    """向量检索节点的输入"""
    query_embedding: List[float] = Field(..., description="查询向量")
    top_k: int = Field(default=5, description="返回结果数量")
    min_score: Optional[float] = Field(default=None, description="最低相似度阈值(0-1)")


class VectorSearchOutput(BaseModel):
    """向量检索节点的输出"""
    results: List[SearchResult] = Field(default=[], description="检索结果列表")
