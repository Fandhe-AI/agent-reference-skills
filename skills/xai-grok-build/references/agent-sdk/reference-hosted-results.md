---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results
---

# Hosted route results

On Grok Build hosting, a custom channel route answers `202 Accepted` before the
agent runs. When the request carries the alias token, that response names the
session the request runs in, and one route returns the session's events to the
same token. Your server can send work, then read the reply, the status, and the
token usage with no other credential.

The examples use the alias URL that `agent-sdk deploy` prints as
`$AGENT_ALIAS_URL`, and the alias token as `$AGENT_ALIAS_TOKEN`.

## Signature / Usage

### Accepted response

```bash
curl -sS -i -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
# HTTP/2 202
# location: /v1/agent-sdk/<applicationId>/sessions/ses_…/events
#
# {"sessionId":"ses_…","followUrl":"/v1/agent-sdk/<applicationId>/sessions/ses_…/events",…}
```

| Field | Contract |
| - | - |
| `sessionId` | The session the request runs in |
| `followUrl` | Path of that session's [events route](#read-session-events), on the alias URL's host |
| `Location` header | The same path as `followUrl` |

The session exists as soon as the `202` returns, so a read works before the
agent starts. The `202` only says that hosting accepted the request. When the
handler returns without calling `send`, no turn runs and the session's status
becomes `failed`.

## Options / Props

### Read session events

`GET /v1/agent-sdk/:applicationId/sessions/:sessionId/events` returns the
session's events after a cursor. Send the alias token in `X-Agent-Alias-Token`.

```bash
curl -sS "$AGENT_ALIAS_URL/sessions/$SESSION_ID/events?afterEventIndex=-1&waitMs=10000" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN"
# {"sessionId":"ses_…","status":"running","events":[{"index":0,…},{"index":1,…}],…}
```

