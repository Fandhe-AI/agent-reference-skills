---
source: https://docs.slack.dev/reference/methods/agents.sessions.rename
---

# agents.sessions.rename

Changes the title of an agent session.

## Signature / Usage

```http
POST https://slack.com/api/agents.sessions.rename
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.sessions.rename` |
| JavaScript (Bolt) | `app.client.agents.sessions.rename` |
| Python (Bolt) | `app.client.agents_sessions_rename` |
| Java (Bolt) | `app.client().agentsSessionsRename` |

Example success response:

```json
{
  "ok": true,
  "title": "Bora Bora trip prep"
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Granular bot token with the `chat:write` scope. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `title` | string | yes | — | New session title, 1-200 characters; in a session channel the channel is renamed too. |
| `channel_id` | string | no | — | ID of the channel holding the session; required for public channels. |
| `thread_ts` | string | no | — | Thread root message timestamp (max 32 characters). Required for thread sessions in regular channels and DMs; must be left out for session channels. Example: `1234567890.123456`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel is nonexistent or inaccessible. |
| `feature_disabled` | Agent tasks are not enabled in this workspace. |
| `internal_error` | Renaming the session failed internally. |
| `invalid_name` | `title` cannot be used as a channel name. |
| `is_archived` | An archived channel cannot be renamed. |
| `name_taken` | The new name for the channel has already been claimed. |
| `not_authorized` | The calling app is not authorized as an agent for the session. |
| `session_not_found` | The given channel and thread have no agent session. |
| `thread_ts_not_allowed` | Session channels do not accept `thread_ts`. |
| `thread_ts_required` | Thread-based sessions in regular channels and DMs need `thread_ts`. |

## Notes

- The app has to be a member of `channel_id`.
- Lifecycle status is set separately with `agents.sessions.setStatus`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
