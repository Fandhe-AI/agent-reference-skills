---
source: https://opencode.ai/docs/build/api/#tag-experimental
---

# Push API (experimental)

HTTP API operations for phone push notifications: registered phones, their levels, session bells and pauses. The plugin-side API is `ctx.experimental.push` (see the plugins-server category).

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| GET | `/api/experimental/push` | `experimental.push.get` | Get push settings |
| PUT | `/api/experimental/push/device/{deviceID}` | `experimental.push.device.register` | Register a phone |
| DELETE | `/api/experimental/push/device/{deviceID}` | `experimental.push.device.remove` | Remove a phone |
| PATCH | `/api/experimental/push/device/{deviceID}` | `experimental.push.device.update` | Update a phone |
| PUT | `/api/experimental/push/device/{deviceID}/session/{sessionID}` | `experimental.push.device.session.set` | Set a phone's session bell |
| DELETE | `/api/experimental/push/device/{deviceID}/session/{sessionID}` | `experimental.push.device.session.remove` | Clear a phone's session bell |
| PUT | `/api/experimental/push/session/{sessionID}` | `experimental.push.session.set` | Set a session bell |
| DELETE | `/api/experimental/push/session/{sessionID}` | `experimental.push.session.remove` | Clear a session bell |
| PUT | `/api/experimental/push/settings` | `experimental.push.settings.set` | Pause all notifications |

Excerpt from openapi.json (v2.6.7), operation `experimental.push.get`:

```json
  {
    "method": "GET",
    "path": "/api/experimental/push",
    "tags": [
      "experimental"
    ],
    "operationId": "experimental.push.get",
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
                  "$ref": "#/components/schemas/Push.Info"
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
      }
    },
    "description": "List the registered phones with their choices, bells and pauses, the server-wide pause and the shared session bells. Never returns callback URLs or keys. Experimental: may change without compatibility guarantees.",
    "summary": "Get push settings"
  }
```

## Options / Props

### experimental.push.get

`GET /api/experimental/push` — List the registered phones with their choices, bells and pauses, the server-wide pause and the shared session bells. Never returns callback URLs or keys. Experimental: may change without compatibility guarantees.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Push.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.push.device.register

`PUT /api/experimental/push/device/{deviceID}` — Register or renew a phone's relay callback URL and public key, and answer with the server's public key for it. Keeps the phone's pause, session bells and, unless given, its level. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| deviceID | path | Push.DeviceID | yes | — |

Request body (`application/json`, required): Push.Register

| Name | Type | Required | Description |
|------|------|----------|-------------|
| callbackURL | string | yes | — |
| expiresAt | integer (>= 0, <= 9007199254740991) | yes | Milliseconds since the Unix epoch |
| publicKey | string | yes | — |
| platform | Push.Platform | yes | — |
| name | string | yes | — |
| settings | Push.DeviceSettings | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Push.Registered }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.push.device.remove

`DELETE /api/experimental/push/device/{deviceID}` — Stop sending notifications to a phone. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| deviceID | path | Push.DeviceID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.push.device.update

`PATCH /api/experimental/push/device/{deviceID}` — Pause or resume notifications to one phone, or change the level it gets by default. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| deviceID | path | Push.DeviceID | yes | — |

Request body (`application/json`, required): Push.DevicePatch

| Name | Type | Required | Description |
|------|------|----------|-------------|
| paused | boolean | no | — |
| settings | Push.DeviceSettings | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Push.Device }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | PushDeviceNotFoundError | PushDeviceNotFoundErrorEncoded |

### experimental.push.device.session.set

`PUT /api/experimental/push/device/{deviceID}/session/{sessionID}` — Choose what one phone gets for one session. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| deviceID | path | Push.DeviceID | yes | — |
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required): Push.Bell

| Name | Type | Required | Description |
|------|------|----------|-------------|
| level | Push.Level | yes | — |
| until | integer (>= 0, <= 9007199254740991) | no | Milliseconds since the Unix epoch |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Push.Bell }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | PushDeviceNotFoundError | PushDeviceNotFoundErrorEncoded |

### experimental.push.device.session.remove

`DELETE /api/experimental/push/device/{deviceID}/session/{sessionID}` — Let one phone follow the shared bell or its default for one session again. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| deviceID | path | Push.DeviceID | yes | — |
| sessionID | path | Session.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | PushDeviceNotFoundError | PushDeviceNotFoundErrorEncoded |

### experimental.push.session.set

`PUT /api/experimental/push/session/{sessionID}` — Choose what every phone gets for one session. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required): Push.Bell

| Name | Type | Required | Description |
|------|------|----------|-------------|
| level | Push.Level | yes | — |
| until | integer (>= 0, <= 9007199254740991) | no | Milliseconds since the Unix epoch |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Push.Bell }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.push.session.remove

`DELETE /api/experimental/push/session/{sessionID}` — Let every phone follow its default for one session again. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.push.settings.set

`PUT /api/experimental/push/settings` — Pause or resume notifications to every phone. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): Push.Settings

| Name | Type | Required | Description |
|------|------|----------|-------------|
| paused | boolean | yes | — |
| until | integer (>= 0, <= 9007199254740991) | no | Milliseconds since the Unix epoch |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Push.Settings }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

## Notes

- Unstable API: every operation here is under `/api/experimental/` and the spec marks them as changing without compatibility guarantees.
- Responses never include callback URLs or keys of the registered phones.
- `$ref` schema names are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23); added after v2.3.0.

## Related

- [experimental.md](./experimental.md)
- [event.md](./event.md)
- [overview.md](./overview.md)
