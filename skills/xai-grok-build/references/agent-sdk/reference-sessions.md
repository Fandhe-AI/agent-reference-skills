---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions
---

# Sessions, events, and streaming

A session keeps one conversation, its workspace, and an append-only
record of every message and tool call.

## Signature / Usage

### Session contents

Each session also has a channel, an authenticated caller, an NDJSON
event stream, and state that survives a restart. Sessions belong to the
principal that created them. Another caller gets `403` from that
session's routes.

### Session identifiers

| Identifier | Use it for |
| - | - |
| `continuationToken` | Continue a conversation through its channel |
| `sessionId` | Stream events, inspect state, or run a session-bound tool call |

Each channel picks its token format, such as a Slack thread or
`pr:owner/repo#1`. The built-in HTTP API returns an opaque token and
rotates it after each accepted follow-up, so a stale HTTP token returns
`409`.

### Session modes

HTTP sessions, channel `send`, Slack, and MCP `ask` create `chat`
sessions, which wait in `session.waiting` for follow-ups. Markdown
schedules and fire-and-forget dispatch create `task` sessions, which end
in `session.completed` or `session.failed`. A follow-up to a task
session returns `409`.

### Follow-ups

A follow-up starts a turn right away on an idle session. On a busy one, the channel decides what happens.

| Path | Busy-session policy |
| - | - |
| HTTP playground, `POST /v1/session/:id`, MCP `ask` | Preempt (the default). Interrupts the running turn, then runs the new message |
| Slack mentions, DMs, alert-watch | Coalesce. The running turn may pick up the follow-up at a tool boundary, and the rest become one turn when it finishes |

Pass `admission: "coalesce"` on `send()` to use the Slack policy from
other callers.

`POST /v1/session/:id/stop` interrupts a turn without sending a message.
The stream records `turn.failed` with `status: "cancelled"`, and the
session can take another follow-up. A Slack message that is only `stop`
or `@agent stop` does the same for its thread and clears pending
coalesced follow-ups.

#### Track which follow-up reached the agent

Every `send()` returns a `deliveryId`. Pass your own, such as a webhook
delivery ID, or omit it to get a fresh `dlv_…` ID. A coalesced follow-up
reaches the agent in one of two ways.

| Path | Event | Field |
| - | - | - |
| Steered into the running turn | `nudge.delivered` | `data.deliveryId` |
| Fell back to the next turn | That turn's `message.received` | `data.deliveryIds` |

`message.received` lists every send its prompt carries in arrival order,
so one turn can carry several IDs.

```typescript
// In a route or channel hook: name the steer after the webhook delivery.
await send(`Incident ${incident.id} was acknowledged.`, {
  continuationToken: incident.id,
  admission: "coalesce",
  deliveryId: webhookId,
});

// In the channel's `events` map:
const steered = new Set<string>();
const prompted = new Set<string>();
const events: ChannelEventHandlers = {
  "nudge.delivered": async (event) => {
    if (event.data.deliveryId !== undefined) {
      steered.add(event.data.deliveryId);
    }
  },
  "message.received": async (event) => {
    for (const id of event.data.deliveryIds ?? []) {
      prompted.add(id);
    }
  },
};
```

In a local Slack session, a `nudge.delivered` event with no `deliveryId`
came from a new Slack message, not from a `send()` call.

#### Steer the agent's own running turn

A tool or a channel `events` handler can add a message to the turn it runs in
with `ctx.steer(message, { deliveryId })`. The message lands through the
Grok Build SDK's `Run.steer` and is recorded like a steered `send()`, with
`message.received` and `nudge.delivered`. It never starts a turn, opens a
session, or queues the message. It
resolves to `{ status: "steered", turnId, deliveryId }`, to `{ status: "no_turn" }`
when the context's turn is no longer running, or to
`{ status: "not_delivered", reason }` when the running turn didn't take the
message.

## Options / Props

### Structured output

Pass `outputSchema` on `send()` when code acts on the reply. The turn's
final reply must match the schema, and the parsed value comes back as
`output` instead of text you parse yourself.

```typescript
import * as z from "zod/v4";

const Triage = z.object({
  severity: z.enum(["low", "medium", "high"]),
  summary: z.string(),
});

const session = await send(`Triage this alert:\n${alert.text}`, {
  outputSchema: Triage,
});
const outcome = await session.waitForCompletion();
if (outcome.status !== "finished") {
  return Response.json({ error: outcome.errorCode }, { status: 502 });
}
const triage = Triage.parse(outcome.output);
if (triage.severity === "high") {
  await pageOnCall(triage.summary);
}
```

