"""
Intelligent Memory MCP Server - Storage Manager
智能记忆 MCP 服务 - 存储管理器

This module handles file storage operations for memories.
本模块处理记忆的文件存储操作。
"""

import os
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from models import Memory, MemoryType, Methodology, BilingualContent
from config import get_storage_path_from_config


def get_default_storage_dir() -> Path:
    """
    Get default storage directory based on OS and configuration
    根据操作系统和配置获取默认存储目录
    """
    # Check for STORAGE_PATH environment variable first
    # 首先检查 STORAGE_PATH 环境变量
    env_storage_path = os.getenv("STORAGE_PATH")
    if env_storage_path:
        env_dir = Path(env_storage_path)
        try:
            env_dir.mkdir(parents=True, exist_ok=True)
            return env_dir
        except:
            pass  # Fall through to next options
    
    # Check for saved configuration / 检查保存的配置
    config_storage_path = get_storage_path_from_config()
    if config_storage_path:
        config_dir = Path(config_storage_path)
        try:
            config_dir.mkdir(parents=True, exist_ok=True)
            return config_dir
        except:
            pass  # Fall through to default locations
    
    # Default locations / 默认位置
    if sys.platform.startswith("win"):
        # Windows: %APPDATA%/IntelligentMemoryData or %USERPROFILE%/IntelligentMemoryData
        app_data = os.getenv("APPDATA") or os.path.expanduser("~")
        base_dir = Path(app_data) / "IntelligentMemoryData"
    else:
        # Linux/macOS: ~/.intelligent-memory-data
        base_dir = Path.home() / ".intelligent-memory-data"
    
    # Fallback to local directory if there's any issue
    try:
        base_dir.mkdir(parents=True, exist_ok=True)
        return base_dir
    except:
        return Path.cwd() / "intelligent-memory-data"


# Base storage directory / 基础存储目录
# Can be overridden by STORAGE_PATH env var or passed to StorageManager
# 可以通过 STORAGE_PATH 环境变量覆盖或传递给 StorageManager
STORAGE_BASE = get_default_storage_dir()
METHODOLOGY_DIR = STORAGE_BASE / "methodologies"


