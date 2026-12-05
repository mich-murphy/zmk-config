# Michael's Corne Choc Pro BT (5-col, 36 keys): Colemak-DH starter config

Files
- [`../config/corne_choc_pro_5col.keymap`](../config/corne_choc_pro_5col.keymap): the keymap built for `corne_choc_pro_5col_{left,right}`. The same file is the board default at `boards/arm/corne_choc_pro_5col/corne_choc_pro_5col.keymap`.
- [`../config/corne_choc_pro_5col.conf`](../config/corne_choc_pro_5col.conf): Kconfig settings (RGB off at boot, Globe usage, sleep)
- [`../diagrams/`](../diagrams/): PNG of every layer (`01-colemak-dh.png` to `04-num.png`) and `all-layers.png`, regenerated with `../diagrams/generate.sh` (keymap-drawer)
- [`nix-config-suggestions.md`](nix-config-suggestions.md): optional Karabiner, skhd, herdr, WezTerm and Neovim changes (nothing applied to those repos)

## 1. What his nix-config says the layers must cover
(github.com/mich-murphy/nix-config, read 5 Dec 2026)
- **Terminal multiplexer prefix is Ctrl+A** in herdr, WezTerm and rex. Ctrl+H/J/K/L are Neovim-aware pane navigation. F12 is bound in herdr, and `|` and `-` split panes. Shell is fish, editor is Neovim (config in the separate `mich-murphy/neovim` repo). => The base needs easy Ctrl, Esc, Tab, `|`, `-`, `` ` ``, `~`, `\`, arrows.
- **yabai + skhd**: everything is on **Alt**. Alt+h/j/k/l focus, Shift+Alt+h/j/k/l swap, Alt+r enters resize mode (h/j/k/l resize, o rotate, e balance), Alt+Return Ghostty, Alt+t float, Alt+f fullscreen, Alt+q close, Alt+g gaps, Shift+Alt+n/p move to next/previous display, Shift+Alt+1..5 move window to desktop.
- **Karabiner**: Caps => Ctrl (tap = Esc); **SpaceFN** (hold Space >150 ms, then h/j/k/l = arrows, Backspace = Delete); **Alt+1..5 => Ctrl+1..5** (Switch to Desktop). Spotlight's Cmd+Space is disabled in nix-darwin and Raycast is installed (Cmd+Space is presumably Raycast).
- **Key repeat is very fast** (KeyRepeat 2, InitialKeyRepeat 15). `quick-tap-ms` is set so Backspace and Space still auto-repeat.
- **iPhone: mostly a Moshi SSH/mosh terminal into Parallax.** Esc must be one easy tap, Ctrl easy, Alt/Option comfortable for Meta (now R on the left ring finger or I on the right ring finger). Turn on Moshi's "Option as Meta" setting. Moshi also supports Cmd+1..9 / Cmd+O / Cmd+N.

## 2. Hardware and firmware facts
- Board is `corne_choc_pro_5col_{left,right}` in https://github.com/Keebart/zmk-config (last commit 14 Oct 2026), **ZMK v0.3**, nRF52840, left = central. BT name "Corne Choc BT".
- **This board has 36 keys:** a 5×3 grid plus 3 thumbs per half, and **no inner/extra keys**. Keebart's 5-col firmware still uses the **40-position** `five_col_layout` / `five_col_transform` in `boards/arm/corne_choc_pro/corne_choc_pro.dtsi`. There is no separate 36-key layout or transform. The official 5-col keymap also has 40 bindings (it places Mute/Play/Alt on the four inner positions). **This keymap therefore still has 40 bindings per layer;** positions **5, 6, 17 and 18** (the unused inners) are `&none`, so a build for `corne_choc_pro_5col_*` matches the hardware.
- If the board later gains Sharp MiP displays, those occupy the same four inner positions; leaving them as `&none` remains correct. Keep `shield: sharp_mip` in `build.yaml` only if the displays are actually fitted.
- **ZMK Studio is supported** (`studio` feature, `studio-rpc-usb-uart` snippet, `CONFIG_ZMK_STUDIO=y` on the left). Keebart also has its own **Keebart Studio** desktop app (beta, macOS/Windows/Linux).
- Flashing: UF2 bootloader, drive name `NICENANO`. Double-press the reset button on a half, copy that half's `.uf2`. `&bootloader` is the Z+X+C+V combo (see below).
- Firmware artifacts from Actions: `corne_choc_pro_bt_5col_left/right`. Mixing 6-col and 5-col halves is not allowed. `settings_reset` firmware is built for the standard `corne_choc_pro` targets and Keebart says it can be used for the 5-col board too.

## 3. Recommendation (Colemak-DH, 36 keys, 4 layers, terminal-first)

**Layout:** Colemak Mod-DH, **matrix variant** (https://colemakmods.github.io/mod-dh/). The firmware sends letters, so the iPhone and Mac stay on a plain US layout. **Do not also enable a Colemak input source on macOS or iOS** (double remap).

**Four layers to learn, nothing else:**

| Layer | How you reach it | What it is |
| --- | --- | --- |
| **BASE** | always on | Colemak-DH with home-row mods |
| **NAV** | hold **Space** (left inner thumb) | undo/cut/copy/paste, held mods, Globe, media, BT0/BT1 profile switch, Vim-order arrows |
| **SYM** | hold **Enter** (right inner thumb) | mirrored brackets and symbols |
| **NUM** | hold **Tab** (left middle thumb) | left home row = CAGS mods (same as NAV); F1-F12 around them; numpad on the right; Studio unlock and BT disconnect |

There is **no SYS, FUN, MEDIA or QWERTY layer**. Two empty `EXTRA` layers exist in the file only so ZMK Studio has spare layers to use; they are all `&trans`, you never touch them, and they are left out of every diagram.

### Base layer and thumbs

```
  Q    W    F    P    B                  J    L    U    Y    ;
  A    R    S    T    G                  M    N    E    I    O
 Ctl  Alt  Cmd  Shf                           Shf  Cmd  Alt  Ctl      (hold, on the home row)
  Z    X    C    D    V                  K    H    ,    .    /
            Esc  Tab  Spc                Ent  Bspc Del
                 NUM  NAV                SYM
