---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: environments and builds

Endpoints to script saved Cloud Agent environments (repositories plus `environment.json` configuration), their history, and their Builds.

## Signature / Usage

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "owner": "team",
    "name": "Web app",
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}"
  }'
```

Read the configuration from `.cursor/environment.json` in `your-web-app` instead:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "owner": "team",
    "name": "Web app",
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" }
    ],
    "repoFile": { "url": "https://github.com/your-org/your-web-app" }
  }'
```

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/environments?repo=github.com/your-org/your-web-app&repo=github.com/your-org/your-api' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY:
```

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "Web app (staging)",
    "environmentJson": "{\"install\": \"pnpm install --frozen-lockfile\", \"start\": \"sudo service docker start\"}"
  }'
```

Change build settings:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "buildSettings": {
      "pullLatestCode": "when_stale",
      "stalenessThresholdHours": 12,
      "installTimeoutMinutes": null
    }
  }'
```

Stop reading the file and use the configuration you send, with `your-api` as the primary repository:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "repos": [
      { "url": "https://github.com/your-org/your-api" },
      { "url": "https://github.com/your-org/your-web-app" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}",
    "repoFile": null
  }'
```

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY:
```

History and Builds:

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/history?limit=2' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds?createdAfter=2026-09-29T00:00:00Z&limit=2' \
  -u YOUR_API_KEY:
```

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds \
  -u YOUR_API_KEY:
```

Start a draft Build of a feature branch:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "draft": true,
    "refs": [
      { "repoUrl": "https://github.com/your-org/your-web-app", "ref": "feature/new-checkout" }
    ]
  }'
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds/bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds/active \
  -u YOUR_API_KEY:
```

```json
{
  "type": "build",
  "buildId": "bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f"
}
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `POST /v1/environments` | Create a saved environment (`201`) |
| `GET /v1/environments` | List environments, most recently updated first |
| `GET /v1/environments/{id}` | Get an environment, latest configuration, and build settings |
| `PATCH /v1/environments/{id}` | Update an environment (`204`) |
| `DELETE /v1/environments/{id}` | Permanently delete an environment |
| `GET /v1/environments/{id}/history` | List history events, newest first (`limit` default 20 max 100, `cursor`) |
| `GET /v1/environments/{id}/builds` | List Builds (`status`, `createdAfter`, `createdBefore`, `limit` default 10 max 100, `cursor`) |
| `POST /v1/environments/{id}/builds` | Start a Build (`202`) |
| `GET /v1/environments/{id}/builds/{buildId}` | Get a Build (`404 build_not_found` for an unknown id) |
| `GET /v1/environments/{id}/builds/active` | What a new agent boots from |

Create body:

| Field | Type | Description |
| :-- | :-- | :-- |
| `owner` | string (required) | `personal` for the API key's user, or `team`. |
| `name` | string (required) | Display name, up to 255 characters; unique among the owner's environments (`409 environment_name_conflict`). |
| `repos` | array (required) | Entries with `url`; maximum 500; empty array allowed. Unreachable repository returns `400 repository_access`. |
| `environmentJson` | string (required unless `repoFile`) | JSON-encoded `.cursor/environment.json` schema. |
| `repoFile` | object (required unless `environmentJson`) | `url` (must name one of `repos`) and optional `path` (default `.cursor/environment.json`). Sending both or neither returns `400 validation_error`. |

List query: `query` (name contains, 1 to 255 chars), `owner`, `named`, `repo` (repeatable up to 100), `userId`, `limit` (default 20, max 100), `cursor`.

Update body: `name`, `environmentJson`, `repos` (send with `environmentJson`), `repoFile` (object or null; send with `repos` and `environmentJson`), `buildSettings` (send on its own).

`buildSettings`:

| Field | Type | Description |
| :-- | :-- | :-- |
| `pullLatestCode` | string | `when_stale` (default), `never`, or legacy `always` (readable, not settable). |
| `stalenessThresholdHours` | integer or null | 0 to 8,760; `0` pulls on every start; `null` means the default, 24. |
| `installTimeoutMinutes` | integer or null | 5 to 300; `null` means the default, 90. |

Build fields: `id`, `environmentId`, `status` (`IN_PROGRESS`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `SKIPPED`), `trigger` (`RECURRING`, `CONFIG_CHANGE`, `MANUAL`), `source` (`SYSTEM`, `WEBSITE`, `API`, `AGENT`), `draft`, `failure` (`type` `INSTALL_FAILED` or `TERMINAL_FAILURE`, optional `code`), `requestedRefs`, `repoCommits`, `snapshotState` (`ACTIVE`, `REAP_REQUESTED`, `DELETED`), `createdAt`, `updatedAt`, `completedAt`. Failure codes include `environment_json_invalid`, `bitbucket_server_not_enabled`, `origin_not_enabled`, `repo_url_invalid`, `snapshot_installation_missing`, `dockerfile_contents_not_enabled`.

History event fields: `id`, `createdAt`, `kind` (`created`, `updated`, `deleted`, `backfilled`, `changed`), `title`, `description`, `source` (`dashboard`, `setup_flow`, `restore`, `api`, `agent_run`, `repo_file`, `request_override`), `current`, `environmentJson`.

Start-build body (optional): `draft` (default false) and `refs` (entries `repoUrl` and `ref`; a non-default branch requires `draft: true`).

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- These are Grok Build environments, not Claude Code or Codex environments (skills `anthropic-claude-code-surfaces`, `openai-codex`). Source text keeps `.cursor/environment.json` verbatim.
- An environment that reads its configuration from a file in its only repository is locked to that file: Update returns `409 repo_file_environment_locked` for any otherwise valid request that sends `environmentJson`, `repos`, or `repoFile`. Without a file the first entry in `repos` is the primary repository.
- Agents and Builds read the configuration file when they start; a missing, empty, or unreadable file fails Builds, and agents fall back to the saved configuration (or an empty one). Grok Build doesn't check the file exists.
- Repository changes: only environments with two or more repositories can change them and they must keep at least two (`409 environment_repo_edit_blocked`); `409 repo_file_repo_removed` when the `repoFile.url` repository is dropped; `400 stored_repos_unreadable` when stored repositories can't be read. For Bitbucket Server send the repository's browse URL, not the clone URL.
- Update applies all fields together or none; `buildSettings` must be sent alone; setting `pullLatestCode` to `always` returns `400 validation_error`.
- List: team admins and service account API keys see every team environment; other callers only those whose repositories they can all access. A page can have fewer items than `limit`; keep paging until `nextCursor` is absent. A team admin can list another member's personal environments only by passing that `userId`.
- Start a Build: access follows Update, except a draft Build on a team environment needs only read access (non-draft needs admin when edits are limited to admins: `403 team_admin_required`). Repository-limited API keys can't start Builds (`404 environment_not_found` or `403 key_not_supported`). A team service account API key needs the `agent` scope (else `401 unauthorized`). `429 rate_limit_exceeded` for too many Builds in progress; on `503 upstream_error` don't retry automatically, check List Environment Builds first. Reading a new Build right away can briefly return `404`.
- Active build `type` is `build` or `universal_image` (Grok Build's default image).
- Builds concept: [builds.md](./builds.md); setup: [setup.md](./setup.md).

## Related

- [api-endpoints-secrets.md](./api-endpoints-secrets.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [builds.md](./builds.md)
- [setup.md](./setup.md)
