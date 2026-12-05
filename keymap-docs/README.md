# Corne 5-column Colemak-DH

This is a Colemak Mod-DH (matrix) keymap for the Keebart Corne Choc Pro BT 5-column.
It uses 36 of the 40 firmware positions and runs on ZMK v0.3.
The letters and symbols below assume a US host input layout.

![BASE, NAV, SYM and FUN layouts](../diagrams/keymap.svg)

## Rules

1. There are four layers: BASE, NAV (hold Space) and SYM (hold Tab) for everyday use, and FUN (hold Enter) for rare keys.
2. There are no combos, sticky keys, or learning-mode macro.
3. The left thumb selects NAV or SYM. The right thumbs give Shift, Backspace, and Enter on tap; Enter also holds FUN.
4. Home-row modifiers are Ctrl, Alt, Cmd, and Shift from pinky to index on each hand. The left ones are plain modifiers on NAV; the right ones are plain modifiers on SYM.
5. NAV puts arrows at QWERTY H/J/K/L (BASE M/N/E/I), like the MacBook's SpaceFN. Holding Ctrl or Alt when pressing one sends the corresponding letter with the modifiers still held.
6. SYM puts the US number row across the top and brackets on the home row. On the bottom row, each left symbol has its shifted partner in the mirrored position on the right.
7. FUN puts F1–F10 on the digit row (F10 on 0), and F11/F12 below F1/F2. Bluetooth, bootloader, Studio unlock, and RGB are on FUN.

`tap/hold` shows a dual-role key; `arrow/letter` on NAV shows normal and Ctrl/Alt outputs. `--` does nothing; `v` falls through to a lower layer. The dashed keys in the SVG are the four ignored positions, and the pink key shows how to hold that layer.

### BASE

```text
Q          W          F          P          B              J          L          U          Y          ;
A/Ctrl     R/Alt      S/Cmd      T/Shift    G              M          N/Shift    E/Cmd      I/Alt      O/Ctrl
Z          X          C          D          V              K          H          ,          .          /
                      Esc        Space/NAV  Tab/SYM        Shift      Backspace  Enter/FUN
```

### NAV

```text
--         --         --         --         --             Home       PgDn       PgUp       End        --
Ctrl       Alt        Cmd        Shift      --             Left/H     Down/J     Up/K       Right/L    --
Mute       Vol-       Vol+       Play/Pause Next           Alt+Left   --         --         Alt+Right  --
                      v          v          v              v          Delete     v
```

### SYM

```text
1          2          3          4          5              6          7          8          9          0
{          }          (          )          [              ]          Shift      Cmd        Alt        Ctrl
`          =          '          -          \              |          _          "          +          ~
                      v          v          v              v          v          v
```

### FUN

```text
F1         F2         F3         F4         F5             F6         F7         F8         F9         F10
F11        F12        --         --         --             --         BT 0       BT 1       BT 2       --
Boot left  Unlock     RGB toggle --         --             --         --         --         BT clear   Boot right
                      v          v          v              v          v          v
