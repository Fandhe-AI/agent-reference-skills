# Metric style notifications

`MetricStyle` presents up to three labeled metrics (each with an optional unit) plus up to three action buttons, without context text. Introduced in Android 17 (API level 37) for health and fitness apps, timers, and travel use cases, and one of the styles supported for Live Updates. The platform class is `Notification.MetricStyle`; the compat class is `NotificationCompat.MetricStyle` (`androidx.core:core` 1.19.0 or higher).

## Signature / Usage

Signatures of the compat classes (`androidx.core.app.NotificationCompat`, method bodies omitted):

```java
public static final class MetricStyle extends Style
public static final int METRIC_INDEX_NONE = -1;
public MetricStyle()
public MetricStyle addMetric(@NonNull Metric metric)
public MetricStyle setMetrics(@NonNull List<Metric> metrics)
public List<Metric> getMetrics()
public MetricStyle setCriticalMetric(int index)
public Metric getCriticalMetric()

public static final class Metric
public Metric(@NonNull MetricValue value, @NonNull CharSequence label)
public Metric(@NonNull MetricValue value, @NonNull CharSequence label,
        @SemanticStyle int semanticStyle)
```

Adapted (not in the official docs): based on the `NotificationCompat.MetricStyle` Javadoc example, with an API 37 check, a `startTime` value, a channel ID, a small icon, a shorter label, `FORMAT_CHRONOMETER` (the Javadoc's `FORMAT_CHRONOMETER_AUTOMATIC` does not exist in the class), and a closing `build()`.

```java
if (Build.VERSION.SDK_INT >= 37) {
    long startTime = SystemClock.elapsedRealtime();
    Notification notif = new NotificationCompat.Builder(context, CHANNEL_ID)
        .setSmallIcon(R.drawable.ic_run)
        .setStyle(new NotificationCompat.MetricStyle()
            .addMetric(new NotificationCompat.Metric(
                new NotificationCompat.Metric.FixedInt(1979), "Steps"))
            .addMetric(new NotificationCompat.Metric(
                NotificationCompat.Metric.TimeDifference.forStopwatch(startTime,
                    NotificationCompat.Metric.TimeDifference.FORMAT_CHRONOMETER),
                "Elapsed")))
        .build();
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `Metric(value, label)` | class | A `MetricValue` with a short label (10 characters or fewer). |
| `Metric.FixedInt` / `FixedFloat` | `MetricValue` | Numeric measurements such as step counts or distance, with an optional unit. |
| `Metric.FixedDate` / `FixedTime` / `TimeDifference` | `MetricValue` | Dates, clock times, timers, and stopwatches. `TimeDifference` is created with `forTimer`, `forStopwatch`, `forPausedTimer`, or `forPausedStopwatch`. |
| `Metric.FixedText` | `MetricValue` | Non-numeric or pre-formatted text (flight gate, activity status, `120/80`), with an optional unit. |
| `addMetric(metric)` | method | Adds a metric. At least one is required. |
| `setCriticalMetric(index)` | method | 0-based index of the metric that may appear in the status bar chip (default: the first). `METRIC_INDEX_NONE` shows none. |
| `getCriticalMetric()` | method | The critical `Metric`, or `null`. |

## Notes

- Up to 3 metrics and 3 action buttons; context text is not shown. A `MetricStyle` without any metric is invalid: the compat class throws `IllegalArgumentException` when the notification is built.
- **Expanded state**: each metric gets equal horizontal space, with its unit appended to the label. **Collapsed state**: the metric contents are concatenated onto the second line without units; the 2nd and 3rd appear only if they fit completely.
- `FixedText` is shown as plain text (spans are stripped) and is neither localized nor reformatted to fit; keep value and unit brief, and prefer typed values for numeric or time data.
- As a Live Update, `setContentTitle()` is not required (the metric value is used instead; without a title the app name is shown), `setSubText()` appears in the header line, and action buttons render as pills. The Live Update guide instead lists `contentTitle` as required for promotion; setting a title satisfies both guides.
- Status bar chip text precedence for promoted notifications: (1) `setShortCriticalText` (an empty string forces an icon-only chip, `null` falls through), (2) the critical metric unless `METRIC_INDEX_NONE` is set, (3) the `when` timestamp or chronometer if enabled.
- Lower Android versions: the guide and the Javadoc say the notification falls back to the standard layout without metrics. The source also annotates the `MetricStyle()` constructor and the `TimeDifference` factories with `@RequiresApi(37)` (the class itself is `@RequiresApi(26)`), so the example keeps an API 37 check; build a standard notification in the other branch.
- The signatures above are those of the compat classes; platform `Notification.MetricStyle` and `Notification.Metric` sources were not checked.
- The Javadoc example uses `FORMAT_CHRONOMETER_AUTOMATIC`, which `core` 1.20.0 does not define, and omits `build()`; the example above is adapted accordingly.
- Source: https://developer.android.com/develop/ui/views/notifications/metric-style (fetched 2026-12-23).
- Source: `androidx.core:core:1.20.0` sources.jar, https://dl.google.com/android/maven2/androidx/core/core/1.20.0/core-1.20.0-sources.jar (fetched 2026-12-23).

## Related

- [notification-progress](./notification-progress.md)
- [live-update](./live-update.md)
- [expanded-notifications](./expanded-notifications.md)
