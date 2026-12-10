# TimePicker

Dial-style time picker letting users select and set a specific time by dragging a clock hand.

## Signature / Usage

```kotlin
@Composable
public fun TimePicker(
    state: TimePickerState,
    modifier: Modifier = Modifier,
    colors: TimePickerColors = TimePickerDefaults.colors(),
    layoutType: TimePickerLayoutType = TimePickerDefaults.layoutType(),
)
```

```kotlin
val timePickerState = rememberTimePickerState(
    initialHour = 13,
    initialMinute = 30,
    is24Hour = true,
)
TimePicker(state = timePickerState)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `state` | `TimePickerState` | — | Created via `rememberTimePickerState`; exposes `hour` / `minute`. |
| `modifier` | `Modifier` | `Modifier` | Applied to this time picker. |
| `colors` | `TimePickerColors` | `TimePickerDefaults.colors()` | Resolves colors for the picker. |
| `layoutType` | `TimePickerLayoutType` | `TimePickerDefaults.layoutType()` | Vertical or horizontal layout of the clock dial. |

## Notes

- Not experimental in material3 1.5.0: `TimePicker` carries no `@ExperimentalMaterial3Api` annotation in the 1.5.0 sources (`TimePicker.kt`); it was `@ExperimentalMaterial3Api` in 1.4.0.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (retrieved 2026-12-10)
- A second overload accepts a `shapes: TimePickerShapes` parameter and `colors = TimePickerDefaults.vibrantColors()` (default) for a vibrant time picker with a more prominent layout, suited to larger screens (Expressive; no `richColors()` exists in the 1.5.0 sources).
- `TimeInput` is the alternative keyboard-entry variant sharing the same `TimePickerState`.
- Typically hosted inside `TimePickerDialog` (or a custom `AlertDialog`/`Dialog`) with confirm/dismiss buttons supplied by the caller.
- Package: `androidx.compose.material3`.
- This is the Jetpack Compose (Kotlin) API — distinct from the same-named SwiftUI / Ark UI / Chakra UI / fandhe-frontend components.

## Related

- [rememberTimePickerState](./remembertimepickerstate.md)
- [TimeInput](./timeinput.md)
- [TimePickerDialog](./timepickerdialog.md)
