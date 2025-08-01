from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
import asyncio

import os
from dotenv import load_dotenv

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mcp_math_server.py"], ## Ensure Correct Absolute Path
                "transport": "stdio"
            },
            "weather": {
                "url": "http://localhost:8000/mcp",  ## Ensure Server Is Running Here
                "transport": "streamable-http"
            }
        }
    )

    tools = await client.get_tools()

    llm = ChatGroq(model="llama-3.3-70b-versatile")

    agent = create_react_agent(
        model=llm,
        tools=tools
    )

    math_response = await agent.ainvoke({
        "messages": [{"role": "user", "content": "what's (31 + 5) x 12?"}]
    })

    print("📐 Math Response: -> ", math_response['messages'][-1].content)

    weather_response = await agent.ainvoke({
        "messages": [{"role": "user", "content": "What's the weather in California?"}]
    })

    print("🌤️ Weather Response: -> ", weather_response['messages'][-1].content)

asyncio.run(main())

