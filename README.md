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
├── .gitignore
├── .python-version
├── AGENTS.md
├── README.md
├── main.py
├── pyproject.toml
└── uv.lock
```

## Testing

项目计划使用 pytest 进行单元测试。

测试目录及测试用例将在后续开发中建立。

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
