---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/modals
---

# Modals

Open modals with a `trigger_id`, then handle `block_actions`, `view_submission` and `view_closed`.

## Signature / Usage

Build a view with the DSL:

```java
View buildView() {
  return view(view -> view
    .callbackId("meeting-arrangement")
    .type("modal")
    .notifyOnClose(true)
    .title(viewTitle(title -> title.type("plain_text").text("Meeting Arrangement").emoji(true)))
    .submit(viewSubmit(submit -> submit.type("plain_text").text("Submit").emoji(true)))
    .close(viewClose(close -> close.type("plain_text").text("Cancel").emoji(true)))
    .blocks(asBlocks(
      input(input -> input
        .blockId("agenda-block")
        .element(plainTextInput(pti -> pti.actionId("agenda-action").multiline(true)))
        .label(plainText(pt -> pt.text("Detailed Agenda").emoji(true)))
      )
    ))
  );
}
```

Open it:

```java
app.command("/meeting", (req, ctx) -> {
  ViewsOpenResponse viewsOpenRes = ctx.client().viewsOpen(r -> r
    .triggerId(ctx.getTriggerId())
    .view(buildView()));
  if (viewsOpenRes.isOk()) return ctx.ack();
  else return Response.builder().statusCode(500).body(viewsOpenRes.getError()).build();
});
```

Update from a block action inside the modal:

```java
  ViewsUpdateResponse viewsUpdateResp = ctx.client().viewsUpdate(r -> r
    .viewId(currentView.getId())
    .hash(currentView.getHash())
    .view(viewForTheCategory)
  );
```

Validate a submission:

```java
app.viewSubmission("meeting-arrangement", (req, ctx) -> {
  String privateMetadata = req.getPayload().getView().getPrivateMetadata();
  Map<String, Map<String, ViewState.Value>> stateValues = req.getPayload().getView().getState().getValues();
  String agenda = stateValues.get("agenda-block").get("agenda-action").getValue();
  Map<String, String> errors = new HashMap<>();
  if (agenda.length() <= 10) {
    errors.put("agenda-block", "Agenda needs to be longer than 10 characters.");
  }
  if (!errors.isEmpty()) {
    return ctx.ack(r -> r.responseAction("errors").errors(errors));
  } else {
    return ctx.ack();
  }
});
```

Replace or stack views, and handle cancel:

```java
ctx.ack(r -> r.responseAction("update").view(renewedView));
ctx.ack(r -> r.responseAction("push").view(newViewInStack));
```

```java
app.viewClosed("meeting-arrangement", (req, ctx) -> {
  return ctx.ack();
});
```

Let the user choose where to post afterwards:

Adapted (not in the official docs): moved the select from a section accessory into an `input` block (excerpt of the view's blocks).

```java
    input(i -> i
      .blockId("notification-block")
      .label(plainText("The channel we'll post the result"))
      .element(conversationsSelect(conv -> conv
        .actionId("notification_conv_id")
        .responseUrlEnabled(true)
        .defaultToCurrentConversation(true)
      ))
    )
```

## Options / Props

| Item | Behaviour |
| --- | --- |
| Empty `ack()` on submission | Closes only the current modal |
| `response_action` | `errors`, `update`, `push` or `clear`; `update` and `push` also need `view` |
| `private_metadata` | One string, at most 3000 characters; serialize multiple values (for example with `JsonOps.toJsonString`) |
| `notify_on_close` | Must be `true` to get `view_closed` |
| `trigger_id` | Required to open; `req.getPayload().getTriggerId()` or `ctx.getTriggerId()`, present only for payloads that carry it |

## Notes

- Acknowledge every request within 3 seconds.
- On submission, `view.state.values` (keyed by `block_id` then `action_id`) holds every stateful element of the view, including selects in `section` or `actions` blocks, not just `input` blocks.
- Separately, using an element in a `section` or `actions` block sends a `block_actions` request right away; an `input` block does so only with `dispatch_action` set to `true`.
- Corrected from the official docs: the Java guide limits `view.state.values` to `input` blocks, but the [payload reference](https://docs.slack.dev/reference/interaction-payloads/view-interactions-payload) covers every block with a stateful, interactive component.
- Call `views.update` / `views.push` while handling `block_actions`, not `view_submission` (use `response_action` there).
- `view_submission` has no `response_url` by default. An `input` block with `channels_select` or `conversations_select` and `"response_url_enabled": true` yields `response_urls` (`List<ResponseUrl> responseUrls`).
- `default_to_current_conversation` preselects the conversation the user was viewing.
- `viewAsString(String)` accepts view JSON as a string (handy with Kotlin raw strings). The source's Kotlin string sample lacks a comma after `private_metadata`, so it is not valid JSON as written.
- App settings: enable **Interactivity & Shortcuts** and set the request URL (not for Socket Mode).
- Corrected from the official docs: the source puts `response_url_enabled` on a section accessory; it [only works with menus in input blocks](https://docs.slack.dev/surfaces/modals) in modals.

## Related

- [Interactive components](./interactive-components.md)
- [Composing messages](./composing-messages.md)
