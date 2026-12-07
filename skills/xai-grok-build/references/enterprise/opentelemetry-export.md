---
source: https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export
---

# OpenTelemetry export

OpenTelemetry Export streams Grok Build usage data for your team to a collector you run. Grok Build sends metrics (tokens, tool calls, best-effort cost) and logs (API requests, errors, corrections, skills, hooks, plugins, cloud agent lifecycle events, and recorded Grok Bot actions) to one team-managed destination, and teams can opt in to conversation content and tool I/O. The export runs server-side. Available on the Enterprise plan; configure in **Team Settings > OpenTelemetry Export**.

## Signature / Usage

Minimal OpenTelemetry collector (Grok Build pushes over OTLP/HTTP binary protobuf; gRPC and JSON are not supported):

```yaml
receivers:
  otlp:
    protocols:
      http:
        endpoint: 0.0.0.0:4318

processors:
  batch:

exporters:
  # Swap for your sink (datadog, clickhouse, logging, etc.)
  logging:
    verbosity: basic

service:
  pipelines:
    metrics:
      receivers: [otlp]
      processors: [batch]
      exporters: [logging]
    logs:
      receivers: [otlp]
      processors: [batch]
      exporters: [logging]
```

Datadog Agent OTLP ingest:

```yaml
logs_enabled: true

otlp_config:
  receiver:
    protocols:
      http:
        endpoint: 0.0.0.0:4318
  logs:
    enabled: true
```

Enable (in **Team Settings > OpenTelemetry Export**): (1) **Create destination** with the base URL (no `/v1/...`; Grok Build appends `/v1/metrics` and `/v1/logs`) and auth headers; (2) **Test connection**; (3) **Enable** (exporting starts within about a minute).

## Options / Props

### Prerequisites

- An HTTPS endpoint that accepts OTLP/HTTP protobuf on `/v1/metrics` and `/v1/logs` (Datadog Agent OTLP ingest, the OpenTelemetry Collector, and ClickHouse/ClickStack work).
- A bearer token or API key Grok Build can send as a request header.
- The endpoint must be reachable from the public internet from the source IPs below.

### Source IPs (all `/32`)

`3.218.161.44`, `3.231.18.206`, `35.174.159.35`, `184.73.225.134`, `3.209.66.12`, `52.44.113.131`, `100.63.97.141`, `100.63.144.57`, `18.210.232.136`, `3.208.51.163`, `3.224.130.48`, `3.234.118.132`, `34.197.19.148`, `34.198.251.120`, `34.199.187.247`, `35.170.160.152`, `44.215.226.85`, `52.202.172.69`, `54.81.109.217`, `54.204.61.44`, `54.236.99.119`, `67.202.63.191`, `184.193.125.229`, `184.193.223.40`, `184.194.140.210`, `184.194.175.144`, `184.194.208.56`. Grok Build gives advance notice before these IPs change. Protect your endpoint with TLS and auth first, then add an IP allowlist if policy requires.

### Telemetry families (admin toggles; all default on except `conversation_content`)

| Family | Contents |
| --- | --- |
| `model_usage` | token and cost metrics; api.request / api.error / api.correction |
| `tool_calls` | tool.calls metric |
| `skills_hooks_plugins` | skill / hook / plugin logs, including a Bot's skill activations |
| `cloud_agents` | cloud_agent.* logs |
| `grok_bot_agent_actions` | grok_bot.* action logs; requires Action Recording (Enterprise) |
| `conversation_content` | conversation.* message and tool I/O logs; off by default |

### Exported metrics and logs (scope `cursor.telemetry` `0.1.0`)

Metrics (delta temporality): `cursor.token.usage` (by `cursor.token.type`: `input` / `output` / `cache_read` / `cache_creation`), `cursor.tool.calls` (builtin and MCP, `cursor.tool.kind`), `cursor.cost.usage` (best-effort USD estimate, not an invoice).

Logs: `cursor.api.request`, `cursor.api.error`, `cursor.api.correction` (billing finalization; join on `cursor.usage_event.id`), `cursor.skill.activated`, `cursor.hook.execution_complete`, `cursor.plugin.installed`, `cursor.cloud_agent.setup` (`started` / `completed` / `failed`), `cursor.cloud_agent.commit`, `cursor.cloud_agent.artifact`, `cursor.cloud_agent.pull_request` (`opened` / `merged` / `closed` / `creation_failed`), `cursor.cloud_agent.mcp_auth_error`, `cursor.cloud_agent.review_followup`, `cursor.cloud_agent.project_invite` (`sent` / `accepted`), `cursor.grok_bot.tool_result`, `cursor.grok_bot.tool_decision`, `cursor.grok_bot.mcp_tool_call`, `cursor.grok_bot.shell_command`, `cursor.grok_bot.browser_navigation`, `cursor.grok_bot.browser_download`, `cursor.grok_bot.computer_use_session`, `cursor.grok_bot.file_transfer`, `cursor.grok_bot.message_delivery`, `cursor.grok_bot.routine_run`, `cursor.grok_bot.guardrail`, `cursor.grok_bot.delegation`, and opt-in `cursor.conversation.user_message`, `cursor.conversation.assistant_message`, `cursor.conversation.tool_io`.

