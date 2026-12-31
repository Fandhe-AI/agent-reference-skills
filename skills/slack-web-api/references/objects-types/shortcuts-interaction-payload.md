---
source: https://docs.slack.dev/reference/interaction-payloads/shortcuts-interaction-payload
---

# Shortcuts interaction payloads

Delivered when a user runs a global or message shortcut that your app created.

## Signature / Usage

Global shortcut:

```json
{
    "type": "shortcut",
    "token": "XXXXXXXXXXXXX",
    "action_ts": "1581106241.371594",
    "team": {
        "id": "TXXXXXXXX",
        "domain": "shortcuts-test"
    },
    "user": {
        "id": "UXXXXXXXXXX",
        "username": "aman",
        "team_id": "TXXXXXXXX"
    },
    "callback_id": "shortcut_create_task",
    "trigger_id": "944799105734.773906753841.38b5894552bdd4a780554ee59d1f3638"
}
```

Message shortcut (token and `response_url` omitted):

```json
{
    "callback_id": "chirp_message",
    "type": "message_action",
    "trigger_id": "13345224609.8534564800.6f8ab1f53e13d0cd15f96106292d5536",
    "team": {
        "id": "T0MJRM1A7",
        "domain": "pandamonium"
    },
    "channel": {
        "id": "D0LFFBKLZ",
        "name": "cats"
    },
    "user": {
        "id": "U0D15K92L",
        "name": "dr_maomao"
    },
    "message": {
        "type": "message",
        "user": "U0MJRG1AL",
        "ts": "1516229207.000133",
        "text": "World's smallest big cat! <https://youtube.com/watch?v=W86cTIoMv2U>"
    }
}
```

## Options / Props

| Field | Description |
| --- | --- |
| `type` | `shortcut` (global) or `message_action` (message) |
| `callback_id` | ID you set when creating the shortcut |
| `trigger_id` | Temporary ID for opening modals |
| `user` | Initiating user |
| `team` | Workspace of the shortcut |
| `response_url` | Temporary webhook for replies; message shortcuts only |
| `message` | Full source message; message shortcuts only |
| `channel` | Channel of that message; message shortcuts only |
| `token` | Deprecated verification token; verify the request with the signing secret |

## Notes

- The field table above is not exhaustive.
- To reply to a global shortcut, use a modal `response_url`: [Modals](https://docs.slack.dev/surfaces/modals#modal_response_url).

## Related

- [Interaction payloads overview](./interaction-payloads.md)
- [Implementing shortcuts](https://docs.slack.dev/interactivity/implementing-shortcuts)
- [Verifying requests from Slack](https://docs.slack.dev/authentication/verifying-requests-from-slack)
