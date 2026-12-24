---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: agents, runs, and streams

Cloud Agents API v1 (public beta) endpoints to create and manage a durable agent plus per-prompt runs: create, list, get, follow-up or steer, list / get / stream / cancel runs, stream an agent, and get usage. Authentication accepts Basic and Bearer; generate a user API key from Grok Dashboard → API Keys (https://grok.com/dashboard/api-keys) or use a service account API key.

## Signature / Usage

A first request from this page (all operations are under Options / Props):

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

## Options / Props

### Create an agent

**POST /v1/agents**

Create a Cloud Agent and immediately enqueue its initial run. The response returns both the durable `agent` and the initial `run`.

Repositories can come from any source control provider Grok Build supports: GitHub (Cloud and Enterprise Server), GitLab (Cloud and Self-Hosted), Bitbucket Cloud, and Azure DevOps. Pass the repository URL as it appears on your provider, including a self-hosted host such as `gitlab.example.com`. See [Cloud Agents setup](https://docs.grok.com/build/agents-window/cloud-agent/setup) for connecting a provider.

#### Request body

`prompt` object (required) — The task prompt for the agent, including optional images.

`prompt.text` string (required) — The instruction text for the agent.

`prompt.images` array (optional) — Image inputs for the prompt. Each entry must include either data (base64-encoded bytes with a required mimeType) or url (an http or https URL that Grok Build fetches). Maximum 5 images, 15 MB each. Supported MIME types: image/png, image/jpeg, image/gif, image/webp.

`model` object (optional) — Model selection. Omit this field to use the configured default. When omitted, Grok Build resolves your user default model, then your team default model, then a system default.

`model.id` string (required if \`model\` provided) — An explicit model ID returned by GET /v1/models (for example, claude-4-sonnet-thinking).

`model.params` array (optional) — Per-model parameters to apply to the run, such as reasoning effort or context window size. Each item has an id and value. Use only parameters supported by the selected model—call GET /v1/models to discover the valid id/params combinations.

`name` string (optional) — Display name for the agent. Maximum 100 characters. When omitted, Grok Build auto-derives a name from the prompt.

`env` object (optional) — Execution environment target. Use a named cloud environment, or route to a pool or machine you host. Mutually exclusive with explicit repos when selecting a named managed environment.

`env.type` string (required if \`env\` provided) — Execution environment type. cloud uses managed VMs; pool and machine route to your own workers.

`env.name` string (optional) — Named managed environment, pool, or machine name. For env.type: "pool", this is the pool name (defaults to default when omitted). An unknown pool name returns 400 instead of queueing forever. A restricted pool returns 403 pool\_access\_denied when the caller isn't on its list, and 400 validation\_error when Grok Build can't confirm the caller's access. Name an any-repo pool to send more than one entry in repos.

`repos` array (optional) — Repository configuration. Mutually exclusive with a named cloud environment. Omit both repos and env to start a no-repo agent. You can also omit repos when env.type is pool to target an any-repo pool. Maximum 500 repositories.

On self-hosted targets, only a named any-repo pool takes more than one repository. `machine`, the `default` pool, and repo-backed pools take one; sending more returns `400 validation_error` with the message "My Machines and repo-bound pools accept one repo in repos. To start an agent with several repos, set env.name to an any-repo pool."

`repos[0].url` string (required) — Repository URL on any connected source control provider (for example, https://github.com/your-org/your-repo or https://gitlab.example.com/your-group/your-repo). Required on every repo entry, including when prUrl is provided.

`repos[0].startingRef` string (optional) — Branch name or full 40-character commit SHA to use as the starting point. Ignored when prUrl is provided.

`repos[0].prUrl` string (optional) — Pull request URL, called a merge request URL on GitLab. When provided, the agent works on that request's repository and branches; startingRef is ignored. url must still be set on the same repos entry.

`workOnCurrentBranch` boolean (optional, default: false) — When false (the default), Grok Build pushes commits to a new auto-generated branch (cursor/...) based on repos\[0].startingRef (or the PR base ref when prUrl is set). When true, Grok Build pushes directly to that starting ref—for a non-PR create, that's the branch you passed in startingRef; for a prUrl create, that's the PR's head branch. The branch the agent pushed shows up in the agent's git.branches\[].

`autoCreatePR` boolean (optional) — Whether Grok Build should open a pull request when the run completes.

`skipReviewerRequest` boolean (optional) — Whether to skip requesting the user as a reviewer when Grok Build opens a PR. Only applies when autoCreatePR is true.

`envVars` object (optional) — Session-scoped environment variables for the cloud agent. Values are encrypted at rest, injected into the agent's shell, and deleted with the agent. Maximum 50 entries. Each name is 1 to 255 characters of ASCII letters, digits, and underscores, doesn't start with a digit, can't start with CURSOR\_, and can't contain CURSOR\_SANDBOX in any letter case. Each value is non-empty and at most 4096 UTF-8 bytes.

On self-hosted targets, `envVars` reach only pool workers that run with `--sync-dashboard-secrets` while a team admin has **Secret sync** on. `machine` targets and other pool workers run without them. See [Environments on Self-Hosted Machines](./self-hosted.md).

**Beta:** `envVars` is rolling out. If it isn't enabled for your account yet, the field is silently ignored on create rather than failing the request—verify the values are present by inspecting the agent shell on a first run before relying on them in production.

`mcpServers` array (optional) — Inline MCP server definitions available to the agent. Maximum 50 servers. Remote servers support headers or OAuth auth; stdio servers run inside the cloud VM and can receive env. Server names must be unique.

`mcpServers[0].name` string (required) — The MCP server name exposed to the agent.

`mcpServers[0].type` string (optional) — Transport type: http, sse, or stdio. Defaults to http for remote servers with url, and stdio for servers with command.

`mcpServers[0].url` string (required for remote MCP) — HTTP or HTTPS URL for a remote MCP server. URLs with username or password are not allowed.

`mcpServers[0].command` string (required for stdio MCP) — Command to start a stdio MCP server inside the cloud agent VM. Use args and env for arguments and runtime secrets.

`customSubagents` array (optional) — Define custom subagents the main agent can delegate to during the run. Maximum 20 subagents. Each entry requires name, description, and prompt, plus an optional model (model ID string, ModelSelection object, or "inherit"). Names must be unique and cannot collide with built-ins (explore, debug, shell, computerUse, etc.).

`mode` string (optional, default: agent) — Initial conversation mode for the agent's first run. plan explores and drafts a plan before coding (Plan mode); agent implements changes directly.

`agentId` string (optional) — Client-supplied agent identifier in the form bc-\<uuid>. Re-POSTing an existing agentId returns 409 agent\_id\_conflict and ignores that request's envVars.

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

Self-hosted GitLab repository:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Add a README with setup instructions"
    },
    "repos": [
      {
        "url": "https://gitlab.example.com/your-group/your-repo",
        "startingRef": "main"
      }
    ]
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

Any-repo pool with several repos:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Update the API client and the web app together"
    },
    "env": {
      "type": "pool",
      "name": "my-pool"
    },
    "repos": [
      {
        "url": "https://github.com/your-org/your-api",
        "startingRef": "main"
      },
      {
        "url": "https://github.com/your-org/your-web-app",
        "startingRef": "main"
      }
    ]
  }'
```

**Response:**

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

### List agents

**GET /v1/agents**

List agents for the authenticated user, newest first.

#### Query parameters

`limit` number (optional) — Number of agents to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

`prUrl` string (optional) — Filter agents by pull request URL, called a merge request URL on GitLab.

`includeArchived` boolean (optional, default: true) — Whether to include archived agents in the response.

> [!NOTE]
>
> List items only include the durable identity fields. Call `GET /v1/agents/{id}` to load the full record (`repos`, `workOnCurrentBranch`, `autoCreatePR`, etc.).

> [!NOTE]
>
> `nextCursor` is **omitted** from the response when there are no more pages—it is not returned as `null`. Treat its absence as "no more results".

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents?limit=20' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "bc-00000000-0000-0000-0000-000000000001",
      "name": "Add README with setup instructions",
      "status": "ACTIVE",
      "env": {
        "type": "cloud"
      },
      "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001",
      "createdAt": "2026-04-13T18:30:00.000Z",
      "updatedAt": "2026-04-13T18:45:00.000Z",
      "latestRunId": "run-00000000-0000-0000-0000-000000000001"
    }
  ],
  "nextCursor": "bc-00000000-0000-0000-0000-000000000002"
}
```

### Get an agent

Retrieve durable metadata for an agent. Execution status lives on runs—fetch `latestRunId` and call [Get A Run](#get-a-run) to read run state.

#### Path parameters

`id` string — Unique identifier for the agent (for example, bc-00000000-0000-0000-0000-000000000001).

#### Response fields

`status` string — Agent lifecycle status. Controllers use it to decide whether a machine must stay up:

- `ACTIVE`: A turn is running, waiting on background work, or about to start. Keep the agent's machine up.
- `IDLE`: The last turn finished and follow-ups are accepted. The agent's machine may be [hibernated or snapshotted](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#hibernation). Runs that ended in a recoverable error also report `IDLE`; run-level error detail stays on [Get A Run](#get-a-run).
- `ARCHIVED`: The agent was archived or expired. Terminal; claims end and workspace state can be deleted.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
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
}
```

