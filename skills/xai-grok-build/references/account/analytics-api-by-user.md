---
source: https://docs.grok.com/build/agents-window/account/teams/analytics-api
---

# Analytics API: by-user endpoints

By-user endpoints provide the same metrics as the team-level endpoints, organized by individual users with pagination. They suit per-user reports and large teams processed in batches. All follow `/analytics/by-user/{metric}`.

## Signature / Usage

All by-user endpoints return data in this format:

```json
{
  "data": {
    "user1@example.com": [ /* user's data */ ],
    "user2@example.com": [ /* user's data */ ]
  },
  "pagination": {
    "page": 1,
    "pageSize": 100,
    "totalUsers": 250,
    "totalPages": 3,
    "hasNextPage": true,
    "hasPreviousPage": false
  },
  "params": {
    "metric": "agent-edits",
    "teamId": 12345,
    "startDate": "2025-01-01",
    "endDate": "2025-01-31",
    "page": 1,
    "pageSize": 100,
    "userMappings": [
      { "id": "user_abc123", "email": "user1@example.com" },
      { "id": "user_def456", "email": "user2@example.com" }
    ]
  }
}
```

## Options / Props

### Endpoints

| Path | Returns |
| --- | --- |
| `GET /analytics/by-user/agent-edits` | Agent edits by user |
| `GET /analytics/by-user/tabs` | Tab usage by user |
| `GET /analytics/by-user/models` | Model usage by user |
| `GET /analytics/by-user/top-file-extensions` | Top files by user |
| `GET /analytics/by-user/client-versions` | Client versions by user |
| `GET /analytics/by-user/mcp` | MCP adoption by user |
| `GET /analytics/by-user/commands` | Commands adoption by user |
| `GET /analytics/by-user/plans` | Plans adoption by user |
| `GET /analytics/by-user/skills` | Skills adoption by user |
| `GET /analytics/by-user/ask-mode` | Ask mode adoption by user |

### Common query parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `startDate` | Date string | No | Start of the period (default: 7 days ago) |
| `endDate` | Date string | No | End of the period (default: today) |
| `page` | number | No | Page number (default: 1) |
| `pageSize` | number | No | Users per page (default: 100, max: 500) |
| `users` | string | No | Limit pagination to specific users (comma-separated emails or IDs) |

## Notes

- `data` is keyed by user email address, each holding an array of that user's metrics; `params.userMappings` maps emails to public user IDs for the page.
- With `users`, pagination counts include only the specified users (for example, three users out of 500 fit in one page).
- Date formats and shortcuts match the team-level endpoints (maximum range 30 days). By-user endpoints are rate limited to 50 requests per minute per team and support ETags.
- This page covers the shared shape; each metric's per-user fields follow its team-level counterpart.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/analytics-api (retrieved 2026-12-07)

## Related

- [Analytics API](./analytics-api.md)
- [Usage analytics](./analytics.md)
