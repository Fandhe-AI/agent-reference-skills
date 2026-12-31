---
source: https://docs.slack.dev/reference/events/agent_session_title_changed
---

# agent_session_title_changed

Fires when a user renames an agent session.

## Signature / Usage

```json
{
  "channel": "C0123ABC456",
  "event_ts": "1783536983.783769",
  "previous_title": "Scuba diving research",
  "team_id": "T0123ABC456",
  "thread_ts": "1782234671.392669",
  "title": "Bora Bora trip prep",
  "type": "agent_session_title_changed",
  "user": "U123ABC456"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `chat:write` |
| Delivered by | Events |

## Notes

- Sent even when the replaced title was one the agent had set. Apps mirroring sessions in their own UI should apply the new title.
- The payload has `title` and `previous_title`; `previous_title` is absent if the session was untitled before. Org-level installs also get `enterprise_id`.
- Apps set titles with `agents.sessions.rename`.
- The example shows only the inner `event` object, without the Events API wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
