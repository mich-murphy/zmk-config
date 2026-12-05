# Corne 5-column Colemak-DH

This is a Colemak Mod-DH (matrix) keymap for the Keebart Corne Choc Pro BT 5-column.
It uses 36 of the 40 firmware positions and targets ZMK v0.3.
The letters and symbols below assume a US host input layout.

![BASE, NAV, SYM and BOTH layouts](../diagrams/keymap.svg)

## Rules

1. Hold Space for NAV, Enter for SYM, and both for BOTH.
2. There are no combos, sticky keys, modifier morphs, macros, or F-keys.
3. The big thumb keys are Space (left) and Enter (right). Next to them are Esc/Ctrl and Shift. The outer keys are Tab and Backspace.
4. Home-row modifiers are Ctrl, Alt, Cmd, and Shift from pinky to index on each hand. The left ones are plain modifiers on NAV; the right ones are plain modifiers on SYM.
5. NAV puts Left, Down, Up, and Right at N, E, I, and O, with Home, PgDn, PgUp, and End above them. The top-left row switches macOS desktops 1–5.
6. SYM puts the US digit row across the top and brackets on the home row. Each bottom-left symbol has its shifted partner in the mirrored position on the right.
7. BOTH puts the shifted digits on top and keyboard controls on the bottom. Direction commands always use NAV arrows with host aliases.

`tap/hold` shows a dual-role key. `--` does nothing; `v` falls through to a lower layer. The dashed keys in the SVG are the four ignored positions, and pink marks the thumb keys that select the layer.

### BASE

```text
Q          W          F          P          B              J          L          U          Y          ;
A/Ctrl     R/Alt      S/Cmd      T/Shift    G              M          N/Shift    E/Cmd      I/Alt      O/Ctrl
Z          X          C          D          V              K          H          ,          .          /
                      Tab        Esc/Ctrl   Space/NAV      Enter/SYM  Shift      Backspace
```

### NAV

```text
Alt+1      Alt+2      Alt+3      Alt+4      Alt+5          --         Home       PgDn       PgUp       End
Ctrl       Alt        Cmd        Shift      --             --         Left       Down       Up         Right
Mute       Vol-       Vol+       Play/Pause Next           --         --         --         --         --
                      v          v          v              v          v          Delete
```

### SYM

```text
1          2          3          4          5              6          7          8          9          0
{          }          (          )          [              ]          Shift      Cmd        Alt        Ctrl
`          =          '          -          \              |          _          "          +          ~
                      v          v          v              v          v          v
```

### BOTH

```text
!          @          #          $          %              ^          &          *          (          )
--         --         --         --         --             --         --         --         --         --
Boot left  Unlock     RGB toggle --         --             BT 0       BT 1       BT 2       BT clear   Boot right
                      v          v          v              v          v          v
