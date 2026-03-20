from typing import List, Dict, Any
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import VectorStoreInput, VectorStoreOutput
from storage.database.supabase_client import get_supabase_client


def vector_store_node(
    state: VectorStoreInput,
    config: RunnableConfig,
    runtime: Runtime[Context]
) -> VectorStoreOutput:
    """
    title: 存储向量到数据库
    desc: 将生成的向量更新到数据库中
    integrations: Supabase数据库
    """
    ctx = runtime.context
    
    if not state.documents_with_embeddings:
        return VectorStoreOutput(
            success=False,
            stored_count=0
        )
    
    try:
        client = get_supabase_client()
        
        stored_count: int = 0
        
        # 批量更新文档的向量
        for doc in state.documents_with_embeddings:
            doc_id = doc.get('id')
            embedding = doc.get('embedding')
            
            if doc_id and embedding:
                response = client.table('vector_documents') \
                    .update({'embedding': embedding}) \
                    .eq('id', doc_id) \
                    .execute()
                
                if response.data:
                    stored_count += 1
        
        success: bool = stored_count > 0
        
        return VectorStoreOutput(
            success=success,
            stored_count=stored_count
        )
        
    except Exception as e:
        return VectorStoreOutput(
            success=False,
            stored_count=0
        )
