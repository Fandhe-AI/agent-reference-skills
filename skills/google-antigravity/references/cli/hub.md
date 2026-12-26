---
source: https://antigravity.google/docs/cli/hub
---

# Web UI (--hub)

Available on: Antigravity CLI

## Signature / Usage

Run `agy --hub` to start Antigravity CLI as a local web server and open the browser-based Antigravity workspace—no desktop application install, editor extension, or cloud relay required.

`--hub` is a launch mode of [Antigravity CLI](https://antigravity.google/docs/overview/?tab=cli), not a separate product. Instead of opening the terminal UI, the `agy` binary serves Antigravity’s visual workspace over a local HTTP port (`http://localhost:4400` by default), similar to VS Code’s `code serve-web`.

Note

`--hub` and `--hub-port` require Antigravity CLI `v1.6.0` or later. Use `v1.6.2` or later for improved idle and SSH WebSocket reconnection and browser sign-in reliability. Run `agy update` to upgrade.

Launch Antigravity CLI with agy --hub in checkout-api, open the printed http://localhost:4400 URL in Chrome, add Idempotency-Key support with unit tests, and inspect the multi-file diff in the Review panel.

## Options / Props

### When to use `agy --hub`

Choose `--hub` mode when you want visual diff review, rendered Markdown artifacts, and multi-conversation tabs in a browser without installing the desktop Antigravity App:

- **Headless Linux, WSL, and containers**: Run `agy --hub` on a machine without a desktop environment and open the workspace in your local browser.
- **Any editor workflow**: Pair the browser workspace with Neovim, Emacs, JetBrains IDEs, or terminal-first setups without switching editors.
- **Direct private networking**: Tunnel to a remote devbox over `ssh -L` (including over Tailscale SSH or corporate VPNs) when you want direct local access with no cloud relay.
- **Visual upgrade over the TUI**: Keep the lightweight `agy` binary while gaining side-by-side syntax-highlighted diffs, one-click **Commit**, and rendered Walkthrough and Implementation Plan views. If you prefer staying entirely inside your terminal across parallel sessions, see [Agent View](https://antigravity.google/docs/cli/agent-view/).

### Quick start

To start the local web server and sign in, complete the following steps:

1. Install or update [Antigravity CLI](https://antigravity.google/docs/getting-started/?tab=cli) to `v1.6.0` or later:

   ```bash
   agy update
   ```

2. Start the web UI server from your project directory:

   ```bash
   agy --hub
   ```

   Antigravity CLI binds to `localhost` (loopback) on port `4400` by default and prints the server and CLI versions, a local URL containing a session bootstrap token, and an `ssh -L` forwarding reminder (it never auto-launches a browser):

3. Open the printed URL (including the `#t=<token>` fragment) in your browser. The `#t=<token>` fragment authenticates your browser tab locally—staying in the URL fragment rather than HTTP request headers—and Antigravity clears it from the address bar once authenticated so your browser cleanly displays `http://localhost:4400`. Keep the URL private while the server is running; you can reopen it in a new tab on the same machine until you stop the server.

4. Sign in with **Continue with Google** (for personal Google Accounts, [Google Workspace](https://antigravity.google/docs/workspace/), and standard [Gemini Enterprise](https://antigravity.google/docs/enterprise/) accounts, selecting your plan or project if prompted), or choose **Use enterprise SSO** for [Workforce Identity Federation (BYOID)](https://antigravity.google/docs/business/authentication). The server saves your OAuth session in the OS keyring (shared with `agy` and the desktop Antigravity App on the same machine, falling back to a credential file under `~/.gemini/` on headless hosts without a keyring) and restores it automatically on future launches.

5. Press Ctrl + C in the terminal when you want to stop the server.

Using WSL2 on Windows?

Install the Linux `agy` binary inside your WSL distribution, run `agy --hub`, and open the printed `http://localhost:4400/#t=<token>` URL directly in your Windows browser (no `ssh -L` needed). If Windows IPv6 localhost forwarding doesn’t connect, replace `localhost` with `127.0.0.1`.

### Command-line flags

Pass these flags to launch and configure `--hub` mode:

| Flag | Default | Description |
| --- | --- | --- |
| **`--hub`** | `false` | Serve the Web UI on a local port instead of the terminal UI (`v1.6.0+`). |
| **`--hub-port`** | `0` (`4400` in `--hub` mode) | Port for the web UI in `--hub` mode; `0` uses `4400` (`v1.6.0+`). |

If port `4400` is already in use, Antigravity CLI exits immediately with an error telling you to retry with `--hub-port <port>`:

```bash
agy --hub --hub-port 8080
```

#### Compatible and incompatible flags

You can combine `--hub` with these companion flags:

- **`--add-dir <path>`** _(repeatable)_: Register additional workspace folders alongside your projects.
- **`--remote-control`**: Serve the local browser UI and a [Remote Control](https://antigravity.google/docs/remote-control/?tab=cli) tunnel from the same server while keeping the default port `4400`.
- **`--log-file <path>`**: Override the CLI log file path.
- **`--settings`**: Validated at startup; in `--hub` mode only `modelProvider` is applied (other `settings.json` keys are ignored).
- **`--model`**: Accepted for host compatibility, while external models are selected directly in the Web UI model picker.

Combining `--hub` with any of the following exits immediately with an error:

- **Print and headless flags**: `-p` / `--print` / `--prompt`, `--output-format`, `--input-format`, `--json-schema`, `--print-timeout`, and `--disable-slash-commands`.
- **Interactive TUI and session flags**: `-i` / `--prompt-interactive`, `-c` / `--continue`, `-r` / `--resume` / `--conversation`, `--mode`, `--sandbox`, `--dangerously-skip-permissions`, `--agent`, `--effort`, `--project`, `--new-project`, and `--remote-agent`.
- **Shared-server flags and subcommands**: `--server`, `--no-server`, and any positional subcommand or argument (such as `agentview` or `server`).

### Access a remote machine over SSH

Because `agy --hub` binds strictly to `localhost` (loopback) and enforces `Host` and `Origin` checks, it is never exposed on your LAN or reachable by a raw remote or VPN IP. To reach a remote Linux host, devbox, or container, forward the same port over OpenSSH (`ssh -L`):

To forward the web UI over SSH from a remote machine, complete the following steps:

1. Connect to your remote machine with local port forwarding enabled:

   ```bash
   ssh -L 4400:localhost:4400 user@remote-host
   ```

2. On the remote host, start `agy --hub` (optionally inside `tmux` or `screen` so the server stays alive if your SSH connection drops):

   ```bash
   agy --hub
   ```

3. Open the printed `http://localhost:4400/#t=<token>` URL in a browser on your local computer.

4. On your first sign-in from a remote host, standalone `agy --hub` starts in loopback callback mode (which uses a random port on the remote host). After clicking **Continue with Google** (or **Use enterprise SSO**), select **Trouble signing in? Enter authorization code**, click **Copy sign-in link** and open it in your local browser, paste the one-time code into **Authorization code**, and click **Submit code** (no extra callback port forwarding required).

Match the local and remote ports

Always keep the local and remote port numbers identical when forwarding over SSH. The server checks that your browser’s `Origin` header matches the port the server is bound to, so forwarding `4401` to `4400` fails session authentication. When connecting to multiple hosts—or if local port `4400` is already busy—change both sides together:

```bash
# Local terminal
ssh -L 4401:localhost:4401 user@remote-host

# Remote host
agy --hub --hub-port 4401
```

### Choose how to access Antigravity

Compare `agy --hub` with the terminal UI, Agent View, desktop App, and other remote options:

| Option | Where agents run | Client | Network path | Best for |
| --- | --- | --- | --- | --- |
| **`agy` (Terminal UI)** | Local or SSH shell | Terminal | Local or SSH | Keyboard-first terminal workflows and `/diff` |
| **[Agent View (`agy agentview`)](https://antigravity.google/docs/cli/agent-view/)** | Local or SSH shell | Terminal split view | Local or SSH (shared local server) | Monitoring, searching, and triaging parallel CLI conversations without leaving the terminal |
| **Web UI (`agy --hub`)** | Local machine, WSL, or remote host | Any web browser | Direct `localhost` or `ssh -L` (no cloud relay) | Visual workspace with zero desktop install, headless Linux/WSL, or non-VS Code editors |
| **[Antigravity App](https://antigravity.google/docs/overview/)** | Local machine | Desktop app | Local | Full desktop experience (built-in browser, sidecars, Connect over SSH) |
| **[Connect over SSH](https://antigravity.google/docs/ssh/)** | Remote 64-bit Linux host | Antigravity App | Managed OpenSSH tunnel | VS Code Remote - SSH model: persistent remote server managed from a desktop window |
| **[Remote Control](https://antigravity.google/docs/remote-control/)** | Your desktop or server | [Antigravity Mobile](https://antigravity.google/docs/mobile/overview/) or browser ([antigravity.google.com](https://antigravity.google.com)) | Encrypted WebRTC / cloud relay | Monitoring or driving your own machine from a phone, tablet, or other laptop |
| **[Remote Agents](https://antigravity.google/docs/remote-agents/)** | Google-managed cloud | App, Mobile, CLI, or browser | Cloud | Background tasks that run even when your local machine is offline |

### Shared data and customizations

`agy --hub` runs inside the Antigravity CLI data directory and loads your global and workspace customizations automatically:

- **CLI app data, conversations, and logs**: `~/.gemini/antigravity-cli/` — separate from the desktop Antigravity App’s `~/.gemini/antigravity/`, so CLI conversation history and logs stay isolated from your desktop App data (while OS keyring OAuth sign-in is shared on the same machine).
- **Shared global customizations**: `~/.gemini/config/` (global [rules](https://antigravity.google/docs/rules/), [skills](https://antigravity.google/docs/skills/), custom agents, [plugins](https://antigravity.google/docs/plugins/), [MCP servers](https://antigravity.google/docs/mcp/), [lifecycle hooks](https://antigravity.google/docs/hooks/), and shared configuration).
- **Workspace customizations**: `<workspace>/.agents/` (workspace rules, skills, hooks, and MCP servers).

### What works in `--hub` vs. desktop Antigravity App

`agy --hub` serves the core Antigravity visual workspace in your browser—the conversation stream, model and permission controls, side-by-side **Review** diffs with inline comments and **Commit**, rendered Markdown artifacts, **Files**, integrated **Terminal**, and **Plugins**.

Because `--hub` runs without the native desktop shell, a few desktop-only capabilities require the [Antigravity App](https://antigravity.google/docs/overview/):

- **Built-in side-panel browser**: Links open in your regular browser instead of an embedded side-panel tab. [`/browser`](https://antigravity.google/docs/commands/browser/) requires Node.js (`npx` on `PATH`) and attaches to local Google Chrome (`v144+` with `chrome://inspect/#remote-debugging` enabled) on the same host where `agy --hub` runs—it cannot attach across `ssh -L` to Chrome on your local machine.
- **Sidecars**: All [sidecars](https://antigravity.google/docs/sidecars/)—both custom plugin UI sidecar panels and background/scheduled automation sidecars—require the desktop Antigravity App and are not started in `--hub` mode.
- **Workspace Trust (Restricted Mode)**: Restricted Mode prompts are specific to the desktop Antigravity App; `agy --hub` treats opened workspaces as trusted.
- **Connect over SSH**: Managed remote SSH windows and automatic remote server provisioning require the desktop Antigravity App.
- **Updates**: Update the binary from your shell with `agy update` rather than an in-app auto-updater.

### Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| **Port `4400` is already in use** | Another `agy --hub` instance or local service holds port `4400`. Restart with `agy --hub --hub-port 8080` (and match both sides of `ssh -L` if tunneling). |
| **`403 Forbidden Origin` or auth failure over SSH** | Local and remote ports don’t match, or you connected through a reverse proxy that changed the `Origin` header. Match both ports (`ssh -L 8080:localhost:8080` with `--hub-port 8080`). |
| **`401 Unauthorized Host (Localhost only)`** | You opened the server via a LAN IP, hostname, or Tailscale IP instead of `localhost`. Tunnel with `ssh -L` and open `http://localhost:<port>/#t=<token>`. |
| **OAuth callback fails (`ERR_CONNECTION_REFUSED`) over SSH** | Standalone `agy --hub` uses a random loopback callback port on the remote host. Click **Trouble signing in? Enter authorization code**, click **Copy sign-in link** to complete sign-in in your local browser, paste the one-time code into **Authorization code**, and click **Submit code**. |
| **Session stops when SSH disconnects** | `agy --hub` runs in the foreground. Start it inside `tmux` or `screen`, or use [Connect over SSH](https://antigravity.google/docs/ssh/) for a managed persistent server. |
| **`<flag> cannot be used with --hub`** | A TUI-only, print-mode, or shared-server flag (or subcommand/positional argument) was passed alongside `--hub`. Omit incompatible flags—only `--hub-port`, `--add-dir`, `--remote-control`, `--log-file`, `--settings` (`modelProvider` only), and `--model` are accepted with `--hub`. |
| **`agy --hub` opens the terminal UI instead (or exits with an unknown-flag error)** | Your CLI binary is older than `v1.6.0`. Run `agy update` and verify with `agy --version`. |

For general CLI keyring, proxy, and PATH issues, see [CLI troubleshooting](https://antigravity.google/docs/cli/troubleshooting/).

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/cli/hub (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