```

- **Home-row mods are CAGS, pinky to index: Ctrl, Alt (Option), Cmd, Shift.** Left: **A = Ctrl, R = Alt, S = Cmd, T = Shift.** Right, mirrored: **O = Ctrl, I = Alt, E = Cmd, N = Shift.** Timings follow urob's "timeless" HRMs (https://github.com/urob/zmk-config): `balanced`, `tapping-term-ms 280`, `quick-tap-ms 175`, `require-prior-idle-ms 150`, `hold-trigger-on-release`, positional (same-hand follow-ups are taps). Use the **opposite hand's** modifier for a key.
- **Moshi Option-as-Meta:** turn on "Option as Meta" in Moshi. For left-hand letters (Alt+F, Alt+B, Alt+D) hold **I** (right ring) and tap the letter. For right-hand letters hold **R** (left ring). The same rule gives Ctrl: hold **O** (right pinky) and tap C or D, or hold **A** for right-hand letters.
- **Shift** comes only from **T / N** (index fingers), the NAV layer's Shift, and Caps Word (B+J). With no thumb Shift, a capital typed within 150 ms of the previous letter can come out lowercase. If you notice that, lower `require-prior-idle-ms` to about 110 in the keymap.
- **Thumbs, mirrored by role:** outer = *Esc* (left) and *Delete* (right); middle = *Tab* (hold NUM) on the left and *Backspace* on the right; inner = *Space* (hold NAV) on the left and *Enter* (hold SYM) on the right. Esc is a plain one-tap key (no hold-tap) because the phone is mostly a terminal.
- **Ctrl+A** (herdr/WezTerm/rex/Moshi prefix) is the **Z+X** combo. Plain Ctrl is the pinky HRMs (A / O).

### Combos (all on BASE)

| Combo | Result | Why |
| --- | --- | --- |
| **Q + W** | Tab | Tab is also the left middle thumb (hold = NUM) |
| **J + L** | `-` | flags, kebab-case. Also in SYM |
| **Y + ;** | `'` | Also in SYM |
| **U + Y** | `_` | snake_case. Also in SYM |
| **Z + X** | Ctrl+A | multiplexer prefix |
| **B + J** | Caps Word | the two inner top keys, either side of the gap |
| **Z + X + C + V** | bootloader | whole left bottom row; flashes firmware, so it should never happen by accident |
| **K + H + , + .** | Bluetooth clear | whole right bottom row; forgets the current profile |

