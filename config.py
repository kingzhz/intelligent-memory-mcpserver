"""
Intelligent Memory MCP Server - Configuration Manager
智能记忆 MCP 服务 - 配置管理器

This module handles user configuration for the MCP server.
本模块处理 MCP 服务的用户配置。
"""

import os
import json
import sys
from pathlib import Path
from typing import Optional, Dict, Any


def get_config_dir() -> Path:
    """
    Get configuration directory based on OS
    根据操作系统获取配置目录
    """
    if sys.platform.startswith("win"):
        app_data = os.getenv("APPDATA") or os.path.expanduser("~")
        config_dir = Path(app_data) / "IntelligentMemory"
    else:
        config_dir = Path.home() / ".config" / "intelligent-memory"
    
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir


def get_config_path() -> Path:
    """
    Get configuration file path
    获取配置文件路径
    """
    return get_config_dir() / "config.json"


def load_config() -> Dict[str, Any]:
    """
    Load configuration from file
    从文件加载配置
    
    Returns:
        Configuration dictionary / 配置字典
    """
    config_path = get_config_path()
    if config_path.exists():
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {}


def save_config(config: Dict[str, Any]) -> None:
    """
    Save configuration to file
    保存配置到文件
    
    Args:
        config: Configuration dictionary / 配置字典
    """
    config_path = get_config_path()
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def is_first_run() -> bool:
    """
    Check if this is the first run
    检查是否首次运行
    
    Returns:
        True if first run / 如果是首次运行返回 True
    """
    config = load_config()
    return "storage_path" not in config


def get_storage_path_from_config() -> Optional[str]:
    """
    Get storage path from configuration
    从配置中获取存储路径
    
    Returns:
        Storage path or None / 存储路径或 None
    """
    config = load_config()
    return config.get("storage_path")


def set_storage_path(path: str) -> None:
    """
    Set storage path in configuration
    在配置中设置存储路径
    
    Args:
        path: Storage path / 存储路径
    """
    config = load_config()
    config["storage_path"] = str(Path(path).resolve())
    config["setup_complete"] = True
    save_config(config)


def interactive_setup() -> str:
    """
    Interactive setup for first-time users
    为首次用户提供交互式设置
    
    Returns:
        Selected storage path / 选择的存储路径
    """
    print("=" * 60)
    print("Intelligent Memory MCP Server - First Time Setup")
    print("智能记忆 MCP 服务 - 首次设置")
    print("=" * 60)
    print()
    
    print("Welcome! Let's set up your memory storage location.")
    print("欢迎！让我们来设置你的记忆存储位置。")
    print()
    
    # Offer default options / 提供默认选项
    print("Please select a storage location:")
    print("请选择一个存储位置：")
    print()
    
    default_paths = get_default_options()
    
    for i, (name_zh, name_en, path) in enumerate(default_paths, 1):
        print(f"{i}. {name_zh} / {name_en}")
        print(f"   {path}")
        print()
    
    print(f"{len(default_paths) + 1}. Custom location / 自定义位置")
    print()
    
    while True:
        try:
            choice = input(f"Enter your choice (1-{len(default_paths) + 1}): ").strip()
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(default_paths):
                selected_path = default_paths[choice_num - 1][2]
                break
            elif choice_num == len(default_paths) + 1:
                selected_path = input("Enter your custom path / 输入你的自定义路径: ").strip()
                break
            else:
                print(f"Please enter a number between 1 and {len(default_paths) + 1}")
        except ValueError:
            print("Please enter a valid number / 请输入有效的数字")
    
    # Validate the path / 验证路径
    try:
        path_obj = Path(selected_path)
        path_obj.mkdir(parents=True, exist_ok=True)
        selected_path = str(path_obj.resolve())
    except Exception as e:
        print(f"Warning: Could not create directory. Using default. / 警告：无法创建目录，使用默认位置。")
        selected_path = default_paths[0][2]
    
    # Save the configuration / 保存配置
    set_storage_path(selected_path)
    
    print()
    print("=" * 60)
    print(f"Setup complete! Memories will be stored at:")
    print(f"设置完成！记忆将存储在：")
    print(f"  {selected_path}")
    print("=" * 60)
    print()
    
    return selected_path


def get_default_options() -> list:
    """
    Get default storage path options
    获取默认存储路径选项
    
    Returns:
        List of (name_zh, name_en, path) tuples / (中文名, 英文名, 路径) 元组列表
    """
    options = []
    
    if sys.platform.startswith("win"):
        # Windows options / Windows 选项
        app_data = os.getenv("APPDATA")
        if app_data:
            options.append((
                "应用数据目录（推荐）",
                "App Data Directory (Recommended)",
                str(Path(app_data) / "IntelligentMemoryData")
            ))
        
        user_profile = os.path.expanduser("~")
        options.append((
            "用户主目录",
            "User Home Directory",
            str(Path(user_profile) / "IntelligentMemoryData")
        ))
        
        options.append((
            "当前目录",
            "Current Directory",
            str(Path.cwd() / "intelligent-memory-data")
        ))
    else:
        # Linux/macOS options / Linux/macOS 选项
        home = Path.home()
        options.append((
            "应用数据目录（推荐）",
            "App Data Directory (Recommended)",
            str(home / ".intelligent-memory-data")
        ))
        
        options.append((
            "文档目录",
            "Documents Directory",
            str(home / "Documents" / "IntelligentMemoryData")
        ))
        
        options.append((
            "当前目录",
            "Current Directory",
            str(Path.cwd() / "intelligent-memory-data")
        ))
    
    return options
