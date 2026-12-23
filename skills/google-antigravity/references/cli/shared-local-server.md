---
source: https://antigravity.google/docs/cli/agent-view#shared-local-cli-server
---

# Shared local CLI server

The persistent local server (`agy server`) behind Agent View, plus Remote Agents sessions and related settings.

## Signature / Usage

### Shared local CLI server

By default, a bare `agy` command starts a standalone process with its own embedded local server, so closing the terminal or dropping an SSH connection stops any turn in progress. The **shared local CLI server** (`agy server`) runs one persistent background server bound to loopback (`127.0.0.1`) on macOS, Linux, and Windows so multiple terminals and Agent View share live state and keep background work alive. It uses the CLI’s own data directory (`~/.gemini/antigravity-cli`) and runs separately from the Antigravity App.

When Agent View is attached to a shared server, its header shows a `● server` badge next to **Agent View** (or `● remote-control` when attached to a Remote Control daemon).

How a session chooses between standalone and shared mode depends on how you launch it:

| Launch command or setting | Behavior |
| --- | --- |
| `agy` (with default `sharedServer: "off"`) | Starts a standalone session. |
| `agy agentview` (or `agy` with `agentViewOnStart: true`) | Attaches to a running shared server, or starts one in the background if none is running. Falls back to standalone with a warning if startup fails (except on an incompatible protocol version). |
| `agy --server` | Attaches to an already-running shared server. Exits with an error if no server is running, or if the server is unreachable or unauthenticated. |
| `agy --no-server` or `agy --no-server agentview` | Forces a standalone session without attaching to or starting a shared server. Cannot be combined with `--server`. |
| `agy` with `sharedServer: "attach"` | Attaches when a shared server is already running; otherwise starts standalone. |
| `agy` with `sharedServer: "auto-start"` | Attaches to a running shared server, or starts one in the background when inactive (falling back to standalone on error). |

The shared server is supported for interactive local sessions signed in with saved CLI credentials (run `agy login` first if you aren’t signed in or your credentials expired). The CLI stays standalone—and rejects `--server`—in these cases:

- **Non-interactive or remote modes:** Headless mode (`-p`), `--remote-agent`, and session-scoped `--remote-control`.
- **Alternate authentication or backends:** `GEMINI_API_KEY`, Application Default Credentials, and custom model-backend overrides.
- **Utility subcommands:** `agy models`, `agy agents`, and `agy usage`.

#### Detach and reattach

When your terminal is attached to the shared server, run `/detach` in the chat prompt to leave the TUI without stopping running turns, subagents, or `/swarm` workers. Closing an attached terminal or exiting with `/exit` also detaches without stopping active work on the shared server. On exit, the CLI prints how many sessions continue running in the background and how to reconnect:

```bash
# Reattach to Agent View to see all running and waiting sessions
agy agentview

# Reattach directly to your most recent conversation in this workspace
agy --server -c
```

To stop work instead of detaching, press s on a running conversation in Agent View, or run `agy server stop` to shut down the server and end all active turns. If you run `/detach` in a standalone session, the CLI stays open and displays a **No shared server attached** warning; use `/exit` to quit a standalone session instead.

#### Remote Control integration

If you already run the always-on Remote Control daemon (`agy remote-control start`), it doubles as your shared local CLI server (`Mode: remote-control` in `agy server status`). Launching `agy agentview`, `agy --server`, or `agy` with `sharedServer` set to `"attach"` or `"auto-start"` attaches to that daemon instead of starting a second server.

Because Remote Control manages that process and its tunnel, `agy server stop` and `agy server restart` refuse to stop it. Manage it with `agy remote-control` instead:

```bash
agy remote-control stop && agy remote-control start
```

Keep two additional interactions in mind:

- **Starting Remote Control after `agy server`:** If a local `agy server` already holds `cli-server.lock`, `agy remote-control start` won’t replace it as the shared server. Run `agy server stop` first so Remote Control serves both remote and local CLI sessions.
- **Session-scoped `/remote-control`:** While a terminal is attached to any shared server, the `/remote-control` slash command is disabled.

### Remote Agents sessions

To monitor and triage cloud Remote Agents conversations in Agent View, pass `--remote-agent`:

```bash
agy agentview --remote-agent
```

