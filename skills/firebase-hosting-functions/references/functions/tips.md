---
source: https://firebase.google.com/docs/functions/tips
---

# Tips and tricks

Best practices for designing, implementing, testing, and deploying functions: correctness, deployment discovery, and cold-start performance.

## Signature / Usage

> [!NOTE]
> **Note:** Several recommendations center around the *cold start*. Functions are stateless, and the execution environment is often initialized from scratch, which can take significant time. Avoid unnecessary cold starts and streamline the process (for example, by avoiding unnecessary dependencies).

### Write idempotent functions

Your functions should produce the same result even if they are called multiple times. This lets you retry an invocation if the previous invocation fails part way through your code. See [retrying event-driven functions](./retries.md).

### Do not start background activities

Background activity is anything that happens after your function has terminated.
A function invocation finishes once the function returns or otherwise signals
completion, such as by calling the `callback` argument in Node.js event-driven
functions. Any code run after graceful termination cannot access the CPU and
will not make any progress.

> [!NOTE]
> **Note:** If a Node.js event-driven function returns a Promise, Cloud Functions ensures that the Promise is settled before terminating.

In addition, when a subsequent invocation is executed in the same environment,
your background activity resumes, interfering with the new invocation. This may
lead to unexpected behavior and errors that are hard to diagnose. Accessing
the network after a function terminates usually leads to connections being reset
(`ECONNRESET` error code).

Background activity can often be detected in logs from individual invocations,
by finding anything that is logged after the line saying that the invocation
finished. Background activity can sometimes be buried deeper in the code,
especially when asynchronous operations such as callbacks or timers are present.
Review your code to make sure all asynchronous operations finish before you
terminate the function.

Local disk storage in the temporary directory is an in-memory filesystem. Files
that you write consume memory available to your function, and sometimes persist
between invocations. Failing to explicitly delete these files may eventually
lead to an out-of-memory error and a subsequent cold start.

You can reduce memory requirements when processing larger files using pipelining.
For example, you can process a file on Cloud Storage by creating a read stream,
passing it through a stream-based process, and writing the output stream
directly to Cloud Storage.

### Functions Framework

To ensure that the same dependencies are installed consistently across
environments, we recommend that you include the Functions Framework library in
your package manager and pin the dependency to a specific version of Functions
Framework.

To do this, include your preferred version in the relevant lock file (for example,
`package-lock.json` for Node.js).

If Functions Framework is not explicitly listed as a dependency, it will
automatically be added during the build process using the latest available version.

### Avoid deployment timeouts during initialization

If your function deployment fails with a timeout error, it likely means that
your function's global scope code is taking too long to execute during the
deployment process.

The Firebase CLI has a default timeout for discovering your functions during
deployment. If initialization logic in your functions' source code (loading
modules, making network calls, so on) exceeds this timeout, deployment may fail.

To avoid the timeout, use `onInit()` to defer initialization (recommended), or increase the discovery timeout.

Use the `onInit()` hook to avoid running the initialization code during
deployment. Code inside the `onInit()` hook will only run when the function is
deployed to Cloud Run functions, not during the deployment process
itself.

```javascript
const { onInit } = require('firebase-functions/v2/core');
const { onRequest } = require('firebase-functions/v2/https');

// Example of a slow initialization task
function slowInitialization() {
  // Simulate a long-running operation (e.g., loading a large model, network request).
  return new Promise(resolve => {
      setTimeout(() => {
          console.log("Slow initialization complete");
          resolve("Initialized Value");
      }, 20000); // Simulate a 20-second delay
  });
}
let initializedValue;

onInit(async () => {
  initializedValue = await slowInitialization();
});

exports.myFunction = onRequest((req, res) => {
  // Access the initialized value. It will be ready after the first invocation.
  res.send(`Value: ${initializedValue}`);
});
```

If you cannot refactor your code to use `onInit()`, increase the CLI's deployment timeout with the `FUNCTIONS_DISCOVERY_TIMEOUT` environment variable:

Adapted (not in the official docs): the shell prompt characters are removed.
```bash
export FUNCTIONS_DISCOVERY_TIMEOUT=30
firebase deploy --only functions
```

