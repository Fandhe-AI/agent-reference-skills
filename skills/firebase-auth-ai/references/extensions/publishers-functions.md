---
source: https://firebase.google.com/docs/extensions/publishers/functions
---

# Write functions for an extension

Extension logic is written with Cloud Functions, much like functions for your own project. Every function is declared in `extension.yaml`, and it is deployed into the user's project at installation.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but after that date you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Extension users: see [Migrate as a user](./users-migrate.md). Extension authors: see [Migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

### HTTP and callable functions (1st gen only)

```javascript
import { https } from "firebase-functions/v1";

export const yourFunctionName = https.onRequest(async (req, resp) => {
  // ...
});
```

```yaml
resources:
  - name: yourFunctionName
    type: firebaseextensions.v1beta.function
    properties:
      runtime: nodejs16
      httpsTrigger: {}
  - name: anotherFunction
    type: ...
```

A callable function uses the same `httpsTrigger: {}` declaration:

```javascript
import { https } from "firebase-functions/v1";

export const yourFunctionName = https.onCall(async (data, context) => {
  // ...
});
```

### Scheduled functions (1st gen only)

```javascript
import { pubsub } from "firebase-functions/v1";

export const yourFunctionName = pubsub.schedule("every 6 hours").onRun((context) => {
  // ...
});
```

To let users set the schedule, reference a parameter:

```yaml
resources:
  - name: yourFunctionName
    type: firebaseextensions.v1beta.function
    properties:
      scheduleTrigger:
        schedule: ${SCHEDULE_FREQUENCY}
  - name: anotherFunction
    type: ...

params:
  - param: SCHEDULE_FREQUENCY
    label: Schedule
    description: How often do you want to run yourFunctionName()?
    type: string
    default: 'every 5 minutes'  # Specifying a default is optional.
    required: true
```

### Task queue functions (1st gen only)

```javascript
import { tasks } from "firebase-functions/v1";

export const yourFunctionName = tasks.taskQueue().onDispatch(async (data, context) => {
  // ...
});
```

```yaml
resources:
  - name: myTaskFunction
    type: firebaseextensions.v1beta.function
    description: >-
      Perform a task when triggered by a lifecycle event
    properties:
      taskQueueTrigger: {}
```

To run it on lifecycle events, add `lifecycleEvents` records (see [lifecycle events](./publishers-lifecycle-events.md)):

```yaml
lifecycleEvents:
  onInstall:
    function: myTaskFunction
    processingMessage: Resizing your existing images
  onUpdate:
    function: myOtherTaskFunction
    processingMessage: Setting up your extension
  onConfigure:
    function: myOtherTaskFunction
    processingMessage: Setting up your extension
```

### Background event triggers (1st gen only)

```javascript
import { database } from "firebase-functions/v1";

export const yourFunctionName = database.ref("path/to/{item}")
  .onCreate((snapshot, context) => {
    // ...
  });

export const yourFunctionName2 = database.ref("path/to/{item}")
  .onUpdate((change, context) => {
    // ...
  });

export const yourFunctionName3 = database.ref("path/to/{item}")
  .onDelete((snapshot, context) => {
    // ...
  });

export const yourFunctionName4 = database.ref("path/to/{item}")
  .onWrite((change, context) => {
    // onWrite triggers on creation, update, and deletion.
    // ...
  });
```

```yaml
resources:
  - name: yourFunctionName
    type: firebaseextensions.v1beta.function
    properties:
      eventTrigger:
        eventType: providers/google.firebase.database/eventTypes/ref.create
        # DATABASE_INSTANCE (project's default instance) is an auto-populated
        # parameter value. You can also specify an instance.
        resource: projects/_/instances/${DATABASE_INSTANCE}/refs/path/to/{itemId}
  - name: anotherFunction
    type: ...
```

### Alert triggers (2nd gen only)

```javascript
import {
  onNewFatalIssuePublished,
  onNewNonfatalIssuePublished,
  onNewAnrIssuePublished,
  onRegressionAlertPublished,
  onVelocityAlertPublished,
  onStabilityDigestPublished,
} from "firebase-functions/v2/alerts/crashlytics";

export const yourFunctionName = onNewFatalIssuePublished((event) => {
  // ...
});

export const yourFunctionName2 = onNewNonfatalIssuePublished((event) => {
  // ...
});

export const yourFunctionName3 = onNewAnrIssuePublished((event) => {
  // ...
});

export const yourFunctionName4 = onRegressionAlertPublished((event) => {
  // ...
});

export const yourFunctionName5 = onVelocityAlertPublished((event) => {
  // ...
});

export const yourFunctionName6 = onStabilityDigestPublished((event) => {
  // ...
});
```

