# MacrobenchmarkRule

`MacrobenchmarkRule` is a JUnit `@Rule` from the `androidx.benchmark:benchmark-macro-junit4` library that measures large-scale, end-to-end use cases of an app under test — app startup, scrolling, animations — running the target app as a separate process launched via UI Automator. Results (min/median/max) are printed to the Android Studio console, written as JSON for CI, and paired with a Perfetto system trace per iteration.

## Signature / Usage

```kotlin
@LargeTest
@RunWith(AndroidJUnit4::class)
class SampleStartupBenchmark {
    @get:Rule
    val benchmarkRule = MacrobenchmarkRule()

    @Test
    fun startup() = benchmarkRule.measureRepeated(
        packageName = "com.example.app",
        metrics = listOf(StartupTimingMetric()),
        iterations = 5,
        startupMode = StartupMode.COLD,
    ) {
        pressHome()
        startActivityAndWait()
    }
}
```

Adapted (not in the official docs): assembled for a `com.android.test` module with benchmark 1.5.0, UI Automator 2.4.1 and `ext:junit` 1.3.0.

```kotlin
// macrobenchmark/build.gradle.kts (separate androidx.test module, no application id overlap with :app)
plugins {
    id("com.android.test")
    id("org.jetbrains.kotlin.android")
}

android {
    targetProjectPath = ":app"
    experimentalProperties["android.experimental.self-instrumenting"] = true
}

dependencies {
    implementation("androidx.test.ext:junit:1.3.0")
    implementation("androidx.test.uiautomator:uiautomator:2.4.1")
    implementation("androidx.benchmark:benchmark-macro-junit4:1.5.0")
}
```

## Options / Props

`measureRepeated` (the sole entry point of `MacrobenchmarkRule`):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `packageName` | `String` | — | Target app package to launch and measure; must not be the macrobenchmark module's own package. |
| `metrics` | `List<Metric>` | — | One or more of `StartupTimingMetric`, `FrameTimingMetric`, `TraceSectionMetric`, `ArtMetric`, `PowerMetric`. |
| `iterations` | `Int` | — | Number of measured runs; each produces its own trace file. |
| `startupMode` | `StartupMode?` | `null` | `COLD` kills the process before `measureBlock`; `WARM` restarts the Activity without killing the process; `HOT` keeps the app in the foreground. `null` when the measurement isn't startup-related (e.g. pure scroll benchmarks). |
| `compilationMode` | `CompilationMode` | `CompilationMode.DEFAULT` | Controls AOT/Baseline Profile compilation state before measuring; see `compilation-mode.md`. |
| `setupBlock` | `MacrobenchmarkScope.() -> Unit` | `{}` | Runs before each iteration's measurement and is excluded from timing; typical use is `pressHome()`. |
| `measureBlock` | `MacrobenchmarkScope.() -> Unit` | — | The measured block; typically `startActivityAndWait()` plus UI Automator interactions (`device.findObject`, `fling`, etc.). |

## Notes

- Macrobenchmark tests live in a dedicated `com.android.test` module (not `androidTest` inside `:app`), since the library launches the target app as a separate process and instruments it externally via UI Automator.
- `StartupMode.COLD` is required to get a representative `timeToInitialDisplayMs`; reusing a warm process under `COLD` mode is a common source of misleading results.
- Emulators are discouraged because results aren't representative of real end-user performance (and Macrobenchmark errors out on a low-battery device); the target app should be non-debuggable and preferably minified (release-like, signed as the "benchmark" build type) for realistic numbers.
- The release page shows `androidTestImplementation` for the dependency. A `com.android.test` module like the one above uses `implementation`, as the official MacrobenchmarkSample `macrobenchmark` module does.
- Since Macrobenchmark 1.5, `MacrobenchmarkScope` extends `UiAutomatorTestScope`, so UI Automator 2.4 APIs such as `onElement { ... }.click()` are available inside the measure and setup blocks.
- Source: https://developer.android.com/jetpack/androidx/releases/benchmark (fetched 2026-12-23)
- Source: https://github.com/android/performance-samples/blob/main/MacrobenchmarkSample/macrobenchmark/build.gradle.kts (fetched 2026-12-23)

## Related

- [macrobenchmark-metrics.md](./macrobenchmark-metrics.md)
- [compilation-mode.md](./compilation-mode.md)
- [microbenchmark-rule.md](./microbenchmark-rule.md)
