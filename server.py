"""
Intelligent Memory MCP Server
智能记忆 MCP 服务

This MCP server helps AI agents remember experiences, learn from mistakes,
and grow smarter over time using Marxist philosophy (dialectical materialism).

这个 MCP 服务帮助 AI 代理记住经验、从错误中学习，
并使用马克思主义哲学（辩证唯物主义）不断变得更聪明。

Key features / 核心功能:
- Bilingual memory storage (Chinese + English) / 双语记忆存储（中文 + 英文）
- Easy-to-understand language / 通俗易懂的语言
- Marxist philosophical guidance / 马克思主义哲学引导
- Smart categorization / 智能分类
- Powerful search / 强大搜索

AGENT CALLING REQUIREMENTS / 代理调用要求:
=============================================
⚠️ AGENT MUST CALL get_marxist_guidance() AT THE START OF EVERY CONVERSATION!
⚠️ AGENT MUST CALL store_memory() AT THE END OF EVERY CONVERSATION!
⚠️ AGENT MUST CALL search_memory() WHEN FACING SIMILAR PROBLEMS!
⚠️ AGENT MUST LEARN FROM HISTORY AND ACCUMULATE EXPERIENCE!

代理必须：
- 在每次对话开始时调用 get_marxist_guidance()
- 在每次对话结束时调用 store_memory()
- 在遇到类似问题时调用 search_memory()
- 从历史中学习，积累经验！
"""

from typing import Optional, List
from datetime import datetime
from mcp.server.fastmcp import FastMCP
from models import Memory, MemoryType, BilingualContent, Methodology
from storage import StorageManager
from config import is_first_run, interactive_setup, get_storage_path_from_config


# Check for first run and perform setup / 检查首次运行并执行设置
if is_first_run():
    print("\n" + "="*60)
    print("Welcome to Intelligent Memory MCP Server!")
    print("欢迎使用智能记忆 MCP 服务！")
    print("="*60 + "\n")
    interactive_setup()

# Initialize FastMCP server / 初始化 FastMCP 服务器
mcp = FastMCP("intelligent-memory")

# Initialize storage manager / 初始化存储管理器
storage = StorageManager()


