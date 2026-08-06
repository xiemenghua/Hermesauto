"""
Memory module — conversation history management via LangGraph checkpointer.
LangChain 1.x compatible.
"""

from langgraph.checkpoint.memory import InMemorySaver

_checkpointer: InMemorySaver | None = None


def get_checkpointer() -> InMemorySaver:
    """Get or create the singleton InMemorySaver checkpointer."""
    global _checkpointer
    if _checkpointer is None:
        _checkpointer = InMemorySaver()
    return _checkpointer


def clear_memory() -> None:
    """Clear all conversation history by replacing the checkpointer."""
    global _checkpointer
    _checkpointer = InMemorySaver()
