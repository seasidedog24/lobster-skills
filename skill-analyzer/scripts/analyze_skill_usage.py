#!/usr/bin/env python3
"""
分析 Skill 使用日志，输出频率排行、满意度趋势、未使用 Skill 清单。
适配自 zephyrwang6/myskill，增加龙虾特有的「两周未使用检测」和 Markdown 报告输出。

用法:
  python3 analyze_skill_usage.py                 # 最近 7 天
  python3 analyze_skill_usage.py --days 14       # 最近 14 天
  python3 analyze_skill_usage.py --days 7 --md   # 输出 Markdown 格式（供飞书推送）
"""

import json
import os
import argparse
from datetime import datetime, timedelta
from collections import defaultdict
from pathlib import Path

LOG_FILE = os.path.join(
    os.path.expanduser("~/Documents/rode_bridge"), "data", "skill_usage.jsonl"
)

SKILLS_DIR = Path.home() / "clawd" / "skills"


def _installed_skills() -> set[str]:
    """扫描 ~/clawd/skills/ 获取已安装的 skill 名称列表。"""
    if not SKILLS_DIR.is_dir():
        return set()
    return {d.name for d in SKILLS_DIR.iterdir() if d.is_dir() and not d.name.startswith(".")}


def load_logs(days: int = 7) -> list[dict]:
    if not os.path.exists(LOG_FILE):
        print(f"日志文件不存在：{LOG_FILE}")
        print("请先用 skill-logger 记录几次使用。")
        return []

    cutoff = datetime.now() - timedelta(days=days)
    records: list[dict] = []

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            data = json.loads(line)
            if data.get("_schema"):
                continue
            record_date = datetime.strptime(data["date"], "%Y-%m-%d")
            if record_date >= cutoff:
                records.append(data)

    return records


