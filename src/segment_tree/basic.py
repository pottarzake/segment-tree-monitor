"""A · 基础线段树（无惰性传播，作为对照组）。"""

from __future__ import annotations

from typing import Sequence

from ._stats import EMPTY, leaf, merge_stats
from .api import Number, StatTree, Stats


class BasicSegmentTree(StatTree):
    """基础线段树：区间加递归更新到叶子，不维护惰性标记。"""

    def __init__(self) -> None:
        self._n = 0
        self._nodes: list[Stats] = []

    def build(self, values: Sequence[Number]) -> None:
        self._n = len(values)
        self._nodes = [EMPTY] * (4 * self._n)
        if self._n:
            self._build(1, 0, self._n - 1, values)

    def _build(self, p: int, lo: int, hi: int, values: Sequence[Number]) -> None:
        if lo == hi:
            self._nodes[p] = leaf(values[lo])
            return
        mid = (lo + hi) // 2
        self._build(2 * p, lo, mid, values)
        self._build(2 * p + 1, mid + 1, hi, values)
        self._pull(p)

    def _pull(self, p: int) -> None:
        self._nodes[p] = merge_stats(self._nodes[2 * p], self._nodes[2 * p + 1])

    def _check_range(self, l: int, r: int) -> None:
        if l > r:
            raise ValueError("左端点不能大于右端点")
        if l < 0 or r >= self._n:
            raise IndexError("区间超出数组范围")

    def set(self, i: int, value: Number) -> None:
        self._check_range(i, i)
        self._update(1, 0, self._n - 1, i, i, value, assign=True)

    def add(self, l: int, r: int, delta: Number) -> None:
        self._check_range(l, r)
        self._update(1, 0, self._n - 1, l, r, delta, assign=False)

    def _update(
        self, p: int, lo: int, hi: int, l: int, r: int, value: Number, assign: bool
    ) -> None:
        # 即使完全覆盖内部节点，也要更新每个叶子，以便和惰性传播对比。
        if lo == hi:
            self._nodes[p] = leaf(value if assign else self._nodes[p][0] + value)
            return
        mid = (lo + hi) // 2
        if l <= mid:
            self._update(2 * p, lo, mid, l, r, value, assign)
        if r > mid:
            self._update(2 * p + 1, mid + 1, hi, l, r, value, assign)
        self._pull(p)

    def query(self, l: int, r: int) -> Stats:
        self._check_range(l, r)
        return self._query(1, 0, self._n - 1, l, r)

    def _query(self, p: int, lo: int, hi: int, l: int, r: int) -> Stats:
        if l <= lo and hi <= r:
            return self._nodes[p]
        mid = (lo + hi) // 2
        if r <= mid:
            return self._query(2 * p, lo, mid, l, r)
        if l > mid:
            return self._query(2 * p + 1, mid + 1, hi, l, r)
        return merge_stats(
            self._query(2 * p, lo, mid, l, r),
            self._query(2 * p + 1, mid + 1, hi, l, r),
        )
