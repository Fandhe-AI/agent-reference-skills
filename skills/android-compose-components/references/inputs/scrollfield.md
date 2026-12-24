# ScrollField

An interactive, scrollable wheel for selecting a numerical value from an index range (e.g. hours/minutes), driven by `ScrollFieldState`.

## Signature / Usage

```kotlin
@Composable
public fun ScrollField(
    state: ScrollFieldState,
    contentDescription: String?,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    colors: ScrollFieldColors = ScrollFieldDefaults.colors(),
    fieldAccessibilityDescription: (index: Int) -> String = { index -> index.toLocalString() },
    interactionSource: MutableInteractionSource? = null,
    field: @Composable (index: Int, selected: Boolean, enabled: Boolean) -> Unit =
        { index, selected, enabled ->
            ScrollFieldDefaults.Item(
                index = index,
                selected = selected,
                enabled = enabled,
                colors = colors,
            )
        },
)
```

```kotlin
val state = rememberScrollFieldState(itemCount = 60, index = 30)
ScrollField(
    state = state,
    contentDescription = "Minutes"
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `state` | `ScrollFieldState` | — | Created via `rememberScrollFieldState`; holds the selected index. |
| `contentDescription` | `String?` | — | Accessibility description for the overall field. |
| `modifier` | `Modifier` | `Modifier` | Applied to this scroll field. |
| `enabled` | `Boolean` | `true` | Controls the enabled state. |
| `colors` | `ScrollFieldColors` | `ScrollFieldDefaults.colors()` | Resolves colors for selected/unselected items. |
| `fieldAccessibilityDescription` | `(index: Int) -> String` | `{ index -> index.toLocalString() }` | Per-item accessibility label. |
| `interactionSource` | `MutableInteractionSource?` | `null` | Optional hoisted source for observing/emitting `Interaction`s. |
| `field` | `@Composable (index: Int, selected: Boolean, enabled: Boolean) -> Unit` | `ScrollFieldDefaults.Item(index, selected, enabled, colors)` | Composable rendering each item in the wheel. |

## Notes

- Supports both touch drag and keyboard navigation.
- Package: `androidx.compose.material3`.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (ScrollField.kt, retrieved 2026-12-24)

## Related

- [rememberScrollFieldState](./rememberscrollfieldstate.md)
