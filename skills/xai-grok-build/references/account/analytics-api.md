---
source: https://docs.grok.com/build/agents-window/account/teams/analytics-api
---

# Analytics API

Insights into your team's Grok Build usage: AI-assisted coding metrics, active users, model usage, and more. Uses Basic Authentication. Most endpoints need an admin-scoped API key (`admin:*`); Bugbot review analytics need `read:*`. Generate keys at https://grok.com/dashboard/api-keys. Availability: enterprise teams only.

## Signature / Usage

```bash
curl -X GET "https://api.cursor.com/analytics/team/agent-edits" \
  -u YOUR_API_KEY:
```

Response:

```json
{
  "data": [
    {
      "event_date": "2025-01-15",
      "total_suggested_diffs": 145,
      "total_accepted_diffs": 98,
      "total_rejected_diffs": 47,
      "total_green_lines_accepted": 820,
      "total_red_lines_accepted": 160,
      "total_green_lines_rejected": 210,
      "total_red_lines_rejected": 60,
      "total_green_lines_suggested": 1030,
      "total_red_lines_suggested": 220,
      "total_lines_suggested": 1250,
      "total_lines_accepted": 980
    },
    {
      "event_date": "2025-01-16",
      "total_suggested_diffs": 132,
      "total_accepted_diffs": 89,
      "total_rejected_diffs": 43,
      "total_green_lines_accepted": 740,
      "total_red_lines_accepted": 150,
      "total_green_lines_rejected": 185,
      "total_red_lines_rejected": 55,
      "total_green_lines_suggested": 925,
      "total_red_lines_suggested": 175,
      "total_lines_suggested": 1100,
      "total_lines_accepted": 890
    }
  ],
  "params": {
    "metric": "agent-edits",
    "teamId": 12345,
    "startDate": "2025-01-01",
    "endDate": "2025-01-31"
  }
}
```

Daily active users:

```bash
curl -X GET "https://api.cursor.com/analytics/team/dau?startDate=14d&endDate=today" \
  -u YOUR_API_KEY:
```

Conversation insights:

```bash
curl -X GET "https://api.cursor.com/analytics/team/conversation-insights?startDate=2026-03-01&endDate=2026-03-07&include=intents,complexity,categories,guidanceLevels,workTypes&users=alice@example.com,bob@example.com" \
  -u YOUR_API_KEY:
```

Bugbot review analytics:

```bash
curl --get https://api.cursor.com/analytics/team/bugbot-reviews \
  -u YOUR_API_KEY: \
  --data-urlencode 'startDate=2026-06-01' \
  --data-urlencode 'endDate=2026-06-29' \
  --data-urlencode 'repo=github.com/your-org/your-repo' \
  --data-urlencode 'prNumber=42' \
  --data-urlencode 'page=1' \
  --data-urlencode 'pageSize=100'
```

## Options / Props

### Team-level endpoints

| Method | Path | Returns |
| --- | --- | --- |
| GET | `/analytics/team/agent-edits` | Accepted AI-suggested edits per day (suggested/accepted/rejected diffs and green/red lines) |
| GET | `/analytics/team/tabs` | Tab autocomplete suggestions, accepts, rejects and line counts per day |
| GET | `/analytics/team/dau` | Daily active users (`dau`, `cli_dau`, `cloud_agent_dau`, `bugbot_dau`) |
| GET | `/analytics/team/client-versions` | Agents Window version distribution (`client_version`, `user_count`, `percentage`) |
| GET | `/analytics/team/models` | `model_breakdown` per day (messages and users per model) |
| GET | `/analytics/team/top-file-extensions` | Top 5 file extensions per day by suggestion volume |
| GET | `/analytics/team/mcp` | MCP adoption by `tool_name` and `mcp_server_name` |
| GET | `/analytics/team/commands` | Command adoption by `command_name` |
| GET | `/analytics/team/plans` | Plan mode adoption by model (`default` means Auto) |
| GET | `/analytics/team/skills` | Skills adoption by `skill_name` |
| GET | `/analytics/team/ask-mode` | Ask mode adoption by `model` |
| GET | `/analytics/team/conversation-insights` | Aggregate Conversation Insights (no raw content) |
| GET | `/analytics/team/leaderboard` | Team members ranked by AI usage (separate Tab and Agent leaderboards) |
| GET | `/analytics/team/bugbot` | Per-PR Bugbot review analytics |
| GET | `/analytics/team/bugbot-reviews` | One item per completed Bugbot review (`read:*` scope) |

### Common query parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `startDate` | string | No | Start of the period; default 7 days ago |
| `endDate` | string | No | End of the period; default today |
| `users` | string | No | Comma-separated emails or `user_...` IDs (mixable); only those users are returned |

### Endpoint-specific parameters

| Endpoint | Parameter | Description |
| --- | --- | --- |
| conversation-insights | `include` (required) | `intents`, `complexity`, `categories`, `guidanceLevels`, `workTypes`; comma-separated or repeated |
| leaderboard | `page`, `pageSize` | Page (1-indexed, default 1); users per page (default 10, max 500) |
| bugbot | `prState`, `repo`, `page`, `pageSize` | `merged` (default) or `all`; repository filter normalized to `host/owner/repo`; page size default 100, max 250 |
| bugbot-reviews | `repo`, `prNumber`, `dryRun`, `page`, `pageSize` | Repository and PR filters; `true` for dry-run only, `false` for posted only; page size default 100, max 250 |

### Date formats

| Format | Meaning |
| --- | --- |
| `YYYY-MM-DD` | Recommended |
| ISO 8601 timestamp | Time is ignored; resolved to the day (00:00:00 UTC) and prevents cache hits |
| `now` or `today` | Current date |
| `yesterday` | Yesterday |
| `<number>d` | Days ago (`7d`, `30d`) |

## Notes

- If both dates are omitted the API returns the last 7 days. Date ranges are limited to a maximum of 30 days.
- Conversation insights: `intents` and `complexity` describe whole conversations; `categories`, `guidanceLevels`, and `workTypes` describe segments. Returns `401` when Disable Conversation Insights is on in team settings. SCIM group filtering is dashboard-only.
- Leaderboard: when filtering by users, those users appear with their actual team-wide rank. Bugbot analytics lists a PR when a successful review started inside the range; `reviews` and `issues` cover only in-range reviews.
- Bugbot reviews: includes posted and dry-run reviews; dry-run findings return `title`, `description`, and `locations` and have `comment_id: null` and `resolution_status: null`; `cost_cents` is `null` when the review isn't billed separately; `pr_author` is the SCM username. Trigger a dry run with `POST /bugbot/review` and `"dryRun": true`.
- Rate limits (per team, reset every minute): team-level 100 requests per minute, by-user 50; exceeding returns `429 Too Many Requests`. Both levels support ETags (`If-None-Match`). Use by-user pagination for teams over 100 users, filter by users where possible, and keep each request within the 30-day maximum (the official best practices also say "1-3 months", which conflicts with that limit).
- Responses use the metric name in `params.metric` (for example `tabs`, `top-files`, `client-versions`, `ask-mode`). This page condenses per-endpoint response samples; each official section carries a full sample.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/analytics-api (retrieved 2026-12-07)

## Related

- [Analytics API: by-user endpoints](./analytics-api-by-user.md)
- [Usage analytics](./analytics.md)
- [AI Code Tracking API](./ai-code-tracking-api.md)
- [Team Admin API](./admin-api.md)
