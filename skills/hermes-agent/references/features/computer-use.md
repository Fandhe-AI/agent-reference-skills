# Computer Use

Hermes can click, type, scroll and drag on macOS, Windows and Linux. Notebook programs (v1.1.1) use the foreground by default and can move your pointer or change focus; individual actions try background delivery first. The built-in `computer_use` toolset speaks MCP over stdio to the open-source `cua-driver`, and works with any tool-capable model.

## Signature / Usage

```bash
hermes computer-use install     # ask PM to prepare the pinned cua-driver
hermes computer-use status      # resolved binary path and version
hermes computer-use doctor      # per-check health matrix
hermes chat -t computer_use
```

```text
computer_use(action="capture", mode="som", app="Mail")
computer_use(action="click", element=14)
computer_use(action="type", text="from:stripe")
computer_use(action="key", keys="return", capture_after=True)
```

## Platform stack

| Platform | Accessibility tree | Input dispatch |
|---|---|---|
| macOS | AX (private SkyLight SPIs) | `SLPSPostEventRecordTo`, pid-scoped, no cursor warp |
| Windows | UIAutomation | `SendInput` + `PostMessage`, no focus steal |
| Linux | AT-SPI (X11 + Wayland) | XTest (X11) / virtual-keyboard (Wayland) |

| Platform | Prerequisites |
|---|---|
| macOS | Accessibility + Screen & System Audio Recording (named Screen Recording on macOS 14 and earlier) for the identity named by `hermes computer-use doctor` (CuaDriver, `com.trycua.driver`) |
| Windows | None at install; over SSH use the autostart pattern (Session 0 has no interactive desktop) |
| Linux | `DISPLAY` for X11 or `XDG_SESSION_TYPE=wayland`; Wayland needs an XWayland bridge for capture; AT-SPI on |

