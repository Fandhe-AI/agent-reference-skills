# ToggleButton

Filled, standalone checkable button that switches between primary and tonal colors depending on `checked`, for a binary toggle action with a text/icon `RowScope` content (e.g. a "Bold" toggle in a formatting toolbar). Distinct from `IconToggleButton`, which is restricted to a single `Icon` as content.

## Signature / Usage

```kotlin
@Composable
fun ToggleButton(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
    buttonSize: ToggleButtonSize = ToggleButtonDefaults.size,
    enabled: Boolean = true,
    icon: @Composable (() -> Unit)? = null,
    shapes: ToggleButtonShapes = ToggleButtonDefaults.shapesFor(buttonSize),
    colors: ToggleButtonColors = ToggleButtonDefaults.colors(),
    elevation: ToggleButtonElevation? = ToggleButtonDefaults.elevation(),
    border: BorderStroke? = null,
    contentPadding: PaddingValues =
        ToggleButtonDefaults.contentPaddingFor(buttonSize, hasStartIcon = icon != null),
    interactionSource: MutableInteractionSource? = null,
    content: @Composable RowScope.() -> Unit,
)
```

```kotlin
var checked by rememberSaveable { mutableStateOf(false) }

ToggleButton(checked = checked, onCheckedChange = { checked = it }) {
    Icon(Icons.Filled.FormatBold, contentDescription = "Bold")
    Spacer(Modifier.size(ToggleButtonDefaults.IconSpacing))
    Text("Bold")
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `checked` | `Boolean` | — | Whether this toggle button is toggled on or off. |
| `onCheckedChange` | `(Boolean) -> Unit` | — | Called when this toggle button is clicked. |
| `modifier` | `Modifier` | `Modifier` | Applied to this button. |
| `buttonSize` | `ToggleButtonSize` | `ToggleButtonDefaults.size` | Size (`ExtraSmall` / `Small` / `Medium` / `Large` / `ExtraLarge`) controlling height, padding and icon size; `ToggleButtonDefaults.size` is `Small`. |
| `enabled` | `Boolean` | `true` | Controls the enabled state. |
| `icon` | `@Composable (() -> Unit)?` | `null` | Optional icon placed before `content`. |
| `shapes` | `ToggleButtonShapes` | `ToggleButtonDefaults.shapesFor(buttonSize)` | `shape` / `pressedShape` / `checkedShape`; the button morphs between them on interaction when they are `CornerBasedShape`s. |
| `colors` | `ToggleButtonColors` | `ToggleButtonDefaults.colors()` | Container/content colors, separately for the unchecked and `checked` states. |
| `elevation` | `ToggleButtonElevation?` | `ToggleButtonDefaults.elevation()` | Elevation in different states. |
| `border` | `BorderStroke?` | `null` | Border drawn around the container. |
| `contentPadding` | `PaddingValues` | `ToggleButtonDefaults.contentPaddingFor(buttonSize, hasStartIcon = icon != null)` | Spacing between the container and content. |
| `interactionSource` | `MutableInteractionSource?` | `null` | Optional hoisted source for observing/emitting `Interaction`s. |
| `content` | `@Composable RowScope.() -> Unit` | — | Content, e.g. `Icon` and/or `Text`. |

## Notes

- Style variants (`ElevatedToggleButton`, `FilledTonalToggleButton`, `OutlinedToggleButton`) share the same parameter list, with defaults taken from their own `ElevatedToggleButtonDefaults` / `FilledTonalToggleButtonDefaults` / `OutlinedToggleButtonDefaults` objects (`size`, `shapesFor`, `colors()`, `elevation()`, `contentPaddingFor`). `OutlinedToggleButton` has `elevation = null` and `border = OutlinedToggleButtonDefaults.border(enabled, checked)` (no border while checked).
- Not experimental in material3 1.5.0: the `ToggleButton` function carries no `@ExperimentalMaterial3ExpressiveApi` / `@ExperimentalMaterial3Api` annotation in the 1.5.0 sources (earlier alpha builds required `@OptIn(ExperimentalMaterial3ExpressiveApi::class)`).
- Corrected from an earlier revision of this page: the signature above follows the material3 1.5.0 sources (`buttonSize` and `icon` parameters, `ToggleButtonElevation`, `ToggleButtonDefaults.colors()`); `ToggleButtonDefaults.toggleButtonColors()` and the `ButtonDefaults.*` defaults no longer apply. A `TonalToggleButton` function does not exist in the 1.5.0 sources.
- For a single-icon toggle with no text label, use `IconToggleButton` instead.
- For grouped/multi-select toggles inside a `ButtonGroup`, use the `ButtonGroupScope.toggleableItem(checked, label, onCheckedChange, icon, weight, enabled)` scope function rather than this standalone composable; for mutually-exclusive grouped choices use `SegmentedButton`.
- Package: `androidx.compose.material3`.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (`ToggleButton.kt`, retrieved 2026-12-10)

## Related

- [IconToggleButton](./icontogglebutton.md)
- [SegmentedButton](./segmentedbutton.md)
- [ButtonGroup](./buttongroup.md)
- [Button](./button.md)