### Send a follow-up or steer

Send a follow-up prompt to an existing active agent. Without `delivery`, the prompt starts a new run that uses the agent's current conversation and workspace state.

> [!NOTE]
>
> Only one run can be active per agent. Without `delivery`, calling this while another run is `CREATING`, `RUNNING`, or `WAITING_FOR_BACKGROUND_WORK` returns `409 agent_busy`. To add the prompt to the running agent instead, [steer](#steering) it with `delivery: "steer"`. Otherwise, wait for the existing run to terminate, or cancel it.

This endpoint returns `400 validation_error` when the agent is a subagent that only its parent agent can drive, with the message "Follow-ups and steers to subagents are not supported. Send them to the parent agent." Send the follow-up or steer to the parent agent instead.

For a [Project chat](./api-endpoints-projects.md#project-chats), or one of its workers, in a Project whose owner turned off its **Service Accounts** switch or made it private, this endpoint returns `403 service_accounts_not_allowed` to the chat's own service account and `404 agent_not_found` to every other caller.

On a [restricted pool](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#pool-access), this endpoint returns `403 pool_access_denied` when the caller isn't on its list, and `400 validation_error` when Grok Build can't confirm access.

#### Path parameters

`id` string — Unique identifier for the agent (for example, bc-00000000-0000-0000-0000-000000000001).

#### Request body

`prompt` object (required) — The follow-up prompt, including optional images.

`prompt.text` string (required) — The follow-up instruction text.

`prompt.images` array (optional) — Image inputs for the follow-up. Each entry must include either data (base64-encoded bytes with a required mimeType) or url. Maximum 5 images, 15 MB each. Supported MIME types: image/png, image/jpeg, image/gif, image/webp.

`mcpServers` array (optional) — Inline MCP server definitions for this follow-up run. When provided, these replace any create-time inline MCP servers for this run. Omit to keep the agent's current MCP configuration.

`mode` string (optional) — Conversation mode override for this follow-up run: agent or plan. Omit to keep the conversation's current mode from prior runs.

`delivery` string (optional) — steer sends the prompt into the agent's running turn instead of starting a new run. A steer requires prompt and delivery: "steer" and accepts no other top-level fields, so sending model, mcpServers, envVars, or mode with it returns 400 validation\_error. Omit delivery for an ordinary follow-up. See Steering.

#### Steering

A steer adds a prompt to an agent while it works, instead of being refused with `409 agent_busy`. You can send one whether or not a run is active. The response is `202` with a `delivery` field:

- `steered`: The agent's running turn accepted the prompt. The response includes `runId`, the run that accepted the steer, which was running when the API got it. The prompt reaches that run at its next safe step unless the run ends first, in which case the prompt starts the agent's next run. `runId` is omitted when the agent had no active run.
- `queued`: No running turn could take the prompt, so it becomes the agent's next follow-up. That includes a steer that lands immediately after the agent's run changed. A `queued` response never includes `runId`.

A steer body with any top-level field besides `prompt` and `delivery` returns `400 validation_error` with a message that names the fields, such as `"model" is not allowed with delivery "steer"` or `"model", "mode" are not allowed with delivery "steer"`. A `delivery` other than `steer` also returns `400 validation_error`. Grok Build checks the body first, so these errors happen even when steering isn't available for your account. A steer that Grok Build refuses also returns `400 validation_error`. If steering isn't available for your account, a valid steer returns `403 feature_unavailable`.

A steer that fails with a server or network error may still have reached the agent. Grok Build treats a retry as a new prompt, so retrying can deliver the prompt twice.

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

**Response:**

```json
{
  "run": {
    "id": "run-00000000-0000-0000-0000-000000000002",
    "agentId": "bc-00000000-0000-0000-0000-000000000001",
    "status": "CREATING",
    "createdAt": "2026-04-13T18:50:00.000Z",
    "updatedAt": "2026-04-13T18:50:00.000Z"
  }
}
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

**Response:** `202`

```json
{
  "delivery": "steered",
  "runId": "run-00000000-0000-0000-0000-000000000002"
}
```

If no running turn can take the prompt, the same request returns:

```json
{
  "delivery": "queued"
}
```

### List runs

List runs for an agent, newest first.

#### Path parameters

`id` string — Unique identifier for the agent.

#### Query parameters

`limit` number (optional) — Number of runs to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs?limit=20' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "run-00000000-0000-0000-0000-000000000002",
      "agentId": "bc-00000000-0000-0000-0000-000000000001",
      "status": "RUNNING",
      "createdAt": "2026-04-13T18:50:00.000Z",
      "updatedAt": "2026-04-13T18:51:00.000Z",
      "git": {
        "branches": [
          {
            "repoUrl": "github.com/your-org/your-repo",
            "branch": "cursor/add-readme-a1b2"
          }
        ]
      }
    }
  ]
}
```

### Get a run

Retrieve status, timestamps, and (for terminal runs) the final result, duration, and pushed branches for a specific run.

#### Path parameters

`id` string — Unique identifier for the agent.

`runId` string — Unique identifier for the run (for example, run-00000000-0000-0000-0000-000000000001).

#### Response fields

The base run fields (`id`, `agentId`, `status`, `createdAt`, `updatedAt`) are always present. `status` is `CREATING`, `RUNNING`, or `WAITING_FOR_BACKGROUND_WORK` while the run is active, and `FINISHED`, `ERROR`, `CANCELLED`, or `EXPIRED` once it ends. The following are populated as soon as data is available:

`durationMs` integer (terminal runs) — Wall-clock duration of the run in milliseconds, computed once the run reaches FINISHED, ERROR, CANCELLED, or EXPIRED.

`result` string (terminal runs) — Final assistant reply text for a terminated run. For a Project coordinator, it's the last message the coordinator sent in the run.

`git` object (when a branch has been pushed) — The agent's current pushed branches and pull requests. git.branches\[] contains \{ repoUrl, branch?, prUrl? } entries—one per branch the agent has pushed (stacked agents produce multiple).

**Per-agent state, not per-run.** Every run on the same agent returns the same `git` snapshot. Use the agent's `latestRunId` or the SSE stream to attribute work to a specific run.

`repoUrl` is returned without the scheme (for example, `github.com/your-org/your-repo`)—different from request `repos[].url`, which keeps the `https://` prefix.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "run-00000000-0000-0000-0000-000000000001",
  "agentId": "bc-00000000-0000-0000-0000-000000000001",
  "status": "FINISHED",
  "createdAt": "2026-04-13T18:30:00.000Z",
  "updatedAt": "2026-04-13T18:45:00.000Z",
  "durationMs": 12357,
  "result": "Added README.md with installation instructions and usage examples.",
  "git": {
    "branches": [
      {
        "repoUrl": "github.com/your-org/your-repo",
        "branch": "cursor/add-readme-a1b2",
        "prUrl": "https://github.com/your-org/your-repo/pull/123"
      }
    ]
  }
}
```

### Stream a run

Stream Server-Sent Events (SSE) for one run. The stream is scoped to the requested run and does not replay prior runs.

#### Event types

- `status`: run status update. Payload: `{ runId, status }`.
- `assistant`: assistant text delta. Payload: `{ text }`.
- `thinking`: thinking text delta. Payload: `{ text }`.
- `tool_call`: tool call status update. Payload: `{ callId, name, status, args?, result?, truncated? }`.
- `interaction_update`: optional richer event emitted alongside the simplified events above. Payload matches the `InteractionUpdate` shape consumed by the [TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript), with subtypes like `text-delta`, `tool-call-started` / `tool-call-completed`, `step-started` / `step-completed`, and `turn-ended`. If you only need plain text and tool calls, handle the simplified events and ignore `interaction_update`. If you want the full SDK-shape stream, handle `interaction_update` and ignore the simplified events.
- `heartbeat`: keepalive event. Payload: `{}`.
- `result`: terminal run status. Payload: `{ runId, status, text?, durationMs?, git? }`. `text` is the final assistant reply, `durationMs` is the wall-clock run duration in milliseconds, and `git` mirrors `Run.git` (the agent's current pushed branches, not only this run's).
- `error`: stream error. Payload: `{ code, message }`.
- `done`: stream complete. Payload: `{}`.

A [Project](./api-endpoints-projects.md#projects) coordinator replies with messages instead of plain assistant text. Each message it sends arrives as one `assistant` event with the whole message, and its working notes and `send_message` tool calls are left out. The `result` event's `text` is the last message it sent in the run.

#### Tool call payloads

`tool_call` events use a stable envelope around tool-specific inputs and outputs:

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

`callId` identifies one tool invocation across updates. `name` is the public tool name, such as `read_file`, `run_terminal_cmd`, or `mcp`. `args` and `result` are tool-specific JSON values. If `args` or `result` is too large to include in the stream, Grok Build omits that field and sets the matching `truncated` flag.

#### Resuming a stream

Most events include an `id` line—an opaque string you should not parse (current format looks like `1713033006000-0`, but treat it as opaque). The leading `status` event has no `id`—it is a sticky framing event that is re-sent at the top of every reconnect.

To resume after a disconnect, reconnect with `Last-Event-ID` set to the most recent received event id. The event id must belong to the requested run; otherwise the request returns `400 invalid_last_event_id`. After a successful resume, expect another `status` event before the resumed range begins.

#### Retention

Stream responses include the `X-Cursor-Stream-Retention-Seconds` header. After the retention window elapses, this endpoint may return `410 stream_expired`. Treat that as a signal to read terminal state via [Get A Run](#get-a-run) instead of retrying the stream.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/stream \
  -u YOUR_API_KEY: \
  --header 'Accept: text/event-stream'
```

**Example stream:**

```text
event: status
data: {"runId":"run-00000000-0000-0000-0000-000000000001","status":"RUNNING"}

id: 1713033000000-0
event: assistant
data: {"text":"I'll update the README now."}

id: 1713033005000-0
event: tool_call
data: {"callId":"call-1","name":"read_file","status":"running","args":{"path":"README.md"}}

id: 1713033006000-0
event: tool_call
data: {"callId":"call-1","name":"read_file","status":"completed","args":{"path":"README.md"},"result":{"success":{"content":"# Project","totalLines":1,"fileSize":9,"path":"README.md"}}}

id: 1713033010000-0
event: result
data: {"runId":"run-00000000-0000-0000-0000-000000000001","status":"FINISHED","text":"Added README.md with installation instructions.","durationMs":12357,"git":{"branches":[{"repoUrl":"github.com/your-org/your-repo","branch":"cursor/add-readme-a1b2"}]}}

id: 1713033010000-0
event: done
data: {}
```

### Stream an agent

Stream Server-Sent Events (SSE) for an agent across all of its runs. Unlike [Stream A Run](#stream-a-run), the stream stays open when a run ends. It also carries runs you didn't start, such as the turns a [Project](./api-endpoints-projects.md#projects) coordinator or a [Project chat](./api-endpoints-projects.md#project-chats) takes when its agents report back. It closes when you disconnect or the agent is archived.

Without `Last-Event-ID`, the stream starts where the agent's newest run started, so connecting right after [Send A Follow-Up Or Steer](#send-a-follow-up-or-steer) shows that whole run. An agent with no run inside the retention window streams from the moment you connect.

> [!NOTE]
> Beta
>
> The agent stream is in beta and may change before general availability.

#### Path parameters

`id` string — Unique identifier for the agent.

#### Query parameters

`lastEventId` string (optional) — The same value as the Last-Event-ID header, for clients that can't set headers. The header wins when you send both.

#### Event types

The agent stream sends the same events as [Stream A Run](#stream-a-run), with two differences:

- `status`: status of the agent's current run. Payload: `{ agentId, status }`. A status change, including `FINISHED` at the end of a run, doesn't close the stream.
- There is no `result` event. Read a run's final state with [Get A Run](#get-a-run).

As on [Stream A Run](#stream-a-run), each message a Project coordinator sends arrives as one `assistant` event with the whole message, and its working notes and `send_message` tool calls are left out. A Project chat's replies arrive as `assistant` events too.

#### Resuming a stream

Most events include an `id` line, an opaque string you should not parse. The leading `status` event has no `id`. To resume after a disconnect, reconnect with `Last-Event-ID` set to the most recent received event id. An id this agent's stream didn't send returns `400 invalid_last_event_id`.

Grok Build closes open agent streams when it deploys, with no final event. Reconnect with `Last-Event-ID`, and the stream continues after the last event you received.

#### Ending a stream

- When the agent is archived, the stream sends `status` with `CANCELLED`, then `done`, and closes. Opening a stream for an archived agent returns `409 agent_archived`.
- When the stream fails, it sends `error` and then `done`.

#### Retention

Stream responses include the `X-Cursor-Stream-Retention-Seconds` header. A `Last-Event-ID` older than the retention window returns `410 stream_expired`. Reconnect without `Last-Event-ID` to start from the agent's newest run.

#### Limits

By default, one caller can keep 50 agent streams open at once. Opening another returns `429 too_many_open_streams`. Opening streams allows 60 requests a minute and 600 an hour.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/stream \
  -u YOUR_API_KEY: \
  --header 'Accept: text/event-stream'
```

**Example stream:**

```text
event: status
data: {"agentId":"bc-00000000-0000-0000-0000-000000000001","status":"RUNNING"}

id: 1713033000000-0
event: assistant
data: {"text":"I'll update the README now."}

id: 1713033010000-0
event: status
data: {"agentId":"bc-00000000-0000-0000-0000-000000000001","status":"FINISHED"}

event: heartbeat
data: {}

id: 1713033300000-0
event: status
data: {"agentId":"bc-00000000-0000-0000-0000-000000000001","status":"RUNNING"}

id: 1713033302000-0
event: assistant
data: {"text":"Also adding a section on running the tests."}
```

### Cancel a run

Cancel the active run for an agent. Cancellation is terminal—the run transitions to `CANCELLED` and cannot be resumed. To continue the conversation, create a new run on the same agent.

> [!NOTE]
>
> Cancelling a run that is already in a terminal state, or one that was never active, returns `409 run_not_cancellable`.

#### Path parameters

`id` string — Unique identifier for the agent.

`runId` string — Unique identifier for the run to cancel.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/runs/run-00000000-0000-0000-0000-000000000001/cancel \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "run-00000000-0000-0000-0000-000000000001"
}
```

### Get agent usage

Retrieve token usage for an agent, broken down per run. The response lists usage for each of the agent's runs and totals usage for the agent, including its Task subagents and side chats. Token usage matches the `tokenUsage` reported by the team [usage events](https://docs.grok.com/build/agents-window/account/teams/admin-api#get-usage-events-data) endpoint.

#### Path parameters

`id` string — Unique identifier for the agent (for example, bc-00000000-0000-0000-0000-000000000001).

#### Query parameters

`runId` string (optional) — Scope the response to a single run (for example, run-00000000-0000-0000-0000-000000000001). Omit to return usage for every run on the agent. An unknown runId returns 404 run\_not\_found.

#### Response fields

`totalUsage` object — Token usage for the request. Without runId, it also counts usage from the agent's Task subagents and side chats, and usage not tied to a run, so it can be larger than the sum of runs. With runId, it covers that run, plus the Task subagent, side chat, and other usage not tied to a run from when the run started until the agent's next run started. The first run to start also gets such usage from before it started, and a run that never started gets none. The run's entry in runs includes the same usage. Contains the same fields as each run's usage object.

`runs` array — Per-run usage, one entry per run (or a single entry when runId is set). Each object contains:

- `id` *string* - Run identifier (for example, `run-00000000-0000-0000-0000-000000000001`).
- `usageUuid` *string (optional)* - Internal usage identifier for the run. Omitted when the run has no recorded usage yet.
- `usage` *object* - Token usage for this run:
  - `inputTokens` *number* - Input tokens consumed.
  - `outputTokens` *number* - Output tokens generated.
  - `cacheWriteTokens` *number* - Tokens written to cache.
  - `cacheReadTokens` *number* - Tokens read from cache.
  - `totalTokens` *number* - Sum of the four token counts above.

> [!NOTE]
>
> Runs without any recorded token usage report zeros across all fields. A run that hasn't produced usage yet still appears in `runs` so you can track it over time.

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

**Response:**

```json
{
  "totalUsage": {
    "inputTokens": 12480,
    "outputTokens": 3110,
    "cacheWriteTokens": 18200,
    "cacheReadTokens": 42600,
    "totalTokens": 76390
  },
  "runs": [
    {
      "id": "run-00000000-0000-0000-0000-000000000002",
      "usageUuid": "00000000-0000-0000-0000-000000000002",
      "usage": {
        "inputTokens": 6320,
        "outputTokens": 1450,
        "cacheWriteTokens": 7100,
        "cacheReadTokens": 21300,
        "totalTokens": 36170
      }
    },
    {
      "id": "run-00000000-0000-0000-0000-000000000001",
      "usageUuid": "00000000-0000-0000-0000-000000000001",
      "usage": {
        "inputTokens": 6160,
        "outputTokens": 1660,
        "cacheWriteTokens": 11100,
        "cacheReadTokens": 21300,
        "totalTokens": 40220
      }
    }
  ]
}
```

## Notes

- Source inconsistency: the agent status table describes `ARCHIVED` as "Terminal; claims end and workspace state can be deleted", while the Archive agent endpoint says archived agents "remain readable but cannot accept new runs until unarchived" and offers Unarchive for "reversible \"soft delete\" flows" (see the archive / unarchive endpoints in the artifacts and lifecycle page). Both are reproduced as written; the source does not say whether an agent that expired, or whose workspace state was deleted, can be unarchived, so do not treat `ARCHIVED` as permanent without checking Unarchive.
- This is the Grok Build Cloud Agents API, distinct from the Claude Agent SDK / Managed Agents (skills `anthropic-agent-sdk`, `anthropic-managed-agents`) and OpenAI Codex cloud tasks (`openai-codex`). The `mcpServers` field defines MCP servers for Grok Build agents only. Source text keeps `cursor.com` / `api.cursor.com` hosts verbatim.
- List items include only identity fields; `nextCursor` is omitted (not `null`) when there are no more pages. `Get an agent` metadata: execution status lives on runs (`latestRunId`). `IDLE` agents' machines may be hibernated or snapshotted; the status table calls `ARCHIVED` terminal, but archived agents can be unarchived (see the Source inconsistency note above).
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-24)

## Related

- [api-endpoints-artifacts-lifecycle.md](./api-endpoints-artifacts-lifecycle.md)
- [api-endpoints-projects.md](./api-endpoints-projects.md)
- [api-endpoints-environments.md](./api-endpoints-environments.md)
- [api-endpoints-workers-pools.md](./api-endpoints-workers-pools.md)
- [api-webhooks.md](./api-webhooks.md)
- [api-v0.md](./api-v0.md)
