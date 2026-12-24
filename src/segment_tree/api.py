"""公共接口定义。

基础线段树（A）、惰性传播线段树（B）和朴素数组参考实现（D）都继承 StatTree，
保证 C、D、E 能用同一套调用方式切换实现。

完整语义见 docs/interface.md。
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence

Number = int | float
Stats = tuple[Number, Number, Number]  # (sum, min, max)


class StatTree(ABC):
    """支持单点赋值、区间加和区间统计（和、最小值、最大值）的抽象接口。

    调用顺序：先无参构造，再调用 build(values)；build 可重复调用以重置数据。
    下标从 0 开始，区间 [l, r] 左右端点均包含。
    """

    @abstractmethod
    def build(self, values: Sequence[Number]) -> None:
        """用 values 建树（或重置为 values）。

        values 可以为空序列。实现必须复制数据，之后调用方修改 values 不得影响树。
        """

    @abstractmethod
    def set(self, i: int, value: Number) -> None:
        """把下标 i 处的值赋为 value。

        i 越界（含树为空）时抛出 IndexError。
        """

    @abstractmethod
    def add(self, l: int, r: int, delta: Number) -> None:
        """把闭区间 [l, r] 内每个元素都加上 delta（可为负数或 0）。

        l > r 时抛出 ValueError；l < 0 或 r >= n 时抛出 IndexError。
        """

    @abstractmethod
    def query(self, l: int, r: int) -> Stats:
        """返回闭区间 [l, r] 的 (sum, min, max)。

        l > r 时抛出 ValueError；l < 0 或 r >= n 时抛出 IndexError。
        """
