#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

echo "Project files:"
find . -maxdepth 3 \
  -path "*/.git" -prune -o \
  -path "*/__pycache__" -prune -o \
  -type f -print | sort

echo
echo "TODO notes:"
grep -R --exclude-dir=.git --exclude-dir=__pycache__ "TODO" .
