---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Admin API usage events query

Query team usage events with filtering and pagination from `POST /teams/filtered-usage-events`.

## Signature / Usage

```bash
curl -X POST https://api.cursor.com/teams/filtered-usage-events \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "startDate": 1748411762359,
    "endDate": 1751003762359,
    "email": "developer@company.com",
    "page": 1,
    "pageSize": 25
  }'
```

## Options / Props

| Parameter | Type | Description |
| --- | --- | --- |
| `startDate` | number | Start date in epoch milliseconds, inclusive |
| `endDate` | number | End date in epoch milliseconds, inclusive |
| `userId` | number | Filter by specific user ID |
| `page` | number | Page number (1-indexed). Default: `1` |
| `pageSize` | number | Results per page. Default: `100`. Maximum: `1000` |
| `email` | string | Filter by user email address |
| `serviceAccountId` | string | Filter by service account ID |
| `cloudAgentId` | string | Filter by cloud agent run ID; `*` returns all cloud agent runs |
| `automationId` | string | Filter by automation UUID; `*` returns all automations |
| `hostingType` | string | `CLOUD`, `SELF_HOSTED`, `SELF_HOSTED_POOL`, or `SELF_HOSTED_MACHINE` |
| `product` | string | `grok-bot` or `cursor` |

## Notes

- Data is aggregated hourly; poll at most once per hour. Rate limit is 60 requests per minute per team.
- Multiple filters combine with `AND`. Unrecognized `hostingType` or `product` values return `400`.
- To reconcile costs with `/teams/spend`, sum `chargedCents` across events.
- Self-hosted compute runs on your own machines and is never metered; `hostingType` covers inference spend only.
- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-07)

## Related

- [Cloud Agents API create agent and run](./cloud-agents-api-create-run.md)
- [admin-api reference](../references/account/admin-api.md)