| Query parameter | Contract |
| - | - |
| `afterEventIndex` | Return events with a greater `index`. Defaults to `-1`, which reads from the first event |
| `waitMs` | From `0` to `25000`. Hold the request until an event arrives after the cursor or this many milliseconds pass. Without it, the read answers at once. A read with it can return [shortened events](#shortened-events) |

| Response field | Contract |
| - | - |
| `sessionId` | The session that was read |
| `status` | The [session status](#session-status) |
| `failure` | Present on a `failed` session whose [failure has a reason](#failure-reasons). Holds a `code` and a `message` |
| `events` | Up to 500 events in `index` order, each in the [stream event](./reference-sessions.md) envelope. Read again from the last `index` for the rest |
| `execution` | The session's latest run on hosting, or `null`. One of the [diagnostic fields](#diagnostic-fields) |
| `unreadableChunks` | How many batches of stored events this read couldn't load. One of the [diagnostic fields](#diagnostic-fields) |
| `next` | Present only on a [session that gave up its key](#follow-a-session-that-gave-up-its-key) |

### Wait for a turn to finish

A turn ends with `turn.completed` or `turn.failed`, so watch the events to
learn when a turn is done. The session's `status` doesn't tell you. A session
reads `idle` from the end of one turn until the next one starts, so a read can
return `idle` before your request's turn begins. Keep polling through `idle`
while you expect another turn, and stop at `ended`, because that session runs
no more turns. This loop reads from the last event it saw until the turn ends,
then returns the reply and the turn's token usage.

```typescript
type SessionEvent = {
  index: number;
  type: string;
  liveTruncated?: boolean;
  data: {
    result?: string;
    message?: string;
    usage?: {
      inputTokens: number;
      outputTokens: number;
      cacheReadTokens: number;
      cacheWriteTokens: number;
    };
  };
};

type SessionRead = {
  status: string;
  failure?: { code: string; message: string };
  events: SessionEvent[];
};

const origin = new URL(process.env.AGENT_ALIAS_URL ?? "").origin;
const headers = { "X-Agent-Alias-Token": process.env.AGENT_ALIAS_TOKEN ?? "" };

function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function readSession(followUrl: string, query: string): Promise<SessionRead> {
  for (;;) {
    const response = await fetch(`${origin}${followUrl}?${query}`, { headers });
    if (response.status === 429) {
      await sleep(Number(response.headers.get("retry-after") ?? "1") * 1000);
      continue;
    }
    if (!response.ok) {
      throw new Error(`Session read failed with ${response.status}`);
    }
    return (await response.json()) as SessionRead;
  }
}

// Hosting stores a turn's events after the agent's own handlers for the
// turn's last event return. Raise this when those handlers are slow.
const WHOLE_EVENT_TRIES = 120;

// A read without waitMs returns the event whole once hosting has stored it.
async function readWholeEvent(followUrl: string, index: number): Promise<SessionEvent> {
  for (let attempt = 0; attempt < WHOLE_EVENT_TRIES; attempt += 1) {
    const read = await readSession(followUrl, `afterEventIndex=${index - 1}`);
    const whole = read.events.find(event => event.index === index);
    if (whole !== undefined) {
      return whole;
    }
    await sleep(1000);
  }
  throw new Error(`Event ${index} wasn't stored whole after ${WHOLE_EVENT_TRIES} tries`);
}

export async function waitForTurn(followUrl: string) {
  let after = -1;
  for (;;) {
    const read = await readSession(followUrl, `afterEventIndex=${after}&waitMs=20000`);
    for (const event of read.events) {
      after = event.index;
      if (event.type !== "turn.completed" && event.type !== "turn.failed") {
        continue;
      }
      let ended = event;
      if (event.liveTruncated === true) {
        ended = await readWholeEvent(followUrl, event.index);
      }
      if (ended.type === "turn.failed") {
        throw new Error(ended.data.message);
      }
      return { reply: ended.data.result, usage: ended.data.usage };
    }
    if (read.status === "failed") {
      throw new Error(
        read.failure?.message ?? "The session failed before it finished a turn"
      );
    }
    if (read.status === "ended" && read.events.length === 0) {
      throw new Error("The session ended before it finished the turn");
    }
    if (read.events.length === 0) {
      await sleep(1000);
    }
  }
}
```

Pass it the `followUrl` from the `202`. If the event that ends the turn arrives
[shortened](#shortened-events), the loop reads that event again without
`waitMs`, once a second for up to two minutes. For each model call's usage as
the turn runs, read the `model_call.completed` events. This route reports
usage as token counts only and returns no dollar amount.

### Shortened events

A read with `waitMs` can return an event shortened. It can do so when the
event is larger than 16 KiB as JSON, and it marks the event with
`"liveTruncated": true` beside `index` and `type`.

```json
{
  "index": 7,
  "type": "action.result",
  "liveTruncated": true,
  "data": { "callId": "call_1", "toolName": "read_file", "output": "…" }
}
```

| Part of the event | What a shortened event holds |
| - | - |
| Strings in `data` | Each string over 4,096 characters is cut to that length and ends with a truncation marker. If the event is still too large, the limit drops to 1,024, then 256, then 64 characters |
| Numbers and short strings in `data` | Unchanged, unless the event is too large even at 64 characters. `data` then keeps only the fields that identify the event, such as `callId` and `toolName` |
| `index`, `type`, `turnId`, `at` | Unchanged |

Check `liveTruncated` to find a shortened event, not the marker text.

The event that ends a turn, `turn.completed` or `turn.failed`, arrives whole
even when it's larger, because it carries the turn's reply. The route holds it
back until hosting has stored it, so a read right after the turn ends can
return without it, and a later read returns it. If hosting still hasn't stored
the event two minutes after the turn ended, the route returns it shortened.

A read without `waitMs` returns every event whole. To get a shortened event
whole, read again without `waitMs` and with `afterEventIndex` set to the
event's `index` minus one. That read returns an event once the turn it belongs
to has ended and the agent's own handlers for the turn's last event have
returned, so read again while it comes back without the event. An event
shortened in the middle of a turn can't be read whole until the turn ends.

### Session status

| Status | Meaning |
| - | - |
| `allocated` | Hosting accepted the request and the deployment hasn't started on it |
| `starting` | The session's compute is starting |
| `running` | The session is working on a request or a wake |
| `idle` | The session is between turns. It runs again when a request or a wake reaches it |
| `ended` | The session is over. It takes no more requests or wakes, and its events stay readable |
| `failed` | The session failed, or its first request never started a turn. A read can carry the [failure reason](#failure-reasons) |

### Failure reasons

A read of a `failed` session includes `failure` when hosting can name the
reason. `code` is stable. `message` explains the failure in a sentence and can
change. A failure with no listed reason returns no `failure` field.

```bash
curl -sS "$AGENT_ALIAS_URL/sessions/$SESSION_ID/events" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" | jq '{status, failure}'
# {
#   "status": "failed",
#   "failure": {
#     "code": "continuation_token_in_use",
#     "message": "The handler's send() passed a continuationToken that another session already holds. Requests share a session only when they carry the same X-BDK-Session-Key."
#   }
# }
```

| Code | Meaning |
| - | - |
| `continuation_token_in_use` | The route's handler passed `send` a `continuationToken` that another session already holds. Send the requests with one [`X-BDK-Session-Key`](./reference-channels.md) to run them in one session |

### Share one session between requests

Requests with the same
[`X-BDK-Session-Key`](./reference-channels.md) run in one session,
so each `202` returns the same `sessionId` and `followUrl`.

```bash
for message in "CSV export returns 500" "PDF export fails too"; do
  curl -sS -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
    -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
    -H "X-BDK-Session-Key: ticket:ENG-142" \
    -H 'content-type: application/json' \
    -d "{\"ticketId\":\"ENG-142\",\"message\":\"$message\"}" | jq -r .sessionId
done
# ses_8369be7d56f04e3a75ac1bf1
# ses_8369be7d56f04e3a75ac1bf1
```

A read of that session returns every sender's turns in the order they ran, and
each turn's events share a `turnId`. Anyone who holds the alias token and the
session ID can read all of them, so use one key only for requests whose results
may be read together. A request with no key gets a session of its own.

To tell which request a turn answers, pass a `deliveryId` to `send` in the
handler. The turn's `message.received` event lists it. See
[Track which follow-up reached the agent](./reference-sessions.md).

### Follow a session that gave up its key

An agent's code can end the conversation behind a session key, and the key's
next request then starts a new session. A request that hosting accepted while
the old session was still busy got the old session's ID in its `202`, but its
turn runs in the new session. Reads of the old session then carry `next`, which
names the new one.

```bash
curl -sS "$AGENT_ALIAS_URL/sessions/$SESSION_ID/events?afterEventIndex=5" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" | jq .next
# {
#   "sessionId": "ses_…",
#   "followUrl": "/v1/agent-sdk/<applicationId>/sessions/ses_…/events"
# }
```

When a read has `next` and your request's turn isn't among the session's
events, read `next.followUrl` from `afterEventIndex=-1`. A request sent after
the key was given up gets the new session in its `202`.

### Diagnostic fields

`execution` and `unreadableChunks` report how hosting ran the session and
loaded its events. Take a turn's end, its reply, and its token usage from
`events`, and the session's state from `status`.

| Field | Contract |
| - | - |
| `execution` | `{ executionId, turnStatus }` for the session's most recent run on hosting, or `null`. `turnStatus` is the last state recorded for that run: `running`, `finished`, `error`, or `cancelled`. The object holds no token usage and no cost |
| `unreadableChunks` | How many batches of the session's stored events the read found and couldn't load. `0` when it loaded them all |

`execution` is `null` on a `waitMs` read that returns events as the agent
produces them, and on any read where hosting has no record of a run to return,
as before the session's first run. Those `waitMs` reads also return
`unreadableChunks: 0`. A `null` says nothing about what the session is doing,
and one session can return an object on one read and `null` on the next.

Don't wait on `execution` to learn that a turn finished. It describes the
session's latest run and not one request, so requests that
[share a session](#share-one-session-between-requests) see the same value. It
is also recorded separately from the events and can disagree with them.

When `unreadableChunks` is above `0`, `events` can have gaps, and an empty
list can hide events the agent produced. Keep reading from your last `index`.
The count covers the session's whole stored history, so it can stay above `0`
on every later read. Don't wait for it to return to `0`.

### Status codes

| Code | Route | Meaning |
| - | - | - |
| `202` | Send | Hosting accepted the request |
| `400` | Read | `afterEventIndex` or `waitMs` is out of range |
| `401` | Send | The alias token is wrong, or the route's own auth check failed |
| `404` | Read | The alias token is missing or wrong, no session with this ID belongs to this deployment, or another kind of channel started it |
| `429` | Both | Too many requests. Wait the number of seconds in `Retry-After` |
| `503` | Send | Hosting couldn't accept the request. Send it again |

### Limits

| Limit | What happens |
| - | - |
| The request doesn't carry the alias token | The `202` has no `sessionId` or `followUrl`. That includes routes admitted by `sharedSecretAuth()`, `hmacSignatureAuth()`, or `publicEndpoint()` |
| The deployment still runs with the removed [`persistent`](./reference-agent-config.md) setting | The `202` has no `sessionId` or `followUrl`. Delete the setting and deploy again |
| The session came from a prebuilt channel, the HTTP API, or a schedule | The read answers `404`. It covers sessions that custom channel routes started |

## Notes

- Adapted (not in the official docs): the `waitForTurn` sample reads a session from its first event and returns at the first `turn.completed` or `turn.failed`. In a session shared by several requests, that is an earlier turn, not necessarily the one your request started. Use it as written only for the first turn of a new session; otherwise pick out your turn before using its reply or token usage.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results (retrieved 2026-12-23)

## Related

- [Overview](./overview.md)
