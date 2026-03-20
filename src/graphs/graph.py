from langgraph.graph import StateGraph, END
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime

from graphs.state import (
    GlobalState,
    VectorizeInput,
    VectorizeOutput,
    SearchInput,
    SearchOutput,
    DocumentReadInput,
    DocumentReadOutput,
    DocumentEmbedInput,
    DocumentEmbedOutput,
    VectorStoreInput,
    VectorStoreOutput,
    QueryEmbedInput,
    QueryEmbedOutput,
    VectorSearchInput,
    VectorSearchOutput
)

from graphs.nodes.document_read_node import document_read_node
from graphs.nodes.document_embed_node import document_embed_node
from graphs.nodes.vector_store_node import vector_store_node
from graphs.nodes.query_embed_node import query_embed_node
from graphs.nodes.vector_search_node import vector_search_node
from graphs.nodes.api_service_node import api_vectorize_node


# ==================== 向量化工作流 ====================

vectorize_builder = StateGraph(
    GlobalState,
    input_schema=VectorizeInput,
    output_schema=VectorizeOutput
)

# 添加节点
vectorize_builder.add_node("api_vectorize", api_vectorize_node)

# 设置入口和出口
vectorize_builder.set_entry_point("api_vectorize")
vectorize_builder.add_edge("api_vectorize", END)

# 编译向量化工作流
vectorize_workflow = vectorize_builder.compile()


# ==================== 批量向量化工作流 ====================

batch_vectorize_builder = StateGraph(
    GlobalState,
    input_schema=DocumentReadInput,
    output_schema=VectorStoreOutput
)

# 添加节点
batch_vectorize_builder.add_node("document_read", document_read_node)
batch_vectorize_builder.add_node("document_embed", document_embed_node)
batch_vectorize_builder.add_node("vector_store", vector_store_node)

# 设置流程
batch_vectorize_builder.set_entry_point("document_read")
batch_vectorize_builder.add_edge("document_read", "document_embed")
batch_vectorize_builder.add_edge("document_embed", "vector_store")
batch_vectorize_builder.add_edge("vector_store", END)

# 编译批量向量化工作流
batch_vectorize_workflow = batch_vectorize_builder.compile()


# ==================== 检索工作流 ====================

search_builder = StateGraph(
    GlobalState,
    input_schema=SearchInput,
    output_schema=SearchOutput
)

# 添加节点
search_builder.add_node("query_embed", query_embed_node)
search_builder.add_node("vector_search", vector_search_node)

# 设置流程
search_builder.set_entry_point("query_embed")
search_builder.add_edge("query_embed", "vector_search")
search_builder.add_edge("vector_search", END)

# 编译检索工作流
search_workflow = search_builder.compile()


# ==================== 主图（保留用于测试） ====================

main_builder = StateGraph(
    GlobalState,
    input_schema=VectorizeInput,
    output_schema=VectorizeOutput
)

main_builder.add_node("api_vectorize", api_vectorize_node)
main_builder.set_entry_point("api_vectorize")
main_builder.add_edge("api_vectorize", END)

main_graph = main_builder.compile()
