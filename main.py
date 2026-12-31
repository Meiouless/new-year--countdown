"""A tiny New Year countdown project.

Run it with:
    python3 main.py
    python3 main.py --name Qiu
"""

from __future__ import annotations

import argparse
import random
from datetime import datetime
from zoneinfo import ZoneInfo

BLESSINGS = [
    "愿你新的一年心想事成，好运常伴。",
    "愿你身体健康，笑口常开。",
    "愿你所求皆如愿，所行皆坦途。",
    "愿你新的一年闪闪发光，越来越好。",
]


def next_new_year(now: datetime) -> datetime:
    """Return January 1 of the next year in the same timezone as ``now``."""
    return datetime(now.year + 1, 1, 1, tzinfo=now.tzinfo)


def format_countdown(now: datetime) -> str:
    target = next_new_year(now)
    remaining = target - now
    total_seconds = max(0, int(remaining.total_seconds()))
    days, remainder = divmod(total_seconds, 86_400)
    hours, remainder = divmod(remainder, 3_600)
    minutes, seconds = divmod(remainder, 60)
    return f"距离 {target.year} 年还有 {days} 天 {hours} 小时 {minutes} 分 {seconds} 秒。"


def greeting(name: str, now: datetime, rng: random.Random | None = None) -> str:
    blessing = (rng or random).choice(BLESSINGS)
    return f"你好，{name}！\n{format_countdown(now)}\n{blessing}"


def main() -> None:
    parser = argparse.ArgumentParser(description="新年倒计时小项目")
    parser.add_argument("--name", default="朋友", help="祝福对象的名字")
    parser.add_argument(
        "--timezone",
        default="Asia/Shanghai",
        help="时区，例如 Asia/Shanghai",
    )
    args = parser.parse_args()

    now = datetime.now(ZoneInfo(args.timezone))
    print(greeting(args.name, now))


if __name__ == "__main__":
    main()
