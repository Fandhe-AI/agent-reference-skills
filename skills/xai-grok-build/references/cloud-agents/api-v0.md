---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/v0
---

# Cloud Agents API v0 (legacy)

Legacy v0 REST surface to launch and manage cloud agents: list, status, conversation, artifacts, launch, follow-up, stop, delete, and pending pool requests. New integrations should use the current Cloud Agents API; v0 remains available during the migration window.

## Signature / Usage

```bash
curl --request POST \
  --url https://api.cursor.com/v0/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
  "prompt": {
    "text": "Add a README.md file with installation instructions",
    "images": [
      {
        "data": "iVBORw0KGgoAAAANSUhEUgAA...",
        "dimension": {
          "width": 1024,
          "height": 768
        }
      }
    ]
  },
  "model": "claude-4.5-sonnet-thinking",
  "source": {
    "repository": "https://github.com/your-org/your-repo",
    "ref": "main"
  },
  "target": {
    "autoCreatePr": true,
    "branchName": "feature/add-readme"
  }
}'
```

Default model:

```bash
curl --request POST \
  --url https://api.cursor.com/v0/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
  "prompt": {
    "text": "Summarize open pull requests and suggest next steps"
  },
  "model": "default",
  "source": {
    "repository": "https://github.com/your-org/your-repo"
  }
}'
```

```json
{
  "id": "bc_abc123",
  "name": "Add README Documentation",
  "status": "CREATING",
  "source": {
    "repository": "https://github.com/your-org/your-repo",
    "ref": "main"
  },
  "target": {
    "branchName": "feature/add-readme",
    "url": "https://cursor.com/agents?id=bc_abc123",
    "prUrl": "https://github.com/your-org/your-repo/pull/123",
    "autoCreatePr": true,
    "openAsCursorGithubApp": false,
    "skipReviewerRequest": false
  },
  "createdAt": "2024-01-15T10:30:00Z"
}
```

```bash
curl --request GET \
  --url https://api.cursor.com/v0/agents \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v0/agents/bc_abc123 \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v0/agents/bc_abc123/conversation \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v0/agents/bc-00000000-0000-0000-0000-000000000001/artifacts \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/agents/bc-00000000-0000-0000-0000-000000000001/artifacts/download?path=/opt/cursor/artifacts/screenshot.png" \
  -u YOUR_API_KEY:
```

```bash
curl --request POST \
  --url https://api.cursor.com/v0/agents/bc_abc123/followup \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
  "prompt": {
    "text": "Also add a section about troubleshooting",
    "images": [
      {
        "data": "iVBORw0KGgoAAAANSUhEUgAA...",
        "dimension": {
          "width": 1024,
          "height": 768
        }
      }
    ]
  }
}'
```

```bash
curl --request POST \
  --url https://api.cursor.com/v0/agents/bc_abc123/stop \
  -u YOUR_API_KEY:
```

