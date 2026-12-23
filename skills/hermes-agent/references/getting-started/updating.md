# Updating & Uninstalling

Update Hermes Agent with the method matching the installation type, and uninstall it with `hermes uninstall`.

## Signature / Usage

Adapted (not in the official docs): commands collected from the page into one list, with short comments.

```bash
hermes update                          # managed source checkout
hermes update --check                  # preview only
hermes update --plan                   # read-only fleet preview
hermes update --set-channel main       # follow every commit on main
hermes update --set-channel stable     # back to releases only
hermes update --channel main           # one run against main; nothing saved
hermes update --branch release-candidate
hermes update --backup                 # full pre-update backup
hermes update --no-backup              # skip pre-update backup
hermes update --keep-stash             # never re-apply stashed local edits
hermes update --no-gateway-restart     # skip gateway restart/fleet verification
hermes update --switch-branch          # override update_in_place for one run
hermes update --yes                    # no prompts (scripts, cron)
hermes update --list-venv-holders      # list processes holding the Python environment; changes nothing

hermes --version
hermes uninstall
```

## Update Method by Installation

| Installation | Update method |
|---|---|
| Managed source checkout | `hermes update`, or the source-built desktop's update handoff |
| Windows sideload MSIX | The desktop Update control and Windows App Installer |
| Microsoft Store package | Microsoft Store updates |
| macOS bundled app | The desktop Update control, through `electron-updater` |
| Linux bundled AppImage | The desktop Update control, through `electron-updater` (`AppImageUpdater`) |
| Docker image | Pull the chosen image and recreate the container with the same data mount |
| Nix | Update the flake/profile and rebuild |
| Termux APT | `pkg update`, then `pkg upgrade hermes-agent` |

## Options / Props

Config keys (in `~/.hermes/config.yaml`):

| Name | Type | Description |
|------|------|-------------|
| `updates.check` | bool (default `true`) | `hermes config set updates.check false` disables passive CLI update notices and checks; `hermes update` / `--check` still work |
| `updates.pre_update_backup` | `quick` / `full` / `off` | Pre-update backup mode. Default `quick`. Legacy `true` = `full`, `false` = `off` |
| `updates.non_interactive_local_changes` | `stash` / `discard` | What non-interactive updates do with stashed local source edits. Default `stash` |
| `updates.parked_branch_strategy` | `update_in_place` | Merge `origin/main` into a deliberately custom branch instead of switching away |
| `updates.auto_switch_parked_branch` | bool | `false` disables auto-switch off a parked feature branch |
| `agent.restart_after_turn_timeout` | seconds (default 30 min) | Interval at which a gateway waiting to restart logs a warning naming the work it is still waiting on; live work is never interrupted on a timer (only `hermes update --force` stops it) |
| `update.installs` | per-install | Stores the chosen update channel, in the root `config.yaml` (shared across all agents using that checkout) |

## What Happens During an Update

For an admitted source checkout, `hermes update` runs:

