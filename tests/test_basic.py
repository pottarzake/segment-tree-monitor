"""A 的基础树测试。跨实现随机对拍由 D 维护。"""

import pytest

from segment_tree import BasicSegmentTree


def test_rebuild_and_input_ownership():
    tree = BasicSegmentTree()
    values = [3, 1, 4, 2]
    tree.build(values)
    values[0] = 99
    tree.add(0, 3, 2)
    assert values == [99, 1, 4, 2]
    assert tree.query(0, 3) == (18, 3, 6)

    tree.build((-3.5,))
    tree.add(0, 0, -1)
    assert tree.query(0, 0) == (-4.5, -4.5, -4.5)
    tree.set(0, 0)
    assert tree.query(0, 0) == (0, 0, 0)


def test_overlapping_updates_and_assignment():
    tree = BasicSegmentTree()
    tree.build([4, -3, 1, 7, 2])
    tree.add(0, 3, 2)
    tree.add(2, 4, -5)
    tree.set(3, -8)
    tree.add(1, 4, 0)
    tree.add(4, 4, 1.5)
    expected = [6, -1, -2, -8, -1.5]
    for left in range(len(expected)):
        for right in range(left, len(expected)):
            part = expected[left:right + 1]
            assert tree.query(left, right) == (sum(part), min(part), max(part))


@pytest.mark.parametrize("reset", [False, True])
def test_empty_and_reset(reset):
    tree = BasicSegmentTree()
    if reset:
        tree.build([1])
        tree.build([])
    with pytest.raises(IndexError):
        tree.query(0, 0)
    with pytest.raises(IndexError):
        tree.add(0, 0, 1)
    with pytest.raises(IndexError):
        tree.set(0, 1)


@pytest.mark.parametrize("left,right,error", [
    (-1, -2, ValueError), (2, 1, ValueError), (-1, 1, IndexError), (0, 3, IndexError),
])
def test_invalid_ranges_leave_tree_unchanged(left, right, error):
    tree = BasicSegmentTree()
    tree.build([1, 3, 2])
    with pytest.raises(error):
        tree.add(left, right, 5)
    with pytest.raises(error):
        tree.query(left, right)
    with pytest.raises(IndexError):
        tree.set(-1, 9)
    assert tree.query(0, 2) == (6, 1, 3)
