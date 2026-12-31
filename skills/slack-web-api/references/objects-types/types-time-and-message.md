---
source:
  - https://docs.slack.dev/reference/types/timestamp-type
  - https://docs.slack.dev/reference/types/date-type
  - https://docs.slack.dev/reference/types/message_ts-type
  - https://docs.slack.dev/reference/types/message_context-type
---

# Time and message types

`timestamp`, `date`, `message_ts` and `message_context` parameter types.

## Signature / Usage

```json
// ...
"input_parameters": {
  "message_ts": {
  "type": "slack#/types/message_ts",
  "description": "The ts value of a message"
  }
}
// ...
```

Reply in a thread to a message sent by an earlier step:

```javascript
// Send a message to channel with ID C123456
const msgStep = GreetingWorkflow.addStep(Schema.slack.functions.SendMessage, {
  channel_id: "C123456",
  message: "This is a message to the channel.",
});

// Send a message as an in-thread reply to the above message by passing
// the outputs' message_context property
GreetingWorkflow.addStep(Schema.slack.functions.ReplyInThread, {
  message_context: msgStep.outputs.message_context,
  message: "This is a threaded reply to the above message.",
});
```

Trigger input filled with the trigger time:

```javascript
// ...
inputs: {
  currentTime: {
    value: "{{data.trigger_ts}}",
    type: Schema.slack.types.timestamp,
  },
},
// ...
```

## Options / Props

| Type string | SDK constant | Extra properties |
| --- | --- | --- |
| `slack#/types/timestamp` | `Schema.slack.types.timestamp` | `choices` |
| `slack#/types/date` | `Schema.slack.types.date` | `choices` |
| `slack#/types/message_ts` | `Schema.slack.types.message_ts` | — |
| `slack#/types/message_context` | — | See below |

All also take `type`, `title`, `description`, `hint`, `default`, `examples`; see [primitive types](./types-primitive.md).

### `message_context` members

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `message_ts` | `Schema.slack.types.message_ts` | Required | Hash/timestamp identifying the message |
| `channel_id` | `Schema.slack.types.channel_id` | Optional | Channel of the message |

## Notes

- `message_context` is the target of the `ReplyInThread` Slack function. You can build it yourself or read single members such as `outputs.message_context.message_ts`.

## Related

- [Slack ID types](./types-slack-ids.md)
- [ReplyInThread](https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/reply_in_thread)
- [SendMessage](https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/send_message)