```

EXTRA 1 and EXTRA 2 are all-transparent spares for ZMK Studio.

## How to press

Letters name BASE positions. Hold the layer thumb or thumbs through their 200 ms terms before tapping a target; keep holding them until the target is released. Press any listed modifiers after selecting the layer. Release a tapped Esc, Space, or Enter before its 200 ms term. For prefix commands, finish and release the Ctrl+A chord before pressing the next chord.

Only rows marked **HRM** depend on home-row-mod timing. For those rows, start from idle (at least 150 ms since the previous registered non-modifier key-down; do not re-press the same home-row mod within 175 ms). Hold the named mod(s) alone for 280 ms from the last mod press, or press and release the opposite-hand or thumb target before releasing any mod. Release the target first in either case.

| To do this | Press | What ZMK sends or does |
| --- | --- | --- |
| Ctrl+A prefix | Hold thumb Ctrl, tap A, release thumb Ctrl | Ctrl+A |
| Pane focus | NAV + A + N/E/I/O | Ctrl+Left/Down/Up/Right |
| yabai focus | NAV + R + N/E/I/O | Alt+Left/Down/Up/Right |
| yabai swap | NAV + R and T + N/E/I/O | Shift+Alt+Left/Down/Up/Right |
| Desktop 1–5 | NAV + Q/W/F/P/B | Alt+1–5; Karabiner maps to Ctrl+1–5 |
| Move window to desktop 1–5 | NAV + thumb Shift + Q/W/F/P/B | Shift+Alt+1–5 |
| Alt+Enter | **HRM:** Hold R, tap Enter | Alt+Enter |
| Shift+Alt+Enter | **HRM:** Hold R and T, tap Enter | Shift+Alt+Enter |
| Shift+Enter | **HRM:** Hold T, tap Enter | Shift+Enter |
| Alt+r/t/f/q/g | **HRM:** Hold I, tap R/T/F/Q/G | Alt+r/t/f/q/g |
| Shift+Alt+n/p/d | **HRM:** Hold thumb Shift and R for N, or thumb Shift and I for P/D; tap the letter | Shift+Alt+n/p/d |
| Ctrl+Shift+L | Hold thumb Ctrl and thumb Shift, tap L | Ctrl+Shift+L |
| Pipe after the prefix | SYM + K | Shift+Backslash (`\|`) |
| Minus after the prefix | SYM + D | Minus (`-`) |
| Parentheses after the prefix | SYM + S/T | Shift+9/0 (`(` / `)`) |
| Shift+digit after the prefix | BOTH + Q/W/F/P/B/J/L/U/Y/`;` | Shift+1/2/3/4/5/6/7/8/9/0 |
| `! @ # $ % ^ & *` | BOTH + Q/W/F/P/B/J/L/U | Shift+1/2/3/4/5/6/7/8 |
| Esc | Tap thumb Esc/Ctrl with no other press during the tap | Esc |
| Tab and Shift+Tab | Tap Tab; hold thumb Shift for Shift+Tab | Tab or Shift+Tab |
| Forward Delete | NAV + Backspace | Forward Delete |
| Home/End/PgUp/PgDn | NAV + L/`;`/Y/U | Home/End/PgUp/PgDn |
| Media | NAV + Z/X/C/D/V | Mute/Volume Down/Volume Up/Play-Pause/Next |
| Bluetooth profile select | BOTH + K/H/`,` | Select profile 0/1/2 |
| Bluetooth profile clear | BOTH + `.` | Clear the bond for the selected profile |
| Bootloader, left/right | BOTH + Z (left) or `/` (right) | Enter the bootloader on that half |
| Studio unlock | BOTH + X | Unlock ZMK Studio |
| RGB toggle | BOTH + C | Toggle RGB underglow |

## What it costs

