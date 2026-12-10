---
source: https://kotlinlang.org/docs/multiplatform/compose-background-tasks.html
---

# Schedule and manage background tasks in Compose Multiplatform

Compose Multiplatform has no common background-task API; platform APIs differ, and the community KMP WorkManager library offers a shared scheduling API for Android and iOS.

## Signature / Usage

KMP WorkManager wraps Android WorkManager and iOS `BGTaskScheduler`. Implement the background logic in `commonMain` and define workers in `androidMain` and `iosMain`. `scheduleSync()` schedules a registered `SyncWorker` to run when a network connection is available; launch it from a coroutine scope:

```kotlin
suspend fun scheduleSync() {
    val workManager = KmpWorkManager.getInstance()
    val scheduler = workManager.backgroundTaskScheduler

    val result = scheduler.enqueue(
        id = "sync-pending-changes",
        trigger = TaskTrigger.OneTime(initialDelayMs = 0),
        workerClassName = "SyncWorker",
        constraints = Constraints(
            requiresNetwork = true,
        ),
        policy = ExistingPolicy.KEEP,
    )

    if (result == ScheduleResult.ACCEPTED) {
        println("Sync scheduled")
    }
}
```

With `ExistingPolicy.KEEP`, reusing the same `id` prevents the scheduler from adding another instance. Cancel with the same `id`:

```kotlin
fun cancelSync() {
    val workManager = KmpWorkManager.getInstance()
    val scheduler = workManager.backgroundTaskScheduler
    scheduler.cancel("sync-pending-changes")
}
```

## Options / Props

| Platform | Scheduling options |
|----------|--------------------|
| Android | WorkManager, plus specialized APIs for exact alarms and foreground services |
| iOS | Background Tasks framework (refresh and processing work) |
| Desktop | JVM APIs such as `ScheduledExecutorService` for in-process work; operating-system services when work must continue after the app exits |
| Web | Web Workers, Service Workers, or browser APIs such as Background Sync (availability depends on the browser) |

## Notes

- On mobile the operating system decides when background work runs (battery state, network availability, resource limits); treat the scheduled time as the earliest possible start time rather than an exact execution time.
- KMP WorkManager (https://github.com/brewkits/kmpworkmanager) is a community library and supports Android and iOS only; supported platform versions, setup requirements, and APIs can change, so check its installation and platform setup guide before use. It also supports periodic work, execution constraints, retries, task state observation, task chains, and group cancellation; see its quick start, constraints and triggers guide, iOS best practices, and troubleshooting guide.
- Source inconsistency check: the `enqueue(...)` parameters used above (`id`, `trigger`, `workerClassName`, `constraints`, `policy`), `cancel(String)`, `ExistingPolicy.KEEP`, and `ScheduleResult.ACCEPTED` were checked against the klib API dump (`kmpworker/api/kmpworker.klib.api`) in the library's repository (latest release v3.5.0, checked 2026-12-10); no discrepancy found. The `policy` argument corresponds to the parameter of type `ExistingPolicy` there (the dump lists no parameter names).
- Distinct from android-background-work (Android WorkManager itself) and apple-app-services (Background Tasks framework): this page only points to them and shows the multiplatform wrapper.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/compose-background-tasks.md (pinned, fetched 2026-12-10)

## Related

- [Lifecycle](./lifecycle.md)
- [ViewModel](./viewmodel.md)
- [Add dependencies](../project-structure/add-dependencies.md)
