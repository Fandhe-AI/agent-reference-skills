---
source: https://opencode.ai/docs/build/api/#tag-session
---

# Session API: lifecycle

HTTP API operations of the `session` tag for creating, listing, reading, updating, forking, moving, exporting and importing sessions. Spec: OpenAPI 3.1.0 "opencode HttpApi" version 0.0.1 ("Experimental HttpApi surface for selected instance routes.").

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| GET | `/api/session` | `session.list` | List sessions |
| POST | `/api/session` | `session.create` | Create session |
| GET | `/api/experimental/session/stats` | `experimental.session.stats` | Get session statistics |
| POST | `/api/experimental/session/import` | `experimental.session.import` | Import session |
| GET | `/api/experimental/session/{sessionID}/export` | `experimental.session.export` | Export session |
| GET | `/api/session/active` | `session.active` | List active sessions |
| GET | `/api/session/{sessionID}` | `session.get` | Get session |
| DELETE | `/api/session/{sessionID}` | `session.remove` | Delete session |
| PATCH | `/api/session/{sessionID}` | `session.update` | Update session |
| POST | `/api/session/{sessionID}/fork` | `session.fork` | Fork session |
| POST | `/api/session/{sessionID}/agent` | `session.switchAgent` | Switch session agent |
| POST | `/api/session/{sessionID}/model` | `session.switchModel` | Switch session model |
| POST | `/api/session/{sessionID}/move` | `session.move` | Move session |
| PUT | `/api/session/{sessionID}/environment` | `session.environment` | Set session environment |
| POST | `/api/session/{sessionID}/view` | `session.view` | View session |
| GET | `/api/experimental/session/{sessionID}/asset` | `experimental.session.asset` | List session assets |

Excerpt from openapi.json (v2.6.7), operation `session.switchAgent`:

```json
  {
    "method": "POST",
    "path": "/api/session/{sessionID}/agent",
    "tags": [
      "session"
    ],
    "operationId": "session.switchAgent",
    "parameters": [
      {
        "name": "sessionID",
        "in": "path",
        "schema": {
          "$ref": "#/components/schemas/Session.ID"
        },
        "required": true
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
    "description": "Change the agent the session uses from its next model call on.",
    "summary": "Switch session agent",
    "requestBody": {
      "content": {
        "application/json": {
          "schema": {
            "type": "object",
            "properties": {
              "agent": {
                "$ref": "#/components/schemas/Agent.ID"
              }
            },
            "required": [
              "agent"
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

### session.list

`GET /api/session` — Retrieve sessions in the requested order. Items keep that order across pages; use cursor.next or cursor.previous to move through the ordered list.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| limit | query | string | no | Maximum number of sessions to return. Defaults to the newest 50 sessions. |
| order | query | `asc` \| `desc` | no | Session order for the first page. Use desc for newest first or asc for oldest first. |
| search | query | string | no | Only sessions whose title contains this text, ignoring case. % and _ act as wildcards. |
| parentID | query | Session.ID \| `null` | no | Filter by parent session. Use null to return only root sessions. |
| archived | query | `true` \| `false` | no | Filter by archive state. Use true to return only archived sessions or false to exclude them. Omit to include both. |
| directory | query | AbsolutePath | no | Only sessions whose directory is exactly this absolute path. |
| project | query | Project.ID | no | — |
| subpath | query | RelativePath | no | With project, only sessions at this path relative to the project directory. |
| cursor | query | SessionsCursor | no | Opaque cursor from a previous page's cursor.next or cursor.previous. It carries that page's filters and order, so other filters are ignored. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | SessionsResponse | SessionsResponse |
| 400 | InvalidCursorError \| InvalidRequestError | InvalidCursorErrorEncoded \| InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### session.create

`POST /api/session` — Create a session at the requested location. A parentID creates a linked child session at its parent's location.

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| id | Session.ID \| `null` | no | If a session with this ID already exists, it is returned unchanged, so retries are safe. |
| parentID | Session.ID \| `null` | no | Creates a child session at the parent's location. Each time the child finishes running, it sends its last reply to the parent as a `<background-result kind="subagent">` message and wakes the parent, unless the parent has a staged revert. |
| title | string \| `null` | no | — |
| agent | Agent.ID \| `null` | no | — |
| model | Model.Ref \| `null` | no | — |
| location | Location.PublicRef \| `null` | no | Defaults to the server's working directory. Ignored when parentID is set. |
| metadata | Session.Metadata \| `null` | no | Opaque to OpenCode. Child sessions inherit the parent's metadata unless you pass your own. |
| permissions | Permission.Ruleset \| `null` | no | Applied on top of the agent's rules. Child sessions inherit the parent's rules unless you pass your own. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: Session.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### experimental.session.stats

`GET /api/experimental/session/stats` — Aggregate local session activity, usage, and tool reliability for a time range.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| from | query | string | no | Start of the range in Unix milliseconds, inclusive. Defaults to the earliest recorded message. |
| to | query | string | no | End of the range in Unix milliseconds, exclusive. Defaults to now. |
| project | query | Project.ID | no | — |
| timezone | query | string | no | IANA time zone used to group activity by day. Defaults to UTC. |
| tools | query | `none` \| `summary` \| `detail` | no | How much tool usage to report: none, summary totals, or per-tool detail. Defaults to summary. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: SessionStats.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.session.import

`POST /api/experimental/session/import` — Import a projected session transcript at the requested location. Accepts transcripts exported by earlier releases. If parentID is supplied, the parent session must already exist; import parents before children.

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| info | Session.Info | yes | — |
| messages | array | yes | — |
| location | Location.PublicRef \| `null` | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: Session.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |
| 409 | ConflictError | ConflictErrorEncoded |

### experimental.session.export

`GET /api/experimental/session/{sessionID}/export` — Export a complete projected session transcript.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |
| sanitize | query | `true` \| `false` | no | Set to true to redact titles, message text, file data, paths and metadata from the export. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: SessionTransfer.Data }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |
| 500 | UnknownError | UnknownErrorEncoded |

### session.active

`GET /api/session/active` — List the sessions whose agent is running right now in this server process. Sessions missing from the result are idle.

No parameters.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: object }` whose keys match `^ses` and whose values are SessionActive |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### session.get

