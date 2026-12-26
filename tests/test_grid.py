"""A 的二维建树测试，独立于 B 的矩形查询算法。"""

import pytest

from segment_tree import SegmentTree2D


def test_grid_example_and_rebuild():
    tree = SegmentTree2D()
    grid = [[3, 1, 4], [2, 6, 5]]
    tree.build(grid)
    grid[1][2] = 99
    assert (tree.rows, tree.cols) == (2, 3)
    assert (tree.row_base, tree.col_base) == (2, 4)
    assert tree.nodes[1][1] == (21, 1, 6)
    assert tree.nodes[1][2] == (12, 1, 6)
    assert tree.nodes[3][6] == (5, 5, 5)
    tree.build([[-1.5]])
    assert tree.nodes[1][1] == (-1.5, -1.5, -1.5)
    tree.build([])
    assert (tree.rows, tree.cols) == (0, 0)
    with pytest.raises(IndexError):
        tree.query(0, 0, 0, 0)


@pytest.mark.parametrize("rows,cols", [(1, 5), (3, 1), (2, 4), (5, 3), (3, 7)])
def test_every_node_against_grid(rows, cols):
    grid = [[-(r * cols + c + 1) for c in range(cols)] for r in range(rows)]
    tree = SegmentTree2D()
    tree.build(grid)

    # 从节点深度独立推算覆盖范围，检查补齐区域没有把最大值变为 0。
    def covered(node, base, size):
        level_start = 1 << (node.bit_length() - 1)
        width = base // level_start
        start = (node - level_start) * width
        return range(start, min(start + width, size))

    for i in range(1, 2 * tree.row_base):
        for j in range(1, 2 * tree.col_base):
            values = [
                grid[r][c]
                for r in covered(i, tree.row_base, rows)
                for c in covered(j, tree.col_base, cols)
            ]
            expected = (sum(values), min(values), max(values)) if values else (
                0, float("inf"), float("-inf")
            )
            assert tree.nodes[i][j] == expected


def test_grid_validation():
    tree = SegmentTree2D()
    with pytest.raises(IndexError):
        tree.query(0, 0, 0, 0)
    tree.build([[1, 2], [3, 4]])
    for bad_grid in ([[]], [[1], [2, 3]], [[1], []]):
        with pytest.raises(ValueError):
            tree.build(bad_grid)
    assert tree.nodes[1][1] == (10, 1, 4)
    for rect in [(1, 0, 0, 1), (-1, 1, 1, 0)]:
        with pytest.raises(ValueError):
            tree.query(*rect)
    for rect in [(-1, 0, 0, 1), (0, -1, 0, 1), (0, 0, 2, 1), (0, 0, 1, 2)]:
        with pytest.raises(IndexError):
            tree.query(*rect)
