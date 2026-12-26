"""C · 现场演示：传感器读数、时间段统计、批量校准与两版算法对比。

用法（在仓库根目录）：
    python scripts/demo_sensor.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from segment_tree import BasicSegmentTree, LazySegmentTree
from segment_tree.monitor import SensorMonitor

START = "2026-03-01 09:00:00"
STEP = 60
READINGS = [21.03, 22.15, 23.47, 24.02, 25.66, 26.18, 27.31, 28.60, 27.05, 26.44]


def show(stats):
    """把 (sum, min, max) 打印成固定两位小数。"""
    if stats is None:
        return "None（该时间段没有读数）"
    total, smallest, largest = stats
    return f"(sum={round(total, 2)}, min={round(smallest, 2)}, max={round(largest, 2)})"


def build_monitor(tree_cls, values):
    monitor = SensorMonitor(tree_cls)
    monitor.build_from_series(START, STEP, values)
    return monitor


def main():
    print("=" * 60)
    print("第一幕：采集 10 条带时间戳的读数，按时间顺序存储")
    print("=" * 60)
    monitor = build_monitor(BasicSegmentTree, READINGS)
    for moment, value in zip(monitor.times, monitor.values):
        print(f"  {moment:%Y-%m-%d %H:%M:%S}  {value}")
    print(f"  共 {len(monitor.values)} 条读数")

    print()
    print("=" * 60)
    print("第二幕：把时间段映射成下标区间，查询统计值")
    print("=" * 60)
    t0, t1 = "2026-03-01 09:00:00", "2026-03-01 09:05:00"
    left, right = monitor.index_range(t0, t1)
    print(f"  查询 {t0} ~ {t1} -> 下标区间 [{left}, {right}]，共 {monitor.count(t0, t1)} 条")
    print(f"  校准前：{show(monitor.query_period(t0, t1))}")

    print()
    print("=" * 60)
    print("第三幕：批量校准，含负增量")
    print("=" * 60)
    changed = monitor.calibrate("2026-03-01 09:00:00", "2026-03-01 09:02:00", 2.5)
    print(f"  09:00:00~09:02:00 加 +2.5，影响 {changed} 条")
    changed = monitor.calibrate("2026-03-01 09:03:00", "2026-03-01 09:04:00", -0.8)
    print(f"  09:03:00~09:04:00 加 -0.8，影响 {changed} 条")

    print()
    print("=" * 60)
    print("第四幕：同一时间段再查一次，对比校准前后")
    print("=" * 60)
    print(f"  校准后：{show(monitor.query_period(t0, t1))}")

    print()
    print("=" * 60)
    print("第五幕：单点赋值与空时间段")
    print("=" * 60)
    ok = monitor.set_at("2026-03-01 09:01:00", 20.0)
    print(f"  09:01:00 赋值为 20.0 -> {'成功' if ok else '该时间戳不存在'}")
    print(f"  单点查询 09:01:00：{show(monitor.query_period('2026-03-01 09:01:00', '2026-03-01 09:01:00'))}")

    empty_start, empty_end = "2026-03-01 10:30:00", "2026-03-01 10:40:00"
    left, right = monitor.index_range(empty_start, empty_end)
    print(f"  查询 {empty_start} ~ {empty_end} -> 下标区间 [{left}, {right}]（l > r）")
    print(f"  结果：{show(monitor.query_period(empty_start, empty_end))}")
    print(f"  校准该时间段：影响 {monitor.calibrate(empty_start, empty_end, 1.0)} 条，未调用 add")

    print()
    print("=" * 60)
    print("第六幕：切换两版算法，核对同一时间段的结果")
    print("=" * 60)
    basic_stats = monitor.query_period(t0, t1)
    print(f"  基础线段树：{show(basic_stats)}")
    try:
        lazy_monitor = build_monitor(LazySegmentTree, monitor.values)
    except NotImplementedError:
        print("  惰性传播树：B 的 LazySegmentTree 尚未实现（NotImplementedError），暂无法对比")
    else:
        lazy_stats = lazy_monitor.query_period(t0, t1)
        print(f"  惰性传播树：{show(lazy_stats)}")
        print(f"  两版一致：{basic_stats == lazy_stats}")


if __name__ == "__main__":
    main()
