# Project Overview

- 本项目是一个基于 Python 原生实现的 Deep Research Agent。
- 核心功能包括信息检索、文档读取、工具调用和研究报告生成。
- 当前阶段以掌握 ReAct Agent 的底层原理和工程实现为主要目标。
- 当前阶段不使用 LangChain、LangGraph 等 Agent 框架实现核心逻辑。

# Tech Stack

- 编程语言：Python 3.12。
- 依赖管理：uv。
- 大模型服务：DeepSeek API。
- API 调用：OpenAI SDK。
- 环境变量管理：python-dotenv。
- 测试框架：pytest。

# Project Structure

- `main.py`：程序入口。
- `tests/`：测试文件目录，按开发进度创建。
- `pyproject.toml`：项目配置与依赖声明。
- `uv.lock`：依赖版本锁定文件。
- `.env`：本地环境变量与敏感配置。
- `.env.example`：不包含真实密钥的环境变量配置示例。
- `README.md`：项目介绍与使用说明。
- `AGENTS.md`：项目开发与人机协作规范。

# Development Workflow

- 使用 `uv sync` 同步项目依赖。
- 使用 `uv add <package>` 添加运行依赖。
- 使用 `uv add --dev <package>` 添加开发依赖。
- 使用 `uv run main.py` 启动项目。
- 不使用 pip 直接安装项目依赖。
- 提交依赖变更时，应同时提交 `pyproject.toml` 和 `uv.lock`。
- 未经开发者明确授权，不得执行 `git commit` 和 `git push`。

# Coding Standards

- 遵循 Python PEP 8 编码规范。
- 函数和变量使用 snake_case 命名。
- 类使用 PascalCase 命名。
- 公共函数应提供类型注解。
- 优先保证代码的可读性、可维护性和可测试性。
- 避免过度设计和不必要的抽象。
- 不得静默吞掉异常。
- 不修改与当前任务无关的代码。

# Testing

- 使用 pytest 编写单元测试。
- 使用 `uv run pytest` 执行测试。
- 核心功能应具有相应的单元测试。
- 修复 Bug 时应补充相应的回归测试。
- 单元测试不得调用真实的外部 API，应使用 Mock 等方式隔离外部依赖。
- 不得通过删除测试或降低断言标准使测试通过。
- 如测试无法执行，应明确说明原因，不得虚报测试结果。

# Security

- 真实 API Key 由开发者自行填写至本地 `.env` 文件。
- 程序通过环境变量读取 API Key。
- 禁止在源代码中硬编码密钥。
- 禁止在日志、终端输出和测试报告中暴露敏感信息。
- 禁止提交真实密钥、`.env` 文件、虚拟环境、缓存及运行日志。
- 允许提交不包含真实密钥的 `.env.example`。
- 未经明确授权，不得执行破坏性操作或修改项目范围之外的文件。
- 禁止修改 ChatGPT、Codex 等客户端的登录、认证、会话、全局配置及后台服务。

# Agent Collaboration

- 核心 ReAct Agent Loop 由开发者亲自设计和实现。
- AI 负责技术讲解、答疑、代码审查、优化建议、辅助测试和文档维护。
- 未经开发者明确授权，AI 不得直接实现或重写核心 Agent Loop。
- 修改文件前，应说明修改目标、实施方案及影响范围。
- 遇到需求不明确或存在重大技术决策时，应先向开发者确认。
- 修改完成后，应汇报变更内容、涉及文件、测试结果及遗留问题。
- 发现重复出现的工程问题时，应提出 AGENTS.md 的改进建议，经开发者确认后再更新。
- 使用中文与开发者交流。


# Git Conventions

- 使用 Conventional Commits（约定式提交规范）。
- Commit Message 使用英文，保持简洁、准确。
- 提交信息格式为 `<type>(<scope>): <description>`，其中 scope 可省略。
- 每次提交应聚焦于一个独立的功能或变更，避免混合无关修改。

## Commit Types

- `feat`：新增功能。
- `fix`：修复 Bug。
- `docs`：修改文档。
- `style`：调整代码格式，不改变代码逻辑。
- `refactor`：重构代码，不新增功能或修复 Bug。
- `perf`：优化性能。
- `test`：新增或修改测试。
- `build`：修改构建系统或外部依赖。
- `ci`：修改 CI/CD 配置。
- `chore`：其他工程维护工作。
- `revert`：回退之前的提交。

## Commit Examples

- `chore: initialize project structure`
- `feat(llm): implement streaming response`
- `feat(agent): implement ReAct loop`
- `fix(tools): handle invalid tool arguments`
- `test(agent): add unit tests for tool execution`
- `docs: update README`
- `refactor(agent): simplify message handling`

## Commit Restrictions

- 提交前检查 Git diff，确认变更范围。
- 提交前执行相关测试（如已有测试用例）。
- 禁止提交敏感信息、临时文件和无关修改。
- 未经开发者明确授权，不得执行 git commit 或 git push。
