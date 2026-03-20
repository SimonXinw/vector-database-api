import numpy as np
from typing import List, Dict, Any, Optional
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import VectorSearchInput, VectorSearchOutput, SearchResult
from storage.database.supabase_client import get_supabase_client


def vector_search_node(
    state: VectorSearchInput,
    config: RunnableConfig,
    runtime: Runtime[Context]
) -> VectorSearchOutput:
    """
    title: 向量检索
    desc: 根据查询向量进行相似度搜索
    integrations: Supabase数据库
    """
    ctx = runtime.context
    
    if not state.query_embedding:
        return VectorSearchOutput(results=[])
    
    try:
        client = get_supabase_client()
        
        # 查询所有已向量化的文档
        response = client.table('vector_documents') \
            .select('*') \
            .not_.is_('embedding', 'null') \
            .execute()
        
        if not response.data:
            return VectorSearchOutput(results=[])
        
        # 计算相似度
        query_vec = np.array(state.query_embedding)
        similarities: List[tuple] = []
        
        for doc in response.data:
            # 类型检查
            if not isinstance(doc, dict):
                continue
                
            doc_embedding = doc.get('embedding')
            if doc_embedding and isinstance(doc_embedding, list):
                doc_vec = np.array(doc_embedding)
                
                # 计算余弦相似度
                similarity = float(
                    np.dot(query_vec, doc_vec) / 
                    (np.linalg.norm(query_vec) * np.linalg.norm(doc_vec))
                )
                
                similarities.append((doc, similarity))
        
        # 按相似度排序
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        # 返回top_k结果
        top_k: int = state.top_k
        min_score: Optional[float] = state.min_score
        results: List[SearchResult] = []
        
        for doc, sim in similarities[:top_k]:
            # 过滤低于阈值的结果
            if min_score is not None and sim < min_score:
                continue
            
            # doc是dict类型
            doc_id = doc.get('id', 0) if isinstance(doc.get('id', 0), int) else 0
            doc_title = doc.get('title') if isinstance(doc.get('title'), (str, type(None))) else None
            doc_content = doc.get('content', '') if isinstance(doc.get('content', ''), str) else ''
            doc_metadata = doc.get('metadata_json') if isinstance(doc.get('metadata_json'), (dict, type(None))) else None
            
            result = SearchResult(
                id=doc_id,
                title=doc_title,
                content=doc_content,
                similarity=sim,
                similarity_percent=f"{sim * 100:.2f}%",
                metadata=doc_metadata
            )
            results.append(result)
        
        return VectorSearchOutput(results=results)
        
    except Exception as e:
        return VectorSearchOutput(results=[])
