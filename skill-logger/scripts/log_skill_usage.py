#!/usr/bin/env python3
"""
记录一次 Skill 使用情况到日志文件。
适配自 zephyrwang6/myskill，改写路径和字段以匹配龙虾环境。

用法:
  python3 log_skill_usage.py --skill sentinel-intel --scene "查看今日舆情日报" --satisfaction 4
  python3 log_skill_usage.py --skill web-access --scene "抓取竞品官网" --satisfaction 5 --source feishu --note "速度快"
"""

import json
import os
import argparse
from datetime import datetime

LOG_FILE = os.path.join(
    os.path.expanduser("~/Documents/rode_bridge"), "data", "skill_usage.jsonl"
)

WEEKDAY_MAP = {
    0: "周一", 1: "周二", 2: "周三", 3: "周四",
    4: "周五", 5: "周六", 6: "周日",
}


def get_week_number(dt: datetime) -> str:
    return f"W{dt.isocalendar()[1]:02d}"


def append_log(
    skill: str,
    scene: str,
    satisfaction: int,
    source: str = "terminal",
    note: str = "",
) -> dict:
    now = datetime.now()
    record = {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "weekday": WEEKDAY_MAP[now.weekday()],
        "week": get_week_number(now),
        "skill": skill,
        "scene": scene,
        "satisfaction": int(satisfaction),
        "source": source,
        "note": note,
    }

    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    if not os.path.exists(LOG_FILE):
        schema = {
            "_schema": "skill_usage_log",
            "_version": "2.0",
            "_description": "龙虾 Skill 使用日志。基于柳比歇夫法则：只记录不评判，先有数据再优化。",
        }
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            f.write(json.dumps(schema, ensure_ascii=False) + "\n")

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    return record


def main() -> None:
    parser = argparse.ArgumentParser(description="记录 Skill 使用日志")
    parser.add_argument("--skill", required=True, help="Skill 名称")
    parser.add_argument("--scene", required=True, help="使用场景（一句话）")
    parser.add_argument(
        "--satisfaction",
        required=True,
        type=int,
        choices=range(1, 6),
        help="满意度 1-5",
    )
    parser.add_argument(
        "--source",
        default="terminal",
        choices=["feishu", "terminal", "scheduled", "wechat"],
        help="触发来源（默认 terminal）",
    )
    parser.add_argument("--note", default="", help="备注（可选）")
    args = parser.parse_args()

    record = append_log(args.skill, args.scene, args.satisfaction, args.source, args.note)

    print(f"已记录：{record['skill']}（满意度 {record['satisfaction']}/5）")
    print(f"  场景：{record['scene']}")
    print(f"  来源：{record['source']}")
    if record["note"]:
        print(f"  备注：{record['note']}")
    print(f"  写入：{LOG_FILE}")


if __name__ == "__main__":
    main()
