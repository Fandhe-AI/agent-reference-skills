---
source: https://docs.slack.dev/reference/methods/assistant.threads.setTitle
---

# assistant.threads.setTitle

Sets the title of an assistant thread.

## Signature / Usage

```http
POST https://slack.com/api/assistant.threads.setTitle
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api assistant.threads.setTitle` |
| JavaScript (Bolt) | `app.client.assistant.threads.setTitle` |
| Python (Bolt) | `app.client.assistant_threads_setTitle` |
| Java (Bolt) | `app.client().assistantThreadsSetTitle` |

Example success response:

```json
{
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `assistant:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token that authenticates the request. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | ID of the channel containing the assistant thread. |
| `thread_ts` | string | yes | — | Timestamp of the target thread. |
| `title` | string | yes | — | Title for the thread. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel_id` was given. |
| `invalid_thread_ts` | No thread was found. |

## Notes

- Slack recommends moving to agent sessions: `agents.sessions.rename` replaces this method.
- For apps with the Agents feature; the title appears when a user views their DM history with the app.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [assistant methods](./README.md)
- [Scopes](../../scopes/README.md)
