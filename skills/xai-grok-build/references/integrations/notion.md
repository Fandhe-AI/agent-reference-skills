---
source: https://docs.grok.com/build/agents-window/integrations/notion
---

# Notion

Delegate specs, tasks, and comments to Grok Build agents from Notion. Agents run in a sandboxed Cloud Agent VM; the integration is in beta for Notion Business or Enterprise plans.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/integrations/slack

```bash
@Cursor with opus, fix the login bug in backend-api
```

Install: in Notion go to Agents in the sidebar > New Agent > Grok Build; pick a default template (for example Code Q&A or Bug Triage) or start from scratch; enter a Grok Build API key from the dashboard (https://grok.com/dashboard/api-keys); add the pages, databases, and spaces the agent needs; save.

## Notes

- Requirements: GitHub connected to your Grok Build account and a Grok Build User API Key created during setup. Usage is billed through your existing account at no extra cost, like Cloud Agent usage.
- The connection is tied to your personal API key. Repos, environment, and connections come from your Grok Build agent setup in the Grok Dashboard. Each agent can access only content shared in Notion; permissions are set per agent.
- Mention the agent in a comment on a spec or page (comments are most reliable) and approve page access the first time; click View chat to open the conversation. Assign a task on a task database or board: the agent updates task status, posts progress as comments, and links pages or PRs.
- Troubleshooting: confirm the page or database is listed in Tools & access; for GitHub failures confirm Contents: read/write and Pull requests: read/write scopes, SSO or org approval, the default repository, and token expiry; confirm the agent mentioned trigger is on.
- Agent runs respect existing privacy settings, including zero data retention (ZDR).
- The fenced snippet is borrowed from the Slack page for syntax illustration only; Notion itself uses @-mentions of the agent in comments, not `@Cursor` commands.
- Source: https://docs.grok.com/build/agents-window/integrations/notion (retrieved 2026-12-07)

## Related

- [Slack](./slack.md)
- [Jira](./jira.md)
