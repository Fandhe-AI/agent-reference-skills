---
source: https://docs.slack.dev/ai/agent-sessions
---

# Agent sessions

Thread-scoped sessions that carry a status, a title and a stop button for an agent conversation in a channel or DM.

## Signature / Usage

```json
{
  "channel_id": "C123ABC",
  "thread_ts": "1717171717.123456",
  "status": "processing",
  "title": "Scuba diving research",
  "icon_emoji": ":robot_face:",
  "username": "Custom Agent Name"
}
```

Stream into a channel, then end the stream waiting for the user:

```json
{
  "channel": "C123ABC",
  "thread_ts": "1717171717.123456",
  "recipient_user_id": "U123ABC456",
  "recipient_team_id": "T123ABC456",
  "markdown_text": "I'll research scuba diving and create a canvas for you..."
}
```

```json
{
  "channel": "C123ABC",
  "ts": "1717171717.654321",
  "markdown_text": "What is the intended audience? Experienced diver or newbie?",
  "session_status": "suspended"
}
```

Events:

```json
{
  "channel": "C123ABC456",
  "event_ts": "1783536983.783769",
  "streaming_message_ts": ["1782234987.693923"],
  "thread_ts": "1782234671.392669",
  "type": "agent_session_stopped",
  "user": "U123ABC456"
}
```

```json
{
  "channel": "C123ABC456",
  "event_ts": "1783536983.783769",
  "previous_title": "Scuba diving research",
  "team_id": "T123ABC456",
  "thread_ts": "1782234671.392669",
  "title": "Bora Bora trip prep",
  "type": "agent_session_title_changed",
  "user": "U123ABC456"
}
```

## Options / Props

| Method | Effect |
| --- | --- |
| `agents.sessions.setStatus` | Sets the status; creates the session if missing |
| `agents.sessions.rename` | Changes the title |

| Status | Meaning |
| --- | --- |
| `processing` | "Working..." UX; stop button if `agent_session_stopped` is subscribed |
| `active` | Ready for the next prompt |
| `suspended` | Waiting for user input |
| `closed` | Conversation finished |

## Notes

- Only apps declared as agents can create sessions; declaring adds `assistant:write`. `chat:write` is required to manage thread sessions.
- `processing` times out to `active` after one hour; sending `processing` again restarts the timer.
- `title` is optional at creation. `setStatus` takes no custom loading message.
- `icon_emoji`, `icon_url` and `username` need `chat:write.customize`. They persist when omitted or all `null`, but setting any one replaces the whole set. They affect only the loading UX and session surface; set them on `chat.postMessage` / `chat.startStream` for messages.
- `chat.startStream` creates a session if needed and sets `processing`; `recipient_user_id` and `recipient_team_id` are required in channels. A session created this way takes the thread root author as `initiator_user_id`.
- `chat.stopStream` `session_status` defaults to `active`; a timed-out stream also becomes `active`.
- Without streaming methods there is no implicit state handling: manage status and title yourself.
- Without the stop subscription users see a non-interactive loader, and `setStatus` returns a `missing_agent_session_stopped_event_subscription` warning.
- On stop, halt work for that channel and thread, clean up, confirm to the user, and move the status off `processing` yourself. `streaming_message_ts` is empty if no stream was active. `team_id` is on the `event_callback` envelope.
- `previous_title` is omitted if there was none; `enterprise_id` appears for org-level installs.
- Users are subscribed by initiating a session or joining its thread; they can pin, rename and archive. Everyone in the channel can see status and title and can rename.
- These methods replace `assistant.threads.setStatus` / `setTitle`; see [migration](./migrating-to-agent-messaging.md).

## Related

- [Agent responses](./agent-responses.md)
- [`agents.sessions.setStatus`](https://docs.slack.dev/reference/methods/agents.sessions.setstatus)
- [`agent_session_stopped`](https://docs.slack.dev/reference/events/agent_session_stopped)
