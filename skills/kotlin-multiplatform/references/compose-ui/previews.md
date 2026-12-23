---
source: https://kotlinlang.org/docs/multiplatform/compose-previews.html
---

# Compose UI previews

Composables annotated with `@Preview` are rendered in the IDE (IntelliJ IDEA and Android Studio) without running an emulator. Compose Hot Reload additionally shows code changes in a live app on the desktop JVM target. Since Compose Multiplatform 1.10.0 the original AndroidX `@Preview` annotation is multiplatform.

## Signature / Usage

Projects created with the wizard are pre-configured (install the Kotlin Multiplatform IDE plugin first). For an existing project with Compose Multiplatform 1.10 or later and AGP 9.0 or later, add the annotation dependency to `commonMain` of the module that contains the shared UI:

```kotlin
kotlin {
    sourceSets {
        commonMain.dependencies {
            implementation("org.jetbrains.compose.ui:ui-tooling-preview:1.13.0")
        }
    }
}
```

Add the tooling dependency to the Android runtime classpath in the top-level `dependencies {}` block:

```kotlin
dependencies {
    androidRuntimeClasspath("org.jetbrains.compose.ui:ui-tooling:1.13.0")
}
```

Annotate a composable:

```kotlin
import androidx.compose.foundation.layout.Box
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.tooling.preview.Preview

@Preview(widthDp = 50, heightDp = 50)
@Composable
fun SquareComposablePreview() {
    Box {
        Text("Hello World")
    }
}
```

Switch the editor to **Split** or **Design** mode to see the preview. If it is empty, build the project or sync it with Gradle files.

Deprecated annotation (`org.jetbrains.compose.ui.tooling.preview.Preview`, for Compose Multiplatform older than 1.10.0), added to `commonMain`:

```kotlin
kotlin {
    sourceSets {
        commonMain.dependencies {
            implementation("org.jetbrains.compose.components:components-ui-tooling-preview:<your-CMP-version>")
        }
    }
}
```

## Options / Props

Examples of `androidx.compose.ui.tooling.preview.Preview` parameters (the same parameters as on Android are supported in common code; full list in the Android documentation):

| Name | Type | Description |
| --- | --- | --- |
| name | — | The display name of the preview |
| group | — | The group name, enabling logical organization and selective display of related previews |
| widthDp | — | The maximum width, in dp |
| heightDp | — | The maximum height, in dp |
| locale | — | The current locale of the application |
| fontScale | — | The scaling factor for fonts, relative to the base density scaling |
| showBackground | — | Whether to apply the default background color to the preview |

Other preview tools in common code, from the same package:

| Annotation | Purpose |
| --- | --- |
| `@PreviewLightDark`, `@PreviewScreenSizes`, `@PreviewFontScale` | Multipreview annotations |
| `@PreviewParameter` with `PreviewParameterProvider` | Pass sample data to a preview |

## Notes

- Previews in common code require an Android target, since previews rely on Android libraries.
- Alternative configurations: CMP 1.10 or later with the deprecated annotation and AGP 9.0 or later; CMP 1.10 or later with the new or deprecated annotation and AGP 8.x; CMP 1.9 with the deprecated annotation and AGP 8.x.
- With AGP 8.x declare the tooling dependency using `debugImplementation` instead of `androidRuntimeClasspath`.
- The deprecated annotation supports a limited number of parameters; since Compose Multiplatform 1.10 the compiler warns on each usage.
- IDE previews support interactive mode, copying a preview as an image, and multiple versions of a composable with different parameters.
- Distance line: Android Studio preview features themselves are documented by android-compose-ui; this page covers the multiplatform setup (annotation artifacts, AGP configuration).
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/d6459904bae9929642b87dedb9185a1455b8f5d3/topics/compose/compose-previews.md (pinned, fetched 2026-12-23)

## Related

- [Compose Hot Reload](../tooling/compose-hot-reload.md)
- [Updating multiplatform projects with Android apps to use AGP 9](../compatibility/agp-9-migration.md)
