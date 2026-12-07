---
source: https://docs.grok.com/build/agents-window/integrations/notion
---

# Notion

Delegate specs, tasks, and comments to Grok Build agents from Notion. Agents run in a sandboxed Cloud Agent VM; the integration is in beta for Notion Business or Enterprise plans.

## Signature / Usage

Example prompts to leave in a comment that @-mentions the agent:

```text
"Make a plan for this spec. Wait for approval."
"Review this doc and flag anything unclear."
"Turn this into a checklist of concrete tasks and then open PRs for each."
```

Install: in Notion go to Agents in the sidebar > New Agent > Grok Build; pick a default template (for example Code Q&A or Bug Triage) or start from scratch; enter a Grok Build API key from the dashboard (https://grok.com/dashboard/api-keys); add the pages, databases, and spaces the agent needs; save.

## Notes

- Requirements: GitHub connected to your Grok Build account and a Grok Build User API Key created during setup. Usage is billed through your existing account at no extra cost, like Cloud Agent usage.
- The connection is tied to your personal API key. Repos, environment, and connections come from your Grok Build agent setup in the Grok Dashboard. Each agent can access only content shared in Notion; permissions are set per agent.
- Mention the agent in a comment on a spec or page (comments are most reliable) and approve page access the first time; click View chat to open the conversation. Assign a task on a task database or board: the agent updates task status, posts progress as comments, and links pages or PRs.
- Troubleshooting: confirm the page or database is listed in Tools & access; for GitHub failures confirm Contents: read/write and Pull requests: read/write scopes, SSO or org approval, the default repository, and token expiry; confirm the agent mentioned trigger is on.
- Agent runs respect existing privacy settings, including zero data retention (ZDR).
- This page has no code. The fenced block lists the page's own example prompts verbatim; they are typed in a Notion comment that @-mentions the agent (not as `@Cursor` commands as in Slack).
- Source: https://docs.grok.com/build/agents-window/integrations/notion (retrieved 2026-12-07)

## Related

- [Slack](./slack.md)
- [Jira](./jira.md)
