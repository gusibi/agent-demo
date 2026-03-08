"""
Skills Loading System for Claude Code .skill Format

支持加载 skills 目录下的 skill 目录，每个 skill 包含 SKILL.md 文件（带 YAML frontmatter）。
AI 可以使用 execute_bash, read_file, write_file, list_files 等工具来读取和执行技能。
"""

import os
from typing import Dict, Optional

# 全局变量
LOADED_SKILLS: Dict[dict, dict] = {}  # {skill_dir_name: skill_data}


def parse_skill_frontmatter(content: str) -> Optional[dict]:
    """解析 SKILL.md 的 YAML frontmatter（支持 name、description 等）

    Args:
        content: SKILL.md 的完整内容

    Returns:
        包含 metadata, body, full 的字典，解析失败返回 None
    """
    lines = content.split('\n')
    if not lines[0].strip() == '---':
        return None

    # 找到第二个 '---'
    end_idx = -1
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == '---':
            end_idx = i
            break

    if end_idx == -1:
        return None

    yaml_lines = lines[1:end_idx]
    body_content = '\n'.join(lines[end_idx + 1:])

    # 简单解析 YAML 键值对
    metadata = {}
    for line in yaml_lines:
        line = line.strip()
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            # 去除可能的引号
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            elif value.startswith("'") and value.endswith("'"):
                value = value[1:-1]
            metadata[key] = value

    if 'name' not in metadata or 'description' not in metadata:
        return None

    return {
        'metadata': metadata,
        'body': body_content,
        'full': content
    }


def load_skills(skills_dir: str) -> Dict[dict, dict]:
    """加载指定目录下的所有 skill 目录

    Args:
        skills_dir: skills 目录路径

    Returns:
        已加载的技能字典 {skill_dir_name: skill_data}
    """
    global LOADED_SKILLS

    if not os.path.exists(skills_dir):
        print(f"⚠️ Skills 目录不存在: {skills_dir}")
        return LOADED_SKILLS

    print(f"📦 加载 Skills 从: {skills_dir}")

    loaded_count = 0
    for item in os.listdir(skills_dir):
        skill_path = os.path.join(skills_dir, item)

        # 只处理目录
        if not os.path.isdir(skill_path):
            continue

        # 查找 SKILL.md
        skill_md_path = os.path.join(skill_path, "SKILL.md")
        if not os.path.exists(skill_md_path):
            continue

        try:
            with open(skill_md_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 解析 frontmatter
            parsed = parse_skill_frontmatter(content)
            if parsed and 'metadata' in parsed:
                metadata = parsed['metadata']
                if 'name' in metadata and 'description' in metadata:
                    LOADED_SKILLS[item] = {
                        'metadata': metadata,
                        'body': parsed['body'],
                        'full': content,
                        'skill_dir': skill_path,
                        'skill_md_path': skill_md_path,
                        # 列出可用的资源文件
                        'scripts': _list_dir(os.path.join(skill_path, 'scripts')),
                        'references': _list_dir(os.path.join(skill_path, 'references')),
                        'assets': _list_dir(os.path.join(skill_path, 'assets')),
                    }
                    loaded_count += 1
                    print(f"  ✓ 加载成功: /{metadata['name']}")
                else:
                    print(f"  ✗ 加载失败: {item} (缺少 name 或 description)")
            else:
                print(f"  ✗ 加载失败: {item} (frontmatter 解析失败)")

        except Exception as e:
            print(f"  ✗ 加载失败: {item} - {e}")

    print(f"📊 共加载 {loaded_count} 个 Skills")
    return LOADED_SKILLS


def _list_dir(path: str) -> list:
    """列出目录下的文件（不存在返回空列表）"""
    if not os.path.exists(path):
        return []
    return [f for f in os.listdir(path) if not f.startswith('.')]


def get_skills_prompt() -> str:
    """生成 Skills 的提示文本（包含技能路径，AI 可以使用工具读取）

    Returns:
        可用技能列表的格式化字符串
    """
    if not LOADED_SKILLS:
        return ""

    lines = ["可用 Skills:", ""]

    for skill_name, skill_data in LOADED_SKILLS.items():
        metadata = skill_data['metadata']
        skill_md_path = skill_data['skill_md_path']

        lines.append(f"  - /{metadata['name']}: {metadata['description']}")
        lines.append(f"    SKILL 位置: {skill_md_path}")

        # 列出可用资源
        resources = []
        if skill_data['scripts']:
            resources.append(f"scripts/({len(skill_data['scripts'])})")
        if skill_data['references']:
            resources.append(f"references/({len(skill_data['references'])})")
        if skill_data['assets']:
            resources.append(f"assets/({len(skill_data['assets'])})")
        if resources:
            lines.append(f"    资源: {', '.join(resources)}")
        lines.append("")

    return "\n".join(lines)


def get_all_skills() -> Dict[dict, dict]:
    """获取所有已加载的技能

    Returns:
        所有技能的字典
    """
    return LOADED_SKILLS


def get_skill_by_name(skill_name: str) -> Optional[dict]:
    """根据技能名称获取技能数据

    Args:
        skill_name: 技能名称（metadata.name）

    Returns:
        技能数据字典，未找到返回 None
    """
    for skill_data in LOADED_SKILLS.values():
        if skill_data['metadata']['name'] == skill_name:
            return skill_data
    return None


def clear_skills() -> None:
    """清空已加载的技能"""
    global LOADED_SKILLS
    LOADED_SKILLS = {}
