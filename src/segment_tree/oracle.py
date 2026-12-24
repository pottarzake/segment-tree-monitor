"""D · 朴素数组参考实现（对拍基准，也供 C、E 提前联调）。"""

from __future__ import annotations

from typing import Sequence

from .api import Number, StatTree, Stats


class NaiveTree(StatTree):
    """朴素数组：直接存列表，每次操作遍历区间，正确性优先，不追求效率。"""

    def build(self, values: Sequence[Number]) -> None:
        raise NotImplementedError("待 D 实现")

    def set(self, i: int, value: Number) -> None:
        raise NotImplementedError("待 D 实现")

    def add(self, l: int, r: int, delta: Number) -> None:
        raise NotImplementedError("待 D 实现")

    def query(self, l: int, r: int) -> Stats:
        raise NotImplementedError("待 D 实现")
