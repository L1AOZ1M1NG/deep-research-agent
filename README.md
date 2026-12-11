# Deep Research Agent

一个基于 Python 原生实现的深度研究 Agent 项目。

本项目旨在从零实现基于 ReAct（Reasoning and Acting）模式的 Agent，探索大语言模型如何通过工具调用、任务规划和环境反馈完成复杂的研究任务。

当前处于 v0.1.0 开发阶段，暂不使用 LangChain、LangGraph 等 Agent 框架。

## Features

计划实现以下功能：

- [1] LLM API 调用与流式输出
- [ ] Tool Calling 工具调用
- [ ] 原生 ReAct Agent Loop
- [ ] 网络信息检索
- [ ] 本地文档读取
- [ ] 数值计算工具
- [ ] 异步并行工具调用
- [ ] 研究报告生成

## Tech Stack

- Python 3.12
- uv
- DeepSeek API
- OpenAI SDK
- python-dotenv
- pytest

## Quick Start

### 环境要求

- Python 3.12
- uv

### 安装依赖

```bash
uv sync
```

### 运行项目

```bash
uv run main.py
```

目前程序仅包含初始化代码，Agent 功能尚未实现。

## Project Structure

```text
deep-research-agent/
├── core/
│   └── __init__.py
├── tools/
│   ├── __init__.py
│   ├── registry.py
│   ├── web_search.py
│   ├── read_local_doc.py
│   └── calculator.py
├── tests/
│   ├── test_web_search.py
│   ├── test_read_local_doc.py
│   └── test_calculator.py
├── demos/
│   ├── ast_demo.py
│   ├── pydantic_demo.py
│   ├── function_calling_demo.py
│   ├── tool_registry_demo.py
│   ├── tool_pydantic_demo.py
│   └── my_calculator_tool.py
├── main.py
├── .env.example
├── AGENTS.md
├── README.md
├── pyproject.toml
└── uv.lock
```

| 目录 | 职责 |
| --- | --- |
| `core/` | 预留给 Agent 核心逻辑，例如 ReAct 循环。 |
| `tools/` | 存放可由 Agent 导入和调用的正式工具与工具注册表。 |
| `tests/` | 存放 pytest 自动化测试，用断言验证行为，用 Mock 隔离外部 API。 |
| `demos/` | 存放可单独运行的学习示例，便于观察 AST、参数校验、函数调用和工具注册。 |

从仓库根目录使用 `uv run -m 模块名` 运行学习示例。模块名用 `.` 分隔目录和文件名，省略 `.py` 扩展名。例如，`demos/tool_registry_demo.py` 的模块名是 `demos.tool_registry_demo`。从仓库根目录按模块运行时，该示例可以导入同级的 `tools` 包。

```bash
uv run -m demos.ast_demo
uv run -m demos.pydantic_demo
uv run -m demos.function_calling_demo
uv run -m demos.tool_registry_demo
uv run -m demos.tool_pydantic_demo
uv run -m demos.my_calculator_tool
```

`function_calling_demo.py` 和 `tool_pydantic_demo.py` 会访问 DeepSeek API，需要在本地 `.env` 中配置 `DEEPSEEK_API_KEY`。

## Testing

测试文件已按工具建好，待补充测试用例后可运行：

```bash
uv run pytest
```

## Roadmap

### v0.1.0 — Native ReAct Agent

- [x] 初始化 Python 工程
- [x] 配置 uv 依赖管理
- [x] 建立项目开发规范
- [ ] 实现 DeepSeek 流式对话
- [ ] 定义工具调用接口
- [ ] 手写 ReAct Agent Loop
- [ ] 实现异步并行工具调用
- [ ] 完善单元测试
- [ ] 发布 v0.1.0

## Project Status

Under Development
