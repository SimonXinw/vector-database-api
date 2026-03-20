from typing import List, Dict, Any, Optional
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import VectorizeInput, VectorizeOutput
from storage.database.supabase_client import get_supabase_client


def api_vectorize_node(
    state: VectorizeInput,
    config: RunnableConfig,
    runtime: Runtime[Context]
) -> VectorizeOutput:
    """
    title: API文档向量化
    desc: 接收文档列表，插入数据库并返回结果
    integrations: Supabase数据库
    """
    ctx = runtime.context
    
    if not state.documents:
        return VectorizeOutput(
            success=False,
            message="文档列表为空",
            vectorized_count=0
        )
    
    try:
        client = get_supabase_client()
        
        # 插入文档到数据库
        response = client.table('vector_documents') \
            .insert(state.documents) \
            .execute()
        
        if response.data:
            count: int = len(response.data)
            return VectorizeOutput(
                success=True,
                message=f"成功插入{count}条文档",
                vectorized_count=count
            )
        else:
            return VectorizeOutput(
                success=False,
                message="插入失败",
                vectorized_count=0
            )
            
    except Exception as e:
        return VectorizeOutput(
            success=False,
            message=f"插入失败: {str(e)}",
            vectorized_count=0
        )
