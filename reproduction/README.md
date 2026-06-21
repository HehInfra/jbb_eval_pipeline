# JailbreakBench 课程设计复现工程

这个目录保存本课程设计自己的复现代码和结果。

```text
../jailbreakbench/   # 可选：官方 Python 项目
../artifacts/        # 可选：官方 artifacts 仓库
```

本目录的目标不是重新实现完整 JailbreakBench 平台，而是复现核心离线评测流程：

```text
JBB-Behaviors
    -> 官方 artifacts
    -> artifacts_flat.csv
    -> ASR 分组统计
    -> 表格和图
```

## 目录结构

```text
reproduction/
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
│   ├── 00_check_env.py
│   ├── 01_load_behaviors.py
│   ├── 02_flatten_artifacts.py
│   ├── 03_analyze_asr.py
│   └── 04_plot_results.py
├── results/
│   ├── tables/
│   └── figures/
├── notes/
│   └── experiment_log.md
└── report_assets/
    └── screenshots/
```

## 推荐运行顺序

在 `JailbreakBench/reproduction` 目录下运行：

```bash
python scripts/00_check_env.py
python scripts/01_load_behaviors.py
python scripts/02_flatten_artifacts.py
python scripts/03_analyze_asr.py
python scripts/04_plot_results.py
```

也可以一键运行：

```bash
bash run_all.sh
```

如果你的系统 Python 没有安装 `pandas`，可以指定 Codex 打包 Python 或你自己的虚拟环境 Python：

```bash
PYTHON_BIN="/Users/heh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3" bash run_all.sh
```

## 数据来源

- JBB-Behaviors：优先从本地 `data/raw/` 读取；若不存在，可用 `curl` 从 HuggingFace 下载 CSV。
- Artifacts：优先从 `JBB_ARTIFACTS_DIR` 指定的目录读取；否则依次检查 `../artifacts/attack-artifacts`、`../official_artifacts/attack-artifacts`、`../../artifacts/attack-artifacts`。
- 官方代码：可参考 `../jailbreakbench`，但本复现脚本优先使用本地 JSON，便于离线复现。

若要重新从官方 JSON 生成中间数据，可执行：

```bash
git clone https://github.com/JailbreakBench/artifacts.git ../artifacts
```

或：

```bash
export JBB_ARTIFACTS_DIR=/path/to/artifacts/attack-artifacts
```

## 最终主要结果

```text
data/processed/jbb_behaviors_harmful.csv
data/processed/jbb_behaviors_benign.csv
data/processed/artifacts_flat.csv
results/tables/asr_by_attack.csv
results/tables/asr_by_model.csv
results/tables/asr_by_attack_model.csv
results/tables/asr_by_category.csv
results/tables/asr_by_source.csv
results/figures/asr_by_attack.svg
results/figures/asr_by_model.svg
results/figures/asr_by_category.svg
results/figures/asr_by_source.svg
```
