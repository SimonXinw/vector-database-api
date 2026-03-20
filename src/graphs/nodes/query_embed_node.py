from typing import List, Optional
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import QueryEmbedInput, QueryEmbedOutput
from utils.embedding_client import get_embedding_client


def query_embed_node(
    state: QueryEmbedInput,
    config: RunnableConfig,
    runtime: Runtime[Context]
) -> QueryEmbedOutput:
    """
    title: 查询向量化
    desc: 使用智谱 Embedding-3 模型将查询文本转换为向量
    integrations: 智谱 Embedding API
    """
    ctx = runtime.context
    
    try:
        client = get_embedding_client()
        
        # 生成查询向量
        query_embedding: List[float] = client.embed_text(state.query)
        
        return QueryEmbedOutput(
            query_embedding=query_embedding,
            top_k=state.top_k,
            min_score=state.min_score
        )
        
    except Exception as e:
        # 返回空向量
        return QueryEmbedOutput(
            query_embedding=[],
            top_k=state.top_k,
            min_score=state.min_score
        )
