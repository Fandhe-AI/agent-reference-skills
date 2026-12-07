---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: projects

Beta endpoints to create, read, update, and archive Projects. A Project's coordinator is an agent that plans larger bodies of work and delegates it to other agents.

## Signature / Usage

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Move checkout from the legacy payments client to the new one"
    },
    "name": "Payments migration",
    "model": {
      "id": "composer-2"
    },
    "repos": [
      {
        "url": "https://github.com/your-org/your-repo",
        "startingRef": "main"
      }
    ],
    "appearance": {
      "icon": "rocket",
      "color": "blue"
    }
  }'
```

```json
{
  "project": {
    "id": "bc-00000000-0000-0000-0000-000000000001",
    "name": "Payments migration",
    "status": "ACTIVE",
    "appearance": {
      "icon": "rocket",
      "color": "blue"
    },
    "coordinatorAgentId": "bc-00000000-0000-0000-0000-000000000001",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:30:00.000Z",
    "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001"
  },
  "run": {
    "id": "run-00000000-0000-0000-0000-000000000001",
    "agentId": "bc-00000000-0000-0000-0000-000000000001",
    "status": "CREATING",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:30:00.000Z"
  }
}
```

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/projects?limit=20' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/agents?limit=20' \
  -u YOUR_API_KEY:
```

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "Payments migration, phase 2",
    "appearance": {
      "color": "green"
    }
  }'
```

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/archive \
  -u YOUR_API_KEY:
```

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/unarchive \
  -u YOUR_API_KEY:
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `POST /v1/projects` | Create a Project and enqueue its initial run |
| `GET /v1/projects` | List Projects you own or joined, newest first (`limit` default 20 max 100, `cursor`, `includeArchived` default true) |
| `GET /v1/projects/{id}` | Get a Project |
| `GET /v1/projects/{id}/agents` | List the agents your coordinator started (`limit`, `cursor`) |
| `PATCH /v1/projects/{id}` | Update name and/or appearance; responds `204` |
| `POST /v1/projects/{id}/archive` | Archive a Project |
| `POST /v1/projects/{id}/unarchive` | Unarchive a Project |

Create request body:

| Field | Type | Description |
| :-- | :-- | :-- |
| `prompt` | object (optional) | Task prompt for the coordinator; when omitted it opens with a greeting and waits for your first message. `prompt.text` required if provided; `prompt.images` up to 5, 15 MB each. |
| `model` | object (optional) | `model.id` (required if provided) and `model.params`. |
| `name` | string (optional) | Display name, maximum 100 characters. |
| `env` | object (optional) | Same fields as Create An Agent. |
| `repos` | array (optional) | Same fields and limits as Create An Agent. Omit both repos and env for a no-repo Project. |
| `appearance` | object (optional) | `icon` (1 to 64 letters, numbers, hyphens) and `color` (`default`, `green`, `cyan`, `blue`, `purple`, `magenta`, `orange`, `yellow`, `red`, `brand`). Send both, or neither. |
| `files` | array (optional) | Files written to the Project's shared context before the first run. Maximum 50 files, 256 KiB each, 2 MiB total; each has `path`, exactly one of `content` / `contentBase64`, optional `mimeType`. Cannot be combined with `projectId`. |
| `projectId` | string (optional) | Client-supplied `bc-<uuid>`; re-POSTing returns 409 `project_id_conflict`. Cannot be combined with `files`. |

Get-a-project response fields: `id`, `name`, `status` (`ACTIVE` or `ARCHIVED`), `appearance`, `coordinatorAgentId`, `url`, `createdAt`, `updatedAt`.

Shared errors: `403 feature_unavailable`, `403 plan_required`, `429 rate_limit_exceeded`, `500 internal_error`. Rate limits: create 30 a minute / 300 an hour; get 300 / 6,000; list Projects or Project agents 200 / 4,000; update, archive, unarchive 100 / 1,000.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- Grok Build Projects are not Claude Code subagents or Codex subtasks (skills `anthropic-claude-code-extend`, `openai-codex`).
- The Projects endpoints are in beta. Use a user API key: creating a Project with a service account API key returns `403 user_required`. Only the owner can update, archive, or unarchive (`403 owner_required`). A team admin can turn Projects off (`403 projects_disabled`; team Projects return `404 project_not_found`).
- Working with a Project: read coordinator replies with Stream An Agent on `coordinatorAgentId`; send it a message with Send A Follow-Up Or Steer (`409 agent_busy` while working; use `"delivery": "steer"`); follow delegated work with List Project Agents (your coordinator's 1,000 newest agents). See [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md).
- `files` is rolling out; if not enabled a request with `files` returns `400 files_not_supported`; `403 storage_not_allowed` when privacy settings don't let Grok Build store data. File paths: at most 512 UTF-8 bytes, unique, no leading or trailing `/`, no empty, `.`, or `..` segment, no backslash or control characters; top-level `inbox/` and `artifacts/` and any name starting with `.cursor` are reserved.
- List Projects pages may hold fewer than `limit` items while `nextCursor` is set; keep paging until `nextCursor` is absent. A Project's id is also its coordinator agent's id.
- Update: send at least one of `name` or `appearance`; `409 project_archived` when archived. Archive and unarchive are idempotent.

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [api-endpoints-environments.md](./api-endpoints-environments.md)