These two four-key chords replace a SYS layer. A deliberate four-finger press cannot happen by accident, and there is nothing extra to learn. `&bootloader` only resets the left half; for the right half, double-press its reset button. Possible side effect: Z+X is also a prefix of the four-key chord, so ZMK may wait a few tens of ms before sending Ctrl+A. If that ever feels laggy, move the bootloader and BT-clear chords to NUM.

### Relocated keys (no inner keys)

| Key | Where it lives now |
| --- | --- |
| **Tab** | Combo Q+W, and the left middle thumb (tap) |
| **`-`** | Combo J+L, and SYM (top row, left of centre) |
| **`'`** | Combo Y+;, and SYM (right home, inner) |
| **`_`** | Combo U+Y, and SYM (top row, mirror of `-`) |
| **Globe** (sticky) | NAV, home row, G position (left inner index). Tap it, then H (Home), C (Control Centre), etc. |
| **Esc** | Left outer thumb, tap only |
| **Caps Word** | Combo B+J |
| **BT0 (iPhone) / BT1 (Mac)** | NAV, right inner column (top = iPhone, bottom = Mac) |
| **BT disconnect (profile 0), Studio unlock** | NUM, right inner column (J/M positions) |
| **BT clear, bootloader** | Four-key combos on BASE (see above) |
| **Media: Mute, Vol-, Vol+, Play, Next** | NAV, left bottom row |
| **F1-F12** | NUM: top row F1-F5, bottom row F6-F10, F11 on G, F12 on O |

### Layer diagrams (ASCII, the 36 real keys)

PNG versions: [`../diagrams/all-layers.png`](../diagrams/all-layers.png) and [`../diagrams/01-colemak-dh.png`](../diagrams/01-colemak-dh.png) to [`../diagrams/04-num.png`](../diagrams/04-num.png).

