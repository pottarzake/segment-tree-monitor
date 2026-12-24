"""联调样例：docs/interface.md 中的场景，三种实现都必须通过。

在实现完成前，本文件会以 NotImplementedError 失败，这是预期状态。
"""

import pytest

from segment_tree import BasicSegmentTree, LazySegmentTree, NaiveTree

IMPLEMENTATIONS = [
    pytest.param(BasicSegmentTree, id="basic"),
    pytest.param(LazySegmentTree, id="lazy"),
    pytest.param(NaiveTree, id="oracle"),
]


@pytest.mark.parametrize("tree_cls", IMPLEMENTATIONS)
def test_interface_sample(tree_cls):
    tree = tree_cls()
    tree.build([3, 1, 4, 2])
    assert tree.query(0, 3) == (10, 1, 4)
    assert tree.query(2, 2) == (4, 4, 4)

    tree.add(0, 3, 2)  # [5, 3, 6, 4]
    assert tree.query(0, 3) == (18, 3, 6)

    tree.set(2, 0)  # [5, 3, 0, 4]
    assert tree.query(1, 3) == (7, 0, 4)
    assert tree.query(0, 3) == (12, 0, 5)


@pytest.mark.parametrize("tree_cls", IMPLEMENTATIONS)
def test_sample_invalid_range(tree_cls):
    tree = tree_cls()
    tree.build([3, 1, 4, 2])

    with pytest.raises(ValueError):
        tree.query(3, 1)
    with pytest.raises(IndexError):
        tree.query(0, 4)
    with pytest.raises(IndexError):
        tree.add(-1, 2, 1)
    with pytest.raises(IndexError):
        tree.set(4, 0)
