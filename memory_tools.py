"""
记忆工具模块
提供简单的记忆存储和检索功能
"""
import os
from datetime import datetime
from typing import Optional

# 记忆文件路径
MEMORY_FILE = "memory.md"


def init_memory() -> None:
    """初始化记忆文件，如果不存在则创建"""
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("# 记忆 (Memory)\n\n")
            f.write("*此文件由 Agent 自动维护，用于存储重要的信息。*\n\n")


def save_memory(content: str, category: Optional[str] = None) -> str:
    """
    保存内容到记忆文件

    Args:
        content: 要保存的内容
        category: 可选的分类标签

    Returns:
        操作结果消息
    """
    init_memory()  # 确保文件存在

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(MEMORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"---\n")
        f.write(f"**时间:** {timestamp}\n")
        if category:
            f.write(f"**分类:** {category}\n")
        f.write(f"**内容:**\n{content}\n\n")

    return f"已保存记忆到 {MEMORY_FILE}"


class MemorySearcher:
    """记忆搜索器，支持更灵活的查询"""

    @staticmethod
    def search_by_keyword(keyword: str) -> str:
        """按关键词搜索记忆"""
        init_memory()

        results = []
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            content = f.read()

        lines = content.split("\n")
        current_entry = []
        in_entry = False

        for line in lines:
            if line.startswith("---"):
                if in_entry and current_entry:
                    entry_text = "\n".join(current_entry)
                    if keyword.lower() in entry_text.lower():
                        results.append(entry_text)
                current_entry = []
                in_entry = True
            elif in_entry:
                current_entry.append(line)

        # 检查最后一个条目
        if in_entry and current_entry:
            entry_text = "\n".join(current_entry)
            if keyword.lower() in entry_text.lower():
                results.append(entry_text)

        if results:
            return f"找到 {len(results)} 条匹配的记忆:\n\n" + "\n---\n".join(results)
        else:
            return f"未找到包含 '{keyword}' 的记忆"

    @staticmethod
    def search_by_category(category: str) -> str:
        """按分类搜索记忆"""
        init_memory()

        results = []
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            content = f.read()

        lines = content.split("\n")
        current_entry = []
        in_entry = False
        target_category = None

        for line in lines:
            if line.startswith("---"):
                if in_entry and current_entry and target_category == category:
                    results.append("\n".join(current_entry))
                current_entry = []
                in_entry = True
                target_category = None
            elif line.strip().startswith("**分类:**"):
                target_category = line.split(":", 1)[1].strip()
            elif in_entry:
                current_entry.append(line)

        # 检查最后一个条目
        if in_entry and current_entry and target_category == category:
            results.append("\n".join(current_entry))

        if results:
            return f"找到分类 '{category}' 的记忆 {len(results)} 条:\n\n" + "\n---\n".join(results)
        else:
            return f"未找到分类 '{category}' 的记忆"


def read_memory(limit: int = 10) -> str:
    """
    读取最近的记忆内容

    Args:
        limit: 返回的条目数量

    Returns:
        记忆内容
    """
    init_memory()

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # 按分隔符分割条目
    entries = content.split("---")

    # 过滤空条目，取最后 limit 条
    non_empty_entries = [e.strip() for e in entries if e.strip()]
    recent_entries = non_empty_entries[-limit:]

    # 重建内容
    result = "---\n".join(recent_entries)

    if recent_entries:
        return f"最近 {len(recent_entries)} 条记忆:\n\n{result}"
    else:
        return "暂无记忆内容"


def read_all_memory() -> str:
    """读取所有记忆内容"""
    init_memory()

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    return content


def clear_memory() -> str:
    """清空记忆文件"""
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        f.write("# 记忆 (Memory)\n\n")
        f.write("*此文件由 Agent 自动维护，用于存储重要的信息。*\n\n")
        f.write(f"**已清空时间:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

    return "记忆已清空"


# =============================================================================
# 工具 Schema 定义
# =============================================================================
TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "save_memory",
            "description": "保存重要信息到记忆文件。用于记住用户的偏好、项目结构、重要决策等。",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": "要保存的内容"
                    },
                    "category": {
                        "type": "string",
                        "description": "可选的分类标签，如 '偏好'、'项目'、'决策' 等"
                    }
                },
                "required": ["content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_memory",
            "description": "读取最近的记忆内容。用于回顾之前记住的信息。",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "返回的条目数量，默认为 10"
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_memory",
            "description": "按关键词搜索记忆内容。用于查找特定类型的记忆。",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "要搜索的关键词"
                    }
                },
                "required": ["keyword"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_memory_by_category",
            "description": "按分类搜索记忆内容。用于查找特定分类的记忆。",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "分类名称"
                    }
                },
                "required": ["category"],
            },
        },
    },
]

# =============================================================================
# 工具函数映射
# =============================================================================
AVAILABLE_FUNCTIONS = {
    "save_memory": save_memory,
    "read_memory": read_memory,
    "search_memory": MemorySearcher.search_by_keyword,
    "search_memory_by_category": MemorySearcher.search_by_category,
}
