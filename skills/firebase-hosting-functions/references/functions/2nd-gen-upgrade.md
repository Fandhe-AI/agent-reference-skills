---
source: https://firebase.google.com/docs/functions/2nd-gen-upgrade
---

# Upgrade 1st gen Node.js functions to 2nd gen

Migrate 1st gen functions to 2nd gen (Cloud Run based) one function at a time: imports, trigger definitions, configuration, runtime options, service account, concurrency, and traffic.

## Signature / Usage
The examples in this document assume you're using JavaScript with CommonJS modules (`require` style imports), but the same principles apply to JavaScript with ESM (`import ... from` style imports) and TypeScript.

1st gen and 2nd gen functions can coexist side-by-side in the same source file. This lets you migrate your codebase piece by piece, as you're ready. Note, however, that this mixing of packages does *not* work within a single, discrete *function*.

We recommend migrating one function at a time, performing testing and verification before proceeding.
### Prerequisites and imports
Make sure you're using at least Firebase CLI version `12.00` and `firebase-functions` version `4.3.0`. Any newer version will support 2nd gen as well as 1st gen.

2nd gen functions import from the `v2` subpackage in the `firebase-functions` SDK. This different import path is all the Firebase CLI needs to determine whether to deploy your function code as a 1st or 2nd gen function.

The `v2` subpackage is modular, and we recommend only importing the specific module that you need.

Before (1st gen):
```javascript
const functions = require("firebase-functions/v1");
```
After (2nd gen):
```javascript
// explicitly import each trigger
const {onRequest} = require("firebase-functions/v2/https");
const {onDocumentCreated} = require("firebase-functions/v2/firestore");
```
> **Note:** Remember, it is not possible to mix imports within a function. Features that are supported only by 2nd gen will not work with a v1 import, and the other way around.
### Update trigger definitions
The arguments passed to callbacks for some triggers have changed. In this example, note that the arguments to the `onDocumentCreated` callback have been consolidated into a single `event` object. Additionally, some triggers have convenient new configuration features, like the `onRequest` trigger's `cors` option.
```javascript
const {onRequest} = require("firebase-functions/v2/https");
const {onDocumentCreated} = require("firebase-functions/v2/firestore");

exports.date = onRequest({cors: true}, (req, res) => {
  // ...
});

exports.uppercase = onDocumentCreated("my-collection/{docId}", (event) => {
  /* ... */
});
```
### Minimize rewrites with destructuring
If your functions have complex bodies that rely heavily on 1st gen context or provider-specific parameters (like `message` or `snapshot`), you can use the 1st gen compatibility helpers built into the 2nd gen SDK.

The 2nd gen SDK automatically patches the event object with getters that match 1st gen signatures. This lets you use JavaScript destructuring to extract these properties directly in the handler signature, minimizing the need to rewrite your function logic.

| **Provider** | **1st gen Arguments** | **2nd gen Patched Event Destructuring** |
|---|---|---|
| Pub/Sub | `(message, context)` | `({ message, context }) => { ... }` |
| Cloud Firestore (created, deleted) | `(snapshot, context)` | `({ snapshot, context }) => { ... }` |
| Cloud Firestore (updated, written) | `(change, context)` | `({ change, context }) => { ... }` |
| Cloud Storage | `(object, context)` | `({ object, context }) => { ... }` |
| Realtime Database (created, deleted) | `(snapshot, context)` | `({ snapshot, context }) => { ... }` |
| Realtime Database (updated, written) | `(change, context)` | `({ change, context }) => { ... }` |
| Remote Config | `(version, context)` | `({ version, context }) => { ... }` |
| Cloud Scheduler | `(context)` | `({ context }) => { ... }` |
| Task Queue | `(data, context)` | `({ data, context }) => { ... }` |
```javascript
import { onMessagePublished } from "firebase-functions/v2/pubsub";

export const myPubSubV2 = onMessagePublished("my-topic", ({ message, context }) => {
  // No need to change the function body!
  const data = message.json;      // Uses v1 Message wrapper
  const eventId = context.eventId; // Uses v1 EventContext map
  // ... rest of the logic
});
```
### Use parameterized configuration
2nd gen functions drop support for `functions.config` in favor of a more secure interface for [defining configuration parameters declaratively](./config-env.md) inside your codebase. With the new `params` module, the CLI blocks deployment unless all parameters have a valid value, ensuring that a function isn't deployed with missing configuration.
```javascript
const {onRequest} = require("firebase-functions/v2/https");
const {defineSecret} = require("firebase-functions/params");

// Define the secret parameter
const apiKey = defineSecret("API_KEY");

exports.getQuote = onRequest(
  // make the secret available to this function
  { secrets: [apiKey] },
  async (req, res) => {
    // retrieve the value of the secret
    const quote = await fetchMotivationalQuote(apiKey.value());
    // ...
  }
);
```
Migrate existing `functions.config` values by exporting them to a secret in Cloud Secret Manager:
```bash
$ firebase functions:config:export
```
Bind the exported secret with `defineJsonSecret`:

   ```javascript
   const { onRequest } = require("firebase-functions/v2/https");
   const { defineJsonSecret } = require("firebase-functions/params");

   const config = defineJsonSecret("RUNTIME_CONFIG");

   exports.myFunction = onRequest(
     // Bind secret to your function
     { secrets: [config] },
     (req, res) => {
       // Access secret values via .value()
       const apiKey = config.value().someapi.key;
       // ...
   });
   ```
