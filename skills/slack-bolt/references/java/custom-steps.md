---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/custom-steps
---

# Custom steps

`app.function` serves a custom step used in Workflow Builder, matched by its `callback_id`.

## Signature / Usage

Adapted (not in the official docs): the step fails when `chat.postMessage` returns `ok: false`, and the inner `catch` logs `ex`.

```java
app.function("sample_function", (req, ctx) -> {
  app.executorService().submit(() -> {
    try {
      String userId = req.getEvent().getInputs().get("user_id").asString();
      ChatPostMessageResponse response = ctx.client().chatPostMessage(r -> r
        .channel(userId) // sending a DM
        .text("Hi! Thank you for submitting the request! We'll let you know once the processing completes.")
      );
      if (!response.isOk()) {
        ctx.fail("chat.postMessage failed: " + response.getError());
        return;
      }
      Map<String, Object> outputs = new HashMap<String, Object>();
      outputs.put("channel_id", response.getChannel());
      outputs.put("ts", response.getTs());
      ctx.complete(outputs);
    } catch (Exception e) {
      ctx.logger.error(e.getMessage(), e);
      try {
        ctx.fail("Failed to handle 'sample_function' custom step execution (error: " + e.getMessage() + ")");
      } catch (Exception ex) {
        ctx.logger.error(ex.getMessage(), ex);
      }
    }
  });
  return ctx.ack();
});
```

Manifest entry (trimmed):

```json
"functions": {
    "sample_function": {
        "title": "Send a request",
        "description": "Send some request to the backend",
        "input_parameters": {
            "user_id": {
                "type": "slack#/types/user_id",
                "title": "User",
                "description": "Who to send it",
                "is_required": true,
                "hint": "Select a user in the workspace",
                "name": "user_id"
            }
        },
        "output_parameters": {
            "channel_id": {
                "type": "slack#/types/channel_id",
                "title": "DM ID",
                "description": "The DM ID",
                "is_required": true,
                "name": "channel_id"
            },
            "ts": {
                "type": "string",
                "title": "Message timestamp",
                "description": "Sent message timestamp",
                "is_required": true,
                "name": "ts"
            }
        }
    }
}
```

## Options / Props

| Call | Argument | Effect |
| --- | --- | --- |
| `ctx.complete(outputs)` | outputs object matching the definition | Ends the step successfully |
| `ctx.fail(error)` | string | Ends the step as failed with a reason |

## Notes

- Every execution must end with `complete` or `fail`.
- The `callback_id` has to match a function declared in the app manifest; `output_parameters` are declared there too.
- Subscribe to the `function_executed` bot event (**Event Subscriptions**, or `bot_events` in the manifest); without it `app.function` is never called. The sample also needs the `chat:write` bot scope.
- Corrected from the official docs: the source completes the step without checking `isOk()`, reporting success for a failed post, and its inner `catch` logs `e` rather than `ex`.

## Related

- [Steps from Apps (retired)](./steps-from-apps.md)
- [App basics](./app-basics.md)
