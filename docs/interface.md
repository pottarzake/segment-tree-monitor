# 公共接口说明

所有实现都继承 `src/segment_tree/api.py` 中的抽象类 `StatTree`，对外暴露完全相同的四个方法。
基础线段树（A）、惰性传播线段树（B）和朴素数组（D）都遵守本约定，C、D、E 只依赖这个接口，不依赖具体实现。

## 模块与类名

| 文件 | 类 | 负责人 | 说明 |
| --- | --- | --- | --- |
| `src/segment_tree/basic.py` | `BasicSegmentTree` | A | 基础线段树，区间加递归到叶子，无惰性标记 |
| `src/segment_tree/lazy.py` | `LazySegmentTree` | B | 惰性传播线段树 |
| `src/segment_tree/oracle.py` | `NaiveTree` | D | 朴素数组，正确性参考实现 |

统一从包入口导入：

```python
from segment_tree import BasicSegmentTree, LazySegmentTree, NaiveTree, StatTree
```

## 调用方式

```python
tree = BasicSegmentTree()   # 无参构造
tree.build([3, 1, 4, 2])    # 建树，之后才能调用其他方法
```

`build` 可以重复调用，作用是把树重置为新的数据。

## 方法语义

| 方法 | 参数 | 行为 | 返回 |
| --- | --- | --- | --- |
| `build(values)` | `values`：数字序列（`int` 或 `float`），可为空 | 用 `values` 建树。必须复制数据，调用方之后修改原列表不得影响树。 | `None` |
| `set(i, value)` | `i`：下标；`value`：数字 | 把下标 `i` 处的值**赋值**为 `value`（不是加）。 | `None` |
| `add(l, r, delta)` | `l, r`：闭区间端点；`delta`：数字，可为负数或 0 | 把 `[l, r]` 内每个元素都加上 `delta`。 | `None` |
| `query(l, r)` | `l, r`：闭区间端点 | 统计闭区间 `[l, r]`。不修改树内数据。 | 三元组 `(sum, min, max)`，依次为区间和、最小值、最大值 |

下标从 0 开始，区间 `[l, r]` 的**左右端点均包含**，`query(l, l)` 合法。

## 边界与异常

设 `n` 为最近一次 `build` 的元素个数（未调用 `build` 或 `build([])` 后 `n = 0`）。

| 情形 | 约定 |
| --- | --- |
| `build([])` | 允许，建出空树 |
| `set(i, value)` 且 `i < 0` 或 `i >= n`（含空树） | 抛 `IndexError` |
| `add(l, r, delta)`、`query(l, r)` 且 `l > r` | 抛 `ValueError` |
| `add(l, r, delta)`、`query(l, r)` 且 `l < 0` 或 `r >= n`（含空树） | 抛 `IndexError` |
| 同时满足 `l < 0` 且 `l > r` | 先判 `l > r`，抛 `ValueError` |

异常信息不限，但异常类型必须按上表。`query` 只对非空区间调用；“没有读数的时间段”由 C 在监控系统层判断并处理，不要把空区间传给 `query`。

## 数值类型

`values`、`value`、`delta` 接受 `int` 或 `float`。树内不强制取整，原样保留数值类型；比较结果时 Python 的 `7 == 7.0` 成立，测试可直接比较元组。

## 复杂度要求

| 实现 | `build` | `set` | `add` | `query` |
| --- | --- | --- | --- | --- |
| `BasicSegmentTree` | O(n) | O(log n) | O(k log n)，k 为区间长度（最坏 O(n)） | O(log n) |
| `LazySegmentTree` | O(n) | O(log n) | O(log n) | O(log n) |
| `NaiveTree` | O(n) | O(1) | O(k) | O(k) |

## 联调样例

对应 `tests/test_sample.py`，三种实现都必须通过：

```python
tree = SomeTree()
tree.build([3, 1, 4, 2])
tree.query(0, 3)      # (10, 1, 4)
tree.add(0, 3, 2)     # 数组变为 [5, 3, 6, 4]
tree.query(0, 3)      # (18, 3, 6)
tree.set(2, 0)        # 数组变为 [5, 3, 0, 4]
tree.query(1, 3)      # (7, 0, 4)
```

## 当前状态

公共接口、三个类的骨架和样例测试已由组长提交。三个类的方法目前都抛 `NotImplementedError`，请各自替换为真实实现后，确保 `pytest tests/test_sample.py` 中自己的参数化用例通过。

## 扩展接口

二维线段树（A、B）和树状数组（D）的接口在必做部分验收通过后另行约定，不在此文件中。
