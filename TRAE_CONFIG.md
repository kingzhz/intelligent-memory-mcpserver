# Trae MCP 配置指南 / Trae MCP Configuration Guide

## 如何在 Trae 中配置 / How to configure in Trae

### 配置步骤 / Configuration Steps

1. 首先，安装依赖 / First, install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. 在 Trae 中添加 MCP 配置 / Add MCP configuration in Trae:

**推荐路径 / Recommended Path**（将项目放在 E:\memory\）：
```json
{
  "mcpServers": {
    "intelligent-memory": {
      "command": "python",
      "args": [
        "E:\\memory\\intelligent-memory-server\\server.py"
      ]
    }
  }
}
```

**或者如果你保持在 e:\hell\：/ Or if keeping in e:\hell\:**
```json
{
  "mcpServers": {
    "intelligent-memory": {
      "command": "python",
      "args": [
        "e:\\hell\\intelligent-memory-server\\server.py"
      ]
    }
  }
}
```

**注意 / Note**: 
- 如果你的 Python 不是通过 PATH 访问，可能需要使用完整路径 / If Python isn't accessible via PATH, use full path
- 例如 / Example: `"command": "C:\\Users\\YourUsername\\AppData\\Local\\Programs\\Python\\Python311\\python.exe"`

3. 重启 Trae / Restart Trae

4. 测试配置是否成功 / Test if configuration works:
   - 在 Trae 中检查 MCP 服务器是否已加载 / Check if MCP server is loaded in Trae
   - 尝试调用 `get_marxist_guidance` 工具 / Try calling `get_marxist_guidance` tool

## 存储目录 / Storage Directory

记忆将自动保存在 / Memories will be automatically saved in:
```
E:\memory\
```

## 工具列表 / Tool List

### 1. `get_marxist_guidance()` 
获取马克思主义哲学指导 / Get Marxist philosophy guidance
- **何时使用 / When to use**: 每次对话开始时 / At the START of every conversation
- **重要 / IMPORTANT**: 必须在每次对话开始时调用 / MUST be called at start of every conversation

### 2. `store_memory(...)`
存储新的经验记忆 / Store new experience memory
- **何时使用 / When to use**: 每次对话结束时 / At the END of every conversation
- **重要 / IMPORTANT**: 必须在每次对话结束时调用 / MUST be called at end of every conversation
- **必传参数 / Required params**: `what_happened_zh`, `what_happened_en`
- **语言要求 / Language**: 所有内容都需要中英文双语 / All content needs both Chinese and English

### 3. `search_memory(keyword, memory_type?)`
搜索历史记忆 / Search historical memories
- **何时使用 / When to use**: 需要查找过去的经验时 / When need to find past experiences

### 4. `list_memories(memory_type?, limit?)`
列出最近的记忆 / List recent memories
- **何时使用 / When to use**: 回顾过去的经验时 / When reviewing past experiences

### 5. `categorize_and_analyze(memory_id, new_type, dialectical_analysis_zh, dialectical_analysis_en)`
重新分类并添加辩证分析 / Re-categorize and add dialectical analysis
- **何时使用 / When to use**: 需要深入分析某个经验时 / When need to analyze an experience in depth

## 使用示例 / Usage Example

### 对话流程示例 / Example Conversation Flow

```
1. USER: 我遇到了一个编译错误，不知道怎么解决...

2. AI (FIRST STEP!): 
   Let me get some Marxist guidance first!
   [Calls get_marxist_guidance()]

3. AI:
   Okay, let me search if we've seen similar issues before...
   [Calls search_memory(keyword="compile error")]

4. AI (helps user solve the problem):
   ... (problem solving happens) ...

5. AI (FINAL STEP - VERY IMPORTANT!):
   Great! Now let's store this experience as a memory!
   [Calls store_memory(
       what_happened_zh="用户遇到了一个编译错误...",
       what_happened_en="User encountered a compilation error...",
       error_encountered_zh="错误信息是...",
       error_encountered_en="The error was...",
       how_it_was_solved_zh="我们通过...解决了",
       how_it_was_solved_en="We solved it by...",
       root_cause_zh="根本原因是...",
       root_cause_en="The root cause was...",
       dialectical_analysis_zh="用辩证唯物主义分析，这个问题体现了...",
       dialectical_analysis_en="Using dialectical materialism, this issue shows..."
   )]
```

## 马克思主义分析提示 / Marxist Analysis Tips

在创建记忆时，请使用以下框架进行辩证分析 / When creating memories, use this framework for dialectical analysis:

1. **主要矛盾分析 / Main Contradiction Analysis**:
   - 这个问题中，什么是主要矛盾？/ What was the main contradiction in this problem?
   - 什么是次要矛盾？/ What were secondary contradictions?

2. **质量互变 / Quality-Quantity Change**:
   - 小的错误积累导致了大问题吗？/ Did small mistakes accumulate into a big problem?
   - 我们如何通过逐步改进解决的？/ How did gradual improvement help solve it?

3. **否定之否定 / Negation of Negation**:
   - 我们从这个错误中学到了什么可以应用到未来？/ What can we learn from this mistake for the future?
   - 这是一个螺旋式上升的例子吗？/ Is this an example of spiral development?

4. **实践检验 / Practice Test**:
   - 我们的解决方案通过实践验证了吗？/ Was our solution verified by practice?
   - 下一次如何做得更好？/ How to do better next time?

## 故障排除 / Troubleshooting

### 问题 / Issue: 找不到命令 / Command not found
**解决 / Fix**: 使用 Python 的完整路径 / Use full path to Python

### 问题 / Issue: 存储目录无法创建 / Can't create storage directory
**解决 / Fix**: 确认 E:\ 驱动器存在，或修改代码中的 `STORAGE_BASE` / Verify E:\ drive exists, or modify `STORAGE_BASE` in code

### 问题 / Issue: 依赖安装失败 / Dependency installation failed
**解决 / Fix**: 尝试 / Try:
```bash
pip install mcp fastmcp pydantic
```