class StorageManager:
    """
    Manages memory storage operations
    管理记忆存储操作
    """
    
    def __init__(self, base_dir: Optional[Path] = None):
        self.base_dir = base_dir or STORAGE_BASE
        self.methodology_dir = self.base_dir / "methodologies"
        self._ensure_directories()
    
    def _ensure_directories(self):
        """
        Ensure all necessary directories exist
        确保所有必要的目录存在
        """
        # Create base directory / 创建基础目录
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
        # Create type subdirectories / 创建类型子目录
        for memory_type in MemoryType:
            type_dir = self.base_dir / memory_type.value
            type_dir.mkdir(exist_ok=True)
        
        # Create methodology directory / 创建方法论目录
        self.methodology_dir.mkdir(exist_ok=True)
    
    def _get_methodology_path(self, methodology: Methodology) -> Path:
        """
        Get the file path for a methodology
        获取方法论的文件路径
        """
        date_str = methodology.created_at.strftime("%Y%m%d")
        filename = f"{methodology.id}.json"
        return self.methodology_dir / date_str / filename
    
    def save_methodology(self, methodology: Methodology) -> str:
        """
        Save a methodology to file
        保存方法论到文件
        
        Using Marxist philosophy: Practice is the sole criterion for testing truth!
        使用马克思主义哲学：实践是检验真理的唯一标准！
        
        Args:
            methodology: The methodology to save / 要保存的方法论
            
        Returns:
            Path to saved file / 保存的文件路径
        """
        # Get file path / 获取文件路径
        file_path = self._get_methodology_path(methodology)
        
        # Ensure date directory exists / 确保日期目录存在
        file_path.parent.mkdir(exist_ok=True)
        
        # Save to JSON / 保存为 JSON
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(methodology.to_dict(), f, ensure_ascii=False, indent=2)
        
        return str(file_path)
    
    def load_methodology(self, methodology_id: str) -> Optional[Methodology]:
        """
        Load a methodology from file
        从文件加载方法论
        
        Args:
            methodology_id: ID of the methodology to load / 要加载的方法论 ID
            
        Returns:
            Loaded methodology or None / 加载的方法论或 None
        """
        # Search for the methodology file / 搜索方法论文件
        for root, dirs, files in os.walk(self.methodology_dir):
            for file in files:
                if file.startswith(methodology_id) and file.endswith('.json'):
                    file_path = Path(root) / file
                    with open(file_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        return Methodology.from_dict(data)
        return None
    
    def load_all_methodologies(self, category: Optional[str] = None) -> List[Methodology]:
        """
        Load all methodologies, optionally filtered by category
        加载所有方法论，可选择按类别过滤
        
        Through practice we accumulate knowledge!
        通过实践我们积累知识！
        
        Args:
            category: Optional category filter / 可选的类别过滤
            
        Returns:
            List of methodologies / 方法论列表
        """
        methodologies = []
        
        # Search all JSON files in methodology directory / 搜索方法论目录中的所有 JSON 文件
        if self.methodology_dir.exists():
            for root, dirs, files in os.walk(self.methodology_dir):
                for file in files:
                    if file.endswith('.json'):
                        file_path = Path(root) / file
                        try:
                            with open(file_path, 'r', encoding='utf-8') as f:
                                data = json.load(f)
                                methodology = Methodology.from_dict(data)
                                if category is None or methodology.category == category:
                                    methodologies.append(methodology)
                        except Exception:
                            continue
        
        # Sort by creation time (newest first) / 按创建时间排序（最新的在前）
        methodologies.sort(key=lambda m: m.created_at, reverse=True)
        return methodologies
    
    def search_methodologies(self, keyword: str, category: Optional[str] = None) -> List[Methodology]:
        """
        Search methodologies by keyword
        按关键词搜索方法论
        
        Contradiction analysis helps us find what we need!
        矛盾分析帮助我们找到需要的东西！
        
        Args:
            keyword: Search keyword / 搜索关键词
            category: Optional category filter / 可选的类别过滤
            
        Returns:
            List of matching methodologies / 匹配的方法论列表
        """
        all_methodologies = self.load_all_methodologies(category)
        keyword_lower = keyword.lower()
        
        matching_methodologies = []
        for methodology in all_methodologies:
            # Search in all text fields / 在所有文本字段中搜索
            search_text = ""
            search_text += methodology.name.zh + " " + methodology.name.en + " "
            search_text += methodology.description.zh + " " + methodology.description.en + " "
            search_text += methodology.problem_solving_methods.zh + " " + methodology.problem_solving_methods.en + " "
            search_text += methodology.thinking_logic.zh + " " + methodology.thinking_logic.en + " "
            
            if methodology.tags:
                search_text += " ".join(methodology.tags) + " "
            
            if keyword_lower in search_text.lower():
                matching_methodologies.append(methodology)
        
        return matching_methodologies
    
    def extract_methodology_from_memory(self, memory: Memory) -> Optional[Methodology]:
        """
        Extract methodology from a memory (if possible)
        从记忆中提取方法论（如果可能）
        
        Args:
            memory: The memory to extract from / 要提取的记忆
            
        Returns:
            Extracted methodology or None / 提取的方法论或 None
        """
        # Only extract if we have both problem analysis logic and solution methodology
        if not memory.problem_analysis_logic or not memory.solution_methodology:
            return None
        
        # Create methodology name based on memory type
        name_zh = f"{memory.memory_type.value} 问题解决方法论"
        name_en = f"{memory.memory_type.value} Problem Solving Methodology"
        
        # Create description from what happened
        desc_zh = f"基于以下经验总结的方法论：{memory.what_happened.zh}"
        desc_en = f"Methodology summarized from experience: {memory.what_happened.en}"
        
        return Methodology(
            name=BilingualContent(zh=name_zh, en=name_en),
            description=BilingualContent(zh=desc_zh, en=desc_en),
            problem_solving_methods=memory.solution_methodology,
            thinking_logic=memory.problem_analysis_logic,
            tags=memory.tags,
            category=memory.memory_type.value,
            linked_memory_ids=[memory.id]
        )
    
    def link_memory_and_methodology(self, memory: Memory, methodology: Methodology):
        """
        Link a memory and a methodology
        链接记忆和方法论
        
        Args:
            memory: The memory to link / 要链接的记忆
            methodology: The methodology to link / 要链接的方法论
        """
        # Link memory to methodology
        memory.linked_methodology_id = methodology.id
        
        # Link methodology to memory (if not already linked)
        if memory.id not in methodology.linked_memory_ids:
            methodology.linked_memory_ids.append(memory.id)
    
    def get_methodology_by_memory_id(self, memory_id: str) -> Optional[Methodology]:
        """
        Get methodology linked to a memory
        获取链接到记忆的方法论
        
        Args:
            memory_id: ID of the memory / 记忆的 ID
            
        Returns:
            Linked methodology or None / 链接的方法论或 None
        """
        all_methodologies = self.load_all_methodologies()
        for methodology in all_methodologies:
            if memory_id in methodology.linked_memory_ids:
                return methodology
        return None
    
    def _get_memory_path(self, memory: Memory) -> Path:
        """
        Get the file path for a memory
        获取记忆的文件路径
        """
        type_dir = self.base_dir / memory.memory_type.value
        date_str = memory.created_at.strftime("%Y%m%d")
        filename = f"{memory.id}.json"
        return type_dir / date_str / filename
    
    def save_memory(self, memory: Memory) -> str:
        """
        Save a memory to file
        保存记忆到文件
        
        Using Marxist philosophy: Practice is the sole criterion for testing truth!
        使用马克思主义哲学：实践是检验真理的唯一标准！
        
        Args:
            memory: The memory to save / 要保存的记忆
            
        Returns:
            Path to saved file / 保存的文件路径
        """
        # Get file path / 获取文件路径
        file_path = self._get_memory_path(memory)
        
        # Ensure date directory exists / 确保日期目录存在
        file_path.parent.mkdir(exist_ok=True)
        
        # Save to JSON / 保存为 JSON
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(memory.to_dict(), f, ensure_ascii=False, indent=2)
        
        return str(file_path)
    
    def load_memory(self, memory_id: str) -> Optional[Memory]:
        """
        Load a memory from file
        从文件加载记忆
        
        Args:
            memory_id: ID of the memory to load / 要加载的记忆 ID
            
        Returns:
            Loaded memory or None / 加载的记忆或 None
        """
        # Search for the memory file / 搜索记忆文件
        for root, dirs, files in os.walk(self.base_dir):
            for file in files:
                if file.startswith(memory_id) and file.endswith('.json'):
                    file_path = Path(root) / file
                    with open(file_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        return Memory.from_dict(data)
        return None
    
    def load_all_memories(self, memory_type: Optional[MemoryType] = None) -> List[Memory]:
        """
        Load all memories, optionally filtered by type
        加载所有记忆，可选择按类型过滤
        
        Through practice we accumulate knowledge!
        通过实践我们积累知识！
        
        Args:
            memory_type: Optional type filter / 可选的类型过滤
            
        Returns:
            List of memories / 记忆列表
        """
        memories = []
        
        # Determine which directories to search / 确定要搜索的目录
        search_dirs = []
        if memory_type:
            search_dirs = [self.base_dir / memory_type.value]
        else:
            search_dirs = [self.base_dir / t.value for t in MemoryType]
        
        # Search all JSON files / 搜索所有 JSON 文件
        for search_dir in search_dirs:
            if search_dir.exists():
                for root, dirs, files in os.walk(search_dir):
                    for file in files:
                        if file.endswith('.json'):
                            file_path = Path(root) / file
                            try:
                                with open(file_path, 'r', encoding='utf-8') as f:
                                    data = json.load(f)
                                    memories.append(Memory.from_dict(data))
                            except Exception:
                                continue
        
        # Sort by creation time (newest first) / 按创建时间排序（最新的在前）
        memories.sort(key=lambda m: m.created_at, reverse=True)
        return memories
    
    def search_memories(self, keyword: str, memory_type: Optional[MemoryType] = None) -> List[Memory]:
        """
        Search memories by keyword
        按关键词搜索记忆
        
        Contradiction analysis helps us find what we need!
        矛盾分析帮助我们找到需要的东西！
        
        Args:
            keyword: Search keyword / 搜索关键词
            memory_type: Optional type filter / 可选的类型过滤
            
        Returns:
            List of matching memories / 匹配的记忆列表
        """
        all_memories = self.load_all_memories(memory_type)
        keyword_lower = keyword.lower()
        
        matching_memories = []
        for memory in all_memories:
            # Search in all text fields / 在所有文本字段中搜索
            search_text = ""
            search_text += memory.what_happened.zh + " " + memory.what_happened.en + " "
            
            if memory.how_it_was_done:
                search_text += memory.how_it_was_done.zh + " " + memory.how_it_was_done.en + " "
            
            if memory.error_encountered:
                search_text += memory.error_encountered.zh + " " + memory.error_encountered.en + " "
            
            if memory.how_it_was_solved:
                search_text += memory.how_it_was_solved.zh + " " + memory.how_it_was_solved.en + " "
            
            if memory.root_cause:
                search_text += memory.root_cause.zh + " " + memory.root_cause.en + " "
            
            if memory.tags:
                search_text += " ".join(memory.tags) + " "
            
            if keyword_lower in search_text.lower():
                matching_memories.append(memory)
        
        return matching_memories
    
    def get_memories_by_date_range(self, start_date: datetime, end_date: datetime, 
                                    memory_type: Optional[MemoryType] = None) -> List[Memory]:
        """
        Get memories within a date range / 获取日期范围内的记忆
        
        Quantitative change leads to qualitative change! / 量变引起质变！
        
        Args:
            start_date: Start date / 开始日期
            end_date: End date / 结束日期
            memory_type: Optional type filter / 可选的类型过滤
        
        Returns:
            List of memories in date range / 日期范围内的记忆列表
        """
        all_memories = self.load_all_memories(memory_type)
        
        filtered_memories = []
        for memory in all_memories:
            if start_date <= memory.created_at <= end_date:
                filtered_memories.append(memory)
        
        return filtered_memories
    
    def delete_memory(self, memory_id: str) -> bool:
        """
        Delete a memory by ID / 通过 ID 删除记忆
        
        Using Marxist philosophy: "Sublation" - preserve what's good, discard what's outdated!
        使用马克思主义哲学："扬弃" - 保留好的，抛弃过时的！
        
        Args:
            memory_id: ID of memory to delete / 要删除的记忆 ID
        
        Returns:
            True if deleted, False if not found / 删除成功返回 True，未找到返回 False
        """
        for root, dirs, files in os.walk(self.base_dir):
            for file in files:
                if file.startswith(memory_id) and file.endswith('.json'):
                    file_path = Path(root) / file
                    file_path.unlink()
                    return True
        return False
    
    def delete_methodology(self, methodology_id: str) -> bool:
        """
        Delete a methodology by ID / 通过 ID 删除方法论
        
        Using Marxist philosophy: "Sublation" - preserve what's good, discard what's outdated!
        使用马克思主义哲学："扬弃" - 保留好的，抛弃过时的！
        
        Args:
            methodology_id: ID of methodology to delete / 要删除的方法论 ID
        
        Returns:
            True if deleted, False if not found / 删除成功返回 True，未找到返回 False
        """
        for root, dirs, files in os.walk(self.methodology_dir):
            for file in files:
                if file.startswith(methodology_id) and file.endswith('.json'):
                    file_path = Path(root) / file
                    file_path.unlink()
                    return True
        return False
    
    def update_memory(self, memory: Memory) -> str:
        """
        Update an existing memory / 更新已存在的记忆
        
        Using Marxist philosophy: "Practice, knowledge, again practice, again knowledge!"
        使用马克思主义哲学："实践、认识、再实践、再认识！"
        
        Args:
            memory: Updated memory object / 更新后的记忆对象
        
        Returns:
            Path to saved file / 保存的文件路径
        """
        # Save (overwrite) memory / 保存（覆盖）记忆
        return self.save_memory(memory)
    
    def merge_memories(self, memory_ids: List[str], 
                       what_happened_zh: str, what_happened_en: str,
                       memory_type: Optional[MemoryType] = None) -> Memory:
        """
        Merge multiple memories into one / 合并多个记忆为一个
        
        Using Marxist philosophy: "Synthesize analysis" - from scattered to systematic!
        使用马克思主义哲学："综合分析" - 从分散到系统！
        
        Args:
            memory_ids: List of memory IDs to merge / 要合并的记忆 ID 列表
            what_happened_zh: Merged description in Chinese / 合并后的中文描述
            what_happened_en: Merged description in English / 合并后的英文描述
            memory_type: Optional new memory type / 可选的新记忆类型
        
        Returns:
            New merged memory / 新的合并记忆
        """
        # Load all memories to merge / 加载所有要合并的记忆
        memories = []
        for memory_id in memory_ids:
            memory = self.load_memory(memory_id)
            if memory:
                memories.append(memory)
        
        if not memories:
            raise ValueError("No valid memories found to merge / 未找到有效的记忆可合并")
        
        # Use the earliest memory's timestamp as base / 使用最早的记忆时间戳
        memories.sort(key=lambda m: m.created_at)
        base_memory = memories[0]
        
        # Create merged memory / 创建合并的记忆
        merged_memory = Memory(
            what_happened=BilingualContent(zh=what_happened_zh, en=what_happened_en),
            memory_type=memory_type or base_memory.memory_type
        )
        
        # Keep the earliest created time / 保留最早的创建时间
        merged_memory.created_at = base_memory.created_at
        
        # Merge all tags (unique) / 合并所有标签（去重）
        all_tags = set()
        for memory in memories:
            all_tags.update(memory.tags)
        merged_memory.tags = list(all_tags)
        
        # Merge projects (if any) / 合并项目（如果有）
        projects = set()
        for memory in memories:
            if memory.project:
                projects.add(memory.project)
        if projects:
            merged_memory.project = ", ".join(projects)
        
        # Keep other fields from the first memory if available / 保留第一个记忆的其他字段
        if memories[0].how_it_was_done:
            merged_memory.how_it_was_done = memories[0].how_it_was_done
        if memories[0].root_cause:
            merged_memory.root_cause = memories[0].root_cause
        if memories[0].how_to_avoid:
            merged_memory.how_to_avoid = memories[0].how_to_avoid
        
        return merged_memory
    
    def get_memory_stats(self, memory_type: Optional[MemoryType] = None) -> dict:
        """
        Get statistics about stored memories / 获取记忆统计信息
        
        Using Marxist philosophy: "Quantitative accumulation leads to qualitative leap!"
        使用马克思主义哲学："量的积累导致质的飞跃！"
        
        Args:
            memory_type: Optional type filter / 可选的类型过滤
        
        Returns:
            Dictionary with statistics / 包含统计信息的字典
        """
        memories = self.load_all_memories(memory_type)
        methodologies = self.load_all_methodologies()
        
        stats = {
            "total_memories": len(memories),
            "total_methodologies": len(methodologies),
            "by_type": {}
        }
        
        # Count by memory type / 按记忆类型统计
        for mem_type in MemoryType:
            type_memories = [m for m in memories if m.memory_type == mem_type]
            stats["by_type"][mem_type.value] = len(type_memories)
        
        return stats
    
    def get_task_progress(self, task_id: str) -> Optional[Memory]:
        """
        Get a specific task progress / 获取特定任务进度
        
        Args:
            task_id: ID of the task / 任务的 ID
        
        Returns:
            Task progress memory or None / 任务进度记忆或 None
        """
        return self.load_memory(task_id)
    
    def load_all_task_progress(self) -> List[Memory]:
        """
        Load all task progress memories / 加载所有任务进度记忆
        
        Returns:
            List of task progress memories / 任务进度记忆列表
        """
        return self.load_all_memories(MemoryType.TASK_PROGRESS)
    
    def search_task_progress(self, keyword: str) -> List[Memory]:
        """
        Search task progress by keyword / 按关键词搜索任务进度
        
        Args:
            keyword: Search keyword / 搜索关键词
        
        Returns:
            List of matching task progress memories / 匹配的任务进度记忆列表
        """
        return self.search_memories(keyword, MemoryType.TASK_PROGRESS)
