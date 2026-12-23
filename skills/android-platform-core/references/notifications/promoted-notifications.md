# Promoted notifications (FLAG_PROMOTED_ONGOING)

Android 16 (API level 36) mechanism that lets the system pin an eligible ongoing notification to elevated surfaces (status-bar chip, lock screen) as a Live Update. `Notification.FLAG_PROMOTED_ONGOING` is the flag the system sets on a notification once it decides to promote it; a matching manifest permission and a set of query APIs let an app request and check that promotion.

## Signature / Usage

```xml
<!-- AndroidManifest.xml — required, non-runtime permission -->
<uses-permission android:name="android.permission.POST_PROMOTED_NOTIFICATIONS"/>
```

```kotlin
// Ask whether the system will consider promoting this notification
// (ignores whether the user disabled Live Updates for the app).
val canPromote = notification.hasPromotableCharacteristics()

// Ask whether the app is currently allowed to post promoted notifications
// (does consider the user's Settings toggle).
val allowed = notificationManager.canPostPromotedNotifications()
```

Adapted (not in the official docs): the guide names the settings intent, extra, and exception without a code sample.

```kotlin
// Send the user to the Settings screen for this feature.
val intent = Intent(Settings.ACTION_APP_NOTIFICATION_PROMOTION_SETTINGS)
    .putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName)
try {
    context.startActivity(intent)
} catch (e: ActivityNotFoundException) {
    // Not every device has a matching settings activity.
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `Notification.FLAG_PROMOTED_ONGOING` | flag (`Int`) | — | Set by the system on a `Notification` instance once it has actually been promoted; read-only signal, not something the app sets directly. |
| `Notification#hasPromotableCharacteristics()` | `Boolean` | — | Whether the notification meets the structural requirements for promotion (style, `ongoing`, `contentTitle`, no custom `RemoteViews`/group-summary/`colorized`, channel not `IMPORTANCE_MIN`). Ignores the user's per-app Live Updates setting. |
| `NotificationManager#canPostPromotedNotifications()` | `Boolean` | — | Whether the app has `POST_PROMOTED_NOTIFICATIONS` and is allowed by the user to post promoted notifications. Compat: `NotificationManagerCompat.canPostPromotedNotifications()` (`androidx.core:core` 1.17.0 or higher). |
| `Settings.ACTION_APP_NOTIFICATION_PROMOTION_SETTINGS` | intent action | — | Opens the system settings screen where the user can allow the app to post promoted notifications. Takes `Settings.EXTRA_APP_PACKAGE`. |

## Notes

- `POST_PROMOTED_NOTIFICATIONS` is a normal (non-runtime) manifest permission — no runtime prompt, unlike `POST_NOTIFICATIONS`.
- Actually requesting promotion on a given notification is done via `NotificationCompat.Builder#setRequestPromotedOngoing(true)` (or the `EXTRA_REQUEST_PROMOTED_ONGOING` extra); the full eligibility checklist lives on the Live Update page since the two features share one requirements list.
- OEMs may layer additional eligibility criteria on top of the platform's own checks.
- The settings-intent example is adapted: the guide names the intent action, `EXTRA_APP_PACKAGE`, and `ActivityNotFoundException` without a code sample.
- Handle `ActivityNotFoundException`: a matching settings activity may not exist on every device.
- Platform: `android.app.Notification` and `android.app.NotificationManager`. `androidx.core` also has `NotificationCompat.hasPromotableCharacteristics(notification)` and `NotificationManagerCompat.canPostPromotedNotifications()`.
- Source: https://developer.android.com/develop/ui/compose/notifications/live-update (fetched 2026-12-23).
- Source: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/provider/Settings.java (fetched 2026-12-23).
- Source: `androidx.core:core:1.20.0` sources.jar, https://dl.google.com/android/maven2/androidx/core/core/1.20.0/core-1.20.0-sources.jar (fetched 2026-12-23).

## Related

- [live-update](./live-update.md)
- [notification-permission](./notification-permission.md)
- [notification-manager](./notification-manager.md)
