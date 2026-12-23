---
source: https://kotlinlang.org/docs/multiplatform/whats-new-compose-113.html
---

# What's new in Compose Multiplatform 1.13.0

Highlights of the 1.13.0 release: content-based sizing for Compose views in SwiftUI and UIKit, saving and autofilling passwords on iOS, WebGL interop, and faster desktop startup with AppCDS and AOT.

## Signature / Usage

Enable the desktop startup optimization with the `aot {}` block:

```kotlin
import org.jetbrains.compose.desktop.application.dsl.AotMode

compose.desktop {
    application {
        buildTypes.release.aot {
            mode = AotMode.AotPrebuild
        }
    }
}
```

Enable system window insets on web (Experimental), then use the standard inset modifiers:

```kotlin
ComposeViewport(configure = { enableBrowserWindowInsets = true }) {
    Box(Modifier.fillMaxSize().safeDrawingPadding()) {
        Text("Content within the safe drawing area")
    }
}
```

## Options / Props

Dependencies for this release:

| Library | Maven coordinates | Based on Jetpack version |
|---------|-------------------|--------------------------|
| Runtime | `org.jetbrains.compose.runtime:runtime*:1.13.0` | Runtime 1.13.0 |
| UI | `org.jetbrains.compose.ui:ui*:1.13.0` | UI 1.13.0 |
| Foundation | `org.jetbrains.compose.foundation:foundation*:1.13.0` | Foundation 1.13.0 |
| Material | `org.jetbrains.compose.material:material*:1.13.0` | Material 1.13.0 |
| Material3 | `org.jetbrains.compose.material3:material3*:1.13.0` | Material3 1.5.0 |
| Material3 Adaptive | `org.jetbrains.compose.material3.adaptive:adaptive*:1.4.0-alpha01` | Material3 Adaptive 1.4.0-alpha03 |
| Lifecycle | `org.jetbrains.androidx.lifecycle:lifecycle-*:2.11.0` | Lifecycle 2.11.0 |
| Navigation | `org.jetbrains.androidx.navigation:navigation-*:2.10.0` | Navigation 2.10.0 |
| Navigation3 | `org.jetbrains.androidx.navigation3:navigation3-*:1.2.0` | Navigation3 1.2.0 |
| Navigation Event | `org.jetbrains.androidx.navigationevent:navigationevent-compose:1.1.0` | Navigation Event 1.1.1 |
| Savedstate | `org.jetbrains.androidx.savedstate:savedstate*:1.4.0` | Savedstate 1.4.0 |
| WindowManager Core | `org.jetbrains.androidx.window:window-core:1.5.1` | WindowManager 1.5.1 |

## Notes

