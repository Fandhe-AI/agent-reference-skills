# MaterialShapes

Sealed class whose companion object holds 35 predefined Material Design shapes as normalized `RoundedPolygon`s (Circle, Cookie, Clover, Heart, Star, Burst, etc.), for use directly as component shapes or as endpoints in shape-morphing animations via `Morph`.

## Signature / Usage

```kotlin
@ExperimentalMaterial3ExpressiveApi
sealed class MaterialShapes {
    companion object {
        val Circle: RoundedPolygon
        val Square: RoundedPolygon
        val Slanted: RoundedPolygon
        val Arch: RoundedPolygon
        val Fan: RoundedPolygon
        val Cookie9Sided: RoundedPolygon
        val Clover8Leaf: RoundedPolygon
        val Heart: RoundedPolygon
        // + 27 more predefined RoundedPolygon shapes
    }
}

@ExperimentalMaterial3ExpressiveApi
@Composable
fun RoundedPolygon.toShape(startAngle: Int = 0): Shape

@ExperimentalMaterial3ExpressiveApi
@Composable
fun RoundedPolygon.toPath(startAngle: Int = 0): Path
```

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
Box(
    modifier = Modifier
        .clip(MaterialShapes.Cookie9Sided.toShape())
        .background(MaterialTheme.colorScheme.primaryContainer)
)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `MaterialShapes.<Name>` | `RoundedPolygon` | One of 35 predefined, normalized shapes (Circle, Square, Slanted, Arch, Fan, Arrow, SemiCircle, Oval, Pill, Triangle, Pentagon, Diamond, Sunny, VerySunny, Cookie4Sided, Cookie6Sided, Cookie7Sided, Cookie9Sided, Cookie12Sided, Clover4Leaf, Clover8Leaf, Flower, Heart, Bun, Gem, Ghostish, Burst, SoftBurst, Boom, SoftBoom, Puffy, PuffyDiamond, PixelCircle, PixelTriangle, ClamShell). |
| `RoundedPolygon.toShape(startAngle)` | `@Composable` extension fn returning `Shape` | Wraps a `RoundedPolygon` as a scalable, cached `Shape` (e.g. for `Modifier.clip`); `startAngle` rotates the polygon in degrees. |
| `RoundedPolygon.toPath(startAngle)` | `@Composable` extension fn returning `Path` | Converts a `RoundedPolygon` to a remembered `Path`, for drawing or as a `Morph` endpoint. |

## Notes

- Requires `@OptIn(ExperimentalMaterial3ExpressiveApi::class)`; still experimental in material3 1.5.0.
- Distinct from `Shapes` (`shapes.md`): `Shapes` holds the five/eight named `CornerBasedShape` roles read via `MaterialTheme.shapes` for standard component corner rounding, while `MaterialShapes` is a separate library of decorative polygon shapes (not part of the `Shapes` role scale) primarily intended for shape-morphing (`Morph`) and expressive accents (e.g. `FloatingActionButtonMenu` item shapes, avatar/icon containers).
- Package: `androidx.compose.material3`. Built on `androidx.graphics.shapes.RoundedPolygon` / `Morph` (Android Graphics Shapes library).
- Source: https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/1.5.0/material3-android-1.5.0-sources.jar (MaterialShapes.kt, retrieved 2026-12-24)

## Related

- [Shapes](./shapes.md)
- [MaterialExpressiveTheme](./material-expressive-theme.md)
