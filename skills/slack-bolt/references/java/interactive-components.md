---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/interactive-components
---

# Interactive components

Block Kit element interactions in messages, modals and Home tabs are routed by `action_id`.

## Signature / Usage

```java
app.blockAction("button-action", (req, ctx) -> {
  String value = req.getPayload().getActions().get(0).getValue(); // "button's value"
  if (req.getPayload().getResponseUrl() != null) {
    ctx.respond("You've sent " + value + " by clicking the button!");
  }
  return ctx.ack();
});
```

External data source select: handle both the suggestion and the action.

```java
app.blockSuggestion("topics-action", (req, ctx) -> {
  String keyword = req.getPayload().getValue();
  List<Option> options = allOptions.stream()
    .filter(o -> ((PlainTextObject) o.getText()).getText().contains(keyword))
    .collect(toList());
  return ctx.ack(r -> r.options(options.isEmpty() ? allOptions : options));
});

app.blockAction("topics-action", (req, ctx) -> {
  return ctx.ack();
});
```

The matching element:

```json
{
  "block_id": "topics",
  "type": "section",
  "text": { "type": "mrkdwn", "text": "Select the meeting topics" },
  "accessory": {
    "action_id": "topics-action",
    "type": "multi_external_select",
    "min_query_length": 1,
    "placeholder": { "type": "plain_text", "text": "Select", "emoji": true }
  }
}
```

## Notes

- Acknowledge within 3 seconds; some requests (such as external selects) expect valid arguments to `ack()`.
- `response_url` allows up to 5 uses within 30 minutes. To post through it, call `ctx.ack()` empty and then `ctx.respond()`.
- `Option` is `com.slack.api.app_backend.interactive_components.response.Option`.
- App settings: enable **Interactivity & Shortcuts**, set the request URL (not for Socket Mode), save.
- External selects over HTTP also need **Options Load URL** (under **Select Menus** on the same page), such as `https://{your domain here}/slack/events`; Socket Mode does not.

## Related

- [Modals](./modals.md)
- [App Home](./app-home.md)
- [Composing messages](./composing-messages.md)
