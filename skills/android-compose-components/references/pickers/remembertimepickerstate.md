# rememberTimePickerState

Creates and remembers a `TimePickerState` for use with `TimePicker` / `TimeInput`, tracking the selected hour and minute.

## Signature / Usage

```kotlin
@Composable
public fun rememberTimePickerState(
    initialHour: Int = 0,
    initialMinute: Int = 0,
    is24Hour: Boolean = is24HourFormat,
): TimePickerState
```

```kotlin
val timePickerState = rememberTimePickerState(
    initialHour = 13,
    initialMinute = 30,
    is24Hour = true,
)
TimePicker(state = timePickerState)
val hour = timePickerState.hour
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `initialHour` | `Int` | `0` | Initial hour (0-23). |
| `initialMinute` | `Int` | `0` | Initial minute (0-59). |
| `is24Hour` | `Boolean` | `is24HourFormat` (system default) | Whether to use 24-hour format. |

## Notes

- Returns a `TimePickerState` exposing `hour: Int` and `minute: Int`.
- Not experimental in material3 1.5.0: `rememberTimePickerState` carries no `@ExperimentalMaterial3Api` annotation in the 1.5.0 sources (`TimePicker.kt`).
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (retrieved 2026-12-10)
- Package: `androidx.compose.material3`.

## Related

- [TimePicker](./timepicker.md)
- [TimeInput](./timeinput.md)