### Set runtime options
Configuration of [runtime options](./manage-functions.md) has changed between 1st and 2nd gen. 2nd gen also adds a new capability to set options for all functions.

2nd gen:
```javascript
const {onRequest} = require("firebase-functions/v2/https");
const {onDocumentCreated} = require("firebase-functions/v2/firestore");
const {setGlobalOptions} = require("firebase-functions/v2");

// locate all functions closest to users
setGlobalOptions({ region: "asia-northeast1" });

exports.date = onRequest({
    // Keep 5 instances warm for this latency-critical function
    minInstances: 5,
  }, (req, res) => {
  // ...
});

exports.uppercase = onDocumentCreated("my-collection/{docId}", (event) => {
  /* ... */
});
```
### Default service account (optional)
While 1st gen functions use the Google App Engine default service account to authorize access to Firebase APIs, 2nd gen functions use the Compute Engine default service account. This difference can lead to permissions issues for functions migrated to 2nd gen in cases where you have granted special permissions to the 1st gen service account. If you haven't changed any service account permissions, you can skip this step.

The recommended solution is to explicitly assign the existing 1st gen App Engine default service account to functions that you want to migrate, by setting `serviceAccount` on each migrated function:

Adapted (not in the official docs): `serviceAccountEmail` is replaced by `serviceAccount`, and the App Engine default service account address uses the project ID instead of the project number.
```javascript
const {onRequest} = require("firebase-functions/https");
const {onDocumentCreated} = require("firebase-functions/v2/firestore");
const {setGlobalOptions} = require("firebase-functions");

// Use the App Engine default service account for all functions
setGlobalOptions({serviceAccount: '<my-project-id>@appspot.gserviceaccount.com'});

// Now I use the App Engine default service account.
exports.date = onRequest({cors: true}, (req, res) => {
  // ...
});

// I do too!
exports.uppercase = onDocumentCreated("my-collection/{docId}", (event) => {
  // ...
});
```
Alternatively, you could make sure to modify the service account details to match all the necessary permissions on both the App Engine default service account (for 1st Gen) and the Compute Engine default service account (for 2nd Gen).
### Use concurrency
A significant advantage of 2nd gen functions is the ability of a single function instance to serve more than one request at once. This can dramatically reduce the number of cold starts experienced by end users. By default, concurrency is set at 80, but you can set it to any value from 1 to 1000:
```javascript
const {onRequest} = require("firebase-functions/v2/https");

exports.date = onRequest({
    // set concurrency value
    concurrency: 500
  },
  (req, res) => {
    // ...
});
```
Tuning concurrency can improve performance and reduce cost of functions. Learn more about concurrency in [Allow concurrent requests](./manage-functions.md).
#### Audit global variable usage
1st gen functions written without concurrency in mind might use global variables that are set and read on each request. When concurrency is enabled and a single instance starts handling multiple requests at once, this may introduce bugs in your function as concurrent requests start setting and reading global variables simultaneously.

