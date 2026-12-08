import os

import streamlit as st
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI

load_dotenv()


import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

MCP_CONFIG = {
    "mcpServers": {
        "calculator": {
            "url": "http://127.0.0.1:3333/mcp"
        }
    }
}




client = MultiServerMCPClient(
    {name: {**cfg, "transport": "streamable_http"}
     for name, cfg in MCP_CONFIG["mcpServers"].items()}
)
tools = asyncio.run(client.get_tools())



if not os.getenv("MISTRAL_API_KEY"):
    raise RuntimeError("MISTRAL_API_KEY is not set. Add it to your .env file.")

llm = ChatMistralAI(
    model=os.getenv("MISTRAL_MODEL", "mistral-small-latest"),
    mistral_api_key=os.getenv("MISTRAL_API_KEY"),
)

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        "You are a travel planning agent. "
        "You can search destinations, estimate budgets, and propose itineraries. "
        "Use tools when needed."
    ),
)

def run_travel_agent(user_request: str):
    response = agent.invoke({"messages": [{"role": "user", "content": user_request}]})
    return response["messages"][-1].content

  

st.title (" Agentic Travel Planner ( MCP )")
query = st.text_input (" Describe your trip ")
if st.button(" Plan My Trip ") :

    output = run_travel_agent (query)
    st.subheader("Travel Plan")
    st.write(output)