1. Pre-update snapshot (per-agent `state-snapshots/`; best-effort)
2. Code update (configured branch or stable release tag, plus submodules); gateways from this install are paused first on Linux/macOS
3. Syntax validation before and after the move (the startup files the target lists in `pyproject.toml` `[tool.hermes] update-startup-files`), with auto-rollback to the pre-pull commit on failure
4. Dependency preparation through PM; incompatible plugins are moved from `plugins.enabled` to `plugins.disabled` (recorded under `plugins.disabled_by_update`, retried on later updates) rather than failing the update
5. Config migration (new options prompted)
6. Desktop rebuild (stage-and-swap) if the Desktop app was built from this checkout
7. Gateway auto-restart (each agent's gateway service definition that no longer matches the updated install is rewritten first; service-managed via systemd/launchd; manual gateways relaunched when mapped to an agent)
8. Multiplex migration for multi-agent installs when nothing blocks it

## Notes

- A source checkout of the official repository tracks the stable channel (latest published `vX.Y.Z` release, never draft, prerelease or canary). Forks and mirrors keep tracking `main`. `--set-channel stable` pins to the exact release commit even if older.
- `hermes update` does not rewrite package-owned application files. `hermes pm update` is a maintainer pin-update command, not an application updater. Image-managed (Docker), Nix- and apt-managed installs refuse (Docker via a provenance marker at `/etc/hermes/image-provenance.json`, exit code 2) and print the external update command, e.g. `docker pull nousresearch/hermes-agent:latest`.
- Stable and canary desktop bundles are separate applications (canary CLI command: `hermes-canary`). One-off commit bundles do not receive updates. Agents, configuration and sessions are shared under the same Hermes home; newer builds can change stored data older builds cannot read, so back up first.
- Gateways restart when idle: the running gateway keeps serving normally (new turns, background-process notices and background-subagent completions still run) and exits at the first moment no work is in flight (chat turns, cron jobs, API runs, background subagents, notify-watched background processes). Live work is never interrupted on a timer: every `agent.restart_after_turn_timeout` seconds the gateway logs a warning naming what it is still waiting on and keeps waiting. The updater's wait is bounded, the work is not: when it runs out on a gateway still doing work, the updater leaves it running and prints one line naming what it is doing; the gateway keeps its restart pending and its service starts it on the new code at its first idle moment (the fleet check lists it as `restart pending`, not stale); a gateway started by hand with `gateway run` exits the same way and needs starting again. `hermes gateway status` lists what the waiting gateway still holds. `hermes update --force` (Linux and macOS) skips the wait: each gateway is stopped at once and prints one `⏹ <gateway>: stopped by --force, interrupting N unit(s): …` line naming the chat turns, cron jobs and background delegations it was running (background delegations are interrupted as resumable); a gateway still alive about 12 seconds later is killed. If a stop still has not finished after the kill, the update stops before changing the checkout and names the unit or PID to check. A second `hermes update --force` cannot cut short an update already waiting (it holds the update lock). On Windows, `--force` also lets the update proceed when another `hermes.exe` is detected, and `--force-venv` mutates the venv while other processes hold it; neither is a normal update instruction.
- If the dependency sync fails after the checkout moved, paused gateways restart on the new code with the previous dependencies, and the update says so before restarting them; they stay on those dependencies until they restart, even after a later `hermes update` finishes the sync: run `hermes update` again, then `hermes gateway restart`. The pause never blocks an update, apart from the unfinished `--force` stop.
- Every update writes a receipt to `~/.hermes/logs/update_receipts/` (last 20 kept; `latest-update.json` points at the most recent update, `latest.json` names the newest receipt of any kind, a PM sync included). `--plan` and the fleet check query running gateways over their local control socket.
- Manually launched `hermes serve` / `hermes dashboard` backends are not restarted by the updater; reminders are kept in `serve_restart_pending/` and the owner must relaunch them.
- Interactive updates stash local source edits and ask whether to restore them. Desktop updates run `hermes update --keep-stash` and never auto-restore; the log prints the `git stash apply <ref>` command.
- `hermes update --yes` (`-y`) runs without stopping at any prompt: it applies the config migration but skips API-key entry (run `hermes config migrate` afterwards), skips the fork-upstream prompt without adding a remote, and handles local source changes like a non-interactive update (`updates.non_interactive_local_changes`).
- `hermes update --list-venv-holders` prints the processes the update would refuse on as a JSON list of `{pid, exe, argv, kind}` (`kind`: `gateway`, `backend`, `hermes:<subcommand>` or `python`) and exits `0` when the environment is free or `3` when holders are present, so a scheduled update can stop exactly those and retry. On Linux and macOS the list is always empty.
- Local commits on `main` are reset to `origin/main` after saving the old HEAD as `refs/hermes-update-backups/diverged-main-<stamp>-<sha>`. Keep patches on a custom branch with `updates.parked_branch_strategy: update_in_place`.
- `hermes update` ignores `SIGHUP`, mirrors output to `~/.hermes/logs/update.log`, and honors Ctrl-C (exit 130) and SIGTERM. No `screen` / `tmux` wrapper is needed.
- Hermes runs only on Python 3.14. `pip install .` or Homebrew/PyPI builds on Python 3.11-3.13 install no dependencies and are unsupported. A launcher pointing at a pre-migration venv is repaired by `hermes update` (or `python -m pm.cli install` from the checkout).
- A code checkout alone is not a data rollback; newer releases can migrate config or databases in ways older code cannot read. Use a coherent pre-update backup. Do not run Git or pip inside a signed app or immutable image.
- Git 2.53+ partial-clone fetch crash (`should_include_obj should only be called on existing objects`): `hermes update` marks packs with `.promisor` and retries; do not remove `remote.origin.promisor` / `partialclonefilter`. Treeless checkouts from late-September-2026 installers are converted once to blobless by `hermes update` (`git fetch --refetch --filter=blob:none`).
- Post-update validation: `git status --short`, `hermes doctor`, `hermes --version`, `hermes gateway status`, `hermes pm status`.
- You can also update from a messaging platform (Telegram, Discord, Slack, WhatsApp, Teams) by sending `/update`; the bot is briefly offline (typically 5-15 seconds).
- Nix is best-effort only; update with `nix flake update hermes-agent` or `nix profile upgrade hermes-agent`, roll back with `nix profile rollback`.
- Uninstall: review `hermes uninstall --dry-run` for source installs. Default removal can preserve config and data; `--full` also removes data; `--data` removes user data without deleting package-owned code. These are destructive, so back up first (`hermes backup`; `hermes profile export` packs one agent without credentials). every uninstall mode first checks `HERMES_HOME` and exits non-zero with the reason (nothing removed) when the directory is a filesystem root, your home folder or a folder above it, inside the installation directory, not a directory at all, or holds no Hermes state (a `config.yaml` Hermes wrote, a `state.db`, an `auth.json`, or the installer's `hermes-agent` checkout); `--data` leaves a small `.hermes-data-removed` file so a later `--full` or default uninstall still recognises the home it cleaned; `--full` refuses a `HERMES_HOME` that is itself a symlink; a full uninstall from the default agent keeps `profiles/` unless you agree to remove the named agents, and `--yes --full` never removes them. MSIX/Store use Windows Settings, macOS moves the app for your channel to Trash (`Hermes Agent.app` stable, `Hermes Agent Canary.app` canary, `Hermes.app` for a source-built desktop), and Docker / Nix / Termux use their own package manager.
- If you installed the gateway as a system service, stop it first: `hermes gateway stop` (Linux: `systemctl --user disable hermes-gateway`; macOS: `launchctl remove ai.hermes.gateway`). Manual uninstall removes the `~/.local/bin/hermes` launcher (`rm -f ~/.local/bin/hermes`) and the checkout directory. Do not delete `~/.hermes` by hand: it holds config, credentials, sessions, skills and memory. Use `hermes uninstall --dry-run` and then `--full` / `--data` after `hermes backup`.
- The installers (`install.sh`, `install.ps1`, Hermes-Setup) put a new install on the latest stable release. Re-running one over an install that never chose a channel moves it onto that release only when the release descends from its checkout; any other checkout stays put and `hermes update` decides (it refuses a release that predates the session stores the checkout already uses). Over an install that chose a channel other than `main`, a rerun keeps the checkout. To install the tip of `main`, pass `--channel main` (`-Channel main` for `install.ps1`, or `HERMES_INSTALL_CHANNEL=main` before the PowerShell one-liner); the choice is saved like `hermes update --set-channel main`. An explicit `--commit` pin still applies.
- `hermes update` stops with "This Hermes checkout's git data is damaged" (`not a git repository`) when `.git` exists but git rejects it (lost or empty `HEAD`, `.git` file pointing at a missing folder). Gateways the update paused restart on the unchanged code. Re-run the installer (the error prints the exact command; a checkout in a non-default location needs `--dir <path>` / `-InstallDir <path>` again): it moves the damaged checkout aside as `hermes-agent.broken-<timestamp>` (nothing deleted) and clones fresh; config and sessions live outside the checkout and are kept. Delete the `.broken-*` folder once Hermes works.
- Hermes keeps the git commit-graph current itself: each `hermes update` (after the new code is in place) and each `hermes -w` launch refreshes a missing or day-old graph in the background at most once every 6 hours (`git commit-graph write --reachable --split --no-changed-paths`, never downloads trees); a write still running after 10 minutes is stopped. A repo with `core.commitGraph=false` is left without one. Stale `commit-graph.lock` / `multi-pack-index.lock` files older than 10 minutes are swept like `index.lock` when no git process is running.
- Source: https://hermesagent.com/docs/getting-started/updating (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Bundled desktop updates

- Packaged desktop bundles require macOS 13 Ventura or later on Apple Silicon (`arm64`, `Hermes Agent.app`), Windows 11 22H2 or later (`10.0.22621.0`), x64 or ARM64 (Microsoft Store and `.appinstaller` MSIX), or a Linux AppImage on Ubuntu 22.04 / Debian 12 (`glibc 2.35+`) for `x86_64` (CUDA/ROCm local inference engines need `glibc 2.38+`) or Ubuntu 24.04 / Debian 13 (`glibc 2.39+`) for `arm64`. Intel Macs, macOS 12 or earlier, and older/musl Linux use the CLI / source installer (`install.sh`); Windows 10 and Windows 11 earlier than 22H2 use `install.ps1` or WSL2.
- Windows apply downloads the `.appinstaller` descriptor and stages the MSIX package before stopping app-owned backends, then hands off to Windows to register and relaunch the updated version; a detached waiter attempts automatic relaunch after the package version changes and a waiter-registration failure produces a manual-reopen warning.
- Background pre-staging: on Linux AppImage, macOS Squirrel/Zip and Windows `.appinstaller` MSIX installs, Hermes pre-downloads and pre-stages available updates in the background by default while the app stays interactive, never restarting on its own; once staging finishes the update button switches from Update now to Restart to update. Microsoft Store installs and source checkouts do not use it. Opt out with Settings → About → Prepare updates in the background, or `"backgroundPrestage": false` in `updates.json` inside the Desktop app's Electron `userData` folder (defaults to `true` when omitted).
- macOS apply downloads the signed ZIP update and waits for Squirrel.Mac to accept the signed app before stopping backends; only that apply flow requests install and relaunch, an ordinary quit does not install a pending download, and download or verification failures leave backends running.
- Linux AppImage builds check their channel feed (`releases/linux/<channel>/<channel>-linux{,-arm64}.yml`) through `electron-updater` (`AppImageUpdater`). Apply first checks that the AppImage's folder is writable; if not it stops and asks you to download the new AppImage and replace the file yourself. Otherwise it downloads the update (a differential download against the embedded blockmap when the feed entry lists its `blockMapSize`, else, or if that fails, the full image), stops app-owned backends, moves the new AppImage into the same folder and relaunches into the new version (which, from its FUSE mount, unpacks its `agent-payload` into a new `$XDG_DATA_HOME/hermes/bundles/<version>-<commit>-<build time>/` directory and updates CLI links). A versioned file name such as `HermesBundled-<version>-linux-x86_64.AppImage` gives way to the new version's file name and the old file is removed once the new one is in place; a name without a version number is kept. Local builds without a baked feed URL are replaced externally.
- Approximate sizes (they change between releases): macOS fresh DMG ~948 MB, update ZIP ~983 MB in full, then Squirrel.Mac unpack, signature verification and bundle swap take roughly 50 seconds on Apple Silicon (measured on an M4 Mac); Windows full MSIX ~1.89 GB (ARM64) to ~2.86 GB (x64), with only the host architecture downloaded and differential block updates between releases; Linux AppImage ~1.88 GiB (`x86_64`) and ~1.72 GiB (`arm64`), with in-app updates downloading only changed blocks via HTTP range requests when the feed entry lists `blockMapSize`.

### Migration (v0.22 -> v0.23): gateway-owned session runtime

v1.0.0 wording: the docs now say "agent chat" where v0.23.1 said "Bot Chat" in this section (the `bot-chat` delivery target and `cron/bot_chat_pending/` path are unchanged).

- One gateway per host now owns every local session (CLI, TUI, Desktop, API, ACP, cron, agent chat). `cron.bot_chat_delivery_timeout_seconds` is retired; config migration v51 removes the key with a one-time note. In v0.23, without a running gateway an agent chat delivery is recorded `delivery_failed` and not redelivered automatically; v1.0.0 changed this: with the gateway not running, the output is parked in `cron/bot_chat_pending/` and a later scheduler tick hands it over once (see the Cron page).
- Legacy agent chat pending records (`cron/bot_chat_pending/*.json`) are handed to the target's live owner on later scheduler ticks; a `claimed` record is never resent.
- Work interrupted by the cutover restart is never replayed: a mid-turn (`started`) input and any running managed worker become `unknown`, and queued inputs wait. Inspect the session, then acknowledge with `/discard <admission_id>` in `hermes chat` (or the Desktop/TUI equivalent), or `hermes sessions discard <session> --yes` from a script.
- Rolling back is unsupported once the new gateway has written `state.db`: `hermes update` refuses a target that predates the gateway runtime while any agent's `state.db` holds gateway runtime history; an older release run on the upgraded store cannot delete or prune such sessions (`Refused to delete a session that has gateway runtime history`); a running gateway moved back to such a release stops itself within about 30 seconds. A gateway starting on a store that a newer release marked as holding work it cannot read refuses to take the store over before it recovers, replays or runs any of that work: for the launch profile the boot fails with `incompatible_saved_state` and names the blocking features; a served secondary profile is parked and the others are served. Go back to the newer release to finish or cancel that work, or restore the pre-update state. To go back: `hermes gateway stop`, check out the older release, then restore the newest pre-update snapshot (`/backup snapshot restore <id>`) or a full backup taken with `hermes update --backup` (`hermes import <backup.zip>`). Quick snapshots skip a `state.db` larger than 1 GiB. Sessions created after the update are not in that snapshot.

## Related

- [Installation](./installation.md)
- [Platform Support](./platform-support.md)
- [Nix & NixOS Setup](./nix-setup.md)
- [Android / Termux](./termux.md)
