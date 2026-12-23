# User-Initiated Data Transfer Jobs

`JobScheduler` job type (Android 14 / API 34+) for user-initiated, long-running data transfers (e.g. large file downloads/uploads) that require a notification. After all constraints are met, the OS can execute the job, subject to system health restrictions; unlike regular jobs, it is unaffected by App Standby Buckets quotas.

## Signature / Usage

```kotlin
val networkRequestBuilder = NetworkRequest.Builder()
    // Add or remove capabilities based on your requirements.
    // For example, this code specifies that the job won't run
    // unless there's a connection to the internet (not just a local
    // network), and the connection doesn't charge per-byte.
    .addCapability(NET_CAPABILITY_INTERNET)
    .addCapability(NET_CAPABILITY_NOT_METERED)
    .build()

val jobInfo = JobInfo.Builder(
    jobId,
    ComponentName(mContext, CustomTransferService::class.java)
)
    // ...
    .setUserInitiated(true)
    .setRequiredNetwork(networkRequestBuilder)
    // Provide your estimate of the network traffic here.
    .setEstimatedNetworkBytes(1024 * 1024 * 1024, 1024 * 1024 * 1024)
    // ...
    .build()
```

```kotlin
private fun scheduleDownloadUIDTJob(context: Context) {
    // build jobInfo.
    val jobScheduler: JobScheduler =
        context.getSystemService(Context.JOB_SCHEDULER_SERVICE) as JobScheduler
    jobScheduler.schedule(jobInfo)
}
```

```kotlin
class CustomTransferService : JobService() {
    private val scope = CoroutineScope(Dispatchers.IO)

    @RequiresApi(Build.VERSION_CODES.UPSIDE_DOWN_CAKE)
    override fun onStartJob(params: JobParameters): Boolean {
        val notification = Notification.Builder(
            applicationContext,
            NOTIFICATION_CHANNEL_ID
        )
            .setContentTitle("My user-initiated data transfer job")
            .setSmallIcon(android.R.mipmap.sym_def_app_icon)
            .setContentText("Job is running")
            .build()

        setNotification(
            params, NOTIFICATION_ID, notification,
            JobService.JOB_END_NOTIFICATION_POLICY_DETACH
        )
        // Execute the work associated with this job asynchronously.
        scope.launch {
            doDownload(params)
        }
        return true
    }

    private suspend fun doDownload(params: JobParameters) {
        // Run the relevant async download task, then call
        // jobFinished once the task is completed.
        jobFinished(params, false)
    }

    // Called when the system stops the job.
    override fun onStopJob(params: JobParameters?): Boolean {
        // Asynchronously record job-related data, such as the
        // stop reason.
        return true // or return false if job should end entirely.
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `JobInfo.Builder.setUserInitiated(boolean)` | builder method | `false` | Marks the job as user-initiated data transfer (UIDT); requires API 34+. After all constraints are met, the OS can execute the job, subject to system health restrictions; it is unaffected by App Standby Buckets quotas. |
| `JobService.setNotification(params, notificationId, notification, notificationPolicy)` | method | — | Must be called within about 10 seconds of `onStartJob()` starting, or the system treats the job like it never posted a required notification. |
| `JobService.JOB_END_NOTIFICATION_POLICY_DETACH` | constant | — | Leaves the notification visible/detached from the job's lifecycle after the job ends. |
| `JobParameters.getStopReason()` | method | — | Returns the `STOP_REASON_*` int explaining why the system stopped the job; call from `onStopJob()` to log/handle the interruption. |
| `android.permission.RUN_USER_INITIATED_JOBS` | manifest permission | — | Required to schedule a UIDT job. |
| `JobInfo.Builder.setEstimatedNetworkBytes(download, upload)` | builder method | — | Declares expected transfer size; `updateEstimatedNetworkBytes()` can refine it later if the size becomes known mid-transfer. |

## Notes

- No Jetpack/WorkManager support as of this writing; apps must gate on `Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE` and fall back to a WorkManager long-running (foreground-service) worker on older versions. See [ForegroundInfo and Long-Running Workers](../workmanager/foreground-work.md) for that fallback.
- Allowed `JobInfo.Builder` constraints are narrower than plain `JobScheduler` jobs: `setBackoffCriteria`, `setClipData`, `setEstimatedNetworkBytes`/`updateEstimatedNetworkBytes`, `setMinimumNetworkChunkBytes`, `setPersisted`, `setNamespace`, `setRequiredNetwork`/`setRequiredNetworkType`, `setRequiresBatteryNotLow`, `setRequiresCharging`, `setRequiresStorageNotLow`.
- Test with `adb shell cmd jobscheduler run -f <package> <jobId>` to force-run, or `adb shell cmd jobscheduler timeout <package> <jobId>` to simulate a system-initiated stop.
- In the first snippet, `networkRequestBuilder` holds the result of `NetworkRequest.Builder()...build()`, so despite its name it is a `NetworkRequest` and `setRequiredNetwork()` receives it without another `build()` call (naming as in the official sample).
- Source: https://developer.android.com/develop/background-work/background-tasks/uidt (fetched 2026-12-23)

## Related

- [JobScheduler](./jobscheduler.md)
- [Doze and App Standby](./doze-app-standby.md)
