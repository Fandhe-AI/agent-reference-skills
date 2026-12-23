---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/webhooks
---

# Webhook agents

A custom channel turns an event from another system into an agent
conversation and sends the result back to the system that started it.
Use one when the built-in [HTTP API](./reference-http-api.md) doesn't
match the provider's payload, conversation key, or reply path.

A file at `bot/channels/<id>.ts` mounts its routes under
`/<slug>/v1/channels/<id>`.

## Signature / Usage

### Receive a webhook and send the answer back

When a ticket system sends a new message, this route starts a turn and
answers right away. The agent keeps working after the HTTP request ends,
and its answer appears as a comment on the ticket.

```typescript
// bot/channels/tickets.ts
import { defineChannel, POST } from "@grok/agent-sdk/channels";
import { z } from "zod";
import { postTicketComment } from "../lib/tickets.js";

type TicketState = {
  ticketId: string;
};

export default defineChannel<TicketState>({
  state: { ticketId: "" },
  routes: [
    POST("/ticket", {
      description: "Answer a new ticket message",
      bodySchema: z.object({
        ticketId: z.string(),
        message: z.string(),
      }),
      handler: async (_request, { send, waitUntil, body }) => {
        waitUntil(
          send(body.message, {
            state: { ticketId: body.ticketId },
            title: `Ticket ${body.ticketId}`,
          })
        );
        return new Response(null, { status: 202 });
      },
    }),
  ],
  events: {
    async "message.completed"(event, channel) {
      if (event.data.finishReason === "tool_call" || event.data.text === "") {
        return;
      }
      await postTicketComment(channel.state.ticketId, event.data.text);
    },
  },
});
```

`postTicketComment` wraps the ticket provider's SDK. The write lives in
the event handler, so the webhook request doesn't stay open while the
model works.

On Grok Build hosting, the caller always gets a `202` response, and the
platform ignores whatever your handler returns. Send results and
failures back through the provider's API instead. See
[Route responses](./reference-channels.md).

## Options / Props

### Keep one conversation per ticket

Without a conversation key, every delivery creates a new session. Pass
the ticket ID as the `continuationToken`, so every message on one
ticket resumes the same conversation.

```typescript
waitUntil(
  send(body.message, {
    continuationToken: `ticket:${body.ticketId}`,
    state: { ticketId: body.ticketId },
    title: `Ticket ${body.ticketId}`,
  })
);
```

That is enough under `agent-sdk serve`. On Grok Build hosting, the requests
also need a shared session key, as the next section explains.

### Keep one hosted session per thread

On Grok Build hosting, the sender picks the session, not the handler. Each
request to a custom route starts a new session unless it carries
`X-BDK-Session-Key`, and requests with the same value run in one session
in arrival order. The sender, or a small relay in front of the
deployment, adds the header.

```bash
curl -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
  -H "X-BDK-Session-Key: ticket:ENG-142" \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
```

A `continuationToken` can't join hosted requests on its own. When the
handler passes a token that a request in another session already used,
hosting refuses the turn. The sender still gets its `202`, but the turn
never runs, hosting doesn't retry it, and the session's status becomes
`failed`. So the ticket example above fails from a ticket's second
message unless every request for that ticket carries the same session
key. Derive the key and the token from the same value, as both examples
do with the ticket ID.

A provider that can't send the header needs the relay. Without one,
don't pass a `continuationToken` on hosting, and each request runs as
its own session.

Hosting stores the value with the request, so don't put secrets or
personal data in it.
[Hosted session keys](./reference-channels.md)
lists the auth, format, and retry rules.

### Read the result from your own server

A sender that can't receive a callback reads the result instead. With
the alias token, the `202` carries the `sessionId` of the session the
request runs in, and a `GET` on that session's events route returns its
events. The turn ends with `turn.completed`, which holds the reply and
the token usage.

```bash
SESSION_ID=$(curl -sS -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}' | jq -r .sessionId)

curl -sS "$AGENT_ALIAS_URL/sessions/$SESSION_ID/events?waitMs=20000" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN"
```

[Hosted route results](./reference-hosted-results.md) has the polling
loop, the status values, and the limits.

