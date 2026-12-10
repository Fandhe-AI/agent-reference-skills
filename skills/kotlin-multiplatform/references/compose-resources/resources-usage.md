---
source: https://kotlinlang.org/docs/multiplatform/compose-multiplatform-resources-usage.html
---

# Using multiplatform resources in your app

After setup, build the project to generate the `Res` class and accessors; rebuild or re-import the project to regenerate them.

## Signature / Usage

Import the generated class and accessors (`project` = project name, `shared` = module holding the resource directories, `Res` = default class name, `example_image` = file `composeResources/drawable/example_image.png`):

```kotlin
import project.shared.generated.resources.Res
import project.shared.generated.resources.example_image
```

```kotlin
Image(
    painter = painterResource(Res.drawable.my_image),
    contentDescription = null
)
```

### Customizing accessor class generation

```kotlin
compose.resources {
    publicResClass = true
    packageOfResClass = "me.sample.library.resources"
    nameOfResClass = "MyRes"
    generateResClass = always
}
```

| Name | Type | Description |
|------|------|-------------|
| publicResClass | Boolean | `true` makes the generated class public. Default: internal. |
| packageOfResClass | String | Assigns the generated class to a package. Default: `{group name}.{module name}.generated.resources`. |
| nameOfResClass | String | Changes the name of the generated class. Default: `Res`. |
| generateResClass | `auto` / `always` / `never` | `auto` (default): generates the class only if the project has an explicit `implementation` or `api` dependency on the resource library. `always`: unconditionally generates it (useful when the resource library is only available transitively). `never`: disables generation. |

Besides `Res` and the accessors, the generated package also contains the generated maps for accessing resources by string IDs, such as `allDrawableResources`.

### Images

Drawable resources as simple images, rasterized images, or XML vectors. SVG is supported on all platforms except Android: an SVG in `commonMain` builds for Android, but the app throws an `IllegalStateException` with the `Android platform doesn't support SVG format` message at runtime, so place SVG images in the `composeResources/drawable` directory of a source set that is not compiled for Android (for example a custom `nonAndroidMain` source set as in the demo project).

```kotlin
@Composable
fun painterResource(resource: DrawableResource): Painter {...}

@Composable
fun imageResource(resource: DrawableResource): ImageBitmap {...}

@Composable
fun vectorResource(resource: DrawableResource): ImageVector {...}
```

- `painterResource()` loads a `BitmapPainter` for `.png`, `.jpg`, `.bmp`, `.webp`, or a `VectorPainter` for Android XML vector drawables (same format as Android, without external references to Android resources). It works synchronously on all targets except web, where it returns an empty `Painter` for the first composition and the loaded image in subsequent recompositions. Starting with Compose Multiplatform 1.13.0, the experimental suspend function `awaitPendingResourceStateLoads()` waits until all pending asynchronous resource loads are complete (failed or canceled loads are also considered complete), for example in screenshot tests.

Drawing on a canvas (offsets and sizes in a `DrawScope` are in pixels):

```kotlin
val myImageRaster = imageResource(Res.drawable.my_image_raster)
val myImageVectorPainter = rememberVectorPainter(vectorResource(Res.drawable.my_image_vector))

Canvas(modifier = Modifier.fillMaxSize()) {
    // Inside the lambda, `this` is an instance of `DrawScope`, which provides `drawImage()` and `translate()`
    drawImage(image = myImageRaster, topLeft = Offset(20f, 20f))
    translate(left = 20f, top = myImageRaster.height + 40f) {
        // The `Painter.draw()` function uses both the `DrawScope` and `Painter` as receivers
        with(myImageVectorPainter) {
            draw(Size(200f, 200f))
        }
    }
}
```

### Icons

Vector Android XML icons from Material Symbols: download from Google Fonts Icons (Android tab), add the XML to `drawable`, set `android:fillColor` to `#000000` (only hexadecimal color values are supported; references to Android resources such as `@android:color/white` crash the app with `java.lang.IllegalArgumentException: Invalid color value`), and note that `android:tint` is ignored; adjust the icon color with the `Image.colorFilter` parameter as shown below. Then build.

```xml
<vector xmlns:android="http://schemas.android.com/apk/res/android"
     android:width="24dp"
     android:height="24dp"
     android:viewportWidth="960"
     android:viewportHeight="960">
     <path
         android:fillColor="#000000"
         android:pathData="..."/>
</vector>
```

```kotlin
Image(
    painter = painterResource(Res.drawable.ic_sample_icon),
    contentDescription = "Sample icon",
    modifier = Modifier.size(24.dp),
    colorFilter = ColorFilter.tint(Color.Blue)
)
```