```
BASE
  Q    W    F    P    B                    J    L    U    Y    ;
  A    R    S    T    G                    M    N    E    I    O
  Z    X    C    D    V                    K    H    ,    .    /
 (hold: A Ctl, R Alt, S Cmd, T Shf)   (hold: N Shf, E Cmd, I Alt, O Ctl)
            Esc  Tab/NUM Spc/NAV       Ent/SYM  Bspc  Del
 Combos: Q+W Tab | J+L - | Y+; ' | U+Y _ | Z+X Ctrl+A | B+J Caps Word
         Z+X+C+V bootloader | K+H+,+. BT clear

NAV  (hold Space)         arrows in Vim order on N E I O
  Undo Cut  Copy Paste Redo               BT0    Home  PgDn  PgUp  End
  Ctl  Alt  Cmd  Shf   Globe*             .      Left  Down  Up    Right
  Mute Vol- Vol+ Play  Next               BT1    BOL   W<-   W->   EOL
            .    .    ---                 .      .     .
  Left home row = plain held mods in the same CAGS order as BASE (A Ctl, R Alt, S Cmd, T Shf).
  *Globe is sticky. BOL/EOL = Cmd+Left/Right, W<-/W-> = Option+Left/Right. BT0 = iPhone, BT1 = Mac.
  Undo/Cut/Copy/Paste are Cmd+Z/X/C/V, Redo is Cmd+Shift+Z.

SYM  (hold Enter)         mirrored: opening on the left, closing on the right
   |    /    -    =    `                   ~    +    _    \    &
   <    {    [    (    "                   '    )    ]    }    >
   *    ^    @    !    :                   ;    ?    #    $    %
            .    .    .                   ---  .    .

NUM  (hold Tab)
   F1   F2   F3   F4   F5                  Studio  7   8   9
   Ctl  Alt  Cmd  Shf  F11                 Disc0   4   5   6   F12
   F6   F7   F8   F9   F10                 0       1   2   3   .
            .    ---  .                    .       .   .
  Left home row = the same CAGS mods as NAV (A Ctl, R Alt, S Cmd, T Shf).
  Tab+A+1..5 = Ctrl+1..5 (switch space). Tab+R+T+1..5 = Shift+Alt+1..5 (send window to space).
```

### SYM mnemonic: mirror image around the gap

The left hand holds the *opening* or "first" symbol and the right hand holds its partner in the mirror-image key.

- **Home row, bracket pairs by finger:** index `( )`, middle `[ ]`, ring `{ }`, pinky `< >`. Each finger owns one pair: left types the opener, right types the closer in the same finger's mirror. The quotes sit in the inner column: `"` on the left, `'` on the right.
- **Top row, pairs in mirror positions:** `=` mirrors `+`, `-` mirrors `_`, `/` mirrors `\`, `|` mirrors `&`, `` ` `` mirrors `~`. (Maths pair, line pair, slash pair, "pipe and and", backtick and tilde.)
- **Bottom row, mirrored pairs:** `!` mirrors `?`, `:` mirrors `;`, `@` mirrors `#`, `^` mirrors `$` (regex start / end), `*` mirrors `%`.
- Shortcuts to remember: `( ) [ ] { } < >` are all the home row; operators are the top row; punctuation and sigils are the bottom row.

### NAV details

- **Arrows are Vim order on the right home row, N E I O = Left, Down, Up, Right** (like h j k l). **Home, PgDn, PgUp, End** are above them in the same order, and **line-start, word-back, word-forward, line-end** (Cmd+Left, Option+Left, Option+Right, Cmd+Right) are below.
- **One-handed chords while Space is held:** left home-row mods + right-hand arrows. Space + R + arrow = Alt+arrow. Space + R + T + arrow = Shift+Alt+arrow. Space + A + arrow = Ctrl+arrow. Space + A + T + arrow = Ctrl+Shift+arrow. Space + S + arrow = Cmd+arrow.
- The host-side bindings these chords need (skhd/yabai, herdr, WezTerm, Neovim) are in [`nix-config-suggestions.md`](nix-config-suggestions.md).
- **Bluetooth profiles: 0 = iPhone Duo, 1 = Mac (Parallax).** Pair each from a clean profile (clear first if re-pairing, and "Forget This Device" on the host).

### NUM details

Left home row matches NAV, in CAGS order, as plain `&kp` mods (no hold-tap timing): **A = Ctrl, R = Alt, S = Cmd, T = Shift**. Hold Tab, hold those, tap the right-hand numpad.

**F-key arrangement.** The left home row has to stay mods, so the F-keys cannot be laid out like a numpad (that would need the middle row). They go in reading order around the mods instead:

- top row, left to right: **F1-F5**
- bottom row, left to right: **F6-F10**
- **F11** on G, the only leftover left-hand key, continuing the count after F10
- **F12** on O, replacing the old right-hand Shift

F12 is bound in herdr, so it deserves a home-row key: hold Tab (left thumb) and tap O (right pinky). The right-hand Shift on O was dropped because it is now redundant (T is already Shift on this layer) and was the awkward same-hand partner of the numpad. Tab + T + a number is the natural opposite-hand Shift+digit.

The right-hand numpad is unchanged: 7 8 9 / 4 5 6 / 1 2 3, with 0 on the inner bottom key and `.` on the pinky. Studio unlock and BT disconnect 0 stay on the right inner column.

### yabai on the Corne

The window-manager chords. Send-to-space and switch-space work as soon as this firmware is flashed (they use bindings already in skhd and macOS). Focus and swap need the arrow aliases in [`nix-config-suggestions.md`](nix-config-suggestions.md) added to skhd.

| Action | Chord | What it sends |
| --- | --- | --- |
| Focus window (or the display, if none in that direction) | **Space + R + arrow** | Alt+arrow |
| Swap window (or move it to the next display) | **Space + R + T + arrow** | Shift+Alt+arrow |
| Send window to space 1-5 and follow it | **Tab + R + T + number** | Shift+Alt+1..5 (already in skhd) |
| Switch to space 1-5 | **Tab + A + number** | Ctrl+1..5 (macOS Mission Control) |

Move window to the next or previous display is still Shift+Alt+N / Shift+Alt+P by letter (already in skhd). Space+R+T+arrow also falls back to `--display` when there is no window to swap in that direction.

### Colemak-DH and shortcuts
The firmware sends *letters*, so Cmd+C is still "Cmd + the letter C". What moves is *position*:
- **Unchanged position:** Q, W, A, Z, X, C (Cmd+Q / W / A / Z / X / C stay put). V moves one key to the inner-index spot.
- **Handling:** use the NAV editing cluster (Undo/Cut/Copy/Paste/Redo are single keys on the top row) for the big five, and learn the rest by letter. There is no QWERTY layer; the MacBook's built-in keyboard stays QWERTY as the fallback (Karabiner can remap just that device later, see the suggestions file).
- **hjkl:** use the NAV arrows instead of remapping window-manager or Neovim keys to Colemak-DH letters. Existing H/J/K/L bindings stay for the built-in keyboard. The arrow bindings to add are in [`nix-config-suggestions.md`](nix-config-suggestions.md).
- **Karabiner SpaceFN** is redundant on the Corne (NAV does it) and should be scoped off this keyboard with a `device_unless` condition.

## 4. iOS / ZMK gotchas (Moshi terminal)
1. **Globe:** `GLOBE` = `C_AC_NEXT_KEYBOARD_LAYOUT_SELECT` (0x029D). Works on iOS; not a real modifier (`&kp GLOBE(H)` does not work; Globe+Backspace / Globe+arrows don't transform like Apple keyboards). Use it **sticky** (`&sk GLOBE`, NAV G position). Needs `CONFIG_ZMK_HID_CONSUMER_REPORT_USAGES_FULL`. After changing that setting, unpair and re-pair. Shortcuts to test: Globe, then H (Home), C (Control Centre), A (Dock), D (dictation): https://support.apple.com/en-us/102393 and https://github.com/zmkfirmware/zmk/pull/1938
2. **Cmd+Space opens Spotlight on iPhone** (https://support.apple.com/guide/iphone/use-shortcuts-iph3da414515/ios). Apple's Full Keyboard Access list gives Fn+H for Home, Fn+Up for the App Switcher (Settings > Accessibility > Keyboards > Full Keyboard Access). Test Cmd+H, Cmd+Tab and Globe-then-H on the Duo.
3. **On-screen keyboard disappears while the Corne is connected**, and ZMK can show as "connected" on several hosts at once. If the Corne is on the Mac profile but still connected to the phone, the phone's soft keyboard stays hidden. Fix: **`&bt BT_DISC 0`** (NUM, right inner column, middle row) disconnects the iPhone profile (https://zmk.dev/docs/behaviors/bluetooth). Only use it on an *inactive* profile. The iOS keyboard menu also has "Show Keyboard".
4. **Modifier remapping** exists on iOS (Settings > General > Keyboard > Hardware Keyboard > Modifier Keys; only visible when the keyboard is connected). Not needed here because ZMK sends real GUI/Alt/Ctrl/Esc.
5. **F-keys on iOS = brightness/media**, so F12-based herdr bindings only make sense on the Mac. Consumer media keys (NAV) work on iOS.
6. **Home-row mods and Ctrl** behave as normal HID modifiers in Moshi. Ctrl+C, Ctrl+D, Ctrl+A (combo or HRM) pass through. Enable **Option as Meta** in Moshi so Alt+F / Alt+B work; hold I (right ring) or R (left ring).
7. **Profile persistence:** the selected profile is saved to flash after a short debounce and survives reboots and reflashes. Pairing goes to an empty profile only.

## 5. Build and flash path
The keymap and conf in this repository are already the files GitHub Actions builds. `.github/workflows/build.yml` runs on push, pull request, and manual dispatch. `config/west.yml` pins ZMK `v0.3`, and the workflow is `zmkfirmware/zmk/.github/workflows/build-user-config.yml@v0.3`. `build.yaml` builds `corne_choc_pro_5col_left` and `corne_choc_pro_5col_right` (artifact names `corne_choc_pro_bt_5col_left` and `corne_choc_pro_bt_5col_right`), plus the standard Corne `settings_reset` firmware, which Keebart says can be used on this 5-column board because the hardware is the same.

1. Download the **`firmware`** artifact from the Actions run. You need `corne_choc_pro_bt_5col_left` and `corne_choc_pro_bt_5col_right` `.uf2`.
2. Flash right half first, then left: plug in, double-press reset, drive `NICENANO` appears, copy the matching `.uf2`. If the halves don't sync or old bonds misbehave, flash `settings_reset` on each, then the normal firmware again (see the repository README flashing section).
3. Re-pair: unpair "Corne Choc BT" on iPhone and Mac. Select profile 0 (NAV, top of the right inner column) and pair the iPhone, then profile 1 (bottom of that column) and pair the Mac.
4. **ZMK Studio:** plug the left half in by USB, press `&studio_unlock` (NUM, right inner column, top), open https://zmk.studio (Chrome/Edge) or the native app. Studio edits are stored on the keyboard and **override the `.keymap` until you use "Restore Stock Settings"**; Studio can't edit combos or hold-tap timing. Recommendation: keep the repo as the source of truth and use Studio only to try things. Docs: https://zmk.dev/docs/features/studio. The keymap is also compatible with https://nickcoutsos.github.io/keymap-editor/.
5. Learning mode: uncomment `#define LEARNING_MODE` in the keymap for weeks 1-2 (see plan), then rebuild without it. In learning mode A R S and E I O are plain letters; T and N stay Shift because there is no other Shift key.

## 6. Learning plan: QWERTY -> Colemak-DH (staged, ~8 weeks)
Realistic expectation: ~40 wpm after month one, ~50 after month two, full comfort takes months (https://getreuer.info/posts/keyboards/alt-layouts/). Don't learn the letters, the thumb layers and home-row mods at once.
- **Day 0 (30 min):** flash, pair, draw the 3x5 Colemak-DH grid from memory a few times on paper (Getreuer's method), print [`../diagrams/all-layers.png`](../diagrams/all-layers.png). Practise Esc, Tab (Q+W), Ctrl+A (Z+X) and Space-held arrows in Moshi.
- **Weeks 1-2 (`LEARNING_MODE` on):** letters only; only Shift stays on T / N. 20-30 min of keybr.com every day, accuracy >= 97-99% before speed; Monkeytype with "stop on error: word". Use the Corne for low-stakes Moshi sessions. Keep the MacBook keyboard QWERTY. Learn Space/NAV first, then Enter/SYM; use the NAV editing keys instead of Cmd letters and the NAV arrows instead of hjkl.
- **Weeks 3-4:** turn HRMs on (remove `LEARNING_MODE`). Drill Ctrl / Alt / Cmd chords with the opposite-hand rule: Ctrl on the pinkies (A / O), Alt on the ring fingers (R / I, for Meta), Cmd on the middle fingers (S / E). Keep daily keybr/Monkeytype (30 min).
- **Weeks 5-6:** the SYM mirror layout (drill one row per day: home-row brackets, then top, then bottom), NUM (F-keys and numpad), combos (Tab, minus, quote, underscore, Caps Word, Ctrl+A), Globe shortcuts on the phone; type real code and shell commands in Monkeytype's programming modes.
- **Weeks 7-8:** tune HRM timings (urob's troubleshooting list), add the arrow bindings from [`nix-config-suggestions.md`](nix-config-suggestions.md), consider Karabiner Colemak-DH on the built-in keyboard.
- **Tools:** keybr.com, monkeytype.com, keymap-drawer (https://github.com/caksoylar/keymap-drawer), home-row-mods guide https://precondition.github.io/home-row-mods. Leave any "emulate layout" setting on those sites OFF. Picking Colemak-DH there is only for the on-screen hints.

## 7. Remaining open questions
1. Does the board have Sharp MiP displays in the inner positions (still 36 keys, but the `sharp_mip` shield should stay in `build.yaml`), or are those positions simply empty? Either way the keymap uses `&none` there.
2. Is Raycast on Cmd+Space? (Assumed yes, because nix-darwin disables Spotlight's Cmd+Space and Raycast is installed.)

Defaults already applied: Caps Word and Ctrl+A combos kept, RGB off at boot, SpaceFN to be scoped off the Corne (suggestions file, not applied).

## Sources
- ZMK: hold-tap https://zmk.dev/docs/behaviors/hold-tap, combos https://zmk.dev/docs/keymaps/combos, Bluetooth https://zmk.dev/docs/behaviors/bluetooth, keycodes https://zmk.dev/docs/keymaps/list-of-keycodes, Studio https://zmk.dev/docs/features/studio, config https://zmk.dev/docs/config/system
- Keebart: https://github.com/Keebart/zmk-config, https://keebart.com/products/corne-wireless, quick start https://www.thekeeblab.com/guides/corne-wireless-quick-start
- urob: https://github.com/urob/zmk-config (timeless HRMs), helpers https://github.com/urob/zmk-helpers; Miryoku https://github.com/manna-harbour/miryoku
- Colemak Mod-DH https://colemakmods.github.io/mod-dh/; layout guide https://getreuer.info/posts/keyboards/alt-layouts/
- Apple: https://support.apple.com/guide/iphone/use-shortcuts-iph3da414515/ios, https://support.apple.com/guide/iphone/control-iphone-with-an-external-keyboard-ipha4375873f/ios, https://support.apple.com/en-us/102393
- Moshi keyboard docs https://getmoshi.app/docs/keyboard, Globe PR https://github.com/zmkfirmware/zmk/pull/1938
