---
source: https://docs.grok.com/build/features/remote-control
---

# Remote control

Remote Control lets you start, follow, and answer sessions on one computer from another device: Grok Build for iOS, or another computer running Grok Build. The session stays on the first computer, so commands, file edits, and tests still run there.

## Signature / Usage

Open a session and run `/remote`. Press `Enter` on the **Remote Control** row and wait for it to read `Connected`. Remote Control stays on after you close the panel.

```text
/remote
```

To turn it off, set `remote_control = false` under `[features]` in `~/.grok/config.toml` and restart every Grok on this computer.

```text
remote_control = false
GROK_REMOTE_CONTROL=0
```

## Options / Props

### Connection states

Once it's on, the **Remote Control** row can show:

| State | What it means | What to press |
| ----- | ------------- | ------------- |
| `Connecting…` | Grok is connecting, or trying again after a failure | Wait. If it stays, read **Last failure** |
| `Offline` | The connection stopped. A **Last failure** row says why | `Enter` when the bottom bar shows `Enter reconnect` |
| `Paused` | Turned on, but not accepting devices | `Enter` to resume |
| `Pausing…` | You paused, and another Grok window is still letting go of the connection | Wait |
| `On in another Grok window` | Another Grok window or editor on this computer holds the connection | `t` to move it here |
| `Taking over from another Grok window…` | You pressed `t`, and the other window hasn't let go yet | Wait |
| `Another Grok window took over` | This window held the connection until another one took it | `t` to take it back |

### Pausing and removing

| To | In `/remote`, press | Effect |
| -- | ------------------- | ------ |
| Pause | `Enter` on **Remote Control**, or `p` when the bottom bar shows `Enter reconnect` | Paired devices stay paired. Only the account that turned Remote Control on can resume |
| Remove one device | `x` on the device | Removed at once. It must pair again |
| Remove this computer | `x`, then `Enter`, on **Remote Control** | Every device must pair again |

## Notes

- Requires Grok Build 2.0 or later, and the device signs in to the same account. The computer stays reachable while Grok is running on it: in the TUI, or in an editor or app that runs `grok agent stdio`. A `grok -p` run doesn't count. Closing Grok doesn't turn Remote Control off; it reconnects the next time Grok starts. To stop access, pause or remove the computer.
- The **Computer name** row holds the name your devices see; press `Enter` on it to change it. The **Target** row shows the computer's id.
- `/remote` needs an open session in the full-screen view, so it doesn't open from the dashboard or the welcome screen. In minimal mode, run `/fullscreen` first.
- Pairing: a device can control the computer only after you approve it there once: both screens show a short code, and you approve when the codes match. Approve only a request you started yourself. When Grok Build for iOS asks to pair, run `/remote`, select the device tagged `asking` under **Controlling this computer**, compare its code with the app, and press `Enter` to approve or `x` to reject.
- Computer to computer (desk computer from a laptop): (1) on the desk computer, turn Remote Control on; (2) on the laptop, run `/remote`, select the desk computer under **Computers you control**, press `Enter` to request access; (3) on the desk computer, run `/remote`, compare the code, approve the laptop; (4) on the laptop, press `r`, then `Enter` on the desk computer to connect. Connecting starts a new session, so Grok asks first if your current one has content.
- While connected, new sessions open on the other computer, and the session header shows its name. You can't switch a session on another computer to plan mode or ask mode; its prompts run in the mode the other computer shows. Actions that work on the computer you're typing on are refused, such as `!` shell commands, `/btw`, `/fork`, `/rewind`, `/goal`, `/delete`, `/rename`, `/compact`, git actions, and hook, plugin, and skill toggles. Most refusals end with `; the session is on "<name>"`. `/new` isn't refused, but it opens the session without a worktree, in the other computer's own folders.
- To go back, run `/remote` and press `Enter` on the connected computer. `x`, then `Enter`, removes the pairing.
- Nothing outside the panel shows whether Remote Control is on; run `/remote` to check.
- A paired device can: read sessions in folders the computer has already opened and start new ones there; send a message with up to 8 images (text and images together under 1 MiB) and choose its model from those the computer allows; add a message to a running turn, stop a turn, or cancel a queued message; answer or skip a question, and allow a tool call once or reject it.
- A paired device can't open a folder the computer has never opened or add an always-allow rule. It can decline an MCP form, a plan, or a sign-in prompt, but can't accept one. A device's turn runs in the mode the TUI shows for that session, and tool calls still go through the computer's permissions and sandbox.
- `GROK_REMOTE_CONTROL=0` turns it off only for the Grok you start with it.
- Troubleshooting: if `/remote` isn't in the slash menu, run `grok --version`; before 2.0 the command doesn't exist. `the relay needs a signed-in login, not an API key` means sign in with `/login`. **Can't resume** or **Can't take over** means another account turned Remote Control on. `<organization> forbids Remote Control` or `remote control is denied by policy` means the organization doesn't allow it; ask an administrator. `"<name>" did not answer in time` means the other computer isn't reachable; check that Grok is running there and `/remote` reads `Connected`.
- Grok Build's Remote Control is a separate product feature from Claude Code Remote Control (anthropic-claude-code-surfaces skill), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill).
- Source: https://docs.grok.com/build/features/remote-control (retrieved 2026-12-07)

## Related

- [Permissions](./permissions.md)
- [Sandbox](./sandbox.md)
- [Dashboard](./dashboard.md)