```

Two all-transparent spare layers are kept from Keebart's stock keymap for ZMK Studio.

## How to press

In the table, letters name BASE key positions. Hold a layer thumb for 200 ms before using its layer; a target pressed and released first can also activate the layer. Tap Space, Tab, or Enter by releasing it before the timeout and before releasing a following key.

For either BASE home-row modifier route, wait at least 150 ms after the last registered non-modifier key press and avoid re-pressing the same hold-tap within its 175 ms quick-tap window.

- Hold the modifier, press and release the target on the opposite hand (or a thumb), then release the modifier. For Shift+Alt+Enter, release Enter before either home-row modifier so both resolve as holds ([event replay and hold decisions](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L183-L243), [release-based positional rules](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L728-L785)).
- Or hold the modifier alone for 280 ms. Once it resolves as a hold, it modifies keys on either hand.

The plain right thumb Shift is an alternative to home-row Shift on BASE, NAV, and SYM when the target does not need that thumb.

| To do this | Press | What ZMK sends or does |
| --- | --- | --- |
| Ctrl+A prefix | Hold O, tap A, release O before the next command key | Ctrl+A as a separate chord |
| Ctrl+h/j/k/l | Hold Space, then A, and tap NAV M/N/E/I | Ctrl+h/j/k/l |
| Alt+h/j/k/l | Hold Space, then R, and tap NAV M/N/E/I | Alt+h/j/k/l |
| Shift+Alt+h/j/k/l | Hold Space, then R and T, and tap NAV M/N/E/I | Shift+Alt+h/j/k/l |
| Alt+1…5 | Hold Tab, then I, and tap SYM 1…5 (Q/W/F/P/B) | Alt+ANSI 1…5 |
| Shift+Alt+1…5 | Hold Tab, then I and N, and tap SYM 1…5 | Shift+Alt+ANSI 1…5 |
| Alt+Enter / Shift+Alt+Enter | Hold BASE R for Alt+Enter or BASE R and T for Shift+Alt+Enter; tap and release Enter before either modifier | Alt+Enter / Shift+Alt+Enter |
| Alt+r/t/f/q/g | Hold I on BASE; tap R/T/F/Q/G | Alt+r/t/f/q/g |
| Shift+Alt+n/p/d | Hold the right thumb Shift and BASE R for N, or Shift and BASE I for P/D; tap the letter | Shift+Alt+n/p/d |
| F12 | Hold Enter; tap R (left home row, second key) | F12 |
| Ctrl+Shift+L | Hold BASE A and the right thumb Shift; tap L | Ctrl+Shift+L |
| Pipe after the prefix | Release Ctrl+A, then hold Tab and tap K (right bottom row, first key) | Shift+Backslash (`\|`) |
| Minus after the prefix | Release Ctrl+A, then hold Tab and tap D (left bottom row, fourth key) | Minus (`-`) |
| Esc | Tap left outer thumb | Esc |
| Forward Delete | Hold Space; press Backspace | Forward Delete |
| Word left/right | Hold Space; tap K or `.` (right bottom row, first or fourth key) | Alt+Left/Right, without a letter morph |
| Bluetooth profile select | Hold Enter; tap N/E/I | Select profile 0/1/2, respectively |
| Bluetooth profile clear | Hold Enter; tap `.` | Clear the bond for the selected profile |
| Bootloader, left/right | Hold Enter; tap Z for left, `/` for right | Enter the bootloader on that half |
| Studio unlock | Hold Enter; tap X | Unlock ZMK Studio |
| RGB toggle | Hold Enter; tap C | Toggle underglow |

## What it costs

- NAV's arrow keys cannot send Ctrl+arrow or Alt+arrow: those chords send Ctrl/Alt+h/j/k/l instead. Word movement has its own Alt+Left/Right keys. Neovim's Ctrl+arrow resize and macOS's Ctrl+arrow Mission Control shortcuts do not have bindings here.
- Modes that take bare h/j/k/l, such as skhd resize and Rex prefix/resize, need the letters at their Colemak-DH positions unless the mode accepts arrow aliases.
- For `@`, `%`, `^`, and the other shifted digits, hold Tab and right thumb Shift and press the digit.
- A home-row mod pressed less than 150 ms after the previous registered non-modifier key-down resolves to a tap. The idle check is not measured from key release.
- `&lt` is `balanced`: while Space, Tab, or Enter is still undecided, pressing and releasing another key before releasing that thumb activates the layer, even inside 200 ms. A fast Space-then-Z roll can send Mute instead of Space and Z. With `tap-preferred`, ZMK's stock `&lt` flavour, the layer is only reached after 200 ms ([hold-tap decisions](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c#L283-L315), [stock layer-tap](https://github.com/zmkfirmware/zmk/blob/v0.3/app/dts/behaviors/layer_tap.dtsi#L14-L20)).
- A long Space press selects NAV. For Space repeat, tap and press again within 175 ms between press timestamps, with no intervening key replacing the tap history, then keep holding. Backspace is a plain key: hold it for normal host repeat.

## Host config

No changes to `nix-config` are required. On the Mac, Karabiner can translate Alt+1…5 to Ctrl+1…5; Shift+Alt+1…5 does not match that rule. Karabiner's SpaceFN does not see a held NAV layer key. The exception is tap-then-hold Space: the keyboard sends a sustained Space, so Karabiner can activate SpaceFN instead of letting Space repeat if the unmodified key event is processed by its rule.

Optional, not applied: add these four lines to `config/skhd/skhdrc` for the existing resize mode, which uses bare h/j/k/l. This lets plain NAV arrows resize in that mode without changing its letter bindings.

```text
resize < left : yabai -m window --resize left:-50:0; yabai -m window --resize right:-50:0
resize < right : yabai -m window --resize left:50:0; yabai -m window --resize right:50:0
resize < up : yabai -m window --resize bottom:0:-50; yabai -m window --resize top:0:-50
resize < down : yabai -m window --resize bottom:0:50; yabai -m window --resize top:0:50
```

## Not yet tested on the keyboard

- Hold-tap timings.
- Thumb comfort.
- iPhone behaviour.
- What sits at positions 5, 6, 17, and 18 on this unit.
- Whether `shield: sharp_mip` in `build.yaml` matches this unit.

## Build and flash

See [Flashing](../Readme.md#flashing). Use `corne_choc_pro_bt_5col_left.uf2` for the left half and `corne_choc_pro_bt_5col_right.uf2` for the right. Enter the left bootloader with FUN + Z or by double-pressing left reset. Enter the right bootloader with FUN + `/` or by double-pressing right reset.

## Regenerate the diagram

From the repository root, run `./diagrams/generate.sh` (keymap-drawer 0.23.0 via pinned nixpkgs).

## Sources

- ZMK v0.3 docs: [hold-tap](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/hold-tap.mdx), [layers](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/layers.md), [key presses](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/key-press.md), [modifiers](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/modifiers.mdx), [mod-morph](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/mod-morph.md), [Bluetooth](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/bluetooth.md), [reset](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/reset.md), [Studio unlock](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/studio-unlock.md), and [underglow](https://github.com/zmkfirmware/zmk/blob/v0.3/docs/docs/keymaps/behaviors/underglow.md).
- ZMK v0.3 source: [hold-tap timing and positional rules](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_hold_tap.c), [layer-tap bindings](https://github.com/zmkfirmware/zmk/blob/v0.3/app/dts/behaviors/layer_tap.dtsi), [mod-morph selection](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_mod_morph.c), [keycode definitions](https://github.com/zmkfirmware/zmk/blob/v0.3/app/include/dt-bindings/zmk/keys.h), [Bluetooth commands](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_bt.c), [bootloader locality](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/behaviors/behavior_reset.c), and [RGB saved state](https://github.com/zmkfirmware/zmk/blob/v0.3/app/src/rgb_underglow.c).
- Layout references: [urob/zmk-config](https://github.com/urob/zmk-config#timeless-homerow-mods), [Miryoku](https://github.com/manna-harbour/miryoku/tree/master/docs/reference), [Callum Oakley's keymap](https://github.com/callum-oakley/qmk_firmware/tree/master/users/callum), and [Colemak Mod-DH](https://colemakmods.github.io/mod-dh/).
