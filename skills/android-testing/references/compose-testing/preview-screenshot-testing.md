# Compose Preview Screenshot Testing

Host-side (no device/emulator) screenshot testing built on `@Preview` composables. Annotating a preview with `@PreviewTest` turns it into a screenshot test that renders the preview, compares it against a stored reference image, and produces an HTML diff report on failure.

## Signature / Usage

Enable the experimental property in the project's `gradle.properties`:

```properties
android.experimental.enableScreenshotTest=true
```

Enable the experimental flag in the `android {}` block of the module-level `build.gradle.kts` to use the `screenshotTest` source set:

```kotlin
android {
    experimentalProperties["android.experimental.enableScreenshotTest"] = true
}
```

Add the plugin and libraries to the version catalog:

```toml
[versions]
screenshot = "0.0.1-alpha16"

[plugins]
screenshot = { id = "com.android.compose.screenshot", version.ref = "screenshot"}

[libraries]
screenshot-validation-api = { group = "com.android.tools.screenshot", name = "screenshot-validation-api", version.ref = "screenshot"}
androidx-ui-tooling = { group = "androidx.compose.ui", name = "ui-tooling"}
```

Apply the plugin and add the dependencies in the module-level `build.gradle.kts`:

```kotlin
plugins {
    alias(libs.plugins.screenshot)
}
```

```kotlin
dependencies {
  screenshotTestImplementation(libs.screenshot.validation.api)
  screenshotTestImplementation(libs.androidx.ui.tooling)
}
```

Put the tests in the `screenshotTest` source set, for example `app/src/screenshotTest/kotlin/com/example/yourapp/ExamplePreviewScreenshotTest.kt`:

```kotlin
package com.example.yourapp

import androidx.compose.runtime.Composable
import androidx.compose.ui.tooling.preview.Preview
import com.android.tools.screenshot.PreviewTest
import com.example.yourapp.ui.theme.MyApplicationTheme

@PreviewTest
@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    MyApplicationTheme {
        Greeting("Android!")
    }
}
```

```bash
# Generate/update reference images
./gradlew updateDebugScreenshotTest

# Run tests against the stored reference images
./gradlew validateDebugScreenshotTest
```

## Options / Props

| Name | Description |
|------|-------------|
| `android.experimental.enableScreenshotTest` | Enables screenshot testing; set both in `gradle.properties` and in the module's `experimentalProperties`. |
| `@PreviewTest` | Marks a `@Preview` function as a screenshot test target. |
| `android.compose.screenshot.maxHeapSize` | `gradle.properties` entry (for example `4g`) that raises the maximum heap size of the test JVM. |

## Notes

- Tests live in a dedicated `screenshotTest` source set, separate from `test` / `androidTest`.
- Reference images are stored under `{module}/src/screenshotTest{Variant}/reference` (for example `app/src/screenshotTestDebug/reference`); the HTML report is written to `{module}/build/reports/screenshotTest/preview/{variant}/index.html`.
- Gradle-only usage requires AGP 8.5.0+, plugin 0.0.1-alpha16+, Kotlin 1.9.20+, JDK 17+, and Compose enabled for the project.
- Full IDE integration requires Android Studio Panda 1 Canary 4+, AGP 9.0+, plugin 0.0.1-alpha16+, Kotlin 2.2.10+, JDK 17+, and Compose enabled.
- Supports `@Preview` parameters such as `uiMode`, `fontScale`, and multipreview annotations.
- Not supported for non-Android targets in Kotlin Multiplatform (KMP) projects.
- For instrumented, device-rendered node captures inside a regular `ComposeTestRule` test, see `screenshot-testing.md` (`captureToImage`) instead.
- Source: https://developer.android.com/studio/preview/compose-screenshot-testing (fetched 2026-12-23)
- Source: https://developer.android.com/studio/preview/compose-screenshot-testing-with-testsuites (fetched 2026-12-23)

### Maintenance status and AGP test suites (Experimental)

The official page states that the standalone `com.android.compose.screenshot` plugin is no longer maintained and recommends setting up screenshot tests with AGP test suites using AGP 9.5 or higher. AGP test suites are in active development, their APIs and DSL syntax are subject to change, and they require pre-release tooling: Android Studio Rabbit 1 Canary 4+, AGP 9.5.0-alpha03+, Compose Screenshot Engine 0.0.1-alpha16+, JDK 17+, and Compose enabled for the project.

Enable screenshot testing and test suite support in the root `gradle.properties`:

```properties
android.experimental.enableScreenshotTest=true
android.experimental.testSuiteSupport=true
```

Define the suite in the module's `build.gradle.kts`, and put the tests in `{module}/src/{suiteName}/kotlin/`:

```kotlin
android {
    testOptions {
        screenshotTests.create("screenshotTest") { // suiteName can be customized (for example, "uiTests")
            engineVersion = "0.0.1-alpha16"
            targetVariants.add("demoDebug") // Add specific variants to test

            dependencies {
                implementation(libs.androidx.compose.ui.tooling)
                implementation("com.android.tools.screenshot:screenshot-validation-api:0.0.1-alpha16")
            }
        }
    }
}
```

A module can declare several suites and target specific build variants.

| Concept | Legacy setup | AGP test suites |
|---------|--------------|-----------------|
| Update task | `./gradlew updateDebugScreenshotTest` | `./gradlew update{Variant}{SuiteName}{Target}TestSuite` |
| Test task | `./gradlew validateDebugScreenshotTest` | `./gradlew test{Variant}{SuiteName}{Target}TestSuite` |
| Reference path | `src/screenshotTestDebug/reference` | `src/{suiteName}{Target}{Variant}/reference` |
| Report path | `build/reports/screenshotTest/debug/` | `build/reports/tests/{taskName}/` |

- The official pages disagree on the legacy report path: the migration table above gives `build/reports/screenshotTest/debug/`, while the standalone plugin page gives `{module}/build/reports/screenshotTest/preview/{variant}/index.html`.

## Related

- [screenshot-testing](./screenshot-testing.md)
