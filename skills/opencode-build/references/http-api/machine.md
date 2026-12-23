---
source: https://opencode.ai/docs/build/api/#tag-experimental
---

# Machine API (experimental)

HTTP API operations for paired machines: the worker link, adding and removing machines, updating a worker, and reading machine files. Behind the `machines` flag.

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| GET | `/api/experimental/machine/link` | `experimental.machine.link` | Connect a machine |
| GET | `/api/experimental/machine` | `experimental.machine.list` | List machines |
| POST | `/api/experimental/machine` | `experimental.machine.add` | Add or invite a machine |
| DELETE | `/api/experimental/machine/{name}` | `experimental.machine.remove` | Remove a machine |
| POST | `/api/experimental/machine/{name}/update` | `experimental.machine.update` | Update a machine's worker |
| POST | `/api/experimental/machine/file/ticket` | `experimental.machine.file.ticket` | Create a machine file URL |
| GET | `/api/experimental/machine/file/read` | `experimental.machine.file.read` | Read a machine file |
| GET | `/api/experimental/machine/file/list` | `experimental.machine.file.list` | List a machine directory |

Excerpt from openapi.json (v2.6.7), operation `experimental.machine.link`:

```json
  {
    "method": "GET",
    "path": "/api/experimental/machine/link",
    "tags": [
      "experimental"
    ],
    "operationId": "experimental.machine.link",
    "parameters": [],
    "security": [],
    "responses": {
      "200": {
        "description": "Success",
        "content": {
          "application/json": {
            "schema": {
              "type": "boolean"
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
    "description": "Upgrade to a WebSocket that carries a machine's link to this server: binary messages only, each at most 65,535 bytes. It takes no server password. The link's own handshake, which starts with the machine's first message, is the only way in: it admits a key this server has paired or a valid join string, and closes the socket on anything else without saying why. Behind the machines flag; without it the route does not exist. Experimental: may change without compatibility guarantees.",
    "summary": "Connect a machine",
    "x-websocket": true
  }
```

## Options / Props

### experimental.machine.link

`GET /api/experimental/machine/link` — Upgrade to a WebSocket that carries a machine's link to this server: binary messages only, each at most 65,535 bytes. It takes no server password. The link's own handshake, which starts with the machine's first message, is the only way in: it admits a key this server has paired or a valid join string, and closes the socket on anything else without saying why. Behind the machines flag; without it the route does not exist. Experimental: may change without compatibility guarantees.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | boolean |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.machine.list

`GET /api/experimental/machine` — List known machines and the status of each. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Machine.Info[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |

### experimental.machine.add

`POST /api/experimental/machine` — Add a machine by name if it does not exist, then create a single-use join string carrying the given reach addresses. Behind the machines flag. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): Machine.AddPayload

| Name | Type | Required | Description |
|------|------|----------|-------------|
| name | string | yes | — |
| reach | Machine.Reach[] | yes | — |
| replace | boolean \| null | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Machine.Invite }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | MachineNotFoundError | MachineNotFoundErrorEncoded |
| 409 | ConflictError | ConflictErrorEncoded |

### experimental.machine.remove

`DELETE /api/experimental/machine/{name}` — Forget a machine by name, closing any live link and revoking its key. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| name | path | string | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | MachineNotFoundError | MachineNotFoundErrorEncoded |

### experimental.machine.update

`POST /api/experimental/machine/{name}/update` — Ask an online machine's worker to update itself to a version, fetched and verified from its own update source, and return its first answer. `drain` (the default) waits for running commands and port forwards to finish; `force` stops them. The machine lists the new version once it reconnects. An invalid version is a 400 InvalidRequestError, a worker that refuses is a 409 ConflictError, and an offline machine or one that does not answer is a 503 ServiceUnavailableError. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| name | path | string | yes | — |

Request body (`application/json`, required): Machine.UpdatePayload

| Name | Type | Required | Description |
|------|------|----------|-------------|
| version | string | no | — |
| mode | Machine.UpdateMode | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Machine.UpdateResult }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | MachineNotFoundError | MachineNotFoundErrorEncoded |
| 409 | ConflictError | ConflictErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.machine.file.ticket

`POST /api/experimental/machine/file/ticket` — Create a read URL for one machine path that media elements can load without credentials. With a server password it carries a ticket valid for an hour, across any number of range requests, for that exact path only; changing the password revokes it. A path that is not a machine path is a 400 InvalidRequestError; the machine need not be online. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| path | query | string | yes | A machine or workspace path, absolute or from its home: `gpu:/work/a.png`, `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Machine.FileTicket }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |

### experimental.machine.file.read

`GET /api/experimental/machine/file/read` — Stream one file on a paired machine or in a workspace with the same ETag, Last-Modified and single-range support as fs.read. A workspace is woken by the read. A relative path is a 400 InvalidRequestError, a ticket that is invalid, expired or for another path a 401 UnauthorizedError, a file the machine may not open a 403 ForbiddenError, an unknown machine or workspace or a missing file a 404, any other refusal by the machine a 409 ConflictError with its reason, and an offline machine or a workspace that cannot be woken a 503 ServiceUnavailableError. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| path | query | string | yes | A machine or workspace path, absolute or from its home: `gpu:/work/a.png`, `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`. |
| ticket | query | string | no | A ticket from experimental.machine.file.ticket for this exact path, which authorizes the read without the usual credentials. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `application/octet-stream` (binary) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | MachineNotFoundError \| FileNotFoundError | MachineNotFoundErrorEncoded \| FileNotFoundErrorEncoded |
| 409 | ConflictError | ConflictErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.machine.file.list

`GET /api/experimental/machine/file/list` — List the files and directories directly in a directory on a paired machine or in a workspace, directories first. A symlink is listed as what it points to, and a dangling one is left out. Errors as in file.read. Behind the machines flag. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| path | query | string | yes | A machine or workspace path, absolute or from its home: `gpu:/work/a.png`, `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: Machine.FileEntry[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | MachineNotFoundError \| FileNotFoundError | MachineNotFoundErrorEncoded \| FileNotFoundErrorEncoded |
| 409 | ConflictError | ConflictErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

## Notes

- Unstable API: every operation here is under `/api/experimental/` and the spec marks them as changing without compatibility guarantees.
- Most operations are behind the `machines` flag (see `experimental.flag.get` in [experimental.md](./experimental.md)).
- `$ref` schema names are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23); added after v2.3.0.

## Related

- [experimental.md](./experimental.md)
- [overview.md](./overview.md)
