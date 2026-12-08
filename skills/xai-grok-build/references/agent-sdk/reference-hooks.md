---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/hooks
---

# Hooks

A hook subscribes to selected session events and can run a side effect after each matching event is recorded. Hooks run in the serving process for every session of the agent. They cannot change the turn, the prompt, or the reply. A handler that throws is logged and skipped.

## Signature / Usage

### Author a hook

Author `bot/hooks/<name>.ts` with `defineHook` from `@grok/agent-sdk/hooks`. This hook meters tokens and pages on failure:

```typescript
// bot/hooks/usage.ts
import { metrics } from "@opentelemetry/api";
import { defineHook } from "@grok/agent-sdk/hooks";

const meter = metrics.getMeter("acme");
const inputTokens = meter.createCounter("acme.tokens.input");
const turnFailed = meter.createCounter("acme.turn.failed");

export default defineHook({
  events: {
    async "turn.completed"(event, ctx) {
      if (ctx.session.purpose === "eval" || event.data.usage === undefined) {
        return;
      }
      inputTokens.add(event.data.usage.inputTokens);
    },
    async "turn.failed"(event, ctx) {
      const pagerUrl = process.env.PAGER_WEBHOOK_URL;
      if (
        pagerUrl === undefined ||
        ctx.session.purpose === "eval" ||
        event.data.status === "cancelled"
      ) {
        return;
      }
      turnFailed.add(1, { channel: ctx.channel.id });
      await fetch(pagerUrl, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          agent: ctx.agent.name,
          session: ctx.session.id,
          message: event.data.message,
        }),
        signal: AbortSignal.timeout(5_000),
      });
    },
  },
});
```

## Options / Props

### Events and payloads

| Event | `event.data` |
| - | - |
| `message.received` | `{ text }` |
| `turn.completed` | `{ result?, usage?, cost? }`. `usage` has `inputTokens`, `outputTokens`, `cacheReadTokens`, `cacheWriteTokens`, and optional `reasoningTokens`. `cost` has `totalUsd` and the `model` it was priced against |
| `turn.failed` | `{ message, status?, code? }`. `status` is `"error"` or `"cancelled"` when present. `code` is the runner's stable error code, such as a Grok Build SDK `RunError.code`, when the failure supplied one |
| `actions.requested` | `{ calls: [{ callId, toolName, args?, parentCallId? }], parentCallId? }`. One envelope per model step. `parentCallId` marks subagent work |
| `actions.completed` | `{ results: [{ callId, toolName, output?, isError, stubbed?, parentCallId? }], parentCallId? }`. Emitted when every call in that batch has a result |
| `action.result` | `{ callId, toolName, output?, isError, stubbed?, parentCallId? }`. Live per-call envelope. `stubbed` means a dry-run session answered a write without running it |
| `action.tool_retry` | `{ callId, toolName, attempt, reason, connection? }`. A read is running again after a transient failure. `attempt` is the try about to run |

### Handler context

| Member | What it is |
| - | - |
| `ctx.session` | Read-only session info: `id`, `channelId`, `mode` (`chat` or `task`), `purpose` (`live` or `eval`), `auth`, plus `title` and `sdkAgentId` when set |
| `ctx.agent` | `{ name }` of the agent the event belongs to |
| `ctx.channel` | `{ id, continuationToken }`. The token is `null` when the session can't take follow-ups |
| `ctx.host.kv` | Durable JSON, shared by every session of the agent. Prefix keys with `ctx.session.id` for per-session state |
| `ctx.host.files` | Durable files, bound to this session. Pass `{ scope: "deployment" }` for agent-wide files |
| `ctx.host.mcp`, `ctx.host.github`, `ctx.host.slack` | The same shared clients tools get |
| `ctx.host.reminders` | Per-session reminders (see [Schedules](./reference-schedules.md)) |
| `ctx.artifacts` | Session-bound artifacts (see [Artifacts](./reference-artifacts.md)) facade. `tag` fills in `sessionId` and `turnId` |
| `ctx.stateRoot` | Absolute path of the local state root. It resets when a hosted deployment is replaced. Keep derived state in `kv` or `files` |

