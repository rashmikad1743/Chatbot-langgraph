import streamlit as st
from graph import chat_graph

st.set_page_config(page_title="LangGraph Chatbot", page_icon="🤖")

st.title("🤖 Simple LangGraph Chatbot")
st.caption("Powered by Groq + LLaMA-3")

# Session state for chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # LangGraph call
    result = chat_graph.invoke(
        {"user_input": user_input}
    )

    bot_reply = result["bot_response"]

    # Show bot message
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
