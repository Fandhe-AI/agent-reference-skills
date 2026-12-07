---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: agents, runs, and streams

Cloud Agents API v1 (public beta) endpoints to create and manage a durable agent plus per-prompt runs: create, list, get, follow-up or steer, list / get / stream / cancel runs, stream an agent, and get usage. Authentication accepts Basic and Bearer; generate a user API key from Grok Dashboard → API Keys (https://grok.com/dashboard/api-keys) or use a service account API key.

## Signature / Usage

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

Worker pool (including any-repo):

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Clone the payments service and add a health check"
    },
    "env": {
      "type": "pool",
      "name": "sandbox"
    }
  }'
```

Create response:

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

List, get, and usage:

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

Follow-up, steer, runs:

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

```json
{
  "delivery": "steered",
  "runId": "run-00000000-0000-0000-0000-000000000002"
}
```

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

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/cancel \
  -u YOUR_API_KEY:
```

Stream a run and an agent (SSE):

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/stream \
  -u YOUR_API_KEY: \
  --header 'Accept: text/event-stream'
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/stream \
  -u YOUR_API_KEY: \
  --header 'Accept: text/event-stream'
```

Tool call envelope:

```typescript
type JsonValue =
  | string
  | number
  | boolean
  | null
  | JsonValue[]
  | { [key: string]: JsonValue };

