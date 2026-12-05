# Layer diagrams

Generated from `../config/corne_choc_pro_5col.keymap` with
[keymap-drawer](https://github.com/caksoylar/keymap-drawer) 0.23. The ZMK keymap
is not modified.

- `01-colemak-dh.png`, `02-nav.png`, `03-sym.png`, `04-num.png` — one layer each (also `.svg`)
- `all-layers.png` — the four layers stacked, white background (the empty EXTRA layers are left out)
- `corne-36.yaml` — 36-key drawable keymap (inner `&none` positions 5, 6, 17, 18 removed)
- `parsed-40.yaml` — raw parse of the 40-position firmware keymap
- `keymap-drawer.yaml` — parse/draw style config
- `generate.sh` / `generate.py` — regenerate everything

```sh
./generate.sh
```

Uses a 36-key Corne physical layout (`corne_rotated` / `LAYOUT_split_3x5_3`).
Combos (including the Z+X+C+V bootloader and K+H+,+. BT-clear chords) are drawn on the base layer only. Underscore is labelled `under` in the
diagrams so it is not mistaken for minus (a lone `_` is vertically centred).
