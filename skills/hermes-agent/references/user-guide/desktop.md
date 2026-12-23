# Hermes Desktop & Webapp

The native Hermes desktop app (Electron shell plus React chat surface; also served to browsers as the Webapp) built around the same agent as the CLI and gateway: same config, API keys, sessions, skills, and memory. Runs on macOS (Apple Silicon), Windows, and Linux.

## Signature / Usage

```bash
hermes desktop
```

Launch flags:

| Flag | Description |
| --- | --- |
| `--skip-build` | Skip pnpm install/package and launch the existing unpacked app from `apps/desktop/release` |
| `--force-build` | Force a full rebuild even if the content stamp matches |
| `--build-only` | Build the desktop app but do not launch it (used by `hermes update`) |
| `--source` | Launch via `electron .` against `apps/desktop/dist` instead of the packaged app |
| `--cwd PATH` | Initial project directory for desktop chat sessions (sets `HERMES_DESKTOP_CWD`) |
| `--hermes-root PATH` | Override the Hermes source root the app uses (sets `HERMES_DESKTOP_HERMES_ROOT`) |
| `--ignore-existing` | Skip the installed Hermes runtime so no local backend starts; offer connect or install |
| `--fake-boot` | Enable deterministic boot delays for validating the startup UI |
| `--install-apparmor-profile` | Linux (Ubuntu 23.10+): opt-in AppArmor profile under `/etc/apparmor.d/` (sudo) granting user namespaces to this app's path; alternative to the setuid `chrome-sandbox` helper |

Webapp (the Desktop workspace served to a normal browser by the gateway; not the Web Dashboard):

```bash
hermes webapp
```

| Command / key | Description |
| --- | --- |
| `hermes webapp` | Turns `webapp.enabled` on if it is off, builds the bundle if out of date, starts or restarts the gateway if needed, opens a one-use sign-in link (works once, within 60 s) at `http://127.0.0.1:9120` by default |
| `hermes webapp register [--lan \| --public-url <url>]` | Register Nous Portal sign-in for the LAN address or a public HTTPS address (also sets `webapp.public_url`) |
| `hermes webapp password --username <name> [--password-stdin]` | Set username/password sign-in (trusted LAN / VPN); then e.g. `hermes webapp --host 0.0.0.0` |
| `hermes webapp --host 0.0.0.0` | Serve beyond loopback; turns on the Webapp sign-in gate, which refuses to serve remotely until a sign-in provider is configured |
| `hermes webapp --no-open` | Print the one-use link instead of opening a browser (SSH, BSDs / illumos, WSL print it automatically) |
| `hermes webapp --status` | Whether the gateway serves the Webapp and, if not, why |
| `hermes webapp --sign-out` | Sign out every tab at once (also every browser signed in with a dashboard account behind the sign-in gate) |
| `hermes webapp --build-only` / `--force-build` | Build the bundle (installs its npm dependencies even with lazy installs disabled) |
| `hermes -p <profile> webapp` | Open the Webapp on a named agent (agents served by the default gateway share its Webapp) |
| `webapp.enabled` / `webapp.host` / `webapp.port` / `webapp.public_url` | Enable, bind host (`0.0.0.0` requires the Webapp sign-in gate), port (default 9120), and HTTPS address behind a same-machine proxy or tunnel (requires sign-in) |
| `hermes sessions adopt` | Adopt chats written before the gateway owned sessions so the browser can continue them |

## Options / Props

`config.yaml` keys read by the app:

