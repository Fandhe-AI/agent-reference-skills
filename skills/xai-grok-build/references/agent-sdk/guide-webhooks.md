---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/webhooks
---

# Webhook agents

A custom channel turns an event from another system into an agent conversation and sends the result back to the system that started it. Use one when the built-in HTTP API doesn't match the provider's payload, conversation key, or reply path. A file at `bot/channels/<id>.ts` mounts its routes under `/<slug>/v1/channels/<id>`.

## Signature / Usage

### Receive a webhook and send the answer back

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

### Keep one conversation per ticket

```typescript
waitUntil(
  send(body.message, {
    continuationToken: `ticket:${body.ticketId}`,
    state: { ticketId: body.ticketId },
    title: `Ticket ${body.ticketId}`,
  })
);
```

### Keep one hosted session per thread

```bash
curl -X POST "$AGENT_ALIAS_URL/v1/channels/tickets/ticket" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
  -H "X-BDK-Session-Key: ticket:ENG-142" \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
```

### Prepare evidence before the turn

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

### Protect public webhooks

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

### Test locally

```text
agent-sdk serve --dir . --dev

curl -sS -X POST \
  http://127.0.0.1:3000/<slug>/v1/channels/tickets/ticket \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
```

## Notes

- `postTicketComment` wraps the ticket provider's SDK. The write lives in the event handler, so the webhook request doesn't stay open while the model works.
- On Grok Build hosting, the caller always gets an empty `202` response, and the platform ignores whatever your handler returns. Send results and failures back through the provider's API instead (see Route responses in the Channels reference).
- Without a conversation key, every delivery creates a new session. Pass the ticket ID as `continuationToken` so every message on one ticket resumes the same conversation.
- On Grok Build hosting, each request to a custom route starts a new session, even when the handler passes the same `continuationToken`. To join requests, the sender or a small relay adds the same `X-BDK-Session-Key` value to each one; those requests run in one session in arrival order. Hosting stores the value with the request, so don't put secrets or personal data in it. See Hosted session keys in the Channels reference for the auth, format, and retry rules.
- Webhook payloads often carry little more than an object ID; the evidence-preparation handler fetches the full ticket with a server tool and writes it to `ticket.json`, so the model starts from a fixed snapshot. The `message.completed` handler from the first example still delivers the answer.
- The route validates the request and passes the handler a typed `body` or `query`. `POST`, `PUT`, and `PATCH` routes need a Zod `bodySchema`, and `GET` routes need a `querySchema`. Use `z.unknown()` for a variable payload that your own parser narrows.
- Await `send` instead of passing it to `waitUntil` when later handler code needs the session, for example to call `session.waitForCompletion()`. See Handler arguments in the Channels reference.
- Custom routes accept direct loopback requests by default and reject forwarded ones, so a tunnel or reverse proxy can't quietly make a local endpoint public. Under `--dev`, a provider channel with no webhook secret (GitHub, GitLab, Bitbucket, or PagerDuty) accepts only local requests.
- Use `bearerAuth()` when the sender can attach an authorization header. `publicEndpoint()` lets a custom channel skip the agent alias token on Grok Build hosting; that opens the route to every caller, so verify the provider's signature before you start a turn or call a tool. With `publicEndpoint()`, the handler drops a badly signed delivery silently. If the provider sends a shared secret header or signs the raw body with HMAC-SHA256, use `sharedSecretAuth()` or `hmacSignatureAuth()` instead; hosting checks those before the handler runs and answers a bad delivery with `401`. `publicEndpoint()` opens only this channel's routes; the built-in session and tool APIs stay private.
- Keep sample payloads under `fixtures/` and pass them with `--data-binary @fixtures/<event>.json`.
- These webhook channels belong to the Grok Build Agent SDK (`@grok/agent-sdk`), distinct from Claude Code, OpenAI Codex, and OpenCode hooks or webhooks.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/webhooks (retrieved 2026-12-07)

## Related

- Channels reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/channels; added to this skill in a later split PR)
- HTTP API (https://docs.grok.com/build/agents-window/agent-sdk/reference/http-api; added to this skill in a later split PR)
- Review and triage templates (https://docs.grok.com/build/agents-window/agent-sdk/templates/reviews; added to this skill in a later split PR)
- [PagerDuty agents](./guide-pagerduty.md)
