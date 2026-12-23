---
source: https://kotlinlang.org/docs/multiplatform/multiplatform-run-tests.html
---

# Test your multiplatform app - tutorial

Tutorial for creating, configuring, and running tests in Kotlin Multiplatform projects: common tests in `commonTest` using `kotlin.test`, plus platform-specific tests for Android and iOS. The tutorial adds all code and tests to the wizard-generated `shared` module.

## Signature / Usage

Dependency for the common test source set in `shared/build.gradle.kts` (added by the wizard even without **Include tests**):

```kotlin
kotlin {
    //...
    sourceSets {
        //...
        commonTest.dependencies {
            implementation(libs.kotlin.test)
        }
    }
}
```

Common unit test (`shared/src/commonTest/kotlin`):

```kotlin
import kotlin.test.Test
import kotlin.test.assertContains
import kotlin.test.assertEquals

class GrepTest {
    companion object {
        val sampleData = listOf(
            "123 abc",
            "abc 123",
            "123 ABC",
            "ABC 123"
        )
    }

    @Test
    fun shouldFindMatches() {
        val results = mutableListOf<String>()
        grep(sampleData, "[a-z]+") {
            results.add(it)
        }

        assertEquals(2, results.size)
        for (result in results) {
            assertContains(result, "abc")
        }
    }
}
```

Run tests for a single target with Gradle:

```shell
# Android local tests
./gradlew :shared:testAndroidHostTest
# iOS simulator tests
./gradlew :shared:iosSimulatorArm64Test
```

To run only some tests, add the `--tests` option with a test class or a pattern, for example `--tests "common.example.search.GrepTest"`.

Platform-specific tests use `expect` / `actual`:

```kotlin
expect fun determineCurrentRuntime(): CurrentRuntime
```

For Android, enable local tests in the `kotlin.android {}` block (added by the wizard by default):

```kotlin
kotlin {
    android {
        //...
        withHostTest {
            isIncludeAndroidResources = true
        }
    }
}
```

Android implementation (`shared/src/androidMain/kotlin`) and its local test (`shared/src/androidHostTest/kotlin`):

```kotlin
actual fun determineCurrentRuntime(): CurrentRuntime {
    val name = System.getProperty("java.vm.name") ?: "Android"

    val version = System.getProperty("java.version")

    return CurrentRuntime(name, version)
}
```

```kotlin
import kotlin.test.Test
import kotlin.test.assertContains
import kotlin.test.assertEquals

class AndroidRuntimeTest {
    @Test
    fun shouldDetectAndroid() {
        val runtime = determineCurrentRuntime()
        assertContains(runtime.name, "OpenJDK")
        assertEquals("21.0", runtime.version)
    }
}
```

iOS implementation (`shared/src/iosMain/kotlin`) and its test (`shared/src/iosTest/kotlin`):

```kotlin
import kotlin.experimental.ExperimentalNativeApi
import kotlin.native.Platform

@OptIn(ExperimentalNativeApi::class)
actual fun determineCurrentRuntime(): CurrentRuntime {
    val name = Platform.osFamily.name.lowercase()
    return CurrentRuntime(name, null)
}
```

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals

class IOSRuntimeTest {
    @Test
    fun shouldDetectOS() {
        val runtime = determineCurrentRuntime()
        assertEquals("ios", runtime.name)
        assertEquals("unknown", runtime.version)
    }
}
```

Run every test in the project with the corresponding test runner (also available in the IDE Gradle tool window under **Tasks | verification**):

```shell
./gradlew allTests
```

## Notes

- Tests fall into two categories: tests for common code (run on every target with a platform-specific runner) and tests for platform-specific code (can use the platform testing framework, such as JUnit on Android).
- Android tests in `androidHostTest` are local tests: they run on the JVM of your computer, not on a device. Tests that run on a device or emulator are instrumented tests and use `androidDeviceTest` (setup in compose-ui/testing.md).
- The `AndroidRuntimeTest` expects the JVM that runs Gradle: the wizard sets JDK 21 in `gradle/gradle-daemon-jvm.properties`. With a different JDK the test fails; replace the expected name and version.
- iOS tests need a macOS device with Xcode installed.
- The `kotlin.test` library provides platform-agnostic annotations and assertions. Annotations such as `Test` map to those of the selected framework or the nearest equivalent. Assertions run through an `Asserter` implementation: JUnit 4, JUnit 5 and TestNG are supported on JVM; in Android local tests `assertEquals()` calls `asserter.assertEquals()` on a `JUnit4Asserter`; iOS tests use the default `Asserter` with the Kotlin/Native test runner.
- Gutter run targets: **android (local)** runs an Android local test on the local JVM with the JUnit 4 runner; for **iosSimulatorArm64** the compiler creates a test binary that the Kotlin/Native test runner executes on an iOS simulator. The shortcut is Ctrl+Shift+F10.
- HTML reports are generated in `shared/build/reports/tests`. `allTests/index.html` combines the results of the Android local tests and the iOS simulator tests; `testAndroidHostTest` and `iosSimulatorArm64Test` contain the per-target reports.
- The tutorial uses `expect` / `actual` for brevity; in more complex code, use interfaces and factory functions.
- Recommendations: use only multiplatform libraries such as `kotlin.test` in common tests and add their dependencies to `commonTest`; use `Asserter` only indirectly; stay within the testing library API; run common tests on each target you support; platform-specific tests can use platform framework features.
- Other multiplatform testing frameworks: [TestBalloon](https://infix-de.github.io/testBalloon/latest/) (all KMP targets, Kotlin Power Assert and other assertion libraries) and [Kotest](https://kotest.io/) (data-driven and property-based testing).
- This page covers `kotlin.test`-based KMP source set tests; for Compose UI tests (`runComposeUiTest`) see compose-ui/testing.md, and for Jetpack Compose test APIs the `android-testing` skill.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/d6459904bae9929642b87dedb9185a1455b8f5d3/topics/multiplatform-run-tests.md (pinned, fetched 2026-12-23)

## Related

- [Compose UI testing](../compose-ui/testing.md)
- [Targets and source sets](../project-structure/targets-and-source-sets.md)
- [Platform-specific APIs](../project-structure/platform-specific-apis.md)
