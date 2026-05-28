"""
Intelligent Memory MCP Server - Data Models
智能记忆 MCP 服务 - 数据模型

This module defines the data structures for storing memories.
本模块定义了存储记忆的数据结构。
"""

from enum import Enum
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class MemoryType(str, Enum):
    """
    Types of memories / 记忆类型
    
    Using simple, easy-to-understand categories.
    使用简单易懂的分类。
    """
    COMPILATION_ISSUE = "compilation_issue"  # 编译问题
    CODE_ISSUE = "code_issue"  # 代码问题
    ALGORITHM_ISSUE = "algorithm_issue"  # 算法问题
    DESIGN_DECISION = "design_decision"  # 设计决策
    LEARNING_EXPERIENCE = "learning_experience"  # 学习经验
    GENERAL_EXPERIENCE = "general_experience"  # 一般经验
    TASK_PROGRESS = "task_progress"  # 任务进度


class BilingualContent(BaseModel):
    """
    Bilingual content structure - both Chinese and English
    双语内容结构 - 同时包含中文和英文
    """
    model_config = ConfigDict(str_strip_whitespace=True, validate_assignment=True)
    
    zh: str = Field(
        ..., 
        description="Content in Chinese / 中文内容",
        min_length=1
    )
    en: str = Field(
        ..., 
        description="Content in English / 英文内容",
        min_length=1
    )


