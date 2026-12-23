---
source: https://firebase.google.com/docs/functions/schedule-functions
---

# Schedule functions

`onSchedule` from `firebase-functions/v2/scheduler` runs a function at set times or intervals through Cloud Scheduler.

## Signature / Usage

### Before you begin

Scheduled functions are billed: each Cloud Scheduler job costs $0.10 (USD) per month, and there is an allowance of three jobs at no charge. The Cloud Scheduler API must be enabled for your project; it should already be enabled for most Firebase projects.

### Write a scheduled function

```javascript
// The Cloud Functions for Firebase SDK to set up triggers and logging.
const {onSchedule} = require("firebase-functions/scheduler");
const {logger} = require("firebase-functions");

// The Firebase Admin SDK to delete inactive users.
const {initializeApp} = require("firebase-admin/app");
const {getAuth} = require("firebase-admin/auth");
initializeApp();

// Maximum concurrent account deletions.
const MAX_CONCURRENT = 3;
```

Then use `onSchedule` to start a Cloud Scheduler task:

Adapted (not in the official docs): failed deletions are logged instead of being silently discarded.
```javascript
// Run once a day at midnight, to clean up the users
// Manually run the task here https://console.cloud.google.com/cloudscheduler
exports.accountcleanup = onSchedule("every day 00:00", async (event) => {
  // Fetch all user details.
  const inactiveUsers = await getInactiveUsers();

  // Delete at most `MAX_CONCURRENT` users in parallel.
  for (let i = 0; i < inactiveUsers.length; i += MAX_CONCURRENT) {
    const batch = inactiveUsers.slice(i, i + MAX_CONCURRENT);
    const results = await Promise.allSettled(batch.map((user) => deleteInactiveUser(user)));
    results.filter((r) => r.status === "rejected")
      .forEach((r) => logger.error("Deletion failed", r.reason));
  }

  logger.log("User cleanup finished");
});
```

`onSchedule` takes a schedule string or a `ScheduleOptions` object (which also accepts the standard 2nd gen options); the options are listed below.

Both Unix Crontab and App Engine syntax are supported by Cloud Scheduler:

```javascript
exports.scheduledFunctionCrontab = onSchedule("5 11 * * *", async (event) => {
  // ...
});
```

> [!IMPORTANT]
> **Important:** Depending on how you design your scheduling logic, a function may be triggered multiple times, with the next instance running while the previous instance is still executing.

### Deploy a scheduled function

When you deploy a scheduled function, a scheduler job and an HTTP function are created automatically. You can view them in the [Google Cloud console](https://console.cloud.google.com/project/_/cloudscheduler). The scheduler job is named according to the following convention:

**firebase-schedule-function_name-region**, for example **firebase-schedule-accountcleanup-us-east1**.

At the scheduled time, the default compute service account invokes the associated HTTP function, so only the associated Cloud Scheduler job has permission to run the function.

> [!IMPORTANT]
> **Important:** Do not manually delete or modify the function or scheduler job in the console. Doing this could cause errors in the execution of your scheduled function.

## Options / Props

| Option | Description |
|---|---|
| `schedule` | The schedule, in Unix Crontab or App Engine syntax (required). |
| `timeZone` | The time zone that the schedule executes in. |
| `retryCount` | The number of retry attempts for a failed run. |
| `maxRetrySeconds` | The time limit for retrying. |
| `minBackoffSeconds` | The minimum time to wait before retrying. |
| `maxBackoffSeconds` | The maximum time to wait before retrying. |
| `maxDoublings` | The time between retries doubles this many times. |

## Notes

- Corrected: the official text calls the naming convention a "topic" name. 2nd gen scheduled functions use no Pub/Sub topic; `firebase-tools` 16.0.1 builds this string as the Cloud Scheduler job ID.
- Without `timeZone`, `firebase-tools` 16.0.1 creates 2nd gen jobs in `UTC`.
- [Cloud Scheduler pricing](https://cloud.google.com/scheduler/pricing) states that the three free jobs are per Google Cloud billing account per month (the guide says "per Google account"). Checked 2026-12-23; prices can change.
- `getInactiveUsers` and `deleteInactiveUser` are not part of the snippet; implement them with the Admin SDK, and test them carefully, because the example deletes accounts.
- Make the handler idempotent, because runs can overlap or be retried.
- Source: https://firebase.google.com/docs/functions/schedule-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage functions](./manage-functions.md)
- [Retry asynchronous functions](./retries.md)
- [Enqueue functions with Cloud Tasks](./task-functions.md)
