"""B · 惰性传播线段树。"""

from __future__ import annotations

from typing import Sequence

from ._stats import leaf, merge_stats
from .api import Number, Stats
from .basic import BasicSegmentTree


class LazySegmentTree(BasicSegmentTree):
    """复用基础树的建树、边界检查和操作入口，改用惰性传播处理区间加。"""

    def __init__(self) -> None:
        super().__init__()
        self._lazy: list[Number] = []

    def build(self, values: Sequence[Number]) -> None:
        super().build(values)
        self._lazy = [0] * len(self._nodes)

    def _apply(self, p: int, length: int, delta: Number) -> None:
        # 统计值已包含增量，标记只记录孩子尚未收到的部分。
        total, smallest, largest = self._nodes[p]
        self._nodes[p] = total + length * delta, smallest + delta, largest + delta
        if length > 1:
            self._lazy[p] += delta

    def _push(self, p: int, lo: int, mid: int, hi: int) -> None:
        delta = self._lazy[p]
        if delta:
            self._apply(2 * p, mid - lo + 1, delta)
            self._apply(2 * p + 1, hi - mid, delta)
            self._lazy[p] = 0

    def _update(
        self, p: int, lo: int, hi: int, l: int, r: int, value: Number, assign: bool
    ) -> None:
        if l <= lo and hi <= r:
            if assign:  # set 只覆盖一个叶子，直接替换已计入历史增量的值。
                self._nodes[p] = leaf(value)
            else:
                self._apply(p, hi - lo + 1, value)
            return

        mid = (lo + hi) // 2
        self._push(p, lo, mid, hi)
        if l <= mid:
            self._update(2 * p, lo, mid, l, r, value, assign)
        if r > mid:
            self._update(2 * p + 1, mid + 1, hi, l, r, value, assign)
        self._pull(p)

    def _query(self, p: int, lo: int, hi: int, l: int, r: int) -> Stats:
        if l <= lo and hi <= r:
            return self._nodes[p]
        mid = (lo + hi) // 2
        self._push(p, lo, mid, hi)
        if r <= mid:
            return self._query(2 * p, lo, mid, l, r)
        if l > mid:
            return self._query(2 * p + 1, mid + 1, hi, l, r)
        return merge_stats(
            self._query(2 * p, lo, mid, l, r),
            self._query(2 * p + 1, mid + 1, hi, l, r),
        )