### Strings

String resources live in XML files in `composeResources/values`; a static accessor is generated for each item. Supported escapes: `\n`, `\t`, `\uXXXX`. Special XML characters like `@` or `?` need no escaping (unlike Android strings).

```xml
<resources>
    <string name="app_name">My awesome app</string>
    <string name="title">Some title</string>
</resources>
```

```kotlin
@Composable
fun stringResource(resource: StringResource): String {...}

@Composable
fun stringResource(resource: StringResource, vararg formatArgs: Any): String {...}

suspend fun getString(resource: StringResource): String

suspend fun getString(resource: StringResource, vararg formatArgs: Any): String
```

```kotlin
Text(stringResource(Res.string.app_name))

coroutineScope.launch {
    val appName = getString(Res.string.app_name)
}
```

**String templates.** Arguments have basic support. Use `%<number>` with a `$d` or `$s` suffix; the two suffixes behave identically and no others are supported (`%1$s` can display a fractional number, for example `Text(stringResource(Res.string.price, 100.1f))` with `<string name="price">Price: %1$s</string>` shows "Price: 100.1").

```xml
<resources>
    <string name="str_template">Hello, %2$s! You have %1$d new messages.</string>
</resources>
```

```kotlin
Text(stringResource(Res.string.str_template, 100, "User_name"))
```

**String arrays** (accessed as `List<String>`):

```xml
<string-array name="str_arr">
    <item>item ★</item>
    <item>item ⌘</item>
    <item>item ½</item>
</string-array>
```

```kotlin
@Composable
fun stringArrayResource(resource: StringArrayResource): List<String> {...}

suspend fun getStringArray(resource: StringArrayResource): List<String>
```

```kotlin
val arr = stringArrayResource(Res.array.str_arr)
if (arr.isNotEmpty()) Text(arr[0])
```

**Plurals.** Same concept and base implementation as Android quantity strings. Variants: `zero`, `one`, `two`, `few`, `many`, `other` (not all are considered for every language; for example `zero` is ignored for English; rely on a language specialist, and consider quantity-neutral formulations such as "Books: 1" where they do not worsen the user experience). A `plurals` collection is referenced by its `name` attribute (not the XML file name) and can share a `<resources>` element with other simple resources.

```xml
<plurals name="new_message">
    <item quantity="one">%1$d new message</item>
    <item quantity="other">%1$d new messages</item>
</plurals>
```

```kotlin
@Composable
fun pluralStringResource(resource: PluralStringResource, quantity: Int): String {...}

@Composable
fun pluralStringResource(resource: PluralStringResource, quantity: Int, vararg formatArgs: Any): String {...}

suspend fun getPluralString(resource: PluralStringResource, quantity: Int): String

suspend fun getPluralString(resource: PluralStringResource, quantity: Int, vararg formatArgs: Any): String
```

```kotlin
Text(pluralStringResource(Res.plurals.new_message, 1, 1))
```

**Environment-specific strings in non-composable code.** `getString()`, `getStringArray()`, and `getPluralString()` have overloads that accept `ResourceEnvironment` as the first parameter. `getSystemResourceEnvironment()` returns the environment based on the current system settings (the default for the overloads without it); `rememberResourceEnvironment()` is composable and returns the environment of the current composition, including settings overridden in the app, so call it in composable code and pass the result on:

```kotlin
coroutineScope.launch {
    val appName = getString(getSystemResourceEnvironment(), Res.string.app_name)
}
```

```kotlin
val environment = rememberResourceEnvironment()

LaunchedEffect(environment) {
    val appName = getString(environment, Res.string.app_name)
}
```

### Fonts

Store fonts in `composeResources/font`. TTF, OTF, TTC, and variable fonts are supported on all platforms; WOFF and WOFF2 on web and iOS. On desktop, WOFF / WOFF2 support depends on the operating system that runs the app, not on the build target (a font that works on macOS may not load on Windows or Linux). When a font format is not supported, Compose Multiplatform does not report an error and uses the default font instead.

```kotlin
@Composable
fun Font(
    resource: FontResource,
    weight: FontWeight = FontWeight.Normal,
    style: FontStyle = FontStyle.Normal,
    variationSettings: FontVariation.Settings = FontVariation.Settings(weight, style)
): Font
```

```kotlin
val interFont = FontFamily(
    Font(Res.font.Inter_24pt_Regular, FontWeight.Normal),
    Font(Res.font.Inter_24pt_SemiBold, FontWeight.Bold),
)
```

Because `Font()` is a composable function, call it while inside a composition: create the `FontFamily`, `TextStyle`, and `Typography` objects that use `Font()` inside a `@Composable` function.