interface ToolCallEventData {
  callId: string;
  name: string;
  status: "running" | "completed";
  args?: JsonValue;
  result?: JsonValue;
  truncated?: {
    args?: true;
    result?: true;
  };
}
```

## Options / Props

Endpoints:

| Method and path | Purpose |
| :-- | :-- |
| `POST /v1/agents` | Create an agent and enqueue its initial run |
| `GET /v1/agents` | List agents, newest first |
| `GET /v1/agents/{id}` | Get an agent |
| `POST /v1/agents/{id}/runs` | Send a follow-up or steer |
| `GET /v1/agents/{id}/runs` | List runs |
| `GET /v1/agents/{id}/runs/{runId}` | Get a run |
| `GET /v1/agents/{id}/runs/{runId}/stream` | Stream a run (SSE) |
| `GET /v1/agents/{id}/stream` | Stream an agent across all runs (SSE, beta) |
| `POST /v1/agents/{id}/runs/{runId}/cancel` | Cancel a run |
| `GET /v1/agents/{id}/usage` | Get agent usage |

Create request body fields:

| Field | Type | Description |
| :-- | :-- | :-- |
| `prompt` | object (required) | The task prompt, including optional images. |
| `prompt.text` | string (required) | The instruction text for the agent. |
| `prompt.images` | array (optional) | Each entry must include either data (base64-encoded bytes with a required mimeType) or url (an http or https URL). Maximum 5 images, 15 MB each. Supported MIME types: image/png, image/jpeg, image/gif, image/webp. |
| `model` | object (optional) | Omit to use the configured default (user default model, then team default model, then a system default). |
| `model.id` | string (required if `model` provided) | An explicit model ID returned by GET /v1/models. |
| `model.params` | array (optional) | Per-model parameters (each item has an id and value). Call GET /v1/models to discover valid combinations. |
| `name` | string (optional) | Display name. Maximum 100 characters. |
| `env` | object (optional) | Execution environment target; mutually exclusive with explicit repos when selecting a named managed environment. |
| `env.type` | string (required if `env` provided) | `cloud` uses managed VMs; `pool` and `machine` route to your own workers. |
| `env.name` | string (optional) | Named managed environment, pool, or machine name. For `pool` defaults to `default`; an unknown pool name returns 400. |
| `repos` | array (optional) | Repository configuration; mutually exclusive with a named cloud environment. Omit both repos and env for a no-repo agent. Maximum 500 repositories. |
| `repos[0].url` | string (required) | Repository URL on any connected source control provider. |
| `repos[0].startingRef` | string (optional) | Branch name or full 40-character commit SHA. Ignored when prUrl is provided. |
| `repos[0].prUrl` | string (optional) | Pull request URL (merge request URL on GitLab). `url` must still be set. |
| `workOnCurrentBranch` | boolean (optional, default false) | When false, commits go to a new auto-generated branch (`cursor/...`); when true, pushed directly to the starting ref. |
| `autoCreatePR` | boolean (optional) | Whether to open a pull request when the run completes. |
| `skipReviewerRequest` | boolean (optional) | Skip requesting the user as a reviewer; only applies when autoCreatePR is true. |
| `envVars` | object (optional) | Session-scoped environment variables, encrypted at rest and deleted with the agent. Maximum 50 entries; names 1 to 255 ASCII letters, digits, underscores, not starting with a digit or `CURSOR_`, no `CURSOR_SANDBOX` in any case; values non-empty, at most 4096 UTF-8 bytes. Cannot be combined with a client-supplied agentId. |
| `mcpServers` | array (optional) | Inline MCP server definitions. Maximum 50; names unique; `name`, `type` (http, sse, stdio), `url` (remote), `command` (stdio). |
| `customSubagents` | array (optional) | Maximum 20; each requires name, description, and prompt, plus optional model. Names unique and can't collide with built-ins (explore, debug, shell, computerUse, etc.). |
| `mode` | string (optional, default `agent`) | Initial conversation mode: `plan` or `agent`. |
| `agentId` | string (optional) | Client-supplied identifier `bc-<uuid>`; re-POSTing returns 409 `agent_id_conflict`. |

List agents query parameters:

| Name | Type | Description |
| :-- | :-- | :-- |
| `limit` | number (optional) | Number of agents to return. Default: 20, Max: 100. |
| `cursor` | string (optional) | Pagination cursor from nextCursor on the previous response. |
| `prUrl` | string (optional) | Filter agents by pull request URL, called a merge request URL on GitLab. |
| `includeArchived` | boolean (optional, default: true) | Whether to include archived agents in the response. |

List runs query parameters:

| Name | Type | Description |
| :-- | :-- | :-- |
| `limit` | number (optional) | Number of runs to return. Default: 20, Max: 100. |
| `cursor` | string (optional) | Pagination cursor from nextCursor on the previous response. |

Get agent usage query parameters:

| Name | Type | Description |
| :-- | :-- | :-- |
| `runId` | string (optional) | Scope the response to a single run. Omit to return usage for every run on the agent. An unknown runId returns 404 `run_not_found`. |

Follow-up request body fields:

| Field | Type | Description |
| :-- | :-- | :-- |
| `prompt` | object (required) | The follow-up prompt, including optional images. |
| `mcpServers` | array (optional) | Inline MCP server definitions for this follow-up run. When provided, these replace any create-time inline MCP servers for this run. Omit to keep the agent's current MCP configuration. |
| `mode` | string (optional) | Conversation mode override for this follow-up run: agent or plan. Omit to keep the conversation's current mode from prior runs. |
| `delivery` | string (optional) | `steer` sends the prompt into the agent's running turn instead of starting a new run. Omit delivery for an ordinary follow-up. |

Run statuses:

| Value | Description |
| :-- | :-- |
| `CREATING` | Run is active. |
| `RUNNING` | Run is active. |
| `WAITING_FOR_BACKGROUND_WORK` | Run is active. |
| `FINISHED` | Run has ended (terminal). |
| `ERROR` | Run has ended (terminal). |
| `CANCELLED` | Run has ended (terminal). |
| `EXPIRED` | Run has ended (terminal). |

Agent statuses:

| Value | Description |
| :-- | :-- |
| `ACTIVE` | A turn is running, waiting on background work, or about to start. Keep the agent's machine up. |
| `IDLE` | The last turn finished and follow-ups are accepted. The agent's machine may be hibernated or snapshotted. Runs that ended in a recoverable error also report `IDLE`. |
| `ARCHIVED` | The agent was archived or expired. Terminal; claims end and workspace state can be deleted. |

SSE event types:

| Event | Payload | Description |
| :-- | :-- | :-- |
| `status` | `{ runId, status }` (`{ agentId, status }` on the agent stream) | Run status update. |
| `assistant` | `{ text }` | Assistant text delta. |
| `thinking` | `{ text }` | Thinking text delta. |
| `tool_call` | `{ callId, name, status, args?, result?, truncated? }` | Tool call status update. |
| `interaction_update` | `InteractionUpdate` shape | Optional richer event emitted alongside the simplified events, with subtypes like `text-delta`, `tool-call-started` / `tool-call-completed`, `step-started` / `step-completed`, and `turn-ended`. |
| `heartbeat` | `{}` | Keepalive event. |
| `result` | `{ runId, status, text?, durationMs?, git? }` | Terminal run status (run stream only; the agent stream has no `result` event). |
| `error` | `{ code, message }` | Stream error. |
| `done` | `{}` | Stream complete. |

## Notes

- Source inconsistency: the agent status table describes `ARCHIVED` as "Terminal; claims end and workspace state can be deleted", while the Archive agent endpoint says archived agents "remain readable but cannot accept new runs until unarchived" and offers Unarchive for "reversible \"soft delete\" flows" (see the archive / unarchive endpoints in the artifacts and lifecycle page). Both are reproduced as written; the source does not say whether an agent that expired, or whose workspace state was deleted, can be unarchived, so do not treat `ARCHIVED` as permanent without checking Unarchive.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- This is the Grok Build Cloud Agents API, distinct from the Claude Agent SDK / Managed Agents (skills `anthropic-agent-sdk`, `anthropic-managed-agents`) and OpenAI Codex cloud tasks (`openai-codex`). The `mcpServers` field defines MCP servers for Grok Build agents only. Source text keeps `cursor.com` / `api.cursor.com` hosts verbatim.
- On self-hosted targets only a named any-repo pool takes more than one repository; `machine`, the `default` pool, and repo-backed pools take one (more returns `400 validation_error`). `envVars` reach only pool workers that run with `--sync-dashboard-secrets` while a team admin has **Secret sync** on. `envVars` is rolling out; if not enabled for your account the field is silently ignored on create. The 15 MB image limit applies to API image inputs only. The legacy v0 API supports webhooks (see [api-webhooks.md](https://docs.grok.com/build/agents-window/cloud-agent/api/webhooks), [api-v0.md](https://docs.grok.com/build/agents-window/cloud-agent/api/v0)); v1 webhooks are coming soon.
- Only one run can be active per agent: a follow-up without `delivery` while another run is `CREATING`, `RUNNING`, or `WAITING_FOR_BACKGROUND_WORK` returns `409 agent_busy`. A steer (`delivery: "steer"`, HTTP `202`) accepts only `prompt` and `delivery` (other fields return `400 validation_error`); the response `delivery` is `steered` (with `runId` of the accepting run) or `queued` (no `runId`; becomes the next follow-up). A steer with a server or network error may still have reached the agent; retrying can deliver it twice. If steering isn't available for the account a valid steer returns `403 feature_unavailable`. Follow-ups and steers to subagents return `400 validation_error`; send them to the parent agent.
- List items include only identity fields; `nextCursor` is omitted (not `null`) when there are no more pages. `Get an agent` metadata: execution status lives on runs (`latestRunId`). `IDLE` agents' machines may be hibernated or snapshotted; the status table calls `ARCHIVED` terminal, but archived agents can be unarchived (see the Source inconsistency note above).
- Get a run: `durationMs` and `result` for terminal runs; `git.branches[]` (`repoUrl` without scheme, `branch`, `prUrl`) is per-agent state, identical across the agent's runs.
- Streams: most events carry an opaque `id`; the leading `status` event has none and is re-sent on reconnect. Resume with `Last-Event-ID` (an id not belonging to the run or agent returns `400 invalid_last_event_id`). The agent stream accepts `lastEventId` as a query parameter (the header wins); it stays open across runs, carries runs you didn't start (such as Project coordinator turns), and ends when the agent is archived (`status` `CANCELLED`, then `done`; opening a stream for an archived agent returns `409 agent_archived`). Responses include `X-Cursor-Stream-Retention-Seconds`; afterwards `410 stream_expired` means read state via Get A Run. One caller can keep 50 agent streams open (`429 too_many_open_streams`); opening streams allows 60 requests a minute and 600 an hour. Open agent streams are closed on deploy with no final event; reconnect with `Last-Event-ID`.
- Cancel is terminal; cancelling a terminal or never-active run returns `409 run_not_cancellable`. Usage totals include Task subagents and side chats, so `totalUsage` can exceed the sum of runs; token fields: `inputTokens`, `outputTokens`, `cacheWriteTokens`, `cacheReadTokens`, `totalTokens`.
- Artifact and lifecycle endpoints are in [api-endpoints-artifacts-lifecycle.md](./api-endpoints-artifacts-lifecycle.md).

## Related

- [api-endpoints-artifacts-lifecycle.md](./api-endpoints-artifacts-lifecycle.md)
- api-endpoints-projects.md (https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints; added to this skill in a later split PR)
- api-endpoints-environments.md (https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints; added to this skill in a later split PR)
- api-endpoints-workers-pools.md (https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints; added to this skill in a later split PR)
- api-webhooks.md (https://docs.grok.com/build/agents-window/cloud-agent/api/webhooks; added to this skill in a later split PR)
- api-v0.md (https://docs.grok.com/build/agents-window/cloud-agent/api/v0; added to this skill in a later split PR)
