---
source: https://firebase.google.com/docs/functions/manage-functions
---

# Manage functions

Deploy, delete, and rename functions, and set runtime options such as Node.js version, scaling, timeout, memory, CPU, and service account.

## Signature / Usage
### Deploy
```
firebase deploy --only functions
```
By default, the Firebase CLI deploys all of the functions inside your source at the same time. If your project contains more than 5 functions, we recommend that you use the `--only` flag with specific function names to deploy only the functions that you've edited. [Deploying specific functions](https://firebase.google.com/docs/cli#deploy_specific_functions) this way speeds up the deployment process and helps you avoid running into deployment quotas. For example:
```
firebase deploy --only functions:addMessage,functions:makeUppercase
```
When deploying large numbers of functions, you may exceed the standard quota and receive HTTP 429 or 500 error messages. To solve this, deploy functions in groups of 10 or fewer.
### Delete
All deletion operations prompt you to confirm before removing the function from production.

Explicit function deletion in the Firebase CLI supports multiple arguments as well as functions groups, and allows you to specify a function running in a particular region. Also, you can override the confirmation prompt.

- Deletes all functions that match the specified name in all regions:
  ```
  firebase functions:delete FUNCTION-1_NAME
  ```
- Deletes a specified function running in a non-default region:
  ```
  firebase functions:delete FUNCTION-1_NAME --region REGION_NAME
  ```
- Deletes more than one function:
  ```
  firebase functions:delete FUNCTION-1_NAME FUNCTION-2_NAME
  ```
- Deletes a specified functions group:
  ```
  firebase functions:delete GROUP_NAME
  ```
- Bypasses the confirmation prompt:
  ```
  firebase functions:delete FUNCTION-1_NAME --force
  ```
