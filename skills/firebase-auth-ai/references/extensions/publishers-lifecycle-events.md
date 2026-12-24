---
source: https://firebase.google.com/docs/extensions/publishers/lifecycle-events
---

# Extension lifecycle events

Cloud Tasks functions can run when an extension instance is installed, updated to a new version, or reconfigured. Typical uses are backfilling existing data, post-install setup, and data migration for backwards-incompatible updates.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but after that date you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Extension users: see [Migrate as a user](./users-migrate.md). Extension authors: see [Migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

### Short tasks

If the work fits in the [maximum function duration](https://firebase.google.com/docs/functions/quotas#time_limits) (9 minutes with the 1st gen API), one `onDispatch` handler is enough. Recommended: if the task is not required for the extension to work, let users turn it off with a parameter and exit early.

Adapted (not in the official docs): the option values are quoted.

```yaml
params:
  - param: DO_BACKFILL
    label: Backfill existing images
    description: >
      Should existing, unresized images in the Storage bucket be resized as well?
    type: select
    options:
      - label: Yes
        value: "true"
      - label: No
        value: "false"
```

Adapted (not in the official docs): the imports are added, the string value is compared, and `runtime` is replaced by `getExtensions().runtime()`.

```javascript
import * as functions from "firebase-functions/v1";
import { getExtensions } from "firebase-admin/extensions";

export const myTaskFunction = functions.tasks.taskQueue()
  .onDispatch(async () => {
    if (process.env.DO_BACKFILL !== "true") {
      await getExtensions().runtime().setProcessingState(
        "PROCESSING_COMPLETE",
        "Existing images were not resized."
      );
      return;
    }
    // Complete your lifecycle event handling task.
    // ...
  });
```

Declare it with `taskQueueTrigger` (`{}` gives default queue settings):

```yaml
resources:
  - name: myTaskFunction
    type: firebaseextensions.v1beta.function
    description: >-
      Describe the task performed when the function is triggered by a lifecycle
      event
    properties:
      location: ${LOCATION}
      taskQueueTrigger: {}
```

Register it under `lifecycleEvents` for any of `onInstall`, `onUpdate`, `onConfigure` (all optional), each with a `function` and a `processingMessage` (see the tuning example below).

### Long tasks

If the work does not fit in one invocation, split it and enqueue the next subtask with the Admin SDK's [`TaskQueue.enqueue()`](https://firebase.google.com/docs/reference/admin/node/firebase-admin.functions.taskqueue#taskqueueenqueue). Declare the function as above.

Adapted (not in the official docs): `exports.backfilldata` is written as `export const backfilldata`, the `functions` import and `DOCS_PER_BACKFILL` are added, `data?.offset` replaces `data["offset"]`, and `.orderBy(FieldPath.documentId()).offset(offset)` replaces `.startAt(offset)`.

```javascript
import { FieldPath, getFirestore } from "firebase-admin/firestore";
import { getFunctions } from "firebase-admin/functions";
import * as functions from "firebase-functions/v1";

// Number of documents per invocation; choose a value that fits in the timeout.
const DOCS_PER_BACKFILL = 200;

export const backfilldata = functions.tasks.taskQueue().onDispatch(async (data) => {
  // When a lifecycle event triggers this function, it doesn't pass any data,
  // so an undefined offset indicates we're on our first invocation and should
  // start at offset 0. On subsequent invocations, we'll pass an explicit
  // offset.
  const offset = data?.offset ?? 0;

  // Get a batch of documents, beginning at the offset.
  const snapshot = await getFirestore()
    .collection(process.env.COLLECTION_PATH)
    .orderBy(FieldPath.documentId())
    .offset(offset)
    .limit(DOCS_PER_BACKFILL)
    .get();
  // Process each document in the batch.
  const processed = await Promise.allSettled(
    snapshot.docs.map(async (documentSnapshot) => {
      // Perform the processing.
    })
  );

  // If we processed a full batch, there are probably more documents to
  // process, so enqueue another invocation of this function, specifying
  // the offset to start with.
  //
  // If we processed less than a full batch, we're done.
  if (processed.length == DOCS_PER_BACKFILL) {
    const queue = getFunctions().taskQueue(
      "backfilldata",
      process.env.EXT_INSTANCE_ID
    );
    await queue.enqueue({
      offset: offset + DOCS_PER_BACKFILL,
    });
  } else {
      // Processing is complete. Report status to the user (see below).
  }
});
```

### Report status

Adapted (not in the official docs): the call is awaited. Run the calls in this section in your `async` task function.

```javascript
import { getExtensions } from "firebase-admin/extensions";

// ...

await getExtensions().runtime().setProcessingState(processingState, message);
```

The following calls are alternatives: use only the one that matches the result. The variables in the messages are your own values.

Adapted (not in the official docs): the calls are awaited.

The task succeeded:

```javascript
await getExtensions().runtime().setProcessingState(
  "PROCESSING_COMPLETE",
  `Backfill complete. Successfully processed ${numSuccess} documents.`
);
```

The task partially succeeded:

```javascript
await getExtensions().runtime().setProcessingState(
  "PROCESSING_WARNING",
  `Backfill complete. ${numSuccess} documents processed successfully.`
    + ` ${numFailed} documents failed to process. ${listOfErrors}.`
    + ` ${instructionsToFixTheProblem}`
);
```

The task failed, but the extension is still usable:

```javascript
await getExtensions().runtime().setProcessingState(
  "PROCESSING_FAILED",
  `Backfill failed. ${errorMsg} ${optionalInstructionsToFixTheProblem}.`
);
```

Clear the status:

```javascript
await getExtensions().runtime().setProcessingState("NONE");
```

For errors that leave the extension unusable, use the same import:

Adapted (not in the official docs): the call is awaited.

```javascript
await getExtensions().runtime().setFatalError(`Post-installation setup failed. ${errorMessage}`);
```

### Tune the task queue

```yaml
resources:
  - name: myTaskFunction
    type: firebaseextensions.v1beta.function
    description: >-
      Perform a task when triggered by a lifecycle event
    properties:
      location: ${LOCATION}
      taskQueueTrigger:
        rateLimits:
          maxConcurrentDispatches: 1000
          maxDispatchesPerSecond: 500
        retryConfig:
          maxAttempts: 100  # Warning: setting this too low can prevent the function from running
          minBackoffSeconds: 0.1
          maxBackoffSeconds: 3600
          maxDoublings: 16
lifecycleEvents:
  onInstall: 
    function: myTaskFunction
    processingMessage: Resizing your existing images
  onUpdate:
    function: myTaskFunction
    processingMessage: Setting up your extension
  onConfigure:
    function: myOtherTaskFunction
    processingMessage: Setting up your extension
```

Do not pass `retryConfig` or `rateLimits` to `taskQueue()` in an extension: they are **ignored**. `extension.yaml` and the defaults are the only configuration.

## Options / Props

| State (`setProcessingState`) | Use |
| --- | --- |
| `PROCESSING_COMPLETE` | Successful completion |
| `PROCESSING_WARNING` | Partial success |
| `PROCESSING_FAILED` | The task could not complete, but the extension stays usable |
| `NONE` | Clear the status (for example some time after `PROCESSING_COMPLETE`) |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/lifecycle-events (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- `processingMessage` is set as the processing status in the console when the function is triggered; update or clear it with `setProcessingState()` when done. Users see the status on the extension details page.
- Adapted: `setProcessingState()` and `setFatalError()` return promises (`firebase-admin` 14.7.0), which the official status snippets do not wait for. They are awaited here, so that the function does not end before the status is saved.
- Report status only once per lifecycle event; in particular, not once per invocation of a split task.
- **Note:** do not enqueue all subtasks at once for parallel processing. Authorization happens at enqueue time, so tasks late in the queue fail if it has expired when they start. Run them serially.
- Adapted: the official examples use `functions.tasks` and `DOCS_PER_BACKFILL` without importing or defining them. `200` is only a sample value. Call `initializeApp()` from `firebase-admin/app` once before the functions run.
- Adapted: the parameters page defines option `value` as a string and says to quote it to prevent type conversions. Environment variables are strings, so `!process.env.DO_BACKFILL` is false for `"false"` and the early exit never runs. `firebase-functions` 7.4.1 reads Boolean parameters as `process.env[name] === "true"`.
- In the long-task example, `processed.length` only shows whether the batch was full; `Promise.allSettled()` also returns the failed items. To report the result, count the items whose `status` is `"rejected"`, and use `PROCESSING_WARNING` or `PROCESSING_FAILED` if there are any.
- Adapted: the official long-task example reads `data["offset"]`, which throws if `data` is `undefined`. The official comment says that a lifecycle event passes no data, so optional chaining is used.
- Adapted: `startAt()` takes field values, not a number of documents to skip. Without `orderBy()`, `firebase-admin` 14.7.0 throws "Too many cursor values specified". Firestore still reads and bills the documents that `offset()` skips, so for large collections pass the last document ID and use `startAfter()`.
- Adapted: the official snippets use an undefined `runtime` and mix `exports.` with `import` (the get-started tutorial uses ES modules).
- Examples that backfill data: [`storage-resize-images`](https://github.com/Firebase/extensions/blob/master/storage-resize-images/functions/src/index.ts), [`firestore-bigquery-export`](https://github.com/Firebase/extensions/blob/master/firestore-bigquery-export/functions/src/index.ts), [`firestore-translate-text`](https://github.com/Firebase/extensions/blob/master/firestore-translate-text/functions/src/index.ts).
- Queue parameter details: [Configure Cloud Tasks queues](https://cloud.google.com/tasks/docs/configuring-queues).

## Related

- [Write functions for an extension](./publishers-functions.md)
- [Parameters](./publishers-parameters.md)
- [Get started tutorial](./publishers-get-started.md)