### Prepare evidence before the turn

Webhook payloads often carry little more than an object ID. This
handler fetches the full ticket with a server tool and writes it to
`ticket.json`, so the model starts from a fixed snapshot.

```typescript
handler: async (_request, { callTool, send, waitUntil, body }) => {
  const prepared = await callTool("prepare_ticket", {
    ticketId: body.ticketId,
  });
  if (prepared.isError) {
    await postTicketComment(
      body.ticketId,
      "I couldn't load this ticket, so I didn't draft a reply."
    );
    return new Response(null, { status: 202 });
  }

  waitUntil(
    send("Read ticket.json, then draft the reply.", {
      continuationToken: `ticket:${body.ticketId}`,
      state: { ticketId: body.ticketId },
      workspaceFiles: {
        "ticket.json": JSON.stringify(prepared.result, null, 2) ?? "null",
      },
    })
  );
  return new Response(null, { status: 202 });
},
```

The `message.completed` handler from the first example still delivers
the answer.

### Validate payloads with Zod

The route validates the request and passes the handler a typed `body`
or `query`. `POST`, `PUT`, and `PATCH` routes need a Zod `bodySchema`,
and `GET` routes need a `querySchema`. Use `z.unknown()` for a variable
payload that your own parser narrows.

### Use handler context

Await `send` instead of passing it to `waitUntil` when later handler
code needs the session, for example to call
`session.waitForCompletion()`.
[Handler arguments](./reference-channels.md) lists
every helper.

### Protect public webhooks

Custom routes accept direct loopback requests by default and reject
forwarded ones, so a tunnel or reverse proxy can't quietly make a local
endpoint public. Under `--dev`, a provider channel with no webhook
secret (GitHub, GitLab, Bitbucket, or PagerDuty) accepts only local
requests, so set that secret in the provider and in your shell before
you test through a tunnel.

Use `bearerAuth()` when the sender can attach an authorization header.
Webhook providers often can't attach the agent alias token, so
`publicEndpoint()` lets a custom channel skip it on Grok Build hosting.
That opens the route to every caller, so verify the provider's
signature before you start a turn or call a tool.

```typescript
import { defineChannel, POST, publicEndpoint } from "@grok/agent-sdk/channels";
import { z } from "zod";
import { verifyProviderSignature } from "../lib/tickets.js";

export default defineChannel({
  auth: [publicEndpoint()],
  routes: [
    POST("/", {
      description: "Signed ticket webhook",
      bodySchema: z.unknown(),
      handler: async request => {
        const rawBody = await request.text();
        const signature = request.headers.get("x-provider-signature");
        if (!verifyProviderSignature(rawBody, signature)) {
          return new Response(null, { status: 202 });
        }

        // Parse and dispatch only after the signature passes.
        return new Response(null, { status: 202 });
      },
    }),
  ],
});
```

With `publicEndpoint()`, the handler drops a badly signed delivery
silently. If the provider sends a shared secret header or signs the raw
body with HMAC-SHA256, use `sharedSecretAuth()` or
`hmacSignatureAuth()` instead. Hosting checks those policies before the
handler runs and answers a bad delivery with `401`.

`publicEndpoint()` opens only this channel's routes, and the built-in
session and tool APIs stay private. See
[Auth policies](./reference-channels.md).

### Test locally

Run the agent with `--dev` and post the payload the provider will send.
The session appears in the playground while the reply goes out.

```text
agent-sdk serve --dir . --dev

curl -sS -X POST \
  http://127.0.0.1:3000/<slug>/v1/channels/tickets/ticket \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
```

Keep sample payloads under `fixtures/` and pass them with
`--data-binary @fixtures/<event>.json`.

## Notes

- These webhook channels belong to the Grok Build Agent SDK (`@grok/agent-sdk`), distinct from Claude Code, OpenAI Codex, and OpenCode hooks or webhooks.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/webhooks (retrieved 2026-12-23)

## Related

- [Channels reference](./reference-channels.md)
- [HTTP API](./reference-http-api.md)
- [Review and triage templates](./template-reviews.md)
- [PagerDuty agents](./guide-pagerduty.md)
