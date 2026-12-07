---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: automations and worker tokens

Endpoints to list and get automations, change an automation's model, and mint one-hour user-scoped worker tokens.

## Signature / Usage

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/automations?scope=team&teamId=456&limit=20' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/automations/7f3c2a1b-4d5e-4f6a-8b9c-0d1e2f3a4b5c \
  -u YOUR_API_KEY:
```

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/automations/7f3c2a1b-4d5e-4f6a-8b9c-0d1e2f3a4b5c \
  -u YOUR_API_KEY: \
  -H 'Content-Type: application/json' \
  --data '{
    "modelSelection": {
      "modelId": "composer-2",
      "parameters": [{ "id": "fast", "value": "true" }]
    }
  }'
```

Worker token by email:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/sub-tokens \
  --header "Authorization: Bearer $CURSOR_SERVICE_ACCOUNT_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "forUserEmail": "alice@company.com"
  }'
```

By user ID:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/sub-tokens \
  --header "Authorization: Bearer $CURSOR_SERVICE_ACCOUNT_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "forUserId": 42
  }'
```

```json
{
  "accessToken": "eyJ...",
  "expiresAt": "2026-04-24T19:00:00.000Z",
  "userId": 42,
  "teamId": 456
}
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `GET /v1/automations` | List visible automations, newest first (`scope` `personal` or `team`, `teamId`, `limit` default 20 max 100, `cursor`) |
| `GET /v1/automations/{id}` | Get one automation (id is a UUID) |
| `PATCH /v1/automations/{id}` | Change the model; body is `modelSelection` only |
| `POST /v1/sub-tokens` | Create a one-hour user-scoped worker token; body is exactly one of `forUserEmail` or `forUserId` |

Automation object fields:

| Field | Type | Description |
| :-- | :-- | :-- |
| `id` | string | Automation ID, a UUID. |
| `name`, `description` | string | Display name; description or empty string. |
| `enabled` | boolean | Whether the triggers start runs. |
| `scope` | string | `USER` (private) or `TEAM`, `TEAM_VISIBLE`, `TEAM_EDITABLE`, `TEAM_EDITABLE_USER`. |
| `ownerUserId`, `teamId` | number or null | Owner and team. |
| `managedType` | string | `MANUAL`, or built-in `SECURITY_REVIEWER`, `VULNERABILITY_SCANNER`, `PR_APPROVAL`, `PROACTIVITY`. |
| `authoringMode` | string | `ANY`, `UI`, or `DEPLOY`. |
| `hidden` | boolean | Whether the dashboard hides it. |
| `modelSelection` | object or null | `modelId` (from List Models) and `parameters` (`id` / `value`). Automations always run in Max Mode. |
| `workflow` | object | triggers, actions, prompts, gitConfig, agentOptions, memoryEnabled, disabledDefaultTools, plus managedEffortLevel on built-ins. |
| `url`, `createdAt`, `updatedAt` | string | Dashboard URL and ISO 8601 timestamps. |

Shared errors: `403 feature_unavailable`, `403 plan_required`, `403 permission_required`, `403 key_not_supported`, `429 rate_limit_exceeded` (list and get 60 a minute and 1,200 an hour; model change 20 a minute and 200 an hour), `500 internal_error`.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- Grok Build automations are not Claude Code routines or Codex automations (skills `anthropic-claude-code-extend`, `openai-codex`). See [automations.md](./automations.md) and [automations-triggers.md](./automations-triggers.md). Create, edit, and delete automations in the Automations dashboard; start a run from your own code with the automation's webhook.
- Use a user API key or a team API key (starts with `grok_`) with an automations permission: **View automations** (`team.automations.read`) for list and get, **Manage automations** (`team.automations.manage`) for model changes. Neither includes the other, and **Run Cloud Agents** (`cloud-agents:*`) doesn't reach these endpoints (`403 permission_required`). Other team service account keys and automation webhook API keys get `403 key_not_supported`.
- A team API key works only inside its own team and sees shared automations (`TEAM`, `TEAM_VISIBLE`, `TEAM_EDITABLE`, `TEAM_EDITABLE_USER`), never private (`USER`) ones (`404 automation_not_found`). It can change only `TEAM` and `TEAM_EDITABLE` automations; `TEAM_VISIBLE` and `TEAM_EDITABLE_USER` run as the member who created them (`403 role_forbidden`). A team admin using their own user API key (not a user-scoped token) also sees teammates' private automations and can change only the model on them; each change is recorded in the audit log.
- Cloud automations only: built-in automations are listed but can't be changed (`409 managed_automation`); deploy-owned automations return `409 deploy_managed`; Project routines aren't listed.
- List: `scope=team` needs `teamId` for a user API key (`403 team_membership_required` if you aren't a member); `scope=personal` with `teamId` returns `400 validation_error`; a team API key lists its own team and can't list personal automations (`403 user_required`). Possible `503 scan_limit_exceeded`. `nextCursor` omitted on the last page; send the same scope and teamId with each cursor.
- Model change: the selection must match a model and variant List Models returns for your key and be allowed by team model settings; a variant whose `isMaxMode` isn't `true`, a `maxMode` field, a single-string model such as `{ "model": "composer-2-fast" }`, or other body fields return `400 validation_error`; no body returns `400 missing_body`.
- Worker tokens require an agent-scoped team service account API key; user-scoped tokens can't mint other user-scoped tokens. The returned token expires after 1 hour and cannot refresh itself; mint a new one with the service account key.

## Related

- [api-endpoints-metadata.md](./api-endpoints-metadata.md)
- [api-endpoints-workers-pools.md](./api-endpoints-workers-pools.md)
- [automations.md](./automations.md)
- [automations-triggers.md](./automations-triggers.md)
