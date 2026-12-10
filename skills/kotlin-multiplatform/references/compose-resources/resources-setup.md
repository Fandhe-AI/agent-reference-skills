---
source: https://kotlinlang.org/docs/multiplatform/compose-multiplatform-resources-setup.html
---

# Setup and configuration for multiplatform resources

Add the resources library dependency, create the `composeResources` directories for each kind of resource, and add qualifier directories (dark theme images, localized strings, and so on).

## Signature / Usage

In the `build.gradle.kts` file of the module where you plan to place the resources (for example, `shared`), add a dependency to the `commonMain` source set:

```kotlin
kotlin {
    //...
    sourceSets {
        commonMain.dependencies {
            implementation("org.jetbrains.compose.components:components-resources:1.13.0")
        }
    }
}
```

Create a `composeResources` directory in the source set directory you want to add resources to (`commonMain` in this example) and organize it by these rules:

- Images go in `drawable`. Rasterized images (JPEG, PNG, BMP, WebP), vector Android XML images (without references to Android resources), and SVG images on all platforms except Android are supported. Put SVG images into the `drawable` directory of a source set that is not compiled for Android; an SVG in `commonMain` builds, but the app fails at runtime on Android.
- Fonts go in `font`.
- Strings go in `values`.
- Other files go in `files`, with any folder hierarchy.

### Custom resource directories

In the `compose.resources {}` block, specify custom resource directories per source set. A custom directory replaces the default `composeResources` directory of its source set and has the same layout (`drawable`, `font`, ...).

```kotlin
compose.resources {
    customDirectory(
        sourceSetName = "jvmMain",
        directoryProvider = provider { layout.projectDirectory.dir("desktopResources") }
    )
}
```

A folder populated by a Gradle task (for example, downloaded files); the task runs automatically before the resources of the source set are processed:

```kotlin
abstract class DownloadRemoteFiles : DefaultTask() {

    @get:OutputDirectory
    abstract val outputDir: DirectoryProperty

    @TaskAction
    fun run() { /* your code for downloading files into outputDir */ }
}

compose.resources {
    customDirectory(
        sourceSetName = "iosMain",
        directoryProvider = tasks.register<DownloadRemoteFiles>("downloadedRemoteFiles") {
            outputDir.set(layout.buildDirectory.dir("downloadedRemoteFiles"))
        }.flatMap { it.outputDir }
    )
}
```

### Resources in an Android library target

To include multiplatform resources in the Android library target, enable Android resources in the `kotlin.android {}` block:

```kotlin
kotlin {
    android {
        androidResources.enable = true
    }
}
```

### Custom web resource paths

`configureWebResources()` is a runtime Kotlin function from the `org.jetbrains.compose.resources` package. Call it in the `main()` function of your web application before the first composition. The `resourcePathMapping` lambda receives the full internal path of a resource (for example, `composeResources/<package of the Res class>/files/myDir/someFile.bin`) and returns the path or URL to load it from; the default mapping is `path -> "./$path"`.

```kotlin
// Maps resources to an application-specific path
configureWebResources {
    resourcePathMapping { path -> "/myApp/resources/$path" }
}

// Maps resources to an external CDN
configureWebResources {
    resourcePathMapping { path -> "https://mycdn.com/myApp/res/$path" }
}
```

## Options / Props

### Qualifiers

Qualifiers present the same resource differently by locale, screen density, or interface theme. All resource types except raw files in `files` support qualifiers, added to directory names with a hyphen. Priority order: language (including region and script), theme, density.

- Qualifier types can be combined: `drawable-en-rUS-mdpi-dark` is an image for English in the United States, 160 DPI, dark theme.
- If no resource matches the requested language or theme, the default resource (without a qualifier) is used. If no resource matches the requested density, the resource with the closest density is used, and if there is none the default resource is used.
- Resources are filtered out in the order of qualifier priorities until only one resource is left: if only one resource matches the requested language, it is used even if its theme or density qualifier does not match. With only `drawable` and `drawable-en-rUS-mdpi-dark` directories, a device with the US English locale and the light theme gets the image from `drawable-en-rUS-mdpi-dark`.