With implicit function deletion, `firebase deploy` parses your source and removes from production any functions that have been removed from the file.
### Rename a function or change its region
To rename a function, create a new renamed version of the function in your source and then run two separate deployment commands. The first command deploys the newly named function, and the second command removes the previously deployed version.
Then run the following commands to deploy the new function:
```
# Deploy new function
firebase deploy --only functions:webhookNew

# Wait until deployment is done; now both functions are running

# Delete webhook
firebase functions:delete webhook
```
If you are changing the specified [regions](https://firebase.google.com/docs/functions/locations) for a function that's handling production traffic, you can prevent event loss by performing these steps in order:
1. Rename the function, and change its region or regions as desired.
2. Deploy the renamed function, which results in temporarily running the same code in both sets of regions.
3. Delete the previous function.
```javascript
// before
exports.firestoreTrigger = onDocumentCreated(
  "my-collection/{docId}",
  (event) => {},
);

// after
exports.firestoreTriggerAsia = onDocumentCreated(
  {
    document: "my-collection/{docId}",
    region: "asia-northeast1",
  },
  (event) => {},
);
```
### Change trigger type
1. Modify the source code to include a new function with the desired trigger type.
2. Deploy the function, which results in temporarily running both the old and new functions.
3. Explicitly delete the old function from production using the Firebase CLI.
### Set the Node.js version
- **Node.js 22**
- **Node.js 20**
- **Node.js 18 (deprecated)**

Node.js Versions 14 and 16 were decommissioned in early 2025. Deployment with these versions is disabled. See the [support schedule](https://cloud.google.com/functions/docs/runtime-support#node.js) for important information regarding ongoing support for these versions of Node.js.

You can set the version in the `engines` field in the `package.json` file that was created in your `functions/` directory during initialization. For example, to use only version 22, edit this line in `package.json`:

Adapted (not in the official docs): version `20` is changed to `22`.
```json
"engines": {"node": "22"}
```
If you are using Yarn package manager or have other specific requirements for the `engines` field, you can set the runtime for the Firebase SDK for Cloud Functions in `firebase.json` instead:

Adapted (not in the official docs): runtime `nodejs20` is changed to `nodejs22` (and the comment to `nodejs24`).
```json
{
  "functions": {
    "runtime": "nodejs22" // or nodejs24
  }
}
```
The CLI uses the value set in `firebase.json` in preference to any value or range that you set separately in `package.json`.
### Module system
The default module system in Node.js is CommonJS (CJS), but current Node.js versions also support ECMAScript Modules (ESM). Cloud Functions supports both.

To use ESM instead, set the `"type": "module"` field in your `package.json` file.

Once you set this, use ESM `import` and `export` syntax:
```javascript
import {onRequest} from "firebase-functions/https";

export const helloWorld = onRequest(async (req, res) => res.send("Hello from Firebase!"));
```
### Minimum instances
```javascript
const { onCall } = require("firebase-functions/v2/https");

exports.getAutocompleteResponse = onCall(
  {
    // Keep 5 instances warm for this latency-critical function
    minInstances: 5,
  },
  (event) => {
    // Autocomplete user's search term
  }
);
```
To reduce cold starts only in production, set the minimum instances value from a parameterized configuration and keep it at zero in test projects.
### Maximum instances
You can set a value for maximum instances in function source code. Set the `maxInstances` option, for example `{ topic: "topic-name", maxInstances: 100 }`.

If an HTTP function is scaled up to the maximum instances limit, new requests are queued for 30 seconds and then rejected with a response code of `429 Too Many Requests` if no instance is available by then.
### Service account
You might want to override the default service account and limit a function to the exact resources needed. You can do this by creating a custom service account and assigning it to the appropriate function using the `serviceAccount` configuration value:
```javascript
const { onRequest } = require("firebase-functions/https");

exports.helloWorld = onRequest(
    {
        // This function doesn't access other Firebase project resources, so it uses a limited service account.
        serviceAccount:
            "my-limited-access-sa@", // or prefer the full form: "my-limited-access-sa@my-project.iam.gserviceaccount.com"
    },
    (request, response) => {
        response.send("Hello from Firebase!");
    },
);
```
If you want to set the same service account for all of your functions, you can do that with the [setGlobalOptions](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions#setglobaloptions) function.
### Timeout and memory
```javascript
exports.convertLargeFile = onObjectFinalized({
  timeoutSeconds: 300,
  memory: "1GiB",
}, (event) => {
  // Do some complicated things that take a lot of memory and time
});
```
### CPU
If you prefer 1st gen behavior for your 2nd gen functions, set 1st gen defaults as a global option:
```javascript
// Turn off Firebase defaults
setGlobalOptions({ cpu: 'gcf_gen1' });
```
For CPU-intensive functions, 2nd gen provides the flexibility to configure additional CPU. You can boost CPU on a per-function basis as shown:
```javascript
// Boost CPU in a function:
export const analyzeImage = onObjectFinalized({ cpu: 2 }, (event) => {
  // computer vision goes here
});
```
### Default CPU by memory
Up to 2GB of memory allocated, each function in Cloud Functions for Firebase (2nd gen) defaults to one CPU, and then increases to 2 CPU for 4 and 8GB. Note that *this is significantly different from 1st gen default behavior* in ways that could lead to slightly higher costs for low-memory functions as expressed in the following table:

| RAM allocated | Version 1 default CPU (fractional) | Version 2 default CPU | Price increase per ms |
|---|---|---|---|
| 128MB | 1/12 | 1 | 10.5x |
| 256MB | 1/6 | 1 | 5.3x |
| 512MB | 1/3 | 1 | 2.7x |
| 1GB | 7/12 | 1 | 1.6x |
| 2GB | 1 | 1 | 1x |
| 4GB | 2 | 2 | 1x |
| 8GB | 2 | 2 | 1x |
| 16 GB | n/a | 4 | n/a |
### Concurrency
In Cloud Functions for Firebase (1st gen), each instance could handle one request at a time, so scaling behavior was set only with minimum and maximum instances settings. In addition to controlling the number of instances, in Cloud Functions for Firebase (2nd gen) you can control the number of requests each instance can serve at the same time with the `concurrency` option. The default value for concurrency is 80, but you can set it to any integer between 1 and 1000.

Functions with higher concurrency settings can absorb spikes of traffic without cold starting because each instance likely has some headroom. If an instance is configured to handle up to 50 concurrent requests but is currently handling only 25, it can handle a spike of 25 additional requests without requiring a new instance to cold start. By contrast, with a concurrency setting of just 1, that spike in requests could lead to 25 cold starts.

> [!IMPORTANT]
> **Important:** Concurrency is available only to functions with at least 1 full CPU. Setting a function's CPU to a fractional value or setting CPU to `gcf_gen1` for a function with less than 2GB RAM will disable concurrency. See [Override CPU defaults](#cpu).
### `preserveExternalChanges`
As a best practice, these options (except for Node.js version) should be set on a configuration object inside the function code. This [`RuntimeOptions`](https://firebase.google.com/docs/reference/functions/firebase-functions.runtimeoptions) object is the source of truth for your function's runtime options, and will override options that were set using any other method (such as the Google Cloud console or gcloud CLI).

If your development workflow involves manually setting runtime options using the Google Cloud console or gcloud CLI and you *don't* want these values to be overridden on each deploy, set the `preserveExternalChanges` option to `true`. With this option set to `true`, Firebase merges the runtime options set in your code with the settings of the currently-deployed version of your function with the following priority:

1. Option is set in functions code: override external changes.
2. Option is set to `RESET_VALUE` in functions code: override external changes with the default value.
3. Option is not set in functions code, but is set in currently deployed function: use the option specified in the deployed function.

Using the `preserveExternalChanges: true` option is *not recommended* for most scenarios because your code will no longer be the full source of truth for runtime options for your functions. If you do use it, check the Google Cloud console or use the gcloud CLI to view a function's full configuration.
### Artifact Registry cleanup
To help manage storage costs, Firebase CLI 14.0.0 and higher lets you configure an [Artifact Registry cleanup policy](https://cloud.google.com/artifact-registry/docs/repositories/cleanup-policy) for repositories that store deployment artifacts after each function deployment.
```bash
firebase functions:artifacts:setpolicy --days 7  # Delete images older than 7 days
```
```bash
$ firebase functions:artifacts:setpolicy --location europe-west1
```
```bash
$ firebase functions:artifacts:setpolicy --none
```
### Client timeout for callables
> **Note:** For [HTTP callable functions](./callable.md), the client SDKs enforce a separate default request timeout of 70 seconds (or 60 seconds on Flutter). If you increase a callable function's server-side timeout beyond 70 seconds, you must also [increase the client-side timeout](./callable.md) in your client app to avoid `DEADLINE_EXCEEDED` (`deadline-exceeded`) errors.

## Options / Props
### Timeout limits
| Function type | Maximum timeout |
|---|---|
| HTTP and callable functions | 3600 seconds (60 minutes) |
| Scheduled/Task queue functions | 1800 seconds (30 minutes) |
| Other event-driven functions | 540 seconds (9 minutes) |
### Default service accounts
| Generation | Default service account |
|---|---|
| 2nd gen functions | PROJECT_NUMBER-compute@developer.gserviceaccount.com (named *Compute Engine default service account*) |
| 1st gen functions | PROJECT_ID@appspot.gserviceaccount.com (named *App Engine default service account*) |

## Notes
- Corrected: the official page lists Node.js 22, 20, and 18 (deprecated). The runtime table bundled with `firebase-tools` 16.0.1 gives decommission dates of 2025-10-30 for Node.js 18 and 2026-10-30 for Node.js 20; Node.js 22 and 24 are GA and 26 is beta (checked 2026-12-23). The CLI itself requires Node.js 22 or later. The `engines` and `firebase.json` samples use 22 for that reason.
- `firebase functions:delete --force` skips the confirmation prompt, and implicit deletion removes functions that are missing from the source. Name the functions and check the target project first.
- Make functions idempotent before running the old and new versions side by side.
- A minimum number of instances incurs idle-rate billing.
- To vary `minInstances` per project, pass a `defineInt` parameter (see [Configure your environment](./config-env.md)).
- Omitted: the console steps for memory and timeout, and some before/after listings.
- Source: https://firebase.google.com/docs/functions/manage-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Organize multiple functions](./organize-functions.md)
- [Configure your environment](./config-env.md)
- [Quotas and limits](./quotas.md)
- [Call functions from your app](./callable.md)
