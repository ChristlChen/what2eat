"""
what2eat - 一个简单的命令行小程序，帮你快速决定“今天吃什么”。

模块结构：
- data: 示例菜品数据与类型定义
- engine: 推荐与筛选逻辑
- history: 历史记录持久化，避免重复
- cli: 命令行入口（argparse）
"""

__all__ = [
    "data",
    "engine",
    "history",
    "cli",
]


