# Agent Learning

从零开始，手写一个 AI Agent 🤖

通过渐进式的示例，学习 AI Agent 的核心概念：**工具调用 (Tool Use)**、**Agent 循环 (Agent Loop)**、**技能系统 (Skills)** 和 **记忆 (Memory)**。

## 项目结构

```
agent-learning/
├── simple-agent.py              # v1: 最简 Agent — 工具调用 + Agent 循环
├── simple-agent-v2.py           # v2: 增加交互控制（continue_interaction）
├── simple-agent-skills.py       # v3: 加入技能系统（动态加载 Skills）
├── simple-agent-skills-memory.py # v4: 加入记忆系统（持久化存储）
├── memory_tools.py              # 记忆工具模块
├── skills_loader.py             # 技能加载器
├── skills/                      # 技能目录
├── memory.md                    # Agent 记忆文件（自动维护）
├── pyproject.toml               # 项目依赖配置
└── .env.example                 # 环境变量模板
```

## 快速开始

### 1. 安装依赖

```bash
# 推荐使用 uv
uv sync

# 或使用 pip
pip install -e .
```

### 2. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的 API Key：

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
```

> 支持任何兼容 OpenAI API 的服务（如豆包等）。

### 3. 运行

```bash
# 从最简版本开始
python simple-agent.py

# 或者运行带技能 + 记忆的完整版
python simple-agent-skills-memory.py
```

## 渐进式学习路线

### 📖 v1: 最简 Agent (`simple-agent.py`)

核心概念：**Tool Use + Agent Loop**

- 定义 4 个基础工具：`execute_bash`、`read_file`、`write_file`、`list_files`
- 实现 Agent 循环：用户输入 → LLM 思考 → 调用工具 → 观察结果 → 继续/回复
- 理解 Function Calling 的工作原理

### 🔄 v2: 交互控制 (`simple-agent-v2.py`)

核心概念：**Human-in-the-Loop**

- 新增 `continue_interaction` 工具，让 Agent 能主动询问用户是否继续

### 🧩 v3: 技能系统 (`simple-agent-skills.py`)

核心概念：**动态能力扩展**

- `skills_loader.py`：加载 `skills/` 目录下的技能定义
- 每个技能是一个目录，包含 `SKILL.md`（带 YAML frontmatter）
- Agent 的 System Prompt 动态注入可用技能列表

### 🧠 v4: 记忆系统 (`simple-agent-skills-memory.py`)

核心概念：**持久化记忆**

- `memory_tools.py`：保存、读取、搜索记忆
- 记忆以 Markdown 格式存储在 `memory.md`
- 支持分类标签和关键词检索

## 技术栈

- **Python** ≥ 3.9
- **OpenAI SDK** — LLM 调用（兼容 OpenAI API 格式）
- **python-dotenv** — 环境变量管理

## License

MIT
