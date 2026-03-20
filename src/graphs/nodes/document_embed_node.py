from typing import List, Dict, Any
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import DocumentEmbedInput, DocumentEmbedOutput
from utils.embedding_client import get_embedding_client


def document_embed_node(
    state: DocumentEmbedInput,
    config: RunnableConfig,
    runtime: Runtime[Context]
) -> DocumentEmbedOutput:
    """
    title: 文档向量化
    desc: 使用智谱 Embedding-3 模型为文档生成向量
    integrations: 智谱 Embedding API
    """
    ctx = runtime.context
    
    if not state.documents:
        return DocumentEmbedOutput(
            documents_with_embeddings=[],
            embedding_count=0
        )
    
    try:
        client = get_embedding_client()
        
        # 提取文档内容用于向量化
        contents: List[str] = []
        for doc in state.documents:
            content = doc.get('content', '')
            if isinstance(content, str):
                contents.append(content)
            else:
                contents.append(str(content))
        
        # 批量生成向量（使用智谱 embedding-3 模型）
        embeddings: List[List[float]] = client.embed_texts(contents)
        
        # 合并文档和向量
        documents_with_embeddings: List[Dict[str, Any]] = []
        for i, doc in enumerate(state.documents):
            doc_with_embedding = dict(doc)
            if i < len(embeddings):
                doc_with_embedding['embedding'] = embeddings[i]
            documents_with_embeddings.append(doc_with_embedding)
        
        embedding_count: int = len(embeddings)
        
        return DocumentEmbedOutput(
            documents_with_embeddings=documents_with_embeddings,
            embedding_count=embedding_count
        )
        
    except Exception as e:
        # 返回空列表
        return DocumentEmbedOutput(
            documents_with_embeddings=[],
            embedding_count=0
        )