`GET /api/session/{sessionID}` — Retrieve a session by ID.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: Session.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### session.remove

`DELETE /api/session/{sessionID}` — Delete a session and its child sessions.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### session.update

`PATCH /api/session/{sessionID}` — Update mutable session properties.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| title | string \| `null` | no | — |
| metadata | Session.Metadata \| `null` | no | — |
| permissions | Permission.Ruleset \| `null` | no | — |
| archived | boolean \| `null` | no | Archive the session with true or restore it with false. Repeating the current state is a no-op. |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError \| LocationNotFoundError | SessionNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |

### session.fork

`POST /api/session/{sessionID}/fork` — Create a child session with this session's history before a message. Omit before to copy the full history.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| before | Session.Message.ID \| `null` | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: Session.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError \| MessageNotFoundError | SessionNotFoundErrorEncoded \| MessageNotFoundErrorEncoded |

### session.switchAgent

`POST /api/session/{sessionID}/agent` — Change the agent the session uses from its next model call on.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| agent | Agent.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### session.switchModel

`POST /api/session/{sessionID}/model` — Change the model the session uses from its next model call on.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| model | Model.Ref | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### session.move

`POST /api/session/{sessionID}/move` — Move a session to another project directory at the requested delivery boundary.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| directory | AbsolutePath | yes | — |
| delivery | Session.Inbox.Delivery \| `null` | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### session.environment

`PUT /api/session/{sessionID}/environment` — Replace the process environment used by local shell commands for this session.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| variables | object (string values) | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### session.view

`POST /api/session/{sessionID}/view` — Mark the idle transition observed by the viewer as viewed.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |

Request body (`application/json`, required):

| Name | Type | Required | Description |
|------|------|----------|-------------|
| idle | number | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### experimental.session.asset