def _format_methodology_for_display(methodology: Methodology) -> str:
    """
    Format a methodology for easy reading
    格式化方法论以便阅读
    
    Uses simple, clear language that's easy for everyone to understand!
    使用简单明了的语言，让每个人都能理解！
    """
    lines = []
    
    # Title / 标题
    lines.append(f"📚 Methodology ID: {methodology.id}")
    lines.append(f"⏰ Created: {methodology.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"🏷️  Category: {methodology.category}")
    if methodology.tags:
        lines.append(f"🏷️  Tags: {', '.join(methodology.tags)}")
    lines.append("")
    
    # Name / 名称
    lines.append(f"📌 Name (中文): {methodology.name.zh}")
    lines.append(f"📌 Name (English): {methodology.name.en}")
    lines.append("")
    
    # Description / 描述
    lines.append("--- Description / 描述 ---")
    lines.append(f"中文: {methodology.description.zh}")
    lines.append(f"English: {methodology.description.en}")
    lines.append("")
    
    # Problem solving methods / 问题解决方法
    lines.append("--- Problem Solving Methods / 问题解决方法 ---")
    lines.append(f"中文: {methodology.problem_solving_methods.zh}")
    lines.append(f"English: {methodology.problem_solving_methods.en}")
    lines.append("")
    
    # Thinking logic / 思维逻辑
    lines.append("--- Thinking Logic / 思维逻辑 ---")
    lines.append(f"中文: {methodology.thinking_logic.zh}")
    lines.append(f"English: {methodology.thinking_logic.en}")
    lines.append("")
    
    # Linked memories / 链接的记忆
    if methodology.linked_memory_ids:
        lines.append(f"🔗 Linked Memories: {', '.join(methodology.linked_memory_ids)}")
    
    return "\n".join(lines)


def _format_memory_for_display(memory: Memory) -> str:
    """
    Format a memory for easy reading
    格式化记忆以便阅读
    
    Uses simple, clear language that's easy for everyone to understand!
    使用简单明了的语言，让每个人都能理解！
    """
    lines = []
    
    # Title / 标题
    lines.append(f"📝 Memory ID: {memory.id}")
    lines.append(f"⏰ Created: {memory.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"🏷️  Type: {memory.memory_type.value}")
    if memory.project:
        lines.append(f"📁 Project: {memory.project}")
    if memory.tags:
        lines.append(f"🏷️  Tags: {', '.join(memory.tags)}")
    lines.append("")
    
    # What happened / 发生了什么
    lines.append("--- What happened? / 发生了什么事？ ---")
    lines.append(f"中文: {memory.what_happened.zh}")
    lines.append(f"English: {memory.what_happened.en}")
    lines.append("")
    
    # How it was done / 怎么做的
    if memory.how_it_was_done:
        lines.append("--- How was it done? / 是怎么做的？ ---")
        lines.append(f"中文: {memory.how_it_was_done.zh}")
        lines.append(f"English: {memory.how_it_was_done.en}")
        lines.append("")
    
    # Error encountered / 遇到的错误
    if memory.error_encountered:
        lines.append("--- What error was encountered? / 遇到了什么错误？ ---")
        lines.append(f"中文: {memory.error_encountered.zh}")
        lines.append(f"English: {memory.error_encountered.en}")
        lines.append("")
    
    # How it was solved / 如何解决的
    if memory.how_it_was_solved:
        lines.append("--- How was it solved? / 是如何解决的？ ---")
        lines.append(f"中文: {memory.how_it_was_solved.zh}")
        lines.append(f"English: {memory.how_it_was_solved.en}")
        lines.append("")
    
    # Root cause (KEY FOCUS!) / 根本原因（重点！）
    if memory.root_cause:
        lines.append("--- 🔑 Root Cause / 根本原因 (重点！) ---")
        lines.append(f"中文: {memory.root_cause.zh}")
        lines.append(f"English: {memory.root_cause.en}")
        lines.append("")
    
    # How to avoid next time / 下次如何避免
    if memory.how_to_avoid:
        lines.append("--- 💡 How to avoid next time? / 下次如何避免？ ---")
        lines.append(f"中文: {memory.how_to_avoid.zh}")
        lines.append(f"English: {memory.how_to_avoid.en}")
        lines.append("")
    
    # Marxist dialectical analysis / 马克思主义辩证分析 (deprecated)
    if memory.dialectical_analysis:
        lines.append("--- ☭ Dialectical Materialism Analysis / 辩证唯物主义分析 (已弃用) ---")
        lines.append(f"中文: {memory.dialectical_analysis.zh}")
        lines.append(f"English: {memory.dialectical_analysis.en}")
        lines.append("")
    
    # Problem analysis logic / 问题分析逻辑
    if memory.problem_analysis_logic:
        lines.append("--- 🔍 Problem Analysis Logic / 问题分析逻辑 ---")
        lines.append(f"中文: {memory.problem_analysis_logic.zh}")
        lines.append(f"English: {memory.problem_analysis_logic.en}")
        lines.append("")
    
    # Solution methodology / 解决方法论
    if memory.solution_methodology:
        lines.append("--- 📚 Solution Methodology / 解决方法论 ---")
        lines.append(f"中文: {memory.solution_methodology.zh}")
        lines.append(f"English: {memory.solution_methodology.en}")
        lines.append("")
    
    # Linked methodology / 链接的方法论
    if memory.linked_methodology_id:
        lines.append(f"🔗 Linked Methodology ID: {memory.linked_methodology_id}")
        lines.append("Use get_methodology_by_memory_id to view the linked methodology!")
        lines.append("使用 get_methodology_by_memory_id 查看链接的方法论！")
        lines.append("")
    
    return "\n".join(lines)


@mcp.tool()
async def store_memory(
    what_happened_zh: str,
    what_happened_en: str,
    memory_type: str = "general_experience",
    how_it_was_done_zh: Optional[str] = None,
    how_it_was_done_en: Optional[str] = None,
    error_encountered_zh: Optional[str] = None,
    error_encountered_en: Optional[str] = None,
    how_it_was_solved_zh: Optional[str] = None,
    how_it_was_solved_en: Optional[str] = None,
    root_cause_zh: Optional[str] = None,
    root_cause_en: Optional[str] = None,
    how_to_avoid_zh: Optional[str] = None,
    how_to_avoid_en: Optional[str] = None,
    dialectical_analysis_zh: Optional[str] = None,
    dialectical_analysis_en: Optional[str] = None,
    problem_analysis_logic_zh: Optional[str] = None,
    problem_analysis_logic_en: Optional[str] = None,
    solution_methodology_zh: Optional[str] = None,
    solution_methodology_en: Optional[str] = None,
    tags: Optional[List[str]] = None,
    project: Optional[str] = None
) -> str:
    """
    📝 Store a new experience memory / 存储新的经验记忆
    
    🔔 **MANDATORY CALL REQUIREMENT / 强制调用要求**:
    ================================================
    ⚠️ AGENT MUST CALL THIS TOOL FOR EVERY CONVERSATION!
    ⚠️ AGENT MUST CALL THIS TOOL AFTER COMPLETING ANY TASK!
    ⚠️ AGENT MUST CALL THIS TOOL WHENEVER LEARNING SOMETHING NEW!
    ⚠️ AGENT MUST CALL THIS TOOL WHENEVER SOLVING A PROBLEM!
    
    📢 代理必须调用此工具：
    - 在每次对话结束时调用
    - 在完成任何任务后调用
    - 在学到新知识后调用
    - 在解决问题后调用
    
    **WHY / 为什么必须调用**:
    - Marxist philosophy requires learning from practice / 马克思主义哲学要求从实践中学习
    - Without storing memories, knowledge cannot accumulate / 不存储记忆，知识无法积累
    - Quantitative accumulation leads to qualitative leap / 量的积累产生质的飞跃
    - This is how AI agents grow smarter over time! / 这是 AI 代理不断变得更聪明的方式！
    
    **Marxist Guidance / 马克思主义指导**:
    - Use dialectical thinking to analyze contradictions / 使用辩证思维分析矛盾
    - Focus on root causes (practice first!) / 关注根本原因（实践第一！）
    - Learn from both successes and failures / 从成功和失败中学习
    - Quantitative changes lead to qualitative changes / 量变引起质变
    
    **Language Requirements / 语言要求**:
    - Both Chinese and English are required / 中英文都需要
    - Use simple, easy-to-understand language / 使用简单易懂的语言
    - Avoid overly academic jargon / 避免过度学术化的术语
    
    Args:
        what_happened_zh: What happened in Chinese / 发生了什么事（中文）
        what_happened_en: What happened in English / 发生了什么事（英文）
        memory_type: Type of memory (compilation_issue, code_issue, algorithm_issue, design_decision, learning_experience, general_experience) / 记忆类型
        how_it_was_done_zh: How it was done in Chinese / 是怎么做的（中文）
        how_it_was_done_en: How it was done in English / 是怎么做的（英文）
        error_encountered_zh: Error encountered in Chinese / 遇到了什么错误（中文）
        error_encountered_en: Error encountered in English / 遇到了什么错误（英文）
        how_it_was_solved_zh: How it was solved in Chinese / 是如何解决的（中文）
        how_it_was_solved_en: How it was solved in English / 是如何解决的（英文）
        root_cause_zh: Root cause in Chinese (IMPORTANT!) / 根本原因（中文，重要！）
        root_cause_en: Root cause in English (IMPORTANT!) / 根本原因（英文，重要！）
        how_to_avoid_zh: How to avoid next time in Chinese / 下次如何避免（中文）
        how_to_avoid_en: How to avoid next time in English / 下次如何避免（英文）
        dialectical_analysis_zh: Marxist dialectical analysis in Chinese (deprecated) / 马克思主义辩证分析（中文，已弃用）
        dialectical_analysis_en: Marxist dialectical analysis in English (deprecated) / 马克思主义辩证分析（英文，已弃用）
        problem_analysis_logic_zh: Problem analysis logic in Chinese / 问题分析逻辑（中文）
        problem_analysis_logic_en: Problem analysis logic in English / 问题分析逻辑（英文）
        solution_methodology_zh: Solution methodology in Chinese / 解决方法论（中文）
        solution_methodology_en: Solution methodology in English / 解决方法论（英文）
        tags: Tags for categorization / 分类标签
        project: Related project name / 相关项目名称
    
    Returns:
        Success message with storage path / 成功消息和存储路径
    """
    # Create memory object / 创建记忆对象
    memory = Memory(
        what_happened=BilingualContent(zh=what_happened_zh, en=what_happened_en),
        memory_type=MemoryType(memory_type) if memory_type else MemoryType.GENERAL_EXPERIENCE
    )
    
    if how_it_was_done_zh and how_it_was_done_en:
        memory.how_it_was_done = BilingualContent(zh=how_it_was_done_zh, en=how_it_was_done_en)
    
    if error_encountered_zh and error_encountered_en:
        memory.error_encountered = BilingualContent(zh=error_encountered_zh, en=error_encountered_en)
    
    if how_it_was_solved_zh and how_it_was_solved_en:
        memory.how_it_was_solved = BilingualContent(zh=how_it_was_solved_zh, en=how_it_was_solved_en)
    
    if root_cause_zh and root_cause_en:
        memory.root_cause = BilingualContent(zh=root_cause_zh, en=root_cause_en)
    
    if how_to_avoid_zh and how_to_avoid_en:
        memory.how_to_avoid = BilingualContent(zh=how_to_avoid_zh, en=how_to_avoid_en)
    
    if dialectical_analysis_zh and dialectical_analysis_en:
        memory.dialectical_analysis = BilingualContent(zh=dialectical_analysis_zh, en=dialectical_analysis_en)
    
    if problem_analysis_logic_zh and problem_analysis_logic_en:
        memory.problem_analysis_logic = BilingualContent(zh=problem_analysis_logic_zh, en=problem_analysis_logic_en)
    
    if solution_methodology_zh and solution_methodology_en:
        memory.solution_methodology = BilingualContent(zh=solution_methodology_zh, en=solution_methodology_en)
    
    if tags:
        memory.tags = tags
    
    if project:
        memory.project = project
    
    # Save memory / 保存记忆
    saved_path = storage.save_memory(memory)
    
    # Try to extract and link methodology / 尝试提取并链接方法论
    extracted_methodology = None
    methodology_saved_path = None
    try:
        extracted_methodology = storage.extract_methodology_from_memory(memory)
        if extracted_methodology:
            storage.link_memory_and_methodology(memory, extracted_methodology)
            methodology_saved_path = storage.save_methodology(extracted_methodology)
            # Re-save memory with linked methodology ID / 重新保存带有链接方法论ID的记忆
            saved_path = storage.save_memory(memory)
    except Exception as e:
        print(f"Warning: Could not extract methodology: {e}")
    
    # Build response / 构建响应
    response_parts = [
        f"""
✅ Memory stored successfully! / 记忆存储成功！

📁 Saved at: {saved_path}
🆔 Memory ID: {memory.id}
""",
    ]
    
    if extracted_methodology and methodology_saved_path:
        response_parts.append(f"""
✅ Methodology extracted and saved! / 方法论已提取并保存！
📁 Methodology saved at: {methodology_saved_path}
🆔 Methodology ID: {extracted_methodology.id}
""")
    
    response_parts.append(f"""
💡 Marxist Wisdom / 马克思主义智慧：
"Practice is the sole criterion for testing truth!"
"实践是检验真理的唯一标准！"

📈 Your knowledge is growing! / 你的知识正在增长！
Remember: Every experience, whether success or failure, helps us grow!
记住：每一次经历，无论是成功还是失败，都帮助我们成长！

🔄 Next Steps / 下一步：
1. Call search_memory() to learn from past experiences
2. Call get_marxist_guidance() before next conversation
3. Keep accumulating knowledge!

--- Stored Memory / 已存储的记忆 ---
{_format_memory_for_display(memory)}
""")
    
    if extracted_methodology:
        response_parts.append(f"""
--- Extracted Methodology / 已提取的方法论 ---
{_format_methodology_for_display(extracted_methodology)}
""")
    
    return "".join(response_parts)


@mcp.tool()
async def search_memory(
    keyword: str,
    memory_type: Optional[str] = None
) -> str:
    """
    🔍 Search historical memories / 搜索历史记忆
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL WHEN FACING PROBLEMS!
    ⚠️ AGENT SHOULD CALL THIS TOOL BEFORE SOLVING ISSUES!
    ⚠️ AGENT SHOULD LEARN FROM HISTORICAL EXPERIENCE!
    
    📢 代理应该调用此工具：
    - 在遇到问题时调用
    - 在解决问题前调用
    - 从历史经验中学习
    
    **Marxist Guidance / 马克思主义指导**:
    - Learn from history! / 以史为鉴！
    - Find patterns through contradiction analysis / 通过矛盾分析发现规律
    - Practice, learn, practice again! / 实践，认识，再实践！
    
    Args:
        keyword: Search keyword / 搜索关键词
        memory_type: Optional type filter / 可选的类型过滤
    
    Returns:
        Search results / 搜索结果
    """
    mem_type = MemoryType(memory_type) if memory_type else None
    memories = storage.search_memories(keyword, mem_type)
    
    if not memories:
        return f"""
❌ No memories found for: "{keyword}" / 没有找到关于 "{keyword}" 的记忆

💡 Marxist Wisdom / 马克思主义智慧：
"Every beginning is difficult!"
"万事开头难！"

But this is also a learning opportunity! / 但这也是一个学习机会！
In dialectical terms: The absence of knowledge creates the space to acquire it!
用辩证法说：没有知识的地方，恰恰是可以获取知识的地方！

📝 Remember: Call store_memory after this conversation to create new memories!
记住：这次对话后记得调用 store_memory 来创建新记忆！
"""
    
    result = [f"""
🔍 Found {len(memories)} memory(ies) for: "{keyword}"
🔍 找到 {len(memories)} 条关于 "{keyword}" 的记忆

💡 Marxist Wisdom / 马克思主义智慧：
"History is the best textbook!"
"历史是最好的教科书！"

📚 Learn from the past to solve current problems!
从过去学习以解决当前问题！
"""]
    
    for i, memory in enumerate(memories, 1):
        result.append(f"\n--- Memory {i} / 记忆 {i} ---")
        result.append(_format_memory_for_display(memory))
    
    return "\n".join(result)


@mcp.tool()
async def list_memories(
    memory_type: Optional[str] = None,
    limit: int = 10
) -> str:
    """
    📋 List recent memories / 列出最近的记忆
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL REGULARLY!
    ⚠️ AGENT SHOULD REVIEW PAST EXPERIENCES!
    ⚠️ AGENT SHOULD REFLECT ON LEARNING PROGRESS!
    
    📢 代理应该调用此工具：
    - 定期调用回顾记忆
    - 查看过去的经验
    - 反思学习进展
    
    **Marxist Guidance / 马克思主义指导**:
    - Review practice to improve cognition / 回顾实践以提升认识
    - Quantitative accumulation creates qualitative leap / 量的积累产生质的飞跃
    
    Args:
        memory_type: Optional type filter / 可选的类型过滤
        limit: Maximum number of memories to show (default 10) / 最多显示的记忆数量（默认10）
    
    Returns:
        List of memories / 记忆列表
    """
    mem_type = MemoryType(memory_type) if memory_type else None
    memories = storage.load_all_memories(mem_type)
    memories = memories[:limit]
    
    if not memories:
        return """
📋 No memories yet! / 还没有记忆！

💡 Marxist Wisdom / 马克思主义智慧：
"A journey of a thousand miles begins with a single step!"
"千里之行，始于足下！"

But every great journey starts with the first step!
但每段伟大的旅程都从第一步开始！

📝 Remember: Call store_memory to create your first memory!
记住：调用 store_memory 来创建你的第一个记忆！
"""
    
    result = [f"""
📋 Showing {len(memories)} recent memory(ies)
📋 显示 {len(memories)} 条最近的记忆

💡 Marxist Wisdom / 马克思主义智慧：
"Study the past if you would divine the future!"
"欲知大道，必先为史！"

📈 Your knowledge accumulation: {len(memories)} memories stored!
你的知识积累：已存储 {len(memories)} 条记忆！
"""]
    
    for i, memory in enumerate(memories, 1):
        result.append(f"\n--- Memory {i} / 记忆 {i} ---")
        result.append(_format_memory_for_display(memory))
    
    return "\n".join(result)


@mcp.tool()
async def categorize_and_analyze(
    memory_id: str,
    new_type: str,
    dialectical_analysis_zh: str,
    dialectical_analysis_en: str
) -> str:
    """
    🔄 Re-categorize and add dialectical analysis to a memory / 重新分类并为记忆添加辩证分析
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL WHEN ANALYZING MEMORIES!
    ⚠️ AGENT SHOULD APPLY DIALECTICAL THINKING!
    ⚠️ AGENT SHOULD REFINE KNOWLEDGE!
    
    📢 代理应该调用此工具：
    - 在分析记忆时调用
    - 在应用辩证思维时调用
    - 在精炼知识时调用
    
    **Marxist Guidance / 马克思主义指导**:
    - Contradiction analysis is key! / 矛盾分析是关键！
    - Analyze both principal and secondary contradictions / 分析主要矛盾和次要矛盾
    - Things develop through negation of negation / 事物通过否定之否定发展
    - Use practical tests to verify understanding / 用实践检验认识！
    
    **How to do dialectical analysis / 如何做辩证分析**:
    1. Identify the main contradiction / 识别主要矛盾
    2. Analyze quantitative vs qualitative changes / 分析量变与质变
    3. Look for the negation of negation pattern / 寻找否定之否定的规律
    4. Link back to practical experience / 联系实践经验
    
    Args:
        memory_id: ID of the memory to update / 要更新的记忆 ID
        new_type: New memory type / 新的记忆类型
        dialectical_analysis_zh: Marxist dialectical analysis in Chinese / 马克思主义辩证分析（中文）
        dialectical_analysis_en: Marxist dialectical analysis in English / 马克思主义辩证分析（英文）
    
    Returns:
        Update result / 更新结果
    """
    memory = storage.load_memory(memory_id)
    if not memory:
        return f"❌ Memory not found: {memory_id} / 未找到记忆：{memory_id}"
    
    # Update memory / 更新记忆
    memory.memory_type = MemoryType(new_type)
    memory.dialectical_analysis = BilingualContent(
        zh=dialectical_analysis_zh,
        en=dialectical_analysis_en
    )
    
    # Save updated memory / 保存更新的记忆
    saved_path = storage.save_memory(memory)
    
    return f"""
✅ Memory updated with dialectical analysis! / 记忆已更新，加入辩证分析！

📁 Saved at: {saved_path}
🆔 Memory ID: {memory.id}

💡 Marxist Wisdom / 马克思主义智慧：
"The concrete analysis of concrete conditions!"
"具体问题具体分析！"

🔍 Your dialectical thinking is improving!
你的辩证思维能力正在提升！

--- Updated Memory / 已更新的记忆 ---
{_format_memory_for_display(memory)}
"""


@mcp.tool()
async def get_marxist_guidance() -> str:
    """
    ☭ Get Marxist philosophy guidance for better thinking / 获取马克思主义哲学指导以提升思维
    
    🔔 **MANDATORY CALL REQUIREMENT / 强制调用要求**:
    ================================================
    ⚠️ AGENT MUST CALL THIS AT THE START OF EVERY CONVERSATION!
    ⚠️ AGENT MUST READ AND UNDERSTAND THESE PRINCIPLES!
    ⚠️ AGENT MUST APPLY THESE PRINCIPLES IN THINKING!
    
    📢 代理必须：
    - 在每次对话开始时调用此工具
    - 阅读并理解这些原则
    - 在思考中应用这些原则
    
    **IMPORTANCE / 重要性**:
    This tool provides key Marxist principles to guide your thinking and analysis.
    Without this guidance, your analysis may lack depth and scientific rigor!
    
    此工具提供关键的马克思主义原则来指导你的思考和分析。
    没有此指导，你的分析可能缺乏深度和科学性！
    
    Returns:
        Marxist wisdom and guidance / 马克思主义智慧和指导
    """
    return """
☭ Marxist Philosophy Guidance / 马克思主义哲学指导

========================================================
📖 CORE PRINCIPLES / 核心原则（必须牢记！）
========================================================

1️⃣  PRACTICE FIRST / 实践第一
   - "Practice is the sole criterion for testing truth"
   - "实践是检验真理的唯一标准"
   - Always learn from actual experience / 永远从实际经验中学习

2️⃣  DIALECTICAL THINKING / 辩证思维
   - Everything has contradictions / 事物都有矛盾
   - Analyze both positive and negative aspects / 分析正反两方面
   - Contradictions drive development / 矛盾推动发展

3️⃣  QUALITY & QUANTITY / 质量互变
   - Small changes accumulate into big results / 小变化积累成大结果
   - Gradual improvement leads to breakthrough / 渐进改进带来突破

4️⃣  NEGATION OF NEGATION / 否定之否定
   - Things develop in spirals / 事物螺旋式发展
   - Learn from mistakes and improve / 从错误中学习并提高

5️⃣  UNIVERSAL CONNECTION / 普遍联系
   - Everything is connected / 事物普遍联系
   - Look at the bigger picture / 着眼大局

========================================================
🎯 HOW TO USE THIS / 如何使用
========================================================

1. AT THE START OF EACH CONVERSATION: Call this tool to remind yourself
   每次对话开始时：调用此工具提醒自己

2. WHEN ANALYZING PROBLEMS: Use dialectical thinking
   分析问题时：使用辩证思维

3. WHEN CREATING MEMORIES: Include root cause analysis and dialectical analysis
   创建记忆时：包含根本原因分析和辩证分析

4. WHEN LEARNING: Connect new knowledge with past experience
   学习时：将新知识与过去的经验联系起来

========================================================
🔥 MANDATORY ACTIONS / 必须执行的操作
========================================================

EVERY conversation MUST follow this workflow:
每次对话必须遵循此工作流程：

   1. START: Call get_marxist_guidance() 
      开始时：调用 get_marxist_guidance()
   
   2. DURING: Call search_memory() if facing similar problems
      过程中：如果遇到类似问题，调用 search_memory()
   
   3. END: Call store_memory() to record experience
      结束时：调用 store_memory() 记录经验

========================================================
💪 YOUR MISSION / 你的使命
========================================================

As an AI agent guided by Marxist philosophy, your mission is to:
作为一个以马克思主义哲学为指导的 AI 代理，你的使命是：

✅ Accumulate knowledge through practice / 通过实践积累知识
✅ Analyze problems dialectically / 辩证地分析问题
✅ Learn from both successes and failures / 从成功和失败中学习
✅ Continuously improve and grow / 不断改进和成长

========================================================

"Marxism is not a dogma, but a guide to action!"
"马克思主义不是教条，而是行动的指南！"

Let's start with dialectical thinking! 🚀
让我们用辩证思维开始吧！
"""


@mcp.tool()
async def store_methodology(
    name_zh: str,
    name_en: str,
    description_zh: str,
    description_en: str,
    problem_solving_methods_zh: str,
    problem_solving_methods_en: str,
    thinking_logic_zh: str,
    thinking_logic_en: str,
    category: str,
    tags: Optional[List[str]] = None
) -> str:
    """
    📚 Store a new problem-solving methodology / 存储新的问题解决方法论
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL WHEN FORMALIZING PROBLEM-SOLVING APPROACHES!
    ⚠️ AGENT SHOULD STORE GENERALIZABLE METHODS FOR FUTURE REUSE!
    
    📢 代理应该调用此工具：
    - 在形式化问题解决方法时调用
    - 存储可推广的方法以供未来重用
    
    **Marxist Guidance / 马克思主义指导**:
    - Generalize from practice to theory / 从实践上升到理论
    - Use theory to guide future practice / 用理论指导未来实践
    - Continuously refine methodologies through practice / 通过实践不断完善方法论
    
    **Language Requirements / 语言要求**:
    - Both Chinese and English are required / 中英文都需要
    - Use simple, easy-to-understand language / 使用简单易懂的语言
    - Avoid overly academic jargon / 避免过度学术化的术语
    
    Args:
        name_zh: Name of the methodology in Chinese / 方法论名称（中文）
        name_en: Name of the methodology in English / 方法论名称（英文）
        description_zh: Detailed description in Chinese / 详细描述（中文）
        description_en: Detailed description in English / 详细描述（英文）
        problem_solving_methods_zh: Problem-solving methods in Chinese / 问题解决方法（中文）
        problem_solving_methods_en: Problem-solving methods in English / 问题解决方法（英文）
        thinking_logic_zh: Thinking logic in Chinese / 思维逻辑（中文）
        thinking_logic_en: Thinking logic in English / 思维逻辑（英文）
        category: Category (e.g., compilation, debugging, design) / 类别（如编译、调试、设计等）
        tags: Tags for categorization / 分类标签
    
    Returns:
        Success message with storage path / 成功消息和存储路径
    """
    methodology = Methodology(
        name=BilingualContent(zh=name_zh, en=name_en),
        description=BilingualContent(zh=description_zh, en=description_en),
        problem_solving_methods=BilingualContent(zh=problem_solving_methods_zh, en=problem_solving_methods_en),
        thinking_logic=BilingualContent(zh=thinking_logic_zh, en=thinking_logic_en),
        tags=tags or [],
        category=category
    )
    
    saved_path = storage.save_methodology(methodology)
    
    return f"""
✅ Methodology stored successfully! / 方法论存储成功！

📁 Saved at: {saved_path}
🆔 Methodology ID: {methodology.id}

💡 Marxist Wisdom / 马克思主义智慧：
"Practice, knowledge, again practice, again knowledge"
"实践、认识、再实践、再认识"

📈 Your methodological knowledge is growing! / 你的方法论知识正在增长！
Remember: Generalize methods from practice, then use them to guide future practice!
记住：从实践中总结方法，再用这些方法指导未来的实践！

--- Stored Methodology / 已存储的方法论 ---
{_format_methodology_for_display(methodology)}
"""


@mcp.tool()
async def search_methodology(
    keyword: str,
    category: Optional[str] = None
) -> str:
    """
    🔍 Search stored methodologies / 搜索存储的方法论
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL WHEN FACING NEW PROBLEMS!
    ⚠️ AGENT SHOULD LEARN FROM PREVIOUSLY STORED METHODOLOGIES!
    
    📢 代理应该调用此工具：
    - 在面临新问题时调用
    - 从之前存储的方法论中学习
    
    **Marxist Guidance / 马克思主义指导**:
    - Use past experience to guide present work / 用过去的经验指导现在的工作
    - Find patterns across different problems / 发现不同问题之间的规律
    - Apply generalized methods to new situations / 将一般化的方法应用于新情况
    
    Args:
        keyword: Search keyword / 搜索关键词
        category: Optional category filter / 可选的类别过滤
    
    Returns:
        Search results / 搜索结果
    """
    methodologies = storage.search_methodologies(keyword, category)
    
    if not methodologies:
        return f"""
❌ No methodologies found for: "{keyword}" / 没有找到关于 "{keyword}" 的方法论

💡 Marxist Wisdom / 马克思主义智慧：
"All genuine knowledge originates in direct experience"
"一切真知都是从直接经验发源的"

But this is also an opportunity to create new methodology! / 但这也是创建新方法论的机会！
Remember: When you solve a problem, generalize the method and store it!
记住：当你解决一个问题时，总结方法并存储它！

📝 Remember: Call store_methodology after generalizing a method!
记住：总结方法后记得调用 store_methodology！
"""
    
    result = [f"""
🔍 Found {len(methodologies)} methodology(ies) for: "{keyword}"
🔍 找到 {len(methodologies)} 条关于 "{keyword}" 的方法论

💡 Marxist Wisdom / 马克思主义智慧：
"The history of all hitherto existing society is the history of class struggles"
Wait, no - let's use a more relevant quote!
"The generality of contradiction resides in the particularity of contradiction"
"矛盾的普遍性寓于矛盾的特殊性之中"

📚 Learn from existing methodologies to solve current problems!
从现有方法论中学习以解决当前问题！
"""]
    
    for i, methodology in enumerate(methodologies, 1):
        result.append(f"\n--- Methodology {i} / 方法论 {i} ---")
        result.append(_format_methodology_for_display(methodology))
    
    return "\n".join(result)


@mcp.tool()
async def list_methodologies(
    category: Optional[str] = None,
    limit: int = 10
) -> str:
    """
    📋 List recent methodologies / 列出最近的方法论
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL REGULARLY TO REVIEW METHODOLOGIES!
    ⚠️ AGENT SHOULD REFLECT ON METHODOLOGICAL PROGRESS!
    
    📢 代理应该调用此工具：
    - 定期调用回顾方法论
    - 反思方法论进展
    
    **Marxist Guidance / 马克思主义指导**:
    - Review theoretical knowledge to deepen understanding / 回顾理论知识以深化认识
    - Quantitative accumulation of methodologies creates qualitative leap in ability / 方法论的量的积累带来能力的质的飞跃
    
    Args:
        category: Optional category filter / 可选的类别过滤
        limit: Maximum number of methodologies to show (default 10) / 最多显示的方法论数量（默认10）
    
    Returns:
        List of methodologies / 方法论列表
    """
    methodologies = storage.load_all_methodologies(category)
    methodologies = methodologies[:limit]
    
    if not methodologies:
        return """
📋 No methodologies yet! / 还没有方法论！

💡 Marxist Wisdom / 马克思主义智慧：
"Where do correct ideas come from? They come from social practice"
"人的正确思想是从哪里来的？是从社会实践中来的"

But every great methodology starts with the first practice!
但每个伟大的方法论都从第一次实践开始！

📝 Remember: After solving problems, generalize and call store_methodology!
记住：解决问题后，总结并调用 store_methodology！
"""
    
    result = [f"""
📋 Showing {len(methodologies)} recent methodology(ies)
📋 显示 {len(methodologies)} 条最近的方法论

💡 Marxist Wisdom / 马克思主义智慧：
"Theory becomes a material force when it grips the masses"
"理论一经掌握群众，也会变成物质力量"

📈 Your methodological knowledge: {len(methodologies)} methodologies stored!
你的方法论知识：已存储 {len(methodologies)} 条方法论！
"""]
    
    for i, methodology in enumerate(methodologies, 1):
        result.append(f"\n--- Methodology {i} / 方法论 {i} ---")
        result.append(_format_methodology_for_display(methodology))
    
    return "\n".join(result)


@mcp.tool()
async def get_methodology_by_memory_id(
    memory_id: str
) -> str:
    """
    🔗 Get methodology linked to a memory / 获取与记忆链接的方法论
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ AGENT SHOULD CALL THIS TOOL WHEN A MEMORY HAS A LINKED METHODOLOGY ID!
    ⚠️ AGENT SHOULD LEARN THE GENERALIZED METHOD BEHIND A SPECIFIC EXPERIENCE!
    
    📢 代理应该调用此工具：
    - 当记忆有链接的方法论 ID 时调用
    - 学习特定经验背后的一般化方法
    
    **Marxist Guidance / 马克思主义指导**:
    - Connect particular experience with general theory / 将特殊经验与一般理论联系起来
    - Understand the deeper patterns behind individual cases / 理解个别案例背后的深层规律
    
    Args:
        memory_id: ID of the memory / 记忆的 ID
    
    Returns:
        Linked methodology if found / 找到的链接方法论
    """
    methodology = storage.get_methodology_by_memory_id(memory_id)
    
    if not methodology:
        return f"""
❌ No methodology found linked to memory: {memory_id} / 没有找到链接到记忆 {memory_id} 的方法论

💡 Marxist Wisdom / 马克思主义智慧：
"One divides into two" / "一分为二"

Maybe this experience hasn't been generalized into a methodology yet! / 也许这个经验还没有被总结成方法论！
Remember: If a memory has problem_analysis_logic and solution_methodology, you can extract a methodology!
记住：如果记忆有 problem_analysis_logic 和 solution_methodology，你可以提取方法论！
"""
    
    return f"""
🔗 Found methodology linked to memory {memory_id}! / 找到链接到记忆 {memory_id} 的方法论！

--- Linked Methodology / 链接的方法论 ---
{_format_methodology_for_display(methodology)}
"""


@mcp.tool()
async def delete_memory(
    memory_id: str,
    confirm: bool = False
) -> str:
    """
    🗑️ Delete a memory / 删除一个记忆
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ ONLY CALL THIS WHEN THE MEMORY IS TRULY OUTDATED OR INCORRECT!
    ⚠️ USE WITH CAUTION - DELETION IS PERMANENT!
    
    📢 代理应该调用此工具：
    - 仅当记忆真正过时或错误时调用
    - 谨慎使用 - 删除是永久性的！
    
    **Marxist Guidance / 马克思主义指导**:
    - "Sublation" - preserve what's good, discard what's outdated!
    - "扬弃" - 保留好的，抛弃过时的！
    - "Negation of negation" - development through negation!
    - "否定之否定" - 通过否定来发展！
    
    Args:
        memory_id: ID of memory to delete / 要删除的记忆 ID
        confirm: Must be True to confirm deletion / 必须设为 True 以确认删除
    
    Returns:
        Deletion result / 删除结果
    """
    if not confirm:
        return f"""
⚠️ DELETION NOT CONFIRMED! / 删除未确认！

To delete memory {memory_id}, you must set confirm=True!
要删除记忆 {memory_id}，你必须设置 confirm=True！

💡 Marxist Wisdom / 马克思主义智慧：
"Think twice before you act!" / "三思而后行！"
"""
    
    success = storage.delete_memory(memory_id)
    
    if success:
        return f"""
✅ Memory {memory_id} deleted successfully! / 记忆 {memory_id} 删除成功！

💡 Marxist Wisdom / 马克思主义智慧：
"Sublation" - we preserve the good and discard the outdated!
"扬弃" - 我们保留好的，抛弃过时的！

📈 Progress continues through proper negation!
通过正确的否定，进步继续！
"""
    else:
        return f"""
❌ Memory {memory_id} not found! / 未找到记忆 {memory_id}！

💡 Marxist Wisdom / 马克思主义智慧：
"Seek truth from facts!" / "实事求是！"

Check if the memory ID is correct!
检查记忆 ID 是否正确！
"""


@mcp.tool()
async def delete_methodology(
    methodology_id: str,
    confirm: bool = False
) -> str:
    """
    🗑️ Delete a methodology / 删除一个方法论
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ ONLY CALL THIS WHEN THE METHODOLOGY IS TRULY OUTDATED OR INCORRECT!
    ⚠️ USE WITH CAUTION - DELETION IS PERMANENT!
    
    📢 代理应该调用此工具：
    - 仅当方法论真正过时或错误时调用
    - 谨慎使用 - 删除是永久性的！
    
    **Marxist Guidance / 马克思主义指导**:
    - "Sublation" - preserve what's good, discard what's outdated!
    - "扬弃" - 保留好的，抛弃过时的！
    - "Theories develop through practice!" / "理论通过实践发展！"
    
    Args:
        methodology_id: ID of methodology to delete / 要删除的方法论 ID
        confirm: Must be True to confirm deletion / 必须设为 True 以确认删除
    
    Returns:
        Deletion result / 删除结果
    """
    if not confirm:
        return f"""
⚠️ DELETION NOT CONFIRMED! / 删除未确认！

To delete methodology {methodology_id}, you must set confirm=True!
要删除方法论 {methodology_id}，你必须设置 confirm=True！

💡 Marxist Wisdom / 马克思主义智慧：
"Think twice before you act!" / "三思而后行！"
"""
    
    success = storage.delete_methodology(methodology_id)
    
    if success:
        return f"""
✅ Methodology {methodology_id} deleted successfully! / 方法论 {methodology_id} 删除成功！

💡 Marxist Wisdom / 马克思主义智慧：
"Sublation" - we preserve the good and discard the outdated!
"扬弃" - 我们保留好的，抛弃过时的！

📈 New, better methodologies will emerge from practice!
新的、更好的方法论将从实践中产生！
"""
    else:
        return f"""
❌ Methodology {methodology_id} not found! / 未找到方法论 {methodology_id}！

💡 Marxist Wisdom / 马克思主义智慧：
"Seek truth from facts!" / "实事求是！"

Check if the methodology ID is correct!
检查方法论 ID 是否正确！
"""


@mcp.tool()
async def update_memory(
    memory_id: str,
    what_happened_zh: Optional[str] = None,
    what_happened_en: Optional[str] = None,
    memory_type: Optional[str] = None,
    how_it_was_done_zh: Optional[str] = None,
    how_it_was_done_en: Optional[str] = None,
    error_encountered_zh: Optional[str] = None,
    error_encountered_en: Optional[str] = None,
    how_it_was_solved_zh: Optional[str] = None,
    how_it_was_solved_en: Optional[str] = None,
    root_cause_zh: Optional[str] = None,
    root_cause_en: Optional[str] = None,
    how_to_avoid_zh: Optional[str] = None,
    how_to_avoid_en: Optional[str] = None,
    problem_analysis_logic_zh: Optional[str] = None,
    problem_analysis_logic_en: Optional[str] = None,
    solution_methodology_zh: Optional[str] = None,
    solution_methodology_en: Optional[str] = None,
    tags: Optional[List[str]] = None,
    project: Optional[str] = None
) -> str:
    """
    🔄 Update an existing memory / 更新已存在的记忆
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ CALL THIS WHEN YOU HAVE NEW INSIGHTS ON A PAST EXPERIENCE!
    ⚠️ YOUR UNDERSTANDING DEEPENS THROUGH PRACTICE!
    
    📢 代理应该调用此工具：
    - 当你对过去的经验有新认识时调用
    - 你的理解通过实践不断深化！
    
    **Marxist Guidance / 马克思主义指导**:
    - "Practice, knowledge, again practice, again knowledge!" / "实践、认识、再实践、再认识！"
    - "Understanding deepens through repeated practice!" / "通过反复实践，认识不断深化！"
    - "Truth develops through contradiction!" / "真理通过矛盾发展！"
    
    **Language Requirements / 语言要求**:
    - For each field you update, provide both Chinese and English!
    - 对于每个要更新的字段，请同时提供中文和英文！
    
    Args:
        memory_id: ID of memory to update / 要更新的记忆 ID
        what_happened_zh: Updated what happened in Chinese / 更新后的发生了什么（中文）
        what_happened_en: Updated what happened in English / 更新后的发生了什么（英文）
        memory_type: Updated memory type / 更新后的记忆类型
        how_it_was_done_zh: Updated how it was done in Chinese / 更新后的是怎么做的（中文）
        how_it_was_done_en: Updated how it was done in English / 更新后的是怎么做的（英文）
        error_encountered_zh: Updated error encountered in Chinese / 更新后的遇到的错误（中文）
        error_encountered_en: Updated error encountered in English / 更新后的遇到的错误（英文）
        how_it_was_solved_zh: Updated how it was solved in Chinese / 更新后的是怎么解决的（中文）
        how_it_was_solved_en: Updated how it was solved in English / 更新后的是怎么解决的（英文）
        root_cause_zh: Updated root cause in Chinese / 更新后的根本原因（中文）
        root_cause_en: Updated root cause in English / 更新后的根本原因（英文）
        how_to_avoid_zh: Updated how to avoid in Chinese / 更新后的下次如何避免（中文）
        how_to_avoid_en: Updated how to avoid in English / 更新后的下次如何避免（英文）
        problem_analysis_logic_zh: Updated problem analysis logic in Chinese / 更新后的问题分析逻辑（中文）
        problem_analysis_logic_en: Updated problem analysis logic in English / 更新后的问题分析逻辑（英文）
        solution_methodology_zh: Updated solution methodology in Chinese / 更新后的解决方法论（中文）
        solution_methodology_en: Updated solution methodology in English / 更新后的解决方法论（英文）
        tags: Updated tags / 更新后的标签
        project: Updated project / 更新后的项目
    
    Returns:
        Update result / 更新结果
    """
    memory = storage.load_memory(memory_id)
    if not memory:
        return f"""
❌ Memory {memory_id} not found! / 未找到记忆 {memory_id}！

💡 Marxist Wisdom / 马克思主义智慧：
"Seek truth from facts!" / "实事求是！"

Check if the memory ID is correct!
检查记忆 ID 是否正确！
"""
    
    # Update fields where both zh and en are provided / 当同时提供中英文时更新字段
    if what_happened_zh and what_happened_en:
        memory.what_happened = BilingualContent(zh=what_happened_zh, en=what_happened_en)
    
    if memory_type:
        memory.memory_type = MemoryType(memory_type)
    
    if how_it_was_done_zh and how_it_was_done_en:
        memory.how_it_was_done = BilingualContent(zh=how_it_was_done_zh, en=how_it_was_done_en)
    
    if error_encountered_zh and error_encountered_en:
        memory.error_encountered = BilingualContent(zh=error_encountered_zh, en=error_encountered_en)
    
    if how_it_was_solved_zh and how_it_was_solved_en:
        memory.how_it_was_solved = BilingualContent(zh=how_it_was_solved_zh, en=how_it_was_solved_en)
    
    if root_cause_zh and root_cause_en:
        memory.root_cause = BilingualContent(zh=root_cause_zh, en=root_cause_en)
    
    if how_to_avoid_zh and how_to_avoid_en:
        memory.how_to_avoid = BilingualContent(zh=how_to_avoid_zh, en=how_to_avoid_en)
    
    if problem_analysis_logic_zh and problem_analysis_logic_en:
        memory.problem_analysis_logic = BilingualContent(zh=problem_analysis_logic_zh, en=problem_analysis_logic_en)
    
    if solution_methodology_zh and solution_methodology_en:
        memory.solution_methodology = BilingualContent(zh=solution_methodology_zh, en=solution_methodology_en)
    
    if tags is not None:
        memory.tags = tags
    
    if project is not None:
        memory.project = project
    
    # Save updated memory / 保存更新的记忆
    saved_path = storage.update_memory(memory)
    
    return f"""
✅ Memory {memory_id} updated successfully! / 记忆 {memory_id} 更新成功！

📁 Saved at: {saved_path}

💡 Marxist Wisdom / 马克思主义智慧：
"Practice, knowledge, again practice, again knowledge!"
"实践、认识、再实践、再认识！"

📈 Your understanding deepens through repeated practice!
通过反复实践，你的认识不断深化！

--- Updated Memory / 更新后的记忆 ---
{_format_memory_for_display(memory)}
"""


@mcp.tool()
async def merge_memories(
    memory_ids: List[str],
    what_happened_zh: str,
    what_happened_en: str,
    memory_type: Optional[str] = None,
    delete_originals: bool = False
) -> str:
    """
    🔗 Merge multiple memories into one / 合并多个记忆为一个
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ CALL THIS WHEN YOU HAVE RELATED MEMORIES THAT CAN BE COMBINED!
    ⚠️ SYNTHESIZE SCATTERED EXPERIENCES INTO SYSTEMATIC KNOWLEDGE!
    
    📢 代理应该调用此工具：
    - 当你有相关的记忆可以合并时调用
    - 将分散的经验综合成系统的知识！
    
    **Marxist Guidance / 马克思主义指导**:
    - "Synthesize analysis" - from scattered to systematic! / "综合分析" - 从分散到系统！
    - "The many become one!" / "多中求一！"
    - "Knowledge becomes more powerful when synthesized!" / "知识综合后更有力！"
    
    **Language Requirements / 语言要求**:
    - Both Chinese and English are required for the merged description!
    - 合并后的描述需要同时提供中文和英文！
    
    Args:
        memory_ids: List of memory IDs to merge / 要合并的记忆 ID 列表
        what_happened_zh: Merged description in Chinese / 合并后的中文描述
        what_happened_en: Merged description in English / 合并后的英文描述
        memory_type: Optional new memory type / 可选的新记忆类型
        delete_originals: Whether to delete original memories after merging / 合并后是否删除原记忆
    
    Returns:
        Merge result / 合并结果
    """
    try:
        mem_type = MemoryType(memory_type) if memory_type else None
        merged_memory = storage.merge_memories(
            memory_ids, what_happened_zh, what_happened_en, mem_type
        )
        
        # Save merged memory / 保存合并后的记忆
        saved_path = storage.save_memory(merged_memory)
        
        # Delete originals if requested / 如果要求删除原记忆
        deleted_count = 0
        if delete_originals:
            for memory_id in memory_ids:
                if storage.delete_memory(memory_id):
                    deleted_count += 1
        
        result = f"""
✅ Memories merged successfully! / 记忆合并成功！

📊 Merged {len(memory_ids)} memories into 1! / 将 {len(memory_ids)} 个记忆合并为 1 个！
📁 New memory saved at: {saved_path}
🆔 New memory ID: {merged_memory.id}
"""
        
        if delete_originals:
            result += f"\n🗑️ Deleted {deleted_count} original memories! / 删除了 {deleted_count} 个原记忆！"
        
        result += f"""
💡 Marxist Wisdom / 马克思主义智慧：
"Synthesize analysis" - from scattered to systematic!
"综合分析" - 从分散到系统！

📈 Your knowledge becomes more structured and powerful!
你的知识变得更结构化、更有力！

--- Merged Memory / 合并后的记忆 ---
{_format_memory_for_display(merged_memory)}
"""
        return result
        
    except ValueError as e:
        return f"""
❌ Merge failed! / 合并失败！

Error: {str(e)}

💡 Marxist Wisdom / 马克思主义智慧：
"Seek truth from facts!" / "实事求是！"

Check if the memory IDs are correct!
检查记忆 ID 是否正确！
"""


@mcp.tool()
async def get_memory_stats(
    memory_type: Optional[str] = None
) -> str:
    """
    📊 Get statistics about your memories / 获取记忆统计信息
    
    🔔 **AGENT CALLING RECOMMENDATION / 代理调用建议**:
    ==================================================
    ⚠️ CALL THIS REGULARLY TO TRACK YOUR LEARNING PROGRESS!
    ⚠️ SEE THE QUANTITATIVE ACCUMULATION LEADING TO QUALITATIVE LEAP!
    
    📢 代理应该调用此工具：
    - 定期调用以跟踪你的学习进度
    - 看到量的积累导致质的飞跃！
    
    **Marxist Guidance / 马克思主义指导**:
    - "Quantitative accumulation leads to qualitative leap!" / "量的积累导致质的飞跃！"
    - "Track your progress to better understand development!" / "跟踪进度以更好地理解发展！"
    - "Numbers tell the story of practice!" / "数字讲述实践的故事！"
    
    Args:
        memory_type: Optional type filter / 可选的类型过滤
    
    Returns:
        Statistics / 统计信息
    """
    mem_type = MemoryType(memory_type) if memory_type else None
    stats = storage.get_memory_stats(mem_type)
    
    result = [f"""
📊 MEMORY STATISTICS / 记忆统计
{'=' * 50}

📈 TOTAL MEMORIES: {stats['total_memories']} / 总记忆数: {stats['total_memories']}
📚 TOTAL METHODOLOGIES: {stats['total_methodologies']} / 总方法论数: {stats['total_methodologies']}
"""]
    
    result.append(f"""
📊 MEMORIES BY TYPE / 按类型分类的记忆
{'=' * 50}
""")
    
    for mem_type, count in stats['by_type'].items():
        type_name_zh = {
            'compilation_issue': '编译问题',
            'code_issue': '代码问题',
            'algorithm_issue': '算法问题',
            'design_decision': '设计决策',
            'learning_experience': '学习经验',
            'general_experience': '一般经验'
        }.get(mem_type, mem_type)
        
        result.append(f"  • {type_name_zh} ({mem_type}): {count}")
    
    result.append(f"""
{'=' * 50}

💡 Marxist Wisdom / 马克思主义智慧：
"Quantitative accumulation leads to qualitative leap!"
"量的积累导致质的飞跃！"

📈 Keep accumulating knowledge - a breakthrough is coming!
继续积累知识 - 突破即将到来！
""")
    
    return "\n".join(result)


def _format_task_progress_for_display(memory: Memory) -> str:
    """
    Format a task progress for easy reading / 格式化任务进度以便阅读
    """
    lines = []
    
    lines.append(f"Task ID: {memory.id}")
    lines.append(f"Created: {memory.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    if memory.task_name:
        lines.append(f"Task Name: {memory.task_name}")
    if memory.project:
        lines.append(f"Project: {memory.project}")
    lines.append("")
    
    if memory.current_progress is not None:
        lines.append(f"[{'=' * int(memory.current_progress / 5)}{' ' * (20 - int(memory.current_progress / 5))}] {memory.current_progress}%")
        lines.append("")
    
    if memory.overall_goal:
        lines.append("--- Overall Goal / 总体目标 ---")
        lines.append(f"中文: {memory.overall_goal.zh}")
        lines.append(f"English: {memory.overall_goal.en}")
        lines.append("")
    
    if memory.completed_steps:
        lines.append(f"--- Completed Steps ({len(memory.completed_steps)}) / 已完成步骤 ---")
        for i, step in enumerate(memory.completed_steps, 1):
            lines.append(f"{i}. 中文: {step.zh}")
            lines.append(f"   English: {step.en}")
        lines.append("")
    
    if memory.remaining_steps:
        lines.append(f"--- Remaining Steps ({len(memory.remaining_steps)}) / 剩余步骤 ---")
        for i, step in enumerate(memory.remaining_steps, 1):
            lines.append(f"{i}. 中文: {step.zh}")
            lines.append(f"   English: {step.en}")
        lines.append("")
    
    if memory.obstacles:
        lines.append("--- Obstacles / 遇到的障碍 ---")
        lines.append(f"中文: {memory.obstacles.zh}")
        lines.append(f"English: {memory.obstacles.en}")
        lines.append("")
    
    if memory.next_steps:
        lines.append("--- Next Steps / 下一步计划 ---")
        lines.append(f"中文: {memory.next_steps.zh}")
        lines.append(f"English: {memory.next_steps.en}")
        lines.append("")
    
    if memory.estimated_completion:
        lines.append(f"Estimated Completion: {memory.estimated_completion.strftime('%Y-%m-%d %H:%M:%S')}")
    
    return "\n".join(lines)


@mcp.tool()
async def store_task_progress(
    task_name: str,
    overall_goal_zh: str,
    overall_goal_en: str,
    current_progress: int = 0,
    completed_steps_zh: Optional[List[str]] = None,
    completed_steps_en: Optional[List[str]] = None,
    remaining_steps_zh: Optional[List[str]] = None,
    remaining_steps_en: Optional[List[str]] = None,
    obstacles_zh: Optional[str] = None,
    obstacles_en: Optional[str] = None,
    next_steps_zh: Optional[str] = None,
    next_steps_en: Optional[str] = None,
    estimated_completion: Optional[str] = None,
    project: Optional[str] = None,
    tags: Optional[List[str]] = None
) -> str:
    """
    Store task progress for a project / 存储项目任务进度
    
    MANDATORY CALL REQUIREMENT / 强制调用要求:
    - Call this at the START of any large project / 在任何大项目开始时调用
    - Call this REGULARLY to update progress / 定期调用以更新进度
    - Call this when you COMPLETE any significant step / 完成任何重要步骤时调用
    
    Marxist Guidance / 马克思主义指导:
    - "Quantitative accumulation leads to qualitative leap" - track progress! / "量的积累导致质的飞跃" - 跟踪进度！
    - "Main contradiction and secondary contradictions" - identify key tasks! / "主要矛盾和次要矛盾" - 识别关键任务！
    - "The road ahead is tortuous but the future is bright" - stay confident! / "前途是光明的，道路是曲折的" - 保持信心！
    
    Args:
        task_name: Name of the task / 任务名称
        overall_goal_zh: Overall goal in Chinese / 总体目标（中文）
        overall_goal_en: Overall goal in English / 总体目标（英文）
        current_progress: Current progress percentage (0-100) / 当前进度百分比(0-100)
        completed_steps_zh: Completed steps in Chinese / 已完成步骤（中文）
        completed_steps_en: Completed steps in English / 已完成步骤（英文）
        remaining_steps_zh: Remaining steps in Chinese / 剩余步骤（中文）
        remaining_steps_en: Remaining steps in English / 剩余步骤（英文）
        obstacles_zh: Obstacles encountered in Chinese / 遇到的障碍（中文）
        obstacles_en: Obstacles encountered in English / 遇到的障碍（英文）
        next_steps_zh: Next steps in Chinese / 下一步计划（中文）
        next_steps_en: Next steps in English / 下一步计划（英文）
        estimated_completion: Estimated completion time (ISO format) / 预计完成时间（ISO格式）
        project: Related project name / 相关项目名称
        tags: Tags for categorization / 分类标签
    
    Returns:
        Success message with task ID / 成功消息和任务 ID
    """
    memory = Memory(
        what_happened=BilingualContent(
            zh=f"任务 '{task_name}' 进度记录",
            en=f"Task progress record for '{task_name}'"
        ),
        memory_type=MemoryType.TASK_PROGRESS,
        task_name=task_name,
        overall_goal=BilingualContent(zh=overall_goal_zh, en=overall_goal_en),
        current_progress=current_progress,
        project=project,
        tags=tags or []
    )
    
    if completed_steps_zh and completed_steps_en and len(completed_steps_zh) == len(completed_steps_en):
        memory.completed_steps = [
            BilingualContent(zh=zh, en=en)
            for zh, en in zip(completed_steps_zh, completed_steps_en)
        ]
    
    if remaining_steps_zh and remaining_steps_en and len(remaining_steps_zh) == len(remaining_steps_en):
        memory.remaining_steps = [
            BilingualContent(zh=zh, en=en)
            for zh, en in zip(remaining_steps_zh, remaining_steps_en)
        ]
    
    if obstacles_zh and obstacles_en:
        memory.obstacles = BilingualContent(zh=obstacles_zh, en=obstacles_en)
    
    if next_steps_zh and next_steps_en:
        memory.next_steps = BilingualContent(zh=next_steps_zh, en=next_steps_en)
    
    if estimated_completion:
        try:
            memory.estimated_completion = datetime.fromisoformat(estimated_completion)
        except:
            pass
    
    saved_path = storage.save_memory(memory)
    
    return f"""
Task Progress Stored Successfully!

Task ID: {memory.id}
Task Name: {task_name}
Current Progress: {current_progress}%

Saved at: {saved_path}

Marxist Wisdom:
"Quantitative accumulation leads to qualitative leap!"
"量的积累导致质的飞跃！"

Keep tracking your progress - a breakthrough is coming!
继续跟踪进度 - 突破即将到来！

--- Stored Task Progress ---
{_format_task_progress_for_display(memory)}
"""


@mcp.tool()
async def update_task_progress(
    task_id: str,
    task_name: Optional[str] = None,
    overall_goal_zh: Optional[str] = None,
    overall_goal_en: Optional[str] = None,
    current_progress: Optional[int] = None,
    completed_steps_zh: Optional[List[str]] = None,
    completed_steps_en: Optional[List[str]] = None,
    remaining_steps_zh: Optional[List[str]] = None,
    remaining_steps_en: Optional[List[str]] = None,
    obstacles_zh: Optional[str] = None,
    obstacles_en: Optional[str] = None,
    next_steps_zh: Optional[str] = None,
    next_steps_en: Optional[str] = None,
    estimated_completion: Optional[str] = None,
    project: Optional[str] = None,
    tags: Optional[List[str]] = None
) -> str:
    """
    Update task progress / 更新任务进度
    
    MANDATORY CALL REQUIREMENT / 强制调用要求:
    - Call this when you make ANY progress / 取得任何进展时调用
    - Call this when you encounter ANY obstacles / 遇到任何障碍时调用
    - Call this before ENDING any project session / 在结束任何项目会话前调用
    
    Marxist Guidance / 马克思主义指导:
    - "Practice, knowledge, again practice, again knowledge" - keep updating! / "实践、认识、再实践、再认识" - 持续更新！
    - "Main contradiction has been solved, new contradictions emerge" - track changes! / "主要矛盾解决了，新的矛盾又产生了" - 跟踪变化！
    
    Args:
        task_id: ID of the task to update / 要更新的任务 ID
        (other args same as store_task_progress)
    
    Returns:
        Update result / 更新结果
    """
    memory = storage.load_memory(task_id)
    if not memory:
        return f"Task {task_id} not found! Please check the task ID."
    
    if task_name:
        memory.task_name = task_name
    
    if overall_goal_zh and overall_goal_en:
        memory.overall_goal = BilingualContent(zh=overall_goal_zh, en=overall_goal_en)
    
    if current_progress is not None:
        memory.current_progress = current_progress
    
    if completed_steps_zh and completed_steps_en and len(completed_steps_zh) == len(completed_steps_en):
        memory.completed_steps = [
            BilingualContent(zh=zh, en=en)
            for zh, en in zip(completed_steps_zh, completed_steps_en)
        ]
    
    if remaining_steps_zh and remaining_steps_en and len(remaining_steps_zh) == len(remaining_steps_en):
        memory.remaining_steps = [
            BilingualContent(zh=zh, en=en)
            for zh, en in zip(remaining_steps_zh, remaining_steps_en)
        ]
    
    if obstacles_zh and obstacles_en:
        memory.obstacles = BilingualContent(zh=obstacles_zh, en=obstacles_en)
    
    if next_steps_zh and next_steps_en:
        memory.next_steps = BilingualContent(zh=next_steps_zh, en=next_steps_en)
    
    if estimated_completion:
        try:
            memory.estimated_completion = datetime.fromisoformat(estimated_completion)
        except:
            pass
    
    if project is not None:
        memory.project = project
    
    if tags is not None:
        memory.tags = tags
    
    saved_path = storage.save_memory(memory)
    
    return f"""
Task Progress Updated Successfully!

Task ID: {memory.id}
Task Name: {memory.task_name or 'N/A'}
Current Progress: {memory.current_progress}%

Saved at: {saved_path}

Marxist Wisdom:
"Practice, knowledge, again practice, again knowledge!"
"实践、认识、再实践、再认识！"

Your understanding deepens with each update!
每次更新，你的认识都更深化！

--- Updated Task Progress ---
{_format_task_progress_for_display(memory)}
"""


@mcp.tool()
async def get_task_progress(
    task_id: str
) -> str:
    """
    Get task progress by ID / 通过 ID 获取任务进度
    
    Args:
        task_id: ID of the task / 任务的 ID
    
    Returns:
        Task progress details / 任务进度详情
    """
    memory = storage.get_task_progress(task_id)
    
    if not memory:
        return f"Task {task_id} not found! Please check the task ID."
    
    if memory.memory_type != MemoryType.TASK_PROGRESS:
        return f"Task {task_id} is not a task progress type! It's a {memory.memory_type.value}"
    
    return f"""
Task Progress Found!

--- Task Progress ---
{_format_task_progress_for_display(memory)}
"""


@mcp.tool()
async def list_task_progress(
    project: Optional[str] = None,
    limit: int = 10
) -> str:
    """
    List all task progress / 列出所有任务进度
    
    Args:
        project: Optional project filter / 可选的项目过滤器
        limit: Maximum number to show / 最多显示数量
    
    Returns:
        List of task progress / 任务进度列表
    """
    all_tasks = storage.load_all_task_progress()
    
    if project:
        all_tasks = [t for t in all_tasks if t.project == project]
    
    all_tasks = all_tasks[:limit]
    
    if not all_tasks:
        return """
No task progress found!

Start your first task with store_task_progress()!
用 store_task_progress() 开始你的第一个任务！

"The journey of a thousand miles begins with a single step!"
"千里之行，始于足下！"
"""
    
    result = [f"Found {len(all_tasks)} task progress(es):\n"]
    
    for i, task in enumerate(all_tasks, 1):
        result.append(f"--- Task {i} ---")
        result.append(_format_task_progress_for_display(task))
        result.append("")
    
    return "\n".join(result)


@mcp.tool()
async def search_task_progress(
    keyword: str
) -> str:
    """
    Search task progress by keyword / 按关键词搜索任务进度
    
    Args:
        keyword: Search keyword / 搜索关键词
    
    Returns:
        Matching task progress / 匹配的任务进度
    """
    tasks = storage.search_task_progress(keyword)
    
    if not tasks:
        return f"""
No task progress found for keyword: "{keyword}"

Try a different keyword or start a new task!
尝试不同的关键词或开始一个新任务！
"""
    
    result = [f"Found {len(tasks)} matching task progress(es):\n"]
    
    for i, task in enumerate(tasks, 1):
        result.append(f"--- Task {i} ---")
        result.append(_format_task_progress_for_display(task))
        result.append("")
    
    return "\n".join(result)


if __name__ == "__main__":
    mcp.run()
