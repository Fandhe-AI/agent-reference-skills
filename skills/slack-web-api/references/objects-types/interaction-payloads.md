---
source: https://docs.slack.dev/reference/interaction-payloads
---

# Interaction payloads

Sent to your app when a user interacts with an app feature; the `type` field tells which source produced it and therefore its structure.

## Signature / Usage

Shape of the `interactivity` value usable as a function input (secret omitted):

```javascript
{
  "interactor": {
    "id": "U01AB2CDEFG",
    // ...
  },
  "interactivity_pointer": "1234567890123.4567890123456.78a90bc12d3e4f567g89h0i1j23k4l56"
}
```

## Options / Props

| `type` | Trigger | Page |
| --- | --- | --- |
| `block_actions` | Click on a Block Kit interactive component | [block_actions](./block_actions-payload.md) |
| `block_suggestion` | Use of an external data source select menu | [block_suggestion](./block_suggestion-payload.md) |
| `message_action` | App action used from the message menu | [shortcuts](./shortcuts-interaction-payload.md) |
| `view_closed` | Modal canceled | [view interactions](./view-interactions-payload.md) |
| `view_submission` | Modal submitted | [view interactions](./view-interactions-payload.md) |

## Notes

- `interactivity` carries the `interactor` (user context) and an `interactivity_pointer`; it can come from a Workflow Builder template or a previous step. Only [Slack functions](https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-slack-functions) can output it.
- Corrected from the official docs: the overview table says `message_actions`, but the shortcuts payload page and its example give the `type` value as `message_action`.

## Related

- [interactivity type](./types-interactivity-and-auth.md)
- [Handling user interaction](https://docs.slack.dev/interactivity/handling-user-interaction#payloads)
