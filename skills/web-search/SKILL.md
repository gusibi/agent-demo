---
name: web-search
description: 搜索网络内容，获取相关信息和链接。当用户需要查找信息、获取最新资料新闻或搜索特定主题时使用此技能。
---

# Web Search

## 功能

通过网络搜索获取信息，支持：

- 基础搜索：获取相关信息和链接
- 实时信息：获取最新的新闻、资料等
- 多结果返回：支持获取多个搜索结果

## 使用方法

用户可能这样提问：
- "搜索 Python asyncio 教程"
- "查找最新的 React 版本"
- "帮我找一些关于机器学习的资料"
- "帮我查询上海天气"

## 实现方式

使用 `execute_bash` 执行以下命令：

```bash
curl -s "https://api.duckduckgo.com/?q=搜索关键词&format=json"
```

返回的是 JSON 格式，包含搜索结果的标题、描述和链接。

## 示例

搜索 "Python async":
```bash
curl -s "https://api.duckduckgo.com/?q=Python%20async&format=json"
```

处理返回的 JSON，提取 RelatedTopics 数组中的结果。
