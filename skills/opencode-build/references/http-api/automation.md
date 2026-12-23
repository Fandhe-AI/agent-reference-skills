---
source: https://opencode.ai/docs/build/api/#tag-experimental
---

# Automation API (experimental)

HTTP API operations for automations: prompts, Code Mode programs or shell commands that run at a time, every interval, on a cron, or when an event arrives. They are not in v2.3.0, whose session schedule operations (`experimental.schedule.*`) are absent since v2.5.1.

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| POST | `/api/experimental/automation` | `experimental.automation.create` | Create automation |
| GET | `/api/experimental/automation` | `experimental.automation.list` | List automations |
| GET | `/api/experimental/automation/{automationID}` | `experimental.automation.get` | Get automation |
| PATCH | `/api/experimental/automation/{automationID}` | `experimental.automation.update` | Update automation |
| DELETE | `/api/experimental/automation/{automationID}` | `experimental.automation.delete` | Delete automation |
| POST | `/api/experimental/automation/{automationID}/pause` | `experimental.automation.pause` | Pause automation |
| POST | `/api/experimental/automation/{automationID}/resume` | `experimental.automation.resume` | Resume automation |
| POST | `/api/experimental/automation/{automationID}/run` | `experimental.automation.run` | Run automation now |

Excerpt from openapi.json (v2.6.7), operation `experimental.automation.create`:

```json
  {
    "method": "POST",
    "path": "/api/experimental/automation",
    "tags": [
      "experimental"
    ],
    "operationId": "experimental.automation.create",
    "parameters": [],
    "security": [],
    "responses": {
      "200": {
        "description": "Success",
        "content": {
          "application/json": {
            "schema": {
              "type": "object",
              "properties": {
                "data": {
                  "$ref": "#/components/schemas/Automation.Info"
                }
              },
              "required": [
                "data"
              ],
              "additionalProperties": false
            }
          }
        }
      },
      "400": {
        "description": "InvalidRequestError",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/InvalidRequestErrorEncoded"
            }
          }
        }
      },
      "401": {
        "description": "UnauthorizedError",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/UnauthorizedErrorEncoded"
            }
          }
        }
      },
      "403": {
        "description": "ForbiddenError",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/ForbiddenErrorEncoded"
            }
          }
        }
      },
      "404": {
        "description": "SessionNotFoundError",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/SessionNotFoundErrorEncoded"
            }
          }
        }
      }
    },
    "description": "Create an automation that sends a prompt, runs a Code Mode program, or runs a shell command at a time, every interval, or on a cron. Creating an MCP event watch requires the automation_create tool in a local session; a session ID over HTTP is not a watch authorization. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.",
    "summary": "Create automation",
    "requestBody": {
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/Automation.CreatePayload"
          }
        }
      },
      "required": true
    }
  }
```

## Options / Props

### experimental.automation.create

`POST /api/experimental/automation` — Create an automation that sends a prompt, runs a Code Mode program, or runs a shell command at a time, every interval, or on a cron. Creating an MCP event watch requires the automation_create tool in a local session; a session ID over HTTP is not a watch authorization. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

Request body (`application/json`, required): Automation.CreatePayload

| Name | Type | Required | Description |
|------|------|----------|-------------|
| sessionID | Session.ID | no | — |
| directory | string | no | Where it runs when there is no Session. Defaults to the server user's home folder. |
| name | string (minLength 1) | yes | A short label shown in lists. |
| trigger | Automation.Trigger | yes | — |
| action | Automation.ActionInput | yes | — |
| expires | string | no | When it stops for good: an instant, a wall-clock time in tz, or "in 8 hours". |
| timeout | string | no | Max run duration for code and shell only, like "10 minutes" (no limit if unset). |
| state | any JSON value | no | Initial JSON state (`input.state` for code actions). Defaults to `null`. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### experimental.automation.list

`GET /api/experimental/automation` — List automations, oldest first. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | query | Session.ID | no | Only automations created by this Session. |
| directory | query | string | no | Only automations in the project that owns this directory. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### experimental.automation.get

`GET /api/experimental/automation/{automationID}` — Read one automation. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| automationID | path | Automation.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | AutomationNotFoundError | AutomationNotFoundErrorEncoded |

### experimental.automation.update

`PATCH /api/experimental/automation/{automationID}` — Update an automation in place, keeping its id, session, run count, and omitted fields. A new trigger or expires reactivates a done automation (a paused one stays paused), and runs in progress finish with the old settings. Updating an MCP event watch requires the automation_update tool in a local session. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| automationID | path | Automation.ID | yes | — |

Request body (`application/json`, required): Automation.UpdatePayload

| Name | Type | Required | Description |
|------|------|----------|-------------|
| name | string (minLength 1) | no | A short label shown in lists. |
| trigger | Automation.Trigger | no | — |
| action | Automation.ActionInput | no | — |
| expires | string \| `false` | no | When it stops for good: an instant, a wall-clock time in tz, "in 8 hours", or false to remove. |
| timeout | string \| `false` | no | Max run duration for code and shell only, like "10 minutes", or false to remove. |
| state | any JSON value | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | AutomationNotFoundError \| SessionNotFoundError | AutomationNotFoundErrorEncoded \| SessionNotFoundErrorEncoded |

### experimental.automation.delete

`DELETE /api/experimental/automation/{automationID}` — Delete an automation. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| automationID | path | Automation.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | AutomationNotFoundError | AutomationNotFoundErrorEncoded |

### experimental.automation.pause

`POST /api/experimental/automation/{automationID}/pause` — Stop an automation from running until it is resumed. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| automationID | path | Automation.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | AutomationNotFoundError | AutomationNotFoundErrorEncoded |

### experimental.automation.resume

`POST /api/experimental/automation/{automationID}/resume` — Resume a paused automation. A missed `at` runs once; repeating timers resume at their next slot. Event watches request replay from their saved cursor. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| automationID | path | Automation.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | AutomationNotFoundError | AutomationNotFoundErrorEncoded |

### experimental.automation.run

`POST /api/experimental/automation/{automationID}/run` — Run an active timer automation once now. Its schedule stays as it was, so it still runs at its next slot. Event automations run only when their event arrives. Experimental: may change without compatibility guarantees. Set automations to false in the directory's config to disable access.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| automationID | path | Automation.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Automation.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | AutomationNotFoundError | AutomationNotFoundErrorEncoded |

## Notes

- Unstable API: every operation here is under `/api/experimental/` and the spec marks them as changing without compatibility guarantees. Set `automations` to false in the directory's config to disable access.
- `$ref` schema names are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- The `experimental.schedule.*` operations of v2.3.0 are absent since the v2.5.1 `openapi.json`.
- Added after v2.5.1: `experimental.automation.update`, and the `timeout` and `state` fields of `Automation.CreatePayload`. `Automation.Info` also gained an optional `timeout` (`Automation.Duration`, a duration such as "90 seconds", "5 minutes" or "2 hours").
- `trigger.tz` defaults to the configured timezone, then the server's local zone (`Automation.Trigger.At`, `.Every`, `.Cron`). The `to` field of a prompt action takes `{ session }`, or `{ subagent, model? }` to start a new child of the creating Session each run; it defaults to the creating Session.
- OpenCode automations are distinct from Claude Code routines and scheduled tasks (anthropic-claude-code-extend).
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23); added after v2.3.0.

## Related

- [experimental.md](./experimental.md)
- [session.md](./session.md)
- [overview.md](./overview.md)
