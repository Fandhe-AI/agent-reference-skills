---
source: https://docs.grok.com/build/agents-window/guides/cloud-agents
---

# Setting up Cloud Agents

Guide for founders and early engineers: a background coding agent runs on its own cloud machine, works on a branch, tests itself, and keeps going while the laptop is closed.

## Signature / Usage

Setup takes about 15 minutes:

1. Connect GitHub (https://grok.com/dashboard/integrations) so agents can work with your repos.
2. Start Cloud Agent setup (https://grok.com/dashboard/cloud-agents) and choose the repositories to include. An agent opens in Grok Build and handles much of the configuration.
3. Set team defaults while setup runs: rules, secrets, and env vars the agent needs to run and test your app.
4. Use the full environment: the agent has its own computer and a full repo; it can test, take screenshots, and attach videos to PRs.

Snippet taken from https://docs.grok.com/build/agents-window/integrations/slack

```bash
@Build with opus, fix the login bug in backend-api
```

## Notes

- Why Cloud Agents matter: autonomous development with self-verification, parallel agents across branches and projects, shipping from Slack or a phone, PRs with screenshots and videos.
- Workflows that pay off quickly: Slack to PR (tag an agent in a thread); phone overnight (Grok Build for iOS and Android); parallel backlog burn-down.
- The source states that on the team that builds Grok Build, more than 40% of pull requests come from Cloud Agents (linking to a cursor.com blog post). The source keeps Cursor names and URLs verbatim; this page makes no claim about their relationship to Grok Build.
- Contact for startup discussions given in the source: support@x.ai.
- Distinct from Claude Code, OpenAI Codex, and OpenCode cloud/background agents; this page describes Grok Build Cloud Agents only.
- Source: https://docs.grok.com/build/agents-window/guides/cloud-agents (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [Slack integration](../integrations/slack.md)
- [Understanding unfamiliar code](./code-understanding.md)