The schema is a `zod/v3` or `zod/v4` object schema, or a JSON Schema with
`type: "object"` at its root. A value with any other root makes `send()`
throw before a turn starts, and a JSON Schema that doesn't compile fails
the turn. A zod schema is checked as the JSON Schema of its input, so
refinements and transforms run only when you parse `output` with it.

| Reply | Result |
| - | - |
| Matches the schema | `outcome.output` and `turn.completed` `data.output` hold the parsed value. `result` still holds the reply text |
| Isn't JSON | The turn fails with code `structured_output_not_json` |
| Is JSON that breaks the schema | The turn fails with code `structured_output_schema_mismatch` |

Read the code from `outcome.errorCode`, or from `data.code` on
`turn.failed`.

A schema applies to the one turn its send starts, so pass it again on
each follow-up that needs data back. Changing the schema between sends,
or sending with and without one, rebuilds the prompt cache on the next
model call, so keep one schema per agent where you can.

| Limit | What happens |
| - | - |
| A turn in the cloud, or a model other than Claude, GPT, or Grok | The turn fails |
| `admission: "coalesce"` | `send()` throws, because a coalesced send's handle reports the turn that was already running |

On Grok Build hosting, a route's handler can't wait for the turn. Read
`event.data.output` in a `turn.completed` handler of the channel's
`events` map or in a [hook](./reference-hooks.md).

### Stream events

Each NDJSON line is a `{ type, index, sessionId, turnId?, at, data }`
envelope. The `index` increases within one session, and `at` is an
ISO-8601 timestamp.

| Phase | Events | What they tell you |
| - | - | - |
| Session | `session.started`, `session.waiting`, `session.completed`, `session.failed` | Creation, readiness, and task completion |
| Input | `message.received`, `nudge.delivered` | A prompt was accepted or reached a running turn. Both carry [delivery IDs](#track-which-follow-up-reached-the-agent) |
| Turn | `turn.queued`, `turn.started`, `turn.completed`, `turn.failed` | Queueing under [`maxRunningTurns`](./reference-agent-config.md), then status, result, [structured output](#structured-output), and token usage |
| Summary | `summary` | Context compaction status (`running`, `completed`, or `error`) and optional `fallback` |
| Steps | `step.started`, `step.completed` | Model step boundaries and duration |
| Model calls | `model_call.completed` | One model call's token usage, as soon as the call finishes. Needs a Grok Build SDK that reports per-call usage |
| Reasoning | `reasoning.appended`, `reasoning.completed` | Streamed reasoning blocks |
| Reply | `message.appended`, `message.completed` | Text deltas and finished assistant messages |
| Tools | `actions.requested`, `actions.completed`, `action.result`, `action.tool_retry` | Tool names, arguments, outputs, and errors. `action.tool_retry` marks a read retried after a transient failure |
| Subagents | `subagent.called`, `subagent.completed` | Delegated work |
| Artifacts | `artifact.tagged` | An [artifact](./reference-artifacts.md) was tagged |

`actions.requested` and `actions.completed` bracket each model step's
tool batch, and `action.result` carries each call live. Read
`turn.completed.data.usage` for token counts.
[HTTP API](./reference-http-api.md) shows how to
follow the stream.

### Local session workspace

Agent SDK creates a workspace before the first local turn.

| Source path | Lands as |
| - | - |
| `skills/*` | `.cursor/skills/<name>/SKILL.md` |
| agent tools (`execution: "agent"`) | Scripts listed in the system prompt |
| `sandbox/workspace/**` | Seed files |
| per-send `workspaceFiles` | Files written before the turn |

On a local turn, Agent SDK sends the instructions as the system prompt, and on a turn in the cloud it includes them in the first user message. Nothing is written into the session workspace as `AGENTS.md`. See
[Instructions](./reference-instructions.md).

A channel can give one session a different directory, such as a PR
worktree. [Agent config](./reference-agent-config.md) covers what parent
directories add.

### Session storage

Local session state lives under `--state-root`, in a subdirectory named
for the slug on a slugged mount. Deleting a session directory removes
the session from the server.

### Inspect a saved event stream

`agent-sdk session get --file <state-root>/traces/<sessionId>.ndjson`
prints a saved trace's tool calls, reply, and token usage in the same
JSON shape as `run`. For a session on a running server,
`agent-sdk session get <sessionId> --view events` prints the raw event
list. The playground's **Trace** view shows a timeline.

## Notes

- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions (retrieved 2026-12-23)

## Related

- [HTTP API](./reference-http-api.md)
- [Hooks](./reference-hooks.md)
- [Tools](./reference-tools.md)
