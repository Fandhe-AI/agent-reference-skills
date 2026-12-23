---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Admin and Analytics API (curl)

Read team members, audit logs, billing items, and analytics, and manage repository blocklists and member access, with `curl` and an admin API key.

## Signature / Usage

The Admin and Analytics APIs use Basic authentication with an admin-scoped API key. Replace `YOUR_API_KEY` with your key; never commit a real key. The Analytics API is available only for enterprise teams.

### List team members

```bash
curl -X GET https://api.cursor.com/teams/members \
  -u YOUR_API_KEY:
```

### Read audit logs

```bash
curl -X GET "https://api.cursor.com/teams/audit-logs?users=admin@company.com,developer@company.com&eventTypes=login,add_user" \
  -u YOUR_API_KEY:
```

### Read billing items

```bash
curl -X GET "https://api.cursor.com/v2/teams/billing-items?startTime=2026-10-01T00:00:00Z&endTime=2026-10-08T00:00:00Z&product=grok-bot&pageSize=2" \
  -u YOUR_API_KEY:
```

### List repository blocklists

```bash
curl -X GET https://api.cursor.com/settings/repo-blocklists/repos \
  -u YOUR_API_KEY:
```

### Upsert repository blocklists

> **Warning**: this changes which files Grok Build can read for the listed repositories across your team. It replaces the whole pattern list of each listed repository, so an existing pattern you leave out is no longer blocked. Other repositories are unaffected. The patterns below are examples only.

```bash
curl -X POST https://api.cursor.com/settings/repo-blocklists/repos/upsert \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "repos": [
      {
        "url": "https://github.com/company/sensitive-repo",
        "patterns": ["*.env", "config/*", "secrets/**"]
      },
      {
        "url": "https://github.com/company/internal-tools",
        "patterns": ["*"]
      }
    ]
  }'
```

### Delete a repository blocklist

> **Warning**: this removes a repository's blocklist entry; the repository's files are no longer blocked. Returns 204 No Content.

```bash
curl -X DELETE https://api.cursor.com/settings/repo-blocklists/repos/repo_123 \
  -u YOUR_API_KEY:
```

### Remove a member

> **Warning**: this removes a member from the team. At least one paid member and at least one admin (owner or free-owner) must remain. Provide either `userId` or `email`, but not both.

```bash
curl -X POST https://api.cursor.com/teams/remove-member \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "email": "developer@company.com"
  }'
```

Remove by user ID:

```bash
curl -X POST https://api.cursor.com/teams/remove-member \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "userId": "user_PDSPmvukpYgZEDXsoNirw3CFhy"
  }'
```

### List a member's sessions

```bash
curl -X GET "https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions?limit=50" \
  -u YOUR_API_KEY:
```

### Revoke member sessions

> **Warning**: revoking all sessions signs the member out everywhere, across every team and organization they belong to and for personal use. The member stays on your team and can sign in again.

Revoke one session:

```bash
curl -X POST https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions/revoke \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "sess_web_8f2c41",
    "type": "web"
  }'
```

Revoke all sessions (signs the member out everywhere):

```bash
curl -X POST https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions/revoke \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "allSessions": true
  }'
```

### Read analytics

Most endpoints require an admin-scoped API key with `admin:*` scope.

```bash
curl -X GET "https://api.cursor.com/analytics/team/agent-edits" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/team/tabs" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/team/dau?startDate=14d&endDate=today" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/team/client-versions" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/team/models" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/team/top-file-extensions?startDate=30d&endDate=today" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/team/mcp" \
  -u YOUR_API_KEY:
```

## Notes

- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/account/teams/analytics-api (retrieved 2026-12-07)
- `startDate` and `endDate` default to 7 days ago and today; `users` filters by comma-separated emails or user IDs.
- Not listed here: daily usage data, spend, filtered usage events, spend limits, directory groups, the AI code tracking API, and the organization admin API; see the reference pages below.
- These are the Grok Build team APIs, separate from the Claude Admin API and the OpenAI Administration API (see the anthropic-admin-platform and openai-platform-ops skills).

## Related

- [Admin API](../references/account/admin-api.md)
- [Admin API members and limits](../references/account/admin-api-members-and-limits.md)
- [Analytics API](../references/account/analytics-api.md)
- [Service accounts](../references/account/service-accounts.md)
