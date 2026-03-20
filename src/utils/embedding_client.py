"""
智谱 Embedding 客户端封装
使用 embedding-3 模型进行文本向量化
"""
import os
from typing import List, Optional
from zhipuai import ZhipuAI


class ZhipuEmbeddingClient:
    """智谱 Embedding 客户端"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化客户端
        
        Args:
            api_key: 智谱 API Key，如果不提供则从环境变量 ZHIPU_API_KEY 读取
        """
        self.api_key = api_key or os.getenv("ZHIPU_API_KEY")
        if not self.api_key:
            raise ValueError("ZHIPU_API_KEY is not set. Please set it in environment variables.")
        
        self.client = ZhipuAI(api_key=self.api_key)
        self.model = "embedding-3"  # 使用 embedding-3 模型
    
    def embed_text(self, text: str) -> List[float]:
        """
        单个文本向量化
        
        Args:
            text: 要向量化的文本
        
        Returns:
            向量列表
        """
        response = self.client.embeddings.create(
            model=self.model,
            input=text,
        )
        return response.data[0].embedding
    
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """
        批量文本向量化
        
        Args:
            texts: 文本列表
        
        Returns:
            向量列表的列表
        """
        if not texts:
            return []
        
        response = self.client.embeddings.create(
            model=self.model,
            input=texts,
        )
        return [item.embedding for item in response.data]


# 全局客户端实例
_client: Optional[ZhipuEmbeddingClient] = None


def get_embedding_client() -> ZhipuEmbeddingClient:
    """获取全局 Embedding 客户端实例"""
    global _client
    if _client is None:
        _client = ZhipuEmbeddingClient()
    return _client
