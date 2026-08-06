"""
Tool definitions for the AI Assistant Agent.

Provides three tools:
- web_search: Search the web using DuckDuckGo and return top results.
- calculator: Safely evaluate mathematical expressions.
- get_current_time: Return the current date and time.
"""

from datetime import datetime
from typing import List

from langchain_core.tools import tool


@tool
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo and return the top 3 results.

    Use this tool when you need to find current information, facts, or
    answers to questions that may not be in your training data.

    Args:
        query: The search query string.

    Returns:
        A formatted string containing the top 3 search results with
        titles, URLs, and snippets.
    """
    try:
        from ddgs import DDGS
    except ImportError:
        try:
            from duckduckgo_search import DDGS
        except ImportError:
            return (
                "Error: DuckDuckGo search package is not installed. "
                "Install with: pip install ddgs"
            )

    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
    except Exception as e:
        return f"Search failed: {str(e)}"

    if not results:
        return f"No results found for query: '{query}'"

    lines = [f"Search results for '{query}':\n"]
    for i, r in enumerate(results, 1):
        title = r.get("title", "No title")
        href = r.get("href", "No URL")
        body = r.get("body", "No snippet")
        lines.append(f"{i}. {title}")
        lines.append(f"   URL: {href}")
        lines.append(f"   {body}")
        lines.append("")

    return "\n".join(lines)


@tool
def calculator(expression: str) -> str:
    """Safely evaluate a mathematical expression and return the result.

    Supports basic arithmetic (+, -, *, /, **, %, //), parentheses,
    and common math functions (sqrt, sin, cos, tan, log, abs, pow, etc.).

    Args:
        expression: A mathematical expression as a string,
                    e.g. '2 + 3 * 4' or 'sqrt(16) + pow(2, 3)'.

    Returns:
        The result of the expression as a string, or an error message
        if the expression is invalid or unsafe.
    """
    import math
    import re

    # Sanitize the expression: allow only safe characters
    allowed_pattern = re.compile(r'^[\d\s+\-*/().,%^<>=!&|~a-zA-Z_]+$')
    if not allowed_pattern.match(expression):
        return (
            f"Error: Expression contains disallowed characters. "
            f"Only digits, operators, parentheses, decimals, and math "
            f"function names are permitted. Received: '{expression}'"
        )

    # Block dangerous builtins
    dangerous_names = {
        "__", "import", "exec", "eval", "compile", "open",
        "file", "input", "raw_input", "globals", "locals",
        "vars", "dir", "type", "getattr", "setattr", "delattr",
        "hasattr", "class", "lambda", "def", "global", "nonlocal",
        "yield", "raise", "assert", "del", "pass", "break",
        "continue", "return", "with", "as", "try", "except",
        "finally", "for", "while", "if", "elif", "else",
        "print", "__builtins__", "__import__", "os", "sys",
        "subprocess", "shutil", "pathlib", "socket", "http",
        "urllib", "requests",
    }
    tokens = re.findall(r'[a-zA-Z_]\w*', expression)
    for token in tokens:
        if token in dangerous_names:
            return f"Error: Forbidden name '{token}' in expression."

    # Build a safe namespace with only math functions
    safe_namespace = {
        name: getattr(math, name)
        for name in dir(math)
        if not name.startswith("_")
    }
    safe_namespace["__builtins__"] = {}

    try:
        result = eval(expression, safe_namespace)
        return str(result)
    except SyntaxError as e:
        return f"Syntax error: {str(e)}"
    except (ValueError, TypeError, ZeroDivisionError) as e:
        return f"Math error: {str(e)}"
    except Exception as e:
        return f"Evaluation error: {str(e)}"


@tool
def get_current_time() -> str:
    """Return the current date and time.

    Use this tool when the user asks about the current time, today's date,
    or needs a timestamp.

    Returns:
        A formatted string with the current date and time.
    """
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")


def get_tools() -> List:
    """Return the list of all available tools.

    Returns:
        A list of tool functions decorated with @tool.
    """
    return [web_search, calculator, get_current_time]
