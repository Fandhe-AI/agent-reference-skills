---
source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api
---

# Organization API: model access

Read and update model access policy for teams linked to the organization. Routes are in preview and may change: paths, response fields, and error behavior can shift before general availability.

## Signature / Usage

`PUT /organizations/teams/:teamId/model-access/configuration` (create or update a custom policy on one linked team):

```bash
curl -X PUT https://api.cursor.com/organizations/teams/7/model-access/configuration \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "newProviderDefault": "disabled",
    "newModelDefault": "enabled"
  }'
```

Return one linked team to unrestricted:

```bash
curl -X PUT https://api.cursor.com/organizations/teams/7/model-access/configuration \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{ "state": "unrestricted" }'
```

Bulk update (up to 100 `teamIds`):

```bash
curl -X PUT https://api.cursor.com/organizations/teams/model-access/configuration \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "teamIds": [7, 8, 9],
    "newProviderDefault": "disabled",
    "newModelDefault": "enabled"
  }'
```

Bulk response (HTTP 200 means the batch was processed, not that every row succeeded):

```json
{
  "results": [
    { "teamId": 7, "status": "success" },
    { "teamId": 8, "status": "success" },
    {
      "teamId": 9,
      "status": "error",
      "errorMessage": "Team is not linked to this organization"
    }
  ],
  "successCount": 2,
  "errorCount": 1
}
```

Disable Fast on one linked team:

```bash
curl -X PUT https://api.cursor.com/organizations/teams/7/model-access/providers/anthropic/models/claude-opus-4-6 \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "enabled": true,
    "parameters": {
      "fast": { "allowedValues": ["false"] }
    }
  }'
```

## Options / Props

### Endpoints

| Method | Path | Notes |
| --- | --- | --- |
| GET | `/organizations/teams/model-access/configuration` | List configuration for linked teams (`page`, `pageSize`, `teamIds` comma-separated) |
| GET | `/organizations/teams/:teamId/model-access/configuration` | One linked team |
| PUT | `/organizations/teams/:teamId/model-access/configuration` | Create or update, or return the team to unrestricted |
| PUT | `/organizations/teams/model-access/configuration` | Bulk, up to 100 `teamIds` |
| GET | `/organizations/teams/:teamId/model-access/providers` | Providers and models, including per-model `parameters`; 409 without a custom policy |
| PUT | `/organizations/teams/:teamId/model-access/providers/:provider` | Enable or disable a provider (`enabled` boolean, required) |
| PUT | `/organizations/teams/:teamId/model-access/providers/:provider/models/:model` | Enable or disable a model, optional `parameters` |
| PUT | `/organizations/teams/model-access/providers/:provider` | Bulk provider toggle (`teamIds`, `enabled`) |
| PUT | `/organizations/teams/model-access/providers/:provider/models/:model` | Bulk model toggle (`teamIds`, `enabled`, optional `parameters`) |

### Request body fields

| Name | Type | Description |
| --- | --- | --- |
| `state` | string | Optional. `unrestricted` clears policy. Omit when sending defaults. |
| `newProviderDefault` | string | `enabled` or `disabled`. Required when creating or updating a custom policy; omit when `state` is `unrestricted`. |
| `newModelDefault` | string | `enabled` or `disabled`. Required when creating or updating a custom policy; omit when `state` is `unrestricted`. |
| `teamIds` | number[] | Bulk routes: linked team IDs, maximum 100 per request (required). |
| `enabled` | boolean | Provider and model routes (required). |
| `parameters` | object | Optional map from parameter id to `{ allowedValues, defaultValue }`. Omitted fields are unchanged. `allowedValues: null` clears a restriction; `defaultValue: null` restores the catalog default. |

### Errors

Error bodies use `{ "code": "error", "message": "…" }`.

| Status | When |
|--------|------|
| `401` | Bad key, or missing `models:read` / `models:*` (or `admin:*`) |
| `403` | Model access control is not available for that team (single-team routes) |
| `404` | Team is not linked to the organization (single-team routes) |
| `409` | Provider or model read or single-team write while that team's `state` is `unrestricted` or `legacy` |
| `400` | Unknown provider, model, parameter id, or parameter value; invalid body; empty `allowedValues`; default outside `allowedValues`; settings that resolve to no valid model variant; or a Smart Auto required model would be blocked |

## Notes

- Enterprise organizations only; target teams must have model access control enabled. Reads require `models:read`, writes `models:*`; `admin:*` works for both. `members:*`, `usage:*`, and `read:*` keys cannot call these routes.
- Every `teamId` must be linked to the organization. On single-team routes unknown or unlinked teams return 404; on bulk routes unlinked teams are HTTP 200 error rows.
- Configuration first: provider and model reads and writes return 409 while a team is still `unrestricted` (or `legacy`); create a custom policy first. The first defaults PUT seeds catalog defaults; it does not clone another team's on/off map. Enabling a model without parameter settings leaves it on the catalog defaults.
- Bulk routes always return HTTP 200 when processed; inspect `errorCount` and each `results[].status`. Successful rows are not rolled back; operations are idempotent per team, so retry only failed `teamId`s. A 4xx or 5xx rejects the whole request and applies no changes.
- The list route returns HTTP 200 with an `errorMessage` row (no `state`) for a linked team without model access control; per-team GET and write routes for that team return 403.
- Rate limit 20 requests per minute. Writes appear in team audit logs as `team_settings` events. There is no org-level copy endpoint or policy fingerprint.
- Catalog ids: provider (for example `anthropic`), model (for example `claude-opus-4-6`).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (retrieved 2026-12-07)

## Related

- [Organization API overview](./organization-api-overview.md)
- [Organization API: groups](./organization-api-groups.md)
- [Team Admin API](./admin-api.md)
