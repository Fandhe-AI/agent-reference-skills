---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/composing-messages
---

# Composing messages

Build messages with `text`, raw Block Kit JSON, the Java block builders or the Kotlin DSL.

## Signature / Usage

```java
import static com.slack.api.model.block.Blocks.*;
import static com.slack.api.model.block.composition.BlockCompositions.*;
import static com.slack.api.model.block.element.BlockElements.*;

ChatPostMessageResponse response = slack.methods(token).chatPostMessage(req -> req
  .channel("C1234567")
  .blocks(asBlocks(
    section(section -> section.text(markdownText("*Please select a restaurant:*"))),
    divider(),
    actions(actions -> actions
      .elements(asElements(
        button(b -> b.text(plainText(pt -> pt.emoji(true).text("Farmhouse"))).value("v1")),
        button(b -> b.text(plainText(pt -> pt.emoji(true).text("Kin Khao"))).value("v2"))
      ))
    )
  ))
);
```

JSON string:

```java
ChatPostMessageResponse response = slack.methods(token).chatPostMessage(req -> req
  .channel("C1234567")
  .blocksAsString("[{\"type\": \"divider\"}]")
);
```

Kotlin DSL dependencies:

```groovy
dependencies {
  implementation "com.slack.api:slack-api-model-kotlin-extension:1.61.0"
  implementation "com.slack.api:slack-api-client-kotlin-extension:1.61.0"
}
```

```kotlin
import com.slack.api.model.kotlin_extension.block.withBlocks

val blocks = withBlocks {
  section {
    plainText("Now this can be passed to anything that requires a list of LayoutBlocks")
  }
}
```

## Options / Props

| Kotlin artifact | Adds |
| --- | --- |
| `slack-api-model-kotlin-extension` | The DSL, `withBlocks { }`, `.blocks { }` on `View.ViewBuilder` |
| `slack-api-client-kotlin-extension` | `.blocks { }` on request builders such as post, ephemeral, schedule and update |

## Notes

- `blocksAsString` suits JSON loaded from files or produced by templates.
- The same builders work for incoming webhooks and `response_url` messages.
- The DSL offers type-safe enums (such as `ConversationType`, `ButtonStyle`) with string variants, and can be extended with your own extension functions such as on `ActionsBlockBuilder`.
- Text markup is `mrkdwn`; see https://docs.slack.dev/messaging/formatting-message-text

## Related

- [Web API basics](./web-api-basics.md)
- [Incoming webhooks](./incoming-webhooks.md)
- [Modals](./modals.md)
