---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/shortcuts
---

# Shortcuts

Global shortcuts appear in Slack search and message shortcuts in a message's context menu.

## Signature / Usage

```java
app.globalShortcut("create-task-shortcut-callback-id", (req, ctx) -> {
  ViewsOpenResponse viewsOpenResp = ctx.client().viewsOpen(r -> r
    .triggerId(ctx.getTriggerId())
    .view(buildView()));

  return ctx.ack(); // respond with 200 OK to the request
});

app.messageShortcut("create-task-shortcut-callback-id", (req, ctx) -> {
  String userId = req.getPayload().getUser().getId();
  Message message = req.getPayload().getMessage();

  ViewsOpenResponse viewsOpenResp = ctx.client().viewsOpen(r -> r
    .triggerId(ctx.getTriggerId())
    .view(buildView(message)));
  if (!viewsOpenResp.isOk()) {
    String errorCode = viewsOpenResp.getError();
    ctx.logger.error("Failed to open a modal view for user: {} - error: {}", userId, errorCode);
    ctx.respond(":x: Failed to open a modal view because of " + errorCode);
  }

  return ctx.ack(); // respond with 200 OK to the request
});
```

## Notes

- Acknowledge within 3 seconds.
- App settings: **Interactivity & Shortcuts** → turn on, set the request URL (not for Socket Mode), add shortcuts with name, description and Callback ID, save.
- Shortcuts require the `commands` scope.
- Message shortcut payloads carry a `response_url`, usable up to 5 times within 30 minutes.
- Global shortcut payloads have no `response_url`. To reply in a channel, open a modal with `trigger_id`, let the user pick a conversation in an `input` block whose select sets `"response_url_enabled": true`, and read `response_urls` from the `view_submission` payload ([Modals](./modals.md)).
- Corrected from the official docs: the guide says the global shortcut payload itself may carry `response_urls`; the [modals page](https://docs.slack.dev/surfaces/modals) delivers them with `view_submission`.
- Raw payload `type` is `shortcut` for global and `message_action` for message shortcuts.

## Related

- [Modals](./modals.md)
- [App basics](./app-basics.md)
