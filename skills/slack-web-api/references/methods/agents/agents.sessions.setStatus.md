---
source: https://docs.slack.dev/reference/methods/agents.sessions.setStatus
---

# agents.sessions.setStatus

Sets the lifecycle status of an agent session, and creates the session when none exists.

## Signature / Usage

```http
POST https://slack.com/api/agents.sessions.setStatus
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.sessions.setStatus` |
| JavaScript (Bolt) | `app.client.agents.sessions.setStatus` |
| Python (Bolt) | `app.client.agents_sessions_setStatus` |
| Java (Bolt) | `app.client().agentsSessionsSetStatus` |

Example success response:

```json
{
  "ok": true,
  "status": "processing",
  "agent_status": "processing",
  "title": "Scuba diving research"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `chat:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Granular bot token with the `chat:write` scope. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `status` | string | yes | — | Lifecycle status to apply. Values: `active`, `processing`, `suspended`, `closed`. |
| `channel_id` | string | no | — | ID of the channel holding the session; required for public channels. |
| `thread_ts` | string | no | — | Thread root message timestamp (max 32 characters). Required for thread sessions in regular channels and DMs; must be left out for session channels. Example: `1234567890.123456`. |
| `title` | string | no | — | Session title, up to 200 characters; used only at creation and ignored for existing sessions (rename with `agents.sessions.rename`). |
| `initiator_user_id` | string | no | — | User who started the session; must be a channel member. Applied only at creation. |
| `icon_emoji` | string | no | — | Emoji for the agent icon (max 100), winning over `icon_url`. Persists across calls until replaced or cleared (conditions in Notes). Needs `chat:write.customize`. |
| `icon_url` | string | no | — | Image URL for the agent icon (max 2048). Persists across calls until replaced or cleared (conditions in Notes). Needs `chat:write.customize`. |
| `username` | string | no | — | Agent display name override (max 200). Persists across calls until replaced or cleared (conditions in Notes). Needs `chat:write.customize`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel is nonexistent or inaccessible. |
| `feature_disabled` | Agent tasks are not enabled in this workspace. |
| `internal_error` | Updating the session failed internally. |
| `invalid_status` | `status` must be an agent session status: `active`, `processing`, `suspended`, or `closed`. |
| `not_authorized` | The caller does not belong to the channel. |
| `thread_ts_not_allowed` | Session channels do not accept `thread_ts`; the channel-level session updates automatically. |
| `thread_ts_required` | Thread-based sessions in regular channels and DMs need `thread_ts`. |
| `user_not_found` | `initiator_user_id` does not exist or cannot be accessed. |

### Warnings

| Code | Meaning |
| --- | --- |
| `missing_agent_session_stopped_event_subscription` | Subscribe the app to the `agent_session_stopped` event so Slack can deliver stop requests for the agent session. |

## Notes

- The app must belong to `channel_id`. In a code channel the channel itself is the session, so omit `thread_ts`. New channels start `active`; `closed` does not archive (use `agents.conversations.archive`).
- `processing` = working (shows a loading UX, plus a stop button if subscribed to `agent_session_stopped`); `active` = ready for the next prompt; `suspended` = blocked on the user (question, decision, tool approval); `closed` = will not respond again. Waiting for an answer is `suspended`.
- The response `status` is session-wide across agents, ranked `suspended` > `processing` > `active` > `closed`; `agent_status` is what your call wrote, so they can differ.
- `title` and `initiator_user_id` apply only on creation.
- `icon_emoji`, `icon_url` and `username` are stored as one set. A call that omits all three, or passes `null` for all three, keeps the stored set. A call that sets at least one replaces the whole set, so the ones left out are cleared. The argument descriptions of the official page also say that `null` clears a value, without saying what a `null` does when nothing else is set; to clear one override reliably, set another one in the same call and leave this one out.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
