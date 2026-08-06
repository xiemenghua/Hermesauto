"""
LLM module — ChatOpenAI pointed at DeepSeek API.
LangChain 1.x compatible.
"""

from langchain_openai import ChatOpenAI
from config import get_llm_config


def get_llm(temperature: float = 0.7) -> ChatOpenAI:
    """Create ChatOpenAI instance configured for DeepSeek API."""
    cfg = get_llm_config()
    return ChatOpenAI(
        api_key=cfg["api_key"],
        base_url=cfg["base_url"],
        model=cfg["model_name"],
        temperature=temperature,
    )
