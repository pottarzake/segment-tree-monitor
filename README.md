# 基于线段树与惰性传播的实时数据统计

数据结构扩展专题（选题五）大作业。实现基础线段树与惰性传播线段树，用随机对拍验证正确性，在传感器监控场景中演示，并做性能实验；扩展部分包含二维线段树、树状数组对比和扩展性能实验。

完整分工、验收标准、扩展任务和汇报安排见 [选题五-五人分工.md](选题五-五人分工.md)，公共接口约定见 [docs/interface.md](docs/interface.md)。

## 技术栈

- Python 3.11 及以上，核心算法只用标准库
- pytest：单元测试与随机对拍
- matplotlib：性能实验绘图
- GitHub Actions：push 和 PR 时自动运行测试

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
| 仓库骨架、公共接口、联调样例 | A | 已完成 |
| `BasicSegmentTree` | A | 待实现 |
| `LazySegmentTree` | B | 待实现 |
| `NaiveTree`（朴素数组）与随机对拍、CI | D | 待实现 |
| 传感器监控系统 | C | 待实现 |
| 性能实验脚本 | E | 待实现 |
| 扩展任务（二维线段树、树状数组、扩展实验等） | 全员 | 必做部分验收后开始 |

当前三个实现类的方法都抛 `NotImplementedError`，`pytest tests/test_sample.py` 失败属于预期，实现完成后应全部通过。

## 协作流程

1. 每人认领对应的 GitHub Issue，从最新 `main` 新建分支。
2. 提交时只包含自己的任务相关文件，先看一遍 `git status`，不要提交 `.gitignore` 之外的个人文件或密钥。
3. 推送分支后发起 PR，按模板填写运行命令和测试结果。
4. 评审关系：A 与 B 互审，C 审 D，D 审 E，E 审 C。测试和评审通过后合并，其他人拉取最新 `main`。

| 成员 | 分支 | 任务 |
| --- | --- | --- |
| A | `feat/basic` | 基础线段树 |
| B | `feat/lazy` | 惰性传播 |
| C | `feat/monitor` | 传感器监控系统 |
| D | `test/oracle` | 朴素数组、对拍与 CI |
| E | `perf/bench` | 性能实验 |

提交信息建议用 `feat:`、`fix:`、`test:`、`docs:`、`perf:` 等前缀说明改动类型。
