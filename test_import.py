#!/usr/bin/env python3
"""
简单测试脚本 - 验证导入是否正常
Simple test script - verify imports work
"""

print("Testing imports...")
print("测试导入中...")

try:
    from models import Memory, MemoryType, BilingualContent
    print("✅ models 导入成功 / models imported successfully")
except Exception as e:
    print(f"❌ models 导入失败 / models import failed: {e}")

try:
    from storage import StorageManager
    print("✅ storage 导入成功 / storage imported successfully")
except Exception as e:
    print(f"❌ storage 导入失败 / storage import failed: {e}")

try:
    # 只导入，不运行服务器
    # Just import, don't run server
    from mcp.server.fastmcp import FastMCP
    print("✅ FastMCP 导入成功 / FastMCP imported successfully")
except Exception as e:
    print(f"❌ FastMCP 导入失败 / FastMCP import failed: {e}")
    print("请安装依赖 / Please install dependencies:")
    print("pip install -r requirements.txt")

print("\n测试完成 / Test completed")
print("如果没有错误，说明基本配置是对的！")
print("If no errors, basic configuration is correct!")
