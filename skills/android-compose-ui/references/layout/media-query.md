# mediaQuery / derivedMediaQuery / UiMediaScope

Experimental, declarative API for adapting UI to its environment (window size, foldable posture, keyboard, pointer precision, camera/microphone availability, viewing distance), evaluated inside a `UiMediaScope` receiver so recomposition happens only when the queried signal actually changes.

## Signature / Usage

```kotlin
@ExperimentalMediaQueryApi
@Composable
@ReadOnlyComposable
inline fun <T> mediaQuery(query: UiMediaScope.() -> T): T

@ExperimentalMediaQueryApi
@Composable
fun <T> derivedMediaQuery(query: UiMediaScope.() -> T): State<T>

val LocalUiMediaScope: ProvidableCompositionLocal<UiMediaScope>
```

Adapted (not in the official docs): `windowPosture == UiMediaScope.Posture.Tabletop` (1.12.x) is replaced with `windowPosture.isTabletop`, because `UiMediaScope.Posture` no longer exists in 1.13.1.

```kotlin
// enable the experimental flag once, e.g. in Application.onCreate()
ComposeUiFlags.isMediaQueryIntegrationEnabled = true

@Composable
fun VideoPlayer() {
    if (mediaQuery { windowPosture.isTabletop }) {
        TabletopLayout()
    } else {
        FlatLayout()
    }
}

// prefer derivedMediaQuery for frequently-changing signals like window size
val narrowerThanMedium by derivedMediaQuery {
    windowWidth < WindowSizeClass.WIDTH_DP_MEDIUM_LOWER_BOUND.dp
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `UiMediaScope.windowWidth` / `windowHeight` | `Dp` | Current window size; updates frequently, use `derivedMediaQuery`. |
| `UiMediaScope.windowPosture` | `UiMediaScope.WindowPosture` (1.13; `folds: List<WindowFold>`, `isFlat`, `isTabletop`) | Current foldable device posture. `WindowFold(state: FoldState, orientation: FoldOrientation)` with `FoldState` (`Flat`, `HalfOpened`) and `FoldOrientation` (`Horizontal`, `Vertical`). In 1.12.1 the type was `UiMediaScope.Posture` (`Tabletop`, `Book`, `Flat`). |
| `UiMediaScope.pointerPrecision` | `UiMediaScope.PointerPrecision` (`Fine`, `Coarse`, `Blunt`, `None`) | Highest precision among available pointing devices. |
| `UiMediaScope.keyboardKind` | `UiMediaScope.KeyboardKind` (`Physical`, `Virtual`, `None`) | Type of the available keyboard; physical takes precedence over virtual. |
| `UiMediaScope.hasCamera` / `hasMicrophone` | `Boolean` | Whether the device exposes a camera / microphone. |
| `UiMediaScope.viewingDistance` | `UiMediaScope.ViewingDistance` (`Near`, `Medium`, `Far`) | Estimated distance between user and screen. |

## Notes

- Experimental API guarded by `ComposeUiFlags.isMediaQueryIntegrationEnabled`; must be set to `true` before use (e.g. in `Application.onCreate()`), subject to change.
- Use `derivedMediaQuery` instead of `mediaQuery` for high-frequency signals (`windowWidth`, `windowHeight`) — it wraps the result in `derivedStateOf` so recomposition is skipped unless the derived boolean/value actually flips.
- `UiMediaScope` is sourced from `LocalUiMediaScope.current` and updates dynamically as device state changes.
- For Preview/testing, override `LocalUiMediaScope` with a `CompositionLocalProvider` wrapping an object that delegates to the current scope via `by currentUiMediaScope` and overrides individual properties (e.g. forcing a tabletop posture with `windowPosture = UiMediaScope.WindowPosture(listOf(UiMediaScope.WindowFold(UiMediaScope.FoldState.HalfOpened, UiMediaScope.FoldOrientation.Horizontal)))`; in 1.12.x this was `UiMediaScope.Posture.Tabletop`, which no longer exists in 1.13.1).
- Complements `WindowSizeClass`-based adaptive layout: window-size queries are typically expressed against `WindowSizeClass.WIDTH_DP_MEDIUM_LOWER_BOUND` / `WIDTH_DP_EXPANDED_LOWER_BOUND` breakpoints rather than raw pixel thresholds.
- Package: `androidx.compose.ui`.
- Migration (Compose UI 1.12.0): `mediaQuery` became an `inline` function in 1.12.0-alpha01; `mediaQuery` and `derivedMediaQuery` return a generic type `T` instead of `Boolean` since 1.12.0-alpha02. The older signature was `fun mediaQuery(query: UiMediaScope.() -> Boolean): Boolean`. Opt-in annotation is `@ExperimentalMediaQueryApi`.
- 1.12.1 and 1.13.1 sources also contain non-composable variants: `inline fun <T> CompositionLocalAccessorScope.mediaQuery(...)` and `inline fun <T> CompositionLocalConsumerModifierNode.mediaQuery(...)`, both `@ExperimentalMediaQueryApi`.
- Migration (1.12 → 1.13): `UiMediaScope.Posture` is replaced by `UiMediaScope.WindowPosture`, which exposes physical `WindowFold`s; the explicit `Book` posture is removed (1.13.0-beta01 release notes). Still `@ExperimentalMediaQueryApi` and gated by `ComposeUiFlags.isMediaQueryIntegrationEnabled = false` by default in the 1.13.1 sources. Source: https://developer.android.com/jetpack/androidx/releases/compose-ui (retrieved 2026-12-10); https://dl.google.com/android/maven2/androidx/compose/ui/ui-android/1.13.1/ui-android-1.13.1-sources.jar

## Related

- [BoxWithConstraints](./boxwithconstraints.md)
- [Styles API](./styles.md)
