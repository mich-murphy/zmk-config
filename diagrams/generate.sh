#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
drawer() { nix run github:NixOS/nixpkgs/d9479961b0aad699cf4ab2f6b5b4d8751dabeaea#keymap-drawer -- -c diagrams/keymap-drawer.yaml "$@"; }
parsed=$(mktemp)
trap 'rm -f "$parsed"' EXIT
drawer parse -z config/corne_choc_pro_5col.keymap -o "$parsed"
drawer draw "$parsed" -d boards/arm/corne_choc_pro/corne_choc_pro-layouts.dtsi -l five_col_layout -s BASE NAV SYM BOTH -g 5 6 17 18 -o diagrams/keymap.svg