You can also open Agent View with Option + \[ (macOS) or Alt + \[ (Windows and Linux) inside any `agy --remote-agent` session.

Keep these differences in mind for cloud sessions:

- **Cloud-only list:** A `--remote-agent` session connects to your remote conversations (showing a `● remote` badge in the header) and doesn’t attach to the local shared server. Launch `agy agentview` without `--remote-agent` to view local sessions.
- **Unread behavior:** To avoid flooding **Unread** with older remote history, cloud conversations you haven’t opened or seen running in this CLI start as read. They move to **Unread** when they finish new work after you’ve viewed or seen them running here, or when you mark them unread with u.
- **Digest refresh rate:** While the digest dock is open on a running cloud conversation, it refreshes every 10 seconds (instead of every 2 seconds for local conversations).
- **Synced pins and archives:** Pinning and archiving stay in sync with the Antigravity App and the web.

## Options / Props

### Manage the server

Use `agy server` to start, inspect, stop, or restart the shared local server. Pass any global flags (such as `--add-dir`) before `server`:

| Subcommand | Flags | Description |
| --- | --- | --- |
| **`agy server start`** | — | Starts the shared server in the background. If one is already running, leaves it untouched and warns if a newer CLI version is installed. |
| **`agy server status`** | — | Prints status (`running`, `inactive`, or `unreachable`), PID, loopback address, mode (`local` or `remote-control`), version, log path, auth status, update notice, and active turns. |
| **`agy server stop`** | — | Stops the running local shared server immediately without prompting, interrupting any active turns. |
| **`agy server restart`** | `--wait`, `--force` | Safely restarts the server (or starts one if inactive). Lists active conversations and prompts `[y/N]` interactively; in non-interactive shells, refuses to interrupt active work unless you pass `--wait` or `--force`. |
| **`agy server run`** | — | Runs the shared server in the foreground (same as running `agy server` with no subcommand). |

For `agy server restart`, `--wait` and `--force` can’t be combined. `--wait` polls until every active conversation finishes with no hard timeout; press Ctrl + C to cancel the restart while waiting. After a restart finishes, open attached terminals reconnect to the new server instance automatically.

Keep these server details in mind:

- **No idle auto-stop:** The server keeps running until you run `agy server stop`. On Windows, `stop` terminates the server process immediately rather than sending a graceful shutdown signal.
- **Extra directories (`--add-dir`):** Auto-starting the server from `agy agentview` or `sharedServer: "auto-start"` doesn’t forward `--add-dir` into the background server. Pass `--add-dir` before `server` (for example, `agy --add-dir ../shared server start`) to register shared directories.
- **Daemon files:** The server stores its discovery file (`cli-server.json`), lock file (`cli-server.lock`), and log file (`cli-server.log`) under `~/.gemini/antigravity-cli/daemon/` (owner-only permissions on macOS and Linux).

#### Update a running server

Updating Antigravity CLI (for example, with `agy update`) doesn’t automatically restart a running shared server, so work in flight stays safe:

- **Compatible update:** New CLI sessions still attach and print a warning (also shown by `agy server status`). Once an outdated server has been running for 3 or more days, Agent View shows a single-line update notice above the footer (escalating to a warning after 7 days). Press x (or click `×`) to dismiss the notice for the session, and run `agy server restart --wait` when you’re ready to upgrade.
- **Incompatible protocol version:** The CLI refuses to attach and prompts you to run `agy server restart` (or pass `--no-server` to run standalone).

### Settings

Configure Agent View and shared-server defaults in `/settings` (alias `/config`) or in `~/.gemini/antigravity-cli/settings.json`:

| Setting and key | Type | Default | Description |
| --- | --- | --- | --- |
| **Agent View on Start** (`agentViewOnStart`) | boolean | `false` | Opens bare interactive `agy` launches directly in Agent View (takes effect on the next launch). Launches with `-c`, `-r`, `--conversation`, `--resume`, `-i`, or `--remote-control` stay in single-conversation view; `--remote-agent` opens Agent View without starting a local shared server. |
| **Shared Server** (`sharedServer`) | string | `"off"` | Default shared-server behavior for local interactive sessions: `"off"`, `"attach"`, or `"auto-start"` (takes effect on the next launch; hidden in `--remote-agent` sessions). |
| **Rendering Mode** (`altScreenMode`) | string | `"default"` | `"default"` renders single chats inline and uses full-screen mode while Agent View is open; `"always"` uses full-screen mode everywhere. |
| **Copy on Select** (`copyOnSelect`) | boolean | `true` | Copies text to the clipboard when you release a mouse drag in full-screen mode. |
| **Notifications** (`notifications`) | boolean | `false` | Rings the terminal bell and shows a desktop notification when a session needs input or finishes while unfocused. |
| **Color Scheme** (`colorScheme`) | string | `"terminal"` | Sets the color palette used by both Agent View and the single-conversation view. See [Custom themes](../customize/themes-cli.md). |

Example `~/.gemini/antigravity-cli/settings.json` that starts bare `agy` sessions in Agent View, attaches single-conversation launches (such as `agy -c` or `agy -i`) to a running shared server, and enables notifications:

```json
{
  "$schema": "https://antigravity.google/schemas/v1/settings.json",
  "agentViewOnStart": true,
  "sharedServer": "attach",
  "notifications": true
}
```

For the full list of CLI configuration keys, see CLI settings.

## Notes

- Source: https://antigravity.google/docs/cli/agent-view (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [Agent View](./agent-view.md)
- [CLI flags and subcommands](./reference-flags-subcommands.md)
