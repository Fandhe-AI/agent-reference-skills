<!-- source: https://platform.claude.com/docs/en/manage-claude/claude-code-analytics-api / last verified: 2026-12-10 -->

# Claude Code Analytics API

Programmatically access your organization's Claude Code usage analytics and productivity metrics with the Claude Code Analytics Admin API.

## Signature / Usage

```bash
curl "https://api.anthropic.com/v1/organizations/usage_report/claude_code?\
starting_at=2025-09-08&\
limit=20" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `starting_at` | string, required | UTC date `YYYY-MM-DD`; returns metrics for this single day only |
| `limit` | integer | Records per page (default 20, max 1000) |
| `page` | string | Opaque cursor from previous response's `next_page` |
| `core_metrics` | object | `num_sessions`, `lines_of_code.added/removed`, `commits_by_claude_code`, `pull_requests_by_claude_code` |
| `tool_actions` | object | `edit_tool` / `multi_edit_tool` / `write_tool` / `notebook_edit_tool`, each with `accepted`/`rejected` |
| `model_breakdown` | array | Per-model `tokens.input/output/cache_read/cache_creation` and `estimated_cost.amount/currency` |
| `actor` | object | `user_actor` (`email_address`) or `api_actor` (`api_key_name`) |

## Notes

- Authenticate with an Admin API key, an `org:admin` OAuth token, or a personal / service account key scoped to the organization (workspace-scoped keys do not work); the Admin API is not available on the claude.ai Team plan; free to use for all organizations with Admin API access
- Not available on Claude Platform on AWS; Claude Enterprise (claude.ai) Claude Code activity is reported by the Claude Enterprise Analytics API instead
- Data typically available within 1 hour of activity; only data older than 1 hour is included in responses for pagination consistency
- An actor can have several records per day, one per combination of `terminal_type`, `customer_type` (`api` / `subscription`), `subscription_type` (`enterprise` / `team` / `null`) and `is_remote`; add them up for daily totals
- Tool acceptance rate = `accepted / (accepted + rejected)`
- Only tracks Claude Code usage on the Claude API; excludes Amazon Bedrock, Microsoft Foundry, Google Cloud, and Claude Platform on AWS deployments
- For the Claude Code CLI product itself (not this analytics API), see the anthropic-claude-code skill
- Source: https://platform.claude.com/docs/en/manage-claude/claude-code-analytics-api (retrieved 2026-12-10)

## Related

- [analytics-api](./analytics-api.md)
- [admin-api](./admin-api.md)
- [usage-cost-api](../usage-cost/usage-cost-api.md)