class Methodology(BaseModel):
    """
    Methodology data model - stores problem-solving methodologies
    方法论数据模型 - 存储问题解决方法论
    
    All content fields are bilingual and written in easy-to-understand language.
    所有内容字段都是双语的，并用通俗易懂的语言编写。
    """
    model_config = ConfigDict(str_strip_whitespace=True, validate_assignment=True)
    
    # Basic information / 基本信息
    id: str = Field(
        default_factory=lambda: datetime.now().strftime("%Y%m%d_%H%M%S_%f"),
        description="Unique methodology ID / 唯一方法论标识"
    )
    created_at: datetime = Field(
        default_factory=datetime.now,
        description="Creation time / 创建时间"
    )
    
    # Name and description / 名称和描述
    name: BilingualContent = Field(
        ...,
        description="Name/title of the methodology / 方法论名称/标题"
    )
    description: BilingualContent = Field(
        ...,
        description="Detailed description / 详细描述"
    )
    
    # Methodology content / 方法论内容
    problem_solving_methods: BilingualContent = Field(
        ...,
        description="Problem solving methods / 问题解决方法"
    )
    thinking_logic: BilingualContent = Field(
        ...,
        description="Thinking logic / 思维逻辑"
    )
    
    # Organization / 组织
    tags: List[str] = Field(
        default_factory=list,
        description="Tags for categorization / 分类标签"
    )
    category: str = Field(
        ...,
        description="Category (e.g., compilation, debugging, design) / 类别（如编译、调试、设计等）"
    )
    
    # Links / 链接
    linked_memory_ids: List[str] = Field(
        default_factory=list,
        description="IDs of memories linked to this methodology / 链接到此方法论的记忆ID"
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON storage / 转换为字典用于 JSON 存储"""
        return {
            "id": self.id,
            "created_at": self.created_at.isoformat(),
            "name": {
                "zh": self.name.zh,
                "en": self.name.en
            },
            "description": {
                "zh": self.description.zh,
                "en": self.description.en
            },
            "problem_solving_methods": {
                "zh": self.problem_solving_methods.zh,
                "en": self.problem_solving_methods.en
            },
            "thinking_logic": {
                "zh": self.thinking_logic.zh,
                "en": self.thinking_logic.en
            },
            "tags": self.tags,
            "category": self.category,
            "linked_memory_ids": self.linked_memory_ids
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Methodology":
        """Create from dictionary / 从字典创建"""
        return cls(
            id=data.get("id"),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now(),
            name=BilingualContent(**data["name"]),
            description=BilingualContent(**data["description"]),
            problem_solving_methods=BilingualContent(**data["problem_solving_methods"]),
            thinking_logic=BilingualContent(**data["thinking_logic"]),
            tags=data.get("tags", []),
            category=data["category"],
            linked_memory_ids=data.get("linked_memory_ids", [])
        )


class Memory(BaseModel):
    """
    Memory data model - stores experience memories
    记忆数据模型 - 存储经验记忆
    
    All content fields are bilingual and written in easy-to-understand language.
    所有内容字段都是双语的，并用通俗易懂的语言编写。
    """
    model_config = ConfigDict(str_strip_whitespace=True, validate_assignment=True)
    
    # Basic information / 基本信息
    id: str = Field(
        default_factory=lambda: datetime.now().strftime("%Y%m%d_%H%M%S_%f"),
        description="Unique memory ID / 唯一记忆标识"
    )
    created_at: datetime = Field(
        default_factory=datetime.now,
        description="Creation time / 创建时间"
    )
    memory_type: MemoryType = Field(
        default=MemoryType.GENERAL_EXPERIENCE,
        description="Type of memory / 记忆类型"
    )
    
    # What happened / 发生了什么
    what_happened: BilingualContent = Field(
        ...,
        description="What happened / 发生了什么事"
    )
    
    # How it was done / 怎么做的
    how_it_was_done: Optional[BilingualContent] = Field(
        default=None,
        description="How it was done / 是怎么做的"
    )
    
    # Errors encountered / 遇到的错误
    error_encountered: Optional[BilingualContent] = Field(
        default=None,
        description="Error encountered / 遇到了什么错误"
    )
    
    # How it was solved / 如何解决的
    how_it_was_solved: Optional[BilingualContent] = Field(
        default=None,
        description="How it was solved / 是如何解决的"
    )
    
    # Root cause analysis (key focus!) / 根本原因分析（重点！）
    root_cause: Optional[BilingualContent] = Field(
        default=None,
        description="Root cause of the problem / 问题的根本原因"
    )
    
    # How to avoid next time / 下次如何避免
    how_to_avoid: Optional[BilingualContent] = Field(
        default=None,
        description="How to avoid similar issues next time / 下次如何避免类似问题"
    )
    
    # Marxist dialectical analysis / 马克思主义辩证分析 (deprecated - use problem_analysis_logic instead)
    dialectical_analysis: Optional[BilingualContent] = Field(
        default=None,
        description="Analysis using dialectical materialism (deprecated) / 用辩证唯物主义进行的分析（已弃用）"
    )
    
    # Problem analysis logic / 问题分析逻辑
    problem_analysis_logic: Optional[BilingualContent] = Field(
        default=None,
        description="Logical analysis of the problem / 问题的逻辑分析"
    )
    
    # Solution methodology / 解决方法论
    solution_methodology: Optional[BilingualContent] = Field(
        default=None,
        description="Methodology for solving the problem / 解决问题的方法论"
    )
    
    # Linked methodology ID / 链接的方法论ID
    linked_methodology_id: Optional[str] = Field(
        default=None,
        description="ID of the linked methodology / 链接的方法论ID"
    )
    
    # Tags for better search / 便于搜索的标签
    tags: List[str] = Field(
        default_factory=list,
        description="Tags for categorization / 分类标签"
    )
    
    # Related project / 相关项目
    project: Optional[str] = Field(
        default=None,
        description="Related project name / 相关项目名称"
    )
    
    # Task progress specific fields / 任务进度专用字段
    task_name: Optional[str] = Field(
        default=None,
        description="Name of the task / 任务名称"
    )
    overall_goal: Optional[BilingualContent] = Field(
        default=None,
        description="Overall goal of the task / 任务的总体目标"
    )
    current_progress: Optional[int] = Field(
        default=None,
        ge=0,
        le=100,
        description="Current progress percentage (0-100) / 当前进度百分比(0-100)"
    )
    completed_steps: Optional[List[BilingualContent]] = Field(
        default=None,
        description="Completed steps / 已完成的步骤"
    )
    remaining_steps: Optional[List[BilingualContent]] = Field(
        default=None,
        description="Remaining steps / 剩余步骤"
    )
    obstacles: Optional[BilingualContent] = Field(
        default=None,
        description="Obstacles encountered / 遇到的障碍"
    )
    next_steps: Optional[BilingualContent] = Field(
        default=None,
        description="Next steps to take / 下一步计划"
    )
    estimated_completion: Optional[datetime] = Field(
        default=None,
        description="Estimated completion time / 预计完成时间"
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON storage / 转换为字典用于 JSON 存储"""
        data = {
            "id": self.id,
            "created_at": self.created_at.isoformat(),
            "memory_type": self.memory_type.value,
            "what_happened": {
                "zh": self.what_happened.zh,
                "en": self.what_happened.en
            },
            "how_it_was_done": {
                "zh": self.how_it_was_done.zh,
                "en": self.how_it_was_done.en
            } if self.how_it_was_done else None,
            "error_encountered": {
                "zh": self.error_encountered.zh,
                "en": self.error_encountered.en
            } if self.error_encountered else None,
            "how_it_was_solved": {
                "zh": self.how_it_was_solved.zh,
                "en": self.how_it_was_solved.en
            } if self.how_it_was_solved else None,
            "root_cause": {
                "zh": self.root_cause.zh,
                "en": self.root_cause.en
            } if self.root_cause else None,
            "how_to_avoid": {
                "zh": self.how_to_avoid.zh,
                "en": self.how_to_avoid.en
            } if self.how_to_avoid else None,
            "dialectical_analysis": {
                "zh": self.dialectical_analysis.zh,
                "en": self.dialectical_analysis.en
            } if self.dialectical_analysis else None,
            "problem_analysis_logic": {
                "zh": self.problem_analysis_logic.zh,
                "en": self.problem_analysis_logic.en
            } if self.problem_analysis_logic else None,
            "solution_methodology": {
                "zh": self.solution_methodology.zh,
                "en": self.solution_methodology.en
            } if self.solution_methodology else None,
            "linked_methodology_id": self.linked_methodology_id,
            "tags": self.tags,
            "project": self.project,
            "task_name": self.task_name,
            "overall_goal": {
                "zh": self.overall_goal.zh,
                "en": self.overall_goal.en
            } if self.overall_goal else None,
            "current_progress": self.current_progress,
            "completed_steps": [
                {"zh": step.zh, "en": step.en}
                for step in self.completed_steps
            ] if self.completed_steps else None,
            "remaining_steps": [
                {"zh": step.zh, "en": step.en}
                for step in self.remaining_steps
            ] if self.remaining_steps else None,
            "obstacles": {
                "zh": self.obstacles.zh,
                "en": self.obstacles.en
            } if self.obstacles else None,
            "next_steps": {
                "zh": self.next_steps.zh,
                "en": self.next_steps.en
            } if self.next_steps else None,
            "estimated_completion": self.estimated_completion.isoformat() if self.estimated_completion else None
        }
        return data
    
    @classmethod
    def from_dict(cls, data: dict) -> "Memory":
        """Create from dictionary / 从字典创建"""
        
        def parse_bilingual_content(content: dict) -> Optional[BilingualContent]:
            """Helper to parse bilingual content / 辅助解析双语内容"""
            return BilingualContent(**content) if content else None
        
        def parse_bilingual_content_list(content_list: list) -> Optional[List[BilingualContent]]:
            """Helper to parse list of bilingual content / 辅助解析双语内容列表"""
            return [BilingualContent(**item) for item in content_list] if content_list else None
        
        return cls(
            id=data.get("id"),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now(),
            memory_type=MemoryType(data.get("memory_type", "general_experience")),
            what_happened=BilingualContent(**data["what_happened"]),
            how_it_was_done=parse_bilingual_content(data.get("how_it_was_done")),
            error_encountered=parse_bilingual_content(data.get("error_encountered")),
            how_it_was_solved=parse_bilingual_content(data.get("how_it_was_solved")),
            root_cause=parse_bilingual_content(data.get("root_cause")),
            how_to_avoid=parse_bilingual_content(data.get("how_to_avoid")),
            dialectical_analysis=parse_bilingual_content(data.get("dialectical_analysis")),
            problem_analysis_logic=parse_bilingual_content(data.get("problem_analysis_logic")),
            solution_methodology=parse_bilingual_content(data.get("solution_methodology")),
            linked_methodology_id=data.get("linked_methodology_id"),
            tags=data.get("tags", []),
            project=data.get("project"),
            task_name=data.get("task_name"),
            overall_goal=parse_bilingual_content(data.get("overall_goal")),
            current_progress=data.get("current_progress"),
            completed_steps=parse_bilingual_content_list(data.get("completed_steps")),
            remaining_steps=parse_bilingual_content_list(data.get("remaining_steps")),
            obstacles=parse_bilingual_content(data.get("obstacles")),
            next_steps=parse_bilingual_content(data.get("next_steps")),
            estimated_completion=datetime.fromisoformat(data["estimated_completion"]) if data.get("estimated_completion") else None
        )
