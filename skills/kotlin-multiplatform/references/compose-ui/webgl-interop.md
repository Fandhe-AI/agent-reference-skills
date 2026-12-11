---
source: https://kotlinlang.org/docs/multiplatform/compose-webgl-interop.html
---

# WebGL interoperability

Experimental API for drawing WebGL graphics into a texture with `WebGLRenderTarget` and displaying it in the Compose UI of a web app, including integration of JavaScript WebGL renderers such as three.js.

## Signature / Usage

Render a WebGL texture: create a `WebGLRenderTarget` with `rememberWebGLRenderTarget()` (size as `IntSize` in pixels or `DpSize`), draw with the target's `webGLContext` inside `target.render()`, and pass `target.painter` to `Image()`. The API works with both Kotlin/Wasm and Kotlin/JS web targets; add the code to `wasmJsMain`, `jsMain`, or a shared `webMain` source set.

```kotlin
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.withFrameNanos
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.webgl.rememberWebGLRenderTarget
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import kotlin.math.sin
import org.khronos.webgl.WebGLRenderingContext

@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun ColorPulse() {
    val target = rememberWebGLRenderTarget(IntSize(64, 64))

    if (target == null) {
        Text("WebGL rendering is unavailable")
        return
    }

    LaunchedEffect(target) {
        var phase = 0f
        var previousFrameTimeNanos = 0L

        while (true) {
            withFrameNanos { frameTimeNanos ->
                target.render {
                    val deltaNanos = if (previousFrameTimeNanos == 0L) {
                        0L
                    } else {
                        frameTimeNanos - previousFrameTimeNanos
                    }
                    previousFrameTimeNanos = frameTimeNanos
                    phase += deltaNanos / 1_000_000_000f * 1.5f
                    val level = sin(phase) * 0.5f + 0.5f

                    with(target.webGLContext) {
                        // Fills the texture with the pulse color
                        disable(WebGLRenderingContext.SCISSOR_TEST)
                        clearColor(0.15f * level, 0.55f * level, level, level)
                        clear(WebGLRenderingContext.COLOR_BUFFER_BIT)
                    }
                }
            }
        }
    }

    Image(
        painter = target.painter,
        contentDescription = "Pulsing blue WebGL texture",
        modifier = Modifier.size(200.dp).clip(RoundedCornerShape(16.dp))
    )
}
```

Integrate a JavaScript WebGL renderer: draw into `target.framebuffer` inside `target.render()`. `target` is a `WebGLRenderTarget`; `renderer`, `scene`, and `camera` are your three.js objects; `threeTarget` is the render target for three.js, and its dimensions match `target.size`.

```kotlin
target.render {
    renderer.resetState()
    renderer.setRenderTargetFramebuffer(threeTarget, target.framebuffer)
    renderer.setRenderTarget(threeTarget)
    try {
        renderer.render(scene, camera)
    } finally {
        // Restores the default framebuffer for Compose
        renderer.setRenderTarget(null)
    }
}
```

Clean up the renderer in the composable that owns it:

```kotlin
DisposableEffect(renderer, target) {
    onDispose {
        renderer.dispose()
        target.markGLStateStale()
    }
}
```

## Notes

- Experimental: the whole page is labelled Experimental (introduced in Compose Multiplatform 1.13.0).
- Use cases: custom graphics (shapes, animations, shader effects) and JavaScript renderers (3D scenes or animated characters); also video frames alongside Compose controls, or HTML content as a texture through the HTML-in-Canvas API where the browser supports it.
- JavaScript renderer steps: define Kotlin bindings for the library with Kotlin/Wasm or Kotlin/JS JavaScript interoperability; initialize the renderer with the target's `htmlCanvas` and `webGLContext` and let Compose manage the canvas size and context lifetime; if the renderer caches graphics state, reset it before drawing (three.js provides `renderer.resetState()`); use `DisposableEffect()` to release the renderer's resources, and call `target.markGLStateStale()` afterward if cleanup modifies the shared WebGL context.
- Signatures checked against the `ui-js` 1.13.0 sources jar (`androidx/compose/ui/platform/webgl/WebGLRenderTarget.web.kt`): `rememberWebGLRenderTarget(...)` (two `@Composable` overloads, `@ExperimentalComposeUiApi`), and `WebGLRenderTarget` with `htmlCanvas`, `webGLContext`, `framebuffer`, `painter`, `render(block: () -> Unit): Boolean`, and `markGLStateStale()`; no discrepancy with the source page found (checked 2026-12-10).
- Distance line: this is the web-specific Compose Multiplatform API (`androidx.compose.ui.platform.webgl`); three.js itself belongs to the threejs skill and its React renderer to react-three-fiber.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/compose/compose-webgl-interop.md (pinned, fetched 2026-12-10)

## Related

- [Web CSS styles and viewport](./web-css-styles.md)
- [What's new in Compose Multiplatform 1.13.0](../compatibility/whats-new-compose-1-13.md)
