---
source: https://antigravity.google/docs/ssh
---

# Connect over SSH

Connect the Antigravity App to a remote Linux machine over SSH in its own window. Antigravity sets up its remote server automatically over OpenSSH so your projects, agents, Git worktrees, terminals, and customizations run directly on the host.

## Signature / Usage

Standard OpenSSH settings in `~/.ssh/config` work directly:

```text
Host devbox
  HostName 203.0.113.10
  User alice
  Port 2222
  IdentityFile ~/.ssh/id_ed25519
  ProxyJump jump.example.com
```

Launch the App with `--ssh-host=<destination>` to open the SSH dialog from the command line.

## Options / Props

| Option | Where agents run | Client | Network path | Best for |
| --- | --- | --- | --- | --- |
| **Connect over SSH** | Your remote 64-bit Linux host | Antigravity App | Managed OpenSSH tunnel | Persistent remote server managed from a desktop window (VS Code Remote - SSH model) |
| **Web UI (`agy --hub`)** | Local machine, WSL, or remote host | Any web browser | Direct `localhost` or `ssh -L` (no cloud relay) | Visual workspace with zero desktop install, WSL/containers, or non-VS Code editors |
| **Remote Control** | Your own desktop or server | Antigravity Mobile or browser ([antigravity.google.com](https://antigravity.google.com)) | Encrypted WebRTC / cloud relay | Monitoring or driving your own machine from a phone, tablet, or other laptop |
| **Remote Agents** | Google-managed environment | App, Mobile, CLI, or browser | Cloud | Background tasks that run even when your local machine is offline |

Close and stop behavior:

| Action | Window and SSH tunnel | Remote server and agents |
| --- | --- | --- |
| **Close window** | Closes and disconnects SSH. | Keep running on `<host>`; reconnect anytime. |
| **Restart or update App** | Reopens open SSH windows and reconnects; prompts **Restart** or **Later** before updating a busy server. | Keep running unless restarted for an update. |
| **Sleep or network drop** | Retries automatically (**Reconnecting to `<host>`…**), or click **Reconnect**. | Keep running and reattach when back online. |
| **Stop SSH Server…** _(sidebar, command palette, or **Workspace** menu on Windows and Linux)_ | Closes and disconnects SSH. | Stops agents, sidecars, and the server on `<host>`. |

Error codes:

| Error code | Cause and fix |
| --- | --- |
| `INVALID_DESTINATION` | Invalid host format or unbracketed IPv6 port. Use `[user@]host[:port]`, `user@[ipv6]:port`, `ssh://...` (`%40` for `@` in usernames), or a `Host` alias. |
| `SSH_CONFIG_INVALID` | `ssh` rejected the config file (invalid option, unsafe permissions, UTF-8 BOM/UTF-16 encoding, or a non-config file like `known_hosts`). Fix the reported line or choose another file. |
| `AUTH_FAILED` | SSH authentication failed. Test `ssh <host>` in a terminal and check `IdentityFile` or `ssh-add -l`. |
| `HOSTKEY_REJECTED` | Missing or changed entry in `~/.ssh/known_hosts`. Confirm the host change before running `ssh-keygen -R <host>`. |
| `CONNECTION_FAILED` / `CONNECTION_CLOSED` | `ssh` binary missing, host unreachable, or tunnel dropped. Check `ssh -V`, `ssh <host>`, or `ANTIGRAVITY_SSH_BIN`, then click **Reconnect**. |
| `FORWARDING_PROHIBITED` | Port forwarding disabled. Set `AllowTcpForwarding yes` (or `local`) in `sshd_config` on the host and any jump host. |
| `UNSUPPORTED_HOST` | Host isn't 64-bit Linux (`x86_64`/`arm64`) with `glibc` 2.26+, or uses `musl` (such as Alpine). |
| `SHARED_HOME_UNSUPPORTED` | Another host sharing the same networked `$HOME` is running the server. Connect to that host, click **Take Over** when prompted to move the server here (stopping agents there), or separate `$HOME` per host. |
| `INSTALL_FAILED` | Install in `~/.antigravity-hub-server/` failed. Check disk space (`df -h ~`), verify `$HOME` isn't `noexec`, install `gzip` if `curl`/`wget` is absent, and keep `~/.bashrc` silent on non-interactive shells. |
| `LS_START_FAILED` / `LS_STOPPED` | Remote server failed to start or exited. Check `~/.antigravity-hub-server/data/ls-*.log` and reconnect. |

## Notes

- Available on: Antigravity App. To use Antigravity inside your own `ssh` session, install the Antigravity CLI on the host (see Remote SSH OAuth and Voice dictation over SSH).

### Requirements

- Local computer: Antigravity App (`v2.33.0+` on macOS, Windows, or Linux) and OpenSSH (`ssh` or `ssh.exe` in `PATH`, or set `ANTIGRAVITY_SSH_BIN`).
- Remote OS: 64-bit Linux (`x86_64` or `arm64`) with `glibc` 2.26+ (such as Ubuntu 18.04+, Debian 10+, or RHEL 8+). macOS, Windows, and `musl` Linux (such as Alpine) aren't supported.
- SSH port forwarding: `AllowTcpForwarding yes` (or `local`) in `sshd_config` on the host and any `ProxyJump` host.
- Storage and network: outbound HTTPS access and a writable, executable `$HOME` directory (`~/.antigravity-hub-server/` for the server and `~/.gemini/` for agent data).

### Connect to an SSH host

1. Open the SSH dialog: in the sidebar (**Software Engineering** layout) click **Create New Project** next to **Projects** and choose **SSH Host…**, or open **Select Project** in the message box and pick a host under **SSH Host**; or run **Connect to SSH Host…** from the command palette (Cmd + Shift + P / Ctrl + Shift + P); or launch the App with `--ssh-host=<destination>`.
2. Select a host from **Recent** or **SSH Config** (from `~/.ssh/config`), or enter a `Host` alias, `[user@]host[:port]`, or `ssh://[user@]host[:port]`. Click **Choose File…** to use an alternate config file (`ssh -F`), or hover a row to **Remove from Recent** or **Hide from this list**.
3. Click **Connect** and authenticate. Antigravity uses your OpenSSH keys, `ssh-agent`, and `ProxyJump` settings automatically. On macOS and Linux, host-key checks, passphrases, passwords, 2FA codes, and security-key touches appear in the app; on Windows, if interactive prompts aren't shown, load your key into `ssh-agent` and run `ssh <host>` once in a terminal to record `known_hosts`.
4. Sign in when the `(SSH: <host>)` window opens. Your local browser completes the OAuth flow and saves credentials on `<host>` (supporting personal Google Accounts, Google Workspace, Pay As You Go, and Gemini Enterprise).

### Work in an SSH window

- Each host opens in its own window, marked `(SSH: <host>)` in the title bar and `SSH: <host>` at the bottom of the left sidebar.
- Projects and worktrees: click **Create New Project** next to **Projects** to browse the remote filesystem and run agents in Local mode or New worktree mode.
- Agent tools, shell commands, the Linux terminal sandbox, permissions, and side-panel terminals (Cmd + J on macOS, Ctrl + J on Windows and Linux) run on the host.
- Skills, rules, hooks, MCP servers, and plugins load from `~/.gemini/` and project folders on the host, with sidecar panels and plugin or MCP OAuth sign-ins relayed over SSH.
- Shell environment: on startup, the server loads your environment from `$SHELL -l -i` (10s timeout). Run **Stop SSH Server…** and reconnect after editing `~/.bashrc` or `~/.zshrc`, skip slow prompts when `ANTIGRAVITY_RESOLVING_ENVIRONMENT=1` is set, and guard `exec zsh` with `[ -t 0 ]`.
- Differences from a local window: the side-panel browser isn't shown (`http` and `https` links open in your local default browser); `/browser` attaches to Google Chrome running on the remote host with remote debugging enabled (`chrome://inspect/#remote-debugging`); voice mode and dictation prompt **Allow `<host>` to use your microphone?** for the current app session while camera and screen access stay disabled; **Open in IDE**, **Reveal in Finder** (or File Explorer), and local external-editor links are hidden.
- Switch windows: click `SSH: <host>` in the sidebar and select **This Computer** (or run **Switch to This Computer** from the command palette).

### Configure OpenSSH

- Concrete `Host` aliases (without `*`, `?`, or `!`) appear under **SSH Config**; wildcard rules like `Host *` still apply when connecting.
- Antigravity overrides `ForwardAgent=no`, `ForwardX11=no`, `ControlMaster=no`, `ControlPath=none`, `RemoteCommand=none`, `ServerAliveInterval=15`, and `ServerAliveCountMax=3` on the `ssh` command line.
- Custom config files (**Choose File…**, `ssh -F`) skip the system `ssh_config` and must not be writable by others (`chmod 600` on macOS and Linux; on Windows, use a local path without spaces when using `ProxyJump`).

### Troubleshooting

If a background connection fails, click **Show Details** on the `Couldn't connect to <host>` notification. Server logs live in `~/.antigravity-hub-server/data/ls-*.log` on the host. To uninstall, run **Stop SSH Server…** and delete `~/.antigravity-hub-server` on the host (plus `~/.gemini` to delete saved conversations and settings).

- Antigravity's remote SSH server is distinct from Claude Code (anthropic-claude-code-surfaces), OpenAI Codex (openai-codex), and OpenCode (opencode-usage) remote setups.
- Source: https://antigravity.google/docs/ssh (retrieved 2026-12-26)

## Related

- [remote-control.md](./remote-control.md)
- [remote-agents.md](./remote-agents.md)
- [projects.md](./projects.md)
- Antigravity docs (plain text, other scopes): Remote SSH OAuth (https://antigravity.google/docs/install?tab=cli#remote-ssh-oauth-flow), Voice dictation (https://antigravity.google/docs/cli/commands/voice), Terminal sandbox (https://antigravity.google/docs/sandbox), Permissions (https://antigravity.google/docs/permissions)
