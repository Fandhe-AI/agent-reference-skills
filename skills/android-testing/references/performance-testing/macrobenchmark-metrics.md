# Macrobenchmark Metrics

`Metric` implementations passed to `MacrobenchmarkRule.measureRepeated(metrics = ...)` determine what a macrobenchmark captures from each iteration's system trace: startup timing, frame jank, custom trace sections, or device power draw.

## Signature / Usage

```kotlin
benchmarkRule.measureRepeated(
    packageName = "com.example.app",
    metrics = listOf(
        StartupTimingMetric(),
        FrameTimingMetric(),
        TraceSectionMetric("RV CreateView"),
    ),
    iterations = 5,
) {
    startActivityAndWait()
}
```

## Options / Props

| Metric | Constructor | Captures |
|--------|-------------|----------|
| `StartupTimingMetric` | `StartupTimingMetric()` | `timeToInitialDisplayMs` (launch intent → first frame), `timeToFullDisplayMs` (launch intent → `reportFullyDrawn()`, API 30+). |
| `FrameTimingMetric` | `FrameTimingMetric()` | `frameOverrunMs` (positive = dropped/janky frame, Android 12+ only), `frameDurationCpuMs` (UI thread + RenderThread time), `frameCount` (number of frames sampled); reported as p50/p90/p95/p99. |
| `TraceSectionMetric` | `TraceSectionMetric(sectionName: String, mode: Mode = Mode.Sum, label: String = sectionName, targetPackageOnly: Boolean = true)`, or `TraceSectionMetric(sectionNames: List<String>, label: String, mode: Mode = Mode.Sum, targetPackageOnly: Boolean = true)`. `%` works as a wildcard in names | Duration of a named trace section (from `trace { }`, `Trace.beginSection`/`endSection`, or their async variants), combined across matching instances per iteration according to `mode`. Only `Mode.Sum` emits both a duration (`SumMs`) and an occurrence count (`Count`); `Mode.Min` / `Mode.Max` / `Mode.Average` / `Mode.First` each emit a single duration only (`MinMs` / `MaxMs` / `AverageMs` / `FirstMs`), and `Mode.Count` emits only the count — there is no median mode. Experimental. |
| `ArtMetric` | `ArtMetric()` | ART runtime work such as JIT compilation and unoptimized class loading (added in 1.4.0); useful for validating Baseline Profiles. |
| `PowerMetric` | `PowerMetric(type: PowerMetric.Type)`, where `Type` is `Power(categories: Map<PowerCategory, PowerCategoryDisplayLevel> = emptyMap())`, `Energy(categories: ... = emptyMap())`, or `Battery()` | System-wide `power<Category>Uw` / `energy<Category>Uws` for categories `CPU`, `DISPLAY`, `GPU`, `GPS`, `MEMORY`, `MACHINE_LEARNING`, `NETWORK`, `UNCATEGORIZED`. Requires API 29+. Experimental. |

## Notes

- `StartupTimingMetric` results should be read from the **median**, not min/max, since cold-start variance across iterations is high.
- `TraceSectionMetric` combines multiple matching section instances per iteration according to `mode` (default `Sum`); pass `Mode.First` to measure only the first instance, or use distinct section names per code path to isolate them.
- `PowerMetric` measures system-wide power, not per-app — background apps/accounts should be minimized to reduce measurement noise.
- A `%` wildcard such as `TraceSectionMetric("%EntryRow%", ...)` matches composition-tracing sections; those appear only when running with composition tracing.
- In Compose apps, signal fully drawn with `ReportDrawn`, `ReportDrawnWhen` or `ReportDrawnAfter` instead of calling `Activity.reportFullyDrawn` manually.
- Source: https://developer.android.com/topic/performance/benchmarking/macrobenchmark-metrics (fetched 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/benchmark (fetched 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/benchmark/benchmark-macro/1.5.0/benchmark-macro-1.5.0-sources.jar (fetched 2026-12-23)

## Related

- [macrobenchmark-rule.md](./macrobenchmark-rule.md)
- [compilation-mode.md](./compilation-mode.md)
