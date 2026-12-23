# Compose Preview Screenshot Testing

Host-side (no device/emulator) screenshot testing built on `@Preview` composables. Annotating a preview with `@PreviewTest` turns it into a screenshot test that renders the preview, compares it against a stored reference image, and produces an HTML test report. The recommended setup is AGP test suites (Experimental); the standalone `com.android.compose.screenshot` plugin is no longer maintained.

## Signature / Usage

Enable screenshot testing and test suite support in the root `gradle.properties`:

```properties
android.experimental.enableScreenshotTest=true
android.experimental.testSuiteSupport=true
```

Define the suite in the module's `build.gradle.kts`:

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

Put the tests in `{module}/src/{suiteName}/kotlin/`:

```kotlin
package com.example.app

import androidx.compose.runtime.Composable
import androidx.compose.ui.tooling.preview.Preview
import com.android.tools.screenshot.PreviewTest
import com.example.app.ui.theme.AppTheme

@PreviewTest
@Preview(showBackground = true)
@Composable
fun ForYouScreenPreview() {
    AppTheme {
        ForYouScreen(isSyncing = false)
    }
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `android.experimental.enableScreenshotTest` | Gradle property that enables screenshot testing. |
| `android.experimental.testSuiteSupport` | Gradle property that enables test suite support. |
| `testOptions.screenshotTests.create(suiteName)` | Declares a screenshot test suite with `engineVersion`, `targetVariants` and `dependencies`. |
| `@PreviewTest` | Marks a `@Preview` function as a screenshot test target. |
| `./gradlew update{Variant}{SuiteName}{Target}TestSuite` | Generates or updates reference images, saved to `{module}/src/{suiteName}{Target}{Variant}/reference/`. Example: `./gradlew updateDemoDebugScreenshotTestDefaultTestSuite`. |
| `./gradlew test{Variant}{SuiteName}{Target}TestSuite` | Renders fresh screenshots and compares them with the references. Report: `{module}/build/reports/tests/{taskName}/index.html`. |

## Notes

- Requires Android Studio Rabbit 1 Canary 4+, AGP 9.5.0-alpha03+, Compose Screenshot Engine 0.0.1-alpha16+, JDK 17+, and Compose enabled for the project.
- AGP test suites are in active development; their APIs and DSL syntax might change between releases (checked 2026-12-23).
- A module can declare several suites and target specific build variants.
- For instrumented, device-rendered node captures inside a regular `ComposeTestRule` test, see `screenshot-testing.md` (`captureToImage`) instead.
- Source: https://developer.android.com/studio/preview/compose-screenshot-testing-with-testsuites (fetched 2026-12-23)
- Source: https://developer.android.com/studio/preview/compose-screenshot-testing (fetched 2026-12-23)

### Legacy standalone plugin

The `com.android.compose.screenshot` plugin is no longer maintained. It needed the plugin, `screenshotTestImplementation` dependencies and a `screenshotTest` source set (Gradle-only use: AGP 8.5.0+, Kotlin 1.9.20+, JDK 17+; Kotlin Multiplatform is not supported). The migration guide shows its configuration as follows.

```kotlin
// In build.gradle.kts
plugins {
    alias(libs.plugins.screenshot)
}

dependencies {
    screenshotTestImplementation(libs.androidx.compose.ui.tooling)
    screenshotTestImplementation("com.android.tools.screenshot:screenshot-validation-api:0.0.1-alpha16")
}
```

| Concept | Legacy setup | AGP test suites |
|---------|--------------|-----------------|
| Update task | `./gradlew updateDebugScreenshotTest` | `./gradlew update{Variant}{SuiteName}{Target}TestSuite` |
| Test task | `./gradlew validateDebugScreenshotTest` | `./gradlew test{Variant}{SuiteName}{Target}TestSuite` |
| Reference path | `src/screenshotTestDebug/reference` | `src/{suiteName}{Target}{Variant}/reference` |
| Report path | `build/reports/screenshotTest/debug/` | `build/reports/tests/{taskName}/` |

## Related

- [screenshot-testing](./screenshot-testing.md)
