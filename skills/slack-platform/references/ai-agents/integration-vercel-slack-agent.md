---
source: https://docs.slack.dev/ai/vercel-slack-agent-skill
---

# Vercel Slack Agent Skill

A third-party agent skill that scaffolds, tests and deploys a Slack agent on Vercel using eve and Vercel Connect.

## Signature / Usage

```
npx skills add vercel-labs/slack-agent-skill
```

In the coding agent:

```
/slack-agent new
```

Connector creation, then deployment:

```
vercel connect create slack --name my-agent --triggers
vercel connect attach slack/my-agent --triggers --trigger-path /eve/v1/slack --yes
```

```
/slack-agent deploy
```

## Options / Props

| Item | Value |
| --- | --- |
| Scaffolding | `npx eve@latest init` (Node 24+) |
| Default model | `anthropic/claude-sonnet-5` via Vercel AI Gateway (no API key on Vercel) |
| Credentials | Vercel Connect issues short-lived scoped tokens; no `SLACK_BOT_TOKEN` or `SLACK_SIGNING_SECRET` |
| Environment variable | `SLACK_CONNECTOR` only |
| Local testing | `eve dev` terminal UI |
| Deploy | `eve deploy` from a project committed to GitHub |

Project layout: `agent/instructions.md`, `agent/agent.ts`, `agent/channels/slack.ts`, `agent/tools/*.ts` (filename is the tool name), plus schedule definitions.

## Notes

- Slack events reach deployments only, so the Slack surface cannot be tested locally; instructions, tools and the conversation loop can.
- The connector flow opens a browser to install it and select bot scopes and trigger events such as `app_mention` and `message.im`. No webhook URLs need updating in the app manifest.
- Sessions are durable through the Workflow SDK; add a database only to keep history across sessions.
- Docs: [eve](https://eve.dev/docs), [Vercel Connect](https://vercel.com/kb/guide/vercel-connect).
