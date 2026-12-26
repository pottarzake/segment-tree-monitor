"""生成二维传感器网格，并给出若干矩形区域的统计值，供 A、B 验收二维线段树。

用法：
    python scripts/gen_grid.py --rows 5 --cols 8 --seed 7 --out results/grid_5x8_s7.csv
"""

import argparse
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

REGIONS_NAME = [
    "整矩阵",
    "第 0 行",
    "第 0 列",
    "中间区域",
    "右下角 2x2",
]


def make_grid(rows, cols, seed, low, high):
    """生成 rows x cols 的整数网格，同一 seed 结果固定。"""
    rng = random.Random(seed)
    return [[rng.randint(low, high) for _ in range(cols)] for _ in range(rows)]


def naive_stats(grid, r1, c1, r2, c2):
    """朴素算法：逐个元素累加，作为二维线段树的对照。"""
    total = 0
    smallest = None
    largest = None
    for i in range(r1, r2 + 1):
        for j in range(c1, c2 + 1):
            value = grid[i][j]
            total += value
            if smallest is None or value < smallest:
                smallest = value
            if largest is None or value > largest:
                largest = value
    return total, smallest, largest


def write_grid(grid, path):
    """写宽格式 CSV：每行一条网格行，纯数值，便于直接读成二维列表。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        for row in grid:
            writer.writerow(row)


def main():
    parser = argparse.ArgumentParser(description="生成传感器网格数据")
    parser.add_argument("--rows", type=int, default=5)
    parser.add_argument("--cols", type=int, default=8)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--low", type=int, default=10)
    parser.add_argument("--high", type=int, default=40)
    parser.add_argument("--out", default="results/grid.csv")
    args = parser.parse_args()

    grid = make_grid(args.rows, args.cols, args.seed, args.low, args.high)
    out_path = Path(args.out)
    write_grid(grid, out_path)

    rows = args.rows
    cols = args.cols
    regions = [
        (0, 0, rows - 1, cols - 1),
        (0, 0, 0, cols - 1),
        (0, 0, rows - 1, 0),
        (max(rows // 4, 0), max(cols // 4, 0), max(rows * 3 // 4, 0), max(cols * 3 // 4, 0)),
        (max(rows - 2, 0), max(cols - 2, 0), rows - 1, cols - 1),
    ]

    print(f"网格 {rows} 行 x {cols} 列，种子 {args.seed}，数值范围 [{args.low}, {args.high}]")
    print(f"已写入 {out_path}")
    print("供二维线段树核对的统计值 (sum, min, max)：")
    for name, (r1, c1, r2, c2) in zip(REGIONS_NAME, regions):
        total, smallest, largest = naive_stats(grid, r1, c1, r2, c2)
        print(f"  {name:<10} 行[{r1},{r2}] 列[{c1},{c2}] -> ({total}, {smallest}, {largest})")


if __name__ == "__main__":
    main()