### Raw files

Raw files go in `composeResources/files` with any hierarchy:

```kotlin
suspend fun readBytes(path: String): ByteArray
```

```kotlin
var bytes by remember {
    mutableStateOf(ByteArray(0))
}
LaunchedEffect(Unit) {
    bytes = Res.readBytes("files/myDir/someFile.bin")
}
Text(bytes.decodeToString())
```

Convert byte arrays into images (bitmap: JPEG, PNG, BMP, WEBP; or XML vector); SVG to `Painter` on every platform except Android:

Make sure the bytes are loaded before decoding them: decoding an empty byte array throws an exception.

```kotlin
var bytesBitmap by remember { mutableStateOf(ByteArray(0)) }
var bytesVector by remember { mutableStateOf(ByteArray(0)) }
LaunchedEffect(Unit) {
    bytesBitmap = Res.readBytes("files/example.png")
    bytesVector = Res.readBytes("files/example.xml")
}

if (bytesBitmap.isNotEmpty()) {
    Image(bytesBitmap.decodeToImageBitmap(), null)
}

if (bytesVector.isNotEmpty()) {
    Image(bytesVector.decodeToImageVector(LocalDensity.current), null)
}
```

```kotlin
var bytesSvg by remember { mutableStateOf(ByteArray(0)) }
LaunchedEffect(Unit) {
    bytesSvg = Res.readBytes("files/example.svg")
}
if (bytesSvg.isNotEmpty()) {
    Image(bytesSvg.decodeToSvgPainter(LocalDensity.current), null)
}
```

`decodeToSvgPainter()` is not available in `commonMain`, because it does not exist on Android; call it from a source set that is not compiled for Android, or use the `expect`/`actual` mechanism.

### Generated maps for resources and string IDs

```kotlin
val Res.allDrawableResources: Map<String, DrawableResource>
val Res.allStringResources: Map<String, StringResource>
val Res.allStringArrayResources: Map<String, StringArrayResource>
val Res.allPluralStringResources: Map<String, PluralStringResource>
val Res.allFontResources: Map<String, FontResource>
```

Compose Multiplatform maps resource file names to string IDs (no map is generated for raw files). The maps are extension properties in the same package as the `Res` class and must be imported explicitly; they have the same visibility as `Res` (internal unless `publicResClass` is `true`). The key is the filename without the extension, with hyphens replaced by underscores (`compose-multiplatform.xml` is `compose_multiplatform`); for strings, string arrays, and plurals the key is the value of the `name` attribute.

```kotlin
import project.shared.generated.resources.allDrawableResources
// ...

Res.allDrawableResources["compose_multiplatform"]?.let { resource ->
    Image(painterResource(resource), null)
}
```

### Resources as Android assets

All multiplatform resources are packed into Android assets, enabling Android Studio previews for composables in Android source sets and direct access from WebViews and media players via `Res.getUri("files/index.html")`.

```kotlin
// androidMain/kotlin/com/example/webview/ResourceWebView.kt
@Composable
@Preview
fun ResourceWebView() {
    MaterialTheme {
        val uri = Res.getUri("files/webview/index.html")

        // Adding a WebView inside AndroidView with layout as full screen.
        AndroidView(factory = {
            WebView(it).apply {
                layoutParams = ViewGroup.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    ViewGroup.LayoutParams.MATCH_PARENT
                )
            }
        }, update = {
            it.loadUrl(uri)
        })
    }
}
```

### Accessing resources from external libraries

`Res.getUri()` takes the project path of a resource and returns a platform-specific URI that external libraries can use:

```kotlin
val uri = Res.getUri("files/myDir/someFile.bin")
```

| Platform | URI example |
|----------|-------------|
| Android | `file:///android_asset/composeResources/<package of the Res class>/files/myDir/someFile.bin` |
| Desktop | `jar:file:/<path to the application JAR>!/composeResources/<package of the Res class>/files/myDir/someFile.bin` in a packaged application, or `file:/<path to the resources directory>/composeResources/<package of the Res class>/files/myDir/someFile.bin` when the resources are not packed into a JAR, for example in tests |
| iOS | `file:///<path to the application bundle>/compose-resources/composeResources/<package of the Res class>/files/myDir/someFile.bin` |
| Web | `<page origin><page path>./composeResources/<package of the Res class>/files/myDir/someFile.bin`, or the URL produced by your custom path mapping |

