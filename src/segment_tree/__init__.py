"""线段树与惰性传播实验包。

导出：
    StatTree          公共抽象接口
    BasicSegmentTree  A · 基础线段树（无惰性传播）
    SegmentTree2D     A、B · 二维建树与矩形查询
    LazySegmentTree   B · 惰性传播线段树
    NaiveTree         D · 朴素数组参考实现
"""

from .api import Number, StatTree, Stats
from .basic import BasicSegmentTree
from .grid import SegmentTree2D
from .lazy import LazySegmentTree
from .oracle import NaiveTree

__all__ = [
    "Number",
    "Stats",
    "StatTree",
    "BasicSegmentTree",
    "SegmentTree2D",
    "LazySegmentTree",
    "NaiveTree",
]
