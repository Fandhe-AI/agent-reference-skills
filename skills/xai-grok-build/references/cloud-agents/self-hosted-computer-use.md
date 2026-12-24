---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/computer-use
---

# Computer use and desktop sharing

Computer use lets an agent on a Self-Hosted Machines worker click, type, take screenshots, and drive applications with a UI (and a browser when Chrome or Chromium is installed), on macOS, Linux, and x64 Windows workers for both My Machines and pools. Desktop sharing lets authorized viewers watch or take control of a Linux agent desktop from Grok Build.

## Signature / Usage

Worker flags go before `start`:

```bash
cursor-agent worker --computer-use start
```

Pool workers take the same flag:

```bash
cursor-agent worker --pool gpu --computer-use start
```

macOS, named worker and pool worker:

```bash
cursor-agent worker --computer-use --name "build-mac-01" start
```

```bash
cursor-agent worker --pool --computer-use start
```

Verify the install (macOS: reports whether Cursor Computer Use is installed; Linux: checks binaries and display):

```bash
cursor-agent worker debug
```

Read the code requirement for an MDM profile:

```bash
codesign -d -r - ~/.cursor/cursor-computer-use/Cursor\ Computer\ Use.app
```

Linux dependencies, installed on each Linux worker (Grok Build does not install system packages for you):

```bash
sudo apt-get install -y --no-install-recommends \
  dbus-x11 ffmpeg tigervnc-standalone-server \
  x11-utils x11-xserver-utils xdotool xfce4
```

Windows worker, started from PowerShell on the signed-in desktop (not as administrator; use `cursor-agent.cmd`, since PowerShell can refuse the bare name; add `--pool` for a pool worker):

```powershell
cursor-agent.cmd worker --computer-use --name "win-desktop-01" start --verbose
```

Linux display selection and desktop sharing:

```bash
# Reuse a desktop you already run
cursor-agent worker --computer-use --display :0 start

# Let the worker create a managed desktop (headless machines)
cursor-agent worker --computer-use start
```

```bash
cursor-agent worker --computer-use --share-desktop start
```

## Options / Props

MDM (Privacy Preferences Policy Control) support:

| Permission | Profile support | What to do |
|---|---|---|
| Accessibility | A profile can allow it silently on most macOS versions. Apple deprecates silent allow for Accessibility starting with macOS 26.2. | Set `Allowed` for `co.anysphere.cursor-computer-use` under the `Accessibility` service. On macOS 26.2 and later, plan for a user to approve it in System Settings. |
| Screen Recording | A profile can't allow it. Apple requires a person to approve it in System Settings. | Set `AllowStandardUserToSetSystemService` for `co.anysphere.cursor-computer-use` under the `ScreenCapture` service so a standard (non-admin) user can approve it without an administrator password. |

Display resolution order on Linux: (1) `--display <display>` requires an existing X11 display, for example `:0`, and worker start fails if it isn't reachable; (2) an inherited reachable `DISPLAY`; (3) a managed TigerVNC desktop running an Xfce session (needs `tigervnc-standalone-server` and `xfce4`).