- Stock [`&lt`](https://github.com/zmkfirmware/zmk/blob/v0.3/app/dts/behaviors/layer_tap.dtsi#L14-L20) is tap-preferred: another key does not settle the decision. A key pressed and released before 200 ms is buffered. If the thumb stays down, the timer selects the layer before replay; if the thumb comes up before its term, ZMK sends Space or Enter and replays the key on the lower layer. Holding Space or Enter selects a layer rather than sending a key-down that can auto-repeat. See [decisions](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L302-L315), [binding and replay order](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L461-L492), and [when replay runs](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L565-L574).
- If you press Space and Enter in either order, then tap a third key inside 200 ms, it is sent on BOTH if both thumbs stay down through their terms. ZMK has [one undecided hold-tap at a time](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L94-L102). The first thumb buffers the second thumb's press and the third key's events. After the first layer activates, replay starts the second hold-tap with the [remaining time from its original press](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L606-L638). The second thumb [captures the third key again](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L727-L785) during [replay](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L183-L243). Its timer activates the other layer before the final replay.
- [Momentary layers](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_momentary_layer.c#L39-L49) turn off when their thumb is released. The [conditional-layer listener](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/conditional_layer.c#L90-L122) activates BOTH as soon as both NAV and SYM are active, and deactivates it when either goes inactive. The keymap [looks up the highest active layer first](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/keymap.c#L707-L735).
- Stock [`&mt`](https://github.com/zmkfirmware/zmk/blob/v0.3/app/dts/behaviors/mod_tap.dtsi#L14-L20) is hold-preferred with a 200 ms term. [Another key-down](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L338-L355) resolves Esc/Ctrl to Ctrl before the other key is handled. Rolling from Esc into another key before releasing Esc/Ctrl can therefore send Ctrl+key instead, as with the laptop's Caps Lock rule.
- A home-row mod pressed less than 150 ms after the last registered non-modifier key-down resolves to a tap; a repeat of the same hold-tap within 175 ms can also force a tap. Otherwise, release an opposite-hand key or a thumb key while the mod is down to trigger a hold early, or wait 280 ms with no intervening key release. An early same-hand finger release instead forces a tap. See [idle and repeated taps](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L121-L150), [key-down tracking](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L788-L794), [balanced decisions](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L283-L300), and [positional rules](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L495-L526) [(release tracking)](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L737-L745).
- There are no F-keys. `! @ # $ % ^ & *` need both big thumb keys and a finger key. Thumb Shift shares a thumb with Enter, so use home-row T for Shift+Enter.
- On the Mac, skhd takes Option+arrow and Shift+Option+arrow (word and paragraph movement and selection), and the macOS Ctrl+arrow Mission Control shortcuts are off, on both keyboards.

## Host config

This keymap relies on the arrow equivalents of h/j/k/l for skhd focus, swap, and resize mode; Herdr pane focus; and Rex. It also relies on macOS Ctrl+arrow Mission Control shortcuts being off. See [mich-murphy/nix-config#196](https://github.com/mich-murphy/nix-config/pull/196).

Karabiner needs no change. Its `config/karabiner/karabiner.json` SpaceFN rule looks for a Space key-down held for 150 ms. An ordinary tap of that thumb sends a brief Space down/up on release; a hold sends no Space at all ([tap release path](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L643-L660)). The desktop rule requires Option with no extra modifiers, so it maps Alt+1–5 to Ctrl+1–5 and leaves Shift+Alt+1–5 alone for skhd.

## Not yet tested on the keyboard

- Hold-tap timings.
- Thumb comfort.
- iPhone behaviour.
- What sits at positions 5, 6, 17, and 18 on this unit.
- Whether `shield: sharp_mip` in `build.yaml` matches this unit.

## Build and flash

See [Flashing](../Readme.md#flashing). Use `corne_choc_pro_bt_5col_left.uf2` for the left half and `corne_choc_pro_bt_5col_right.uf2` for the right. To enter the bootloader, hold Space and Enter, then tap Z for the left half or `/` for the right, or double-press reset on that half.

## Regenerate the diagram

From the repository root, run `./diagrams/generate.sh` (keymap-drawer 0.23.0 via pinned nixpkgs).

## Sources

- ZMK v0.3 docs: [hold-tap and mod-tap](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/hold-tap.mdx), [layers](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/layers.md), [conditional layers](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/conditional-layers.md), [key presses](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/key-press.md), [modifiers](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/modifiers.mdx), [Bluetooth](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/bluetooth.md), [reset](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/reset.md), [Studio unlock](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/studio-unlock.md), and [underglow](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/underglow.md).
- ZMK v0.3 source: the hold-tap and layer files linked above, [keycodes](https://github.com/zmkfirmware/zmk/blob/v0.3/app/include/dt-bindings/zmk/keys.h), [Bluetooth commands](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_bt.c), [bootloader locality](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_reset.c), [Studio unlock](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_studio_unlock.c), and [RGB commands](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_rgb_underglow.c).
- Layout references: [urob/zmk-config](https://github.com/urob/zmk-config#timeless-homerow-mods), [caksoylar/zmk-config](https://github.com/caksoylar/zmk-config), [Miryoku](https://github.com/manna-harbour/miryoku/tree/master/docs/reference), [Callum Oakley's keymap](https://github.com/callum-oakley/qmk_firmware/tree/master/users/callum), and [Colemak Mod-DH](https://colemakmods.github.io/mod-dh/).
