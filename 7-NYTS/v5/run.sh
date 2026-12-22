#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p logs results figures
python code/prepare.py > logs/archives.log
python code/analyze.py > logs/analysis.log
python code/checks.py > logs/checks.log
python code/verify_core.py > logs/core_checks.txt
python code/gradient.py > logs/gradient_checks.txt
python code/figures.py
python code/verify_release.py > logs/release_checks.txt