```yaml
computer_use:
  permission_mode: standard        # standard (default) | bounded
  capability_manifest: ""          # path, required for bounded
  native_wayland: false            # default; true opts in on Linux, only passed when WAYLAND_DISPLAY is set
  autostart: false                 # Windows Scheduled Task cua-driver-serve; default on-demand
  no_overlay: null                 # default: automatic per platform; false forces the overlay cursor on, true off
  allow_unsigned_driver: false     # default; true only for a locally built, unsigned cua-driver (local driver development only)
  cua_telemetry: false             # Hermes sets CUA_DRIVER_RS_TELEMETRY_ENABLED=0 unless true
  backend: cua                     # active provider (cua default, or a provider plugin)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `computer_use.permission_mode` | string | `standard` | `standard` or `bounded` |
| `computer_use.capability_manifest` | string | `""` | Path, required for `bounded` |
| `computer_use.native_wayland` | boolean | `false` | `true` opts in to native Wayland on Linux; only passed when `WAYLAND_DISPLAY` is set |
| `computer_use.autostart` | boolean | `false` | Windows Scheduled Task `cua-driver-serve`; default on-demand |
| `computer_use.no_overlay` | boolean or null | `null` | `null` is automatic: off on macOS, headless Linux / WSL2 / containers and Linux X11 desktops, on elsewhere. `false` forces the overlay cursor on, `true` forces it off |
| `computer_use.allow_unsigned_driver` | boolean | `false` | Opt-in (`true`) to launch an unsigned cua-driver built from source; macOS otherwise verifies the CuaDriver.app code signature (`com.trycua.driver` + official team). Local driver development only |
| `computer_use.cua_telemetry` | boolean | `false` | Hermes sets `CUA_DRIVER_RS_TELEMETRY_ENABLED=0` unless `true` |
| `computer_use.backend` | string | `cua` | Active provider (`cua` default, or a provider plugin) |

| Env var | Purpose |
|---|---|
| `HERMES_CUA_DRIVER_CMD` | Path to a cua-driver binary (tests, CI, local builds) |

| Hermes session | cua-driver mode |
|---|---|
| Manual or smart approvals (default) | `standard` |
| `computer_use.permission_mode: bounded` + reviewed manifest | private `bounded` daemon |
| `--yolo`, `/yolo`, or `approvals.mode: off` | private `unrestricted` daemon |

`hermes computer-use doctor` exit codes: 0 = ok, 1 = degraded or failed, 2 = cua-driver binary not reachable. Flags: `--include CHECK`, `--skip CHECK`, `--json`.

## Notes

- Acts on the machine the bot's screen lives on (gateway host with `terminal.backend: local`; inside the sandbox for `docker` / `ssh` or a plugin backend that declares `supports_streams`, such as `singularity`). `modal`, `daytona`, `vercel_sandbox` refuse unless `bot_desktop.placement: gateway`.
- cua-driver is a default PM package (`pm/lock.json`); skip with `--skip-computer-use` / `-SkipComputerUse` or `hermes pm install --without cua-driver`.
- Browser work, including signed-in profiles, goes through the `browser` toolset (`browser_exec`). `computer_use.grant_existing_profile` was removed; a leftover key is ignored.
- `smart` approval stays `standard`. YOLO/unrestricted mode does not protect against prompt injection; use only in a disposable VM.
- Destructive actions (click, type, drag, scroll, key, focus_app) go through the approval gate; grants are keyed `cua:<action>:<background|foreground>`. Unattended runs (cron, single-query, headless) are refused rather than auto-approved. Hard-blocked key combos (empty trash, force delete, lock screen, log out) and type patterns (`curl | bash`, `sudo rm -rf /`, fork bombs).
- SOM element indices are valid only until the next `capture`; wrapper `element_token`s detect stale indices.
- Token efficiency: on every provider, screenshots ride each request until a per-request image limit would be crossed; then the oldest batch becomes `[screenshot removed to save context]` placeholders. The block limit is 100 images when every image is at most 2000 px per side (Hermes embeds its own screenshots at 1568 px or less) and 20 when any image is larger or its dimensions are unknown (above 20 images Anthropic holds every image to the stricter per-side cap); a 24 MB image-data budget applies either way. Below the limit nothing is rewritten, so the prompt-cache prefix survives. Images you attach count against the limit but are never removed; when they alone exceed it, screenshots are still retired in whole batches. A retired screenshot stays retired for the rest of the session. Context compression also strips image parts from old multimodal tool results. Each image is first estimated at 1,500 tokens, then calibrated from provider usage for each model and host (an estimate for context planning, not a billing rate). Enabling computer use does not automatically turn on Anthropic's server-side context editing.
- Text-only models work degraded with `mode="ax"`.
- Windows: elevated (admin) windows cannot be driven from a normal-integrity agent (UIPI); a cua-driver under `C:\Program Files\WindowsApps` may fail `doctor` with "Access is denied" (set `HERMES_CUA_DRIVER_CMD`).
- macOS driver bundle: Hermes installs its pinned `CuaDriver.app` under `~/.hermes/tools/`. In the default (standard) mode it starts the shared driver daemon from that bundle (same signature check, at most 15 seconds) before a `computer_use` session, `hermes computer-use doctor`, the permissions status check and `hermes computer-use permissions grant`. No `/Applications` copy is needed, and a different-version one there is not used.
- macOS stale grants: `tccutil reset Accessibility com.trycua.driver`, `tccutil reset ScreenCapture com.trycua.driver`, then `hermes computer-use permissions grant`.
- The overlay cursor is cosmetic and disabled automatically on macOS, headless Linux / WSL2 / containers, and Linux X11; Wayland and Windows keep it.
- `cua-driver skills install` installs Cua's skill pack (`SKILL.md`, `MACOS.md`, `WINDOWS.md`, `LINUX.md`, `RECORDING.md`, `WEB_APPS.md`, `TESTS.md`); Hermes autodetection is a planned follow-up.
- On attachment-capable surfaces you can ask for a screenshot; the last 20 captures are kept and never sent automatically.
- v1.1.1: `action: "run_steps"` groups up to 16 ordinary inputs on one captured window; all steps and permissions are checked before the first input, a refusal or failure stops the sequence without rollback, and you should check the screen instead of replaying it.
- v1.1.1: on supported installations `computer_use` also runs short JavaScript programs (`shot()`, `live(function* () {...})` with up to four `yield refresh()` reads and 16 inputs, `bindApp()`, `find`, `verify`). The notebook has no host access to files, network or processes; keep no secrets in it. In a regular chat with `computer_use` enabled, ask Hermes to use the desktop.
- Source: https://hermesagent.com/docs/user-guide/features/computer-use (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- Screenshot eviction threshold: v0.22.2 documented a fixed limit of 20 image blocks or 24 MB per request; v0.23.1 uses 100 images when all images are at most 2000 px per side, else 20, plus the 24 MB budget.

## Related

- [Agent Screen (Bot Screen)](./bot-screen.md)
- [Browser](./browser.md)
- [Credential Vault](./credential-vault.md)
