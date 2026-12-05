# Optional nix-config / neovim changes (NOT applied; nothing pushed)

These are drafts to add **alongside** the existing H/J/K/L bindings, so the built-in
MacBook keyboard keeps working. Arrow chords come from
the Corne NAV layer: hold Space, hold the left home-row mods in CAGS order (A=Ctrl,
R=Alt, S=Cmd, T=Shift), tap the Vim-order arrows on N E I O (Left Down Up Right).
Examples: Space+R+arrow = Alt+arrow, Space+R+T+arrow = Shift+Alt+arrow,
Space+A+arrow = Ctrl+arrow, Space+A+T+arrow = Ctrl+Shift+arrow.

Sources read (not edited): `config/skhd/skhdrc`, `config/herdr/config.toml`,
`config/wezterm/wezterm.lua`, `config/karabiner/karabiner.json`,
`modules/darwin/system.nix`, and the public `mich-murphy/neovim` repo
(`lua/plugins/editor.lua`, `lua/config/keymaps.lua`).

## 1. Karabiner: scope SpaceFN off the Corne (do this first)

SpaceFN (hold Space >150 ms, then H/J/K/L = arrows) sees every keyboard. On the
Corne, Space-hold already means the NAV layer. Add a device condition to the
SpaceFN rules in `config/karabiner/karabiner.json`. Get the IDs from
Karabiner-EventViewer > Devices ("Corne Choc BT"). Keebart does not set a custom
USB VID/PID, so read them off the device.

```json
{ "type": "device_unless", "identifiers": [{ "vendor_id": VENDOR, "product_id": PRODUCT }] }
```

Add that object to the `conditions` array of each SpaceFN manipulator (the first
one already has `spacefn_mode`). Leave Caps => Ctrl/Esc and Alt+1..5 => Ctrl+1..5
alone; they can stay for both keyboards.


## yabai on the Corne

A short cheat sheet for the window manager, once the arrow aliases below are in skhd. Send-to-space and switch-space need no config change: they use bindings already in `skhdrc` and macOS.

| Action | Chord | What it sends |
| --- | --- | --- |
| Focus window (or the display, if none in that direction) | **Space + R + arrow** | Alt+arrow |
| Swap window (or move it to the next display) | **Space + R + T + arrow** | Shift+Alt+arrow |
| Send window to space 1-5 and follow it | **Tab + R + T + number** | Shift+Alt+1..5 (already in skhd) |
| Switch to space 1-5 | **Tab + A + number** | Ctrl+1..5 (macOS Mission Control) |

Space is the NAV layer, Tab is the NUM layer. On both, the left home row is the same CAGS mods: A = Ctrl, R = Alt, S = Cmd, T = Shift. The numbers are the right-hand numpad (1 2 3 on the bottom row, 4 5 6 on the home row).

Karabiner's existing Alt+1..5 → Ctrl+1..5 rule does not list Shift as an optional modifier, so Tab+R+T+1..5 (Shift+Alt) should still reach skhd and move the window. Tab+R+1..5 (Alt only) would be rewritten to Ctrl+1..5 and also switch space, a harmless alias of Tab+A+1..5. Leave that Karabiner rule in place for the MacBook keyboard. Move-to-next/previous display stays Shift+Alt+N / Shift+Alt+P by letter.

## 2. skhd / yabai: Alt+arrow focus, Shift+Alt+arrow swap

In `config/skhd/skhdrc`, keep the existing `alt - h/j/k/l` and
`shift + alt - h/j/k/l` lines, and add:

```
# Arrow aliases of the hjkl window bindings (Corne NAV layer).
alt - up    : yabai -m window --focus north || yabai -m display --focus north
alt - down  : yabai -m window --focus south || yabai -m display --focus south
alt - left  : yabai -m window --focus west  || yabai -m display --focus west
alt - right : yabai -m window --focus east  || yabai -m display --focus east

shift + alt - up    : yabai -m window --swap north || yabai -m window --display north
shift + alt - down  : yabai -m window --swap south || yabai -m window --display south
shift + alt - left  : yabai -m window --swap west  || yabai -m window --display west
shift + alt - right : yabai -m window --swap east  || yabai -m window --display east
```

And in resize mode, next to the existing `resize < h/j/k/l` lines (update the
mode-notification string to mention arrows too):

```
resize < left  : yabai -m window --resize left:-50:0;  yabai -m window --resize right:-50:0
resize < right : yabai -m window --resize left:50:0;   yabai -m window --resize right:50:0
resize < up    : yabai -m window --resize bottom:0:-50; yabai -m window --resize top:0:-50
resize < down  : yabai -m window --resize bottom:0:50;  yabai -m window --resize top:0:50
```

**Conflict:** `alt - left/right` will steal Option+Left/Right word-jump in every
app, and will also intercept the NAV layer's word-left/right keys (they send
Option+arrow). That is acceptable here: the phone is mostly a Vim/terminal, and
NAV still has Home/End and Cmd+Left/Right (line). Vim `w`/`b` stays by letter.
If word-jump in Mail/Safari matters more, skip only the left/right skhd lines and
keep `alt - up/down`.

Do not bind Cmd+arrow or Ctrl+arrow in skhd: Cmd+arrow is line start/end, and
Ctrl+arrow is reserved for pane nav / Neovim resize (below).