```bash
curl --request DELETE \
  --url https://api.cursor.com/v0/agents/bc_abc123 \
  -u YOUR_API_KEY:
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `GET /v0/agents` | List agents (`limit` default 20 max 100, `cursor`, `prUrl`) |
| `GET /v0/agents/{id}` | Agent status and results |
| `GET /v0/agents/{id}/conversation` | Conversation history (not available if the agent was deleted) |
| `GET /v0/agents/{id}/artifacts` | List artifacts (at most 100; agents created within the last 6 months) |
| `GET /v0/agents/{id}/artifacts/download` | 15-minute presigned S3 URL; `path` is the `absolutePath` from the list |
| `POST /v0/agents` | Launch an agent |
| `POST /v0/agents/{id}/followup` | Add a follow-up |
| `POST /v0/agents/{id}/stop` | Stop a running agent |
| `DELETE /v0/agents/{id}` | Delete an agent (permanent) |
| `GET /v0/me` | API key info (`apiKeyName`, `createdAt`, `userEmail`) |
| `GET /v0/models` | Recommended explicit model IDs (does not include `"default"`) |
| `GET /v0/repositories` | GitHub.com repositories from your personal GitHub connection; limit 5/minute and 30/hour; can take tens of seconds; GitHub Enterprise Server repos aren't listed and service account keys get an empty list (pass the repository URL at launch instead) |
| `GET /v0/private-workers/pending-requests` | List pending pool requests (`limit` default 50 max 100, `pageToken`, `repository`, `pool`) |

Launch request body:

| Field | Type | Description |
| :-- | :-- | :-- |
| `prompt` | object (required) | `prompt.text` (required) and `prompt.images` (array of base64 `data` plus `dimension`, max 5). |
| `model` | string (optional) | Explicit model ID, or `"default"`. When omitted: user default model, then team default model, then a system default. |
| `source` | object (optional) | When omitted (or none of repository, prUrl, environmentName is set), the agent starts from your saved default environment or repository (personal first, then team; service account keys use the team default only); no saved default returns `400`. With only `ref` and a default environment, it starts from that environment's root repository at `ref`. `source.repository` (GitHub repository URL), `source.ref` (branch name or full 40-character commit SHA), `source.prUrl` (when set, repository and ref are ignored; can't be combined with environmentName), `source.environmentName` (saved environment; personal match first, then team; service account keys match team environments only; oldest wins on duplicate names). `environmentName` can't be combined with repository, ref, prUrl, inferRepository, or usePrivateWorker (`400`); `400` also if no environment has the name, it has no repositories, or you can't access one. |
| `target.autoCreatePr` | boolean | Open a pull request on completion. Default false. |
| `target.openAsCursorGithubApp` | boolean | Open the PR as the Cursor GitHub App; only applies if autoCreatePr is true. Default false. |
| `target.skipReviewerRequest` | boolean | Only applies if autoCreatePr is true and the PR is opened as the Cursor GitHub App. Default false. |
| `target.branchName` | string | Custom branch name. |
| `target.autoBranch` | boolean (default true) | Create a new branch (true) or push to the PR's existing head branch (false); only when `source.prUrl` is provided. |
| `webhook.url` | string (required if webhook provided) | URL to receive status change notifications. |
| `webhook.secret` | string | Secret for payload verification (minimum 32 characters). |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/v0 (retrieved 2026-12-24)
- This page documents the legacy v0 API; v0 uses Basic Authentication with a user API key from Grok Dashboard → API Keys (https://grok.com/dashboard/api-keys) or a service account API key. MCP is not yet supported by the Cloud Agents API. The webhook field uses the format in [api-webhooks.md](./api-webhooks.md). The current API is in [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md).
- This is the Grok Build API, not the Claude API or OpenAI API (skills `anthropic-api-core`, `openai-api-core`); `api.cursor.com` hosts are kept verbatim from the source.
- `repoUrl` omits embedded credentials when the original repository URL includes userinfo.
- Artifacts: `absolutePath` is a filesystem path, not a URL; pass it as `path` to the download endpoint. If the agent is older than 6 months, the request returns a `400` error. Both artifact endpoints are rate limited to 300 requests per minute and 6000 requests per hour.
- Stop pauses execution without deleting the agent; a follow-up to a stopped agent starts it running again. Delete is permanent.
- Pending pool requests require a service account API key, return the key's team requests and exclude My Machines requests; for repository-scoped keys pass `repository` (must be in scope). Response: `requests` (id, userId, optional userEmail / serviceAccountId / repo fields, labels, createdAtMs), `nextPageToken`, and `streamCursor` (opaque resume position for the SSE watch endpoint; expires five minutes after the list that issued it). See [api-endpoints-workers-pools.md](./api-endpoints-workers-pools.md) for the full controller endpoints.

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [api-webhooks.md](./api-webhooks.md)
- [api-endpoints-workers-pools.md](./api-endpoints-workers-pools.md)
