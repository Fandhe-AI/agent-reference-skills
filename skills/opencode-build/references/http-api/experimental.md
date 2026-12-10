---
source: https://opencode.ai/docs/build/api/#tag-experimental
---

# Experimental API

HTTP API operations of the `experimental` tag: media, artifacts, background jobs, environment secrets, skill files, the browser tunnel and the feature-flag read (the `flag` tag). Automations, blobs, machines, push and spaces have their own pages. All of them are unstable and may change without notice.

## Signature / Usage

| Method | Path | operationId | Summary |
|--------|------|-------------|---------|
| GET | `/api/experimental/media/{hash}` | `experimental.media.get` | Read media blob |
| GET | `/api/experimental/artifacts/providers` | `experimental.artifacts.providers` | List artifact providers |
| GET | `/api/experimental/artifacts` | `experimental.artifacts.list` | List artifacts |
| POST | `/api/experimental/artifacts` | `experimental.artifacts.create` | Create artifact |
| GET | `/api/experimental/artifacts/{artifactID}` | `experimental.artifacts.get` | Read artifact |
| PATCH | `/api/experimental/artifacts/{artifactID}` | `experimental.artifacts.update` | Update artifact |
| DELETE | `/api/experimental/artifacts/{artifactID}` | `experimental.artifacts.delete` | Delete artifact |
| GET | `/api/experimental/artifacts/{artifactID}/view/*` | `experimental.artifacts.view` | View local artifact |
| GET | `/api/experimental/job` | `experimental.job.list` | List background jobs |
| GET | `/api/experimental/skill/{skillID}/file/*` | `experimental.skill.file` | Read skill file |
| POST | `/api/experimental/job/{id}/cancel` | `experimental.job.cancel` | Cancel background job |
| GET | `/api/experimental/secret` | `experimental.secret.list` | List environment secrets |
| PUT | `/api/experimental/secret` | `experimental.secret.set` | Set environment secret |
| DELETE | `/api/experimental/secret` | `experimental.secret.remove` | Remove environment secret |
| GET | `/api/experimental/browser/tunnel` | `experimental.browser.tunnel` | Open a browser attachment binary stream tunnel |
| GET | `/api/experimental/flag` | `experimental.flag.get` | Get feature flags |

Excerpt from openapi.json (v2.5.1), operation `experimental.job.cancel`:

```json
  {
    "method": "POST",
    "path": "/api/experimental/job/{id}/cancel",
    "tags": [
      "experimental"
    ],
    "operationId": "experimental.job.cancel",
    "parameters": [
      {
        "name": "id",
        "in": "path",
        "schema": {
          "type": "string"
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
      }
    },
    "description": "Cancel a running background job, interrupting the work it started. Cancelling a job that already finished does nothing. Experimental: may change without compatibility guarantees.",
    "summary": "Cancel background job"
  }
```

Artifact operations take an optional `location` query parameter (object `{ directory: string | null }`, no `style` set in the spec) and return `{ location: Location.PublicRef, data }`.

## Options / Props

### experimental.media.get

`GET /api/experimental/media/{hash}` — Read a content-addressed media blob by SHA-256 hash with immutable Cache-Control, ETag, and 304 Not Modified support. Only blobs a stored message or inbox item still references are served. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| hash | path | MediaHash | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `application/octet-stream` (binary) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | FileNotFoundError | FileNotFoundErrorEncoded |

### experimental.artifacts.providers

`GET /api/experimental/artifacts/providers` — Return active artifact providers and default. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ location, data: Artifact.Provider[] }` (Artifact.Provider: `id`, `name`, `capabilities`: Artifact.Capability[], `audiences`: Artifact.Visibility[], `defaultAudience`: Artifact.Visibility, `default`: boolean) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | LocationNotFoundError | LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.artifacts.list

`GET /api/experimental/artifacts` — List published artifacts, newest update first. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |
| sessionID | query | Session.ID | no | — |
| provider | query | string | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ location, data: Artifact.Info[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | SessionNotFoundError \| LocationNotFoundError | SessionNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.artifacts.create

`POST /api/experimental/artifacts` — Publish a new artifact through the selected or default artifact provider. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

Request body (`application/json`, required): Artifact.CreateInput

| Name | Type | Required | Description |
|------|------|----------|-------------|
| title | string | yes | — |
| files | object (string values) | yes | — |
| entry | string | no | — |
| provider | string | no | — |
| sessionID | Session.ID | no | — |
| visibility | Artifact.Visibility | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ location, data: Artifact.Info }` (`id`, `provider`, `sessionID`, `title`, `entry`, `url`, `visibility`, `time: { created, updated }`) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | ProviderNotFoundError \| SessionNotFoundError \| LocationNotFoundError | ProviderNotFoundErrorEncoded \| SessionNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.artifacts.get

`GET /api/experimental/artifacts/{artifactID}` — Read an artifact's metadata and file contents. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| artifactID | path | Artifact.ID (pattern `^art_`) | yes | — |
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ location, data: Artifact.Content }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | ProviderNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError | ProviderNotFoundErrorEncoded \| ArtifactNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.artifacts.update

`PATCH /api/experimental/artifacts/{artifactID}` — Replace an artifact's files at the same ID and URL. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| artifactID | path | Artifact.ID | yes | — |
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

Request body (`application/json`, required): Artifact.UpdateInput

| Name | Type | Required | Description |
|------|------|----------|-------------|
| title | string | no | — |
| files | object (string values) | yes | — |
| entry | string | no | — |
| sessionID | Session.ID | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ location, data: Artifact.Info }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | ProviderNotFoundError \| SessionNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError | ProviderNotFoundErrorEncoded \| SessionNotFoundErrorEncoded \| ArtifactNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.artifacts.delete

