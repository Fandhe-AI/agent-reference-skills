---
source: https://firebase.google.com/docs/in-app-messaging/modify-message-behavior
---

# Customize messages and behavior

Which SDK feature controls the look, triggers, suppression, and data collection of in-app messages.

## Signature / Usage

Turn off automatic data collection in `AndroidManifest.xml` until the user agrees:

```xml
<meta-data android:name="firebase_inapp_messaging_auto_data_collection_enabled" android:value="false" />
```

## Options / Props

| Task | Android | Apple |
| --- | --- | --- |
| React to clicks, dismissals, impressions, errors | Listeners such as `FirebaseInAppMessagingClickListener` | `InAppMessagingDisplayDelegate` |
| Trigger a campaign | `triggerEvent("exampleTrigger")` | `triggerEvent("exampleTrigger")` |
| Read custom metadata | `inAppMessage.data` | `inAppMessage.appData` |
| Suppress messages | `setMessagesSuppressed(true)` | `messageDisplaySuppressed` |
| Turn off automatic data collection | `firebase_inapp_messaging_auto_data_collection_enabled` in the manifest | `FirebaseInAppMessagingAutomaticDataCollectionEnabled` = `NO` in `Info.plist` |
| Start after consent | `setAutomaticDataCollectionEnabled(true)` | `automaticDataCollectionEnabled` |
| Own message display | Own display component | `messageDisplayComponent` |

## Notes

- Suppression ends when the app restarts. A suppressed message is dropped; its trigger has to occur again.
- The consent value set in code is stored and overrides the manifest or `Info.plist` after restarts. Set it to `false` when the user withdraws consent.
- The trigger name in code must match the event ID in the scheduling step of the campaign.
- To change the default look on Apple platforms, modify a copy of the `InAppMessaging` sources; the Podfile example in the official docs has mismatched quotes (`` pod `FirebaseInAppMessaging' ``) and fails as written.
- The Swift, Objective-C, Kotlin, and Java examples are not copied; see the official pages.
- Source: https://firebase.google.com/docs/in-app-messaging/modify-message-behavior (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/in-app-messaging/customize-messages (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
