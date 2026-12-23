# RangeSlider

Lets users select two bounded values (a range) via two thumbs on a horizontal track. The thumbs cannot cross each other.

## Signature / Usage

```kotlin
@Composable
public fun RangeSlider(
    state: RangeSliderState,
    onValueChange: (ClosedFloatingPointRange<Float>) -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    onValueChangeFinished: (() -> Unit)? = null,
    colors: SliderColors = SliderDefaults.colors(),
    startThumbInteractionSource: MutableInteractionSource = remember { MutableInteractionSource() },
    endThumbInteractionSource: MutableInteractionSource = remember { MutableInteractionSource() },
    startThumb: @Composable (RangeSliderState) -> Unit = {
        SliderDefaults.Thumb(
            interactionSource = startThumbInteractionSource,
            colors = colors,
            enabled = enabled,
        )
    },
    endThumb: @Composable (RangeSliderState) -> Unit = {
        SliderDefaults.Thumb(
            interactionSource = endThumbInteractionSource,
            colors = colors,
            enabled = enabled,
        )
    },
    track: @Composable (RangeSliderState) -> Unit = { rangeSliderState ->
        SliderDefaults.Track(
            colors = colors,
            enabled = enabled,
            rangeSliderState = rangeSliderState,
        )
    },
)

@Composable
public fun rememberRangeSliderState(
    startValue: Float = 0f,
    endValue: Float = 1f,
    @IntRange(from = 0) steps: Int = 0,
    trackRange: ClosedFloatingPointRange<Float> = 0f..1f,
): RangeSliderState
```

```kotlin
@Preview
@Sampled
@Composable
fun StepRangeSliderSample() {
    val rangeSliderState =
        rememberRangeSliderState(
            0f,
            100f,
            trackRange = 0f..100f,
            // Only allow multiples of 10. Excluding the endpoints of `valueRange`,
            // there are 9 steps (10, 20, ..., 90).
            steps = 9,
        )
    Column(modifier = Modifier.padding(horizontal = 16.dp)) {
        val rangeStart = rangeSliderState.startValue.roundToInt()
        val rangeEnd = rangeSliderState.endValue.roundToInt()
        Text(text = "$rangeStart .. $rangeEnd")
        RangeSlider(
            state = rangeSliderState,
            onValueChange = {
                rangeSliderState.startValue = it.start
                rangeSliderState.endValue = it.endInclusive
            },
            onValueChangeFinished = {
                // launch some business logic update with the state you hold
                // viewModel.updateSelectedSliderValue(sliderPosition)
            },
        )
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `state` | `RangeSliderState` | — | Holds `startValue` / `endValue`, `steps` and `trackRange`; create with `rememberRangeSliderState`. |
| `onValueChange` | `(ClosedFloatingPointRange<Float>) -> Unit` | — | Callback in which the values should be updated on the state. |
| `modifier` | `Modifier` | `Modifier` | Applied to this range slider. |
| `enabled` | `Boolean` | `true` | Controls the enabled state. |
| `onValueChangeFinished` | `(() -> Unit)?` | `null` | Called when a value change has ended; do not use it to update the values. |
| `colors` | `SliderColors` | `SliderDefaults.colors()` | Resolves thumb/track colors. |
| `startThumbInteractionSource` | `MutableInteractionSource` | `remember { MutableInteractionSource() }` | Interaction source for the start thumb. |
| `endThumbInteractionSource` | `MutableInteractionSource` | `remember { MutableInteractionSource() }` | Interaction source for the end thumb. |
| `startThumb` | `@Composable (RangeSliderState) -> Unit` | `SliderDefaults.Thumb(startThumbInteractionSource, colors, enabled)` | Composable rendering the start thumb. |
| `endThumb` | `@Composable (RangeSliderState) -> Unit` | `SliderDefaults.Thumb(endThumbInteractionSource, colors, enabled)` | Composable rendering the end thumb. |
| `track` | `@Composable (RangeSliderState) -> Unit` | `SliderDefaults.Track(colors, enabled, rangeSliderState)` | Composable rendering the track. |

## Notes

- Package: `androidx.compose.material3`.
- Update the state inside `onValueChange` (`state.startValue = it.start`, `state.endValue = it.endInclusive`), as the KDoc and the official samples do.
- The `value: ClosedFloatingPointRange<Float>` overload (`value`, `onValueChange`, `modifier`, `enabled`, `valueRange`, `steps`, `onValueChangeFinished`, `colors`) is `@Deprecated` in 1.5.0; use the `RangeSliderState` overload. The developer.android.com slider guide may still show the deprecated form.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (Slider.kt, retrieved 2026-12-24)
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-samples-sources.jar (SliderSamples.kt, retrieved 2026-12-24)

## Related

- [Slider](./slider.md)
