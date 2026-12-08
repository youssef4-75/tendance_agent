# Agentic Travel Planner (MCP)

![Agentic Travel Planner app](screenshot.png)
<!-- PLACEHOLDER: save the app screenshot as screenshot.png in this folder -->

This Streamlit app sends your trip description to a LangChain agent powered by Groq, which can call the `estimate_budget` tool from an MCP server running locally on port 3333 and replies with a travel plan.

To run it, add your Groq key to `.env` as `GROK_API_KEY`, then run these commands.

```bash
pip install -r requirements.txt

# Terminal 1 — MCP server
python -m _mcp.calculator-mcp.__main__

# Terminal 2 — app
streamlit run app.py
```

You can get a free Groq API key by creating an account at https://console.groq.com, opening the API Keys page, and creating a new key.
