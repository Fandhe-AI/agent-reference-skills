---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/slash-commands
---

# Slash commands

`app.command` handles command invocations by exact name or regular expression.

## Signature / Usage

```java
app.command("/echo", (req, ctx) -> {
  String commandArgText = req.getPayload().getText();
  String channelId = req.getPayload().getChannelId();
  String channelName = req.getPayload().getChannelName();
  String text = "You said " + commandArgText + " at <#" + channelId + "|" + channelName + ">";
  return ctx.ack(text); // respond with 200 OK
});
```

Reply via `response_url`:

```java
app.command("/echo", (req, ctx) -> {
  String text = buildMessage(req);
  ctx.respond(text); // perform an HTTP request
  return ctx.ack(); // respond with 200 OK
});
```

## Notes

- Call `ack()` within 3 seconds or the user sees a timeout error.
- An empty acknowledgment posts nothing. When posting through `response_url`, use `ctx.ack()` with no argument plus `ctx.respond()`, which may also run after the ack.
- App settings: **Features** → **Slash Commands** → **Create New Command**; request URL `https://{your domain here}/slack/events` (not needed for Socket Mode).

## Related

- [App basics](./app-basics.md)
- [Composing messages](./composing-messages.md)
