"""
Configuration module for the LangChain AI Assistant.

Loads environment variables from .env and provides a unified
get_llm_config() function to retrieve DeepSeek LLM settings.
"""

import os
from dotenv import load_dotenv

# Load .env file if present; override=False so existing env vars take precedence
load_dotenv(override=False)

# Constants
DEFAULT_BASE_URL = "https://api.deepseek.com"
DEFAULT_MODEL_NAME = "deepseek-chat"


def get_llm_config() -> dict:
    """
    Return a dictionary with LLM configuration values.

    Keys:
        api_key   - DeepSeek API key from DEEPSEEK_API_KEY env var
        base_url  - API base URL (default: https://api.deepseek.com)
        model_name - Model identifier (default: deepseek-chat)

    Raises:
        ValueError: if DEEPSEEK_API_KEY is not set.
    """
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise ValueError(
            "DEEPSEEK_API_KEY is not set. "
            "Copy .env.example to .env and fill in your API key, "
            "or export DEEPSEEK_API_KEY in your shell."
        )

    return {
        "api_key": api_key,
        "base_url": os.getenv("DEEPSEEK_BASE_URL", DEFAULT_BASE_URL),
        "model_name": os.getenv("DEEPSEEK_MODEL_NAME", DEFAULT_MODEL_NAME),
    }
