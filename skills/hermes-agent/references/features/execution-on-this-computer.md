# Execution on This Computer

Lets a remote or Hermes Cloud agent run commands and read, write, edit and search files on the computer where the Hermes Desktop app is open, in the same chat.

## Signature / Usage

Snippet taken from the inline code of the same official page (https://hermesagent.com/docs/user-guide/features/execution-on-this-computer): the `terminal`, `read_file`, `write_file`, `patch` and `search_files` tools gain an optional `device` parameter, and `computer_use` gains it when cua-driver is found on your computer.

```text
device="agent"
device="user"
terminal(background=true, device="user")
computer_use(action="capture", device="user")
```

Each agent has its own setting. In the Desktop app open the agent (Agents, then the agent), go to Settings -> Safety -> Your computer and set Execution on this computer.

## Options / Props

| Setting | What happens |
|---|---|
| Off | This agent cannot touch this computer; new chats with it never get the `device` parameter |
| Not asked yet (reads Off) | The first use shows one card, **Let <agent> use this computer?** (**Allow** turns it On, **Don't allow** turns it Off) |
| On | Actions go through the agent's usual command approvals (**Ask before acting**; `/yolo` skips them); there is no separate card per action |

| `device` value | Where the call runs |
|---|---|
| `"agent"` (default) | The machine the agent runs on |
| `"user"` | Your computer, through the Desktop app |

## Notes

- v1.0.8: nothing needs enabling, since every agent on another machine is offered your computer; each agent has an On/Off switch, and an unanswered agent is asked on first use; nothing runs on your computer until you answer (if the agent or chat stops while the card is open, nothing is saved and you are asked again). Updating from a build with **Ask every time** / **Always allow** resets every agent to not asked yet (an agent switched Off stays Off). To keep an agent off your computer entirely (a shared code-review agent on Hermes Cloud, say), set it to Off; other agents keep their own setting. The setting is stored by the Desktop app on this computer, never on the agent's machine, so an agent cannot change it. In the classic interface the row for the agent you are talking to is under Settings -> Gateways -> Primary gateway.
- v1.0.2: the setting became per agent (v1.0.0 had one setting per computer, default Off, under Settings -> Your computer).
- v1.0.3 (Connector files on your computer): for supported connector tools the agent sets `device="user"` (for example "save the attachment to `./invoices` on my computer"); a relative path starts in the chat's working directory on your computer, and the Hermes CLI there must support `hermes connector-transfer`. For downloads, `pull_to` names a folder: an attachment can go into an existing folder without replacing a file; a whole directory needs a missing or empty folder; Hermes keeps no sync record. If you decline, disconnect, or lack a compatible CLI, the transfer stops and Hermes does not retry on the agent's machine. Without `device="user"`, connectors use the agent's local files or a mounted Docker path; automatic downloads on a local agent go to `downloads/connectors` under its profile and expire after seven days.
- Applies when Hermes Desktop is connected to an agent on another machine (a remote gateway, an SSH connection or Hermes Cloud). It appears only in the Desktop app (never in the web dashboard); an agent running on this same computer already acts here. 
- Messaging-platform conversations are excluded: neither their turns (a Slack channel, a Telegram group, any messaging DM) nor subagents they start get the `device` parameter, and `/handoff` of a local chat to a messaging platform withdraws the bound device route at once.
- Changing the setting takes effect at the agent's next turn. Turning it on, or chatting from a different computer, changes the agent's tools and system prompt, so that turn starts a fresh prompt cache. Turning an agent Off in a chat that already used your computer keeps the tools and prompt as they were: a `device="user"` call is refused at once, nothing reaches your computer, and the agent is told where to turn it back on; turning it on again restores that chat's access. A chat started while the agent is Off never gets the `device` parameter.
- The system prompt gets a short "User's computer" section (OS and version, architecture, hostname, user name, home folder, the shell commands run with, the starting folder). Background commands work: `terminal(background=true, device="user")` starts the process on your computer and `process_manage` polls, reads and stops it there. Turning an agent Off stops its new access and any of its foreground commands still running, but a background command you already approved keeps running (like a server started with `nohup`) and the agent can no longer poll or stop it.
- Shell on your computer: macOS / Linux need `bash`; Windows needs Git Bash from Git for Windows (paths look like `/c/Users/you`; PowerShell via `powershell.exe -NoProfile -Command ...`). Without them nothing can run and the setting says so. Commands run as you, with your environment, in your home folder by default; output is capped (the latest part is kept) and the app enforces the timeout and kills the whole process tree on timeout or interruption.
- Security: the Desktop app is the authority; every action carries a grant the app issued for this chat and this agent, and turning the agent Off revokes its grants at once. Requests go only to the app window that turned the setting on (another viewer of the chat never receives or answers them). If the Desktop app is closed or disconnected, `device="user"` calls fail with a "not connected" error and nothing falls back to the agent's machine. Dangerous-command approvals are judged on the command text before it is sent.
- Computer use on your computer: when the Desktop app finds cua-driver, `computer_use` gains `device`; each call is one action under your setting. Hermes starts a private `cua-driver serve` daemon on your computer on the first call (a socket in your temp folder) and stops it when the chat's computer-use session ends; it always runs in cua-driver's standard permission mode even under `/yolo`, and the `bounded` mode is refused. Screenshots are written to a file on your computer and read back through the app. When the agent's own machine has no computer-use driver, `computer_use` is still offered for `device="user"` only. Tested on Linux (X11).
- A backend older than per-agent settings (or a standalone dashboard) does not say which agent a request comes from. The app then never guesses from the agent on screen: such a request is refused when any agent on that machine is Off, and otherwise asks on a card whose answer covers that chat only. Deleting an agent from the Desktop app removes its setting (a new agent of the same name is asked again; renaming keeps it); removing a connection, or pointing it at another machine, removes the settings of every agent on it.
- Wire contract (developers): `client.capabilities {device}` (`UserDeviceDescriptor`, whose `off_profiles` names the agents on that backend set to Off; sent only when the answer says `device_bridge_profiles`) answered with `device_bridge: true`, and the server-to-client requests `device.authorize`, `device.exec`, `device.cancel` and `device.release`; the gateway keeps one sticky device per session.
- v1.1.1: approval cards say where a command runs (**Runs on your computer**, or the SSH host / container / sandbox) and tool rows that acted on your computer carry a **Your computer** badge. Inside the Hermes home only its `workspace` folder can receive downloads.
- Source: https://hermesagent.com/docs/user-guide/features/execution-on-this-computer (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; condensed; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Computer Use](./computer-use.md)
- [Web Dashboard](./web-dashboard.md)
