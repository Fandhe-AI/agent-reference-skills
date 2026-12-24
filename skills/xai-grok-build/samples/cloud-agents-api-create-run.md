---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API create agent and run

Create a Cloud Agent with its first run, then read the run and stream its events (Cloud Agents API v1, public beta).

## Signature / Usage

Create an agent (`POST /v1/agents`):

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Add a README with setup instructions"
    },
    "model": {
      "id": "composer-2",
      "params": [
        { "id": "fast", "value": "true" }
      ]
    },
    "repos": [
      {
        "url": "https://github.com/your-org/your-repo",
        "startingRef": "main"
      }
    ],
    "mcpServers": [
      {
        "name": "linear",
        "type": "http",
        "url": "https://mcp.linear.app/sse",
        "headers": {
          "Authorization": "Bearer YOUR_LINEAR_API_KEY"
        }
      },
      {
        "name": "github",
        "type": "stdio",
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-github"],
        "env": {
          "GITHUB_TOKEN": "YOUR_GITHUB_TOKEN"
        }
      }
    ],
    "autoCreatePR": true
  }'
```

Response:

```json
{
  "agent": {
    "id": "bc-00000000-0000-0000-0000-000000000001",
    "name": "Add README with setup instructions",
    "status": "ACTIVE",
    "env": {
      "type": "cloud"
    },
    "repos": [
      {
        "url": "https://github.com/your-org/your-repo",
        "startingRef": "main"
      }
    ],
    "workOnCurrentBranch": false,
    "autoCreatePR": true,
    "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:30:00.000Z",
    "latestRunId": "run-00000000-0000-0000-0000-000000000001"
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

Get the run:

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

Stream the run as Server-Sent Events:

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/stream \
  -u YOUR_API_KEY: \
  --header 'Accept: text/event-stream'
```

## Options / Props

| Field | Notes |
| --- | --- |
| `prompt.text` | Required instruction text |
| `repos[].url` | Repository URL on any connected source control provider; `startingRef` is a branch or 40-character SHA |
| `env.type` | `cloud` uses managed VMs; `pool` and `machine` route to your own workers |
| `autoCreatePR` | Whether to open a pull request when the run completes |
| `mode` | `agent` (default) or `plan` for the first run |

## Notes

- Auth accepts Basic and Bearer; generate a user API key from Grok Dashboard → API Keys or use a service account API key.
- Only one run can be active per agent; a follow-up while busy returns `409 agent_busy` unless sent with `delivery: "steer"`.
- Run status is `CREATING`, `RUNNING`, or `WAITING_FOR_BACKGROUND_WORK` while active, and `FINISHED`, `ERROR`, `CANCELLED`, or `EXPIRED` once ended.
- v1 webhooks are listed as coming soon; only Project chats (v1) and the legacy v0 API support them (see the webhooks sample).
- Cursor hostnames and ID prefixes (`api.cursor.com`, `bc-`) are kept verbatim from the official docs. This API is distinct from Claude Code on the web, OpenAI Codex cloud tasks, and OpenCode.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-24)
- Source inconsistency: the API examples use `"id": "composer-2"`, while the TypeScript SDK page states that Composer 2 is retired and `composer-2` / `composer-2-fast` requests are rerouted to Composer 2.5; the example value is kept verbatim.

## Related

- [Cloud Agents webhooks (v0)](./cloud-agents-webhooks.md)
- [Self-hosted worker pool](./self-hosted-worker-pool.md)
- [api-endpoints-agents-runs reference](../references/cloud-agents/api-endpoints-agents-runs.md)
