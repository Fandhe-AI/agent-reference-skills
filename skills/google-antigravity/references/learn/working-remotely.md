---
source: https://antigravity.google/docs/learn/working-remotely
---

# Working remotely

Antigravity has three cross-machine options with similar names: Connect over SSH, Remote Control, and Remote Agents. Ask two questions: where are you typing, and where should Antigravity do the work? Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web.

## Signature / Usage

From a terminal, install the CLI on the server, connect with `ssh`, and run `agy` there:

```bash
ssh user@host
agy
```

## Options / Props

### Which one to pick

| Option | Pick it when |
| --- | --- |
| **[Connect over SSH](../app-agent/ssh.md)** | Your files live on a remote Linux server, and you want to open them from the App on your laptop. |
| **[Remote Control](../app-agent/remote-control.md)** | Your files and tools live on your own computer, and you want to check in or approve steps from your phone or another browser. |
| **[Remote Agents](../app-agent/remote-agents.md)** | You want Antigravity to run in Google's cloud using GitHub, Google Drive, or uploaded files so your laptop can stay off. |

### Key limits

| What to check | Connect over SSH | Remote Control | Remote Agents |
| --- | --- | --- | --- |
| **Who can use it** | Personal and business plans; requires a 64-bit Linux server. | Same Google Account on both devices (subject to plan and org policy). | All personal Google Account plans (including Free and Google AI Plus), plus eligible Gemini Team plans and [Google Workspace pay-as-you-go](../get-started/workspace-accounts.md) when enabled by an administrator (off by default; not Gemini Enterprise). |
| **If your computer sleeps** | Keeps running on the server and reconnects automatically. | Phone or viewer can sleep; your main computer must stay awake. | Keeps running in the cloud while you're offline. |
| **Files and local tools** | Remote server's folders, tools, and customizations. | Your computer's files, unsaved edits, and local tools. | GitHub repositories, Google Drive, or uploads, plus repository or uploaded rules and skills. No local-only folders or tools. |
| **Built-in browser** | Not built in (links open locally; `/browser` can attach to Chrome on the server). | Uses your computer's browser setup (including live view and takeover on mobile). | Runs inside the cloud environment (live view on desktop web and mobile). |

### Fastest way to start

| Option | Antigravity App | Antigravity CLI |
| --- | --- | --- |
| **Connect over SSH** | In the sidebar (requires **Software Engineering** layout), click **Create New Project** > **SSH Host…**, enter your server details, and sign in. | The remote App window is App-only. Install the CLI on the server and run `agy` over `ssh`. |
| **Remote Control** | Open **Settings** > **Environments**, turn on **Enable Remote Control**, and pick your computer at https://antigravity.google.com. | Run `/remote-control` inside a live `agy` chat and open the printed link in your browser (`/remote-control off` disconnects). For an always-on computer, run [`agy remote-control start`](../app-agent/remote-control-daemon.md). |
| **Remote Agents** | In the message box project menu, click **New Project** > **Remote**, attach GitHub repositories, Google Drive files, or uploads, and start chatting (or open https://antigravity.google.com with no install). | Run `agy --remote-agent` to start a cloud chat, `/projects` to attach files, and `agy --remote-agent -c` to resume your last chat. |

## Notes

- Remote Control and Remote Agents work in the native Antigravity Mobile apps (eligibility: https://antigravity.google/docs/mobile/overview/#eligibility) and in any browser at https://antigravity.google.com. Use the device switcher to jump between cloud chats and connected computers. Mobile adds native push notifications, biometric host unlock, and adaptive foldable, tablet, and iPad split views; you can also add the web dashboard to your home screen.
- Check each linked page for full operating system requirements, minimum versions, voice support, and unsupported CLI commands. On work accounts, GitHub resources aren't available in Remote Agents; see [Remote Agents](../app-agent/remote-agents.md).
- For sign-in and microphone tips over SSH, see [CLI sign-in](../get-started/authenticate-cli.md) and [Voice dictation](../cli/command-voice.md).
- If you leave work or a [multi-agent run](./choosing-an-agent-pattern.md) going while you step away, set safe boundaries first: [Permissions and unattended runs](./permissions-and-unattended-runs.md).
- These options are separate from Claude Code remote features (anthropic-claude-code-surfaces), OpenAI Codex cloud (openai-codex), and OpenCode (opencode-usage).
- Source: https://antigravity.google/docs/learn/working-remotely (retrieved 2026-12-23)

## Related

- [Choosing a surface](./choosing-a-surface.md)
- [Permissions and unattended runs](./permissions-and-unattended-runs.md)
- [Remote Agents permissions and limits](../app-agent/remote-agents-permissions-limits.md)
- [Learn overview](./overview.md)
