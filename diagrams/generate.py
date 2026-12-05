#!/usr/bin/env python3
"""Parse the ZMK keymap and draw 36-key Corne layer diagrams. Does not edit the keymap."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml
from cairosvg import svg2png

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KEYMAP = ROOT / "config" / "corne_choc_pro_5col.keymap"
CONFIG = HERE / "keymap-drawer.yaml"
PARSED = HERE / "parsed-40.yaml"
DRAWN = HERE / "corne-36.yaml"
# Firmware positions 5, 6, 17, 18 are unused inner keys on the 40-key transform.
DROP = {5, 6, 17, 18}

LAYER_TITLES = {
    "COLEMAK-DH": "COLEMAK-DH (base)",
    "NAV": "NAV (hold Space)",
    "SYM": "SYM (hold Enter)",
    "NUM": "NUM (hold Tab)",
}
SKIP_LAYERS = {"EXTRA 1", "EXTRA 2"}

COMBO_LABELS = {
    (0, 1): "Tab",
    (7, 8): "−",
    (10, 11): "’",
    (9, 10): "under",
    (24, 25): "⌃A",
    (4, 7): "Caps Word",
    (24, 25, 26, 27): "Boot",
    (29, 30, 31, 32): "BT clr",
}



def remap_pos(p: int) -> int:
    if p in DROP:
        raise ValueError(f"combo on unused inner key {p}")
    if p <= 4:
        return p
    if 7 <= p <= 11:
        return p - 2
    if 12 <= p <= 16:
        return p - 2
    if 19 <= p <= 23:
        return p - 4
    if 24 <= p <= 39:
        return p - 4
    raise ValueError(f"unexpected key position {p}")


def flatten(keys: list) -> list:
    out: list = []
    for item in keys:
        if isinstance(item, list):
            out.extend(flatten(item))
        else:
            out.append(item)
    return out



def clarify_underscore(key):
    """A lone '_' is vertically centered and looks like minus. Spell it out in the diagram only."""
    if key == "_":
        return "under"
    if isinstance(key, dict) and key.get("t") == "_":
        key = dict(key)
        key["t"] = "under"
        return key
    return key


def rows_36(keys: list) -> list[list]:
    assert len(keys) == 36, len(keys)
    return [keys[0:10], keys[10:20], keys[20:30], keys[30:36]]


def keymap_bin() -> str:
    venv = ROOT / ".venv" / "bin" / "keymap"
    if venv.exists():
        return str(venv)
    return "keymap"


def main() -> int:
    keymap_cmd = keymap_bin()
    subprocess.run(
        [keymap_cmd, "-c", str(CONFIG), "parse", "-z", str(KEYMAP), "-o", str(PARSED)],
        check=True,
    )
    data = yaml.safe_load(PARSED.read_text())

    new_layers = {}
    for name, keys in data["layers"].items():
        if name in SKIP_LAYERS:
            continue
        flat = flatten(keys)
        if len(flat) != 40:
            raise SystemExit(f"{name} has {len(flat)} keys, expected 40")
        kept = [k for i, k in enumerate(flat) if i not in DROP]
        title = LAYER_TITLES[name]
        kept = [clarify_underscore(k) for k in kept]
        new_layers[title] = rows_36(kept)

    combos = []
    for combo in data.get("combos", []):
        old = tuple(combo["p"])
        combo = dict(combo)
        combo["p"] = [remap_pos(p) for p in combo["p"]]
        combo["k"] = COMBO_LABELS.get(old, combo.get("k"))
        # Draw combos on the base layer only, as requested.
        combo["l"] = [LAYER_TITLES["COLEMAK-DH"]]
        combos.append(combo)

    out = {
        "layout": {
            "qmk_keyboard": "corne_rotated",
            "layout_name": "LAYOUT_split_3x5_3",
        },
        "layers": new_layers,
        "combos": combos,
    }
    DRAWN.write_text(yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")

    layer_names = list(new_layers)
    base_title = LAYER_TITLES["COLEMAK-DH"]
    # Four-key combos are drawn in their own box, which keymap-drawer repeats on every layer.
    # So draw combos on the base layer's diagram only, and stack the per-layer PNGs for the
    # combined image.
    nocombo = HERE / "corne-36-nocombos.yaml"
    nocombo.write_text(
        yaml.safe_dump({**out, "combos": []}, sort_keys=False, allow_unicode=True, width=120),
        encoding="utf-8",
    )

    def draw(path: Path, layer: str) -> None:
        src = DRAWN if layer == base_title else nocombo
        subprocess.run(
            [keymap_cmd, "-c", str(CONFIG), "draw", "-s", layer, "-o", str(path), str(src)],
            check=True,
        )

    slug = {
        "COLEMAK-DH (base)": "01-colemak-dh",
        "NAV (hold Space)": "02-nav",
        "SYM (hold Enter)": "03-sym",
        "NUM (hold Tab)": "04-num",
    }
    pngs = []
    for title in layer_names:
        svg = HERE / f"{slug[title]}.svg"
        draw(svg, title)
        png = svg.with_suffix(".png")
        svg2png(url=str(svg), write_to=str(png), background_color="white", output_width=2400, dpi=192)
        print(f"wrote {png}")
        pngs.append(png)

    from PIL import Image

    ims = [Image.open(p).convert("RGB") for p in pngs]
    W = max(im.width for im in ims)
    H = sum(im.height for im in ims)
    sheet = Image.new("RGB", (W, H), "white")
    y = 0
    for im in ims:
        sheet.paste(im, (0, y))
        y += im.height
    sheet.save(HERE / "all-layers.png")
    print(f"wrote {HERE / 'all-layers.png'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
