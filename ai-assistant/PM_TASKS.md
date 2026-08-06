# LangChain AI 智能助手

## 1. 项目概述
基于 LangChain 构建一个命令行 AI 智能助手，支持多轮对话、工具调用（搜索/计算/时间查询）、对话记忆，使用 DeepSeek V4 作为后端 LLM。

## 2. 技术栈
- 后端: Python 3.11+
- 框架: LangChain + LangChain Community
- LLM: DeepSeek V4 Pro (OpenAI 兼容 API)
- API: `https://api.deepseek.com`
- 工具: Tavily Search (web_search), 计算器, 时间查询

## 3. 开发任务清单

### 模块 1: 项目骨架与环境配置
- 功能描述: 创建项目目录结构，配置 requirements.txt，设置 .env 环境变量文件
- 文件: `requirements.txt`, `.env.example`, `config.py`
- 验收标准: `pip install -r requirements.txt` 无报错

### 模块 2: LLM 与对话链核心
- 功能描述: 初始化 DeepSeek LLM，构建基础对话链（ConversationChain），支持多轮对话
- 文件: `src/llm.py`, `src/chain.py`, `src/memory.py`
- 验收标准: 能发起一轮对话并获得 LLM 回复

### 模块 3: 工具集成
- 功能描述: 实现三个工具 — 网页搜索（Tavily/DuckDuckGo）、数学计算器、当前时间查询，集成到 Agent
- 文件: `src/tools.py`, `src/agent.py`
- 验收标准: Agent 能根据用户问题自动选择并调用合适工具

### 模块 4: 对话记忆
- 功能描述: 使用 ConversationBufferMemory 保存对话历史，支持上下文记忆和 /clear 清空
- 文件: `src/memory.py`
- 验收标准: 连续对话中能记住之前提到的信息

### 模块 5: CLI 入口
- 功能描述: 命令行交互界面，支持 `/help`, `/clear`, `/exit` 命令，流式输出
- 文件: `main.py`
- 验收标准: 启动后能交互对话，支持斜杠命令

## 4. 文件清单
| 文件 | 说明 |
|------|------|
| `requirements.txt` | 项目依赖 |
| `.env.example` | 环境变量模板 |
| `config.py` | 配置加载模块 |
| `src/__init__.py` | 包初始化 |
| `src/llm.py` | LLM 初始化 |
| `src/chain.py` | 对话链构建 |
| `src/memory.py` | 对话记忆管理 |
| `src/tools.py` | 工具定义（搜索/计算/时间） |
| `src/agent.py` | Agent 构建与执行 |
| `main.py` | CLI 入口 |

## 5. 注意事项
- LLM API Key 从环境变量 `DEEPSEEK_API_KEY` 读取
- Base URL: `https://api.deepseek.com`
- 模型名: `deepseek-chat`（OpenAI 兼容）
- 使用 ChatOpenAI 类，传入 base_url 指向 DeepSeek
- 工具用 @tool 装饰器定义
- Agent 使用 create_tool_calling_agent + AgentExecutor
