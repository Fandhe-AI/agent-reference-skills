---
source: https://docs.slack.dev/tools/python-slack-sdk/web
---

# Web client: streaming messages

Stream an app reply chunk by chunk, as AI chatbots do, with the `chat_stream()` helper or the three stream methods.

## Signature / Usage

(excerpt: `client`, `channel_id`, `team_id`, `user_id` and `thread_ts` come from your handler, `returned_message` from the model provider, `create_feedback_block` is defined under Feedback buttons)

```python
streamer = client.chat_stream(
    channel=channel_id,
    recipient_team_id=team_id,
    recipient_user_id=user_id,
    thread_ts=thread_ts,
)

# Loop over OpenAI response stream
# https://platform.openai.com/docs/api-reference/responses/create
for event in returned_message:
    if event.type == "response.output_text.delta":
        streamer.append(markdown_text=f"{event.delta}")
    else:
        continue

feedback_block = create_feedback_block()
streamer.stop(blocks=feedback_block)
```

### Low-level calls

(excerpt: `client`, `channel_id`, `team_id`, `user_id` and `thread_ts` come from your handler, `returned_message` from the model provider)

```python
stream_response = client.chat_startStream(
    channel=channel_id,
    recipient_team_id=team_id,
    recipient_user_id=user_id,
    thread_ts=thread_ts,
)
stream_ts = stream_response["ts"]

for event in returned_message:
    if event.type == "response.output_text.delta":
        client.chat_appendStream(
            channel=channel_id,
            ts=stream_ts,
            markdown_text=f"{event.delta}"
        )

client.chat_stopStream(
    channel=channel_id, 
    ts=stream_ts
)
```

### Feedback buttons

(excerpt: import `List` from `typing`, and `Block`, `ContextActionsBlock`, `FeedbackButtonsElement` and `FeedbackButtonObject` from `slack_sdk.models.blocks`)

```python
def create_feedback_block() -> List[Block]:
    blocks: List[Block] = [
        ContextActionsBlock(
            elements=[
                FeedbackButtonsElement(
                    action_id="feedback",
                    positive_button=FeedbackButtonObject(
                        text="Good Response",
                        accessibility_label="Submit positive feedback on this response",
                        value="good-feedback",
                    ),
                    negative_button=FeedbackButtonObject(
                        text="Bad Response",
                        accessibility_label="Submit negative feedback on this response",
                        value="bad-feedback",
                    ),
                )
            ]
        )
    ]
    return blocks
```

## Options / Props

| Method | Role |
| --- | --- |
| `chat_startStream` | Opens the stream; its response `ts` identifies the message |
| `chat_appendStream` | Adds `markdown_text` to that `ts` |
| `chat_stopStream` | Ends the stream; accepts `blocks` |
| `chat_stream` | Helper returning an object with `append` and `stop` |

## Notes

- Pressing a thumbs up or down button sends an action to the app.
- The chunk loop depends on the model provider; the OpenAI event shape above is only an example.
- Source defect: the source's start-stream handler is declared as `handle_message(message, client)` but reads `event.get(...)`, and `event` is not defined there. Take the IDs from your handler's payload.
- Methods: [`chat.startStream`](https://docs.slack.dev/reference/methods/chat.startStream), [`chat.appendStream`](https://docs.slack.dev/reference/methods/chat.appendStream), [`chat.stopStream`](https://docs.slack.dev/reference/methods/chat.stopStream).
- Class reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/web](https://docs.slack.dev/tools/python-slack-sdk/reference/web).

## Related

- [Messages and reactions](./web-client-messages.md)
