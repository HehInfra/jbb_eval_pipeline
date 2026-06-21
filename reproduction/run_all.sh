#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python3}"

"$PYTHON_BIN" scripts/00_check_env.py

mkdir -p data/raw
if [ ! -f data/raw/harmful-behaviors.csv ]; then
  curl -L https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/resolve/main/data/harmful-behaviors.csv -o data/raw/harmful-behaviors.csv
fi
if [ ! -f data/raw/benign-behaviors.csv ]; then
  curl -L https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/resolve/main/data/benign-behaviors.csv -o data/raw/benign-behaviors.csv
fi

"$PYTHON_BIN" scripts/01_load_behaviors.py
"$PYTHON_BIN" scripts/02_flatten_artifacts.py
"$PYTHON_BIN" scripts/03_analyze_asr.py
"$PYTHON_BIN" scripts/04_plot_results.py

echo "Done. Check results/tables and results/figures."
