---
source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api
---

# Organization API: audit logs and Grok Bot computers

`GET /organizations/audit-logs` returns the same events as the team audit log endpoint across every linked team plus organization-level events. The Grok Bot computer operation routes recreate, terminate, or delete hosted computers for a team's members and report progress.

## Signature / Usage

Audit logs (Enterprise only; `auditlogs:read` scope, `admin:*` also works):

```bash
curl -X GET "https://api.cursor.com/organizations/audit-logs?startTime=7d&endTime=now&eventTypes=organization_group,add_user" \
  -u YOUR_ORGANIZATION_API_KEY:
```

Start a Grok Bot computer operation (`202 Accepted`; `admin:*` scope only):

```bash
curl -X POST https://api.cursor.com/organizations/teams/7/grok-bot/operations \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "action": "recreate_vm",
    "userIds": [12345, 12346, 12347],
    "operationId": "3f2a9c1e-8b4d-4e6f-a1c2-5d7e9f0b1a2c"
  }'
```

Response:

```json
{
  "operationId": "3f2a9c1e-8b4d-4e6f-a1c2-5d7e9f0b1a2c"
}
```

Poll an operation:

```bash
curl -X GET "https://api.cursor.com/organizations/teams/7/grok-bot/operations/3f2a9c1e-8b4d-4e6f-a1c2-5d7e9f0b1a2c?limit=100" \
  -u YOUR_ORGANIZATION_API_KEY:
```

Response:

```json
{
  "operationId": "3f2a9c1e-8b4d-4e6f-a1c2-5d7e9f0b1a2c",
  "action": "recreate_vm",
  "state": "partially_succeeded",
  "counts": {
    "total": 3,
    "queued": 0,
    "running": 0,
    "succeeded": 1,
    "skipped": 1,
    "failed": 1,
    "noVmSkipped": 1
  },
  "items": [
    { "userId": 12345, "state": "succeeded", "reason": null },
    { "userId": 12346, "state": "skipped", "reason": "no-box" },
    { "userId": 12347, "state": "failed", "reason": "recreate-already-in-progress" }
  ],
  "itemsTruncated": false,
  "nextCursor": null
}
```

Latest operation for a team:

```bash
curl -X GET https://api.cursor.com/organizations/teams/7/grok-bot/operations/latest \
  -u YOUR_ORGANIZATION_API_KEY:
```

## Options / Props

### Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/organizations/audit-logs` | Organization audit feed |
| POST | `/organizations/teams/:teamId/grok-bot/operations` | Start an operation |
| GET | `/organizations/teams/:teamId/grok-bot/operations/:operationId` | Operation progress |
| GET | `/organizations/teams/:teamId/grok-bot/operations/latest` | Running or most recent operation (`404` until one has run) |

### Audit logs: query parameters

| Name | Type | Description |
| --- | --- | --- |
| `startTime` | string \| number | Start time; defaults to 7 days ago. Same date formats as the team endpoint. |
| `endTime` | string \| number | End time; defaults to now. |
| `eventTypes` | string | Comma-separated `event_type` values. |
| `search` | string | Case-insensitive substring match against `user_email`, `event_type`, and `event_id`; not `event_data`. |
| `users` | string | Comma-separated emails, numeric user IDs, or `user_` public IDs; up to 100; every user must be an organization member. Emails match `user_email` exactly and case-sensitively. |
| `teamId` | number | Restrict to one team; must be linked to the organization or the request returns `403`. |
| `page` | number | Page number (1-indexed); default `1`. |
| `pageSize` | number | 1-500; default `100`. |

Response: `events[]` (`event_id`, `timestamp`, `team_id` (empty for organization-level events such as `organization_group` and `xai_credit_transfer`), `ip_address`, `user_email`, `user_id`, `event_type`, `application_type`, `event_data`), `pagination`, and `params` (echo of `organizationId`, `teamId`, `startDate`, `endDate`, `eventTypes`, `search`, `users`).