- APIs promoted to Stable (no opt-in needed): creating a `ComposeUIView()` on iOS and configuring it with `ComposeUIViewConfiguration`; configuring `ComposeViewport()` for web with `ComposeViewportConfiguration`; preloading resources for web with the `preload` API.
- Smaller distribution sizes: for web the `skiko.wasm` runtime shrinks from 8.6 MB to 7.4 MB per copy. For desktop, non-target binaries are removed during packaging (for example macOS arm64 artifacts no longer bundle the x86_64 variant), and fonts bundled with a JRE are stripped; opt out by setting `stripJreFonts` to `false` in `compose.desktop.application.nativeDistributions {}`.
- iOS, content-based sizing: Compose views embedded in SwiftUI or UIKit report a preferred size based on the available space. `PreferredSizeReportingStrategy.SizeThatFits` is the default; in SwiftUI keep it on iOS 16 or later, and on earlier iOS versions use `PreferredSizeReportingStrategy.IntrinsicContentSize` and supply sizing proposals manually. See [swiftui-integration](../compose-ios/swiftui-integration.md) and [uikit-integration](../compose-ios/uikit-integration.md).
- iOS, saving and autofilling passwords (Experimental): native prompts to save login credentials and autofill Compose text fields; keep both the username and password fields on screen so iOS recognizes a login form. Due to a known issue the feature is only partially available in 1.13.0, with full support announced for 1.13.1. The snippet on the source page uses `rememberTextFieldState()`, `TextField(state = email)` and `SecureTextField(state = password)`. See [ios-text-input](../compose-ios/ios-text-input.md).
- Web, WebGL interop (Experimental): `WebGLRenderTarget` renders WebGL graphics into a texture that Compose displays, for custom shader effects or an existing JavaScript renderer such as three.js. See [webgl-interop](../compose-ui/webgl-interop.md).
- Web, system window insets (Experimental): set `enableBrowserWindowInsets` to `true` in the `ComposeViewport` configuration and use the standard `WindowInsets` APIs (`WindowInsets.safeDrawing`, `WindowInsets.ime`). For edge-to-edge rendering add `viewport-fit=cover` to the page's viewport `meta` tag (`<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />`); without it the browser applies safe-area padding and reports zero safe-area insets, and Compose Multiplatform logs a warning.
- Web, configurable font fallback: by default fallback fonts are downloaded from Google Fonts (`https://fonts.gstatic.com/s/`); set `fontFallbackUrl` in the window configuration (for example `createComposeWindow(configure = { fontFallbackUrl = "https://custom.fonts.com" }) { ... }`) to change the source, or set it to `null` to disable automatic font fallback.
- Desktop, AppCDS and AOT: Application Class-Data Sharing and Ahead-of-Time caching reduce startup time. On a small demo application, `AotPrebuild` mode cut cold start on macOS (M1 Ultra) from 2017 ms to 424 ms and on Windows (Dell Precision 5690) from 1356 ms to 650 ms; results depend on the application and environment. The source recommends the latest JetBrains Runtime (JBR) 25 for AOT. See [native-distribution](../compose-desktop/native-distribution.md).
- Desktop, smoother window resizing: set `skiko.rendering.macos.metalSynchronousLiveResize` (macOS with Metal) or `skiko.rendering.windows.direct3DSynchronousLiveResize` (Windows with DirectX) to `true` before showing any windows, with `System.setProperty()` or a JVM `-D` flag. Compose content must fill the entire window.
- Distance line: the underlying androidx.compose API belongs to android-compose-ui / android-compose-components and `androidx.window` to android-platform-core; this page covers org.jetbrains.compose / org.jetbrains.androidx artifacts for Compose Multiplatform.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/d6459904bae9929642b87dedb9185a1455b8f5d3/topics/whats-new/whats-new-compose-113.md (pinned, fetched 2026-12-23)

### Breaking changes and migration notes

- `compose.web.targets(...)`: the deprecated API is removed from the Compose Multiplatform Gradle plugin.
- `compose.desktop.currentOs`: the dependency alias is deprecated. Declare each Compose module your code uses directly, for example for Compose UI:

```kotlin
implementation("org.jetbrains.compose.ui:ui:1.13.0")
```

- If the code also uses Foundation or Material directly, add `org.jetbrains.compose.foundation:foundation:1.13.0` or `org.jetbrains.compose.material:material:1.13.0`. The Compose artifacts include binaries for all supported desktop operating systems, and packaging removes the non-target ones.
- Skottie is no longer bundled: add `org.jetbrains.skiko:skiko-skottie` to `commonMain` and, for desktop targets, `org.jetbrains.skiko:skiko-skottie-awt-runtime-all` to `desktopMain`.
- `AlignedToScreen` is renamed to `AlignedToScreenAvailableBounds` and `CenteredOnScreen` to `CenteredInScreenBounds`. The new centering ignores system insets; to keep the previous placement use `WindowPositionProvider.AlignedToScreenAvailableBounds(Alignment.Center)`. See [windows-management](../compose-desktop/windows-management.md).
- Libraries using the experimental `DragAndDropTransferAction` API must be recompiled against 1.13.0 (binary-incompatible change).
- The minimum Android SDK version is now 24, and Android projects require `compileSdk` 37.1.
- JRE fonts are stripped from desktop distributables by default; set `stripJreFonts = false` to keep them.
- Kotlin requirements: Kotlin 2.4.0 or later for Kotlin/Native, 2.4.20 or later for Kotlin/JS and Kotlin/Wasm.

## Related

- [Compatibility and versions](./compose-compatibility-and-versioning.md)
- [What's new in Compose Multiplatform 1.12.2](./whats-new-compose-1-12.md)
- [Compose Hot Reload](../tooling/compose-hot-reload.md)
