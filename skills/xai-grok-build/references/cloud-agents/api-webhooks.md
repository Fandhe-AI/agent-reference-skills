---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/webhooks
---

# Webhooks (Cloud Agents API v0)

When you create an agent with a webhook URL, Grok Build sends HTTP POST requests to notify you about status changes. Only `statusChange` events are supported, specifically when an agent encounters an `ERROR` or `FINISHED` state.

## Signature / Usage

Verify the signature against the raw request body.

Adapted (not in the official docs): the official examples compare signatures with `===` / `==`; replaced with timing-safe comparisons (`crypto.timingSafeEqual` after a length check, `hmac.compare_digest`).

```javascript
const crypto = require("crypto");

function verifyWebhook(secret, rawBody, signature) {
  const expectedSignature =
    "sha256=" +
    crypto.createHmac("sha256", secret).update(rawBody).digest("hex");

  const a = Buffer.from(signature || "");
  const b = Buffer.from(expectedSignature);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}
```

Adapted (not in the official docs): the Python example compares with `hmac.compare_digest` instead of `==`.

```python
import hmac
import hashlib

def verify_webhook(secret, raw_body, signature):
    expected_signature = 'sha256=' + hmac.new(
        secret.encode(),
        raw_body,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(signature or '', expected_signature)
```

Payload:

```json
{
  "event": "statusChange",
  "timestamp": "2024-01-15T10:30:00Z",
  "id": "bc_abc123",
  "status": "FINISHED",
  "source": {
    "repository": "https://github.com/your-org/your-repo",
    "ref": "main"
  },
  "target": {
    "url": "https://cursor.com/agents?id=bc_abc123",
    "branchName": "cursor/add-readme-1234",
    "prUrl": "https://github.com/your-org/your-repo/pull/1234"
  },
  "summary": "Added README.md with installation instructions"
}
```

## Options / Props

Request headers:

| Header | Description |
| :-- | :-- |
| `X-Webhook-Signature` | HMAC-SHA256 signature in the format `sha256=<hex_digest>` |
| `X-Webhook-ID` | A unique identifier for this delivery (useful for logging) |
| `X-Webhook-Event` | The event type (currently only `statusChange`) |
| `User-Agent` | Always set to `Cursor-Agent-Webhook/1.0` |

## Notes

- A Project chat (see [api-endpoints-projects.md](./api-endpoints-projects.md#project-chats)) takes its `webhook` from the request that starts it; a later request reaching the chat by `conversationKey` doesn't change it. One `statusChange` is sent when each run of the chat finishes or errors (including runs your integration didn't start), none when a run starts. The payload has no `summary`; `id` is the chat's agent ID, and it adds `runId` and a `chat` object (`id`, `projectId`, `conversationKey`, the last omitted when none was given). It doesn't carry replies: on `FINISHED`, call Get A Run with `id` and `runId` and read `result`.
- Delivery: Grok Build makes up to 3 attempts per webhook, a few seconds apart, and waits 3 seconds for each response. It retries after a timeout, a network error, or any status outside `2xx` and `3xx` except `400`, `401`, `403`, `404`, `405`, and `410`; it doesn't follow or retry redirects. A retry keeps the same `X-Webhook-ID`, so use it to drop duplicates.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/webhooks (retrieved 2026-12-24)
- These webhooks are supported by the legacy v0 Cloud Agents API ([api-v0.md](./api-v0.md)) and v1 Project chats; other v1 webhooks are listed as coming soon ([api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)). They are unrelated to Claude Code hooks or Codex webhooks (skills `anthropic-claude-code-extend`, `openai-codex`).
- Adapted from the official docs: signature comparison uses a timing-safe function instead of `===` / `==`.
- Always use the raw request body (before any parsing) when computing the signature. Some payload fields are optional and only included when available.
- Best practices: verify signatures; handle retries; return a 2xx status code as soon as possible; use HTTPS URLs in production; store raw payloads for debugging and future verification.

## Related

- [api-v0.md](./api-v0.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [automations-triggers.md](./automations-triggers.md)
