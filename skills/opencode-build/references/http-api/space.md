---
source: https://opencode.ai/docs/build/api/#tag-experimental
---

# Space API (experimental)

HTTP API operations for spaces: key-value stores that clients write in transactions, sync by cursor and follow over the `/api/event` stream.

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| POST | `/api/experimental/space/write` | `experimental.space.write` | Write values |
| POST | `/api/experimental/space/sync` | `experimental.space.sync` | Sync spaces |
| POST | `/api/experimental/space/subscribe` | `experimental.space.subscribe` | Subscribe stream |
| POST | `/api/experimental/space/unsubscribe` | `experimental.space.unsubscribe` | Unsubscribe stream |
| POST | `/api/experimental/space/reset` | `experimental.space.reset` | Reset revisions |

Excerpt from openapi.json (v2.6.7), operation `experimental.space.write`:

```json
  {
    "method": "POST",
    "path": "/api/experimental/space/write",
    "tags": [
      "experimental"
    ],
    "operationId": "experimental.space.write",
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
                "spaces": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "properties": {
                      "space": {
                        "$ref": "#/components/schemas/Space.Name"
                      },
                      "revision": {
                        "$ref": "#/components/schemas/Space.Revision"
                      },
                      "cursor": {
                        "$ref": "#/components/schemas/Space.Cursor"
                      }
                    },
                    "required": [
                      "space",
                      "revision",
                      "cursor"
                    ],
                    "additionalProperties": false
                  }
                }
              },
              "required": [
                "spaces"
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
    "description": "Commit 1 to 1024 changes, across any spaces, in one transaction, their values at most 1 MiB of UTF-8 in total. A string value sets the space's key, replacing any previous value; null deletes it, and deleting an unset key changes nothing. In request order, each change that changes a key takes its space's next revision and goes to that space's subscribers as its own experimental.space.updated or experimental.space.deleted event, so a key that appears twice keeps its last value. Values are client-defined, such as JSON text, and sent back unchanged. Returns each space's revision after the write, in the order the spaces first appear. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a `next` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.",
    "summary": "Write values",
    "requestBody": {
      "content": {
        "application/json": {
          "schema": {
            "type": "object",
            "properties": {
              "changes": {
                "type": "array",
                "items": {
                  "$ref": "#/components/schemas/Space.Change"
                },
                "minItems": 1,
                "maxItems": 1024
              }
            },
            "required": [
              "changes"
            ],
            "additionalProperties": false
          }
        }
      },
      "required": true
    }
  }
```

## Options / Props

### experimental.space.write

`POST /api/experimental/space/write` — Commit 1 to 1024 changes, across any spaces, in one transaction, their values at most 1 MiB of UTF-8 in total. A string value sets the space's key, replacing any previous value; null deletes it, and deleting an unset key changes nothing. In request order, each change that changes a key takes its space's next revision and goes to that space's subscribers as its own experimental.space.updated or experimental.space.deleted event, so a key that appears twice keeps its last value. Values are client-defined, such as JSON text, and sent back unchanged. Returns each space's revision after the write, in the order the spaces first appear. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a `next` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): inline

| Name | Type | Required | Description |
|------|------|----------|-------------|
| changes | Space.Change[] | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ spaces: { space: Space.Name, revision: Space.Revision, cursor: Space.Cursor }[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.space.sync

`POST /api/experimental/space/sync` — Read one page for each of 1 to 100 distinct spaces, in request order, with at most 500 keys across all pages: a snapshot page, or a delta of the keys changed and deleted since the cursor. A delta whose deletions were purged comes back as a snapshot. Apply a delta page at once; apply a snapshot page's entries at once, and remove the keys none of the snapshot's pages held after its last one, the page without `next` or the one before a delta. Once the 500 keys are used up, the remaining spaces get no page: sync them again with the same cursor, together with the `next` of the pages that have one. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a `next` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): inline

| Name | Type | Required | Description |
|------|------|----------|-------------|
| spaces | { space: Space.Name, cursor?: Space.Cursor_1 }[] | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ pages: Space.Page[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.space.subscribe

`POST /api/experimental/space/subscribe` — Send 1 to 100 distinct spaces' changes to an open event stream, replacing any earlier subscription of those spaces on it: first the changes since each cursor as experimental.space.updated and experimental.space.deleted events in revision order, then every later change the same way, none missed or repeated. The catch-ups read at most 500 changes together, in request order: a space whose changes do not fit what is left, every space after they are used up, and one whose cursor is unusable get experimental.space.resync instead. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a `next` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): inline

| Name | Type | Required | Description |
|------|------|----------|-------------|
| stream | string | yes | The stream ID from the stream's server.connected event. |
| spaces | { space: Space.Name, cursor: Space.Cursor_1 }[] | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.space.unsubscribe

`POST /api/experimental/space/unsubscribe` — Stop sending these 1 to 100 distinct spaces' changes to an open event stream, including a catch-up still going out. Spaces it does not follow are ignored. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a `next` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): inline

| Name | Type | Required | Description |
|------|------|----------|-------------|
| stream | string | yes | The stream ID from the stream's server.connected event. |
| spaces | Space.Name[] | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.space.reset

`POST /api/experimental/space/reset` — Replace the epoch, so every client's saved cursor becomes unusable and its next sync starts from a snapshot. A restored backup brings back its old epoch, and cursors issued after the backup would then get wrong deltas: after restoring one, call this before clients reconnect, and do not serve writes or subscribers until it has run. To follow a space, a client opens /api/event and reads its stream ID from server.connected, syncs with experimental.space.sync until no space has a `next` or is left without a page, then subscribes the stream with the saved cursor through experimental.space.subscribe and applies the stream's events in order. On experimental.space.resync it syncs and subscribes that space again; after a reconnect it subscribes again with its latest cursor. Experimental: may change without compatibility guarantees.

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

## Notes

- Unstable API: every operation here is under `/api/experimental/` and the spec marks them as changing without compatibility guarantees.
- `$ref` schema names are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23); added after v2.3.0.

## Related

- [experimental.md](./experimental.md)
- [event.md](./event.md)
- [overview.md](./overview.md)
