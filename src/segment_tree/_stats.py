"""一维和二维线段树共用的节点统计。"""

from math import inf

from .api import Number, Stats

EMPTY: Stats = (0, inf, -inf)


def leaf(value: Number) -> Stats:
    return value, value, value


def merge_stats(left: Stats, right: Stats) -> Stats:
    return left[0] + right[0], min(left[1], right[1]), max(left[2], right[2])
