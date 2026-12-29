"""二维线段树。A 负责建树和接口，B 负责矩形查询。"""

from __future__ import annotations

from typing import Sequence

from ._stats import EMPTY, leaf, merge_stats
from .api import Number, Stats


def _cover(base: int, left: int, right: int) -> list[int]:
    """将闭区间分解为互不重叠的树节点，行、列共用。"""
    left += base
    right += base
    nodes = []
    while left <= right:
        # 边界节点的兄弟在区间外时，单独取出该节点，其余成对上移。
        if left % 2 == 1:
            nodes.append(left)
            left += 1
        if right % 2 == 0:
            nodes.append(right)
            right -= 1
        left //= 2
        right //= 2
    return nodes


class SegmentTree2D:
    """nodes[i][j] 统计行节点 i 和列节点 j 所覆盖的矩形。"""

    def __init__(self) -> None:
        self.rows = self.cols = 0
        self.row_base = self.col_base = 0
        self.nodes: list[list[Stats]] = []

    def build(self, grid: Sequence[Sequence[Number]]) -> None:
        """从等长的行重建静态网格。空列表清空整棵树。"""
        rows = len(grid)
        cols = len(grid[0]) if rows else 0
        if rows and (not cols or any(len(row) != cols for row in grid)):
            raise ValueError("网格的每一行必须非空且等长")

        self.rows, self.cols = rows, cols
        self.row_base = 1 << (rows - 1).bit_length() if rows else 0
        self.col_base = 1 << (cols - 1).bit_length() if cols else 0
        self.nodes = [[EMPTY] * (2 * self.col_base) for _ in range(2 * self.row_base)]

        # 每个真实行先独立建列树。补齐的位置保留 EMPTY。
        for i, row in enumerate(grid, start=self.row_base):
            current = self.nodes[i]
            for j, value in enumerate(row, start=self.col_base):
                current[j] = leaf(value)
            for j in range(self.col_base - 1, 0, -1):
                current[j] = merge_stats(current[2 * j], current[2 * j + 1])

        # 对每个列区间，合并上下两个行区间的统计。
        for i in range(self.row_base - 1, 0, -1):
            upper, lower = self.nodes[2 * i], self.nodes[2 * i + 1]
            for j in range(1, 2 * self.col_base):
                self.nodes[i][j] = merge_stats(upper[j], lower[j])

    def query(self, r1: int, c1: int, r2: int, c2: int) -> Stats:
        """查询从 (r1, c1) 到 (r2, c2) 的闭矩形，行列从 0 开始。"""
        if r1 > r2 or c1 > c2:
            raise ValueError("矩形起点不能超过终点")
        if r1 < 0 or c1 < 0 or r2 >= self.rows or c2 >= self.cols:
            raise IndexError("矩形超出网格范围")
        row_nodes = _cover(self.row_base, r1, r2)
        col_nodes = _cover(self.col_base, c1, c2)
        result = EMPTY
        for i in row_nodes:
            for j in col_nodes:
                result = merge_stats(result, self.nodes[i][j])
        return result