| Qualifier | Values / format |
|-----------|-----------------|
| Language | Two-letter (ISO 639-1) or three-letter (ISO 639-2) code; case-sensitive. The qualifier must match the language code the platform reports, usually two-letter (a device set to Mexican Spanish reports `es-MX`, so `drawable-spa-rMX` is never selected there) |
| Region | Two-letter ISO 3166-1-alpha-2 code with lowercase `r` prefix, e.g. `drawable-es-rMX`; case-sensitive |
| Script / BCP 47 subtag | `b+` prefix, hyphens replaced with `+`: `values-b+zh+Hans`, `values-b+zh+Hant`; also three-digit numeric region codes: `values-b+es+419` (the `r` prefix form such as `values-es-r419` is not resolved correctly) |
| Theme | `light`, `dark` (selected by current system theme) |
| Density | `ldpi` 120 DPI 0.75x; `mdpi` 160 DPI 1x; `hdpi` 240 DPI 1.5x; `xhdpi` 320 DPI 2x; `xxhdpi` 480 DPI 3x; `xxxhdpi` 640 DPI 4x |

#### Fallback for languages with multiple scripts

The platform often reports a locale without a script (for example `zh` or `zh-CN` instead of `zh-Hans` / `zh-Hant`) on Android, desktop, and web; browsers usually report Chinese locales as `zh-CN` or `zh-TW`. A directory with a script qualifier matches a script-less request for the same language. With only one such directory (for example `values-b+zh+Hans`) it is used for script-less requests. With several (`values-b+zh+Hans` and `values-b+zh+Hant`) all of them match `zh`, the library cannot choose one, and the default resource is not used; the app throws an `IllegalStateException` with the `Resource with ID='...' has more than one file` message. Add a script-less directory for every language that has several script-specific directories; script-less requests (`zh`, `zh-CN`) then use it, and requests with a script (`zh-Hans`) use the script-specific directories:

```
commonMain/composeResources/
├── values/                 # Default resources
├── values-zh/              # Resources for `zh` without a script
├── values-b+zh+Hans/
└── values-b+zh+Hant/
```

#### Density fallback

If there is no resource for a specific density, the library looks for the closest higher density first, then the closest lower density, and only then uses the default resource. For example, on a 1.5x screen with only `drawable`, `drawable-mdpi`, and `drawable-xxhdpi` directories, Compose uses the image from the `drawable-xxhdpi` directory.

## Notes

- Resources in an Android library target: the `Res` class and resource accessors are generated regardless of the `androidResources.enable` setting, and the project compiles without it; if the option is disabled, resources are not packaged into the Android artifact and accessing a resource at runtime throws a `MissingResourceException`. Previously (pin 54ca714) the page showed an `androidLibrary { androidResources.enable = true }` block labelled Experimental that required Android Gradle plugin 8.8.0 or later; at pin 0786b7c it shows `kotlin.android {}` and no longer labels the section Experimental.
- `configureWebResources()` applies the mapping to the resources of all modules, and each call replaces the previous mapping; to return to the default, set it explicitly: `configureWebResources { resourcePathMapping { path -> "./$path" } }`. The browser loads the returned path as it follows a link in HTML: a path starting with `/` is resolved from the domain root, an absolute URL (`http://` or `https://`) is used as is (external domain or CDN), any other value (for example `./my-resources/`) is resolved relative to the directory of the current page.
- Dependency: at pin 54ca714 the page used `implementation(compose.components.resources)`; at pin 0786b7c it uses the fully qualified `org.jetbrains.compose.components:components-resources:<Compose Multiplatform version>` (the docs variable `org.jetbrains.compose`, 1.13.0 here).
- Starting with Compose Multiplatform 1.6.10, all necessary resources are included in the publication Maven artifacts. This requires Kotlin 2.0.0 or newer and Gradle 7.6 or newer.
- The resources overview page states: almost all resources are read synchronously in the caller thread (exceptions: raw files and web resources, read asynchronously); a missing resource results in an error on all platforms, except that on web composables such as `painterResource()` and `stringResource()` show an empty placeholder if a resource fails to load, and on iOS and web `Res.getUri()` does not check whether the resource exists; reading big raw files as a stream is not supported yet (use `Res.getUri()` and pass files to a system API, for example kotlinx-io). The previous remark that resources can be placed in any module or source set from 1.6.10 is no longer on the overview page.
- This page configures the Gradle side of the `org.jetbrains.compose.components` resources library; Android's own `res/` resources (covered by android-compose-ui) are a different mechanism.
- Official demo project: https://github.com/JetBrains/compose-multiplatform/tree/master/components/resources/demo
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/compose/compose-multiplatform-resources-setup.md and compose-multiplatform-resources.md (pinned, fetched 2026-12-10)

## Related

- [Using multiplatform resources in your app](./resources-usage.md)
- [Manage local resource environment](./resource-environment.md)
- [Localizing strings](./localize-strings.md)
- [Manage regional formats](./regional-format.md)