### `cursor.surface` values for conversation content

| Where the agent ran | `cursor.surface` |
| --- | --- |
| IDE and Glass | `desktop` |
| CLI, including headless runs, and the Origin CLI | `cli` |
| SDK | `sdk` |
| Cloud Agent | `cloud_agent` |

Grok Bot conversations arrive as `cursor.surface=grok_bot`.

### Grok Bot grouping

| Goal | Group by |
| --- | --- |
| One Bot | `cursor.conversation.id` |
| One turn | `cursor.grok_bot.turn.id` |
| One tool call | `cursor.grok_bot.tool_call.id` |
| One approval | `cursor.grok_bot.decision.id` |
| One user | Resource attribute `cursor.user.account_id` |

## Notes

- Conversation content: off by default. Turn on **Allow conversation content export** at the team level, then **Conversation content** on the destination (sets **Prompts** and **Responses** on, **Tool I/O** off; turning it off clears all three). Turning a toggle back on does not backfill. Teams on Privacy Mode (Legacy) can't turn on content export. Messages are scrubbed and each body capped at 32 KiB (`cursor.conversation.content_truncated` is true for a prefix). Local agent turns (IDE, Glass, CLI, Origin CLI, SDK) use the same opt-in; turns from a member on Privacy Mode (Legacy) never export. Local delivery is best effort (some turns can drop; failed turns export partially; retries can repeat a prompt under a new message id). Not exported from local agents: `Task` subagents, Tab and inline edit, turns that run entirely in the client.
- MCP tool I/O (`cursor.conversation.tool_io`, behind the **Tool I/O** toggle): arguments and results of Grok Bot MCP calls and of every finished MCP and builtin call by Cloud Agents and local agents; each side capped at 8 KiB (check `cursor.conversation.content_truncated` before parsing). Records join on `cursor.grok_bot.tool_call.id` / `cursor.tool_call.id`. Secrets are redacted best effort by a pattern-based scrubber (`[REDACTED: ...]` markers, credential-named JSON keys); your team owns the residual risk. Cloud Agent `Task` subagents export under their own `bc-...` conversation id (join through `success.agentId` in the parent's `Task` result); subagent prompts aren't exported.
- Grok Bot events (`cursor.grok_bot.*`, and `cursor.skill.activated` for Bot skill reads) flow only after a team admin turns on Action Recording on the dashboard Grok Bot page (off by default; Privacy Mode (Legacy) forces it off). They are metadata, never content: shell command text is scrubbed and capped at 8 KiB; browser and download URLs are stripped of query strings, fragments, and credentials.
- Delivery: metrics are at-most-once; logs are at-least-once (dedupe on `cursor.event.id`). No backfill. Editing the endpoint or credentials keeps the destination; disabling or deleting drops in-flight data. Headers are stored encrypted; credential edits take effect in about 30 seconds. Sum metric deltas per series; a strict delta-to-cumulative processor may drop end-time-inverted points.
- Limitations: cost is a best-effort estimate (for BYOK only the Grok Build Token Rate); no trace context (`trace_id` / `span_id`) and no traces; metric datapoints carry no correlation ids (use log attributes); new families default on unless `auto_enable_new_families` is off.
- Joining: `cursor.conversation.id` is the session key (composer chat UUID in IDE and CLI, `bc-...` agent id for cloud agents, the Bot's identifier for Grok Bot); `cursor.usage_event.id` is the request-grain key on api logs; `cursor.event.id` is dedupe only. Join `cursor.user.account_id` to `id` in `GET /teams/members` to name a person. Cloud Project runs carry `cursor.project.id`. Within a Grok Bot turn, order by `cursor.grok_bot.event.sequence`; subagents use `cursor.grok_bot.root_turn.id`. Billing correction: join `cursor.api.correction` to `api.request` / `api.error` on `cursor.usage_event.id` and treat the group as not billed.
- A Datadog Agent needs OTLP HTTP ingest and logs enabled (env equivalents: `DD_OTLP_CONFIG_RECEIVER_PROTOCOLS_HTTP_ENDPOINT=0.0.0.0:4318`, `DD_LOGS_ENABLED=true`, `DD_OTLP_CONFIG_LOGS_ENABLED=true`). For Databricks or ClickHouse sinks run a collector with an OTLP HTTP receiver and the vendor exporter, summing metric deltas and deduping logs on `cursor.event.id`. Terminate TLS in front of the collector and enter `https://otel.example.com`, not `https://otel.example.com:4318/v1`.
- Grok Build adds new metrics and events as coverage expands and gives explicit notice before it renames or removes anything. Every metric, log event, and attribute is on the wire reference page.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export (retrieved 2026-12-07)
- Security note: the `0.0.0.0:4318` OTLP receiver in the examples accepts unauthenticated plaintext HTTP on every interface; use it only on a private network or behind a TLS-terminating, authenticated proxy, since Grok Build requires an HTTPS endpoint.

## Related

- [OpenTelemetry export: wire reference](./opentelemetry-export-wire.md)
- [Compliance and monitoring](./compliance-and-monitoring.md)
- [Security and privacy hardening](./security-hardening.md)
