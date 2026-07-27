import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from agent import app

st.set_page_config(
    page_title="LangGraph RAG Chatbot",
    page_icon="🤖",
)

st.title("🤖 LangGraph RAG Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):

    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Build full message history for the agent
    langchain_messages = []
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            langchain_messages.append(HumanMessage(content=msg["content"]))
        else:
            langchain_messages.append(AIMessage(content=msg["content"]))

    # Call LangGraph
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = app.invoke(
                    {
                        "messages": langchain_messages,
                        "context": "",
                    }
                )

                response = result["messages"][-1].content
            except Exception as e:
                response = f"⚠️ Sorry, something went wrong. Please try again.\n\n**Error:** {type(e).__name__}: {e}"

            st.markdown(response)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
