---
source: https://opencode.ai/docs/build/api/#tag-experimental
---

# Blob API (experimental)

HTTP API operations for stored blobs such as generated videos: create from a raw request body, list, read info, rename, delete, and stream the bytes with Range support.

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| GET | `/api/experimental/blob` | `experimental.blob.list` | List blobs |
| POST | `/api/experimental/blob` | `experimental.blob.create` | Create blob |
| GET | `/api/experimental/blob/{blobID}` | `experimental.blob.get` | Get blob |
| PATCH | `/api/experimental/blob/{blobID}` | `experimental.blob.update` | Update blob |
| DELETE | `/api/experimental/blob/{blobID}` | `experimental.blob.remove` | Delete blob |
| GET | `/api/experimental/blob/{blobID}/content` | `experimental.blob.content` | Read blob content |

Excerpt from openapi.json (v2.6.7), operation `experimental.blob.list`:

```json
  {
    "method": "GET",
    "path": "/api/experimental/blob",
    "tags": [
      "experimental"
    ],
    "operationId": "experimental.blob.list",
    "parameters": [
      {
        "name": "sessionID",
        "in": "query",
        "schema": {
          "anyOf": [
            {
              "$ref": "#/components/schemas/Session.ID"
            }
          ]
        },
        "required": false,
        "description": "Only blobs made in this session."
      },
      {
        "name": "mime",
        "in": "query",
        "schema": {
          "anyOf": [
            {
              "type": "string"
            }
          ]
        },
        "required": false,
        "description": "Only blobs whose mime type starts with this, matched case-sensitively: video/ for every video, image/png for PNGs."
      },
      {
        "name": "limit",
        "in": "query",
        "schema": {
          "anyOf": [
            {
              "type": "string"
            }
          ]
        },
        "required": false,
        "description": "Maximum number of blobs to return. Defaults to 50."
      },
      {
        "name": "cursor",
        "in": "query",
        "schema": {
          "anyOf": [
            {
              "$ref": "#/components/schemas/Blob.ListCursor"
            }
          ]
        },
        "required": false,
        "description": "Opaque cursor from a previous page's cursor.next or cursor.previous. It carries that page's filter, so sessionID and mime are ignored."
      }
    ],
    "security": [],
    "responses": {
      "200": {
        "description": "Blob.ListResponse",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Blob.ListResponse"
            }
          }
        }
      },
      "400": {
        "description": "InvalidCursorError | InvalidRequestError",
        "content": {
          "application/json": {
            "schema": {
              "anyOf": [
                {
                  "$ref": "#/components/schemas/InvalidCursorErrorEncoded"
                },
                {
                  "$ref": "#/components/schemas/InvalidRequestErrorEncoded"
                }
              ]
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
    "description": "List stored blobs newest first, one session's or every blob, or those whose mime type starts with a prefix. Use cursor.next or cursor.previous to move through the pages. Experimental: may change without compatibility guarantees.",
    "summary": "List blobs"
  }
```

## Options / Props

### experimental.blob.list

`GET /api/experimental/blob` — List stored blobs newest first, one session's or every blob, or those whose mime type starts with a prefix. Use cursor.next or cursor.previous to move through the pages. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | query | Session.ID | no | Only blobs made in this session. |
| mime | query | string | no | Only blobs whose mime type starts with this, matched case-sensitively: video/ for every video, image/png for PNGs. |
| limit | query | string | no | Maximum number of blobs to return. Defaults to 50. |
| cursor | query | Blob.ListCursor | no | Opaque cursor from a previous page's cursor.next or cursor.previous. It carries that page's filter, so sessionID and mime are ignored. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Blob.ListResponse | Blob.ListResponse |
| 400 | InvalidCursorError \| InvalidRequestError | InvalidCursorErrorEncoded \| InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.blob.create

`POST /api/experimental/blob` — Store the raw request body as a new blob. Its type is read from its first bytes, falling back to the request's content-type; an image's or video's size and a video's length are read from its headers. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| name | query | string | no | A display name, such as the file name. |
| sessionID | query | Session.ID | no | The session the blob belongs with. A label only: deleting the session keeps the blob. |

Request body (`application/octet-stream`, required): inline

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Blob.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.blob.get

`GET /api/experimental/blob/{blobID}` — Read a stored blob's info. Its bytes are at /content. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| blobID | path | Blob.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Blob.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | BlobNotFoundError | BlobNotFoundErrorEncoded |

### experimental.blob.update

`PATCH /api/experimental/blob/{blobID}` — Change a blob's name or metadata. Its bytes, and what was read from them, never change. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| blobID | path | Blob.ID | yes | — |

Request body (`application/json`, required): Blob.UpdatePayload

| Name | Type | Required | Description |
|------|------|----------|-------------|
| name | string \| null | no | — |
| metadata | Blob.Metadata \| null | no | Replaces the blob's metadata. At most 100 KB as JSON. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Blob.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | BlobNotFoundError | BlobNotFoundErrorEncoded |

### experimental.blob.remove

`DELETE /api/experimental/blob/{blobID}` — Delete a blob and its bytes. Returns 409 if it is still referenced by a session. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| blobID | path | Blob.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | BlobNotFoundError | BlobNotFoundErrorEncoded |
| 409 | ConflictError | ConflictErrorEncoded |

### experimental.blob.content

`GET /api/experimental/blob/{blobID}/content` — Stream a stored blob's bytes, such as a generated video, with single byte Range, ETag and 304 Not Modified support. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| blobID | path | Blob.ID | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `application/octet-stream` (binary) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | BlobNotFoundError | BlobNotFoundErrorEncoded |

## Notes

- Unstable API: every operation here is under `/api/experimental/` and the spec marks them as changing without compatibility guarantees.
- `$ref` schema names are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23); added after v2.3.0.

## Related

- [experimental.md](./experimental.md)
- [generate-form.md](./generate-form.md)
- [overview.md](./overview.md)
