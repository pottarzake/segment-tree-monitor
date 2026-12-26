# 基于线段树与惰性传播的实时数据统计

数据结构扩展专题 · 第 05 组 · 选题五。以传感器批量校准为例，验证基础线段树与惰性传播线段树的统计结果，比较不同数据规模、更新范围和读写比例下的效率。

**全组完成全部三项选做，与必做同步推进、统一验收、一起提交。** 三项分别为二维线段树、树状数组与线段树对比、监控规模增长实验。

| 文档 | 用途 |
| --- | --- |
| [项目总纲](docs/项目总纲.md) | 研究问题、演示样例、统一验收、实验方案、报告提纲与提交清单 |
| [五人分工](docs/选题五-五人分工.md) | 五位成员的姓名、职责、Issue、分支、评审人、交接步骤与 10 分钟汇报安排 |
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

## 现在可以接入的模块

在仓库根目录运行以下命令，检查基础树、二维建树和一维公共样例中的基础树用例。

```bash
python -m pytest -q -k "basic or grid"
```

- **B** 在 [grid.py](src/segment_tree/grid.py) 完成 `SegmentTree2D.query`，可直接读取已建好的行列节点。节点编号和手算样例见[接口说明](docs/interface.md)。
- **C、D、E** 可直接用 [BasicSegmentTree](src/segment_tree/basic.py) 进行监控联调、正确性核对和实验试跑。按 `build → add/set → query` 调用，区间从 0 开始并包含两端。正式对比时，各实现须回放相同的操作。

## 当前进度

| 内容 | 负责人 | 状态 |
| --- | --- | --- |
| 仓库骨架、公共接口、联调样例 | A 王宇东 | 已完成 |
| `BasicSegmentTree` | A 王宇东 | 已实现并通过基础树测试 |
| `LazySegmentTree` | B 陈思行 | 待实现 |
| `NaiveTree`（朴素数组）与随机对拍、CI | D 吴宸安 | 待实现 |
| 传感器监控系统 | C 张峻赫 | 待实现 |
| 性能实验脚本 | E 李朋真 | 待实现 |
| 选做 3.1 · 二维线段树 | 王宇东建树、陈思行查询、张峻赫供网格 | 建树与边界检查已完成，矩形查询和正式网格待接入 |
| 选做 3.2 · 树状数组与线段树对比 | 吴宸安实现并核验、李朋真做对比实验 | 与必做同步开发，待实现 |
| 选做 3.3 · 监控规模增长实验 | 张峻赫供数据、李朋真测量、吴宸安复核 | 与必做同步设计，待实测 |

全量测试仍包含 `LazySegmentTree` 和 `NaiveTree` 的公共样例。这两个类当前会抛 `NotImplementedError`，各有两个用例待实现后通过。

## 协作流程

1. 按[五人分工](docs/选题五-五人分工.md)认领 Issue，从最新 `main` 建立对应分支。C、E 可先用基础树联调，再用 D 的数组版核对结果。
2. 提交前查看 `git status`，只加入与任务相关的文件。含学号的名单表、联系方式、密钥和本机临时文件留在本地。
3. 推送分支后按 [PR 模板](.github/pull_request_template.md)填写运行命令和测试结果，邀请对应评审人复核。合并后同步最新 `main`。

提交信息建议用 `feat:`、`fix:`、`test:`、`docs:`、`perf:` 等前缀说明改动类型。