| Key | Description |
| --- | --- |
| `desktop.repo_scan_enabled` / `repo_scan_roots` / `repo_scan_exclude_paths` | Control discovery of local Git repositories for the Projects sidebar (default: bounded scan of the home directory) |
| `desktop.font_family` / `terminal.font_family` | Chat font and embedded terminal font (per profile) |
| `desktop.electron_flags` | Extra Chromium switches applied at launch |
| `desktop.renderer_max_old_space_mb` | V8 heap ceiling for the chat renderer; `0` = Chromium default |
| `desktop.ozone_platform_hint` | `x11` runs the app under XWayland (restores always-on-top on some compositors) |
| `desktop.manage_launcher_entry` | `false` stops `hermes desktop` rewriting an existing Linux `.desktop` entry |
| `desktop.ssh_path` | Windows: explicit SSH client path |
| `desktop.macos_signing_identity` | macOS: certificate used to re-sign locally built apps |
| `display.show_reasoning` / `display.resume_last_session` | Reasoning Blocks and Reopen Last Chat on Launch settings |

```yaml
desktop:
  repo_scan_enabled: true
  repo_scan_roots: []
  repo_scan_exclude_paths: []
```

```yaml
desktop:
  electron_flags:
    - "--ozone-platform=x11"
    - "--js-flags=--expose-gc"
  renderer_max_old_space_mb: 2048
```

## Notes

