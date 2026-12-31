---
source: https://docs.slack.dev/reference/events/agent_session_stopped
---

# agent_session_stopped

Fires when a user presses the native stop button on an agent session.

## Signature / Usage

```json
{
  "channel": "C0123ABC456",
  "event_ts": "1783536983.783769",
  "streaming_message_ts": ["1782234987.693923"],
  "thread_ts": "1782234671.392669",
  "type": "agent_session_stopped",
  "user": "U123ABC456"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `chat:write` |
| Delivered by | Events |

## Notes

- The button appears while the session status is `processing`. Without a subscription, `agents.sessions.setStatus` returns the warning `missing_agent_session_stopped_event_subscription` and users get a non-interactive loading indicator.
- On receipt, halt work for that channel and thread, clean up, and tell the user it stopped.
- Slack does not change the status itself: move the session out of `processing` with `agents.sessions.setStatus` or `chat.stopStream`.
- `streaming_message_ts` lists the timestamps of your app's streaming messages that Slack stopped. It is empty if no stream was active; still stop any non-streaming work.
- `team_id` is on the outer `event_callback` envelope, not inside the event.
- The example shows only the inner `event` object, without the Events API wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
