"""B · 惰性传播线段树。"""

from __future__ import annotations

from typing import Sequence

from .api import Number, StatTree, Stats


class LazySegmentTree(StatTree):
    """带惰性传播的线段树：区间加打标记，查询或下探时下推，父节点统计值回算。"""

    def build(self, values: Sequence[Number]) -> None:
        raise NotImplementedError("待 B 实现")

    def set(self, i: int, value: Number) -> None:
        raise NotImplementedError("待 B 实现")

    def add(self, l: int, r: int, delta: Number) -> None:
        raise NotImplementedError("待 B 实现")

    def query(self, l: int, r: int) -> Stats:
        raise NotImplementedError("待 B 实现")
