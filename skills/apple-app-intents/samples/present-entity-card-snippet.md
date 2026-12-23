---
source: https://developer.apple.com/documentation/appintents/presenting-an-entity-as-a-card-snippet
---

# Present an Entity as a Card Snippet

Give an app entity a custom SwiftUI card that the system shows in Siri responses and conversation transcripts, with a button that runs an intent and an open intent for taps.

```swift
// 1. Add a card to an entity
import AppIntents
import SwiftUI

extension MessageEntity: SnippetRepresentableEntity {
    static var snippet: some Snippet {
        CardSnippet(supportedFamilies: [.standard]) { message, context in
            MessageSnippetCard(message: message)
        }
    }
}

// 2. Build the card from static content
struct MessageSnippetCard: View {
    let message: MessageEntity

    var body: some View {
        VStack(alignment: .leading) {
            HStack(alignment: .firstTextBaseline) {
                Text(message.author.person.displayName)
                    .bold()
                    .foregroundStyle(message.isRead ? .secondary : .primary)
                    .lineLimit(1)
                Spacer()
                Text(message.date, style: .time)
                    .font(.footnote)
                    .foregroundStyle(.secondary)
            }
            Text(message.body ?? "")
                .foregroundStyle(.secondary)
        }
    }
}

// 3. Add actions with app intents
struct MessageSnippetCard: View {
    let message: MessageEntity

    private var toggleReadStatusIntent: SetMessageReadStatusIntent {
        let intent = SetMessageReadStatusIntent()
        intent.message = message
        intent.isRead = !message.isRead
        return intent
    }

    var body: some View {
        HStack(alignment: .firstTextBaseline) {
            Button(intent: toggleReadStatusIntent) {
                Label(
                    message.isRead ? "Mark as Unread" : "Mark as Read",
                    systemImage: message.isRead ? "largecircle.fill.circle" : "circle"
                )
                .labelStyle(.iconOnly)
                .contentTransition(.symbolEffect(.replace))
            }
            .buttonStyle(.plain)

            // The message layout from the previous step.
        }
    }
}

// 4. Open your app from the card
@AppIntent(schema: .system.open)
struct OpenConversationIntent: OpenIntent {
    static let title: LocalizedStringResource = "Open Conversation"

    @Parameter
    var target: ConversationEntity

    @Dependency
    var navigation: NavigationManager

    @MainActor
    func perform() async throws -> some IntentResult {
        navigation.openConversation(for: target)
        return .result()
    }
}
```

## Notes

- Source article: "Presenting an entity as a card snippet" (https://developer.apple.com/documentation/appintents/presenting-an-entity-as-a-card-snippet, fetched 2026-12-23). Listings are separate fragments in article order; `MessageSnippetCard` appears twice as two successive versions of the view.
- `CardSnippet` and `SnippetRepresentableEntity` are iOS 27.3+ (see their reference pages); the article page carries no platform metadata.
- The article declares the property as `some Snippet`, while the symbol pages use `some EntitySnippetContent<Self>`. `Snippet` is a type alias of `SnippetRepresentableEntity` for `EntitySnippetContent<Self>`.
- The system shows the entity's default display representation for the families the card doesn't support. Support `.compact` by adapting the layout to `context.family`.
- The system renders the card ahead of time into a static archive, so prepare text and images before creating the view; content that arrives after capture, such as an `AsyncImage` or a later `@State` change, might be stale or missing.
- Include only content that is appropriate to appear in a system experience, because the system can show the card outside your app.
- Set a custom card background by passing the `cardSnippet` placement to `containerBackground(_:for:)`.
