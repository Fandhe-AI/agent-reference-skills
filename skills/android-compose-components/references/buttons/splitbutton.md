# SplitButtonLayout

Layout component that groups two buttons: a leading button for the primary action and a trailing button for a secondary, contextually-related action (e.g. opening a dropdown menu).

## Signature / Usage

```kotlin
@Composable
public fun SplitButtonLayout(
    leadingButton: @Composable () -> Unit,
    trailingButton: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    spacing: Dp = SplitButtonDefaults.Spacing,
)
```

```kotlin
@Sampled
@Composable
@Preview
fun SplitButtonWithTextSample() {
    var checked by rememberSaveable { mutableStateOf(false) }

    SplitButtonLayout(
        leadingButton = {
            SplitButtonDefaults.LeadingButton(onClick = { /* Do Nothing */ }) { Text("My Button") }
        },
        trailingButton = {
            val description = "Toggle Button"
            // Icon-only trailing button should have a tooltip for a11y.
            TooltipBox(
                positionProvider =
                    TooltipDefaults.rememberTooltipPositionProvider(TooltipAnchorPosition.Above),
                tooltip = {
                    PlainTooltip(
                        modifier =
                            Modifier.semantics {
                                // TODO(b/496338253): Remove this modifier once bug where tooltip
                                //  text is not announced by a11y screen readers is resolved.
                                liveRegion = LiveRegionMode.Assertive
                                paneTitle = description
                            }
                    ) {
                        Text(description)
                    }
                },
                state = rememberTooltipState(),
            ) {
                SplitButtonDefaults.TrailingButton(
                    checked = checked,
                    onCheckedChange = { checked = it },
                    modifier =
                        Modifier.semantics {
                            stateDescription = if (checked) "Expanded" else "Collapsed"
                            contentDescription = description
                        },
                ) {
                    val rotation: Float by
                        animateFloatAsState(
                            targetValue = if (checked) 180f else 0f,
                            label = "Trailing Icon Rotation",
                        )
                    Icon(
                        Icons.Filled.KeyboardArrowDown,
                        modifier =
                            Modifier.size(SplitButtonDefaults.TrailingIconSize).graphicsLayer {
                                this.rotationZ = rotation
                            },
                        contentDescription = "Localized description",
                    )
                }
            }
        },
    )
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `leadingButton` | `@Composable () -> Unit` | — | Leading button content. May be a custom composable or built with `SplitButtonDefaults.LeadingButton`. |
| `trailingButton` | `@Composable () -> Unit` | — | Trailing button content. May be a custom composable or built with `SplitButtonDefaults.TrailingButton`. |
| `modifier` | `Modifier` | `Modifier` | Applied to this split button container. |
| `spacing` | `Dp` | `SplitButtonDefaults.Spacing` | Horizontal distance separating the leading and trailing buttons. |

## Notes

- `SplitButtonDefaults` provides pre-built style variants for each slot: `LeadingButton`/`TrailingButton` (filled), `TonalLeadingButton`/`TonalTrailingButton`, `OutlinedLeadingButton`/`OutlinedTrailingButton`, `ElevatedLeadingButton`/`ElevatedTrailingButton`.
- Not experimental — no `@ExperimentalMaterial3Api` / `@ExperimentalMaterial3ExpressiveApi` annotation on the public `SplitButtonLayout` composable. The sample above uses `TooltipBox`, which is `@ExperimentalMaterial3Api`; its file declares `@file:OptIn(ExperimentalMaterial3Api::class)`.
- Package: `androidx.compose.material3`.
- There is no `SplitButton` composable in material3 1.5.0; the layout is `SplitButtonLayout`.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (SplitButton.kt, retrieved 2026-12-24)
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-samples-sources.jar (SplitButtonSamples.kt, retrieved 2026-12-24)

## Related

- [Button](./button.md)