To restore 1st gen behavior temporarily, set `cpu: "gcf_gen1"` and `concurrency: 1`.

However, this is not recommended as a long-term fix, because it forfeits the performance advantages of 2nd gen functions. Instead, audit usage of global variables in your functions, and remove these temporary settings when you're ready.
### Migrate traffic
Just as when [changing a function's region or trigger type](./manage-functions.md), you'll need to give the 2nd gen function a new name and slowly migrate traffic to it.

It is not possible to upgrade a function from 1st to 2nd gen with the same name and run `firebase deploy`. Doing so will result in the error:
```text
Upgrading from GCFv1 to GCFv2 is not yet supported. Please delete your old function or wait for this feature to be ready.
```
The migration strategy depends on the type of trigger your function uses.
#### Callable, Task Queue, and HTTP triggers
These triggers are direct invocations. Because the 2nd gen function will have a new name (and a new URL for HTTP triggers), you can migrate traffic by updating the clients.

1. Rename the function in your code (for example, rename `myCallable` to `myCallableV2`).
2. Deploy the function. Both the 1st gen and 2nd gen functions are now running.
3. Update your client code or caller to point to the new 2nd gen function's name or URL.
4. Once all traffic has shifted to the new function, delete the 1st gen function using the Firebase CLI's `firebase functions:delete` command.
#### Background triggers
Background triggers (such as Pub/Sub, Cloud Firestore, and Cloud Storage triggers) respond to events in your project. To avoid missing any events during the transition, you must temporarily run both the 1st gen and 2nd gen functions side-by-side.

During the transition period, both functions will trigger on the same event. This means your business logic will run twice per event. Ensure your function is [idempotent](https://firebase.google.com/docs/functions/tips#write_idempotent_functions) before proceeding.

1. Add the 2nd gen function alongside the 1st gen function, keeping the existing 1st gen function in your code, and adding the 2nd gen function listening to the same event source.

   > [!TIP]
   > **Tip:** Use a passthrough for verification. To avoid duplicating your business logic in your codebase during the transition, or to verify that the 2nd gen function is correctly receiving events before fully trusting it, make the 2nd gen function a passthrough that calls the 1st gen function using the `run` method.

2. Run `firebase deploy`. Both functions are now active and listening to the same events.
3. Verify the 2nd gen function is receiving traffic. Monitor the logs for both functions. Ensure that the 2nd gen function is invoked for all events and that calls are succeeding.
4. Once you're confident that the function is performing correctly, move the actual business logic from the 1st gen function into the 2nd gen function's body. If you used the passthrough method, remove the call to the 1st gen function's `run` method.

   Deploy this change.
5. Remove the 1st gen function definition from your code and redeploy. The CLI will prompt you to delete the 1st gen function from Google Cloud.

## Notes
- Corrected: the official page says to set `serviceAccountEmail`; `firebase-functions` 7.4.1 option types define `serviceAccount` only.
- Corrected: the official sample writes `<my-project-number>@appspot.gserviceaccount.com`. The App Engine default service account is `PROJECT_ID@appspot.gserviceaccount.com` (see the version comparison table).
- `functions.config()` was removed in `firebase-functions` 7.0.0 (the 7.4.1 types declare it as `never`), so code that calls it only runs on older SDK versions. The page states that deployments using `functions.config` fail after March 2027.
- Corrected: the official table lists `({ snapshot, context })` for every Cloud Firestore and Realtime Database trigger. In the `firebase-functions` 7.4.1 types, the updated and written triggers (including the `WithAuthContext` variants) expose `change` instead, so the table splits those rows.
- Corrected: the official page puts the delimiter row of the provider mapping table above its header row.
- Omitted: the sample output of `functions:config:export` (broken code fence in the source), the 1st gen "before" samples for parameterized configuration and runtime options, and some passthrough (including the `myPubSub.run()` sample) and destructuring migration code; step 4 therefore names the `run` method instead of `myPubSub.run()`.
- `cors: true` in the samples allows requests from every origin. Pass a list of allowed origins when the function is not meant to be public.
- Source: https://firebase.google.com/docs/functions/2nd-gen-upgrade (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Cloud Functions version comparison](./version-comparison.md)
- [Configure your environment](./config-env.md)
- [Manage functions](./manage-functions.md)
