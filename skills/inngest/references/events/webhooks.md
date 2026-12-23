# Webhooks

Consume HTTP webhook events from external services and convert them into Inngest events using transform functions.

## Signature / Usage

Transform function shape (runs on Inngest's servers, no infrastructure required):

```ts
function transform(
  evt: object,         // raw JSON body from the POST request
  headers: object,     // HTTP headers (case-insensitive, canonicalized)
  queryParams: object, // parsed query string (values are arrays)
  raw: string,         // raw request body string (for signature verification)
): { name: string; data: object; id?: string; ts?: number } {
  return {
    name: `stripe/${evt.type}`,
    data: evt,
    id: evt.id,           // optional: deduplication
    ts: evt.created * 1000, // optional: explicit timestamp
  };
}
```

### Recent activity

Each webhook's page under **Manage → Webhooks** has a **Recent activity** section. It shows:

- **Totals**: events ingested, failed requests, and filtered requests over the last 7 days, or over your account's event history if that is shorter. Filtered requests are counted apart from failures.
- **Failures by reason**: one row per failure reason, with the latest message, the request count, and when it was first and last seen. Click a reason above the table to show only that reason.
- **Per-minute detail**: click a row to see each minute that reason occurred, with the request count, the latest error message, and the latest request ID. Hover a message to see it in full.

The events total counts events, while the failed and filtered totals count requests. A request that sends a batch and only partly ingests adds its ingested events to the events total and also counts as a failed request.

Common failure reasons:

| Reason                            | What it means                                                                              |
| --------------------------------- | ------------------------------------------------------------------------------------------ |
| Transform failed                  | The transform threw an error. See [Handle transform failures](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/receive-webhook-events#handle-transform-failures). |
| Transform returned invalid output | The transform returned something other than an event or an array of events.                |
| Invalid request body              | The body couldn't be parsed, or it didn't contain an event or an array of events.          |
| Invalid event                     | An event failed validation, for example because it used a name reserved for Inngest.       |
| Request body too large            | The request was larger than the maximum event size.                                        |
| Too many events                   | The request contained more events than one batch allows.                                   |
| Filtered                          | A [filter](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/receive-webhook-events#filter-requests) rejected the event.                                           |

Fix transform failures by testing the transform against the latest failing payload, then saving the corrected transform in the dashboard or [with the API, CLI, or MCP](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/receive-webhook-events#manage-webhooks-with-the-api-cli-or-mcp).

### Custom responses

Some webhook providers require a specific HTTP response before they start sending events. For example, Meta (WhatsApp Business, Instagram, Messenger), Dropbox, or Strava send a `GET` verification request with a challenge in the query string, while providers like Slack send a `POST` payload containing a challenge field.

Attach an optional JavaScript `respond` function (up to 2 KB) to any webhook from the **Custom Response** section of the webhook page in the dashboard, or via [the API, CLI, or MCP](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/receive-webhook-events#manage-webhooks-with-the-api-cli-or-mcp).

- **`GET` requests** run `respond` directly without running `transform` or ingesting an event.
- **`POST` requests** run `transform` and ingest the event first, then run `respond` to produce the HTTP response returned to the provider (replacing the default `{ "ids": [...], "status": 200 }` JSON body). Because `respond` runs after ingestion, throwing an error, exceeding the 100ms execution timeout, or returning an invalid status or non-string `body`/header value returns `404` even though the event was already published. Set an event `id` in `transform` if your provider retries on non-`2xx` responses.

`respond` takes four arguments:

| Argument      | Type   | Description                                                                                                                                        |
| ------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `body`        | string | The raw HTTP request body (empty for typical `GET` requests; capped by your account's event size limit and the 5 MiB response body capture limit). |
| `headers`     | object | Canonicalized HTTP request headers as key-value pairs (same format as `transform`).                                                                |
| `queryParams` | object | The parsed query string. Each value is an array of strings to support repeated parameters.                                                         |
| `method`      | string | The HTTP request method, such as `"GET"` or `"POST"`.                                                                                              |

Return an object with `{ status, headers, body }`:

- `status` (optional number): final HTTP status code from `200` to `599`. Omit `status` to default to `200`; explicit `0`, `null`, or out-of-range values fail with `404`, and `204`/`304` responses suppress the body.
- `headers` (optional object): HTTP response headers (values must be strings). `X-Content-Type-Options: nosniff` is always enforced, security/transport headers (such as `Set-Cookie`, `Location`, `Content-Encoding`, `Nel`, `Report-To`, and `Access-Control-*`) are ignored, and `Content-Type` is restricted to safe non-HTML types (`text/plain`, `application/json`, `application/*+json`, `application/octet-stream`, `application/x-www-form-urlencoded`). If `Content-Type` is omitted or disallowed, `GET` responses default to `text/plain; charset=utf-8` and `POST` responses default to `application/json`.
- `body` (optional string): raw response body written directly to the HTTP response. Must be a string (use `JSON.stringify(...)` when returning JSON); non-string values fail with `404`.

**Meta / WhatsApp verification.** Meta verifies a webhook URL by sending a `GET` request with `hub.mode=subscribe`, `hub.verify_token`, and `hub.challenge`, and expects the raw `hub.challenge` value back in a `200` response:

```js
function respond(body, headers, queryParams, method) {
  if (method === "GET") {
    if (
      queryParams["hub.mode"]?.[0] === "subscribe" &&
      queryParams["hub.verify_token"]?.[0] === "YOUR_VERIFY_TOKEN"
    ) {
      return {
        status: 200,
        headers: { "Content-Type": "text/plain" },
        body: queryParams["hub.challenge"]?.[0] ?? "",
      };
    }
    return { status: 403, body: "Forbidden" };
  }

  return {
    status: 200,
    headers: { "Content-Type": "text/plain" },
    body: "OK",
  };
}
```

Only use `hub.verify_token` for the initial subscription check, and never put your Meta App Secret in a webhook response function. Verify `X-Hub-Signature-256` on incoming `POST` payloads inside your Inngest function using `raw` and `headers` as described in [Check trust before side effects](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/receive-webhook-events#check-trust-before-side-effects).

**Slack URL verification.** Slack sends a `POST` JSON payload with `type: "url_verification"` and `challenge`:

```js
function respond(body, headers, queryParams, method) {
  if (method === "POST") {
    try {
      const parsed = JSON.parse(body);
      if (parsed.type === "url_verification" && parsed.challenge) {
        return {
          status: 200,
          headers: { "Content-Type": "text/plain" },
          body: String(parsed.challenge),
        };
      }
    } catch (_) {}
  }
  return { status: 200, body: "OK" };
}
```

Because `POST` runs `transform` and ingests an event before `respond`, your webhook's `transform` must return an event with a non-empty `name` for `url_verification` payloads (for example, `name: "slack/" + evt.type`). Without a transform that produces an event name, Inngest returns `406` before `respond` runs.

### Manage webhooks with the API, CLI, or MCP

Create, list, and update webhooks without the dashboard. This lets you keep transforms in your codebase and sync them to Inngest, or have a coding agent fix a transform for you. Webhook management is available in Inngest Cloud only, not the Dev Server.

| Action | REST API v2              | CLI                               | MCP tool         |
| ------ | ------------------------ | --------------------------------- | ---------------- |
| Create | `POST /v2/webhooks`      | `inngest api create-webhook`      | `create_webhook` |
| List   | `GET /v2/webhooks`       | `inngest api get-webhooks`        | `list_webhooks`  |
| Update | `POST /v2/webhooks/{id}` | `inngest api update-webhook <id>` | `update_webhook` |

Set the target environment with the `X-Inngest-Env` header, or `--env` in the CLI. The older `/v2/env/webhooks` routes still work but are deprecated.

An update changes a webhook's name, its transform, its custom response, or any combination. Fields you leave out stay the same; pass an empty string for `response` (`""`) to remove an existing custom response. This command replaces a webhook's transform in production:

```sh
inngest api --prod --env production update-webhook <webhook_id> \
  --transform 'function transform(evt) { return { name: `stripe/${evt.type}`, data: evt }; }'
```

Use `--name` to rename the webhook and `--response` to set or clear (`--response ""`) a custom response. `update-webhook` requires CLI v1.54.0 or later (`--response` requires CLI v1.58.0 or later).

Or update/remove a custom response directly via REST API v2:

```sh
curl -X POST "https://api.inngest.com/v2/webhooks/<webhook_id>" \
  -H "Authorization: Bearer <api-key>" \
  -H "X-Inngest-Env: production" \
  -H "Content-Type: application/json" \
  -d '{"response": ""}'
```

Each action needs its own permission: `webhooks:write:create` to create and `webhooks:write:update` to update. `webhooks:write:*` covers both. See [Keys and access](https://www.inngest.com/docs-markdown/platform-and-operations/keys-and-access) to grant permissions to an API key.

- [REST API v2 reference](https://api-docs.inngest.com) documents the request and response bodies.
- [Inngest CLI](https://www.inngest.com/docs-markdown/cli) and [MCP](https://www.inngest.com/docs-markdown/ai-dev-tools/mcp) explain how to authenticate.
- [API: Webhooks (v1)](https://api-docs.inngest.com/v1/webhooks/ListWebhooks) documents the v1 endpoints, which can also delete webhooks.
- [Demo: Webhook transform sync](https://github.com/inngest/webhook-transform-sync) shows how to test and sync webhooks from your codebase end to end.

## Notes

- Inngest generates a unique webhook URL per configured webhook. Share this URL with the provider.
- **Transform requirements**: return an object with `name` and `data`. A transform that throws responds with HTTP 400; on `POST`, a transform that produces no event name responds with HTTP 406.
- **Error handling**: wrap the transform body in try/catch and return a fallback event to always respond HTTP 200.
- **Provider-specific patterns**:
  - GitHub: extract `X-Github-Event` header for the event name.
  - Stripe: use `evt.id` for `id` (deduplication) and `evt.type` for `name`.
  - Clerk: map `evt.type` to name, `evt.data` to data.
- **Signature verification**: pass `raw` and the signature header through `data`; verify inside your Inngest function using `NonRetriableError` on failure.
- **Content types supported**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`. Form data values are arrays of strings.
- **Branch environments**: target a specific branch by sending `x-inngest-env: <branch-name>` as a query param or header.
- Webhook management (API, CLI, MCP) is available in Inngest Cloud only; deleting a webhook is documented for the v1 REST API endpoints.
- Source: https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/receive-webhook-events (custom responses, recent activity, and management sections retrieved 2026-12-24)

## Related

- [Event Payload Schema](./event-payload-schema.md)
- [Event Keys](./event-keys.md)
- [Event Naming Conventions](./event-naming-conventions.md)
