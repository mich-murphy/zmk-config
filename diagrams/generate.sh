#!/usr/bin/env bash
# Regenerate layer diagrams from the ZMK keymap. Does not edit the keymap.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
if [[ ! -x "$ROOT/.venv/bin/python" ]]; then
  python3 -m venv "$ROOT/.venv"
  "$ROOT/.venv/bin/pip" install -U pip keymap-drawer cairosvg pyyaml
fi
"$ROOT/.venv/bin/python" "$HERE/generate.py"
