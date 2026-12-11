# Execution on This Computer

Lets a remote or Hermes Cloud agent run commands and read, write, edit and search files on the computer where the Hermes Desktop app is open, in the same chat.

## Signature / Usage

Snippet taken from the inline code of the same official page (https://hermes-agent.nousresearch.com/docs/user-guide/features/execution-on-this-computer): the `terminal`, `read_file`, `write_file`, `patch` and `search_files` tools gain an optional `device` parameter, and `computer_use` gains it when cua-driver is found on your computer.

```text
device="agent"
device="user"
terminal(background=true, device="user")
computer_use(action="capture", device="user")
```

In the Desktop app open Settings -> Your computer and set Execution on this computer.

## Options / Props

| Setting | What happens |
|---|---|
| Off (default) | The agent cannot touch this computer |
| Ask every time | Each action shows a card in the chat (Run on your computer?) with the full command or file change: Allow once, Allow for this chat or Deny |
| Always allow | Actions run without a card; Hermes's own command approvals still apply to dangerous commands |

| `device` value | Where the call runs |
|---|---|
| `"agent"` (default) | The machine the agent runs on |
| `"user"` | Your computer, through the Desktop app |

## Notes

- Applies when Hermes Desktop is connected to an agent on another machine (a remote gateway, an SSH connection or Hermes Cloud). It appears only in the Desktop app (never in the web dashboard); an agent running on this same computer already acts here. The setting is for this computer and applies to every remote connection the app has open.
- Changing the setting takes effect at the agent's next turn. Turning it on, or chatting from a different computer, changes the agent's tools and system prompt, so that turn starts a fresh prompt cache. Turning it Off in a chat that already used your computer keeps the tools and prompt as they were: a `device="user"` call is refused at once, nothing reaches your computer, and the agent is told where to turn it back on; turning it on again restores that chat's access with no earlier "Allow for this chat" kept. A chat started while the setting is Off never gets the `device` parameter.
- The system prompt gets a short "User's computer" section (OS and version, architecture, hostname, user name, home folder, the shell commands run with, the starting folder). Background commands work: `terminal(background=true, device="user")` starts the process on your computer and `process_manage` polls, reads and stops it there. Turning the setting Off stops new access and any foreground command still running, but a background command you already approved keeps running (like a server started with `nohup`) and the agent can no longer poll or stop it.
- Shell on your computer: macOS / Linux need `bash`; Windows needs Git Bash from Git for Windows (paths look like `/c/Users/you`; PowerShell via `powershell.exe -NoProfile -Command ...`). Without them nothing can run and the setting says so. Commands run as you, with your environment, in your home folder by default; output is capped (the latest part is kept) and the app enforces the timeout and kills the whole process tree on timeout or interruption.
- Security: the Desktop app is the authority; every action carries a grant the app issued for this chat and this setting, and turning the setting Off revokes them at once. Allow once covers one tool call and lapses after 2 minutes at most; Allow for this chat lasts the working day. Requests go only to the app window that turned the setting on (another viewer of the chat never receives or answers them). If the Desktop app is closed or disconnected, `device="user"` calls fail with a "not connected" error and nothing falls back to the agent's machine. Dangerous-command approvals are judged on the command text before it is sent.
- Computer use on your computer: when the Desktop app finds cua-driver, `computer_use` gains `device`; each call is one action under your setting. Hermes starts a private `cua-driver serve` daemon on your computer on the first call (a socket in your temp folder) and stops it when the chat's computer-use session ends; it always runs in cua-driver's standard permission mode even under `/yolo`, and the `bounded` mode is refused. Screenshots are written to a file on your computer and read back through the app. When the agent's own machine has no computer-use driver, `computer_use` is still offered for `device="user"` only. Tested on Linux (X11).
- Wire contract (developers): `client.capabilities {device}` answered with `device_bridge: true`, and the server-to-client requests `device.authorize`, `device.exec`, `device.cancel` and `device.release`; the gateway keeps one sticky device per session.
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/features/execution-on-this-computer (pinned to v1.0.0, retrieved 2026-12-09; condensed)

## Related

- [Computer Use](./computer-use.md)
- [Web Dashboard](./web-dashboard.md)