```yaml
resources:
  - name: yourfunctionname
    type: firebaseextensions.v1beta.v2function
    properties:
      buildConfig:
        runtime: nodejs16
      serviceConfig:
        availableMemory: 512M
      eventTrigger:
        eventType: google.firebase.firebasealerts.alerts.v1.published
        triggerRegion: global
        eventFilters:
          - attribute: alerttype
            value: crashlytics.newFatalIssue
  - name: anotherFunction
    type: ...
```

### Custom event triggers, Eventarc (2nd gen only)

Adapted (not in the official docs): the event type is passed as the first argument.

```javascript
import { onCustomEventPublished } from "firebase-functions/v2/eventarc";

export const yourFunctionName = onCustomEventPublished("firebase.extensions.storage-resize-images.v1.complete", (event) => {
  // ...
});
```

```yaml
resources:
  - name: yourfunctionname
    type: firebaseextensions.v1beta.v2function
    properties:
      # LOCATION is a user-configured parameter value specified by the user
      # during installation.
      location: ${param:LOCATION}
      buildConfig:
        runtime: nodejs16
      serviceConfig:
        availableMemory: 512M
        timeoutSeconds: 60
      eventTrigger:
        eventType: firebase.extensions.storage-resize-images.v1.complete
        channel: projects/${param:PROJECT_ID}/locations/us-central1/channels/firebase
  - name: anotherFunction
    type: ...
```

The channel must already exist at installation (for example, have users install the extension that creates it first). To make name and region configurable, add an `EVENTARC_CHANNEL_NAME` string parameter (default `firebase`) and use `channel: projects/${param:PROJECT_ID}/locations/${param:LOCATION}/channels/${param:EVENTARC_CHANNEL_NAME}`.

## Options / Props

| Trigger | Declaration in `resources[]` | Function (from `firebase-functions/v1`) |
| --- | --- | --- |
| HTTP, callable | `httpsTrigger: {}` | `https.onRequest`, `https.onCall` |
| Scheduled | `scheduleTrigger.schedule` | `pubsub.schedule(...).onRun` |
| Task queue | `taskQueueTrigger`: `{}` or rate limit and retry options | `tasks.taskQueue().onDispatch` |

