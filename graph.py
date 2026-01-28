from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq

# 1️⃣ Define state
class ChatState(TypedDict):
    user_input: str
    bot_response: str

# 2️⃣ Load LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.4
)

# 3️⃣ Node function
def chatbot_node(state: ChatState):
    response = llm.invoke(state["user_input"])
    return {"bot_response": response.content}

# 4️⃣ Build graph
graph = StateGraph(ChatState)

graph.add_node("chatbot", chatbot_node)
graph.set_entry_point("chatbot")
graph.add_edge("chatbot", END)

# 5️⃣ Compile graph
chat_graph = graph.compile()
