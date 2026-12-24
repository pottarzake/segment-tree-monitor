"""A · 基础线段树（无惰性传播，作为对照组）。"""

from __future__ import annotations

from typing import Sequence

from .api import Number, StatTree, Stats


class BasicSegmentTree(StatTree):
    """基础线段树：区间加递归更新到叶子，不维护惰性标记。"""

    def build(self, values: Sequence[Number]) -> None:
        raise NotImplementedError("待 A 实现")

    def set(self, i: int, value: Number) -> None:
        raise NotImplementedError("待 A 实现")

    def add(self, l: int, r: int, delta: Number) -> None:
        raise NotImplementedError("待 A 实现")

    def query(self, l: int, r: int) -> Stats:
        raise NotImplementedError("待 A 实现")