`GET /api/experimental/session/{sessionID}/asset` — Experimental: may change without compatibility guarantees. Behind the session_asset flag; 503 while it is off. List the images, videos, audio files and documents a session's transcript shows, oldest first: user attachments, tool files, documents the read tool read, generated media, files finished replies name that exist, and media files and documents the write tool wrote. Text files, as Markdown, plain text and code, are not listed. Leaves out messages at or after a staged revert. session.asset.added, session.asset.updated and session.asset.removed events keep a listed session current; staging or clearing a revert changes what this returns without them, so list again on session.revert.staged and session.revert.cleared.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | path | Session.ID | yes | — |
| type | query | SessionAsset.Type \| SessionAsset.Type[] | no | Only these types. Repeat it for several, as in type=image&type=video. |
| order | query | SessionAsset.Order | no | asc, oldest first (the default), or desc, newest first. |
| counts | query | `true` \| `false` | no | When true, also return how many images, videos, audio files and documents match the other filters, for tab badges. |
| source | query | SessionAsset.Source | no | — |
| messageID | query | Session.Message.ID | no | Only the assets this message shows. |
| distinct | query | `true` \| `false` | no | Only the first appearance of each file, by key, whatever the order. Defaults to false. |
| limit | query | string | no | Maximum number of assets to return. Defaults to 100. |
| cursor | query | SessionAsset.ListCursor | no | Opaque cursor from a previous page's cursor.next, with the same filters. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | SessionAsset.ListResponse | SessionAsset.ListResponse |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |
| 500 | UnknownError | UnknownErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

`SessionAsset.ListResponse`: `{ data: SessionAsset.Info[], cursor: { next?: SessionAsset.ListCursor | null }, counts?: SessionAsset.Counts | null }`. `SessionAsset.Counts` has the numbers `image`, `video`, `audio` and `document`.

`SessionAsset.Info`:

| Name | Type | Required | Description |
|------|------|----------|-------------|
| id | string | yes | Stable for the same message and slot: `<messageID>:file:<index>`, `<messageID>:attachment:<index>`, `<messageID>:tool:<callID>:<index>`, `<messageID>:read:<callID>`, `<messageID>:generated:<index>`, `<messageID>:text:<part>:<index>` (counted from 0 among the reply's text parts and the files each names) or `<messageID>:written:<callID>`. Nested read and written slots append `:<index>` for the call within execute. |
| sessionID | Session.ID | yes | — |
| messageID | Session.Message.ID | yes | — |
| callID | string | no | The tool call that produced it. |
| source | SessionAsset.Source | yes | — |
| type | SessionAsset.Type | yes | — |
| mime | string | yes | — |
| name | string | no | — |
| key | string | yes | The same for every appearance of one file: `file:<environmentID>:<path>` for a file on disk, `sha256:<hex>` for bytes with no file behind them. |
| blobID | Blob.ID | no | The blob holding its bytes; read them from /api/experimental/blob/:blobID/content. |
| path | string | no | The file's absolute path in its environment. When both are set, the file is current and blobID holds the bytes as they were shown. |
| environmentID | string | no | Where path is: local for the server's own disk, or a workspace or paired machine ID. |
| bytes | number | no | — |
| size | Blob.Size | no | — |
| durationMs | number | no | — |
| text | string | no | How a reply named the file, as written, so a client can place it under the text that names it. |
| time | SessionAsset.Time | yes | — |

| Schema | Values | Description |
|--------|--------|-------------|
| SessionAsset.Type | `image` \| `video` \| `audio` \| `document` | document is a PDF, office, iWork, OpenDocument, EPUB, RTF or ZIP file. Text files, as Markdown, plain text and code, are not assets. |
| SessionAsset.Source | `user` \| `tool` \| `generated` \| `reply` \| `written` | Where it came from: a user attachment (inline, or sent as a path), a tool's output (a file it returned, or a document the read tool read), an image or video generation, a file a finished reply names, or a file the write tool wrote. |
| SessionAsset.Order | `asc` \| `desc` | — |

## Notes

- `experimental.session.stats`, `experimental.session.import`, `experimental.session.export` and `experimental.session.asset` carry the `session` tag but live under `/api/experimental/`; treat them as unstable (see `experimental.md`).
- `experimental.session.asset` was added after v2.5.1.
- `$ref` schema names (for example `Session.Info`, `Session.ID`) are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- This is the OpenCode server HTTP API. The Claude Code and Codex products have different server surfaces (anthropic-claude-code, openai-codex).
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [session-messages.md](./session-messages.md)
- [session-inbox-revert.md](./session-inbox-revert.md)
- [session-forms.md](./session-forms.md)
- [experimental.md](./experimental.md)
- [pty.md](./pty.md)
