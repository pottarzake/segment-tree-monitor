"""C · 传感器监控系统测试：时间段映射、批量校准、CSV 往返回与两版算法核对。"""

import random

import pytest

from segment_tree import BasicSegmentTree, LazySegmentTree
from segment_tree.monitor import SensorMonitor

START = "2026-03-01 09:00:00"
STEP = 60


def make_monitor(values, tree_cls=BasicSegmentTree):
    monitor = SensorMonitor(tree_cls)
    monitor.build_from_series(START, STEP, values)
    return monitor


def naive_stats(values, l, r):
    """朴素数组参考实现：直接遍历区间。"""
    part = values[l : r + 1]
    return sum(part), min(part), max(part)


def test_single_reading():
    monitor = make_monitor([21])
    assert monitor.count(START, START) == 1
    assert monitor.query_period(START, START) == (21, 21, 21)


def test_five_readings():
    monitor = make_monitor([10, 20, 30, 40, 50])
    assert monitor.query_period("2026-03-01 09:00:00", "2026-03-01 09:04:00") == (150, 10, 50)
    assert monitor.query_period("2026-03-01 09:01:00", "2026-03-01 09:03:00") == (90, 20, 40)
    assert monitor.query_period("2026-03-01 09:02:00", "2026-03-01 09:02:00") == (30, 30, 30)


def test_seven_readings():
    values = [5, 1, 9, 3, 7, 2, 8]
    monitor = make_monitor(values)
    assert monitor.query_period("2026-03-01 09:00:00", "2026-03-01 09:06:00") == (35, 1, 9)
    assert monitor.query_period("2026-03-01 09:02:00", "2026-03-01 09:04:00") == (19, 3, 9)


def test_index_range_boundaries():
    monitor = make_monitor([1, 2, 3, 4, 5])
    assert monitor.index_range("2026-03-01 09:00:00", "2026-03-01 09:04:00") == (0, 4)
    assert monitor.index_range("2026-03-01 08:00:00", "2026-03-01 08:30:00") == (0, -1)
    assert monitor.index_range("2026-03-01 09:04:30", "2026-03-01 11:00:00") == (5, 4)
    assert monitor.count("2026-03-01 09:01:00", "2026-03-01 09:02:00") == 2


def test_empty_period_returns_none():
    monitor = make_monitor([1, 2, 3])
    assert monitor.query_period("2026-03-01 10:30:00", "2026-03-01 10:40:00") is None
    assert monitor.calibrate("2026-03-01 10:30:00", "2026-03-01 10:40:00", 5) == 0
    assert monitor.query_period(START, "2026-03-01 09:02:00") == (6, 1, 3)


def test_reversed_period_raises():
    monitor = make_monitor([1, 2, 3])
    with pytest.raises(ValueError):
        monitor.index_range("2026-03-01 09:02:00", "2026-03-01 09:00:00")


def test_sample_scenario_from_docs():
    monitor = make_monitor([3, 1, 4, 2])
    assert monitor.query_period(START, "2026-03-01 09:03:00") == (10, 1, 4)
    monitor.calibrate(START, "2026-03-01 09:03:00", 2)
    assert monitor.query_period(START, "2026-03-01 09:03:00") == (18, 3, 6)
    assert monitor.set_at("2026-03-01 09:02:00", 0)
    assert monitor.query_period("2026-03-01 09:01:00", "2026-03-01 09:03:00") == (7, 0, 4)


def test_negative_delta_and_repeat_calibration():
    monitor = make_monitor([10, 10, 10, 10])
    monitor.calibrate(START, START, -3)
    monitor.calibrate(START, START, -4)
    assert monitor.query_period(START, START) == (3, 3, 3)
    monitor.calibrate("2026-03-01 09:00:00", "2026-03-01 09:03:00", -1)
    assert monitor.query_period(START, "2026-03-01 09:03:00") == (29, 2, 9)


def test_set_at_unknown_timestamp():
    monitor = make_monitor([1, 2, 3])
    assert monitor.value_at("2026-03-01 09:00:30") is None
    assert monitor.set_at("2026-03-01 09:00:30", 99) is False
    assert monitor.query_period(START, "2026-03-01 09:02:00") == (6, 1, 3)


def test_csv_roundtrip(tmp_path):
    values = [21.5, 22.25, 23.75, 24.0]
    monitor = make_monitor(values)
    path = tmp_path / "readings.csv"
    monitor.save_csv(str(path))

    loaded = SensorMonitor(BasicSegmentTree)
    loaded.load_csv(str(path))
    assert len(loaded.values) == 4
    assert loaded.query_period(START, "2026-03-01 09:03:00") == (91.5, 21.5, 24.0)


def test_build_rejects_unsorted():
    monitor = SensorMonitor(BasicSegmentTree)
    with pytest.raises(ValueError):
        monitor.build_from_series(START, -60, [1, 2, 3])


def test_compare_with_naive_over_random_operations():
    rng = random.Random(2026)
    values = [rng.randint(10, 40) for _ in range(7)]
    monitor = make_monitor(values)
    mirror = list(values)

    for _ in range(60):
        left = rng.randrange(7)
        right = rng.randrange(left, 7)
        if rng.random() < 0.5:
            delta = rng.randint(-9, 9)
            monitor.calibrate(monitor.times[left].strftime("%Y-%m-%d %H:%M:%S"),
                              monitor.times[right].strftime("%Y-%m-%d %H:%M:%S"), delta)
            for i in range(left, right + 1):
                mirror[i] += delta
        else:
            monitor.set_at(monitor.times[left].strftime("%Y-%m-%d %H:%M:%S"), rng.randint(0, 50))
            mirror[left] = monitor.values[left]

        t0 = monitor.times[left].strftime("%Y-%m-%d %H:%M:%S")
        t1 = monitor.times[right].strftime("%Y-%m-%d %H:%M:%S")
        assert monitor.query_period(t0, t1) == naive_stats(mirror, left, right)


def test_lazy_matches_basic():
    values = [12, 5, 8, 19, 3, 25, 7]
    try:
        lazy_monitor = make_monitor(values, LazySegmentTree)
    except NotImplementedError:
        pytest.skip("B 的 LazySegmentTree 尚未实现")

    basic_monitor = make_monitor(values, BasicSegmentTree)
    period = (START, "2026-03-01 09:06:00")
    assert lazy_monitor.query_period(*period) == basic_monitor.query_period(*period)

    lazy_monitor.calibrate(START, "2026-03-01 09:03:00", 4)
    basic_monitor.calibrate(START, "2026-03-01 09:03:00", 4)
    lazy_monitor.calibrate("2026-03-01 09:04:00", "2026-03-01 09:06:00", -2)
    basic_monitor.calibrate("2026-03-01 09:04:00", "2026-03-01 09:06:00", -2)
    assert lazy_monitor.query_period(*period) == basic_monitor.query_period(*period)