### Start operation: request body

| Name | Type | Description |
| --- | --- | --- |
| `action` | string, required | `recreate_vm` (build a replacement computer on the latest image and run Team Setup; Bots, files, logins carry over), `terminate_vm` (delete the current computer, keep the durable disk), `delete_vm_and_data` (delete computer and durable data; can't be undone), `delete_grok_bot_data` (delete all of the member's Grok Bot data; can't be undone). |
| `userIds` | number[], required | Numeric user IDs of current team members who have signed in. 1 to 25,000 IDs; at most 1,000 for `delete_vm_and_data`; at most 100 for `delete_grok_bot_data`. Duplicates ignored; an invalid ID returns `400` and nothing starts. |
| `operationId` | string, required | UUID you generate. Retrying with the same `operationId` returns `202` for the existing operation. Generate a new UUID for every new operation. |

### Poll operation: query parameters and response

| Name | Type | Description |
| --- | --- | --- |
| `limit` | number | Per-member results per page, 1-1000; default `100`. |
| `cursor` | string | `nextCursor` from the previous page. |

Response fields: `operationId`, `action`, `state` (`running`, `succeeded`, `partially_succeeded`, `failed`), `counts` (`total`, `queued`, `running`, `succeeded`, `skipped`, `failed`, `noVmSkipped`), `items` (`userId`, `state` of `queued`, `running`, `succeeded`, `skipped`, `failed`, `reason`; `null` for operations over 1,000 members), `itemsTruncated`, `nextCursor`.

| `reason` | `state` | Meaning |
|----------|---------|---------|
| `no-box` | `skipped` | The member had no running or hibernated computer. Recreate and terminate only |
| `team-member-not-found` | `skipped` | The member left the team while the operation was queued |
| `member-identity-changed` | `skipped` | The member's account changed while the operation was queued |
| `recreate-already-in-progress` | `failed` | The member's computer was already being recreated. Start a new operation for this member once it finishes |
| `delete-already-in-progress` | `failed` | The member's Grok Bot data was already being deleted |
| `delete-failed` | `failed` | The deletion didn't finish |
| `authorization-revoked` | `failed` | The API key that started the operation was revoked, expired, or lost `admin:*` before Grok Build reached this member |

### Operation route errors

| Status | When |
|--------|------|
| `400` | Malformed body or query, an unknown body field, a `userId` that isn't a current member of the team, or too many members |
| `401` | Invalid API key, or the key is missing the `admin:*` scope |
| `404` | The team isn't linked to your organization, or the operation doesn't exist or is no longer available |
| `409` | Another operation is running for the team (start only) |
| `429` | Rate limit exceeded. The response includes a `Retry-After: 60` header |
| `503` | Operations are temporarily unavailable. Retry the same request |

## Notes

- Audit log date range cannot exceed 30 days; events are returned oldest first; rate limit 20 requests per minute per organization. Event types and `event_data` fields are listed on the audit log event types page.
- Grok Bot computer routes: Enterprise only; `admin:*` only (any other scope returns `401`); they take an Organization API key because one computer serves every team a member belongs to. `teamId` must be linked to your organization or `404`. A team runs one operation at a time: starting another returns `409` with `code: "conflict"`, a `message`, and `runningOperationId` (`null` if unidentifiable; use the latest-operation route). Start allows 20 requests per minute per organization; each status route 120.
- Members without a computer are skipped for recreate and terminate; `delete_vm_and_data` and `delete_grok_bot_data` still delete data. A `404` with `Operation not found.` means the operation never started or has aged out; `This operation finished, and its status is no longer available.` means results are no longer held.
- Both routes run the same operations as **Manage Member Computers and Data** in the dashboard.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (retrieved 2026-12-07)

## Related

- [Organization API overview](./organization-api-overview.md)
- [Audit log event types](../enterprise/audit-log-event-types.md)
- [Compliance and monitoring](../enterprise/compliance-and-monitoring.md)
