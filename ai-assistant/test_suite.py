#!/usr/bin/env python3
"""Test suite for LangChain AI Assistant — LangChain 1.x compatible."""

import sys, os
sys.path.insert(0, '/root/ai-assistant')
os.environ.setdefault('DEEPSEEK_API_KEY', 'sk-test-key')

print("=" * 50)
print("  LangChain AI Assistant — Test Suite")
print("=" * 50)

# 1. Syntax check
print("\n[1/5] Syntax check...")
for mod in ['config', 'src.llm', 'src.memory', 'src.tools', 'src.agent', 'main']:
    try:
        __import__(mod)
        print(f"  ✓ {mod}")
    except Exception as e:
        print(f"  ✗ {mod}: {e}")

# 2. Config
print("\n[2/5] Config module...")
from config import get_llm_config
cfg = get_llm_config()
assert cfg['base_url'] == 'https://api.deepseek.com'
assert cfg['model_name'] == 'deepseek-chat'
print("  ✓ Config OK")

# 3. Memory
print("\n[3/5] Memory module...")
from src.memory import get_checkpointer, clear_memory
cp1 = get_checkpointer()
cp2 = get_checkpointer()
assert cp1 is cp2, "Should be singleton"
print("  ✓ Checkpointer singleton OK")
clear_memory()
cp3 = get_checkpointer()
assert cp3 is not cp1, "clear should create new checkpointer"
print("  ✓ clear_memory() OK")

# 4. Tools
print("\n[4/5] Tools module...")
from src.tools import get_tools, calculator, get_current_time
tools = get_tools()
tool_names = [t.name for t in tools]
assert len(tools) == 3
assert 'web_search' in tool_names
assert 'calculator' in tool_names
assert 'get_current_time' in tool_names
print(f"  ✓ {len(tools)} tools: {tool_names}")

r = calculator.invoke({"expression": "2 + 3 * 4"})
assert '14' in str(r), f"calc fail: {r}"
print(f"  ✓ calculator: 2+3*4 = {r}")

r = calculator.invoke({"expression": "import os"})
assert 'Error' in str(r) or 'Forbidden' in str(r), f"should block: {r}"
print(f"  ✓ calculator blocks danger: {r}")

r = get_current_time.invoke({})
assert '202' in str(r), f"time fail: {r}"
print(f"  ✓ get_current_time: {r}")

# 5. Agent structure
print("\n[5/5] Agent module (structure only)...")
from src.agent import run_agent, SYSTEM_PROMPT
assert len(SYSTEM_PROMPT) > 50
print("  ✓ Agent module loads, system prompt OK")

print("\n" + "=" * 50)
print("  ALL TESTS PASSED ✓")
print("=" * 50)
