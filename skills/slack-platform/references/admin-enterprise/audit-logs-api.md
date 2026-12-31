---
source:
  - https://docs.slack.dev/admins/audit-logs-api
  - https://docs.slack.dev/reference/audit-logs-api
  - https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference
---

# Audit Logs API

Read-only REST API for querying who did what across an Enterprise org, typically to feed SIEM tools.

## Signature / Usage

Base URL `https://api.slack.com/audit/v1/`; `GET` only.

```http
GET /audit/v1/logs HTTP/1.1
Host: api.slack.com
Accept: application/json
Authorization: Bearer xoxp-...
```

```text
https://api.slack.com/audit/v1/logs?oldest=1521214343&action=user_login&actor=W123AB456
```

One event (actor, action, entity, context):

```json
{
   "entries":[
      {
         "id":"0123a45b-6c7d-8900-e12f-3456789gh0i1",
         "date_create":1521214343,
         "action":"user_login",
         "actor":{
            "type":"user",
            "user":{
               "id":"W123AB456",
               "name":"Charlie Parker",
               "email":"bird@slack.com"
            }
         },
         "entity":{
            "type":"user",
            "user":{
               "id":"W123AB456",
               "name":"Charlie Parker",
               "email":"bird@slack.com"
            }
         },
         "context":{
            "location":{
               "type":"enterprise",
               "id":"E1701NCCA",
               "name":"Birdland",
               "domain":"birdland"
            },
            "session_id": "847288190092",
            "ip_address":"1.23.45.678"
         }
      }
    ]
}
```

## Options / Props

Endpoints:

| Endpoint | Returns | Auth |
| --- | --- | --- |
| `GET /schemas` | Object types with short descriptions | Not required |
| `GET /actions` | Action names with short descriptions | Not required |
| `GET /logs` | Audit events | Required |

`/logs` query filters (all optional, combined with AND via `&`):

| Name | Type | Description |
| --- | --- | --- |
| `latest` | Integer | Newest Unix time, inclusive |
| `oldest` | Integer | Oldest Unix time, inclusive; nothing before March 2018 |
| `limit` | Integer | Optimistic result count, max `9999` |
| `action` | String | One or more comma-separated actions, max `30` |
| `actor` | String | User ID; `USLACKSECURITY` for Slack Security credential resets |
| `entity` | String | Target ID (channel, workspace, org, file) |

Event parts:

| Part | Content |
| --- | --- |
| `actor` | Always a user. eDiscovery `file_downloaded` / `file_downloaded_blocked`: the app installer. No actor: placeholder `USLACKUSER` |
| `action` | Action string |
| `entity` | Target: user `W`, channel `C`, file `F`, app `A`, workspace `T`, enterprise `E` |
| `context` | Workspace or Enterprise; may include `ua`, `ip_address`, `session_id`, `app` |
| `details` | Optional extras such as previous values |

`context.app` (only for app-triggered events): `id`, `name`, `scopes`, `scopes_bot`, `creator`, `team`.

Errors:

| Error | Cause |
| --- | --- |
| `bad_endpoint` | URL does not exist |
| `feature_not_enabled` | Not an Enterprise org |
| `invalid_action` | Unsupported action |
| `invalid_authentication` | Token is not from an org owner or lacks `auditlogs:read` |
| `invalid_cursor` | Cursor does not match the previous response |
| `invalid_range` | Date earlier than when the feature was enabled, or in the future |
| `invalid_workspace` | Workspace is not in an Enterprise org |
| `method_not_allowed` | Method not allowed for this workspace or token |
| `missing_authentication` | Token header missing or malformed |
| `rate_limited` | Too many calls |
| `team_not_authorized` | Installed on a workspace instead of the org |
| `too_many_actions` | More than 30 actions |
| `user_not_authorized` | Installer is not an org owner |

## Notes

- Requires an Enterprise plan and a user token (`xoxp`) of an org owner with `auditlogs:read`; org administrator tokens are not supported.
- Install: add `auditlogs:read` under User Token Scopes, activate public distribution, run OAuth via the Sharable URL as org Owner, and choose the organization in the installer. If installation fails, you may need to add a bot scope.
- Rate limit: Tier 3, up to 50 calls per minute, counted per organization rather than per app.
- Up to 9,999 events per request, newest first; use [cursor pagination](https://docs.slack.dev/apis/web-api/pagination#cursors). Events sharing a timestamp can exceed `limit`.
- No message content is exposed (use e-Discovery or DLP for that), no write methods, and no automatic judgment of whether an action was appropriate.
- The action list is a subset of Slack events and grows over time.

## Related

- [Actions: AI, app, canvas, channel, files](./audit-actions-apps-content.md)
- [Actions: Salesforce, Slack Connect, MCP, workflows](./audit-actions-integrations.md)
- [Actions: users, user groups, organization](./audit-actions-users-org.md)
- [Actions: preferences](./audit-actions-preferences.md)
- [Anomalous events](./anomalous-events.md)