`--share-desktop` mode (optional): `view` or `view_and_control`.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/computer-use (retrieved 2026-12-24)
- Use `cursor-agent worker` (installed from `https://cursor.com/install`) and run `cursor-agent update` first. `grok worker` doesn't always accept `--computer-use`, `--display`, or `--share-desktop`.
- Both features are explicit opt-ins, never enabled by the server. On Enterprise teams an admin can turn computer use off with the **Computer Use** switch under **MCP Configuration** in team settings (on by default); while off, or while all MCP servers are disabled for the team, agents start without computer use even with `--computer-use`.
- macOS: runs through **Cursor Computer Use**, a helper app the CLI manages. The first `cursor-agent worker --computer-use start` downloads it from `downloads.cursor.com` to `~/.cursor/cursor-computer-use/Cursor Computer Use.app` if missing. Bundle identifier `co.anysphere.cursor-computer-use`, Apple Team ID `DCNK4UB866`; different from **Cursor Agent Helper** (`co.anysphere.cursor.agent-helper`), which `--share-desktop` uses. It needs a signed-in GUI session of the worker's user (`--display` and virtual displays are Linux only). It needs **Accessibility** and **Screen Recording**; the worker doesn't check or request them, so clicks and screenshots fail until granted. Open System Settings → Privacy & Security and grant to **Cursor Computer Use** (not Terminal, your shell, or the Grok Build app); restart the worker if macOS asks you to quit and reopen. The report from `cursor-agent worker debug` does not report permission state; test with a screenshot task.
- macOS 15 (Sequoia) and later periodically ask the logged-in user to re-confirm Screen Recording ("Allow For One Month"); approve it and run `cursor-agent worker debug` again.
- Grant as the worker's user; keep a desktop session alive (automatic login, display awake in **System Settings → Lock Screen** and **Energy**); let the CLI manage the app (don't copy, re-sign, or rebuild it); re-test after a macOS upgrade or CLI update. Don't edit the macOS privacy database or disable System Integrity Protection.
- To use a bundle you deploy with MDM or imaging, set `CUA_SERVICE_APP` in the environment of the worker process (for example the launchd plist) to the `.app` path. Grants follow the app's signing identity and install location. Grok Build doesn't ship a `.mobileconfig`; each payload entry needs the bundle identifier, Team ID, and code requirement.
- Fleets: grant once on a template Mac, verify with a screenshot and click task, snapshot, and start workers from the image with `--computer-use` under `launchd`. Re-grant and re-snapshot after a CLI update changes the signing identity, a different macOS user, or a macOS major upgrade.
- Linux: `xdotool`, `ffmpeg`, and the X11 utilities are always required; `tigervnc-standalone-server` and `xfce4` are needed when the worker creates a desktop itself. Install Chrome or Chromium (optional, recommended) for browser computer use. For pools, bake packages into the worker image. Grok Build does not install system packages for you.
- Windows: x64 only (an arm64 worker starts without computer use). Requires Windows 10 version 2004 or later, Windows 11, or Windows Server 2022 or later; `cursor-agent` `2026.12.04` or later (`cursor-agent.cmd --version`); a signed-in desktop that stays unlocked and connected (SSH sessions, Windows services, and containers have no desktop; computer-use calls are refused while locked or disconnected); Git for Windows with Git Bash; outbound HTTPS to `downloads.cursor.com` (the helper installs without administrator rights). No permissions to grant. Wait for `Computer use enabled (--computer-use)` (printed with `--verbose`) before starting an agent; earlier agents have no computer-use tools.
- Windows safety: the agent drives the worker user's own session on the primary monitor; screenshots are sent to Grok Build and saved in `%TEMP%\computer-use`, and windows, clipboard, and browser sign-ins carry over between agents, so use a dedicated machine or VM and Windows account. A bottom bar has a stop button (or Ctrl+Alt+Esc while the agent isn't typing) that pauses computer use only (shell commands still run; only the resume button lifts it); screenshot-only tasks show no bar. It can't drive the lock screen, UAC prompts, or administrator windows; one desktop task runs at a time; `--share-desktop`, `--display`, and screen recording aren't available.
- Windows lockdown: allow `cursor-cua-sidecar.exe` (signed "Anysphere, Inc.") in antivirus, AppLocker, or WDAC; Smart App Control blocks the CLI (don't turn it off to try computer use: it can't be turned back on); a Group Policy that disables PowerShell script execution or allows only signed scripts stops the worker. Verify with `cursor-agent.cmd worker --computer-use debug` (`Ready`, `Session`, `Sidecar`).
- WSL: in WSL 2 on x64, a `--computer-use` worker without `--display` drives the Windows desktop (start it as `cursor-agent` from a WSL terminal on the signed-in desktop and keep it open); pass `--display` to drive a Linux desktop inside WSL; on arm64 or WSL 1 without `--display` it starts without computer use.
- Desktop sharing works on Linux and macOS (not Windows). `view` lets viewers watch but not take control; `view_and_control` allows **Take control**. Linux defaults to `view_and_control`: it shares an isolated agent desktop the worker creates (needs `tigervnc-standalone-server`), a fail-closed input filter enforces control, and clipboard transfer stays blocked. macOS defaults to `view` because it shares the machine's real desktop (the login session of the worker's user); pass `--share-desktop view_and_control` to let viewers drive it. The worker installs **Cursor Agent Helper** from `downloads.cursor.com`; grant it **Screen Recording** (and **Accessibility** for `view_and_control`); needs a signed-in unlocked desktop; `--computer-use` isn't required. Pixels leave the machine only through the worker's outbound connection.
- FAQ: Mac screenshots or clicks failing means the permissions are missing (check `downloads.cursor.com` reachability if the install failed); granting to Terminal or Cursor Agent Helper does nothing; MDM can't grant Screen Recording; the Grok Build desktop app isn't needed on macOS workers.

## Related

- [self-hosted.md](./self-hosted.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)
- [self-hosted-pool.md](./self-hosted-pool.md)
- [capabilities.md](./capabilities.md)
