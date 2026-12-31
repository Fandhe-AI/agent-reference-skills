---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/adding-agent-features
  - https://docs.slack.dev/tools/bolt-python/concepts/using-the-assistant-class
  - https://docs.slack.dev/tools/bolt-python/tutorial/ai-chatbot
---

# Agent features and the Assistant class

Status, streaming, suggested prompts and feedback for agent apps; `Assistant` serves the side-panel experience.

## Signature / Usage

`agent_view` (default): prompts when the Messages tab opens. Excerpt: define `SUGGESTED_PROMPTS` and register the function for `app_home_opened`.

```python
def handle_app_home_opened(
    client: WebClient, event: dict, context: BoltContext, logger: Logger
):
    try:
        if event.get("tab") == "messages":
            client.assistant_threads_setSuggestedPrompts(
                channel_id=event["channel"],
                title="How can I help you today?",
                prompts=SUGGESTED_PROMPTS,
            )
            return
    except Exception as e:
        logger.exception(f"Failed to handle app_home_opened: {e}")
```

Status, streamed answer and feedback buttons (excerpt from inside a listener):

```python
set_status(
    status="Thinking...",
    loading_messages=[
        "Teaching the hamsters to type faster…",
        "Untangling the internet cables…",
    ],
)

streamer = say_stream()
streamer.append(markdown_text=result.output)
feedback_blocks = build_feedback_blocks()
streamer.stop(blocks=feedback_blocks)
```

`Assistant` middleware (`assistant_view`):

```python
assistant = Assistant()

@assistant.thread_started
def start_assistant_thread(say: Say):
    say("How can I help you?")

@assistant.user_message
def respond_in_assistant_thread(
    client: WebClient,
    context: BoltContext,
    say: Say,
):
    replies = client.conversations_replies(
        channel=context.channel_id,
        ts=context.thread_ts,
        oldest=context.thread_ts,
        limit=10,
    )

app.use(assistant)
```

Persisting thread context elsewhere:

```python
from slack_bolt import FileAssistantThreadContextStore
assistant = Assistant(thread_context_store=FileAssistantThreadContextStore())
```

Start of a summary step from the chatbot tutorial; the part that generates the summary and calls `complete()` is not shown:

Adapted (not in the official docs): `fail()` receives the exception as a string.

```python
def handle_summary_function_callback(
    ack: Ack, inputs: dict, fail: Fail, logger: Logger, client: WebClient, complete: Complete
):
    ack()
    try:
        user_context = inputs["user_context"]
        channel_id = inputs["channel_id"]
        history = client.conversations_history(channel=channel_id, limit=10)["messages"]
    except Exception as e:
        logger.exception(e)
        fail(str(e))
```

## Options / Props

| Experience | Where chats happen | Trigger for prompts |
| --- | --- | --- |
| `agent_view` (default; only one for new apps) | Messages tab | `app_home_opened` with `event["tab"] == "messages"` |
| `assistant_view` (legacy) | Chat and History tabs | `assistant_thread_started` |

| `Assistant` decorator | Event |
| --- | --- |
| `thread_started` | `assistant_thread_started` |
| `user_message` | `message.im` |
| `bot_message` | the bot's own messages |

| `Assistant` setup | Values |
| --- | --- |
| Scopes | `assistant:write`, `chat:write`, `im:history` |
| Events | `assistant_thread_started`, `assistant_thread_context_changed`, `message.im` |

## Notes

- Some Assistant features need a paid plan. Existing `assistant_view` apps should migrate to the agent experience.
- `message.im` carries no thread context. The default store keeps it in message metadata on the app's first reply and reads it back via `conversations.history` (extra API calls).
- A custom store must provide `find` and `save`; inherit `AssistantThreadContextStore`. The file-based store is not for production.
- On errors in `user_message`, still send a reply, or the "typing" status stays and blocks the user.
- To process your own bot posts, set `ignoring_self_assistant_message_events_enabled=False` and add `@assistant.bot_message`; guard against loops.
- The Support Agent sample can reach the Slack MCP server only when run over HTTP with OAuth.
- The chatbot tutorial's bot must be a member of the channel it summarizes.
- Corrected from the official docs: the summary step passes an exception object to `fail()`, whose `error` argument is a `str` ([Fail reference](https://docs.slack.dev/tools/bolt-python/reference/context/fail)).
- Source issues: the Assistant guide uses JavaScript-style names (`threadContextStore`, `DefaultThreadContextStore`); the tutorial writes the command as `\ask-bolty` and elsewhere as `/ask-bolty`.

## Related

- [Events and messages](./events-and-messages.md)
- [Listener arguments](./listener-arguments.md)
- [Custom steps](./custom-steps.md)
