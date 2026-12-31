---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/app-home
---

# App Home

Publish a per-user Home tab with `views.publish`, usually when `app_home_opened` fires.

## Signature / Usage

```java
app.event(AppHomeOpenedEvent.class, (payload, ctx) -> {
  ZonedDateTime now = ZonedDateTime.now();
  View appHomeView = view(view -> view
    .type("home")
    .blocks(asBlocks(
      section(section -> section.text(markdownText(mt -> mt.text(":wave: Hello, App Home! (Last updated: " + now + ")")))),
      image(img -> img.imageUrl("https://www.example.com/foo.png").altText("alt text for image"))
    ))
  );
  if (payload.getEvent().getView() == null) {
    ViewsPublishResponse res = ctx.client().viewsPublish(r -> r
      .userId(payload.getEvent().getUser())
      .view(appHomeView)
    );
  } else {
    ViewsPublishResponse res = ctx.client().viewsPublish(r -> r
      .userId(payload.getEvent().getUser())
      .hash(payload.getEvent().getView().getHash()) // To safeguard against potential race conditions
      .view(appHomeView)
    );
  }
  return ctx.ack();
});
```

## Notes

- App settings: **App Home** → turn on **Home Tab**; **Event Subscriptions** → subscribe the bot event `app_home_opened` (request URL not needed for Socket Mode).
- Interactions on the Home tab arrive as `block_actions` / `block_suggestion`.
- `app_home_opened` is not the only allowed trigger for publishing.

## Related

- [Events API](./events-api.md)
- [Interactive components](./interactive-components.md)
- [Composing messages](./composing-messages.md)
