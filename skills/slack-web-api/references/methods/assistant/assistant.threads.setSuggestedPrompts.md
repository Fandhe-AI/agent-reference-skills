---
source: https://docs.slack.dev/reference/methods/assistant.threads.setSuggestedPrompts
---

# assistant.threads.setSuggestedPrompts

Sets suggested prompts for an assistant thread.

## Signature / Usage

```http
POST https://slack.com/api/assistant.threads.setSuggestedPrompts
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api assistant.threads.setSuggestedPrompts` |
| JavaScript (Bolt) | `app.client.assistant.threads.setSuggestedPrompts` |
| Python (Bolt) | `app.client.assistant_threads_setSuggestedPrompts` |
| Java (Bolt) | `app.client().assistantThreadsSetSuggestedPrompts` |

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
| `prompts` | — | yes | — | Prompt objects, each with `title` and `message`. |
| `thread_ts` | string | no | — | Timestamp of the thread to attach prompts to; if omitted, they apply to the latest message in the channel. |
| `title` | string | no | — | Heading for the prompt list, for example Suggested Prompts or Related Questions. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel_id` was given. |
| `invalid_thread_ts` | No thread was found. |
| `message_not_found` | The given message is not valid. |
| `missing_thread_ts` | `thread_ts` is missing. |
| `not_agent_app` | The app must be set up as an agent; turn on the Agent feature in the app settings at `https://api.slack.com/apps`. |
| `static_prompts_configured` | Without `thread_ts`, suggested prompts cannot be set dynamically while static ones are configured; remove them from the app configuration. |

## Notes

- Up to four prompts, each with `title` and `message`, plus an optional `title` for the whole list.
- Use `thread_ts` only in the legacy assistant messaging experience; for agent apps, including it makes the call fail silently. The manifest shows which you have (`assistant_view` or `agent_view`).
- In the default Agent messaging experience, prompts appear at the top of the Messages tab, not inside threads, so frequent users may need to scroll up to see them.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [assistant methods](./README.md)
- [Scopes](../../scopes/README.md)