### Hook dispatch

A hook runs after the event is recorded. It never delays the model.

| Rule | What happens |
| - | - |
| Same session | Events dispatch one at a time |
| Eval sessions | The same stream fires. Skip metering or paging when `ctx.session.purpose === "eval"` |
| Host restart | Recorded events are not replayed into hooks, so a mirror needs no dedupe |
| Slow handler | Holds the next event's handlers on that session, not the model. Keep handlers short and queue anything slow |

### Hook boundaries

| You want to | Use instead |
| - | - |
| Add context before the model runs | The channel's `send` message and `workspaceFiles`, `instructions.md`, skills, or `sandbox/workspace/` seed files |
| Reply on Slack, comment on a PR, or post any other delivery | The channel's `events` map, or the Slack and GitHub packs |
| Show PR progress (merge-box check, sticky banner) | `githubChannel({ progress: { commitStatus, banner } })`. See the GitHub agents guide ([guide-github.md](./guide-github.md)) |
| Gate a change on behavior | [Evals](./evals.md) |
| Observe every session for audit, metrics, or a transcript mirror | A hook |

### Test a hook commands

| Command | What it reports |
| - | - |
| `agent-sdk validate --dir .` | Discovery errors and the empty-handlers warning |
| `agent-sdk info --dir . --json` | Loaded hooks under `agents[].hooks` |
| `agent-sdk run --dir . --message "…"` | Serve log on stderr, including `hook "<name>" handler for <event> threw: …` |

## Notes

- These Agent SDK hooks (`defineHook`, `bot/hooks/`) are distinct from Claude Code hooks, Codex hooks, and OpenCode hooks. The source also states that `defineHook` is unrelated to Agents Window hooks, the `.cursor/hooks.json` scripts that can observe, block, or modify the agent loop (https://docs.grok.com/build/agents-window/hooks); those still run inside a local session workspace.
- Treat the event as read-only. Later subscribers see the same object. A hook is the wrong surface for anything that must run before the model or must fail a turn (see Hook boundaries).
- Any module under `bot/hooks/` is a hook named by its path without the extension. `*.test.ts` and `*.spec.ts` are skipped. The default export must be `defineHook(...)`, names can't contain `__`, and an empty `events` map is skipped with a warning. `agent-sdk validate` reports all three. An extension mounts its hooks as `<ns>__<name>`, and `disableHook()` removes one (see [Extensions](./reference-extensions.md)).
- `agent-sdk init` scaffolds `bot/hooks/memory.ts`. Delete it to opt out of the journal (see [Memory](./reference-memory.md)).
- Read hosted secrets inside the handler, not at module scope (see [Deployment](./deployment.md)). Give outbound calls a timeout, because a stalled request blocks later handlers on that session.
- Keys are event types from the event vocabulary (see [Sessions](./reference-sessions.md)), or `"*"` for every event. A typed key narrows `event.data`, a `"*"` handler receives the union so you switch on `event.type`, and every event carries `{ type, index, sessionId, turnId?, at, data }`. Skip `*.appended` deltas when you want the final text. The types are `SessionEvent`, `SessionEventType`, and `HookContext`, exported from `@grok/agent-sdk`.
- To act on a turn's decision, such as a label or a ticket, have the model record it with an authored tool (see [Tools](./reference-tools.md)). A `turn.completed` hook then reads the recorded decision and acts on it through `ctx.host`.
- A hook definition is a plain object, so a unit test calls `hook.events["turn.completed"]` directly with an event and a stub `HookContext`. Discovery skips `*.test.ts`, so the test can live next to the hook. On hosting, read the same log with `agent-sdk logs` (see [CLI](./reference-cli.md)).
- See also the OpenTelemetry guide ([guide-opentelemetry.md](./guide-opentelemetry.md)) and the events section of [Channels](./reference-channels.md).
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/hooks (retrieved 2026-12-07)

## Related

- [Sessions](./reference-sessions.md)
- [Channels](./reference-channels.md)
- [Memory](./reference-memory.md)
- [Extensions](./reference-extensions.md)
