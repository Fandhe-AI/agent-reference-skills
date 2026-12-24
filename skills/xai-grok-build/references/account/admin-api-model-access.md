---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Team Admin API: model access

Routes (preview, may change) that read and update the team's model access policy: whether a custom policy is on, defaults for new providers and models, per-provider and per-model toggles, and per-model parameters such as Fast and reasoning effort. They return the team baseline; Organization Groups can still widen access for some members, and personal API key (BYOK) controls stay in the dashboard.

## Signature / Usage

Create or update a custom policy:

```bash
curl -X PUT https://api.cursor.com/teams/model-access/configuration \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "newProviderDefault": "disabled",
    "newModelDefault": "enabled"
  }'
```

Return the team to unrestricted (this clears the custom policy and the legacy allowed/blocked lists):

```bash
curl -X PUT https://api.cursor.com/teams/model-access/configuration \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{ "state": "unrestricted" }'
```

Disable a provider:

```bash
curl -X PUT https://api.cursor.com/teams/model-access/providers/anthropic \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{"enabled": false}'
```

Disable Fast on a model:

```bash
curl -X PUT https://api.cursor.com/teams/model-access/providers/anthropic/models/claude-opus-4-6 \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "enabled": true,
    "parameters": {
      "fast": { "allowedValues": ["false"] }
    }
  }'
```

## Options / Props

| Method | Path | Description |
| --- | --- | --- |
| GET | `/teams/model-access/configuration` | `teamId`, `state` (`unrestricted`, `custom`, `legacy`), `newProviderDefault`, `newModelDefault` (`enabled` or `disabled`, null unless custom) |
| PUT | `/teams/model-access/configuration` | Send `{ "state": "unrestricted" }` or both defaults |
| GET | `/teams/model-access/providers` | Providers and models with resolved enabled flags and `parameters`; `409` without a custom policy |
| PUT | `/teams/model-access/providers/:provider` | `enabled` (boolean, required) |
| GET | `/teams/model-access/providers/:provider/models` | Models for one provider |
| PUT | `/teams/model-access/providers/:provider/models/:model` | `enabled` (required) and optional `parameters` map |

### Model `parameters` fields

| Field | Description |
| --- | --- |
| `id` | Parameter id (for example `fast`, `reasoning`, `effort`, `context`) |
| `displayName` | Human-readable label |
| `supportedValues` | All values the catalog allows |
| `allowedValues` | Values currently allowed by the team policy |
| `configuredDefaultValue` | Admin-pinned default, or `null` |
| `catalogDefaultValue` | Catalog default for the model |

### Per-model parameter settings (request)

| Field | Type | Description |
| --- | --- | --- |
| `allowedValues` | string[] \| null | Restrict which values members may pick; `null` clears the restriction |
| `defaultValue` | string \| null | Team default, within `allowedValues`; `null` restores the catalog default |

### Errors

| Status | When |
| --- | --- |
| `401` | Bad key, or missing `models:read` / `models:*` (or `admin:*`) |
| `403` | Model access control is not available for that team |
| `409` | Provider or model read or write while `state` is `unrestricted` or `legacy` |
| `400` | Unknown provider, model, parameter id, or value; invalid body; empty `allowedValues`; default outside `allowedValues`; settings resolving to no valid model variant; or a Smart Auto required model would be blocked |

## Notes

- Authentication: reads need `models:read`, writes need `models:*`; `admin:*` works for both; generic `read:*` keys cannot call these routes. Rate limit 20 requests per minute; writes appear in team audit logs as `team_settings` events. Availability: teams with model access control enabled.
- Path segments are catalog ids such as `anthropic` and `claude-opus-4-6`, not display names (GET responses include display names). Enabling a model without parameter settings leaves it on catalog defaults.
- Configuration first: provider and model reads and writes return `409` while `state` is `unrestricted` or `legacy`. The first configuration PUT with defaults on an unrestricted team turns policy on and seeds the current catalog; later PUTs with defaults update defaults only. Error bodies use `{ "code": "error", "message": "..." }`.
- For org-wide reads and bulk toggles across linked teams see the Organization API model access routes.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-07)

## Related

- [Admin API: members, audit logs, usage, spend, and billing items](./admin-api.md)
- [Organization API: model access](./organization-api-model-access.md)
- [Model and integration management](../enterprise/model-and-integration-management.md)
