#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

echo "=========================================="
echo "   PyMaster AI - Desktop Launcher"
echo "=========================================="

PY_CMD=""
if command -v python3 >/dev/null 2>&1; then
    PY_CMD="python3"
elif command -v python >/dev/null 2>&1; then
    PY_CMD="python"
else
    echo "[ERROR] Python 3 is not installed. Please install Python 3.10+."
    exit 1
fi

if [ ! -d ".venv" ]; then
    echo "[Setup] Creating virtual environment (.venv)..."
    "$PY_CMD" -m venv .venv
    echo "[Setup] Installing required packages..."
    .venv/bin/python -m pip install --upgrade pip
    .venv/bin/python -m pip install -r requirements.txt
fi

echo "[Launch] Starting PyMaster AI GUI..."
.venv/bin/python main.py