`DELETE /api/experimental/artifacts/{artifactID}` — Remove an artifact and its stored files. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| artifactID | path | Artifact.ID | yes | — |
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | `<No Content>` | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | ProviderNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError | ProviderNotFoundErrorEncoded \| ArtifactNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.artifacts.view

`GET /api/experimental/artifacts/{artifactID}/view/*` — Serve HTML and static files from the local provider. Experimental: needs experimental.artifacts in the Location's config and may change without notice.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| artifactID | path | Artifact.ID | yes | — |
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `application/octet-stream` (binary) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |
| 404 | FileNotFoundError \| ArtifactNotFoundError \| LocationNotFoundError | FileNotFoundErrorEncoded \| ArtifactNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 503 | ServiceUnavailableError | ServiceUnavailableErrorEncoded |

### experimental.job.list

`GET /api/experimental/job` — List active and unconsumed background jobs, optionally filtered by owning session, descendants, or kind. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| sessionID | query | Session.ID | no | Filter to background jobs owned by this session. |
| kind | query | Job.Kind | no | Filter by background job kind. |
| status | query | Job.Status | no | Filter by job status (running, completed, error, or cancelled). |
| descendants | query | `true` \| `false` | no | When sessionID is set, also include background jobs owned by child and nested subagent sessions. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `{ data: Job.Info[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SessionNotFoundError | SessionNotFoundErrorEncoded |

### experimental.skill.file

`GET /api/experimental/skill/{skillID}/file/*` — Read one file of a skill, loading it when the skill serves it on demand. SKILL.md returns the body without frontmatter. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| skillID | path | Skill.ID | yes | — |
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | `application/octet-stream` (binary) |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | SkillNotFoundError \| FileNotFoundError \| LocationNotFoundError | SkillNotFoundErrorEncoded \| FileNotFoundErrorEncoded \| LocationNotFoundErrorEncoded |
| 502 | SkillLoadError | SkillLoadErrorEncoded |

### experimental.job.cancel

`POST /api/experimental/job/{id}/cancel` — Cancel a running background job, interrupting the work it started. Cancelling a job that already finished does nothing. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| id | path | string | yes | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |

### experimental.secret.list

`GET /api/experimental/secret` — List stored environment secret metadata (names, scopes, timestamps). Secret values are never returned. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| projectID | query | Project.ID | no | Optional project ID to include project-scoped secrets alongside global secrets. |
| scope | query | EnvSecret.Scope | no | Optional scope filter: global or project. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: EnvSecret.Summary[] }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |

### experimental.secret.set

`PUT /api/experimental/secret` — Create or rotate a write-only environment secret in global or project scope. Experimental: may change without compatibility guarantees.

Request body (`application/json`, required): EnvSecret.SetInput

| Name | Type | Required | Description |
|------|------|----------|-------------|
| name | EnvSecret.Name | yes | — |
| value | string (minLength 1) | yes | — |
| scope | EnvSecret.Scope | yes | — |
| projectID | Project.ID | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ data: EnvSecret.Summary }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |

### experimental.secret.remove

`DELETE /api/experimental/secret` — Delete a stored environment secret by name and scope. Experimental: may change without compatibility guarantees.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| name | query | EnvSecret.Name | yes | — |
| scope | query | EnvSecret.Scope | yes | — |
| projectID | query | Project.ID | no | — |

| Status | Description | Schema |
|--------|-------------|--------|
| 204 | <No Content> | — |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |

### experimental.browser.tunnel

`GET /api/experimental/browser/tunnel` — Upgrade to a binary WebSocket carrying multiplexed TCP streams for one live desktop browser attachment. Requires a short-lived, single-use attachment-bound ticket in the x-opencode-browser-ticket header minted through authenticated browser RPC. Never accepts a session ID or browser cookie alone. Experimental: may change without compatibility guarantees.

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | boolean |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 403 | ForbiddenError | ForbiddenErrorEncoded |

### experimental.flag.get

`GET /api/experimental/flag` — Experimental. Return the resolved feature flags the location's clients may act on, keyed by flag name. Flags not listed are off.

| Parameter | In | Type | Required | Description |
|-----------|----|------|----------|-------------|
| location | query | object `{ directory }` | no | Location to run the request in, sent as location[directory]. Omit to use the server's default location. |

| Status | Description | Schema |
|--------|-------------|--------|
| 200 | Success | object `{ location: Location.PublicRef, data: object (boolean values) }` |
| 400 | InvalidRequestError | InvalidRequestErrorEncoded |
| 401 | UnauthorizedError | UnauthorizedErrorEncoded |
| 404 | LocationNotFoundError | LocationNotFoundErrorEncoded |

## Notes

- Unstable API: every operation here is under `/api/experimental/`. The spec states "may change without notice" or "may change without compatibility guarantees" on each; artifacts require `experimental.artifacts` in the Location's config.
- `$ref` schema names are defined under `components.schemas` of the OpenAPI document and are not expanded here.
- `experimental.flag.get` is tagged `flag` (anchor `#tag-flag`), not `experimental`.
- Source: https://opencode.ai/docs/build/api/ (OpenCode v2.5.1, tag `v2.5.1`, retrieved 2026-12-10). The session schedule operations (`experimental.schedule.*`) of v2.3.0 are absent from v2.5.1; automations are in [automation.md](./automation.md).

## Related

- [automation.md](./automation.md)
- [blob.md](./blob.md)
- [machine.md](./machine.md)
- [push.md](./push.md)
- [space.md](./space.md)
- [session.md](./session.md)
- [persistent-pty.md](./persistent-pty.md)
- [pty.md](./pty.md)
