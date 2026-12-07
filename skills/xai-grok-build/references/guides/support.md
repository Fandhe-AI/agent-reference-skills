---
source: https://docs.grok.com/build/agents-window/guides/support
---

# Grok Build for support

Make the codebase queryable for support: investigate issues, multi-root workspaces, MCP-connected support stacks, ticket automation, documentation updates, and escalation.

## Signature / Usage

Encode support debugging patterns in a rules file:

```text
# Support Debugging Context

## Common issue categories
- "Can't log in" -> Check auth provider status, then session/token issues
- "Missing data" -> Check permissions first, then sync status, then data integrity
- "Slow performance" -> Get timestamp range, check for N+1 queries or missing indexes

## Useful queries
- Find user by email: SELECT * FROM users WHERE email = ?
- Check subscription: SELECT * FROM subscriptions WHERE user_id = ?
- Recent errors: SELECT * FROM error_logs WHERE user_id = ? ORDER BY created_at DESC

## Access notes
- Production logs in Datadog, filter by user_id tag
- Admin panel at /internal/admin for account lookups
- Feature flags in LaunchDarkly dashboard
```

## Notes

- Use Ask mode (`Shift+Tab` and select Ask) to trace code paths without accidental changes.
- Multi-root workspaces open frontend, backend, and docs repositories together, useful when symptoms and root causes live in different services.
- MCP integrations pull ticket context, customer data, and logs (Jira, Salesforce, Datadog; the source's prompts also mention a database and Stripe). The Linear integration or Deeplinks can carry an investigation to engineers.
- Cloud Agents run investigations asynchronously; ticket triage, pattern detection, and documentation gaps are listed use cases.
- Escalating: share the chat, reference specific files and code paths, document what is ruled out, provide reproduction steps.
- Getting started: start with Cloud Agents from Slack, connect support tools, use Ask mode, automate with Background Agents, ship small fixes in Agent mode.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; MCP and Cloud Agents here are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/guides/support (retrieved 2026-12-07)

## Related

- [Sales engineers](./sales-engineers.md)
- [Debugging](./debugging.md)
- [Linear integration](../integrations/linear.md)