On web, `Res.getUri()` adds the path of the current page as is; if the page URL ends with a file name (for example `https://example.com/index.html`), the result with the default mapping is not a valid resource URL (`https://example.com/index.html./composeResources/...`), so use a custom path mapping that starts with `/` or `http`. On desktop, a `jar:` URI points to a file inside the application JAR, which cannot be opened with `java.io.File` but can be read with `java.net.URI(uri).toURL().openStream()`; if a library needs a file path, read the resource with `Res.readBytes()` and write it to a file first. If the resource does not exist, `Res.getUri()` throws a `MissingResourceException` on Android and desktop; on iOS and web the path is not checked, so call `Res.readBytes()` with the same path to check existence.

### Remote files

Only files that are part of the application are considered resources. Load remote files with libraries such as Compose ImageLoader, Kamel, or Ktor client, and convert manually downloaded bytes with the decoding functions above.

### Using Java resources

Java resources do not get generated accessors, multimodule support, or localization. Consider transitioning fully to the multiplatform resource library. The implementation uses JVM-only APIs, so place it in a desktop (JVM) source set:

```kotlin
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.graphics.painter.BitmapPainter
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.vector.rememberVectorPainter
import androidx.compose.ui.platform.LocalDensity
import org.jetbrains.compose.resources.decodeToImageBitmap
import org.jetbrains.compose.resources.decodeToImageVector
import org.jetbrains.compose.resources.decodeToSvgPainter

@Composable
internal fun painterResource(
    resourcePath: String
): Painter = when (resourcePath.substringAfterLast(".")) {
    "svg" -> rememberSvgResource(resourcePath)
    "xml" -> rememberVectorXmlResource(resourcePath)
    else -> rememberBitmapResource(resourcePath)
}

@Composable
internal fun rememberBitmapResource(path: String): Painter {
    return remember(path) { BitmapPainter(readResourceBytes(path).decodeToImageBitmap()) }
}

@Composable
internal fun rememberVectorXmlResource(path: String): Painter {
    val density = LocalDensity.current
    val imageVector = remember(density, path) { readResourceBytes(path).decodeToImageVector(density) }
    return rememberVectorPainter(imageVector)
}

@Composable
internal fun rememberSvgResource(path: String): Painter {
    val density = LocalDensity.current
    return remember(density, path) { readResourceBytes(path).decodeToSvgPainter(density) }
}

private object ResourceLoader
private fun readResourceBytes(resourcePath: String): ByteArray =
    ResourceLoader.javaClass.classLoader.getResourceAsStream(resourcePath)
        ?.use { it.readAllBytes() }
        ?: error("Resource not found: $resourcePath")
```

The `painterResource(String)` function has the same name as `org.jetbrains.compose.resources.painterResource()`; check the imports to make sure the intended function is called.

## Notes

- The Kotlin Multiplatform IDE plugin supports Emmet-like shorthand in string XML (for example `test{Example}` expands to `<string name="test">Example</string>`; `1s` / `2d` expand to `%1$s` / `%2$d`; `string-array` / `sa` / `p.test` generate arrays and plurals).
- Android Studio previews of multiplatform composables work only in Android source sets and require an Android Gradle plugin version compatible with your Compose Multiplatform version (see compose-compatibility-and-versioning.md); the docs no longer list specific AGP versions (previously AGP 8.5.2, 8.6.0-rc01, or 8.7.0-alpha04). Since CMP 1.10 the AndroidX `@Preview` works in common code too (an Android target is still required), see previews.md.
- The Java resources snippet is verbatim from the source (at pin 0786b7c the source itself closes the stream with `use { }` and errors on a missing resource). Previously (pin 54ca714) the page said the resources API in the `compose.ui` package was deprecated with Compose Multiplatform 1.7.0 and the snippet read the stream without a null check.
- Fonts: `Font(resource, weight, style)` without `variationSettings` is hidden (`DeprecationLevel.HIDDEN`) in components-resources 1.13.0 in favor of the overload with `variationSettings`; checked against `FontResources.kt` at tag v1.13.0. `awaitPendingResourceStateLoads()` is annotated `@ExperimentalResourceApi` there (`ResourceState.kt`).
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/compose/compose-multiplatform-resources-usage.md (pinned, fetched 2026-12-10)
- Preloading, automatic font fallback, and caching for web targets are covered in the web-resources page.
- `painterResource` here is the `org.jetbrains.compose.resources` function taking a `DrawableResource`; it is not the androidx `painterResource(id: Int)` documented in android-compose-ui (common `androidx.compose` API belongs to that skill).

## Related

- [Setup and configuration for multiplatform resources](./resources-setup.md)
- [Manage local resource environment](./resource-environment.md)
- [Handling web resources](./web-resources.md)
- [Localizing strings](./localize-strings.md)
