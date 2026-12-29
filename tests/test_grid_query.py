"""B 的矩形查询测试：枚举 C 提供的网格中的所有闭矩形。"""

import csv
from pathlib import Path

import pytest

from segment_tree import SegmentTree2D


@pytest.mark.parametrize("filename,rows,cols", [
    ("grid_3x4_s2026.csv", 3, 4),
    ("grid_5x8_s7.csv", 5, 8),
])
def test_every_rectangle_against_cells(filename, rows, cols):
    path = Path(__file__).resolve().parents[1] / "results" / filename
    with path.open(encoding="utf-8", newline="") as handle:
        grid = [list(map(int, row)) for row in csv.reader(handle)]
    assert len(grid) == rows and all(len(row) == cols for row in grid)
    tree = SegmentTree2D()
    tree.build(grid)
    for r1 in range(rows):
        for r2 in range(r1, rows):
            for c1 in range(cols):
                for c2 in range(c1, cols):
                    cells = [
                        grid[r][c]
                        for r in range(r1, r2 + 1)
                        for c in range(c1, c2 + 1)
                    ]
                    rect = (r1, c1, r2, c2)
                    assert tree.query(*rect) == (sum(cells), min(cells), max(cells)), rect


def test_grid_query_after_rebuild():
    tree = SegmentTree2D()
    tree.build([[3, 1, 4], [2, 6, 5]])
    assert tree.query(0, 1, 1, 2) == (16, 1, 6)
    tree.build([[-3, -1.5, -4]])
    assert tree.query(0, 0, 0, 2) == (-8.5, -4, -1.5)
    tree.build([[-1], [-5], [-2]])
    assert tree.query(1, 0, 2, 0) == (-7, -5, -2)
    tree.build([[0]])
    assert tree.query(0, 0, 0, 0) == (0, 0, 0)
