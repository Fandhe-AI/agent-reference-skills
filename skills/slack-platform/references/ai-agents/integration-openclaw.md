---
source: https://docs.slack.dev/ai/openclaw-slack-plugin
---

# OpenClaw Slack Plugin

Connects an OpenClaw agent to Slack through assistant threads, `/openclaw` and channel mentions.

## Signature / Usage

```bash
openclaw plugins install @openclaw/slack
```

Socket Mode (recommended, no public URL):

```bash
export SLACK_APP_TOKEN=xapp-...
export SLACK_BOT_TOKEN=xoxb-...
```

HTTP mode:

```bash
export SLACK_SIGNING_SECRET=your-signing-secret
export SLACK_BOT_TOKEN=xoxb-...
```

```bash
openclaw gateway
```

## Options / Props

| Transport | Needs |
| --- | --- |
| Socket Mode | App-level token with `connections:write`, bot token |
| HTTP | Signing secret, bot token, public request URL (e.g. `/slack/events`) set under Event Subscriptions, Interactivity & Shortcuts and Slash Commands |

## Notes

- Create the app from the pre-configured manifest buttons on the [source page](https://docs.slack.dev/ai/openclaw-slack-plugin). Set up the agent first with the [OpenClaw guide](https://docs.openclaw.ai/start/getting-started).
- HTTP suits running multiple copies of the app. Start the gateway before Slack's URL verification challenge.
- Manifest bot scopes include `assistant:write`, `chat:write`, `commands`, history/read scopes for channels, groups, IM and MPIM, and files, pins, reactions, emoji, users and usergroups access.
- The source shows Windows commands with `set` in a `powershell` block; `set` does not define environment variables in PowerShell, so it appears intended for `cmd.exe`.
