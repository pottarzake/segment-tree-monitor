# 基于线段树与惰性传播的实时数据统计

数据结构扩展专题 · 第 05 组 · 选题五。以传感器批量校准为例，验证基础线段树与惰性传播线段树的统计结果，比较不同数据规模、更新范围和读写比例下的效率。组内扩展包括二维线段树、树状数组对比和扩展性能实验。

| 文档 | 用途 |
| --- | --- |
| [项目总纲](docs/项目总纲.md) | 研究问题、演示样例、阶段验收、实验方案、报告提纲与提交清单 |
| [五人分工](选题五-五人分工.md) | 五位成员的姓名、职责、Issue、分支、评审人、交接步骤与 10 分钟汇报安排 |
| [公共接口](docs/interface.md) | 方法语义、区间边界、异常类型和联调样例 |
| [课程原文](数据结构扩展专题2026-详细要求09.pdf) | 第 1 页为通用要求，第 7–8 页为选题五要求 |

## 技术栈

- Python 3.11 及以上，核心算法只用标准库
- pytest：单元测试与随机对拍
- matplotlib：性能实验绘图
- GitHub Actions（待配置），计划在 push 和 PR 时自动运行测试

## 目录结构

```text
.
├── src/
│   ├── segment_tree/        # 线段树与参考实现
│   │   ├── api.py           # 公共抽象接口 StatTree
│   │   ├── basic.py         # A · 基础线段树 BasicSegmentTree
│   │   ├── lazy.py          # B · 惰性传播线段树 LazySegmentTree
│   │   └── oracle.py        # D · 朴素数组 NaiveTree
│   └── monitor.py           # C · 传感器监控系统（由 C 创建）
├── tests/                   # pytest 测试
│   └── test_sample.py       # 公共联调样例
├── scripts/                 # 数据生成、对拍、性能实验脚本
├── results/                 # 实验原始数据（CSV）与图表（PNG）
├── docs/                    # 接口说明与报告材料
│   ├── 项目总纲.md
│   └── interface.md
├── requirements-dev.txt
└── pyproject.toml           # pytest 配置（pythonpath = src）
```

## 环境准备

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Git Bash / macOS / Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
```

## 运行测试

在仓库根目录执行：

```bash
pytest
```

只跑联调样例：

```bash
pytest tests/test_sample.py
```

## 当前进度

| 内容 | 负责人 | 状态 |
| --- | --- | --- |
| 仓库骨架、公共接口、联调样例 | A 王宇东 | 已完成 |
| `BasicSegmentTree` | A 王宇东 | 待实现 |
| `LazySegmentTree` | B 陈思行 | 待实现 |
| `NaiveTree`（朴素数组）与随机对拍、CI | D 吴宸安 | 待实现 |
| 传感器监控系统 | C 张峻赫 | 待实现 |
| 性能实验脚本 | E 李朋真 | 待实现 |
| 扩展任务（二维线段树、树状数组、扩展实验等） | 全员 | 必做部分验收后开始 |

当前三个实现类的方法都抛 `NotImplementedError`，`pytest tests/test_sample.py` 失败属于预期，实现完成后应全部通过。

## 协作流程

1. 按[五人分工](选题五-五人分工.md)认领 Issue，从最新 `main` 建立对应分支。D 优先提供数组版，供 C、E 联调。
2. 提交前查看 `git status`，只加入与任务相关的文件。含学号的名单表、联系方式、密钥和本机临时文件留在本地。
3. 推送分支后按 [PR 模板](.github/pull_request_template.md)填写运行命令和测试结果，邀请对应评审人复核。合并后同步最新 `main`。

提交信息建议用 `feat:`、`fix:`、`test:`、`docs:`、`perf:` 等前缀说明改动类型。
