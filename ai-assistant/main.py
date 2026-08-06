#!/usr/bin/env python3
"""LangChain AI Assistant — CLI Entry Point.

Powered by DeepSeek V4 via LangChain.
Supports multi-turn conversation with memory, tool-calling agent,
and slash commands: /help, /clear, /exit.
"""

import sys

from src.memory import clear_memory
from src.agent import run_agent

WELCOME_BANNER = "LangChain AI Assistant - Powered by DeepSeek V4"
GOODBYE_MESSAGE = "Goodbye! 👋"

HELP_TEXT = """
Available commands:
  /help    Show this help message
  /clear   Clear conversation memory (start a fresh conversation)
  /exit    Exit the assistant

Anything else is sent to the AI assistant for a response.
""".strip()


def print_welcome() -> None:
    print("=" * 60)
    print(f"  {WELCOME_BANNER}")
    print("=" * 60)
    print('Type "/help" for available commands, or just start chatting.\n')


def print_goodbye() -> None:
    print(f"\n{GOODBYE_MESSAGE}")


def run_cli() -> None:
    """Main interactive CLI loop."""
    print_welcome()

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            break

        if not user_input:
            continue

        if user_input == "/exit":
            break
        elif user_input == "/clear":
            clear_memory()
            print("Memory cleared. Starting a fresh conversation.\n")
            continue
        elif user_input == "/help":
            print(HELP_TEXT + "\n")
            continue

        # Delegate to agent
        try:
            response = run_agent(question=user_input)
            print(f"Assistant: {response}\n")
        except Exception as exc:
            print(f"[Error] {exc}\n", file=sys.stderr)

    print_goodbye()
    sys.exit(0)


if __name__ == "__main__":
    run_cli()