## 3. Disable macOS Ctrl+arrow space-switching

macOS Mission Control binds Ctrl+Left/Right to "Move left/right a space" by
default. That will eat the pane-nav chords before herdr or Neovim sees them.
In System Settings > Keyboard > Keyboard Shortcuts > Mission Control, turn off
**Move left a space** and **Move right a space**. Optionally do the same in
`modules/darwin/system.nix` (the IDs are usually 79–82; confirm with
`defaults export com.apple.symbolichotkeys -` before adding them next to the
existing `symbolicHotKeys`). Ctrl+1..5 for desktops can stay as they are.

## 4. Herdr: Ctrl+arrow pane navigation

In `config/herdr/config.toml`, keep the existing `ctrl+h/j/k/l` commands and add:

```toml
[[keys.command]]
key = "ctrl+left"
type = "plugin_action"
command = "herdr-splits.nav-left"
description = "Navigate left (Neovim/Herdr)"

[[keys.command]]
key = "ctrl+down"
type = "plugin_action"
command = "herdr-splits.nav-down"
description = "Navigate down (Neovim/Herdr)"

[[keys.command]]
key = "ctrl+up"
type = "plugin_action"
command = "herdr-splits.nav-up"
description = "Navigate up (Neovim/Herdr)"

[[keys.command]]
key = "ctrl+right"
type = "plugin_action"
command = "herdr-splits.nav-right"
description = "Navigate right (Neovim/Herdr)"
```

(Ghostty itself has no pane binds; herdr inside Ghostty is what matters.)

## 5. WezTerm: Ctrl+arrow pane navigation

WezTerm is in the repo even though Ghostty is the daily driver. In
`config/wezterm/wezterm.lua`, keep the existing `CTRL + h/j/k/l` entries and add
to `config.keys`:

```lua
{ key = "LeftArrow",  mods = "CTRL", action = wezterm.action.ActivatePaneDirection("Left") },
{ key = "DownArrow",  mods = "CTRL", action = wezterm.action.ActivatePaneDirection("Down") },
{ key = "UpArrow",    mods = "CTRL", action = wezterm.action.ActivatePaneDirection("Up") },
{ key = "RightArrow", mods = "CTRL", action = wezterm.action.ActivatePaneDirection("Right") },
```

Optionally mirror `h/j/k/l` in `config.key_tables.resize_pane` with `LeftArrow`
and friends.

## 6. Neovim: pane movement on Ctrl+arrow, resize on Ctrl+Shift+arrow

Neovim lives in `mich-murphy/neovim`, not nix-config. Today:

- `lua/plugins/editor.lua` — `herdr-splits.nvim` moves panes on `<C-h/j/k/l>`
  (only when `HERDR_ENV=1`).
- `lua/config/keymaps.lua` — **already** maps `<C-Left/Right/Up/Down>` to
  window resize, and `<A-j>`/`<A-k>` (not arrows) to move lines.

Do not bind `<C-Left>` as pane movement on top of the existing resize maps.
Instead, add matching herdr-splits arrow keys and **move resize to
Ctrl+Shift+arrow**, which the NAV layer can still send (Space + Ctrl + Shift +
arrow). Keep `<C-h/j/k/l>` as they are.

In `lua/plugins/editor.lua`, next to the four `<C-h/j/k/l>` entries:

```lua
{
  "<C-Left>",
  function()
    require("herdr-splits").move_cursor_left()
  end,
  desc = "Move to left pane",
},
{
  "<C-Down>",
  function()
    require("herdr-splits").move_cursor_down()
  end,
  desc = "Move to pane below",
},
{
  "<C-Up>",
  function()
    require("herdr-splits").move_cursor_up()
  end,
  desc = "Move to pane above",
},
{
  "<C-Right>",
  function()
    require("herdr-splits").move_cursor_right()
  end,
  desc = "Move to right pane",
},
```

And outside herdr (`HERDR_ENV` is not set, e.g. a plain `nvim` on Parallax),
add the same four keys in `lua/config/keymaps.lua` as `<C-w>h` / `j` / `k` / `l`
so window movement still works. A small helper avoids repeating the herdr
condition.

Then change the existing resize maps in `lua/config/keymaps.lua` to:

```lua
map("n", "<C-S-Up>", "<cmd>resize +2<cr>", { desc = "Increase window height" })
map("n", "<C-S-Down>", "<cmd>resize -2<cr>", { desc = "Decrease window height" })
map("n", "<C-S-Left>", "<cmd>vertical resize -2<cr>", { desc = "Decrease window width" })
map("n", "<C-S-Right>", "<cmd>vertical resize +2<cr>", { desc = "Increase window width" })
```

Leave `<A-j>` / `<A-k>` (move line) as letters. Do not add `<A-Up>` / `<A-Down>`
if skhd is going to grab Alt+arrow for yabai; those would never reach Neovim
on the Mac.

## 7. Colemak-DH on the built-in keyboard (later, optional)

After the first month, Karabiner can remap only the MacBook's built-in keyboard
to Colemak-DH (per-device simple modifications). Don't also enable a Colemak
input source on macOS or iOS: the Corne already sends letters.
