---
source: https://antigravity.google/docs/remote-control
---

# Remote Control

Antigravity Remote Control lets you securely connect to and drive your Antigravity desktop sessions and CLI instances running across your machines from the Antigravity Mobile apps (Android, iOS, and iPadOS) or any web browser.

## Signature / Usage

Inside an interactive `agy` terminal session, turn on Remote Control without restarting the CLI:

```text
/remote-control
```

The CLI establishes a reverse tunnel and prints the session's hostname with a link:

```text
Remote control on for this session.
Hostname: devbox-swift-falcon
Open https://antigravity.google.com/r/<instance-id>?p=c%2F<conversation-id> on another device to continue this conversation.
```

Disconnect the tunnel while keeping the local terminal session running:

```text
/remote-control off
```

```text
Remote control off. This machine is no longer reachable from other devices.
Hostname: devbox-swift-falcon
```

Start a remote connection when launching an interactive CLI session:

```bash
agy --remote-control
```

## Options / Props

| Feature | Interactive mode (`/remote-control` / `agy --remote-control`) | Headless background daemon (`agy remote-control start`) |
| --- | --- | --- |
| **Scope** | Single interactive terminal session | Entire machine (background OS service) |
| **Lifecycle** | Active only while the terminal session is open and toggled on | Persistent across logouts and system reboots |
| **Instance naming** | Fresh per-session name (for example, `host-swift-falcon`) | Single persistent machine name (`--name` or `cliRemoteControlHostname`) |
| **Concurrency** | Multiple concurrent terminal sessions supported per machine | One daemon service per machine |
| **Direct handoff link** | Prints a link directly into the active conversation thread | Accessed using the instance switcher on `antigravity.google.com` |
| **Best for** | Stepping away from an active terminal task and continuing on mobile or web | Always-on remote access to a workstation or server anytime |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web. Work accounts (eligible Gemini Team and Google Workspace pay-as-you-go) need administrator enablement and App `2.40.0+` or CLI `1.5.28+` on the host; Gemini Enterprise accounts aren't supported.
- Antigravity Remote Control connects to your own machines; it is a separate product from Claude Code Remote Control / remote sessions (anthropic-claude-code-surfaces), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).

### Antigravity App

- Enable it: open **Settings** (Cmd + , or Ctrl + , on Linux and Windows, or **Settings** at the bottom of the left sidebar), select **Environments** under **System**, toggle **Enable Remote Control** on in the **Remote Control** section, and optionally enter a **Device name** (for example, `workstation-primary` or `server-machine`). To connect another device, scan the QR code beside **Device name** or click **copy link**.
- Connect from a web browser: open the Antigravity Remote Control Dashboard at antigravity.google.com on any device (on mobile you can optionally install the web app to your home screen to receive push notifications), sign in with the same Google Account as on your desktop, and select the machine in the instance switcher. You can then view active conversations, start new agent tasks, review implementation plans, and inspect artifacts.
- Troubleshooting, machine doesn't appear in the web UI: ensure **Enable Remote Control** is on in the host's App settings; verify the host has an active internet connection and isn't asleep or suspended; check that you're signed in with the same Google Account in both places.
- Reconnection: if local network connectivity drops temporarily, the web interface automatically tries to reconnect. Running background agent tasks and shell commands continue executing on your host as long as it keeps an internet connection.

### Antigravity CLI: interactive mode

- Start it in an active CLI instance using `/remote-control` (or `/remote-control on`) or in a new instance with the `--remote-control` flag. The tunnel stays open only for the lifetime of that CLI instance.
- Open the printed URL in any web browser signed in to the same Google Account to interact with the session using the Antigravity desktop UI.
- Session lifecycle: when you exit the interactive CLI (`/exit`, Ctrl + C, or Ctrl + D) or close the terminal window, the tunnel terminates and the instance disappears from the dashboard. Each interactive CLI process generates its own session instance ID and hostname, so you can run `agy --remote-control` across multiple terminals or project directories simultaneously.
- Live bidirectional synchronization: prompts submitted from your remote device stream live into your local terminal TUI, and thoughts, tool executions, and diffs generated in the terminal appear live in the remote UI. When the agent pauses for a tool confirmation (y/n) or asks a clarifying question, you can respond from either place. You can't toggle settings in the settings panel from the remote web interface; use the CLI.

### Interactive mode troubleshooting

- `Remote control is not enabled for your account.`: account or organization policy has not enabled the Remote Control feature flag. Contact your workspace administrator or verify that your account plan supports Remote Control.
- Instance disappears from the web dashboard: the tunnels disconnect when the interactive terminal session exits (`/exit` or Ctrl + C), or when `/remote-control off` is run. To keep a machine reachable when no terminal is open, run `agy remote-control start` to install the headless daemon.
- Multiple CLI instances listed for the same machine: each interactive CLI session uses a distinct session hostname.
- Voice mode isn't available in Remote Control sessions.
- Source: https://antigravity.google/docs/remote-control (retrieved 2026-12-23)

## Related

- [remote-control-daemon.md](./remote-control-daemon.md)
- [remote-agents.md](./remote-agents.md)
- [ssh.md](./ssh.md)
- Antigravity docs (plain text, other scopes): Settings overview (https://antigravity.google/docs/settings), Permissions and security (https://antigravity.google/docs/permissions)
