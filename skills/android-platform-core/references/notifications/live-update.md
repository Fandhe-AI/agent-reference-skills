# Live Update notifications

Android 16 (API level 36) notification category for ongoing, user-initiated tasks (navigation, calls, rideshare, delivery). Live Updates are promoted (pinned) notifications rendered as a persistent status-bar chip and given elevated visibility on the lock screen; the underlying content is a normal notification (built with the platform `Notification.Builder` or `NotificationCompat.Builder`) plus one of a small set of supported styles.

## Signature / Usage

```kotlin
val notification = Notification.Builder(context, CHANNEL_ID)
    .setSmallIcon(R.drawable.ic_ride)
    .setContentTitle("Driver is 5 min away")
    .setShortCriticalText("5 min")
    .setOngoing(true) // FLAG_ONGOING_EVENT
    .setRequestPromotedOngoing(true)
    .setStyle(Notification.ProgressStyle() /* or BigTextStyle/CallStyle/MetricStyle */)
    .setColorized(false) // must NOT be true
    .build()

notificationManager.notify(notificationId, notification)
```

```xml
<!-- AndroidManifest.xml — non-runtime permission -->
<uses-permission android:name="android.permission.POST_PROMOTED_NOTIFICATIONS"/>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `setRequestPromotedOngoing(Boolean)` | `Boolean` | `false` | Requests promotion of this notification to a Live Update; equivalent to setting the `EXTRA_REQUEST_PROMOTED_ONGOING` extra directly. |
| `setShortCriticalText(String)` | `String` | — | Short text conveyed in the status-bar chip alongside the icon. |
| `setUsesChronometer(Boolean)` / `setChronometerCountDown(Boolean)` | `Boolean` | `false` | Drives a running or counting-down timer shown in the chip in place of static text. |
| `setWhen(Long)` / `setShowWhen(Boolean)` | `Long` / `Boolean` | — | Absolute time backing the chip's countdown display. |
| `setDeleteIntent(PendingIntent)` | `PendingIntent` | — | Fired when the user dismisses the Live Update, so the app can stop treating it as active. |

## Notes

- **Eligibility requirements** (all must hold): style is Standard, `BigTextStyle`, `CallStyle`, `ProgressStyle`, or `MetricStyle`; manifest declares `POST_PROMOTED_NOTIFICATIONS`; promotion requested via `setRequestPromotedOngoing(true)` (or `EXTRA_REQUEST_PROMOTED_ONGOING`); `setOngoing(true)` / `FLAG_ONGOING_EVENT`; `contentTitle` is set; the notification channel does **not** use `IMPORTANCE_MIN`. Must **not**: set a custom `RemoteViews` via `setCustomContentView()`, be a group summary (`setGroupSummary(true)`), or `setColorized(true)`.
- The Live Update guide lists `contentTitle` as required, but the MetricStyle guide says `setContentTitle()` is not required for a `MetricStyle` Live Update; see [metric-style](./metric-style.md).
- **Status-bar chip**: max width 96dp, always shows an icon; text under 7 characters is shown in full; if less than half of the text would fit, only the icon is shown; if more than half would fit, as much as possible is shown. A `when` time at least 2 minutes in the future shows the remaining time (e.g. "5min"); a past time shows no text.
- On Android 17 (API level 37) and higher, a `MetricStyle` Live Update without `setShortCriticalText` shows the critical metric in the chip (the first by default); see [metric-style](./metric-style.md).
- To check whether the system will actually promote the notification, see `Notification.hasPromotableCharacteristics()` and `NotificationManager.canPostPromotedNotifications()` — covered on the promoted-notifications page, along with the `FLAG_PROMOTED_ONGOING` flag, the permission itself, and the `Settings.ACTION_APP_NOTIFICATION_PROMOTION_SETTINGS` screen where the user can allow promotion.
- OEMs can impose additional eligibility criteria beyond the platform's own list.
- Live Updates bridge to some connected Wear OS devices.
- Valid use cases: active navigation, ongoing calls, rideshare/delivery tracking. Not for ads, chat messages, alerts, upcoming calendar events, or low-urgency package tracking.
- The official guide documents `setRequestPromotedOngoing()` as available on `NotificationCompat.Builder` as well as the platform `Notification.Builder`; the other Live Update–specific methods here (`setShortCriticalText()`, chronometer/`setWhen()` controls) are documented against the platform `Notification.Builder`. The feature is only meaningful on Android 16 (API level 36) and above regardless of which builder exposes a given method. Artifact: `androidx.core:core` for the Compat surface, platform SDK for the rest.

### Android 17: semantic color API

Android 17 adds semantic coloring (green = safe, orange = caution, red = danger, blue = informational) supported by `Notification`, `Notification.Metric`, `Notification.ProgressStyle.Point`, and `Notification.ProgressStyle.Segment`. Official example for text in a notification:

```kotlin
val ssb = SpannableStringBuilder()
    .append("Colors: ")
    .append("NONE", Notification.createSemanticStyleAnnotation(SEMANTIC_STYLE_UNSPECIFIED), 0)
    .append(", ")
    .append("INFO", Notification.createSemanticStyleAnnotation(SEMANTIC_STYLE_INFO), 0)
    .append(", ")
    .append("SAFE", Notification.createSemanticStyleAnnotation(SEMANTIC_STYLE_SAFE), 0)
    .append(", ")
    .append("CAUTION", Notification.createSemanticStyleAnnotation(SEMANTIC_STYLE_CAUTION), 0)
    .append(", ")
    .append("DANGER", Notification.createSemanticStyleAnnotation(SEMANTIC_STYLE_DANGER), 0)

Notification.Builder(context, channelId)
    .setSmallIcon(R.drawable.ic_icon)
    .setContentTitle("Hello World!")
    .setContentText(ssb)
    .setOngoing(true)
    .setRequestPromotedOngoing(true)
```

- The official snippet is not terminated with `build()`, and the `SEMANTIC_STYLE_*` constants are written unqualified.
- Source: https://developer.android.com/about/versions/17/features (fetched 2026-12-23).
- Source: https://developer.android.com/develop/ui/compose/notifications/live-update (fetched 2026-12-23).

## Related

- [promoted-notifications](./promoted-notifications.md)
- [notification-progress](./notification-progress.md)
- [metric-style](./metric-style.md)
- [notification-builder](./notification-builder.md)
- [call-style](./call-style.md)