| `scheduleTrigger` field | Description |
| --- | --- |
| `schedule` (required) | How often to run, in single quotes: [unix-cron](https://cloud.google.com/scheduler/docs/configuring/cron-job-schedules) (`'5 11 * * *'`) or [App Engine](https://cloud.google.com/appengine/docs/standard/nodejs/scheduling-jobs-with-cron-yaml#defining_the_cron_job_schedule) (`'every 5 minutes'`) syntax |
| `timeZone` (optional) | Time zone of the schedule ([abbreviations](https://en.wikipedia.org/wiki/List_of_time_zone_abbreviations)); default `UTC` |

### 1st gen event triggers (`type: firebaseextensions.v1beta.function`, `properties.eventTrigger`)

| Function | `eventType` | `resource` |
| --- | --- | --- |
| `analytics.event("event_name").onLog` | `providers/google.firebase.analytics/eventTypes/event.log` | `projects/${PROJECT_ID}/events/ga_event` |
| `auth.user().onCreate` | `providers/firebase.auth/eventTypes/user.create` | `projects/${PROJECT_ID}` |
| `auth.user().onDelete` | `providers/firebase.auth/eventTypes/user.delete` | `projects/${PROJECT_ID}` |
| `firestore.document(...).onCreate` | `providers/cloud.firestore/eventTypes/document.create` | `projects/${PROJECT_ID}/databases/(default)/documents/collection/{documentID}` |
| `firestore.document(...).onUpdate` | `providers/cloud.firestore/eventTypes/document.update` | same as above |
| `firestore.document(...).onDelete` | `providers/cloud.firestore/eventTypes/document.delete` | same as above |
| `firestore.document(...).onWrite` (create, update, delete) | `providers/cloud.firestore/eventTypes/document.write` | same as above |
| `pubsub.topic("topic_name").onPublish` | `google.pubsub.topic.publish` | `projects/${PROJECT_ID}/topics/topic-name` |
| `database.ref(...).onCreate` | `providers/google.firebase.database/eventTypes/ref.create` | `projects/_/instances/${DATABASE_INSTANCE}/refs/path/to/{itemId}` |
| `database.ref(...).onUpdate` | `providers/google.firebase.database/eventTypes/ref.update` | same as above |
| `database.ref(...).onDelete` | `providers/google.firebase.database/eventTypes/ref.delete` | same as above |
| `database.ref(...).onWrite` (create, update, delete) | `providers/google.firebase.database/eventTypes/ref.write` | same as above |
| `remoteConfig.onUpdate` | `google.firebase.remoteconfig.update` | `projects/${PROJECT_ID}` |
| `storage.object().onFinalize` (created) | `google.storage.object.finalize` | `projects/_/buckets/${STORAGE_BUCKET}` |
| `storage.object().onMetadataUpdate` | `google.storage.object.metadataUpdate` | same as above |
| `storage.object().onArchive` | `google.storage.object.archive` | same as above |
| `storage.object().onDelete` | `google.storage.object.delete` | same as above |
| `testLab.testMatrix().onComplete` | `google.testing.testMatrix.complete` | `projects/${PROJECT_ID}/testMatrices/{matrixId}` |

### 2nd gen alert triggers (`type: firebaseextensions.v1beta.v2function`)

| Function (`firebase-functions/v2/alerts/...`) | `alerttype` |
| --- | --- |
| `crashlytics`: `onNewFatalIssuePublished` | `crashlytics.newFatalIssue` |
| `crashlytics`: `onNewNonfatalIssuePublished` | `crashlytics.newNonfatalIssue` |
| `crashlytics`: `onNewAnrIssuePublished` | `crashlytics.newAnrIssue` |
| `crashlytics`: `onRegressionAlertPublished` | `crashlytics.regression` |
| `crashlytics`: `onVelocityAlertPublished` | `crashlytics.velocity` |
| `crashlytics`: `onStabilityDigestPublished` | `crashlytics.stabilityDigest` |
| `performance`: `onThresholdAlertPublished` | `performance.threshold` |
| `appDistribution`: `onNewTesterIosDevicePublished` | `appDistribution.newTesterIosDevice` |
| `appDistribution`: `onInAppFeedbackPublished` | `appDistribution.inAppFeedback` |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/functions (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- All 2nd gen alert triggers use `eventType: google.firebase.firebasealerts.alerts.v1.published`, `triggerRegion: global`, and an `alerttype` event filter.
- Extensions restrict which [function generation](https://firebase.google.com/docs/functions/version-comparison) each trigger type can use, so many extensions mix 1st and 2nd gen.
- Where a value appears in both `extension.yaml` and the function definition (for example a document path), `extension.yaml` wins and the code value is ignored; writing it in code is documentation only.
- `functions.config()` and `functions:config:set` are deprecated and **do not work at all** in an extension. Use the `functions.params` module (recommended) or `process.env`.
- To configure an event name, document or database path, topic, or bucket, put a parameter in `resource` (for example `${YOUR_DOCUMENT_PATH}`, `${DB_PATH}`, `${PUBSUB_TOPIC}`); a bucket parameter can use `type: selectResource`. See [parameters](./publishers-parameters.md).
- **Caution:** Cloud Scheduler allows 3 jobs at no cost per *billing account*, not per project. Each installed instance of a scheduled extension provisions one job, and paused jobs count. See [pricing](https://cloud.google.com/scheduler#pricing).
- `TaskQueue.enqueue()` from the Admin SDK can also add tasks to the queue manually.
- The `runtime: nodejs16` values in the official examples are old: `firebase-tools` 16.0.1 lists Node.js 16 as `decommissioned` (2025-01-30) and Node.js 18 as `deprecated` with a decommission date of 2025-10-30. It lists Node.js 22 and 24 as `GA`, so use `nodejs22` or `nodejs24`.
- Adapted: in `firebase-functions` 7.4.1, `onCustomEventPublished` takes an event type or options before the handler. The official example passes only a handler; the type used here is the one in the official declaration below it.
- The official page introduces the Realtime Database event table as "Cloud Firestore" event types.

### TypeScript

The [official extensions](https://github.com/firebase/extensions) are written in TypeScript. Before installing your extension: compile the sources to JavaScript, point `main` in `package.json` at the output, and compile first when installing or uploading from local source. `firebase ext:dev:init` can create a TypeScript project with an `npm run build` script.

## Related

- [Lifecycle events](./publishers-lifecycle-events.md)
- [User hooks](./publishers-user-hooks.md)
- [Access and IAM roles](./publishers-access.md)
