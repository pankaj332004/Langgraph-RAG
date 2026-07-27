# import streamlit as st
# from langchain_core.messages import AIMessage, HumanMessage

# from agent import app

# st.set_page_config(
#     page_title="LangGraph RAG Chatbot",
#     page_icon="🤖",
# )

# st.title("🤖 LangGraph RAG Chatbot")

# # Store chat history
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # Display previous messages
# for msg in st.session_state.messages:
#     with st.chat_message(msg["role"]):
#         st.markdown(msg["content"])

# # Chat input
# if prompt := st.chat_input("Ask me anything..."):

#     # Display user message
#     st.session_state.messages.append({"role": "user", "content": prompt})

#     with st.chat_message("user"):
#         st.markdown(prompt)

#     # Build full message history for the agent
#     langchain_messages = []
#     for msg in st.session_state.messages:
#         if msg["role"] == "user":
#             langchain_messages.append(HumanMessage(content=msg["content"]))
#         else:
#             langchain_messages.append(AIMessage(content=msg["content"]))

#     # Call LangGraph
#     with st.chat_message("assistant"):
#         with st.spinner("Thinking..."):
#             try:
#                 result = app.invoke(
#                     {
#                         "messages": langchain_messages,
#                         "context": "",
#                     }
#                 )

#                 response = result["messages"][-1].content
#             except Exception as e:
#                 response = f"⚠️ Sorry, something went wrong. Please try again.\n\n**Error:** {type(e).__name__}: {e}"

#             st.markdown(response)

#     # Save assistant response
#     st.session_state.messages.append(
#         {"role": "assistant", "content": response}
#     )


import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from agent import app


st.set_page_config(
    page_title="KnowledgeNest AI",
    page_icon="🤖",
    layout="wide",
)

# Custom styling
st.markdown(
    """
    <style>
        .stApp {
            background: radial-gradient(circle at top left, #e0e7ff 0%, #f8fafc 42%, #eef2ff 100%);
        }

        .block-container {
            max-width: 950px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .hero {
            padding: 2rem;
            border-radius: 24px;
            color: white;
            background: linear-gradient(135deg, #312e81, #4f46e5, #7c3aed);
            box-shadow: 0 16px 35px rgba(79, 70, 229, 0.25);
            margin-bottom: 1.5rem;
        }

        .hero h1 {
            margin: 0;
            font-size: 2.3rem;
        }

        .hero p {
            margin: 0.6rem 0 0;
            font-size: 1.05rem;
            opacity: 0.9;
        }

        .badge {
            display: inline-block;
            padding: 0.35rem 0.75rem;
            margin-top: 1rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.18);
            font-size: 0.85rem;
        }

        [data-testid="stChatMessage"] {
            border-radius: 16px;
            padding: 0.7rem 0.9rem;
            margin-bottom: 0.75rem;
            background: rgba(255, 255, 255, 0.72);
            border: 1px solid rgba(99, 102, 241, 0.13);
        }

        .stButton > button {
            border-radius: 12px;
            border: 1px solid #c7d2fe;
            color: #3730a3;
            background: white;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            color: white;
            background: #4f46e5;
            border-color: #4f46e5;
        }
                [data-testid="stChatMessageContent"] {
            color: #1e293b !important;
            font-size: 1rem;
        }

        [data-testid="stChatMessage"] {
            color: #1e293b !important;
        }

        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            background: #e0e7ff !important;
            border: 1px solid #a5b4fc !important;
        }

        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
            background: #ffffff !important;
            border: 1px solid #e2e8f0 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Session state: stores user and chatbot messages
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.title("⚙️ Chat settings")
    st.caption("Your chatbot searches the local FAISS knowledge base before answering.")

    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.subheader("How it works")
    st.markdown(
        """
        1. You ask a question  
        2. FAISS finds relevant documents  
        3. The LLM creates an answer using the context  
        """
    )

    st.divider()
    st.caption("Built with LangGraph, FAISS, Groq, and Streamlit.")

# Header
st.markdown(
    """
    <div class="hero">
        <h1>🤖 KnowledgeNest AI</h1>
        <p>Your document-powered AI learning assistant.</p>
        <span class="badge">✨ LangGraph + RAG + FAISS</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# Suggested questions, shown only before conversation begins
selected_question = None

if not st.session_state.chat_history:
    st.subheader("Try asking")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("What is RAG?", use_container_width=True):
            selected_question = "What is RAG?"

    with col2:
        if st.button("Explain embeddings", use_container_width=True):
            selected_question = "Explain embeddings in machine learning."

    with col3:
        if st.button("What is LangGraph?", use_container_width=True):
            selected_question = "What is LangGraph and why is it useful?"

    st.divider()

# Display all existing messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept either a typed question or a suggested question
typed_question = st.chat_input("Ask a question about AI, ML, RAG, or LangGraph...")
user_question = typed_question or selected_question

if user_question:
    # Save and display user message
    st.session_state.chat_history.append(
        {"role": "user", "content": user_question}
    )

    with st.chat_message("user"):
        st.markdown(user_question)

    # Convert Streamlit history into LangChain message objects
    langchain_messages = []

    for message in st.session_state.chat_history:
        if message["role"] == "user":
            langchain_messages.append(
                HumanMessage(content=message["content"])
            )
        else:
            langchain_messages.append(
                AIMessage(content=message["content"])
            )

    # Call your LangGraph RAG application
    with st.chat_message("assistant"):
        with st.spinner("Searching the knowledge base..."):
            try:
                result = app.invoke(
                    {
                        "messages": langchain_messages,
                        "context": "",
                    }
                )

                assistant_answer = result["messages"][-1].content

            except Exception as error:
                assistant_answer = (
                    "⚠️ I could not generate an answer right now.\n\n"
                    f"**Error:** {type(error).__name__}: {error}"
                )

        st.markdown(assistant_answer)

    # Save chatbot answer
    st.session_state.chat_history.append(
        {"role": "assistant", "content": assistant_answer}
    )