def analyze(records: list[dict], days: int, md: bool = False) -> str:
    """分析记录并返回报告文本。"""
    lines: list[str] = []

    def _p(s: str = "") -> None:
        lines.append(s)

    if not records:
        _p(f"最近 {days} 天没有使用记录。")
        return "\n".join(lines)

    skill_count: dict[str, int] = defaultdict(int)
    skill_satisfaction: dict[str, list[int]] = defaultdict(list)
    skill_notes: dict[str, list[str]] = defaultdict(list)
    source_count: dict[str, int] = defaultdict(int)

    for r in records:
        skill = r["skill"]
        skill_count[skill] += 1
        skill_satisfaction[skill].append(r["satisfaction"])
        if r.get("note"):
            skill_notes[skill].append(r["note"])
        source_count[r.get("source", "unknown")] += 1

    total_uses = len(records)
    unique_skills = len(skill_count)
    all_scores = [r["satisfaction"] for r in records]
    avg_overall = sum(all_scores) / len(all_scores)

    sorted_skills = sorted(skill_count.items(), key=lambda x: x[1], reverse=True)

    if md:
        _p(f"## Skill 使用周报（最近 {days} 天）")
        _p()
        _p(f"**总览**: 共使用 **{total_uses}** 次，覆盖 **{unique_skills}** 个 Skill，平均满意度 **{avg_overall:.1f}/5**")
        _p()
        _p(f"**来源分布**: " + "、".join(f"{k} {v}次" for k, v in sorted(source_count.items(), key=lambda x: x[1], reverse=True)))
        _p()

        _p("### 使用频率排行")
        _p()
        _p("| 排名 | Skill | 次数 | 平均满意度 |")
        _p("|------|-------|------|-----------|")
        for i, (skill, count) in enumerate(sorted_skills, 1):
            avg = sum(skill_satisfaction[skill]) / len(skill_satisfaction[skill])
            _p(f"| {i} | {skill} | {count} | {avg:.1f} |")
        _p()
    else:
        _p(f"{'=' * 55}")
        _p(f"  Skill 使用分析（最近 {days} 天）")
        _p(f"{'=' * 55}")
        _p(f"\n总览")
        _p(f"  共使用 {total_uses} 次，覆盖 {unique_skills} 个不同 Skill")
        _p(f"  整体平均满意度：{avg_overall:.1f} / 5")
        _p(f"  来源：" + "、".join(f"{k} {v}次" for k, v in sorted(source_count.items(), key=lambda x: x[1], reverse=True)))
        _p()
        _p(f"使用频率排行")
        _p(f"  {'排名':<4} {'Skill':<25} {'次数':<6} {'平均满意度'}")
        _p(f"  {'-' * 55}")
        for i, (skill, count) in enumerate(sorted_skills, 1):
            avg = sum(skill_satisfaction[skill]) / len(skill_satisfaction[skill])
            _p(f"  {i:<4} {skill:<25} {count:<6} {avg:.1f}")
        _p()

    low_satisfaction = [
        (skill, sum(scores) / len(scores), skill_notes[skill])
        for skill, scores in skill_satisfaction.items()
        if sum(scores) / len(scores) < 3.5
    ]
    if low_satisfaction:
        if md:
            _p("### 满意度偏低（< 3.5 分）")
            _p()
            for skill, avg, notes in sorted(low_satisfaction, key=lambda x: x[1]):
                note_str = f" — {notes[-1]}" if notes else ""
                _p(f"- **{skill}**: {avg:.1f} 分{note_str}")
            _p()
        else:
            _p("  满意度偏低的 Skill（< 3.5 分）")
            for skill, avg, notes in sorted(low_satisfaction, key=lambda x: x[1]):
                _p(f"  {skill}：{avg:.1f} 分")
                if notes:
                    _p(f"    常见备注：{notes[-1]}")
            _p()

    high_freq = [(s, c) for s, c in sorted_skills if c >= 5]
    if high_freq:
        if md:
            _p("### 高频 Skill（>=5次，考虑自动化）")
            _p()
            for skill, count in high_freq:
                _p(f"- **{skill}**（{count} 次）")
            _p()
        else:
            _p("  高频 Skill（>=5次），考虑自动化")
            for skill, count in high_freq:
                _p(f"  {skill}（{count} 次）")
            _p()

    installed = _installed_skills()
    used_skills = set(skill_count.keys())
    unused = installed - used_skills
    if unused and days >= 14:
        sorted_unused = sorted(unused)
        if md:
            _p(f"### {days} 天未使用的 Skill")
            _p()
            for s in sorted_unused:
                _p(f"- {s}")
            _p()
        else:
            _p(f"  {days} 天内未使用的 Skill（已安装但零调用）")
            for s in sorted_unused:
                _p(f"  - {s}")
            _p()

    suggestions: list[str] = []
    for skill, scores in skill_satisfaction.items():
        avg = sum(scores) / len(scores)
        if avg < 3.0:
            suggestions.append(f"`{skill}` 满意度持续低于 3 分，建议检查 SKILL.md 是否需要更新")
    for s in sorted(unused) if days >= 14 else []:
        suggestions.append(f"`{s}` 连续 {days} 天未使用，考虑是否仍有需求")
    for skill, count in high_freq:
        if count >= 10:
            suggestions.append(f"`{skill}` 超高频使用（{count} 次），达到自动化阈值")

    if suggestions:
        if md:
            _p("### 建议")
            _p()
            for s in suggestions:
                _p(f"- {s}")
            _p()
        else:
            _p("建议")
            for s in suggestions:
                _p(f"  - {s}")
            _p()

    if not md:
        _p(f"{'=' * 55}")
        _p(f"数据来源：{LOG_FILE}")
        _p(f"{'=' * 55}")

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="分析 Skill 使用日志")
    parser.add_argument("--days", type=int, default=7, help="分析最近 N 天（默认 7）")
    parser.add_argument("--md", action="store_true", help="输出 Markdown 格式（供飞书推送）")
    args = parser.parse_args()

    records = load_logs(args.days)
    report = analyze(records, args.days, md=args.md)
    print(report)


if __name__ == "__main__":
    main()
