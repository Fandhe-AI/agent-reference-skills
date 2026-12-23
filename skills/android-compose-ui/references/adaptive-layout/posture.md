# Posture

Describes the physical folding posture of the current window, exposed as `WindowAdaptiveInfo.windowPosture`.

## Signature / Usage

```kotlin
@Immutable
public class Posture(
    public val isTabletop: Boolean = false,
    public val hingeList: List<HingeInfo> = emptyList(),
)
```

```kotlin
val windowAdaptiveInfo = currentWindowAdaptiveInfo()
val posture = windowAdaptiveInfo.windowPosture
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `isTabletop` | `Boolean` | `false` | Whether the window is in tabletop posture. |
| `hingeList` | `List<HingeInfo>` | `emptyList()` | Hinges that are relevant to layout decisions. |

## Notes

- No opt-in annotation on `Posture` or `WindowAdaptiveInfo` in 1.3.0.
- `currentWindowAdaptiveInfo()` in the usage snippet is deprecated; new code should call `currentWindowAdaptiveInfoV2()`.
- `Posture` wraps information derived from `androidx.window.layout.FoldingFeature` and is used by `calculatePaneScaffoldDirective` to decide pane placement around hinges (e.g. `AvoidSeparating` hinge policy).
- Package: `androidx.compose.material3.adaptive`.
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/adaptive/adaptive-android/1.3.0/adaptive-android-1.3.0-sources.jar (retrieved 2026-12-24)

## Related

- [WindowAdaptiveInfo](./window-adaptive-info.md)
- [PaneScaffoldDirective](./pane-scaffold-directive.md)
- [FoldingFeature](./folding-feature.md)
