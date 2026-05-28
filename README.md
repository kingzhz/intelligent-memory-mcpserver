# Intelligent Memory MCP Server
# 智能记忆 MCP 服务

A powerful local MCP service that helps AI agents remember experiences, learn from mistakes, and grow smarter over time using Marxist philosophy.

一个强大的本地 MCP 服务，帮助 AI 代理记住经验、从错误中学习，并使用马克思主义哲学不断变得更聪明。

## Table of Contents / 目录

- [Features / 功能特性](#features--功能特性)
- [Philosophy / 哲学理念](#philosophy--哲学理念)
- [Installation / 安装](#installation--安装)
- [Configuration / 配置](#configuration--配置)
- [Usage / 使用](#usage--使用)
- [Project Structure / 项目结构](#project-structure--项目结构)
- [Contributing / 贡献](#contributing--贡献)
- [License / 许可证](#license--许可证)

## Features / 功能特性

### Core Features / 核心功能
- **Cross-project, cross-task memory / 跨项目、跨任务记忆**: Persistent memory storage across different conversations and projects
- **Bilingual support / 双语支持**: All memories stored in both Chinese and English
- **Easy to understand / 通俗易懂**: Memory content written in simple, accessible language
- **Marxist philosophy guidance / 马克思主义哲学引导**: Uses dialectical materialism and practical theory for analysis
- **Smart categorization / 智能分类**: Automatically categorizes memories by type
- **Powerful search / 强大检索**: Search memories by keywords, type, or date
- **Methodology knowledge base / 方法论知识库**: Separate storage for generalized problem-solving approaches
- **Auto-extraction of problem-solving methodologies / 自动提取问题解决方法论**: Automatically extracts methodologies from memories when possible
- **Separate storage for memories vs methodologies / 记忆与方法论分离存储**: Memories store specific experiences, methodologies store generalizable approaches

### Task Progress Management / 任务进度管理
- **Task progress tracking / 任务进度跟踪**: Track project progress with percentage and steps
- **Visual progress bar / 可视化进度条**: Easy to read progress visualization
- **Completed and remaining steps / 已完成和剩余步骤**: Keep track of what's done and what's left
- **Obstacle tracking / 障碍跟踪**: Record challenges encountered
- **Next steps planning / 下一步计划**: Plan your next moves
- **Estimated completion / 预计完成时间**: Set and track completion timelines

### Additional Tools / 额外工具
- **Update memories / 更新记忆**: Modify existing memories with new insights
- **Delete memories / 删除记忆**: Remove outdated or incorrect memories
- **Memory statistics / 记忆统计**: See your learning progress
- **Merge memories / 合并记忆**: Combine related experiences
- **First-run setup wizard / 首次运行设置向导**: Interactive configuration for storage location

## Philosophy / 哲学理念

This service uses Marxist philosophy to guide AI agents in analyzing problems:
- **Dialectical materialism / 辩证唯物主义**: Analyze contradictions and changes
- **Practice theory / 实践论**: Practice is the sole criterion for testing truth
- **Learning from mistakes / 从错误中学习**: Focus on understanding the root cause of errors
- **Quantitative to qualitative leap / 量变质变**: Track progress towards breakthroughs
- **Main contradictions / 主要矛盾**: Identify key tasks to focus on

本服务使用马克思主义哲学引导 AI 代理分析问题：
- **辩证唯物主义**：分析矛盾和变化
- **实践论**：实践是检验真理的唯一标准
- **从错误中学习**：重点理解错误的根本原因
- **量变质变**：跟踪进展，实现突破
- **主要矛盾**：识别需要关注的关键任务

## Installation / 安装

### Prerequisites / 前置条件

- Python 3.8 or higher (Python 3.13+ recommended)
- Trae IDE with MCP support, or any MCP-compatible client
- A local directory for memory storage (automatically created)

### Steps / 安装步骤

#### 1. Clone the repository / 克隆仓库

```bash
git clone https://github.com/yourusername/intelligent-memory-server.git
cd intelligent-memory-server
```

#### 2. Install dependencies / 安装依赖

```bash
pip install -r requirements.txt
```

#### 3. Configure in your MCP client / 在 MCP 客户端中配置

**For Trae IDE / 对于 Trae IDE:**

Create or edit your MCP configuration to include:

```json
{
  "mcpServers": {
    "intelligent-memory": {
      "command": "python",
      "args": [
        "/path/to/intelligent-memory-server/server.py"
      ]
    }
  }
}
```

**Windows Example / Windows 示例:**

```json
{
  "mcpServers": {
    "intelligent-memory": {
      "command": "python",
      "args": [
        "C:/path/to/intelligent-memory-server/server.py"
      ]
    }
  }
}
```

#### 4. Restart your IDE / 重启 IDE

Restart Trae or your MCP client to load the new server.

## Configuration / 配置

### First Run Setup / 首次运行设置

When you run the server for the first time, it will guide you through an interactive setup process to choose your memory storage location:

1. Run the server normally / 正常运行服务器
2. Follow the prompts to select a storage location / 按照提示选择存储位置
3. Your choice will be saved for future use / 你的选择将被保存以供将来使用

### Storage Location / 存储位置

Memories are stored in your chosen location. Default locations if not specified:
- **Windows**: `%APPDATA%\IntelligentMemoryData` or `C:\Users\<username>\intelligent-memory-data`
- **Linux/macOS**: `~/.intelligent-memory-data`

You can customize this in several ways / 你可以通过多种方式自定义：
1. **Interactive setup / 交互式设置**: Run the server once and follow the prompts
2. **Environment variable / 环境变量**: Set `STORAGE_PATH` to your desired directory
3. **Config file / 配置文件**: Edit the config file (created after first run)

### Configuration File / 配置文件

After first run, a configuration file is created at:
- **Windows**: `%APPDATA%\IntelligentMemory\config.json`
- **Linux/macOS**: `~/.config/intelligent-memory/config.json`

### Data Structure / 数据结构

```
intelligent-memory-data/
├── compilation_issue/     # Compilation problems
├── code_issue/           # Code problems
├── algorithm_issue/      # Algorithm problems
├── design_decision/      # Design decisions
├── learning_experience/  # Learning experiences
├── general_experience/   # General experiences
├── task_progress/        # Task progress (NEW!)
└── methodologies/        # Methodology knowledge base
```

## Usage / 使用

The service provides the following tools / 服务提供以下工具:

### Core Memory Tools / 核心记忆工具
- **store_memory**: Store a new experience memory / 存储新的经验记忆
- **search_memory**: Search for historical memories / 搜索历史记忆
- **list_memories**: List recent memories / 列出最近的记忆
- **categorize_and_analyze**: Re-categorize and add dialectical analysis to a memory / 重新分类并为记忆添加辩证分析
- **update_memory**: Update an existing memory / 更新现有记忆
- **delete_memory**: Delete a memory / 删除记忆

### Task Progress Tools / 任务进度工具
- **store_task_progress**: Start tracking a new task / 开始跟踪新任务
- **update_task_progress**: Update task progress / 更新任务进度
- **get_task_progress**: Get task details by ID / 通过 ID 获取任务详情
- **list_task_progress**: List all tasks / 列出所有任务
- **search_task_progress**: Search tasks by keyword / 按关键词搜索任务

### Methodology Tools / 方法论工具
- **store_methodology**: Store a new problem-solving methodology / 存储新的问题解决方法论
- **search_methodology**: Search stored methodologies / 搜索存储的方法论
- **list_methodologies**: List recent methodologies / 列出最近的方法论
- **get_methodology_by_memory_id**: Get methodology linked to a memory / 获取与记忆链接的方法论
- **delete_methodology**: Delete a methodology / 删除方法论

### Guidance & Stats Tools / 指导和统计工具
- **get_marxist_guidance**: Get Marxist philosophy guidance / 获取马克思主义哲学指导
- **get_memory_stats**: Get memory statistics / 获取记忆统计信息
- **merge_memories**: Merge multiple memories / 合并多个记忆

### Example: Storing a Memory / 示例：存储记忆

```python
# (Called automatically by your AI agent)
store_memory(
    what_happened_zh="修复了一个导入错误",
    what_happened_en="Fixed an import error",
    memory_type="code_issue",
    root_cause_zh="忘记安装依赖包",
    root_cause_en="Forgot to install dependency package",
    how_to_avoid_zh="先检查 requirements.txt",
    how_to_avoid_en="Check requirements.txt first",
    tags=["python", "import"],
    project="my-project"
)
```

### Example: Tracking Task Progress / 示例：跟踪任务进度

```python
# Start a task / 开始任务
store_task_progress(
    task_name="开发智能记忆系统",
    overall_goal_zh="完成 MCP 服务的所有功能",
    overall_goal_en="Complete all MCP service features",
    current_progress=0,
    completed_steps_zh=["完成需求分析"],
    completed_steps_en=["Completed requirements analysis"],
    remaining_steps_zh=["实现存储模块", "实现查询功能"],
    remaining_steps_en=["Implement storage module", "Implement query features"],
    project="智能记忆系统"
)

# Update progress / 更新进度
update_task_progress(
    task_id="20240528_123456_789012",
    current_progress=50,
    completed_steps_zh=["完成需求分析", "完成数据库设计"],
    completed_steps_en=["Completed requirements analysis", "Completed database design"],
    remaining_steps_zh=["实现存储模块"],
    remaining_steps_en=["Implement storage module"]
)
```

## Project Structure / 项目结构

```
intelligent-memory-server/
├── server.py              # MCP server main entry
├── models.py              # Data models (Memory, Methodology, etc.)
├── storage.py             # Storage layer for saving/loading data
├── config.py              # Configuration management and first-run setup
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Project metadata and dependencies
├── README.md             # This file!
├── TRAE_CONFIG.md        # Trae IDE specific configuration
├── CONTRIBUTING.md       # Contribution guidelines
├── LICENSE               # MIT License
├── .gitignore           # Git ignore rules
├── .github/
│   └── workflows/
│       └── ci.yml       # GitHub Actions CI configuration
└── examples/
    └── example-config.json  # Example configuration
```

## Contributing / 贡献

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

欢迎贡献！详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

### How to Contribute / 如何贡献

1. Fork the repository / 克隆仓库
2. Create a feature branch / 创建功能分支
3. Make your changes / 进行修改
4. Add tests if applicable / 如果适用，添加测试
5. Submit a Pull Request / 提交 Pull Request

## License / 许可证

MIT License - see [LICENSE](LICENSE) file for details.

## Community / 社区

- Issues: https://github.com/yourusername/intelligent-memory-server/issues
- Discussions: https://github.com/yourusername/intelligent-memory-server/discussions

## Credits / 致谢

Built with:
- [FastMCP](https://github.com/modelcontextprotocol/fastmcp) - Simple MCP server framework
- [Pydantic](https://pydantic.dev/) - Data validation

---

**"The journey of a thousand miles begins with a single step!"**
**"千里之行，始于足下！"**

*Start your learning journey today!*
*今天就开始你的学习之旅！*
