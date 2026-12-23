---
source: https://firebase.google.com/docs/functions/retries
---

# Retry asynchronous functions

Request retries for event-driven (non-HTTPS) functions, and write them so that retries are safe.

## Signature / Usage
Cloud Functions provides at-least-once execution of an event-driven function for each event emitted by an event source.

By default, if a function invocation terminates with an error, the function is not invoked again and the event is dropped. When you enable retries on an event-driven function, Cloud Functions retries a failed function invocation until it completes successfully or the retry window expires.

> [!WARNING]
> **Warning:** Setting "retry on failure" causes your function to be retried repeatedly until it either successfully executes or the maximum retry period has elapsed, which can be multiple days. If the failure is due to a bug or any other sort of permanent error, your function can get stuck in a retry loop. You should only use this setting when dealing with transient failures (such as an unreliable endpoint or intermittent timeouts), and only after pressure-testing your code without this property set. If your function does become stuck in a retry loop, you must either redeploy it or delete it to end execution.
### Enable retries
With Cloud Functions for Firebase, you can enable retries in the code for a function. To do this for a background event such as the creation of a new Firestore document, set the [`failurePolicy`](https://firebase.google.com/docs/reference/functions/firebase-functions.runtimeoptions#runtimeoptionsfailurepolicy) (1st gen) or [`retry`](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.eventhandleroptions#eventhandleroptionsretry) policy (2nd gen) option to `true`:

1st gen:
```javascript
exports.docCreated = functions
  .runWith({
    // retry on failure
    failurePolicy: true,
  })
  .firestore.document("my-collection/{docId}")
  .onCreate((change, context) => {
    /* ... */
  });
```
2nd gen:

Adapted (not in the official docs): the document path is moved into the `document` option; `onDocumentCreated` takes two arguments.
```javascript
const { onDocumentCreated } = require("firebase-functions/firestore");

exports.docCreated = onDocumentCreated(
  {
    document: "my-collection/{docId}",
    // retry on failure
    retry: true,
  },
  (event) => {
    /* ... */
  },
);
```
Setting `true` as shown configures a function to retry on failure.
### End condition against infinite retry loops
It is best practice to protect your function against continuous looping when using retries. You can do this by including a well-defined end condition, *before* the function begins processing. Note that this technique only works if your function starts successfully and is able to evaluate the end condition.

A simple yet effective approach is to discard events with timestamps older than a certain time. This helps to avoid excessive executions when failures are either persistent or longer-lived than expected.

For example, this code snippet discards all events older than 10 seconds:

Adapted (not in the official docs): `event.timestamp` is replaced by the CloudEvents `event.time` of 2nd gen events, and the undefined `callback()` call is removed.
```javascript
const eventAgeMs = Date.now() - Date.parse(event.time);
const eventMaxAgeMs = 10000;
if (eventAgeMs > eventMaxAgeMs) {
  console.log(`Dropping event ${event} with age[ms]: ${eventAgeMs}`);
  return;
}
```
### Catch errors that must not be retried
If your function has retries enabled, any unhandled error will trigger a retry. Make sure that your code captures any errors that shouldn't result in a retry.

Here is an example of what you should do:

Adapted (not in the official docs): the fatal branch returns so that fatal errors are not retried.
```javascript
return doFooAsync().catch((err) => {
    if (isFatal(err)) {
        console.error(`Fatal error ${err}`);
        return;
    }
    return Promise.reject(err);
});
```

## Options / Props
### Behavior
On rare occasions, a function might exit prematurely due to an internal error, and by default the function might or might not be automatically retried.

- The function contains a bug and the runtime throws an exception.
- The function cannot reach a service endpoint, or times out while trying to do so.
- The function intentionally throws an exception (for example, when a parameter fails validation).
- A Node.js function returns a rejected promise, or passes a non-`null` value to a callback.

In any of the above cases, the function will stop executing and return an error. Event triggers producing the messages have retry policies that you can customize to meet the needs of your function.

When retries are not enabled for a function, which is the default, the function always reports that it executed successfully, and `200 OK` response codes might appear in its logs. This occurs even if the function encountered an error. To make it clear when your function encounters an error, be sure to

[report errors](./reporting-errors.md)

appropriately.
### Retry window
For 2nd gen functions, this retry window expires after 24 hours. For 1st gen functions, it expires after 7 days. Cloud Functions retries newly created event-driven functions using an exponential backoff strategy, with an increasing backoff of between 10 and 600 seconds. This policy is applied to new functions the first time you deploy them. It is not retroactively applied to existing functions that were first deployed before the changes described in [this release note](https://cloud.google.com/functions/docs/release-notes#April_20_2023) took effect, even if you redeploy the functions.
### Idempotency
Event-driven functions that can be retried must be idempotent. Here are some general guidelines for making such a function idempotent:

- Many external APIs (such as Stripe) let you supply an idempotency key as a parameter. If you are using such an API, you should use the event ID as the idempotency key.
- Idempotency works well with at-least-once delivery, because it makes it safe to retry. So a general best practice for writing reliable code is to combine idempotency with retries.
- Make sure that your code is internally idempotent. For example:
  - Make sure that mutations can happen more than once without changing the outcome.
  - Query database state in a transaction before mutating the state.
  - Make sure that all side effects are themselves idempotent.
- Impose a transactional check outside the function, independent of the code. For example, persist state somewhere recording that a given event ID has already been processed.
- Deal with duplicate function calls out-of-band. For example, have a separate clean up process that cleans up after duplicate function calls.
### Retry policy
Depending on the needs of your function, you may want to configure the retry policy directly. This would allow you to set up any combination of the following:

- Shorten the retry window from 7 days to as little as 10 minutes.
- Change the minimum and maximum backoff time for the exponential backoff retry strategy.
- Change the retry strategy to retry immediately.
- Configure a [dead-letter topic](https://cloud.google.com/pubsub/docs/handling-failures#dead_letter_topic).
- Set a maximum and minimum number of delivery attempts.

To configure the retry policy:

1. Write an HTTP function.
2. Use the Pub/Sub API to create a Pub/Sub subscription, specifying the URL of the function as the target.

See [Pub/Sub documentation on handling failures](https://cloud.google.com/pubsub/docs/handling-failures) for a more information on configuring Pub/Sub directly.

## Notes
- The retry window is 24 hours for 2nd gen and 7 days for 1st gen. The "shorten the retry window from 7 days" text and the "multiple days" warning on the official page refer to longer windows; use the value for your generation.
- Corrected: the official end-condition sample reads `event.timestamp`, which 2nd gen CloudEvents do not have (the SDK type defines `time`), so the age check never matched.
- Corrected: the official `catch` sample rethrows fatal errors too, which contradicts the surrounding text and retries them.
- Corrected: the official 2nd gen sample passes an options object, a path, and a handler to `onDocumentCreated`; the `firebase-functions` 7.4.1 types accept only a path or options object followed by the handler.
- Source: https://firebase.google.com/docs/functions/retries (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Sync, async, and promises](./terminate-functions.md)
- [Report errors](./reporting-errors.md)
- [Enqueue functions with Cloud Tasks](./task-functions.md)
