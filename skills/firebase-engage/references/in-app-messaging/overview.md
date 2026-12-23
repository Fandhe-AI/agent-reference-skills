---
source: https://firebase.google.com/docs/in-app-messaging
---

# In-App Messaging overview

Show targeted cards, modals, images, and banners to active users of Android, Apple, and Flutter apps. There is no web SDK.

## Signature / Usage

The console sends test messages to an installation ID. Find it in the log of the Android app:

```text
I/FIAM.Headless: Starting InAppMessaging runtime with Installation ID YOUR_INSTALLATION_ID
```

After **Test on Device** and a restart of the app, this line confirms the test device:

```text
I/FIAM.Headless: Setting this device as a test device
```

On Apple platforms, start the app with the argument `-FIRDebugEnabled`; the confirmation is:

```text
[Firebase/InAppMessaging][I-IAM180017] Seeing test message in fetch response. Turn the current instance into a testing instance.
```

## Options / Props

| Template | Content | Typical use |
| --- | --- | --- |
| Card | Image, title, two action buttons | Offer a choice |
| Modal | Title, optional body and image, one button | Announcement, promotion |
| Image only | Your own image, whole area clickable | Themed promotion |
| Banner | Notification-like, small | Reminder that does not interrupt |

| Campaign step (**DevOps & Engagement > Messaging > New campaign**) | Choice |
| --- | --- |
| Style and content | Template, colors, text, HTTPS image, action link, custom metadata |
| Target | App, audience, user property, language, engagement |
| Scheduling | Start, end, at least one trigger event, frequency limit per device |
| Conversion event | Optional; results appear in the campaign report |

## Notes

- Devices fetch campaigns once per day. An edited or stopped campaign can still be shown for up to 24 hours.
- A stopped campaign cannot be published again; duplicate it.
- By default a message is shown once per device. For reminders set a limit such as once every 15 days.
- Triggers are default events, events logged with Analytics such as `level_up`, or programmatic triggers. See [Customize messages](./customize-messages.md).
- Google Analytics must be enabled in the project and added to the app.
- Uploading images directly uses Cloud Storage and needs the Blaze plan. An HTTPS image URL does not.
- The official pages suggest Firebase Dynamic Links for the action. That service is deprecated and shuts down on January 11, 2027 ([FAQ](https://firebase.google.com/support/dynamic-links-faq)). Use App Links, Universal Links, or your own deep links.
- Gemini in Firebase can summarize campaign results with **Generate AI insights**.
- The setup code for mobile apps is not copied; see [Get started](https://firebase.google.com/docs/in-app-messaging/get-started).
- Source: https://firebase.google.com/docs/in-app-messaging (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/in-app-messaging/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/in-app-messaging/compose-campaign (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/in-app-messaging/explore-use-cases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Customize messages](./customize-messages.md)
- [Experiments](../ab-testing/abtest-inappmessaging.md)
