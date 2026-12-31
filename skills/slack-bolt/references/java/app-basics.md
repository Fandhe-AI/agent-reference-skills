---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/bolt-basics
---

# Bolt app basics

An `App` registers listeners for actions, commands, options requests and events, each receiving a request and a `Context`.

## Signature / Usage

Adapted (not in the official docs): the command text is read through `getPayload()`.

```java
import com.slack.api.bolt.App;

App app = new App();
app.command("/echo", (req, ctx) -> {
  return ctx.ack(req.getPayload().getText());
});
```

Acknowledge first and push slow work to Bolt's shared `ExecutorService`:

```java
app.globalShortcut("callback-id", (req, ctx) -> {
  app.executorService().submit(() -> {
    try {
      ctx.client().viewsOpen(r -> r
        .triggerId(ctx.getTriggerId())
        .view(View.builder().build())
      );
    } catch (Exception e) {
      // Error handling
    }
  });
  return ctx.ack();
});
```

Reply through `response_url`, call the Web API, or `say`:

```java
app.command("/hello", (req, ctx) -> {
  WebhookResponse result = ctx.respond(res -> res
    .responseType("ephemeral") // or "in_channel"
    .text("Hi there!") // blocks, attachments are also available
  );
  return ctx.ack(); // ack() here doesn't post a message
});
```

```java
app.command("/hello", (req, ctx) -> {
  ChatPostMessageResponse response = ctx.say(":wave: How are you?");
  return ctx.ack();
});
```

## Options / Props

Listener registration methods (IDs, names and keywords accept `String` or `Pattern`):

| Method | Matches on | Handles |
| --- | --- | --- |
| `app.command` | command name | Slash commands |
| `app.event` | `Class<Event>` | Events API bot/user events |
| `app.message` | keyword | Messages whose text matches |
| `app.blockAction` | `action_id` | Block element interactions in messages, modals, Home tabs |
| `app.blockSuggestion` | `action_id` | External select lookups (input of at least `min_query_length`) |
| `app.globalShortcut` | `callback_id` | Global shortcuts |
| `app.messageShortcut` | `callback_id` | Message menu shortcuts |
| `app.viewSubmission` | `callback_id` | Modal submissions |
| `app.viewClosed` | `callback_id` | Modal cancel (needs `notify_on_close: true`) |
| `app.function` | `callback_id` | Workflow Builder custom steps |
| `app.attachmentAction` | `callback_id` | Legacy attachment actions (messages only) |
| `app.dialogSubmission` | `callback_id` | Dialog submissions |
| `app.dialogSuggestion` | `callback_id` | Dialog `external` select options |
| `app.dialogCancellation` | `callback_id` | Dialog cancel |

## Notes

- Actions, commands and options requests must be acknowledged with `ack()`, and the result returned within 3 seconds.
- `ctx.ack()` can take text or blocks. Replies are ephemeral unless `responseType("in_channel")` is set.
- `ctx.client()` is a `MethodsClient` already holding the bot token. To act as a user, pass `.token(userToken)`; `ctx.getRequestUserToken()` needs an `InstallationService`.
- `say()` calls `chat.postMessage` for the current channel and fails where the bot is not a member (such as a user's own DM); `respond()` works in more places.
- `ctx.logger` is an SLF4J logger.
- Corrected from the official docs: the source calls `req.getText()`, which [`SlashCommandRequest`](https://github.com/slackapi/java-slack-sdk/blob/main/bolt/src/main/java/com/slack/api/bolt/request/builtin/SlashCommandRequest.java) does not have; the text is on the payload, as in the other samples of the guide.

## Related

- [Middleware](./middleware.md)
- [Slash commands](./slash-commands.md)
- [Events API](./events-api.md)
- [Interactive components](./interactive-components.md)
