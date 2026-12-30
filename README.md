# 基于线段树与惰性传播的实时数据统计

数据结构扩展专题 · 第 05 组 · 选题五。以传感器批量校准为例，验证基础线段树与惰性传播线段树的统计结果，比较不同数据规模、更新范围和读写比例下的效率。

**全组完成全部三项选做，与必做同步推进、统一验收、一起提交。** 三项分别为二维线段树、树状数组与线段树对比、监控规模增长实验。

| 文档 | 用途 |
| --- | --- |
| [项目总纲](docs/项目总纲.md) | 研究问题、演示样例、统一验收、实验方案、报告提纲与提交清单 |
| [五人分工](docs/选题五-五人分工.md) | 五位成员的姓名、职责、Issue、分支、自检与交接步骤、10 分钟汇报安排 |
| [项目架构](docs/项目架构.md) | 模块调用关系、文件放置位置、本地与公开材料的边界 |
| [公共接口](docs/interface.md) | 方法语义、区间边界、异常类型和联调样例 |
| [课程原文](docs/course/数据结构扩展专题2026-详细要求09.pdf) | 第 1 页为通用要求，第 7–8 页为选题五要求 |

## 技术栈

- Python 3.11 及以上，核心算法只用标准库
- pytest：单元测试与随机对拍
- matplotlib：性能实验绘图
- GitHub Actions（待配置），计划在 push 和 PR 时自动运行测试

## 目录结构

```text
.
├── .github/             # PR 模板
├── docs/                # 项目总纲、架构、分工与接口
│   └── course/          # 课程要求 PDF
├── src/segment_tree/    # 统计接口、基础树、二维树、惰性树和参考实现
├── tests/               # 联调样例及后续正确性测试
├── scripts/             # 数据生成、回放和绘图脚本
├── results/             # 可复现的实验记录
├── pyproject.toml       # pytest 配置
├── requirements-dev.txt # 测试与绘图依赖
└── README.md
```

[脚本说明](scripts/README.md)和[实验记录规范](results/README.md)分别说明如何组织输入和输出。组长本机另有 `本地资料/`，用于报送表、模板、草稿、定稿和备份，不随仓库同步。

## 环境准备

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Git Bash / macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## 运行测试

在仓库根目录执行：

```bash
python -m pytest
```

只跑联调样例：

```bash
python -m pytest tests/test_sample.py
```

## 当前进度

**两版一维线段树已接入监控系统，二维矩形查询已通过验证。** 下一步由 D 完成正确性验证和树状数组，E 可同步开展两版线段树的性能实验。

| 任务 | 负责人 | 状态 | 已交付成果或下一步 |
| --- | --- | --- | --- |
| 公共接口与基础线段树 | A 王宇东 | 已完成 | [基础树](src/segment_tree/basic.py)支持单点赋值、区间加、求和与极值查询 |
| 惰性传播线段树 | B 陈思行 | 已完成 | [惰性树](src/segment_tree/lazy.py)通过标记叠加、下推和区间加后单点赋值测试 |
| 传感器监控系统 | C 张峻赫 | 已联调 | [监控演示](scripts/demo_sensor.py)支持时段查询、批量校准和空时段处理，两版树输出一致 |
| 朴素数组、随机对拍与 CI | D 吴宸安 | 待提交 | 补齐 `NaiveTree`，对三种实现开展随机对拍，配置 GitHub Actions |
| 基础树与惰性树性能对比 | E 李朋真 | 待提交 | 用相同操作序列回放两版树，提交计时数据、图表和复现命令 |
| 选做 3.1 · 二维线段树 | 王宇东、陈思行、张峻赫 | 已验证 | [二维树](src/segment_tree/grid.py)在 3×4 和 5×8 网格上共 600 个矩形的总和与极值均与逐格计算一致 |
| 选做 3.2 · 树状数组对比 | 吴宸安、李朋真 | 待提交 | D 实现并核验区间加与区间求和，E 比较不同读写比例下的性能 |
| 选做 3.3 · 监控规模增长实验 | 张峻赫、李朋真、吴宸安 | 数据已就绪 | C 已提供 [1,000 条](results/series_n1000_s42.csv)和 [10,000 条](results/series_n10000_s42.csv)读数，待 E 测量内存、查询延迟和更新吞吐量，D 复跑 |

**测试结果**　基于 [3806ddf](https://github.com/pottarzake/segment-tree-monitor/commit/3806ddf0a6b034cfe9f22733d869a269d31d235c) 运行全量测试，44 项通过、2 项失败、0 项跳过。两项失败均来自 [朴素数组](src/segment_tree/oracle.py) 尚未实现的 `build` 方法。

在仓库根目录运行以下命令，可复现测试和监控演示。

```bash
python -m pytest -q
python scripts/demo_sensor.py
```

## 协作流程

**每位成员自检通过后，自行将成果合并到 `main`，无需等待组长或其他成员批准。** 可以在 GitHub 自行合并 PR，也可以在本地合并后正常推送。PR 用于记录变更，按需使用。

1. 按[五人分工](docs/选题五-五人分工.md)认领 Issue，从最新 `main` 建立对应分支。
2. 合并前同步最新 `main`。用 `git status` 和 `git diff --cached` 核对改动，含学号的名单表、联系方式、密钥和临时文件留在本地。
3. 代码改动运行相关测试和 `python -m pytest -q`。本次涉及的用例须通过，已有功能不能退化。其他未实现模块的已知失败应与最新 `main` 对照，在 Issue、提交说明或 [PR](.github/pull_request_template.md) 中记录命令与结果。文档改动核对内容和链接，实验成果检查数据、图表与复现命令。
4. 检查通过后本人直接合并。若主分支有新提交或发生冲突，先同步并重新检查受影响部分，再合并。合并后同步 `main`，在对应 Issue 记录进度。

提交信息建议用 `feat:`、`fix:`、`test:`、`docs:`、`perf:` 等前缀说明改动类型。
