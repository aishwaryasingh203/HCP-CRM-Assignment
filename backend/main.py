from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Annotated, List
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_groq import ChatGroq
from langchain_core.tools import tool
import mysql.connector

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# MySQL Database Setup
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="database", 
    database="crm_db"
)
cursor = db.cursor()

# Groq Setup
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key="YOUR_GROQ_API_KEY_HERE")

@tool
def log_interaction(details: str):
    """
    Use this tool to log an interaction with a Healthcare Professional (HCP) into the database.
    Input should be a string describing the interaction details.
    """
    try:
        query = "INSERT INTO interactions (details) VALUES (%s)"
        cursor.execute(query, (details,))
        db.commit()
        return f"✅ Success: Logged '{details}' to database."
    except Exception as e:
        return f"Error: {str(e)}"

tools = [log_interaction]
llm_with_tools = llm.bind_tools(tools)

class State(TypedDict):
    messages: Annotated[List, add_messages]

def chatbot(state: State):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

# LangGraph Setup
graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools))
graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", tools_condition)
graph_builder.add_edge("tools", "chatbot")
graph = graph_builder.compile()

@app.post("/chat")
async def chat(payload: dict):
    user_message = payload.get("message")
    if not user_message:
        return {"reply": "Error: No message received"}

    try:
        result = graph.invoke({"messages": [("user", user_message)]})
        last_message = result["messages"][-1]
        content = last_message.content if hasattr(last_message, 'content') else str(last_message)
        return {"reply": content}
    except Exception as e:
        return {"reply": f"Internal Server Error: {str(e)}"}