---
source: https://docs.grok.com/build/agents-window/cloud-agent/mobile
---

# Grok Build for iOS and Android

Native mobile app for controlling agents running in the cloud and on your local computer: start agents, follow their work, and review and merge their pull requests from iPhone, iPad, or an Android phone or tablet. Runs on the same backend as cursor.com/agents and the desktop Agents Window.

## Signature / Usage

Hand a local Agents Window session to the cloud and direct it from your phone: in the agent's input on your computer, run the command, then send your next message.

```text
/remote-control
```

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/mobile (retrieved 2026-12-24)
- Search the App Store or Google Play for **Grok Build**; updating keeps your sign-in and agents. iOS: iPhone with iOS 26.0 or later or iPad with iPadOS 26.0 or later. Android: phones, tablets, and foldables with Android 9 or later and Google Play. The app is in English. Available on Premium, Super, Ultra, Teams, and Enterprise, and on the legacy Start, Pro, Pro+, and Ultra plans. Sign in with your Grok Build account (or SSO).
- Distinct from Claude Code mobile (skill `anthropic-claude-code-surfaces`) and ChatGPT / Codex mobile (`openai-codex`).
- What you can do: run agents on a Cloud machine, a pool, or My Machines; use any model available for cloud agents (maximum context window); long-running agents; follow work live and read subagent transcripts; review and merge PRs (squash, mark ready, update branch, auto-merge, publish, close); slash commands, skills, and automations work as elsewhere; Design Mode; dictation; voice chat (iOS only, including Siri); choose MCP servers per run; push notifications when an agent finishes a turn (iOS and Android); Live Activities for up to eight agents (iPhone only). Agents started on mobile are tagged `source: iosApp`. The app is cache-first.
- iPad layout: chats in the sidebar, review next to a chat, full-width file diffs, Apple Pencil on screenshots.
- Stays on the web: editor, terminal, file browser; secrets and environments; MCP server management; source control setup; automations, rules, and skills config; admin, billing, and usage.
- Moving between devices: agents started anywhere appear in the mobile inbox; mobile agents show up in the desktop Cloud Agents panel. From a local IDE session, push work to a cloud agent first with Move to Cloud, or keep it local and direct it from your phone with Remote Control.
- **Remote Control** (Agents Window only): the agent loop moves to the cloud while its tools keep running on your machine. Requirements: Grok Build 3.9.8 or later (older clients lack the **Settings > Agents** setting and the `/remote-control` command); a supported account with Cloud Agents access; enable under **Settings > Agents**; on Teams and Enterprise an admin must enable Remote Control from Grok Dashboard → Cloud Agents → Self-Hosted (https://grok.com/dashboard/cloud-agents/machines); cloud data storage must be allowed; local or Remote SSH workspace (no Git remote needed); the computer must stay awake and online (**Keep this computer awake** under **Settings > Agents**). Steps: run `/remote-control` and send your next message; open the agent from the app inbox; keep directing it.
- Code locality: repository, secrets, credentials, and build caches stay on your machine; only tool results and the context the model needs cross to Grok Build. Only you can control your agents. Tool calls can't run while your computer is asleep or offline.
- Team controls: admins control Remote Control at Grok Dashboard → Cloud Agents → Self-Hosted; enabling it also enables the team's self-hosted worker access. Admins can see registered computers and paired devices under **Remote Control computers** and use **Manage devices**, **Revoke computer**, or revoke all of a member's computers.
- Cloud Agents need cloud data storage. If you're on Privacy Mode (Legacy), you must switch to Privacy Mode to start agents on mobile (tap **Update**, then confirm **Switch to Privacy Mode**; you can't switch back to Legacy). HIPAA BAA details: https://docs.grok.com/build/agents-window/enterprise/baa

## Related

- [overview.md](./overview.md)
- [capabilities.md](./capabilities.md)
- [setup.md](./setup.md)
- [security-network.md](./security-network.md)
