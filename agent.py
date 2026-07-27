# import operator
# import os
# import time

# from dotenv import load_dotenv

# load_dotenv()

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# from typing import Annotated, Literal
# from typing_extensions import TypedDict
# from langchain_community.vectorstores import FAISS
# from langchain_core.documents import Document
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
# from langchain_core.messages import AnyMessage, SystemMessage, ToolMessage
# from langchain_core.tools import tool
# from langchain_groq import ChatGroq
# from langgraph.graph import END, START, StateGraph

# class MessagesState(TypedDict):
#     messages: Annotated[list[AnyMessage],operator.add]
#     llm_calls: int

# @tool
# def add(a : int , b : int)->int:
#     """Add a and b.

#     Args:
#         a: first int
#         b: second int
#     """
#     return a + b

# @tool
# def multiply(a : int , b : int)->int:
#     """Multiply a and b.

#     Args:
#         a: first int
#         b: second int
#     """
#     return a * b

# @tool
# def divide(a : int , b : int)->int:
#     """Divide a by b.

#     Args:
#         a: first int
#         b: second int
#     """
#     return a / b

# @tool
# def search_docs(query:str)->str:
#     """Search the knowledge base for information about AI/ML concepts Langraph, RAG, embeddings, transformer, and related topics.

#     Args:
#         query: The search query describing what informatio you need
#     """
#     index_path = os.path.join(os.path.dirname(__file__),"faiss_index")
#     embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
#     vectorstore = FAISS.load_local(index_path,embeddings,allow_dangerous_deserialization=True)
#     docs = vectorstore.as_retriever(search_kwargs={"k":3}).invoke(query)
#     return "\n\n---\n\n".join(doc.page_content for doc in docs)

# tools = [add,multiply,divide,search_docs]
# tools_by_name = {t.name: t for t in tools}

# model = ChatGroq(
#     model="llama-3.3-70b-versatile",
#     temperature=0,
#     max_retries=2,
# )

# model_with_tools = model.bind_tools(
#     tools,
#     parallel_tool_calls=False,
# )


# def llm_calls(state: MessagesState)-> dict:
#     """LLM decides whether to call a tool or return a final answer."""
#     response = model_with_tools.invoke(
#         [SystemMessage(
#             content=(
#                 "You are a helpful AI/ML assistant. "
#                 "For any question about AI, ML, LangGraph, RAG, embeddings, transformers, "
#                 "or the knowledge base, call search_docs exactly once before answering. "
#                 "For arithmetic, use the arithmetic tools. "
#                 "Do not write tool-call syntax in normal text."
#         ))] + state["messages"]
#     )
#     return {
#         "messages": [response],
#         "llm_calls": state.get("llm_calls", 0) + 1,
#     }

# def tool_node(state: MessagesState)-> dict:
#     """Execute every tool call requested by the LLM."""
#     results = []
#     for tool_call in state["messages"][-1].tool_calls:
#         t = tools_by_name[tool_call["name"]]
#         observation = t.invoke(tool_call["args"])
#         results.append(ToolMessage(content=str(observation), tool_call_id=tool_call["id"]))
#     return {"messages": results}

# def should_continue(state: MessagesState)-> Literal["tool_node","__end__"]:
#     last = state["messages"][-1]
#     if hasattr(last, "tool_calls") and last.tool_calls:
#         return "tool_node"
#     return END

# # Build workflow
# workflow = StateGraph(MessagesState)

# workflow.add_node("llm_calls", llm_calls)
# workflow.add_node("tool_node", tool_node)

# workflow.set_entry_point("llm_calls")
# workflow.add_conditional_edges("llm_calls", should_continue, ["tool_node",END])
# workflow.add_edge("tool_node", "llm_calls")

# # Compile
# app = workflow.compile()

import os
import operator
from typing import Annotated

from dotenv import load_dotenv
load_dotenv()
from langchain_community.vectorstores import FAISS
from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

INDEX_DIR = os.path.join(os.path.dirname(__file__), "faiss_index")

class ChatState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    context: str

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

vectorstore = FAISS.load_local(
    INDEX_DIR,
    embeddings,
    allow_dangerous_deserialization=True,
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)

def retrieve(state: ChatState):
    question = state["messages"][-1].content
    docs = retriever.invoke(question)

    context = "\n\n---\n\n".join(
        f"Source: {doc.metadata.get('source', 'unknown')}\n{doc.page_content}"
        for doc in docs
    )

    return {"context": context}

def generate_answer(state: ChatState):
    prompt = f"""You are a helpful AI/ML assistant.

Answer the user's question using the knowledge-base context below.
If the context does not contain the answer, say so clearly.

Knowledge-base context:
{state["context"]}
"""

    response = model.invoke([
        SystemMessage(content=prompt),
        *state["messages"],
    ])

    return {"messages": [response]}

workflow = StateGraph(ChatState)

workflow.add_node("retrieve", retrieve)
workflow.add_node("generate_answer", generate_answer)

workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "generate_answer")
workflow.add_edge("generate_answer", END)

app = workflow.compile()