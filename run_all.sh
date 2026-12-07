#!/usr/bin/env bash
# Runs the whole analysis in order. Run from anywhere in Git Bash, with the
# packages in requirements.txt installed and Rscript on the PATH.
# Reads data/raw/drug_consumption.data and rewrites data/processed, results,
# tableau and docs/images.
set -euo pipefail
cd "$(dirname "$0")"

python scripts/01_decode.py
python scripts/02_analysis.py
Rscript scripts/03_models.R
python scripts/04_charts.py
