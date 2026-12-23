# winapp CLI: UI input commands

`click`, `hover`, `drag`, `touch`, `pen`, `send-keys`, and `scroll --wheel` / `--wheel-horizontal` drive controls that UIA patterns cannot. They inject input (except `send-keys --via post-message`, which posts window messages), so prefer UIA-pattern commands ([UI Automation](./winapp-cli-ui-automation.md)) in CI.

## Signature / Usage

```bash
winapp ui click btn-column1-a3f2 -a myapp              # single click by slug
winapp ui click "Column1" -a myapp                      # single click by text search
winapp ui click btn-column1-a3f2 -a myapp --double      # double-click
winapp ui click btn-column1-a3f2 -a myapp --right       # right-click
winapp ui click itm-row7-c1d2 -a myapp --modifiers ctrl # ctrl+click to add a row to the selection
winapp ui click --at 1520,780 -a myapp                  # click a screen point instead of an element
```

Adapted (not in the official docs): the `<hwnd>` placeholder is written as the dummy value `123456`, because shells parse `<` and `>` as redirection. Use the HWND that `list-windows` prints.

```bash
winapp ui hover btn-info-a1b2 -a myapp                          # hover with default 800ms dwell
winapp ui hover btn-info-a1b2 -a myapp --dwell-time 1200        # longer dwell for slow tooltips
winapp ui list-windows -a myapp                              # use the main window's HWND below
winapp ui hover btn-info-a1b2 -a myapp; winapp ui screenshot -w 123456 --capture-screen  # hover then capture tooltip in place
winapp ui hover --at 1520,780 -a myapp                       # hover a screen point instead of an element
```

```bash
winapp ui drag itm-card-9f8e itm-slot-2c1a -a myapp           # reorder: card center → slot center
winapp ui drag itm-card-9f8e 300,400 -a myapp                 # element center → screen coords (from inspect)
winapp ui drag 120,200 480,200 -a myapp                       # raw screen coords → screen coords
winapp ui drag itm-card-9f8e itm-trash-0001 -a myapp --right  # right-button drag

# Press-and-hold / long-press and drop-target dwell
winapp ui drag tile-photo-7b3c tile-photo-7b3c -a myapp --hold-ms 600   # long-press: from == to, hold 600ms, no move
winapp ui drag itm-card-9f8e pane-left-2c1a -a myapp --dwell-ms 350      # settle on the drop target before releasing
```

```bash
winapp ui touch btn-ok-1a2b -a myapp                                   # tap at the element center
winapp ui touch -a myapp --at 320,240                                  # tap at explicit screen coords
winapp ui touch tile-photo-7b3c -a myapp --gesture long-press --hold-ms 600
winapp ui touch -a myapp --at 100,300 --gesture swipe --to-point 400,300
winapp ui touch img-map-9f8e -a myapp --gesture pinch --distance 200    # pinch-to-zoom out (2 fingers)
winapp ui touch img-map-9f8e -a myapp --gesture stretch --distance 200  # stretch-to-zoom in (2 fingers)
winapp ui touch img-map-9f8e -a myapp --gesture pinch --distance 300 --angle 45   # diagonal pinch
```

```bash
winapp ui pen canvas-1a2b -a myapp                                     # pen tap at the element center
winapp ui pen -a myapp --at 320,240 --pressure 0.8                     # firm pen tap at explicit coords
winapp ui pen -a myapp --path "100,100 150,120 210,140 260,120"        # draw an ink stroke
winapp ui pen -a myapp --path "100,100 260,100" --eraser               # erase along a stroke
winapp ui pen -a myapp --at 200,200 --tilt-x 30 --tilt-y -15           # tilted pen contact
```

```bash
winapp ui send-keys "down down enter" -a myapp                 # arrow navigation then commit
winapp ui send-keys "ctrl+a delete" -a myapp                   # select all, then delete
winapp ui send-keys "Hello world" --target txt-name-a1b2 -a myapp  # focus a field, then type text
winapp ui send-keys "text=down text=down text=enter" -a myapp  # type the words, don't press the keys
winapp ui send-keys "down down enter" -a myapp --verbatim      # same, but type the whole argument literally
winapp ui send-keys "alt+f4" -a myapp                          # close window via accelerator
winapp ui send-keys "ctrl+plus ctrl+minus" -a myapp --via send-input  # zoom in, then out (punctuation key names)
winapp ui send-keys "vk=0x5D" -a myapp                         # a key with no friendly name (Apps/Menu key)
winapp ui send-keys "ctrl+shift+t" -a myapp --via send-input   # use OS-wide injection instead of PostMessage
winapp ui send-keys "win+shift+v" -a myapp --via send-input --allow-system-keys  # opt in to drive a global hotkey
winapp ui send-keys "ctrl+capslock+f12" -a myapp --via send-input  # Narrator command: toggle developer mode
```

```bash
# Synthesize real mouse-wheel input over the element (1 = one notch up, -1 = one notch down).
# Use this to test handlers that respond to the wheel directly (zoom, custom scroll) rather than ScrollPattern.
winapp ui scroll img-map-a1b2 --wheel -1 -a myapp

# Tilt the horizontal wheel (1 = one notch right, -1 = one notch left), e.g. to pan a timeline.
winapp ui scroll pn-timeline-c3d4 --wheel-horizontal 3 -a myapp
```

## Options / Props

