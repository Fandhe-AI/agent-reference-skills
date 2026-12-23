---
source: https://opencode.ai/docs/build/api/#tag-plugin
---

# Plugin

Server plugin listing, GUI manifest retrieval, update checks, and updates.

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| GET | `/api/plugin` | `plugin.list` | List plugins |
| GET | `/api/plugin/gui` | `plugin.gui` | Read plugin GUI manifest |
| POST | `/api/plugin/check` | `plugin.check` | Check plugin updates |
| POST | `/api/plugin/update` | `plugin.update` | Update plugins |

Excerpt from openapi.json (v2.6.7)

```json
{
  "method": "POST",
  "path": "/api/plugin/update",
  "tags": [
    "plugin"
  ],
  "operationId": "plugin.update",
  "parameters": [
    {
      "name": "location",
      "in": "query",
      "schema": {
        "type": "object",
        "properties": {
          "directory": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "description": "Absolute path of the directory."
          }
        },
        "additionalProperties": false
      },
      "required": false,
      "style": "deepObject",
      "explode": true,
      "description": "Location to run the request in, sent as location[directory]. Omit to use the server's default location."
    }
  ],
  "security": [],
  "responses": {
    "204": {
      "description": "<No Content>"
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
    "404": {
      "description": "LocationNotFoundError",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/LocationNotFoundErrorEncoded"
          }
        }
      }
    },
    "503": {
      "description": "ServiceUnavailableError",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/ServiceUnavailableErrorEncoded"
          }
        }
      }
    }
  },
  "description": "Update package plugins concurrently and notify active locations to reload them. Responds once every update has finished; fails when any update fails.",
  "summary": "Update plugins",
  "requestBody": {
    "content": {
      "application/json": {
        "schema": {
          "type": "object",
          "properties": {
            "targets": {
              "type": "array",
              "items": {
                "type": "string"
              }
            }
          },
          "required": [
            "targets"
          ],
          "additionalProperties": false
        }
      }
    },
    "required": true
  }
}
```

All operations accept the optional `location` query parameter: object `{ directory: string | null }` (deepObject, explode), no description.

## Options / Props

### plugin.list

Retrieve enabled server plugins and their current status.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ location: Location.PublicRef, data: Plugin.Info[] }` |
| 400 | InvalidRequestError | `InvalidRequestErrorEncoded` |
| 401 | UnauthorizedError | `UnauthorizedErrorEncoded` |
| 404 | LocationNotFoundError | `LocationNotFoundErrorEncoded` |

### plugin.gui

Read an active plugin's Psychoscript `./gui-experimental` manifest descriptor (`directory`, `manifest`, `revision`, and `options`). Pass `include=files` to also return the folder's UTF-8 source and asset files for web and remote clients. Fails with not found when no active plugin has the id or the plugin exports no supported `./gui-experimental` manifest.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| id | query | `Plugin.ID` | yes | — |
| include | query | `"files"` | no | — |
| revision | query | string | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ location: Location.PublicRef, data: Plugin.GuiBundle }` |
| 400 | InvalidRequestError | `InvalidRequestErrorEncoded` |
| 401 | UnauthorizedError | `UnauthorizedErrorEncoded` |
| 404 | PluginNotFoundError \| LocationNotFoundError | `PluginNotFoundErrorEncoded` \| `LocationNotFoundErrorEncoded` |

`Plugin.GuiBundle`:

| Field | Type | Required | Description |
|------|------|----------|-------------|
| directory | string | yes | — |
| manifest | string | yes | — |
| revision | string | yes | — |
| options | object | yes | — |
| files | Plugin.GuiFile[] | no | — |
| filesError | string | no | — |

`Plugin.GuiFile`: `{ path: string, content: string }`.

### plugin.check

Check one or all package plugins for available updates.

Request body (required, application/json): object `{ target?: string | null }`.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ location: Location.PublicRef, data: Plugin.Info[] }` |
| 400 | InvalidRequestError | `InvalidRequestErrorEncoded` |
| 401 | UnauthorizedError | `UnauthorizedErrorEncoded` |
| 404 | LocationNotFoundError | `LocationNotFoundErrorEncoded` |

### plugin.update

Update package plugins concurrently and notify active locations to reload them. Responds once every update has finished; fails when any update fails.

Request body (required, application/json): object `{ targets: string[] }`.

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | `InvalidRequestErrorEncoded` |
| 401 | UnauthorizedError | `UnauthorizedErrorEncoded` |
| 404 | LocationNotFoundError | `LocationNotFoundErrorEncoded` |
| 503 | ServiceUnavailableError | `ServiceUnavailableErrorEncoded` |

## Notes

- `plugin.update` changes installed plugin packages and `plugin.gui` with `include=files` returns the source of a plugin that the desktop app runs; call them only from trusted clients.
- Changed after v2.5.1: `plugin.gui` returned a prebuilt CommonJS bundle in `code`. It now returns the `plugin.toml` manifest descriptor, and `code` is gone from `Plugin.GuiBundle`.
- OpenCode plugins are distinct from Claude Code plugins (anthropic-claude-code / anthropic-claude-code-extend / anthropic-claude-code-admin).
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [overview.md](./overview.md)
