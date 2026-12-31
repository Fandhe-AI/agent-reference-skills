---
source: https://docs.slack.dev/reference/events/bot_added
---

# bot_added

Reports that an integration bot user was added to the workspace.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "bot_added",
    "bot": {
        "id": "B024BE7LH",
        "app_id": "A4H1JB4AZ",
        "name": "hugbot",
        "icons": {
            "image_48": "https://slack.com/path/to/hugbot_48.png"
        }
    }
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Goes to every connection in the workspace so clients can update their bot list.
- `app_id` is included when the bot belongs to a Slack app, naming that parent app.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
