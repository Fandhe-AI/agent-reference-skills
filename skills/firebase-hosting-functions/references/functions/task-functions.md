---
source: https://firebase.google.com/docs/functions/task-functions
---

# Enqueue functions with Cloud Tasks

Task queue functions (`onTaskDispatched`) run long or rate-limited work asynchronously through Cloud Tasks, with per-queue retry and rate limits.

## Signature / Usage
The Firebase SDK for Cloud Functions for Firebase v3.20.1 and higher interoperates with Firebase Admin SDK v10.2.0 and higher to support task queue functions.
### Write a task queue function
```javascript
// Dependencies for task queue functions.
const {onTaskDispatched} = require("firebase-functions/tasks");
const {onRequest, HttpsError} = require("firebase-functions/https");
const {requiresRole} = require("firebase-functions");
const {getFunctions} = require("firebase-admin/functions");
const {logger} = require("firebase-functions");

// Dependencies for image backup.
const {URL, URLSearchParams} = require("node:url");
const path = require("path");
const {initializeApp} = require("firebase-admin/app");
const {getStorage} = require("firebase-admin/storage");
```
Use [`onTaskDispatched`](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.tasks#tasksontaskdispatched) or [`on_task_dispatched`](https://firebase.google.com/docs/reference/functions/2nd-gen/python/firebase_functions.tasks_fn) for task queue functions. When writing a task queue function you can set per-queue retry and rate- limiting configuration.
```javascript
exports.backupapod = onTaskDispatched(
  {
    retryConfig: {
      maxAttempts: 5,
      minBackoffSeconds: 60,
    },
    rateLimits: {
      maxConcurrentDispatches: 6,
    },
  },
  async (req) => {
```
### Test in the emulator
Additionally, task queue functions are exposed as simple HTTP functions in the Firebase Local Emulator Suite. You can test an emulated task function by sending an HTTP POST request with a JSON data payload:

Adapted (not in the official docs): the inline comments that broke the line continuations are removed, the missing `\` is added, and the URL is quoted.
```bash
# start the Local Emulator Suite
firebase emulators:start

# trigger the emulated task queue function
curl \
  -X POST \
  -H "content-type: application/json" \
  "http://localhost:${PORT}/${PROJECT_ID}/${REGION}/${NAME}" \
  -d '{"data": { ... some data .... }}'
```
### Deploy
```bash
$ firebase deploy --only functions:backupapod
```
When deploying a task queue function for the first time, the CLI creates a task queue in Cloud Tasks with options (rate limiting and retry) specified in your source code.

If you encounter permissions errors when deploying functions, make sure that the appropriate [IAM roles](https://firebase.google.com/docs/projects/iam/permissions#functions) are assigned to the user running the deployment commands.
### Enqueue with the Admin SDK
Task queue functions can be enqueued in Cloud Tasks from a trusted server environment like Cloud Functions for Firebase using the Firebase Admin SDK for Node.js or Google Cloud libraries for Python. If you're new to the Admin SDKs, see [Add Firebase to a server](https://firebase.google.com/docs/admin/setup) to get started.

A typical flow creates a new task, enqueues it in Cloud Tasks, and sets the configuration for the task:
```javascript
exports.enqueuebackuptasks = onRequest(async (_request, response) => {
  const queue = getFunctions().taskQueue("backupapod");

  const enqueues = [];
  for (let i = 0; i <= BACKUP_COUNT; i += 1) {
    const iteration = Math.floor(i / HOURLY_BATCH_SIZE);
    // Delay each batch by N * hour
    const scheduleDelaySeconds = iteration * (60 * 60);

    const backupDate = new Date(BACKUP_START_DATE);
    backupDate.setDate(BACKUP_START_DATE.getDate() + i);
    // Extract just the date portion (YYYY-MM-DD) as string.
    const date = backupDate.toISOString().substring(0, 10);
    enqueues.push(
      queue.enqueue(
        {date},
        {
          scheduleDelaySeconds,
          dispatchDeadlineSeconds: 60 * 5, // 5 minutes
        },
      ),
    );
  }
  await Promise.all(enqueues);
  response.sendStatus(200);
});
```
- The sample code tries to spread out execution of tasks by associating a delay of Nth minutes for the Nth task. This translates to triggering \~ 1 task/minute. Note that you can also use `scheduleTime` (Node.js) or `schedule_time` (Python) if you want Cloud Tasks to trigger a task at a specific time.
- The sample code sets the maximum amount of time Cloud Tasks will wait for a task to complete. This deadline applies to each attempt: if the function does not respond within 5 minutes, that attempt is cancelled and marked as a `DEADLINE_EXCEEDED` failure, and Cloud Tasks retries the task following the retry configuration of the queue. The total retry period is controlled by the queue, not by this deadline: when both `maxAttempts` and `maxRetrySeconds` are set in `retryConfig`, Cloud Tasks stops retrying only after both limits are met.
### Test task queue functions
For most cases, the Cloud Functions emulator is the best way to test task queue functions. See the Emulator Suite documentation to learn how to [instrument your app for task queue functions emulation](./local-emulator.md).
> **Important:** Note that this configuration set in the Admin SDK is applied on a per-task basis, unlike retry and rate limit configuration, which are applied per-queue. You can enqueue multiple tasks with the Admin SDK for the same function with different configurations (`scheduleTime`) and so on.
### Logging
Logs from Cloud Tasks contain useful diagnostic information like the status of the request associated with a task. By default, logs from Cloud Tasks are turned off due to the large volume of logs it can potentially generate on your project. We recommend you turn on the debug logs while you are actively developing and debugging your task queue functions. See [Turning on logging](https://cloud.google.com/tasks/docs/logging#turning_on_logging).
### IAM permissions
You may see `PERMISSION DENIED` errors when enqueueing tasks or when Cloud Tasks tries to invoke your task queue functions. Ensure that your project has the following IAM bindings:

- The identity used to enqueue tasks to Cloud Tasks needs `cloudtasks.tasks.create` IAM permission.

  In the sample, this is the [App Engine default service account](https://cloud.google.com/functions/docs/securing/function-identity#runtime_service_account)

Adapted (not in the official docs): shell variables are quoted.
```bash
gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
  --member="serviceAccount:${PROJECT_ID}@appspot.gserviceaccount.com" \
  --role=roles/cloudtasks.enqueuer
```
- The identity used to enqueue tasks to Cloud Tasks needs permission to use the service account associated with a task in Cloud Tasks.

  In the sample, this is the [App Engine default service account](https://cloud.google.com/functions/docs/securing/function-identity#runtime_service_account).

See [Google Cloud IAM documentation](https://cloud.google.com/iam/docs/impersonating-service-accounts) for instructions on how to add the App Engine default service account as a user of the App Engine default service account.

- The identity used to trigger the task queue function needs permission to invoke it: the Cloud Run Invoker role on the underlying service for 2nd gen, or `cloudfunctions.functions.invoke` for 1st gen.

  In the sample, this is the [App Engine default service account](https://cloud.google.com/functions/docs/securing/function-identity#runtime_service_account)

Adapted (not in the official docs): `add-invoker-policy-binding` replaces the 1st gen role binding, and shell variables are quoted.
```bash
gcloud functions add-invoker-policy-binding "${FUNCTION_NAME}" \
  --region=us-central1 \
  --member="serviceAccount:${PROJECT_ID}@appspot.gserviceaccount.com"
```

## Options / Props
### Retry and rate limits
| Option | Description |
|---|---|
| `retryConfig.maxAttempts=5` | Each task in the task queue is automatically retried up to 5 times. This helps mitigate transient errors like network errors or temporary service disruption of a dependent, external service. |
| `retryConfig.minBackoffSeconds=60` | Each task is retried at least 60 seconds apart from each attempt. This provides a large buffer between each attempt so we don't rush to exhaust the 5 retry attempts too quickly. |
| `rateLimits.maxConcurrentDispatch=6` | At most 6 tasks are dispatched at a given time. This helps ensure a steady stream of requests to the underlying function and helps reduce the number of active instances and cold starts. |

## Notes
- The official IAM examples use the App Engine default service account. 2nd gen functions run as the Compute Engine default service account (`PROJECT_NUMBER-compute@developer.gserviceaccount.com`) unless you set `serviceAccount`, so grant the roles to the identity your functions actually use.
- The `onTaskDispatched` sample is a fragment: the official page also stops at `async (req) => {`, and the handler body is not included.
- The text names `rateLimits.maxConcurrentDispatch`; the option in the code is `maxConcurrentDispatches`.
- The sample code enqueuing function is a public `onRequest` handler. Protect it (for example with IAM or your own authorization check) before production use.
- Task queue functions can have a timeout of up to 30 minutes.
- Corrected: the official page grants `roles/cloudfunctions.invoker` with `gcloud functions add-iam-policy-binding`. That role only covers 1st gen functions; 2nd gen functions need the Cloud Run Invoker role ([IAM roles](https://docs.cloud.google.com/functions/docs/reference/iam/roles)). [`gcloud functions add-invoker-policy-binding`](https://docs.cloud.google.com/sdk/gcloud/reference/functions/add-invoker-policy-binding) adds the right binding for either generation (both pages checked 2026-12-23).
- Corrected: the official page says the task is cancelled if the whole process, including retries, takes more than 5 minutes. The `firebase-admin` 14.7.0 types define `dispatchDeadlineSeconds` as the deadline for each request sent to the worker, after which the attempt fails and is retried. The stop condition for retries comes from the [Cloud Tasks queue configuration](https://docs.cloud.google.com/tasks/docs/configuring-queues) page (checked 2026-12-23).
- Corrected: the broken fragment (`#impersonate-sa-%0Alevel`) is removed from the IAM documentation link.
- Adapted: the broken line continuations in the `curl` command are fixed, its URL is quoted, and shell variables in the `gcloud` commands are quoted.
- `maxAttempts` includes the first attempt, so `maxAttempts: 5` means at most 4 retries, although the table says "retried up to 5 times" ([`RetryConfig`](https://docs.cloud.google.com/tasks/docs/reference/rpc/google.cloud.tasks.v2), checked 2026-12-23).
- The text describes a delay of N minutes for the Nth task, but the sample delays each batch of `HOURLY_BATCH_SIZE` tasks by N hours. Follow the code.
- Source: https://firebase.google.com/docs/functions/task-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Retry asynchronous functions](./retries.md)
- [Manage functions](./manage-functions.md)
- [Run functions locally](./local-emulator.md)
