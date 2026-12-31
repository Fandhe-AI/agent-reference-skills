---
source: https://docs.slack.dev/ai/developing-agents
---

# Developing an agent

Setup and input side of the agent loop (receive, reason, call tools, render): features, events, prompts, loading state, context and titles.

## Signature / Usage

Suggested prompts, shown at the top of the Messages tab (`assistant.threads.setSuggestedPrompts`):

```json
{
   "channel_id": "D123ABC456",
   "thread_ts": "1724264405.531769",
   "title": "Welcome. What can I do for you?",
   "prompts": [
         {
            "title": "Explain what Slack stands for",
            "message": "What does Slack stand for?"
          }
   ]
}
```

Loading indicator (`agents.sessions.setStatus`); send it as soon as a user message arrives:

```json
{
   "status": "processing",
   "channel_id": "D324567865",
   "thread_ts": "1724264405.531769"
}
```

Bolt for Python, inside an `Assistant` user-message handler:

```python
set_status(
    status="thinking...",
    loading_messages=[
        "Untangling the internet cables…",
        "Consulting the office goldfish…",
        "Convincing the AI to stop overthinking…",
    ],
)
```

Bolt for JavaScript, naming the thread inside `userMessage`:

```js
await setTitle(message.text);
```

Thread rename without Bolt (`agents.sessions.rename`):

```json
{
   "title": "Holidays this year",
   "channel_id": "D123ABC456",
   "thread_ts": "1786543.345678"
}
```

The `context` object carried by context events:

```json
"context": {
    "entities": [
        {
            "type": "slack#/types/channel_id",
            "value": "C123ABC456",
            "team_id": "T123ABC456"
        }
    ]
}
```

## Options / Props

| Item | Purpose |
| --- | --- |
| Agents feature, `assistant:write` scope | Enables agent features such as the top-nav entry point and the agent label |
| `app_context_changed` | What the user is viewing (channel, DM, thread, canvas, list); `entities` is ordered by relevance |
| `agent_session_stopped` | Needed for the stop button |
| `agent_session_title_changed` | User renamed a thread |
| `app_home_opened` with `tab` = `"messages"` | User opened the DM with the app |
| `message.im` | User sent a message, typed or from a suggested prompt |
| `conversations.replies` | Fetch earlier thread messages for the LLM prompt |

## Notes

- Some AI features need a paid plan even though the settings appear on every plan; the Developer Program offers a free sandbox.
- On first contact, send a welcome with a call to action, using an [interactive element](https://docs.slack.dev/messaging/creating-interactive-messages) or link for sign-in, account connection, terms or code of conduct.
- Reply directly or in thread with `thread_ts`. Setting `processing` on a thread opens it, so only do that if you will reply there. `thread_ts` also identifies stored thread state.
- `agents.sessions.setStatus` has no custom loading messages. Bolt `setStatus` with `loading_messages` wraps the legacy `assistant.threads.setStatus`, which still works through the [compatibility bridge](./migrating-to-agent-messaging.md).
- With `app_context_changed` subscribed, `message.im` carries `app_context` and `app_home_opened` carries it as `context`. With no entities, `app_context_changed` sends `"context": {}` and the other two omit it. The `agent_view` manifest feature must be enabled.
- Offer feedback on every message (`context_actions` with `feedback_buttons`, or `reaction_added` events), and consider a modal for poor ratings. See [Agent responses](./agent-responses.md).
- Slack groups conversations into threads in a timeline above the composer; the title shows in the thread header.
- Whether to answer channel @-mentions is your choice.
- The source's sample payloads for onboarding and suggested prompts are not strictly valid JSON (two top-level objects; trailing commas). The prompts sample above is shortened and has the trailing commas removed.

## Related

- [Agent responses](./agent-responses.md)
- [Agent sessions](./agent-sessions.md)
- [Managing context](./agent-context-management.md)
- [`assistant.threads.setSuggestedPrompts`](https://docs.slack.dev/reference/methods/assistant.threads.setsuggestedprompts)
