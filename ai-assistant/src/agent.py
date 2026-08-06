"""
Agent module — LangChain 1.x tool-calling agent.
Uses the modern create_agent API with LangGraph checkpointer for memory.
"""

from langchain.agents import create_agent
from langchain_core.messages import SystemMessage

from src.llm import get_llm
from src.memory import get_checkpointer
from src.tools import get_tools

SYSTEM_PROMPT = """You are a helpful AI assistant with access to several tools:

- web_search: Search the web using DuckDuckGo for current information.
- calculator: Evaluate mathematical expressions safely.
- get_current_time: Get the current date and time.

Use tools when needed. Respond in a friendly, concise manner.
If a tool fails, explain the issue and try an alternative."""

# Thread ID for conversation continuity
THREAD_ID = "default"


def run_agent(question: str) -> str:
    """Run the agent with a user question and return the final response.

    Args:
        question: The user's input question or message.

    Returns:
        The agent's final response as a string.
    """
    llm = get_llm()
    tools = get_tools()
    checkpointer = get_checkpointer()

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
    )

    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"configurable": {"thread_id": THREAD_ID}},
    )

    # Extract the last AI message
    messages = result.get("messages", [])
    for msg in reversed(messages):
        if hasattr(msg, "content") and getattr(msg, "type", "") == "ai":
            return msg.content

    return "No response generated."
