# Contributing to Intelligent Memory MCP Server
# 为智能记忆 MCP 服务做贡献

Thank you for your interest in contributing! This guide will help you get started.
感谢你有兴趣做贡献！本指南将帮助你开始。

## Table of Contents / 目录

- [Code of Conduct / 行为准则](#code-of-conduct--行为准则)
- [How Can I Contribute? / 我如何贡献？](#how-can-i-contribute--我如何贡献)
- [Development Setup / 开发设置](#development-setup--开发设置)
- [Pull Request Process / Pull Request 流程](#pull-request-process--pull-request-流程)
- [Style Guides / 风格指南](#style-guides--风格指南)

## Code of Conduct / 行为准则

This project follows a simple principle:
- Be respectful to all contributors
- Focus on what's best for the community
- Welcome new ideas with an open mind

本项目遵循简单原则：
- 尊重所有贡献者
- 聚焦于对社区最有利的事
- 以开放心态欢迎新想法

## How Can I Contribute? / 我如何贡献？

### Reporting Bugs / 报告 Bug

1. First, check the existing issues to see if it has already been reported
2. Use the bug report template when creating a new issue
3. Include as much detail as possible:
   - Steps to reproduce
   - Expected behavior
   - Actual behavior
   - Environment info (Python version, OS, etc.)

1. 首先，检查现有 Issue 看看是否已报告
2. 创建新 Issue 时使用 Bug 报告模板
3. 尽可能包含详细信息：
   - 复现步骤
   - 预期行为
   - 实际行为
   - 环境信息（Python 版本、操作系统等）

### Suggesting Features / 建议功能

1. Check if the feature is already planned in the roadmap or issues
2. Create a feature request issue explaining:
   - The problem it solves
   - The proposed solution
   - Any alternatives considered

1. 检查功能是否已在路线图或 Issue 中规划
2. 创建功能请求 Issue 解释：
   - 它解决的问题
   - 提议的解决方案
   - 考虑过的任何替代方案

### Writing Code / 编写代码

See the [Development Setup / 开发设置](#development-setup--开发设置) section below.
参见下方的 [开发设置](#development-setup--开发设置) 部分。

## Development Setup / 开发设置

### Prerequisites / 前置条件

- Python 3.8 or higher (3.13+ recommended)
- Git

### Steps / 步骤

1. Fork the repository / Fork 仓库
2. Clone your fork / 克隆你的 fork:
```bash
git clone https://github.com/yourusername/intelligent-memory-server.git
cd intelligent-memory-server
```

3. Create a virtual environment / 创建虚拟环境:
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

4. Install development dependencies / 安装开发依赖:
```bash
pip install -r requirements.txt
pip install -e ".[dev]"
```

5. Make your changes / 进行修改
6. Run tests / 运行测试:
```bash
python -m pytest test_*.py
```

7. Format code / 格式化代码:
```bash
black .
```

## Pull Request Process / Pull Request 流程

1. Update your fork with the latest main branch / 使用最新的 main 分支更新你的 fork
2. Create a feature branch / 创建功能分支:
```bash
git checkout -b feature/your-feature-name
```

3. Make your changes and commit / 进行修改并提交:
```bash
git add .
git commit -m "feat: add brief description"
```

4. Push to your fork / 推送到你的 fork:
```bash
git push origin feature/your-feature-name
```

5. Create a Pull Request from your branch / 从你的分支创建 Pull Request

### PR Guidelines / PR 指南

- Use clear, descriptive PR titles
- Reference related issues in the description
- Add tests for new functionality
- Keep PRs focused - one feature/bugfix per PR

- 使用清晰、描述性的 PR 标题
- 在描述中引用相关的 Issue
- 为新功能添加测试
- 保持 PR 专注 - 每个 PR 一个功能/bugfix

## Style Guides / 风格指南

### Python Code / Python 代码

- Follow PEP 8 guidelines
- Use Black for automatic formatting
- Use type hints for all functions
- Write docstrings for public APIs

- 遵循 PEP 8 指南
- 使用 Black 自动格式化
- 为所有函数使用类型提示
- 为公共 API 编写文档字符串

### Git Commit Messages / Git 提交消息

Use the conventional commits format:

使用约定式提交格式：

```
<type>(<scope>): <subject>

Examples / 示例:

feat: add new tool for task progress
fix: handle empty memory files correctly
docs: update installation guide
```

Types / 类型:
- feat: New feature / 新功能
- fix: Bug fix / Bug 修复
- docs: Documentation changes / 文档变更
- style: Code style changes / 代码风格变更
- refactor: Refactoring / 重构
- test: Test related changes / 测试相关变更
- chore: Build/tooling changes / 构建/工具变更

## Questions? / 有问题？

Feel free to open a discussion or issue with questions!
随时开启讨论或 Issue 提问！

---

**"From each according to their ability, to each according to their work!"**
**"各尽所能，按劳分配！"**

*Let's build something great together!*
*让我们一起构建更美好的东西！*
