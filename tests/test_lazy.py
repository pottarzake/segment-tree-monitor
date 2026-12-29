"""B 的惰性传播专项测试。"""

import pytest

from segment_tree import LazySegmentTree


def test_stacked_updates_then_assignment():
    values = [4, -3, 1, 7, 2, -6, 5]
    tree = LazySegmentTree()
    tree.build(values)
    expected = values.copy()

    # 不在更新之间查询，以便测试多层未下推标记相遇的情况。
    for left, right, delta in [
        (0, 6, 10), (0, 6, -4), (0, 3, 2), (2, 5, -8), (0, 6, 3), (0, 6, 0),
    ]:
        tree.add(left, right, delta)
        for i in range(left, right + 1):
            expected[i] += delta

    tree.set(2, -12)
    expected[2] = -12
    tree.add(2, 2, 1)
    expected[2] += 1
    for left in range(len(values)):
        for right in range(left, len(values)):
            part = expected[left:right + 1]
            assert tree.query(left, right) == (sum(part), min(part), max(part))


def test_partial_queries_then_update():
    tree = LazySegmentTree()
    tree.build([0.1, -2.3, 3.7, 1.5, 0.2])
    tree.add(0, 4, 0.1)
    tree.add(0, 4, 0.2)
    for _ in range(2):
        assert tree.query(1, 3) == pytest.approx((3.8, -2, 4))
    tree.add(1, 4, -0.5)
    assert tree.query(0, 4) == pytest.approx((2.7, -2.5, 3.5))


def test_rebuild_clears_pending_updates_and_copies_input():
    tree = LazySegmentTree()
    values = [1, 2, 3]
    tree.build(values)
    values[0] = 99
    tree.add(0, 2, 5)
    assert values == [99, 2, 3]
    assert tree.query(0, 2) == (21, 6, 8)
    tree.build([4, 5, 6])
    assert tree.query(1, 1) == (5, 5, 5)
    tree.build((-3.5,))
    tree.add(0, 0, -1)
    assert tree.query(0, 0) == (-4.5, -4.5, -4.5)
    tree.set(0, 0)
    assert tree.query(0, 0) == (0, 0, 0)


@pytest.mark.parametrize("reset", [False, True])
def test_empty_tree(reset):
    tree = LazySegmentTree()
    if reset:
        tree.build([1, 2])
        tree.add(0, 1, 5)
        tree.build([])
    with pytest.raises(IndexError):
        tree.query(0, 0)
    with pytest.raises(IndexError):
        tree.set(0, 1)
    with pytest.raises(IndexError):
        tree.add(0, 0, 0)


@pytest.mark.parametrize("left,right,error", [
    (-1, -2, ValueError), (2, 1, ValueError), (-1, 1, IndexError), (0, 3, IndexError),
])
def test_invalid_range_with_pending_update(left, right, error):
    tree = LazySegmentTree()
    tree.build([1, 2, 3])
    tree.add(0, 2, 4)
    with pytest.raises(error):
        tree.add(left, right, 0)
    with pytest.raises(error):
        tree.query(left, right)
    with pytest.raises(IndexError):
        tree.set(-1, 9)
    assert tree.query(0, 1) == (11, 5, 6)
