---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/web
  - https://docs.slack.dev/reference/methods/chat.startStream
  - https://docs.slack.dev/tools/python-slack-sdk/reference/web
---

# Stream a reply with chat.startStream

Send an LLM response incrementally with `chat.startStream`, `chat.appendStream` and `chat.stopStream`.

All examples are from <https://docs.slack.dev/tools/python-slack-sdk/web>. Start the stream:

Adapted (not in the official docs): `event.get` is corrected to `message.get`, because the handler receives `message`.

```python
# Example: Stream a response to any message
@app.message()
def handle_message(message, client):
    channel_id = message.get("channel")
    team_id = message.get("team")
    thread_ts = message.get("thread_ts") or message.get("ts")
    user_id = message.get("user")
    
    # Start a new message stream
    stream_response = client.chat_startStream(
        channel=channel_id,
        recipient_team_id=team_id,
        recipient_user_id=user_id,
        thread_ts=thread_ts,
    )
    stream_ts = stream_response["ts"]
```

Append text:

```python
# continued from above
    for event in returned_message:
        if event.type == "response.output_text.delta":
            client.chat_appendStream(
                channel=channel_id, 
                ts=stream_ts, 
                markdown_text=f"{event.delta}"
            )
        else:
            continue
```

Stop the stream:

```python
# continued from above
    client.chat_stopStream(
        channel=channel_id, 
        ts=stream_ts
    )
```

The `chat_stream()` helper (excerpt from the Assistant template app):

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

## Notes

- Fixed in the first example: the official handler reads `event`, which it never receives.
- `app` is a Bolt app and `returned_message` stands for your LLM stream. `create_feedback_block()` is your own function returning blocks; the source page defines one with feedback buttons.
- Requires `chat:write`. The message handler also needs a subscription to the matching bot event with its history scope: `message.channels` (`channels:history`), `message.groups` (`groups:history`), `message.im` (`im:history`) or `message.mpim` (`mpim:history`).
- `recipient_user_id` and `recipient_team_id` are required when streaming to channels.
- A stream stays open for up to 10 minutes and holds at most 12,000 characters of markdown text across all calls (`msg_too_long`).
- Do not mix `markdown_text` and `chunks` within one stream (`streaming_mode_mismatch`). The helper's `buffer_size` (default 256) reduces the number of API calls, which helps avoid rate limits.
