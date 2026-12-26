"""生成一维时序读数，供 D 对拍和 E 做规模实验。

用法：
    python scripts/gen_monitor_data.py --n 100000 --seed 42 --out results/series_n100000_s42.csv
"""

import argparse
import csv
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def make_series(n, seed, start, step_seconds, low, high):
    """生成 n 条 (时间戳, 读数)。时间戳等间隔递增，读数在 [low, high] 内随机。"""
    rng = random.Random(seed)
    begin = datetime.strptime(start, TIME_FORMAT)
    rows = []
    for i in range(n):
        moment = begin + timedelta(seconds=step_seconds * i)
        value = rng.randint(low, high)
        rows.append((moment.strftime(TIME_FORMAT), value))
    return rows


def main():
    parser = argparse.ArgumentParser(description="生成带时间戳的传感器读数")
    parser.add_argument("--n", type=int, default=1000, help="读数条数")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--start", default="2026-03-01 00:00:00")
    parser.add_argument("--step", type=int, default=1, help="采样间隔，单位秒")
    parser.add_argument("--low", type=int, default=20)
    parser.add_argument("--high", type=int, default=35)
    parser.add_argument("--out", default="results/series.csv")
    args = parser.parse_args()

    rows = make_series(args.n, args.seed, args.start, args.step, args.low, args.high)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["timestamp", "value"])
        writer.writerows(rows)

    last = rows[-1][0] if rows else "无"
    print(f"已写入 {out_path}")
    print(f"条数 {len(rows)}，种子 {args.seed}，起点 {args.start}，间隔 {args.step} 秒")
    print(f"首条 {rows[0][0] if rows else '无'}，末条 {last}")


if __name__ == "__main__":
    main()
