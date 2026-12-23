# winapp CLI: screenshot and record

`winapp ui screenshot` saves a PNG and `winapp ui record` saves an H.264 MP4 of a window or element. The output is unencrypted screen content, so handle it as sensitive data.

## Signature / Usage

```bash
winapp ui screenshot -a notepad                     # saves screenshot.png in cwd
winapp ui screenshot -a notepad --output my.png     # custom filename
winapp ui screenshot --quiet -a notepad -o my.png   # save without informational output
winapp ui screenshot -a notepad --json              # returns file path as JSON
winapp ui screenshot -w 131906                      # target specific HWND (+ its dialogs)
winapp ui screenshot txt-searchbox-e5f6 -a myapp          # crop to element bounds
winapp ui screenshot -w 131906 --capture-screen     # one screen region, with visible overlays in place; foregrounds window
winapp ui screenshot -a myapp --focus               # bring window to foreground first, then capture (default WGC path)
```

```bash
# Record for 10 seconds
winapp ui record -a myapp --duration-sec 10 --fps 15 --output demo.mp4

# Add agent-readable frames
winapp ui record -a myapp --frames --duration-sec 10 --fps 10 --output evidence.mp4 --json

# Include overlays from other processes (foregrounds the window)
winapp ui record -a myapp --capture-screen --duration-sec 5 --output with-overlays.mp4

# Show the mouse pointer and a ring at each click
winapp ui record -a myapp --cursor --duration-sec 10 --output demo.mp4

# Also record the app's sound
winapp ui record -a myapp --audio --duration-sec 10 --output with-sound.mp4

# Framed demo: 40 pixels of dark space around the window
winapp ui record -a myapp --padding 40 --background "#1e1e1e" --output framed.mp4

# Green screen: remove the green border in a video editor
winapp ui record -a myapp --padding 40 --background "#00FF00" --output green-screen.mp4
```

Stop an unbounded recording through stdin (PowerShell):

```powershell
"" | winapp ui record -a myapp --json --output capture.mp4
```

Record while driving the app from the same shell:

```powershell
$env:WINAPP_UI_WORKFLOW_ID = 'settings-demo'
Start-Process winapp -ArgumentList 'ui record -a myapp --duration-sec 8 -o demo.mp4'
Start-Sleep 3
winapp ui invoke SettingsButton -a myapp   # same id: runs immediately; other workflows wait
```

## Options / Props

| Command | Option | Description |
|---------|--------|-------------|
| `screenshot` | `--output <path>` / `-o` | Output file |
| `screenshot` | `--capture-screen` | Read the screen region of one window, including overlays; brings it to the foreground |
| `screenshot` | `--focus` | Foreground the window but keep the default capture mode |
| `record` | `--duration-sec N` | Seconds to record; default `0` records until stopped |
| `record` | `--fps N` | Target frames per second (default 15) |
| `record` | `--max-edge N` | Downscale so the longest edge is at most N pixels |
| `record` | `--output <path>` | MP4 path (default `recording-<timestamp>-<guid>.mp4`) |
| `record` | `--overwrite` | Replace existing outputs after the new take finishes; otherwise they are rejected |
| `record` | `--frames` | Also write JPEG frames and `manifest.json` to `<output-name>.frames` (1–30 fps, 1 GiB cap) |
| `record` | `--cursor`, `--no-click-highlight` | Draw the pointer and click rings; omit the rings |
| `record` | `--capture-screen` | Capture from the screen DC, including other processes' overlays |
| `record` | `--audio [app\|system]` | Add sound: the target app and its children, or everything the machine plays (v0.9.0) |
| `record` | `--padding auto\|<px>` | Space around the window for popups that reach past its edge (v0.9.0) |
| `record` | `--background <color>` | Color of that space: `#RRGGBB`, `black`, `white`, `green`, `blue`, `magenta` (v0.9.0) |

## Notes

### Screenshot

- Without an element selector, several windows are combined into one labeled side-by-side PNG, not separate files.
- `--capture-screen` needs exactly one window (`invalid_arguments` otherwise; pass `-w <hwnd>`) and fails with `foreground_not_target` if the window did not reach the foreground.
- v0.9.0: an entirely black capture only produces a warning on stderr; the PNG is saved and the exit code is 0. Do not treat exit 0 as proof that the image shows the app.
- `screenshot` takes an exclusive turn and can need a usable interactive desktop.

### Record

- For unattended scripts pass a positive `--duration-sec`; otherwise recording runs until Ctrl+C or, with redirected stdin, a newline or EOF.
- v0.9.0: a recording without `WINAPP_UI_WORKFLOW_ID` gives the desktop back after the first frame, so other commands and workflows can act while it records, and their activity can appear in the video. With an id it holds the turn for the whole recording. The Learn page (v0.8.0 docs) says an id-less recording blocks other workflows for its whole duration. On hosts without frame-capture support (PrintWindow fallback) the desktop is held for the entire recording.
- `--audio system` records everything the machine plays, including other apps and notifications. `--audio app` needs Windows 10 build 20348 or Windows 11. `--audio` takes an optional value, so put a selector before it.
- Frame output is screen content; handle it like screenshots or video.
- Error codes include `element_not_found`, `ambiguous_selector`, `invalid_arguments`, `output_exists`, `frame_output_failed`, `partial_output`, and `audio_unavailable` (v0.9.0).
- Source: https://github.com/microsoft/winappCli/blob/v0.9.0/docs/ui-automation.md (tag v0.9.0; fetched 2026-12-23).
- Source: https://learn.microsoft.com/en-us/windows/apps/dev-tools/winapp-cli/ui-automation (matches the v0.8.0 CLI docs; fetched 2026-12-23).

## Related

- [winapp CLI: UI Automation](./winapp-cli-ui-automation.md)
- [winapp CLI: UI input commands](./winapp-cli-ui-input.md)