- Interfaces sharing one agent: Desktop app, Webapp (`hermes webapp`, the Desktop workspace served by the gateway to a browser; the replacement for the deprecated Web Dashboard), CLI (`hermes`) and TUI (`hermes --tui`), and the deprecated Web Dashboard (`hermes dashboard`, slated for removal). Sessions started in one resume in the others.
- In-app Browser permissions (v1.0.2): pages get video fullscreen and can write to the clipboard (a site's own **Copy** buttons work), but their requests for notifications, location, camera, microphone or reading your clipboard are refused; link-title lookups and remote-gateway sign-in windows get no browser permissions. Open a site in your system browser when it needs any of these.
- Local HTML previews (v1.0.2) stay in their folder: a local `.html` page can load stylesheets, scripts, images and `fetch` data from its own folder and subfolders only; files elsewhere, and credential files such as `.env` or SSH keys even inside that folder, are refused. A page opened straight from your home folder, a temp folder, a filesystem or drive root, or from anywhere inside the Hermes home or a profile home loads only itself, so a multi-file page must live outside the Hermes home and every profile home (a linked profile counts as inside). Local pages cannot start web workers. Opening another local file as the page (address bar, link, agent) still works.
- Features: streaming chat with tool activity, right-hand preview rail, in-app browser **Annotate** comment mode, composer history and queue editing, conversation timeline rail, find in page (Cmd/Ctrl+F), status bar (per-session YOLO toggle, context-usage meter, optional cache hit rate and tokens/s), model picker in the composer (sticky UI state that never overwrites the profile default; default is set in Settings -> Model), file browser, Artifacts gallery, tabs / multiple windows / panes, Interface mode (Advanced default, Simple chat-first), minimize to tray, terminal pane (Ctrl+`), live Subagents frame (Steer / Stop), Git review pane (Cmd/Ctrl+G) and worktrees (Cmd/Ctrl+Shift+B), Memory Graph (`/journey`), Quick Entry (default Ctrl/Cmd+Shift+Space), voice, HUD mode (Cmd/Ctrl+Shift+H), command palette (Cmd/Ctrl+K or P), rebindable shortcuts (Cmd/Ctrl+/), UI language switcher, profile export/import.
- Settings: Providers pane (Applies to scope for profiles, Custom Endpoints with API Mode Auto-detect / Chat Completions / Responses API / Anthropic Messages, saved as `providers.<id>.api_mode`), Keep computer awake, per-task auxiliary reasoning effort, VS Code Marketplace themes. With two or more profiles an **Applies to** chip row selects which agent edits target.
- The Agents view (formerly Bot Mode) is built in and on by default in Desktop and the Webapp (see bot-mode.md). The machine registry (formerly the gateway registry, Settings -> Machines) and `@name-device` handles are in multi-connection-desktop.md.
- Setup guide (v1.0.0): with **Redesigned interface** on, first-run setup is a guide (appearance and optional metrics, then a model-connection check; a working provider is retained, or choose the free model / connect your own). It resumes after reload; Finish opens an ordinary chat draft; **Settings -> Advanced -> Run again** revisits it unless an administrator disabled it; turning the redesign off restores the classic conversational setup. First-run progress (`onboarding.run`, `onboarding.step`) lives in the root/default agent's `config.yaml`.
- Agent workspace (v1.0.0): the redesigned workspace is the default for new and existing installs: a global navigation rail (Chats, Agent settings, Capabilities, Library (Artifacts), Routines, plus enabled plugin pages) beside New session, Pinned chats, and chats nested under machine-grouped agents. Clicking an agent's name or avatar opens its Bot Chat; its settings action configures it. Saved skins and light/dark/system appearance apply independently. Recovery: turn off **Settings -> Appearance -> Redesigned interface**, use **Switch back to classic** / **Start in classic** on the crash / boot-failure screen, open the Webapp with `?shell=classic`, or as a last resort set `"hermes.desktop.agentShell.v1": "false"` in `~/.hermes/ui-preferences.json`. The redesigned composer places model and reasoning controls above the input; the machine status menu reports connection and inference readiness separately.
- Webapp access (v1.0.0): binding beyond loopback (`0.0.0.0`, `::`, a LAN / Tailscale IP) or setting `webapp.public_url` turns on the Webapp sign-in gate (see Webapp Authentication). With the gate active `hermes webapp` opens, in order: `webapp.public_url`; the configured `webapp.host` IP; on a wildcard LAN bind the LAN address registered by `hermes webapp register` or Web Access -> Start while it still matches this machine's IP and `webapp.port`; else `127.0.0.1:<port>`. Behind a same-machine proxy keep `webapp.host` on `127.0.0.1` and set `webapp.public_url`. `hermes webapp --sign-out` closes all Webapp sockets (including Agent Screen viewers), invalidates one-use links, and signs out every browser that authenticated through the gate. The Webapp's **Settings -> Machines** has the same saved connections list as the native app; the browser talks only to the machine serving the page.
- How it works: the React renderer talks to the profile's gateway. On first use of a local profile the app runs `hermes gateway ensure`, which attaches to the gateway serving that profile or starts it (an installed systemd/launchd service where one exists, otherwise a detached daemon; `ensure` never installs a service). One gateway per host serves every profile unless a profile is marked `gateway.standalone: true`; Desktop dials `/api/ws` with one-use tickets, the same process `hermes chat`, the TUI and messaging use. The gateway keeps running after you quit and has no idle shutdown (`hermes gateway stop` or the Settings gateway controls stop it). The app needs no separate `hermes serve` process and never requires the web dashboard. Bundled apps use their included backend; otherwise resolution honours `HERMES_DESKTOP_HERMES_ROOT`, the development checkout, `HERMES_DESKTOP_HERMES`, then a managed install. Runtime lives in `HERMES_HOME` (`~/.hermes`, or `%LOCALAPPDATA%\hermes` on Windows).
- Remote backend (v1.0.0): the remote backend is the Hermes gateway running on the remote machine with the Webapp listener enabled (default port `9120`); keep it running in the background via Desktop (Settings → System → Startup → Run Hermes in the background at login) or the CLI: `hermes gateway status` to check, `hermes gateway install` if not yet installed (v1.0.8). From the CLI, `hermes webapp --host 127.0.0.1 --port 9120 --no-open` keeps the Webapp on loopback behind a tunnel or TLS proxy, and `hermes webapp --status` confirms it is serving. Legacy standalone `hermes serve` processes (port `9119`) are deprecated and use the same sign-in settings. Prefer OAuth (Nous Portal via `hermes webapp register`, or self-hosted OIDC) beyond a trusted network; username/password (`hermes webapp password --username admin`, or `HERMES_DASHBOARD_BASIC_AUTH_USERNAME` / `_PASSWORD_HASH` or `_PASSWORD` / `_SECRET` in `~/.hermes/.env`, mode 0600) is for LAN/VPN only. In the app: Settings -> Machines -> Primary machine -> Connection mode -> Remote machine (URL, Sign in, Save and reconnect), or `HERMES_DESKTOP_REMOTE_URL`. Connection modes are Local, Remote machine and Hermes Cloud (see Desktop Native Sign-In, Hermes Cloud). Hermes Cloud sign-in is the alternative connection mode. Token storage: the v0.23.1 page says the saved-connection list and its credentials live in the Hermes home (`gateway-connections.json` and `gateway-connection-tokens.json`), owner-only (0600), secrets as plain text, shared by the native app and the Webapp, and the OS keychain option does not apply to them (v0.22.2 said tokens were stored encrypted with the OS keyring).
- Updating: background check uses `GITHUB_TOKEN`, then `GH_TOKEN`, then `gh auth token`, then anonymous (60 requests/hour per network address). Update affordances update the connected backend, other eligible registered gateways (Hermes Cloud skipped), and the app last. Build output streams to the profile's `logs/update.log`.
- Uninstall (Settings -> About -> Danger zone): `hermes uninstall --gui` (GUI only), `hermes uninstall` (GUI + agent, keep data), `hermes uninstall --full`; preview with `hermes uninstall --gui --dry-run`. Hidden for Nix and other externally owned installs.
- Plugins: a desktop plugin is one ESM file at `$HERMES_HOME/desktop-plugins/<id>/plugin.js`, hot-reloaded; managed in Capabilities -> Plugins (Desktop column and Agent column). Plugins are not sandboxed; load only reviewed files.
- Troubleshooting: **Reconnect gateway** in the status bar gateway menu; boot logs in `HERMES_HOME/logs/desktop.log` (`hermes logs gui -f`); Linux Chromium errors in `desktop-chromium.log`; failed turns show an error card naming the failing layer with Retry / Switch provider / Open logs / Send diagnostics / Copy error details; SSH changed-host-key: `ssh-keygen -R <host>`; Electron download stuck: set `ELECTRON_MIRROR`; npm mirror keys go in `$HERMES_HOME/npmrc`; damaged Python deps: `hermes pm repair`; rebuild with `hermes desktop --build-only --force-build`.
- macOS permissions: grant Full Disk Access to the terminal and Hermes.app; for a stable certificate-anchored identity run `hermes desktop --setup-tcc-identity` (or `--identity <name>`); reset a stuck prompt with `tccutil reset <Service> com.nousresearch.hermes`.
- Building from source: `pnpm install` at repo root, then in `apps/desktop` `pnpm run dev`, `pnpm run dist:mac` / `dist:win` / `dist:linux`, `pnpm run pack`. On Windows x64 the first `pnpm run dev` fetches `get-windows`' native binding (retry next time if it fails or takes over two minutes; mirror/proxy only from the environment `npm_config_node_get_windows_binary_host_mirror`, `HTTP_PROXY` or `npm_config_proxy`, not `.npmrc`). The `$HERMES_HOME/npmrc` file is applied to every updater dependency install and build as `NPM_CONFIG_USERCONFIG` (pnpm reads registry and auth from it); credentials, scoped keys, `otp`, `key`, `cert` are never handed to install scripts; when present it replaces `~/.npmrc` for those builds (not merged).
- Webapp: sign-in link is one-use within 60 s; a fresh tab or bare URL shows instructions. A signed-in Webapp user can run arbitrary commands as the OS account running Hermes, so never expose it without a sign-in provider (prefer SSH tunnel / Tailscale / VPN). Plain HTTP on a non-loopback address disables the bot screen viewer, microphone, clipboard reads and notifications. Limits: 16 MiB per staged file; Save Image 25 MiB / 30 s. Terminal rail: detached shells kept 15 minutes, up to 16 host terminals, 1 MiB output replay; SSH gateway terminals run a login shell over the SSH transport. Settings -> Gateways in the Webapp shares the native app's saved-connection list (`gateway-connections.json`). **Settings -> Web Access** (native app, local connection only) turns the Webapp on for other devices behind Nous sign-in (**Start** builds, registers the sign-in address, saves `webapp:` settings and restarts the gateway). Webapp also loads host desktop plugins from `desktop-plugins/` and supports Install (refuses plugin folders with symlinks or larger than 64 MB).
- Display preferences (theme, density, sidebar, status-bar, sounds, keybinds, saved layouts, model-picker favourites, seen tips) live once per computer in `ui-preferences.json` in the root Hermes home, shared by the native app and every Webapp browser; credentials, sign-ins, drafts and per-window state are never written to it.
- v1.0.3: a `hermes serve` backend and the gateway's own listener also serve their host terminal, to the same callers the listener already authorizes (signed-in callers behind the sign-in gate, or local callers on a loopback bind); an unauthenticated `--insecure` bind opens none. Native Desktop uses this for terminals on URL and Cloud machines (v1.0.2 said a plain `serve` or gateway listener does not expose host shells and the remote had to provide the Webapp host-terminal service).
- Other 0.23 behavior: the composer queue lives on the gateway and survives restarts; a turn lost mid-restart shows **Turn lost during restart** with **Discard** (CLI `/discard <admission_id>`); **Restore image draft** restores an unacknowledged image message; Settings -> Model -> Main model needs **Apply**, and **Settings -> Model -> Subagents** sets a delegated agent's provider, model, turn limit, concurrency, timeout and reasoning effort (**Inherit from main agent**, **Custom model (use parent credentials)**, **Direct endpoint override**); each terminal tab runs on the gateway it was opened on (**This device** or an SSH gateway). On Ubuntu 23.10+ `hermes desktop` uses Chromium's setuid `chrome-sandbox` helper (recommended, asks `sudo` after each rebuild); if that fails it starts with `--no-sandbox`. `--install-apparmor-profile` grants user namespaces to the app path, which is roughly equivalent to disabling the restriction for your account when the path is user-writable.
- Saved connections are imported once (including the Webapp's shared list); old user-data files are never read again, so a removed connection stays removed.

```bash
hermes logs gui -f
```
- Source: https://hermesagent.com/docs/user-guide/desktop (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): Desktop no longer launches a private `hermes serve` backend per app; it attaches to the host gateway through `hermes gateway ensure` (v0.22.2: headless `hermes serve`, with fallback to `dashboard --no-open` for older runtimes). The desktop build and dev commands move from `npm` to `pnpm`.
- Migration (v0.22 -> v0.23): saved gateway tokens are no longer described as OS-keyring encrypted; they are plain-text owner-only files in the Hermes home.

### v1.0.8 additions

- Remote access: keep the Webapp on loopback `127.0.0.1:9120` behind Tailscale Serve or Cloudflare Tunnel (or a TLS reverse proxy) with Nous Portal OAuth; never port-forward `9120` without TLS. Username/password auth is a discouraged last resort for offline or isolated LANs. A signed-in remote backend can read and write `.env` and run agent commands.
- Register the URL in **Settings → Providers** plus **Settings → Machines → Web access → My own URL**, or with `hermes auth add nous` and `hermes webapp register --public-url https://<your-hostname>`.
- The Webapp listener also serves the host terminal to the same callers it already authorizes.
- New UI: suggested next prompt (Tab / → to accept, never sent for you), mark chat as read/unread, Markdown report export, interactive HTML preview (isolated frame; external scripts, API requests, pop-ups and form submissions blocked), **Window…** capture attached to a prompt (Linux needs X11 or XWayland, `xprop`, `xwininfo`), Pinned split resizing, project reordering.
- Local `.html` previews load only files in their own folder and subfolders; credential files such as `.env` or SSH keys are refused.
- While disconnected, drafts and attachments are kept and nothing is sent automatically.

## Related

- [bot-mode.md](./bot-mode.md)
- [multi-connection-desktop.md](./multi-connection-desktop.md)
- [profiles.md](./profiles.md)
- [windows-native.md](./windows-native.md)
