# Crossfade

Simpler alternative to `AnimatedContent` that always crossfades between the initial and target content when `targetState` changes.

## Signature / Usage

```kotlin
@Composable
fun <T> Crossfade(
    targetState: T,
    modifier: Modifier = Modifier,
    animationSpec: FiniteAnimationSpec<Float> = tween(),
    label: String = "Crossfade",
    content: @Composable (T) -> Unit,
)

@Composable
public fun <T> Transition<T>.Crossfade(
    modifier: Modifier = Modifier,
    animationSpec: FiniteAnimationSpec<Float> = tween(),
    contentKey: (targetState: T) -> Any? = { it },
    content: @Composable (targetState: T) -> Unit,
)
```

```kotlin
var currentPage by remember { mutableStateOf("A") }
Crossfade(targetState = currentPage, label = "cross fade") { screen ->
    when (screen) {
        "A" -> Text("Page A")
        "B" -> Text("Page B")
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `targetState` | `T` | — | State that selects which content to display; a change triggers the crossfade. |
| `modifier` | `Modifier` | `Modifier` | Applied to the layout. |
| `animationSpec` | `FiniteAnimationSpec<Float>` | `tween()` | Spec for the alpha animation. |
| `label` | `String` | `"Crossfade"` | Debug label for tooling (`targetState` overload). |
| `contentKey` | `(targetState: T) -> Any?` | `{ it }` | `Transition<T>.Crossfade` only. Key identifying content; states that share a key do not animate between each other. |
| `content` | `@Composable (targetState: T) -> Unit` | — | Content for a given state. |

## Notes

- Use `AnimatedContent` instead when transitions other than a plain fade (slide, scale, size change) are needed.
- `Transition<T>.Crossfade` uses the `Transition`'s target state. It is stable since 1.13.0; no opt-in required.
- Package: `androidx.compose.animation`.
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`Crossfade.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)

## Related

- [AnimatedContent](./animatedcontent.md)
- [Transition](./transition.md)
