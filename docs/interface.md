# 公共接口说明

一维统计的三种实现都继承 `src/segment_tree/api.py` 中的抽象类 `StatTree`，对外暴露完全相同的四个方法。
基础线段树（A）、惰性传播线段树（B）和朴素数组（D）都遵守本约定，C、D、E 只依赖这个接口，不依赖具体实现。

## 组长交接范围与验收

这次交付解决两个依赖。C、D、E 需要一版能直接运行的一维统计实现，B 需要已建好的二维节点和确定的坐标约定。各成员可以分头接入。

| 使用者 | 从哪里接入 | 如何确认接入正确 |
| --- | --- | --- |
| B 陈思行 | 在 `src/segment_tree/grid.py` 的 `SegmentTree2D.query` 中实现矩形查询，复用下文的节点与统计合并方法 | 先检查示例网格的根节点和叶子，再用逐格遍历核对任意矩形 |
| C 张峻赫 | 监控端将时段映射为闭区间，先用 `BasicSegmentTree` 调用 `add` 和 `query` | 四条读数全段加 2 后得到 `(18, 3, 6)` |
| D 吴宸安 | 对拍程序把相同操作传给基础树和自己的朴素数组，树状数组只对比区间和 | 单点赋值后区间 `[1, 3]` 的统计为 `(7, 0, 4)` |
| E 李朋真 | 每轮用相同初值调用 `build`，先用基础树跑通操作回放 | 相同操作得到相同结果。对照实现到位后再采集正式比较数据 |

A 交付一维实现、二维建树、包导出和对应测试。在仓库根目录用 `python -m pytest -q -k "basic or grid"` 核对。B 的惰性传播和矩形查询、D 的朴素数组和树状数组分别由本人实现。待联合核对的是 C 的正式网格样例与 D、E 的回放参数，当前可用下文样例独立开发。

## 一维模块与类名

| 文件 | 类 | 负责人 | 说明 |
| --- | --- | --- | --- |
| `src/segment_tree/basic.py` | `BasicSegmentTree` | A | 基础线段树，区间加递归到叶子，无惰性标记 |
| `src/segment_tree/lazy.py` | `LazySegmentTree` | B | 惰性传播线段树 |
| `src/segment_tree/oracle.py` | `NaiveTree` | D | 朴素数组，正确性参考实现 |

统一从包入口导入。pytest 已配置 `src` 搜索路径。直接试运行下列 Python 示例时，可在 `src/` 目录启动 Python。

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

`values`、`value`、`delta` 接受 `int` 或 `float`。树内不强制取整。对拍时整数结果精确比较，浮点运算可能因相加顺序产生舍入差异，可用 `pytest.approx` 核对。

## 复杂度要求

| 实现 | `build` | `set` | `add` | `query` |
| --- | --- | --- | --- | --- |
| `BasicSegmentTree` | O(n) | O(log n) | O(k + log n)，k 为区间长度，整段更新 O(n) | O(log n) |
| `LazySegmentTree` | O(n) | O(log n) | O(log n) | O(log n) |
| `NaiveTree` | O(n) | O(1) | O(k) | O(k) |

## 联调样例

对应 `tests/test_sample.py`，三种实现都必须通过：

```python
from segment_tree import BasicSegmentTree

tree = BasicSegmentTree()
tree.build([3, 1, 4, 2])
tree.query(0, 3)      # (10, 1, 4)
tree.add(0, 3, 2)     # 数组变为 [5, 3, 6, 4]
tree.query(0, 3)      # (18, 3, 6)
tree.set(2, 0)        # 数组变为 [5, 3, 0, 4]
tree.query(1, 3)      # (7, 0, 4)
```

## 选做 3.1 · 二维建树和矩形查询

`SegmentTree2D` 是独立的静态二维树。调用 `build(grid)` 重建，输入为等长的数值行。空列表表示空树，非空网格出现空行或行长不一致时抛 `ValueError`。建树后修改原网格不会影响树。

```python
from segment_tree import SegmentTree2D

tree = SegmentTree2D()
tree.build([[3, 1, 4], [2, 6, 5]])
assert (tree.rows, tree.cols) == (2, 3)
assert (tree.row_base, tree.col_base) == (2, 4)
assert tree.nodes[1][1] == (21, 1, 6)  # 整张网格
assert tree.nodes[1][2] == (12, 1, 6)  # 所有行的前两列
assert tree.nodes[3][6] == (5, 5, 5)   # 第 1 行、第 2 列，均从 0 计数
```

**B 接手的位置**　`query(r1, c1, r2, c2)` 返回闭矩形的 `(sum, min, max)`。入口已检查行列顺序和范围。任一方向起点大于终点先抛 `ValueError`，越界或空树抛 `IndexError`。合法查询的遍历留给 B 实现。上例 `query(0, 1, 1, 2)` 覆盖 1、4、6、5，预期为 `(16, 1, 6)`。

- 行树和列树的根编号均为 1，节点 `p` 的左右孩子是 `2*p` 和 `2*p+1`。下标 0 留空。行、列容量分别向上补到 2 的幂，叶子坐标为 `(row_base + r, col_base + c)`。
- `nodes[i][j]` 是行节点 i 和列节点 j 覆盖区域的统计。查询只读节点。可用 `grid.py` 中导入的 `merge_stats(left, right)` 合并统计，以 `EMPTY` 为初值。补齐位置的 `EMPTY = (0, +∞, −∞)` 不影响有效数据的极值。
- 建树时间和空间均为 O(行数 × 列数)。先在每一行建列树，再对同一列节点自下而上合并行统计。

## 选做 3.2 与 3.3 · 对比实验

- **3.2 树状数组对比**　D、E 在首轮约定区间加与区间求和的调用方式，沿用一维闭区间。以 `[3, 1, 4, 2]` 为例，全段加 2 后，区间 `[1, 3]` 的和为 13。树状数组的结果与两版线段树 `query` 返回的第一项核对。
- **3.3 监控规模增长实验**　C、E 在首轮确定数据规模、种子和时间范围的传递方式。各档使用同一读写比例与区间长度分布，分别记录内存占用、查询延迟和更新吞吐量。
