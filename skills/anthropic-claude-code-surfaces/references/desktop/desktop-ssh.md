<!-- source: https://code.claude.com/docs/en/desktop-ssh.md / last verified: 2026-12-23 -->

# SSH sessions in Claude Desktop

An SSH session runs Claude Code on a remote machine, such as a dev box or a cloud VM, while you work in Claude Desktop on your computer. Use it to work with the code on that machine, or to leave a task running after you close your laptop. With Desktop on a third-party provider, such as Amazon Bedrock, follow the [third-party SSH guide](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions) instead.

## Signature / Usage

In the **Code** tab, open the environment selector (tooltip **Runs on** or **Environment**; if it is hidden, open the folder menu under the prompt box, then **Environments**), select **Add SSH connection** (under **Other machines** if you don't see it), enter the host, **Test connection**, save, choose the project folder, answer the workspace trust dialog, and send your task. The **SSH host** field accepts a `~/.ssh/config` name, `user@hostname`, or an `ssh` command that sets only a port, a user, or a key file (use a `Host` entry for other options such as `-J`). The entry below shows a jump host and a longer timeout.

Snippet taken from https://code.claude.com/docs/en/desktop-ssh-troubleshooting.md

```text
Host devbox
  HostName devbox.internal.example.com
  User alice
  ProxyJump bastion.example.com
  ConnectTimeout 120
```

## Options / Props

### Remote machine requirements

| Component | Requirement |
|------|-------------|
| Platform | Linux, macOS, or Windows on x86_64 or arm64, meeting the system requirements; Windows remote machines work differently (see `desktop-ssh-admin.md`) |
| SSH server | SFTP enabled |
| Home directory | About 1 GB free, on a file system that isn't mounted `noexec`; Desktop installs Claude Code and a helper program in `~/.claude/remote/` on first connect |
| Shell | The shell set for your account has to run commands sent over SSH |
| Network | The network access that Claude Code requires; a Linux machine behind a proxy or custom CA needs it set for SSH sessions |

You also need to be able to log in to the machine with `ssh` from a terminal on your computer.

### What comes to the remote session

| Item | Behavior |
|------|----------|
| Enabled user-scope plugins, and your Claude account's plugins and skills | Desktop copies most of them when each session starts; the session lists omitted plugins |
| Claude account connectors | Work while Desktop is connected to the remote machine |
| MCP servers in `claude_desktop_config.json` | Most start on the remote machine, so install their commands there |
| `~/.claude/skills/`, hooks and settings in `~/.claude/settings.json`, MCP servers in `~/.claude.json` or `.mcp.json`, Git credentials | Not copied: set them up on the remote machine (Desktop connects with SSH agent forwarding off), then start a new session |

Only the SSH session itself is signed in through Desktop: if a hook or script runs `claude`, sign in to Claude Code on the remote machine too.

## Notes

- Only connect to machines that you trust. Someone who has taken over the remote machine can act as you in Claude, even after you disconnect, and can use some of Claude's tools on your own computer while you're connected.
- Desktop copies plugin and skill files as they are, and sends the arguments and `MCP_` environment variables of `claude_desktop_config.json` MCP servers to the remote machine. Keep secrets out of them unless you trust the machine with those secrets.
- Except in some cases on Windows, Desktop connects by running `ssh` on your computer, so it uses your SSH config, keys, agent, and jump host (`IdentityFile`, `CertificateFile`, `ProxyCommand`, `ProxyJump`; Kerberos if turned on for the machine). On Windows with a Claude account, Desktop can use its built-in client instead (for example when installed from the Microsoft Store); see `desktop-ssh-troubleshooting.md`. Desktop turns off agent, port, and X11 forwarding and skips `RemoteCommand`.
- Check a new host key before selecting **Trust and connect** or **Trust new key**: compare the fingerprint with the machine's own (ask whoever manages it, or run `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` on the machine over a trusted connection or its console). If they differ, or you can't check them, don't connect.
- Worktree folder: edit the connection (gear icon) and set **Worktree folder**, such as `~/worktrees`. On a Windows remote machine, or when your organization restricts which folders sessions may use, worktrees stay inside the project folder. The `worktree.location` key in the remote `~/.claude/settings.json` (absolute or `~/` path; Claude Desktop v1.44121.0+) also sets the folder; only the desktop app reads it.
- To open the remote machine's dev server in your browser, forward its port (see `desktop-ssh-troubleshooting.md`).
- Source: https://code.claude.com/docs/en/desktop-ssh.md (fetched 2026-12-23)
- Source: https://code.claude.com/docs/en/settings-reference.md#worktree-location (fetched 2026-12-23)

### Leave a task running

- The task can keep running on the remote machine after you close your laptop, go offline, or quit Desktop. Archiving or deleting the session while connected stops it. It also stops if the machine restarts or ends your processes when the SSH connection closes (Linux: systemd-logind `KillUserProcesses=yes`; Windows: it survives with Microsoft's OpenSSH Server 9.5, otherwise keep Desktop connected unless the SSH server lets a program outlive the connection).
- With a Claude account, the task waits or stops when the sign-in that Desktop gave the machine expires. Some plans and organizations get a sign-in of up to 30 days (it arrives at your next Desktop sign-in with an SSH connection saved); Desktop doesn't show which you have or the time left. For a task of six hours or less, send your last message and wait two minutes after Claude starts responding before closing; for longer, keep Desktop running, connected, and the computer awake with the lid open. For a task that must not stop, use a cloud session.
- To be asked less often, use Auto mode or allow rules in the remote `~/.claude/settings.json`, or set `permissions.denyInsteadOfPrompting` to `true` there before starting (Claude Code v2.1.319 or later on the remote machine). While it is set, Claude Code denies steps that need approval and omits its question and plan tools, so remove it when you're back.
- Before disconnecting: update Desktop first; start without a worktree (edits there can fail while disconnected); keep Desktop connected if folder restrictions apply, or the task starts a workflow or calls a connector; for a cluster's login nodes, save one machine's hostname.
- To continue, open the task's session. If it stopped, such as `Claude Code on <host> stopped when its sign-in ended`, select **Try again** or send a message. If the session shows `Claude can’t edit files`, start a new session.

## Related

- [Manage SSH sessions for your organization](./desktop-ssh-admin.md)
- [Troubleshoot SSH sessions](./desktop-ssh-troubleshooting.md)
- [Desktop application](./desktop.md)
