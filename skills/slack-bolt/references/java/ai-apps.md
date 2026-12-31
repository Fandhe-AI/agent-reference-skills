---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/ai-apps
---

# AI apps (Assistant)

The `Assistant` middleware handles the thread events of the Agents & AI Apps feature.

## Signature / Usage

```java
App app = new App();
Assistant assistant = new Assistant(app.executorService());

assistant.threadStarted((req, ctx) -> {
  try {
    ctx.say(r -> r.text("Hi, how can I help you today?"));
    ctx.setSuggestedPrompts(Collections.singletonList(
      SuggestedPrompt.create("What does SLACK stand for?")
    ));
  } catch (Exception e) {
    ctx.logger.error("Failed to handle assistant thread started event: {e}", e);
  }
});

assistant.userMessage((req, ctx) -> {
  try {
    ctx.setStatus("is typing...");
    ctx.say(r -> r.text("Here you are!"));
  } catch (Exception e) {
    ctx.logger.error("Failed to handle assistant thread started event: {e}", e);
  }
});

app.assistant(assistant);
```

Handle file uploads and status with loading messages:

```java
assistant.userMessageWithFiles((req, ctx) -> {
    try {
        ctx.setStatus("is analyzing the files...", Arrays.asList("Reading bytes...", "Confirming hashes..."));
        ctx.say("Your files do not have any issues!");
    } catch (Exception e) {
        ctx.logger.error("Failed to handle assistant user message event: {e}", e);
    }
});
```

React to the app's own messages (for button-triggered follow-ups with metadata):

```java
App app = new App(AppConfig.builder()
  .singleTeamBotToken(System.getenv("SLACK_BOT_TOKEN"))
  .ignoringSelfAssistantMessageEventsEnabled(false)
  .build());
```

```java
        .metadata(new Message.Metadata("assistant-generate-numbers", eventPayload))
```

## Options / Props

| Requirement | Values |
| --- | --- |
| Plan | Paid (a Developer Program sandbox also works) |
| Scopes | `assistant:write`, `chat:write`, `im:history` |
| Events | `assistant_thread_started`, `assistant_thread_context_changed`, `message.im` |
| App setting | Enable **Agents & AI Apps** |

| Listener or utility | Use |
| --- | --- |
| `threadStarted` | New thread opened |
| `userMessage` / `userMessageWithFiles` | User replies, without or with files |
| `botMessage` | The app's own messages; needs `ignoringSelfAssistantMessageEventsEnabled(false)` |
| `say` / `setTitle` / `setStatus` / `setSuggestedPrompts` | Thread output; prompts also accept a builder with `title` and `prompts` |

## Notes

- `message.im` events carry no thread context. `DefaultAssistantThreadContextService` (the default) stores it as message metadata on the assistant's first reply, at the cost of extra calls (`conversations.replies`, plus `chat.update` when saving).
- For another datastore, implement `AssistantThreadContextService` (`findCurrentContext` and `saveCurrentContext`) and pass it to `new Assistant(...)`.
- Corrected from the official docs: the guide calls the two methods `get` and `save` and names `conversations.history` as the extra call ([interface](https://github.com/slackapi/java-slack-sdk/blob/v1.61.0/bolt/src/main/java/com/slack/api/bolt/service/AssistantThreadContextService.java), [default implementation](https://github.com/slackapi/java-slack-sdk/blob/v1.61.0/bolt/src/main/java/com/slack/api/bolt/service/builtin/DefaultAssistantThreadContextService.java)).
- Read context with `ctx.getThreadContext()`; its channel ID is the channel the user was in.
- Bolt ignores the app's own bot messages by default to avoid loops.
- This is the Assistant messaging experience: `assistant_view` is deprecated in February 2027. Slack recommends [migrating to Agent messaging](https://docs.slack.dev/ai/migrating-to-agent-messaging).

## Related

- [Events API](./events-api.md)
- [Socket Mode](./socket-mode.md)
