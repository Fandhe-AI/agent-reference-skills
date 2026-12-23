---
source: https://docs.expo.dev/eas/observe/feedback/
---

# Expo Observe: User feedback

User feedback is in preview and requires `expo-observe` 58.1.0 or later. `Observe.reportFeedback` is a headless API for your own form (Android and iOS); it sends an `expo.feedback` event.

## Signature / Usage

```tsx
import { Observe } from 'expo-observe';

Observe.reportFeedback({
  id: 'checkout',
  message: 'The pay button is hard to find.',
  rating: 6,
  attributes: { cartSize: 3 },
});
```

A thumbs up / down question uses a 0 to 1 scale:

```tsx src/components/ThumbsFeedback.tsx
import { Observe } from 'expo-observe';
import { Button, View } from 'react-native';

export function ThumbsFeedback() {
  function send(rating: number) {
    Observe.reportFeedback({ id: 'article-helpful', rating, scale: { min: 0, max: 1 } });
  }

  return (
    <View style={{ flexDirection: 'row', gap: 12 }}>
      <Button title="Thumbs down" onPress={() => send(0)} />
      <Button title="Thumbs up" onPress={() => send(1)} />
    </View>
  );
}
```

### Privacy manifest entry (iOS)

The manifest that `expo-observe` ships doesn't declare feedback, so add it to the app:

```json app.json
{
  "expo": {
    "ios": {
      "privacyManifests": {
        "NSPrivacyCollectedDataTypes": [
          {
            "NSPrivacyCollectedDataType": "NSPrivacyCollectedDataTypeOtherUserContent",
            "NSPrivacyCollectedDataTypeLinked": false,
            "NSPrivacyCollectedDataTypeTracking": false,
            "NSPrivacyCollectedDataTypePurposes": ["NSPrivacyCollectedDataTypePurposeAnalytics"]
          }
        ]
      }
    }
  }
}
```

## Options / Props

| Field | Description |
| --- | --- |
| `id` | Where feedback is collected, for example `checkout` |
| `message` | User text, cut at 4096 characters |
| `rating` | Whole number from `scale.min` to `scale.max` |
| `scale` | Whole numbers 0 to 10, default `{ min: 0, max: 10 }` |
| `attributes` | Extra context, same rules as `logEvent` (over 128 attributes, `expo.*` are kept first) |

Provide a `message`, a `rating`, or both.

## Notes

- `sampleRate` and `errorSampleRate` don't apply. Add `expo.feedback` to `ignoredEvents` to stop it; with `dispatchingEnabled: false`, or in debug builds without `dispatchInDebug`, feedback is dropped.
- Free text can contain personal data. Tell users what you collect, declare it in the Google Play and App Store forms, and keep the manifest entry (`Linked` is `true` when you attach a user ID). Data is deleted after 90 days.
- Development builds on iOS warn once when the privacy manifest entry is missing.
- Reports start as **New** and can be marked **Reviewed** or **Done** with notes.
- Source: https://docs.expo.dev/eas/observe/feedback/ (docs/pages/eas/observe/feedback.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Privacy and client ID](./privacy-and-client-id.md)
- [EAS CLI](./eas-cli.md)
