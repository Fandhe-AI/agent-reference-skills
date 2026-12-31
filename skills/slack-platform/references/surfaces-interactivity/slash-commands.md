---
source: https://docs.slack.dev/interactivity/implementing-slash-commands
---

# Slash commands

Text commands typed in the composer that POST a payload to the app's Request URL.

## Signature / Usage

Payload for `/weather 94070` (form-encoded; verification `token` omitted here):

```http
&team_id=T0001
&team_domain=example
&enterprise_id=E0001
&enterprise_name=Globular%20Construct%20Inc
&channel_id=C2147483705
&channel_name=test
&user_id=U2147483697
&user_name=Steve
&command=/weather
&text=94070
&response_url=https://hooks.slack.com/commands/1234/5678
&trigger_id=13345224609.738474920.8088930838d88f008e0
&api_app_id=A123456
```

Immediate reply in the HTTP 200 body (`Content-type: application/json`):

```json
{
    "response_type": "in_channel",
    "text": "It's 80 degrees right now."
}
```

Errors are reported in a message while still returning HTTP 200:

```json
{
  "response_type": "ephemeral",
  "text": "Sorry, slash commando, that didn't work. Please try again."
}
```

## Options / Props

| Command setting | Description |
| --- | --- |
| Command | The string users type |
| Request URL | Receives the POST; HTTPS, no self-signed certificates for distributed apps |
| Short Description | What it does |
| Usage Hint | Parameters shown in autocomplete |
| Escape channels, users, and links | Sends `<@U…>`, `<#C…\|name>` and bracketed URLs instead of plain names |

| Payload field | Meaning |
| --- | --- |
| `command`, `text` | Command and everything after the first space |
| `response_url` | Temporary webhook for later messages |
| `trigger_id` | Short-lived ID to open a modal |
| `user_id` | Invoking user; `user_name` is deprecated |
| `team_id`, `enterprise_id`, `channel_id` | Context; rely on IDs, not `*_name` |
| `api_app_id` | App ID, useful across apps or environments |
| `token` | Deprecated verification token; use signing secrets |

## Notes

- Acknowledge within 3000 ms or the user gets `operation_timeout`. An empty 200 is valid; `{"response_type": "in_channel"}` echoes the user's command into the channel.
- `response_type` defaults to `ephemeral`; with `in_channel` both the command and the reply are visible. State it explicitly.
- Verify every request's signature ([verifying requests](https://docs.slack.dev/authentication/verifying-requests-from-slack)). Distributed apps also receive occasional `ssl_check=1` POSTs; just acknowledge them.
- Developer-created commands cannot be run in message threads (only built-in and Giphy commands can), and so not in split view.
- Names are not namespaced; the most recently installed app wins a clash. Offer a `help` subcommand.
- On Enterprise Grid with the app installed on several workspaces, users are asked which workspace to use when they run a command from a multi-workspace channel or a DM.
- The source's error section calls the message response URL `request_url`; the payload field is `response_url`.

## Related

- [Handling interactions](./user-interaction.md)
- [Modals](./modals.md)
- [Design guidelines](./design-guidelines.md)
