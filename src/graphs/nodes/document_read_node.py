from typing import List, Dict, Any
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import DocumentReadInput, DocumentReadOutput
from storage.database.supabase_client import get_supabase_client


def document_read_node(
    state: DocumentReadInput,
    config: RunnableConfig,
    runtime: Runtime[Context]
) -> DocumentReadOutput:
    """
    title: 读取未向量化文档
    desc: 从数据库中读取未生成向量的文档
    integrations: Supabase数据库
    """
    ctx = runtime.context
    
    try:
        client = get_supabase_client()
        
        # 查询未向量化的文档（embedding字段为null）
        response = client.table('vector_documents') \
            .select('*') \
            .is_('embedding', 'null') \
            .execute()
        
        documents: List[Dict[str, Any]] = []
        if response.data:
            documents = response.data
        
        count: int = len(documents)
        
        return DocumentReadOutput(
            documents=documents,
            count=count
        )
        
    except Exception as e:
        # 返回空列表
        return DocumentReadOutput(
            documents=[],
            count=0
        )
