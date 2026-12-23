# BenchmarkRule (Microbenchmark)

`BenchmarkRule` is a JUnit `@Rule` from `androidx.benchmark:benchmark-junit4` for benchmarking small, hot code paths (data conversions, `RecyclerView` layout, algorithm loops) in-process, inside an instrumented test. It repeats the measured block enough times to produce a stable result, handling warm-up, thermal-throttling detection, and optional CPU clock locking automatically.

## Signature / Usage

```kotlin
@RunWith(AndroidJUnit4::class)
class SampleBenchmark {
    @get:Rule
    val benchmarkRule = BenchmarkRule()

    @Test
    fun benchmarkSomeWork() {
        benchmarkRule.measureRepeated {
            doSomeWork()
        }
    }
}
```

```java
// Java: the equivalent explicit loop
@RunWith(AndroidJUnit4.class)
class SampleBenchmark {
    @Rule
    public BenchmarkRule benchmarkRule = new BenchmarkRule();

    @Test
    public void benchmarkSomeWork() {
        final BenchmarkState state = benchmarkRule.getState();
        while (state.keepRunning()) {
            doSomeWork();
        }
    }
}
```

Module setup:

```kotlin
dependencies {
    androidTestImplementation("androidx.benchmark:benchmark-junit4:1.5.0")
}

android {
    ...
    defaultConfig {
        ...
        testInstrumentationRunner = "androidx.benchmark.junit4.AndroidBenchmarkRunner"
    }
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `benchmarkRule.measureRepeated { }` | Kotlin entry point; runs the lambda repeatedly, excluding JIT warm-up from the reported result. |
| `BenchmarkState.keepRunning()` | Java loop-condition entry point obtained via `benchmarkRule.getState()`; returns `false` once enough iterations have run. |
| `runWithMeasurementDisabled { }` | Kotlin — excludes setup code (e.g. copying test fixtures) from all measurements. |
| `runWithTimingDisabled { }` | Deprecated in 1.4.0 in favor of `runWithMeasurementDisabled`. |
| `benchmarkRule.measureRepeatedOnMainThread { }` | Measurement loop that runs on the main thread, for UI benchmarks. |
| `state.pauseTiming()` / `state.resumeTiming()` | Java equivalent of `runWithMeasurementDisabled` for excluding setup from timing. |

## Notes

- Vary input parameters across iterations for benchmarks that involve caching (e.g. view layout) — otherwise the benchmark measures only the cache hit path, not real work.
- Rooted devices can lock CPU clocks via the `lockClocks` Gradle task (registered on the benchmark project rather than at the top level since 1.4.0) for the most stable results; unrooted devices rely on `Window.setSustainedPerformanceMode()` plus automatic thermal-throttling detection, both enabled by default through the benchmark test runner.
- Since Benchmark `1.3.0-beta01` + AGP `8.4.0+`, the microbenchmark APK is fully AOT-compiled by default (equivalent to Macrobenchmark's `CompilationMode.Full`); opt out with `androidx.benchmark.forceaotcompilation=false` in `gradle.properties`.
- Distinct from Macrobenchmark's `MacrobenchmarkRule`: Microbenchmark measures in-process code directly, while Macrobenchmark launches the target app as a separate process and measures end-to-end scenarios via UI Automator.
- Benchmarks must run non-debuggable (`isDebuggable = false`); the library reports an error otherwise. The module wizard creates a module configured that way.
- The microbenchmark guide's examples still use `runWithTimingDisabled`; new code should use `runWithMeasurementDisabled`.
- Since 1.5.0, `androidx.benchmark.requireAot` defaults to `true`, and `measureRepeated` is rejected on the main thread (use `measureRepeatedOnMainThread`).
- Source: https://developer.android.com/jetpack/androidx/releases/benchmark (fetched 2026-12-23)
- Source: https://developer.android.com/topic/performance/benchmarking/microbenchmark-write (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/benchmark/benchmark-junit4/1.5.0/benchmark-junit4-1.5.0-sources.jar (fetched 2026-12-23)

## Related

- [macrobenchmark-rule.md](./macrobenchmark-rule.md)
