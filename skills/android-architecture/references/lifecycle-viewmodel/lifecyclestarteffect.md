# LifecycleStartEffect

Composable effect for paired start/stop operations: the effect body runs on `ON_START`, and the mandatory `onStopOrDispose` block runs on `ON_STOP` or when the composable leaves the composition.

## Signature / Usage

```kotlin
@Composable
fun LifecycleStartEffect(
    key1: Any?,
    lifecycleOwner: LifecycleOwner = LocalLifecycleOwner.current,
    effects: LifecycleStartStopEffectScope.() -> LifecycleStopOrDisposeEffectResult,
)
// overloads also accept key2, key3, or vararg keys
```

```kotlin
@Composable
fun LocationMonitor(locationManager: LocationManager) {
    // Starts monitoring when ON_START is dispatched.
    // Stops monitoring when ON_STOP is dispatched
    //   (or the composable leaves the screen).
    LifecycleStartEffect(locationManager) {
        val listener = LocationListener { location ->
            /* update UI */
        }
        locationManager.requestLocationUpdates(LocationManager.GPS_PROVIDER, 5000L, 0f, listener)
        // The cleanup block automatically runs on ON_STOP or on disposal.
        onStopOrDispose {
            locationManager.removeUpdates(listener)
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `key1` (`key2`, `key3`, `keys`) | `Any?` | — | Restart the effect when any key changes. |
| `lifecycleOwner` | `LifecycleOwner` | `LocalLifecycleOwner.current` | Lifecycle to observe. |
| `effects` | `LifecycleStartStopEffectScope.() -> LifecycleStopOrDisposeEffectResult` | — | Body executed on `ON_START`; must end with `onStopOrDispose { ... }`. |

## Notes

- `onStopOrDispose` is mandatory; if no cleanup is needed, use `LifecycleEventEffect` instead.
- Cleanup runs exactly when the lifecycle moves to `STOPPED`, or on composable disposal — whichever comes first.
- Package: `androidx.lifecycle.compose` (module `lifecycle-runtime-compose`).
- Source: https://developer.android.com/topic/libraries/architecture/compose (fetched 2026-12-23).

## Related

- [LifecycleResumeEffect](./lifecycleresumeeffect.md)
- [LifecycleEventEffect](./lifecycleeventeffect.md)
