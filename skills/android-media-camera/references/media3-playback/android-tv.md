# Android TV

D-pad navigation for Media3 playback on Android TV: delegating key events to `PlayerView`, requesting focus, and Compose handling. Source: https://developer.android.com/media/media3/ui/androidtv

## Signature / Usage

```kotlin
override fun dispatchKeyEvent(event: KeyEvent?): Boolean {
  return playerView.dispatchKeyEvent(event!!) || super.dispatchKeyEvent(event)
}

override fun onCreate(savedInstanceState: Bundle?) {
  super.onCreate(savedInstanceState)
  // ...
  playerView.requestFocus()
  // ...
}
```

When wrapping `PlayerView` in a Compose `AndroidView`, make the `AndroidView` focusable and delegate key events through its modifier (or use the native `Player` composable instead):

```kotlin
AndroidView(
  modifier = modifier.focusable().onKeyEvent { playerView.dispatchKeyEvent(it.nativeKeyEvent) },
  factory = { playerView },
)
```

The `@ExperimentalApi` overload of the `media3-ui-compose-material3` `Player` composable takes `showControls`. Snippet taken from <https://developer.android.com/media/media3/ui/compose-material3>

```kotlin
@Composable
fun Material3Player(player: Player, modifier: Modifier = Modifier) {
  var showControls by remember { mutableStateOf(true) }
  Player(
    player = player,
    modifier = modifier.clickable { showControls = !showControls },
    showControls = showControls,
  )
}
```

## Notes

- D-pad commands arrive as key events at the `Activity`'s `dispatchKeyEvent(KeyEvent)` and must be delegated to the `PlayerView`.
- Requesting focus for the `PlayerView` is important for navigating playback controls and skipping ads; consider doing it in `onCreate`.
- The `Player` composable wraps its `topControls`, `centerControls` and `bottomControls` slots in focus groups connected with `FocusRequester`s. Once controls are visible, sequential focus traversal moves across the three slots without extra `Modifier.focusRequester` wiring between those regions.
- `showControls` defaults to `false`, and `Player` does not intercept key events to toggle control visibility or request initial focus. Use the `@ExperimentalApi` overload that accepts `showControls`, and handle D-pad key events (for example with `Modifier.onKeyEvent`) to show and hide controls and to move initial focus into them.
- The `Material3Player` snippet above toggles controls on click; it is not a D-pad handling example.
- By default the slots are filled with `PlayerDefaults.TopControls`, `CenterControls` and `BottomControls`. When overriding slots, use components that support focus traversal; most Compose components, such as `Slider` or a `Row` of buttons, handle focus out of the box.
- Source: https://developer.android.com/media/media3/ui/androidtv (retrieved 2026-12-23)
- Source: https://developer.android.com/media/media3/ui/compose-material3 (retrieved 2026-12-23)

## Related

- [PlayerView](./player-view.md)
- [Compose UI](./compose-ui.md)
- [Surface types](./surface-types.md)
