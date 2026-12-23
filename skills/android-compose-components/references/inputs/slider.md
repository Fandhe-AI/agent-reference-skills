# Slider

Lets users select a single value from a range by dragging a thumb along a horizontal track.

## Signature / Usage

```kotlin
@Composable
public fun Slider(
    state: SliderState,
    onValueChange: (Float) -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    onValueChangeFinished: (() -> Unit)? = null,
    colors: SliderColors = SliderDefaults.colors(),
    interactionSource: MutableInteractionSource = remember { MutableInteractionSource() },
    thumb: @Composable (SliderState) -> Unit = { _ ->
        SliderDefaults.Thumb(
            interactionSource = interactionSource,
            colors = colors,
            enabled = enabled,
        )
    },
    track: @Composable (SliderState) -> Unit = { sliderState ->
        SliderDefaults.Track(colors = colors, enabled = enabled, sliderState = sliderState)
    },
)

@Composable
public fun rememberSliderState(
    value: Float = 0f,
    @IntRange(from = 0) steps: Int = 0,
    trackRange: ClosedFloatingPointRange<Float> = 0f..1f,
): SliderState
```

```kotlin
@Preview
@Sampled
@Composable
fun StepsSliderSample() {
    val sliderState =
        rememberSliderState(
            // Only allow multiples of 10. Excluding the endpoints of `valueRange`,
            // there are 9 steps (10, 20, ..., 90).
            steps = 9,
            trackRange = 0f..100f,
        )
    Column(modifier = Modifier.padding(horizontal = 16.dp)) {
        Text(text = "%.2f".format(sliderState.value))
        Slider(
            state = sliderState,
            onValueChange = { sliderState.value = it },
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
| `state` | `SliderState` | — | Holds the current value, `steps` and `trackRange`; create with `rememberSliderState`. |
| `onValueChange` | `(Float) -> Unit` | — | Callback in which the value should be updated on the state (e.g. `state.value = it`). |
| `modifier` | `Modifier` | `Modifier` | Applied to this slider. |
| `enabled` | `Boolean` | `true` | Controls the enabled state. |
| `onValueChangeFinished` | `(() -> Unit)?` | `null` | Called when a value change has ended; do not use it to update the slider value. |
| `colors` | `SliderColors` | `SliderDefaults.colors()` | Resolves thumb/track colors in different states. |
| `interactionSource` | `MutableInteractionSource` | `remember { MutableInteractionSource() }` | Source for observing/emitting `Interaction`s. |
| `thumb` | `@Composable (SliderState) -> Unit` | `SliderDefaults.Thumb(interactionSource, colors, enabled)` | Composable rendering the thumb. |
| `track` | `@Composable (SliderState) -> Unit` | `SliderDefaults.Track(colors, enabled, sliderState)` | Composable rendering the track. |

## Notes

- `RangeSlider` is the two-thumb variant for selecting a `ClosedFloatingPointRange<Float>` (min/max); see Related.
- Package: `androidx.compose.material3`.
- This is the Jetpack Compose (Kotlin) API — distinct from the same-named SwiftUI / Ark UI / Chakra UI / fandhe-frontend components.
- Update the state inside `onValueChange` (`state.value = it`), as the KDoc and the official samples do.
- The `value: Float` overload (`value`, `onValueChange`, `modifier`, `enabled`, `valueRange`, `steps`, `onValueChangeFinished`, `colors`, `interactionSource`) is `@Deprecated` in 1.5.0; use the `SliderState` overload. The developer.android.com slider guide may still show the deprecated form.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (Slider.kt, retrieved 2026-12-24)
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-samples-sources.jar (SliderSamples.kt, retrieved 2026-12-24)

## Related

- [RangeSlider](./rangeslider.md)
