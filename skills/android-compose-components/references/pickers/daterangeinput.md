# DateRangeInput (DateRangePicker in DisplayMode.Input)

Not a standalone composable, and the official guide has no dedicated range-input example. The range picker's text-entry mode is selected through `DisplayMode.Input`, via `initialDisplayMode` of `rememberDateRangePickerState` or the mode toggle of `DateRangePicker`.

## Signature / Usage

```kotlin
@Composable
public fun rememberDateRangePickerState(
    @Suppress("AutoBoxing") initialSelectedStartDateMillis: Long? = null,
    @Suppress("AutoBoxing") initialSelectedEndDateMillis: Long? = null,
    @Suppress("AutoBoxing") initialDisplayedMonthMillis: Long? = initialSelectedStartDateMillis,
    yearRange: IntRange = DatePickerDefaults.YearRange,
    initialDisplayMode: DisplayMode = DisplayMode.Picker,
    selectableDates: SelectableDates = DatePickerDefaults.AllDates,
): DateRangePickerState
```

Adapted (not in the official docs): the guide's `DateRangePickerModal` example with `initialDisplayMode = DisplayMode.Input` added to the state (see Notes).

```kotlin
@Composable
fun DateRangePickerModal(
    onDateRangeSelected: (Pair<Long?, Long?>) -> Unit,
    onDismiss: () -> Unit,
    dateRangePickerState: DateRangePickerState = rememberDateRangePickerState(initialDisplayMode = DisplayMode.Input),
) {

    DatePickerDialog(
        onDismissRequest = onDismiss,
        confirmButton = {
            TextButton(
                onClick = {
                    onDateRangeSelected(
                        Pair(
                            dateRangePickerState.selectedStartDateMillis,
                            dateRangePickerState.selectedEndDateMillis
                        )
                    )
                    onDismiss()
                }
            ) {
                Text("OK")
            }
        },
        dismissButton = {
            TextButton(onClick = onDismiss) {
                Text("Cancel")
            }
        }
    ) {
        DateRangePicker(
            state = dateRangePickerState,
            title = {
                Text(
                    text = "Select date range",
                    modifier = Modifier.padding(start = 24.dp, end = 12.dp, top = 16.dp)
                )
            },
            showModeToggle = false,
            modifier = Modifier
                .fillMaxWidth()
                .height(500.dp)
        )
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `initialDisplayMode` | `DisplayMode` | `DisplayMode.Picker` | Parameter of `rememberDateRangePickerState`; `DisplayMode.Input` starts in text-entry mode. |
| `DisplayMode.Picker` | `DisplayMode` | — | Date range picker (calendar) mode. |
| `DisplayMode.Input` | `DisplayMode` | — | Date text input mode. |
| `DateRangePickerState.displayMode` | `DisplayMode` (`var`) | — | Current UI mode (picker or input); readable and settable at runtime. |
| `showModeToggle` | `Boolean` | `true` | `DateRangePicker` parameter; the example above sets it to `false` (as in the guide), so the picker stays in input mode with no toggle back to the calendar. |

## Notes

- Source: https://developer.android.com/develop/ui/compose/components/datepickers (Input modal date picker / Date range picker sections, retrieved 2026-12-24)
- There is no `DateRangeInput` composable in Material 3, and the official guide shows `DisplayMode.Input` only for the single-date modal picker. This page is a derived usage note.
- Deviation from source: only `initialDisplayMode = DisplayMode.Input` was added to the guide's `DateRangePickerModal` example; with the guide's `showModeToggle = false` the picker stays in input mode.
- Not experimental in material3 1.5.0: `DateRangePicker`, `rememberDateRangePickerState` and `DatePickerDialog` carry no `@ExperimentalMaterial3Api` annotation.
- Selected values are `selectedStartDateMillis` / `selectedEndDateMillis` (`Long?`, epoch milliseconds); the guide suggests a `Pair<Long?, Long?>` or data class to capture them.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (DateRangePicker.kt, retrieved 2026-12-24)
- Package: `androidx.compose.material3`.
- This is the Jetpack Compose (Kotlin) API — distinct from the same-named SwiftUI / Ark UI / Chakra UI / fandhe-frontend components.

## Related

- [DateRangePicker](./daterangepicker.md)
- [rememberDateRangePickerState](./rememberdaterangepickerstate.md)
- [DatePickerDialog](./datepickerdialog.md)
- [DateInput](./dateinput.md)
