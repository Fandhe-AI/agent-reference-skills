# TimeInput

Keyboard-entry variant of the time picker: shows hour and minute text fields instead of a clock dial.

## Signature / Usage

```kotlin
@Composable
public fun TimeInput(
    state: TimePickerState,
    modifier: Modifier = Modifier,
    colors: TimeInputColors = TimeInputDefaults.colors(),
)
```

```kotlin
val timePickerState = rememberTimePickerState(
    initialHour = 13,
    initialMinute = 30,
    is24Hour = true,
)
TimeInput(state = timePickerState)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `state` | `TimePickerState` | — | Shared with `TimePicker`; created via `rememberTimePickerState`. |
| `modifier` | `Modifier` | `Modifier` | Applied to this time input. |
| `colors` | `TimeInputColors` | `TimeInputDefaults.colors()` | Resolves colors for the text fields. |

## Notes

- Not experimental in material3 1.5.0: `TimeInput` carries no `@ExperimentalMaterial3Api` annotation in the 1.5.0 sources (`TimePicker.kt`); it was `@ExperimentalMaterial3Api` in 1.4.0.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (TimePicker.kt, retrieved 2026-12-24)
- Two more overloads take `shapes: TimePickerShapes` (one of them also `toggle: @Composable () -> Unit`), both with `colors: TimeInputColors = TimeInputDefaults.vibrantColors()`, matching the vibrant `TimePicker` variant (no `richColors()` exists in the 1.5.0 sources).
- Shares `TimePickerState` with `TimePicker`; toggle between the two to let users switch dial/input modes.
- Package: `androidx.compose.material3`.

## Related

- [TimePicker](./timepicker.md)
- [TimePickerDialog](./timepickerdialog.md)
