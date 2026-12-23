# Keep the screen on (Modifier.keepScreenOn / FLAG_KEEP_SCREEN_ON / android:keepScreenOn)

Keep the device screen on with the `Modifier.keepScreenOn()` modifier in Compose, or with a window flag or layout attribute otherwise, for apps such as games or movie apps; some Android APIs already keep the screen on automatically.

## Signature / Usage

Compose (keeps the screen on only while a video plays):

```kotlin
@Composable
fun VideoPlayer(isPlaying: Boolean, modifier: Modifier = Modifier) {
    Box(
        modifier = modifier
            // Keep the screen on only while the video plays.
            .then(if (isPlaying) Modifier.keepScreenOn() else Modifier)
    ) {
        // Video surface and playback controls.
    }
}
```

Activity window flag:

```kotlin
class MainActivity : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    }
}
```

Layout XML alternative:

```xml
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:keepScreenOn="true">
    ...
</RelativeLayout>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `Modifier.keepScreenOn()` | Compose modifier | `fun Modifier.keepScreenOn(): Modifier` (`androidx.compose.ui:ui`, added in 1.9.0). Keeps the screen on as long as it is part of the composition on supported platforms. |
| `WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON` | window flag | Set via `window.addFlags(...)` in an activity; clear via `clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)`. |
| `android:keepScreenOn` | layout XML attribute | `true` is equivalent to `FLAG_KEEP_SCREEN_ON`. |

## Notes

- Compose: `Modifier.keepScreenOn()` is available in Compose UI 1.9.0 and higher. When no composable uses the modifier, Compose stops keeping the screen on automatically.
- To keep the screen on only some of the time, apply the modifier conditionally.
- The modifier sets the same view property as `android:keepScreenOn`, so it keeps the screen on only while the app's window is visible. It does not clear a `FLAG_KEEP_SCREEN_ON` flag that the app sets on the window.
- `FLAG_KEEP_SCREEN_ON` may only be set in an activity, never in a service or other app component.
- You can use whichever approach is best for your app. The advantage of setting the flag programmatically in your activity is that it gives you the option of programmatically clearing the flag later and thereby allowing the screen to turn off.
- If an app with the flag goes into the background, the system lets the screen turn off normally; no explicit clear is needed. Clear it when the app no longer needs the screen on.
- TV: use `FLAG_KEEP_SCREEN_ON` to prevent Ambient Mode during active video playback; without it on the foreground activity, the device enters Ambient Mode after a period of inactivity.
- Keeping the screen on can drain the battery quickly; do so for as short a time as possible.
- Source: https://developer.android.com/develop/background-work/background-tasks/awake/screen-on (fetched 2026-12-23)
- Source: https://developer.android.com/reference/kotlin/androidx/compose/ui/keepScreenOn.modifier (fetched 2026-12-23)

## Related

- [Choose the right API to keep the device awake](./keep-device-awake.md)
- [WakeLock and PowerManager](./wakelock.md)