| Command | Option | Description |
|---------|--------|-------------|
| `click`, `hover` | `--at <x,y>` | Screen point (the space `inspect` reports) instead of an element; not combinable with a selector or `--root` / `--type` / `--class-name` |
| `click` | `--double` / `--right` | Double-click or right-click |
| `click` | `--modifiers <keys>` | Hold `ctrl`, `shift`, `alt` (combine with `,` or `+`) during the click (v0.9.0) |
| `hover` | `--dwell-time <ms>` | Wait after hovering (default 800, range 0–10000) |
| `drag` | `--right` | Drag with the right button |
| `drag` | `--hold-ms <ms>` | Hold before moving; with `<from> == <to>` it is a long-press |
| `drag` | `--dwell-ms <ms>` | Dwell at the destination before releasing |
| `touch` | `--gesture <g>` | `tap` (default), `double-tap`, `long-press`, `swipe`, `pinch`, `stretch` |
| `touch` | `--at`, `--to-point`, `--direction`, `--distance`, `--angle` | Start point, swipe end point or direction, finger spread or swipe distance, pinch axis |
| `touch` | `--hold-ms`, `--duration-ms`, `--fingers <n>` | Hold time, glide time (default 300), 1–10 contacts |
| `pen` | `--at`, `--path "<x,y x,y …>"` | Contact point or ink stroke path (`--at` is ignored with `--path`) |
| `pen` | `--pressure`, `--tilt-x`, `--tilt-y` | 0.0–1.0 (default 0.5); tilt −90 to 90 |
| `pen` | `--eraser`, `--duration-ms` | Use the eraser end; total stroke time |
| `send-keys` | `--target <selector>` | Focus this element before sending |
| `send-keys` | `--verbatim` | Type the whole argument literally |
| `send-keys` | `--via post-message\|send-input` | Transport (default `post-message`) |
| `send-keys` | `--allow-system-keys` | Allow system-reserved combos with `send-input` |
| `scroll` | `--wheel <notches>` / `--wheel-horizontal <notches>` | Inject vertical or tilt-wheel input |

## Notes

### Interactive desktop and errors

- `click`, `hover`, `drag`, `touch`, `pen`, `scroll --wheel` / `--wheel-horizontal`, and `send-keys --via send-input` need an unlocked, interactive desktop with the target in the foreground.
- `no_interactive_desktop`: locked or secure desktop. `foreground_not_target`: focus could not be transferred. `no_target` (`touch` / `pen`): no window resolved. `target_moved`: the element was still moving.
- For `touch`, `pen`, and the mouse commands, a coordinate outside the target window is only a warning and input is still injected. Check points before sending, because the input lands wherever they are on screen.
- Over Remote Desktop and some VM sessions, `touch` and `pen` can exit 0 without the app receiving input. Confirm the effect with `screenshot` or `inspect`.

### send-keys grammar

- Whitespace-separated tokens: named keys (`enter`, `tab`, `esc`, `f1`–`f16`, ...), combos joined with `+` (`ctrl+shift+t`), punctuation names (`plus`, `comma`, ... by US keyboard position), `vk=0xNN` / `vk=NN`, and literal text. A combo with an unknown segment before the last one is an error.
- `text=` types a token literally even if it is a key name; inside it, `\s`, `\t`, `\n`, `\r`, and `\\` are decoded. `--verbatim` types the whole argument as is, without decoding escapes.
- Screen-reader commands hold `capslock` or `insert` and need `--via send-input`.

### post-message vs send-input

- `post-message` is HWND-targeted and does not need the window in the foreground, but cannot trigger low-level hook hotkeys. WinUI 3 / UWP controls have no child window, so posted keys are dropped while the command still exits 0 (with a warning). Use `send-input` to drive WinUI 3, UWP, and WPF apps.
- `send-input` types into whatever window is foreground and fails with `foreground_not_target` if the target cannot be focused.
- Both transports are subject to User Interface Privilege Isolation (UIPI): a process can post messages or inject input only to processes at an equal or lower integrity level. To drive an elevated app, run the CLI at the same or a higher integrity level; switching the transport does not help. `SendInput` does not report that UIPI caused a failure.
- Corrected from the official docs: the winapp CLI page says that `post-message` bypasses UIPI and that `send-input` is blocked from an elevated process into a lower-integrity target. The Win32 references for [PostMessage](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-postmessagew) and [SendInput](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-sendinput) (fetched 2026-12-23) state the rule above.
- `send-input` rejects system-reserved combos (`win+l`, `win+r`, `ctrl+shift+esc`, `ctrl+alt+del`, `alt+tab`, `alt+f4`, `ctrl+esc`, lone `win` / `printscreen`, ...) by default because they act on the OS or shell, not only the target window. `--allow-system-keys` opts in, except `win+l` and `ctrl+alt+del`, which stay rejected. A posted `alt+f4` still closes the target window.

### Scrolling and sources

- Adapted from the official docs: `<hwnd>` in the tooltip example was replaced with the dummy value `123456`.
- `scroll --direction` / `--to` use `ScrollPattern` and do not inject input. `--direction`, `--to`, `--wheel`, and `--wheel-horizontal` are mutually exclusive.
- Source: https://github.com/microsoft/winappCli/blob/v0.9.0/docs/ui-automation.md (tag v0.9.0; fetched 2026-12-23).
- Source: https://learn.microsoft.com/en-us/windows/apps/dev-tools/winapp-cli/ui-automation (matches the v0.8.0 CLI docs; fetched 2026-12-23).

## Related

- [winapp CLI: UI Automation](./winapp-cli-ui-automation.md)
- [winapp CLI: screenshot and record](./winapp-cli-ui-capture.md)
