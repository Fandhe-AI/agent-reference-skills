---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API webhooks

Origin sends signed HTTP `POST` requests to the app's registered HTTPS webhook URL with `content-type: application/json`. Delivery is at least once; deduplicate with `webhook-id`.

## Signature / Usage

Signed content:

```text
lowercaseHex(SHA-256("<webhook-id>.<webhook-timestamp>.<raw-request-body>"))
```

Verify the Ed25519 signature over the UTF-8 bytes of that hex digest against an active Origin JWKS key. Reject timestamps more than five minutes from now.

Adapted (not in the official docs): the JWKS fetch checks `response.ok` and rejects the delivery instead of parsing an error body, and the `keys` elements are typed as JWKs (`JsonWebKeyInput["key"]`) rather than as the `JsonWebKeyInput` wrapper.

```typescript
import {
  createHash,
  createPublicKey,
  verify,
  type JsonWebKeyInput,
} from "node:crypto";

export async function verifyOriginWebhook(
  body: Buffer,
  headers: Record<string, string | undefined>
): Promise<boolean> {
  const id = headers["webhook-id"];
  const timestamp = Number(headers["webhook-timestamp"]);
  const signature = headers["webhook-signature"]
    ?.split(/\s+/)
    .find((value) => value.startsWith("v1ed,"));

  const now = Math.floor(Date.now() / 1000);
  if (
    !id ||
    !signature ||
    !Number.isInteger(timestamp) ||
    Math.abs(now - timestamp) > 300
  ) {
    return false;
  }

  const digest = createHash("sha256")
    .update(`${id}.${timestamp}.`)
    .update(body)
    .digest("hex");

  // Cache this response in production.
  const keysResponse = await fetch("https://api.cursor.com/v1/origin/keys");
  if (!keysResponse.ok) {
    return false;
  }
  const { keys } = (await keysResponse.json()) as {
    keys: JsonWebKeyInput["key"][];
  };

  return keys.some((jwk) => {
    try {
      return verify(
        null,
        Buffer.from(digest),
        createPublicKey({ key: jwk, format: "jwk" }),
        Buffer.from(signature.slice(5), "base64")
      );
    } catch {
      return false;
    }
  });
}
```

Delivery envelope:

```json
{
  "deliveryId": "whd_01...",
  "appId": "app_01...",
  "installationId": "i_01...",
  "event": {
    "id": "evt_01...",
    "type": "pull_request.comment.created",
    "eventTime": "2026-07-01T10:03:00Z",
    "payload": {}
  }
}
```

## Options / Props

Headers:

| Header | Description |
| --- | --- |
| `content-type` | `application/json` |
| `user-agent` | `Cursor-Origin-Webhook/1.0` |
| `webhook-id` | Stable delivery ID and idempotency key. |
| `webhook-timestamp` | Unix timestamp included in the signature. |
| `webhook-signature` | `v1ed,BASE64_SIGNATURE` |
| `webhook-event-type` | Event slug for routing. |
| `webhook-event-id` | Underlying Origin event ID mirrored from the signed body. |
| `webhook-app-id` | Target app ID. |
| `webhook-installation-id` | Target installation ID. |

Events:

| Event | Delivered when |
| --- | --- |
| `repository.created` | A repository is created. |
| `repository.deleted` | A repository is deleted. |
| `repository.pushed` | One or more refs change in a push. |
| `repository.metadata.updated` | A repository's default branch changes. |
| `repository.renamed` | A repository's name changes within its owner namespace, including a change of case only. |
| `repository.transferred` | A repository moves to another owner namespace (one event per repository; only destination-namespace installations covering it receive it; a move that also renames delivers no `repository.renamed`). |
| `repository.label.created` | A label definition is created, including one that `createMissing` creates. |
| `repository.label.updated` | A label definition's name, color, or description changes. |
| `repository.label.deleted` | A label definition is deleted. |
| `pull_request.created` | A pull request opens. |
| `pull_request.head_ref.pushed` | The pull request head advances. |
| `pull_request.base_ref.updated` | The pull request is retargeted onto a different base branch. |
| `pull_request.metadata.updated` | The title or description changes. |
| `pull_request.stack_parent.updated` | A pull request's stack parent is set, changed, or cleared. |
| `pull_request.closed` | A pull request closes without merging. |
| `pull_request.merged` | A pull request merges. |
| `pull_request.commandeered` | Authorship of a pull request transfers to a new author. |
| `pull_request.reopened` | A closed pull request reopens. |
| `pull_request.published` | A draft becomes open. |
| `pull_request.unpublished` | An open pull request becomes a draft. |
| `pull_request.merge_when_ready.enabled` | Auto-merge is turned on for a pull request. In preview. |
| `pull_request.merge_when_ready.disabled` | Auto-merge is turned off without merging. In preview. |
| `pull_request.label.added` | A label is assigned to a pull request. |
| `pull_request.label.removed` | A label is unassigned from a pull request. |
| `pull_request.comment.created` | A visible pull request comment is created. |
| `pull_request.comment.reaction.added` | A reaction is placed on a pull request comment. |
| `pull_request.comment.reaction.removed` | A reaction is removed from a pull request comment. |
| `pull_request.review.submitted` | A review is submitted with any verdict. |
| `pull_request.review.dismissed` | A submitted review is dismissed. |
| `pull_request.reviewer.added` | A reviewer is requested. |
| `pull_request.reviewer.removed` | A reviewer is removed. |
| `pull_request.reviewer.rerequested` | A reviewer is requested again. |
| `repository.check_run.created` | A check run is created. |
| `repository.check_run.updated` | A check run is updated without completing. |
| `repository.check_run.completed` | A check run completes. |
| `repository.check_run.rerequested` | A completed check run is re-requested. Delivered only to the app that owns the run. |
| `repository.check_run.annotations.created` | Annotations are added to a check run. |
| `installation.created` | The app is installed. |
| `installation.updated` | Scopes, repository selection, or the owner namespace slug change. |
| `installation.suspended` | The installation is suspended. |
| `installation.unsuspended` | A suspended installation is restored. |
| `installation.deleted` | The app is uninstalled. |

## Notes

- Adapted from the official docs: the verification example checks the JWKS `response.ok` before reading `keys`.
- Adapted from the official docs: the source types the JWKS entries as `JsonWebKeyInput[]`, but in `@types/node` `JsonWebKeyInput` is the wrapper `{ key: JsonWebKey; format: "jwk" }` that `createPublicKey` takes, so `createPublicKey({ key: jwk, format: "jwk" })` does not type-check; the example types each entry as `JsonWebKeyInput["key"]` (the JWK itself).
- Origin waits 10 seconds for response headers on every attempt. It retries transport errors, `429`, and `5xx` up to seven total attempts (waits 5 seconds, 30 seconds, 1 minute, 2 minutes, 4 minutes, 8 minutes); other `4xx` are terminal. `webhook-id` stays the same across attempts.
- Origin doesn't send to a loopback webhook URL (`localhost`, `127.0.0.1`, `::1`): each delivery fails on the first attempt with no request and no retries, and counts toward automatic disable. Use Ping Webhook to confirm a receiver works.
- Standard Webhooks libraries do not verify Origin deliveries: Origin signs the SHA-256 digest under a `v1ed` version tag.
- Automatic disable: delivery is disabled when the receiver fails at least 20 delivery rounds across a 72-hour window with no success and no app change, spanning at least two installer namespaces or including the app's own. Batch Redeliver then returns `FailedPrecondition` (HTTP 400). Clearing `webhookUrl` via Update App cancels pending deliveries.
- Recovery: `GET /app/webhook/deliveries` (app JWT; `delivered=false` lists never-acknowledged; listable for seven days); `POST /app/webhook/deliveries:batchRedeliver` queues up to 100 delivery IDs.
- The five `installation.*` events always go to the app; every other event is a repository-scoped subscription (a new app subscribes to none). Delivery needs a subscription, webhook URL, covering installation, and the event's scope.
- Origin does not deliver `repository.pushed` or `repository.label.*` for mirrored repositories (GitHub owns them); `repository.deleted` is delivered; mirrored repos never deliver `repository.renamed`.
- Per-event payload field tables and sample payloads (repository, pull request, comment, review, reviewer, check run, installation families) are in the official page and OpenAPI spec (`x-origin-webhook-events`); not reproduced here.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-24)

## Related

- [Authentication](./api-authentication.md)
- [Check runs](./api-check-runs.md)
- [Publish to the app marketplace](./publish-app.md)
