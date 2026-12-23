---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/webhooks
---

# Cloud Agents webhook verification (v0 API)

Verify the HMAC-SHA256 signature of a Cloud Agents `statusChange` webhook and read its payload.

## Signature / Usage

Node.js:

Adapted (not in the official docs): the official sample compares with `===`; replaced with `crypto.timingSafeEqual` (length checked first, missing header rejected).

```javascript
const crypto = require("crypto");

function verifyWebhook(secret, rawBody, signature) {
  if (typeof signature !== "string") return false;
  const expectedSignature =
    "sha256=" +
    crypto.createHmac("sha256", secret).update(rawBody).digest("hex");

  const a = Buffer.from(signature);
  const b = Buffer.from(expectedSignature);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}
```

Python:

Adapted (not in the official docs): the official sample compares with `==`; replaced with `hmac.compare_digest`.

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

| Header | Meaning |
| --- | --- |
| `X-Webhook-Signature` | HMAC-SHA256 signature in the format `sha256=<hex_digest>` |
| `X-Webhook-ID` | Unique identifier for this delivery |
| `X-Webhook-Event` | The event type (currently only `statusChange`) |
| `User-Agent` | Always `Cursor-Agent-Webhook/1.0` |

## Notes

- Webhooks are configured on the legacy v0 launch request through `webhook.url` and an optional `webhook.secret` (minimum 32 characters); v1 Project chats also take a `webhook`; other v1 webhooks are listed as coming soon.
- Only `statusChange` events are sent, when an agent reaches `ERROR` or `FINISHED`.
- Delivery: Grok Build makes up to 3 attempts per webhook, a few seconds apart, and waits 3 seconds for each response. It retries after a timeout, a network error, or any status outside `2xx` and `3xx` except `400`, `401`, `403`, `404`, `405`, and `410`; it doesn't follow or retry redirects. A retry keeps the same `X-Webhook-ID`, so use it to drop duplicates.
- A Project chat (see [api-endpoints-projects.md](../references/cloud-agents/api-endpoints-projects.md#project-chats)) takes its `webhook` from the request that starts it; a later request reaching the chat by `conversationKey` doesn't change it. One `statusChange` is sent when each run of the chat finishes or errors (including runs your integration didn't start), none when a run starts. The payload has no `summary`; `id` is the chat's agent ID, and it adds `runId` and a `chat` object (`id`, `projectId`, `conversationKey`, the last omitted when none was given). It doesn't carry replies: on `FINISHED`, call Get A Run with `id` and `runId` and read `result`.
- Always compute the signature over the raw request body before any parsing, return a 2xx quickly, and use HTTPS endpoints.
- Adapted from the official docs: the official samples compare signatures with `===` / `==`; constant-time comparisons are used here to avoid a timing side channel.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/webhooks (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/v0 (retrieved 2026-12-24)

## Related

- [Cloud Agents API create agent and run](./cloud-agents-api-create-run.md)
- [api-webhooks reference](../references/cloud-agents/api-webhooks.md)
- [api-v0 reference](../references/cloud-agents/api-v0.md)