### Use Sendgrid to send emails

Cloud Functions does not allow outbound connections on port 25, so you cannot
make non-secure connections to an SMTP server. The recommended way to send
emails is to use a third party service such as [SendGrid](https://sendgrid.com/).
You can find other options for sending email in the
[Sending Email from an Instance](https://cloud.google.com/compute/docs/tutorials/sending-mail)
tutorial for Google Compute Engine.

### Avoid low concurrency

Because cold starts are expensive, being able to reuse recently started
instances during a spike is a great optimization to handle load. Limiting
concurrency limits how existing instances can be leveraged, therefore incurring more cold starts.
[Increasing concurrency](./manage-functions.md) helps defer multiple requests per instance, making spikes of load easier to handle.

> [!NOTE]
> **Note:** As efficiency increases and their required number is reduced, individual function instances may use more memory to hold requests and require more CPU to process them.

### Use dependencies wisely

Because functions are stateless, the execution environment is often initialized
from scratch (during what is known as a *cold start*). When a cold start occurs,
the global context of the function is evaluated.

If your functions import modules, the load time for those modules can add to the
invocation latency during a cold start. You can reduce this latency, as well as
the time needed to deploy your function, by loading dependencies correctly and
not loading dependencies your function doesn't use.

### Use global variables to reuse objects in future invocations

There is no guarantee that the state of a function will be
preserved for future invocations. However, Cloud Functions often recycles the
execution environment of a previous invocation. If you declare a variable in
global scope, its value can be reused in subsequent invocations without having
to be recomputed.

This way you can cache objects that may be expensive to recreate on each
function invocation. Moving such objects from the function body to global scope
may result in significant performance improvements. The following example
creates a heavy object only once per function instance, and shares it across all
function invocations reaching the given instance:

```javascript
console.log('Global scope');
const perInstance = heavyComputation();
const functions = require('firebase-functions');

exports.function = functions.https.onRequest((req, res) => {
  console.log('Function invocation');
  const perFunction = lightweightComputation();

  res.send(`Per instance: ${perInstance}, per function: ${perFunction}`);
});
```

It is particularly important to cache network connections, library references, and API client objects in global scope. See [Optimizing networking](./networking.md).

> [!NOTE]
> **Note:** Background tasks should not be performed outside of the duration of a request. If you need to initialize a global variable with the result from an expensive background task, perform the task during your function's execution and store its result before sending a response.

### Reduce cold starts by setting a minimum number of instances

By default, Cloud Functions scales the number of instances based on the
number of incoming requests. You can change this default behavior by setting a
minimum number of instances that Cloud Functions must keep ready to
serve requests. Setting a minimum number of instances reduces cold starts of
your application. We recommend setting a minimum number of instances, and
completing initialization at load time, if your application is latency-sensitive.
See [Control scaling behavior](./manage-functions.md) for more information on these runtime options.

### Notes about cold start and initialization

Global initialization happens at load time. Without it, the first request
would need to complete initialization and load modules, thereby incurring higher
latency.

However, global initialization also has an impact on cold starts. To minimize
this impact, initialize only what is needed for the first request, to keep the
first request's latency as low as possible.

This is especially important if you configured min instances as
described above for a latency-sensitive function. In that
scenario, completing initialization at load time and caching useful data
ensures that the first request doesn't need to do it and is served with low
latency.

If you initialize variables in global scope, depending on the language,
long initialization times can result in two behaviors:
- for some combination of languages and async libraries, the function
framework can run asynchronously and return immediately, causing code to
continue running in the background, which could cause issues such as
not being able to access the CPU. To avoid this, you should block on module initialization as described below. This also ensures that requests are not served until the initialization is complete.
- on the other hand, if the initialization is synchronous, the long
initialization time will cause longer cold starts, which could be an issue
especially with low concurrency functions during spikes of load.

> [!NOTE]
> **Note:** if you chose to use longer cold start times and min_instances, we also recommend that you use high concurrency in order to better support spikes of traffic.

#### Example of prewarming an async node.js library

Node.js with Firestore is an example of async node.js library. In order
to take advantage of min_instances, the following code completes loading
and initialization at load time, blocking on the module loading.

TLA is used, which means ES6 is required, using an `.mjs` extension for
the node.js code or adding `type: module` to the package.json file.

Adapted (not in the official docs): the fence language is `json`.
```json
{
  "main": "main.js",
  "type": "module",
  "dependencies": {
    "@google-cloud/firestore": "^7.10.0",
    "@google-cloud/functions-framework": "^3.4.5"
  }
}
```

```javascript
import Firestore from '@google-cloud/firestore';
import * as functions from '@google-cloud/functions-framework';

const firestore = new Firestore({preferRest: true});

// Pre-warm firestore connection pool, and preload our global config
// document in cache. In order to ensure no other request comes in,
// block the module loading with a synchronous global request:
const config = await firestore.collection('collection').doc('config').get();

functions.http('fetch', (req, res) => {

// Do something with config and firestore client, which are now preloaded
// and will execute at lower latency.
});
```

#### Examples of global initialization

```javascript
const functions = require('firebase-functions');
let myCostlyVariable;

exports.function = functions.https.onRequest((req, res) => {
  doUsualWork();
  if(unlikelyCondition()){
      myCostlyVariable = myCostlyVariable || buildCostlyVariable();
  }
  res.status(200).send('OK');
});
```

This is particularly important if you define several functions in a single file,
and different functions use different variables. Unless you use lazy
initialization, you may waste resources on variables that are initialized but
never used.

### Lazy-load dependencies

To isolate functions with heavy dependencies from latency-sensitive functions, the primary recommendation is to configure [codebase isolation in
`firebase.json`](https://firebase.google.com/docs/functions/organize-functions#organize_functions_in_codebases). Each codebase packages and deploys independently, so isolating heavy dependencies avoids container and build bloat, keeps unmodified codebases eligible for skipped deploys, and prevents those dependencies from slowing down cold starts in another package.

If you define multiple functions in the same codebase or file, top-level static imports load every dependency during cold start, even when a function doesn't use that dependency. To avoid loading unused dependencies during cold start, you can lazy-load modules inside the function handler by using dynamic `import()` in Node.js. While Node.js caches the module after the first import, the first request to that function pays the load cost, so minimum instances won't pre-warm the lazily-loaded module.

In TypeScript, define a lightweight trigger wrapper in the entry file and
dynamically import the function implementation when invoked:
**index.ts**

```typescript
import { onCall, type CallableRequest } from "firebase-functions/https";

export const functionTwo = onCall(async (request: CallableRequest) => {
  return (await import("./functionTwo.js")).functionTwo(request);
});
```

**functionTwo.ts**

```typescript
import heavyModule from "heavy-module";
import type { CallableRequest } from "firebase-functions/https";

export async function functionTwo(request: CallableRequest) {
  return heavyModule(request.data);
}
```

> [!NOTE]
> **Note:** Keep trigger options, `define*` params and secrets, `setGlobalOptions()`, and `onInit()` in statically imported files, because deploy-time discovery doesn't execute handlers.

## Notes

- Unit of `FUNCTIONS_DISCOVERY_TIMEOUT` is seconds: `firebase-tools` 16.0.1 multiplies the value by 1000 milliseconds, and uses 10 seconds when it is unset.
- In the prewarming example, the official text shows `"main": "main.js"` with `"type": "module"` and also mentions an `.mjs` extension; either one makes the file an ES module, which top-level `await` requires.
- `heavyComputation`, `lightweightComputation`, `doUsualWork`, `unlikelyCondition`, and `buildCostlyVariable` are placeholders. Snippets that use `functions.https.onRequest` rely on the root `firebase-functions` import, which is the 2nd gen API in 7.4.1, and have no authentication.
- Do not cache per-user data or credentials in global variables: instances serve concurrent requests from different users.
- Source: https://firebase.google.com/docs/functions/tips (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Optimize networking](./networking.md)
- [Manage functions](./manage-functions.md)
- [Retry asynchronous functions](./retries.md)
- [Organize multiple functions](./organize-functions.md)
