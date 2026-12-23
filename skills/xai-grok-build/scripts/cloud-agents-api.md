---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API (curl)

Launch and manage Cloud Agents with the v1 REST API (public beta) using `curl` and an API key.

## Signature / Usage

Generate a user API key from Grok Dashboard (API Keys), or use a service account API key. Replace `YOUR_API_KEY` with your key; never commit a real key.

### Create an agent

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

### List and get agents

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents?limit=20' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

### Send a follow-up prompt

`mcpServers` on a follow-up replaces the create-time inline MCP servers for that run; omit it to keep the current MCP configuration.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Also add troubleshooting steps"
    },
    "mcpServers": [
      {
        "name": "docs",
        "type": "http",
        "url": "https://example.com/mcp"
      }
    ]
  }'
```

Steer a running agent:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Also cover the error path"
    },
    "delivery": "steer"
  }'
```

### List and get runs

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs?limit=20' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

### Stream a run

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/stream \
  -u YOUR_API_KEY: \
  --header 'Accept: text/event-stream'
```

### Cancel a run

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/cancel \
  -u YOUR_API_KEY:
```

### Read usage

```bash
# All runs on the agent
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/usage \
  -u YOUR_API_KEY:

# A single run
curl --request GET \
  --url 'https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/usage?runId=run-00000000-0000-0000-0000-000000000001' \
  -u YOUR_API_KEY:
```

### List and download artifacts

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts/download?path=artifacts/screenshot.png' \
  -u YOUR_API_KEY:
```

### Archive an agent

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/archive \
  -u YOUR_API_KEY:
```

### Delete an agent

> **Warning**: `DELETE` permanently deletes the agent and can't be undone. Use archive for reversible removal. Confirm the agent ID before running it.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

### Authenticate with a service account key (Bearer)

Adapted (not in the official docs): the request uses the Cloud Agents API v1 contract (`POST /v1/agents` with `prompt.text` and `repos[].url`) instead of the source's `POST /agents` with a `repo` string and a string `prompt`, which matches neither v1 nor v0.

```bash
curl -X POST https://api.cursor.com/v1/agents \
  -H "Authorization: Bearer YOUR_SERVICE_ACCOUNT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": {
      "text": "Implement the feature described in issue #123"
    },
    "repos": [
      {
        "url": "https://github.com/owner/repo"
      }
    ]
  }'
```

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/account/enterprise/service-accounts (retrieved 2026-12-07)
- The Cloud Agents API v1 is in public beta and may change before general availability. It accepts both Basic and Bearer authentication.
- Adapted from the official docs: the service accounts page posts `{"repo": "owner/repo", "prompt": "..."}` to `https://api.cursor.com/agents`; the Cloud Agents API v1 reference (https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints) defines `POST /v1/agents` with `prompt.text` (object) and `repos[].url` (required repository URL), and v0 uses `/v0/agents` with object `prompt` and `source`. The example keeps the service-account Bearer header and the prompt text and uses the v1 body.
- A steer body with any top-level field besides `prompt` and `delivery` returns `400 validation_error`. A steer that fails with a server or network error may still have reached the agent, so retrying can deliver the prompt twice.
- Grok Build Cloud Agents are separate from Claude Code on the web, OpenAI Codex cloud and OpenCode (see the anthropic-claude-code-surfaces, openai-codex and opencode-usage skills).
- Source inconsistency: the API examples use `"id": "composer-2"`, while the TypeScript SDK page states that Composer 2 is retired and `composer-2` / `composer-2-fast` requests are rerouted to Composer 2.5; the example value is kept verbatim.

## Related

- [Agents and runs endpoints](../references/cloud-agents/api-endpoints-agents-runs.md)
- [Artifacts and lifecycle endpoints](../references/cloud-agents/api-endpoints-artifacts-lifecycle.md)
- [Service accounts](../references/account/service-accounts.md)
- [Cloud Agents API v0](../references/cloud-agents/api-v0.md)
