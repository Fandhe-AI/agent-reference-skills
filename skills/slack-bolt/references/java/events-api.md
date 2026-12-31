---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/events-api
---

# Events API

Subscribe to Slack events and handle each with `app.event` or `app.message`, passing the event's Java class or a text pattern.

## Signature / Usage

```java
app.event(ReactionAddedEvent.class, (payload, ctx) -> {
  ReactionAddedEvent event = payload.getEvent();
  if (event.getReaction().equals("white_check_mark")) {
    ChatPostMessageResponse message = ctx.client().chatPostMessage(r -> r
      .channel(event.getItem().getChannel())
      .threadTs(event.getItem().getTs())
      .text("<@" + event.getUser() + "> Thank you! We greatly appreciate your efforts :two_hearts:"));
    if (!message.isOk()) {
      ctx.logger.error("chat.postMessage failed: {}", message.getError());
    }
  }
  return ctx.ack();
});
```

```java
app.message(":wave:", (payload, ctx) -> {
  ctx.say("Hello, <@" + payload.getEvent().getUser() + ">");
  return ctx.ack();
});
```

## Notes

- App settings: **Event Subscriptions** → enable events, set the request URL `https://{your app's public URL domain}/slack/events` (not for Socket Mode), add bot events, save.
- The samples need the `reaction_added` event (`reactions:read` scope) and, for `app.message`, a `message.*` event such as `message.channels` with its history scope (`channels:history`). Both reply with `chat:write`.
- Respond within 3 seconds with `ack()`, otherwise Slack may retry.
- Choose the class from `com.slack.api.model.event` that matches `event.type` (and `event.subtype` where relevant).
- Event payloads have no `response_url` and `ctx.ack()` cannot post a message; reply with `chat.postMessage` using the channel in the event.
- `app.message` also accepts a `java.util.regex.Pattern`. The source's regex sample `.*[(Java SDK)|(Bolt)|(slack\\-java\\-sdk)].*` is a character class, so it matches far more than those three names; use a group for alternation.

## Related

- [App basics](./app-basics.md)
- [App Home](./app-home.md)
