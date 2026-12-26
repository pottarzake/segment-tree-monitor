"""C · 传感器监控系统：带时间戳读数、时间段查询与批量校准。

把按时间升序排列的读数映射成线段树的下标区间，再交给 StatTree 实现完成统计。
时间段 [t0, t1] 两端都包含；没有读数的时段返回 None，不调用 query。
"""

from __future__ import annotations

import csv
from bisect import bisect_left, bisect_right
from datetime import datetime, timedelta
from typing import Sequence

from .api import Number, StatTree, Stats
from .basic import BasicSegmentTree

TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def parse_time(text: str) -> datetime:
    """把 "2026-03-01 09:00:00" 这样的文本转成 datetime。"""
    return datetime.strptime(text.strip(), TIME_FORMAT)


def format_time(moment: datetime) -> str:
    """把 datetime 转回统一格式的文本。"""
    return moment.strftime(TIME_FORMAT)


class SensorMonitor:
    """一路传感器的读数记录。tree_cls 决定用基础树还是惰性传播树。"""

    def __init__(self, tree_cls: type[StatTree] = BasicSegmentTree) -> None:
        self.tree_cls = tree_cls
        self.times: list[datetime] = []
        self.values: list[Number] = []
        self.tree: StatTree | None = None

    def build(self, times: Sequence[datetime], values: Sequence[Number]) -> None:
        """用已有的时间戳和读数重建监控。要求两者等长且按时间升序。"""
        if len(times) != len(values):
            raise ValueError("时间戳和读数数量必须一致")
        for i in range(len(times) - 1):
            if times[i] > times[i + 1]:
                raise ValueError("读数必须按时间升序排列")
        self.times = list(times)
        self.values = list(values)
        self.tree = self.tree_cls()
        self.tree.build(self.values)

    def build_from_series(
        self, start: str, step_seconds: int, values: Sequence[Number]
    ) -> None:
        """按固定间隔生成时间戳，用于模拟采集。"""
        begin = parse_time(start)
        times = [begin + timedelta(seconds=step_seconds * i) for i in range(len(values))]
        self.build(times, values)

    def load_csv(self, path: str) -> None:
        """读取两列 CSV：第一列时间戳，第二列读数。表头自动跳过。"""
        times: list[datetime] = []
        values: list[Number] = []
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.reader(handle):
                if len(row) < 2:
                    continue
                try:
                    moment = parse_time(row[0])
                except ValueError:
                    continue
                times.append(moment)
                values.append(float(row[1]))
        self.build(times, values)

    def save_csv(self, path: str) -> None:
        """把当前读数写成 CSV，方便现场演示和复查。"""
        with open(path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["timestamp", "value"])
            for moment, value in zip(self.times, self.values):
                writer.writerow([format_time(moment), value])

    def index_range(self, t0: str, t1: str) -> tuple[int, int]:
        """把时间段 [t0, t1] 映射成闭区间下标 [l, r]。

        没有读数时返回 l > r，调用方据此跳过查询。
        """
        begin = parse_time(t0)
        end = parse_time(t1)
        if begin > end:
            raise ValueError("时间段的起点不能晚于终点")
        left = bisect_left(self.times, begin)
        right = bisect_right(self.times, end) - 1
        return left, right

    def count(self, t0: str, t1: str) -> int:
        """时间段内包含的读数条数。"""
        left, right = self.index_range(t0, t1)
        if left > right:
            return 0
        return right - left + 1

    def query_period(self, t0: str, t1: str) -> Stats | None:
        """统计时间段内的 (sum, min, max)。没有读数返回 None。"""
        left, right = self.index_range(t0, t1)
        if left > right:
            return None
        return self.tree.query(left, right)

    def calibrate(self, t0: str, t1: str, delta: Number) -> int:
        """对时间段内所有读数整体加上 delta，返回受影响的条数。"""
        left, right = self.index_range(t0, t1)
        if left > right:
            return 0
        self.tree.add(left, right, delta)
        for i in range(left, right + 1):
            self.values[i] = self.values[i] + delta
        return right - left + 1

    def set_at(self, moment: str, value: Number) -> bool:
        """把某个时间戳的读数改成 value。找不到该时间戳返回 False。"""
        target = parse_time(moment)
        index = bisect_left(self.times, target)
        if index >= len(self.times) or self.times[index] != target:
            return False
        self.tree.set(index, value)
        self.values[index] = value
        return True

    def value_at(self, moment: str) -> Number | None:
        """读取某个时间戳的单个读数。"""
        target = parse_time(moment)
        index = bisect_left(self.times, target)
        if index >= len(self.times) or self.times[index] != target:
            return None
        return self.values[index]

    def switch(self, tree_cls: type[StatTree]) -> None:
        """换一种线段树实现，用当前读数重建，用于两版算法对比。"""
        self.tree_cls = tree_cls
        self.tree = tree_cls()
        self.tree.build(self.values)
