---
source: https://firebase.google.com/docs/extensions/publishers/get-started
---

# Get started: build an extension

A tutorial that builds `rtdb-uppercase-messages`, an extension that watches Realtime Database for messages and converts them to upper case, then tests and documents it and explains how publishing works.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but after that date you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Extension users: see [Migrate as a user](./users-migrate.md). Extension authors: see [Migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

### 1. Set up and initialize

Install Node.js 22 or 24 (for example with [nvm](https://github.com/creationix/nvm) or [nvm-windows](https://github.com/coreybutler/nvm-windows)) and the latest [Firebase CLI](https://firebase.google.com/docs/cli). Create the directory and initialize: choose JavaScript (TypeScript also works), answer "yes" to installing dependencies, and accept the other defaults.

Install the CLI with `npm install -g firebase-tools`, create and enter the directory with `mkdir rtdb-uppercase-messages && cd rtdb-uppercase-messages`, then run `firebase ext:dev:init`.

### 2. Try the generated example in the emulator

The skeleton has a `greetTheWorld` HTTP function and an `integration-tests` directory. Change directory with `cd functions/integration-tests`, start the emulator with a demo project with `firebase emulators:start --project=demo-test`, open the printed function URL ("Hello World from greet-the-world"), then edit `functions/index.js`; the emulator reloads changes automatically.

### 3. Edit extension.yaml

Replace the whole file:

```yaml
name: rtdb-uppercase-messages
version: 0.0.1
specVersion: v1beta  # Firebase Extensions specification version; don't change

# Friendly display name for your extension (~3-5 words)
displayName: Convert messages to upper case

# Brief description of the task your extension performs (~1 sentence)
description: >-
  Converts messages in RTDB to upper case

author:
  authorName: Your Name
  url: https://your-site.example.com

license: Apache-2.0  # Required license

# Public URL for the source code of your extension
sourceUrl: https://github.com/your-name/your-repo
```

Name extensions `<firebase-product>-<description-of-tasks-performed>`. In `functions/integration-tests/firebase.json`, change `greet-the-world` to `rtdb-uppercase-messages`, and rename `extensions/greet-the-world.env` there to `extensions/rtdb-uppercase-messages.env`.

### 4. Write the function and declare it

Replace `functions/index.js`.

Adapted (not in the official docs): the `initializeApp` import is added, and the listener path and comments match the declaration below.

```javascript
import { database, logger } from "firebase-functions/v1";
import { initializeApp } from "firebase-admin/app";

const app = initializeApp();

// Listens for new messages added to /messages/{pushId}/original and creates an
// uppercase version of the message to /messages/{pushId}/upper
// for all databases in 'us-central1'
export const makeuppercase = database
  .ref("/messages/{pushId}/original")
  .onCreate(async (snapshot, context) => {
    // Grab the current value of what was written to the Realtime Database.
    const original = snapshot.val();

    // Convert it to upper case.
    logger.log("Uppercasing", context.params.pushId, original);
    const uppercase = original.toUpperCase();

    // Setting an "upper" sibling in the Realtime Database.
    const upperRef = snapshot.ref.parent.child("upper");
    await upperRef.set(uppercase);
});
```

The file uses ES modules, so set this in `functions/package.json`:

```json
{
  "name": "rtdb-uppercase-messages",
  "main": "index.js",
  "type": "module",
  ...
}
```

Declare the function under `resources` in `extension.yaml`:

```yaml
resources:
  - name: makeuppercase
    type: firebaseextensions.v1beta.function
    properties:
      eventTrigger:
        eventType: providers/google.firebase.database/eventTypes/ref.create
        # DATABASE_INSTANCE (project's default instance) is an auto-populated
        # parameter value. You can also specify an instance.
        resource: projects/_/instances/${DATABASE_INSTANCE}/refs/messages/{pushId}/original
      runtime: "nodejs18"
```

Stop the emulator (Ctrl-C). From `functions/integration-tests`, set up the Functions and Database emulators (skip the default project, accept default ports, allow downloads) with `firebase init emulators`, and restart with `firebase emulators:start --project=demo-test`.

In the Database emulator UI, edit the root node (field `messages`, type `json`, value `{"11": {"original": "recipe"}}`). Message 11 should get the child `"upper": "RECIPE"`; check the logs and database tabs, and try adding more records.

### 5. Declare APIs and roles

The function writes to Realtime Database, so add the role (triggering alone needs none). Google APIs go in `apis` (users can enable them at installation; not needed here), non-Google APIs in `externalServices` for documentation.

```yaml
roles:
  - role: firebasedatabase.admin
    reason: Allows the extension to write to RTDB.
```

### 6. Make the path configurable

Add a `params` section.

Adapted (not in the official docs): the `params:` key is shown.

```yaml
params:
  - param: MESSAGE_PATH
    label: Message path
    description: >-
      What is the path at which the original text of a message can be found?
    type: string
    default: /messages/{pushId}/original
    required: true
    immutable: false
```

Change the `resource` of `makeuppercase`:

```yaml
resource: projects/_/instances/${DATABASE_INSTANCE}/refs/${param:MESSAGE_PATH}
```

In the code, read the same value (documentation only: the deployed trigger comes from `extension.yaml`) and log it:

```javascript
export const makeuppercase = database.ref(process.env.MESSAGE_PATH).onCreate(
  async (snapshot, context) => {
    logger.log("Found new message at ", snapshot.ref);

    // Grab the current value of what was written to the Realtime Database.
    ...
```

Installation prompts for parameters; the emulator does not, so replace `GREETING` in `functions/integration-tests/extensions/rtdb-uppercase-messages.env` with a deliberately different path:

```text
MESSAGE_PATH=/msgs/{pushId}/original
```

Restart the emulator and add the data under `msgs` (type `json`, value `{"11": {"original": "recipe"}}`). The function should run and log the path.

### 7. Add an asynchronous user hook

Declare the event in `extension.yaml`. Name events `<publisher-id>.<extension-id>.<version>.<description>`; use `test-publisher` until you have a publisher ID.

```yaml
events:
  - type: test-publisher.rtdb-uppercase-messages.v1.complete
    description: >-
      Occurs when message uppercasing completes. The event subject will contain
      the RTDB URL of the uppercase message.
```

Publish it at the end of `makeuppercase`, using the `initializeApp` call from step 4.

Adapted (not in the official docs): the repeated `initializeApp` import and `app` declaration are removed, and `publish()` is awaited.

```javascript
// Import the Eventarc library:
import { getEventarc } from "firebase-admin/eventarc";

// In makeuppercase, after upperRef.set(uppercase), add:

// Set eventChannel to a newly-initialized channel, or `undefined` if events
// aren't enabled.
const eventChannel =
  process.env.EVENTARC_CHANNEL &&
  getEventarc().channel(process.env.EVENTARC_CHANNEL, {
    allowedEventTypes: process.env.EXT_SELECTED_EVENTS,
  });

// If events are enabled, publish a `complete` event to the configured
// channel.
if (eventChannel) {
  await eventChannel.publish({
    type: "test-publisher.rtdb-uppercase-messages.v1.complete",
    subject: upperRef.toString(),
    data: {
      "original": original,
      "uppercase": uppercase,
    },
  });
}
```

`EVENTARC_CHANNEL` is defined only if the user enabled at least one event type. For the emulator, set both variables in the `.env` file:

```text
EVENTARC_CHANNEL=locations/us-central1/channels/firebase
EXT_SELECTED_EVENTS=test-publisher.rtdb-uppercase-messages.v1.complete
```

Now act as a user. From `functions/integration-tests`, initialize a project (no default project, JavaScript, install dependencies) with `firebase init functions`.

Paste into `integration-tests/functions/index.js` (ES modules, as in step 4):

```javascript
import { logger } from "firebase-functions/v1";
import { onCustomEventPublished } from "firebase-functions/v2/eventarc";

import { initializeApp } from "firebase-admin/app";
import { getDatabase } from "firebase-admin/database";

const app = initializeApp();

export const extraemphasis = onCustomEventPublished(
  "test-publisher.rtdb-uppercase-messages.v1.complete",
  async (event) => {
    logger.info("Received makeuppercase completed event", event);

    const refUrl = event.subject;
    const ref = getDatabase().refFromURL(refUrl);
    const upper = (await ref.get()).val();
    return ref.set(`${upper}!!!`);
  }
);
```

Restart the emulator and add the same `msgs` data: `upper` should end up as `RECIPE!!!`.

### 8. Add a lifecycle handler that backfills

Add to `functions/index.js`. It processes a few records, then re-enqueues itself so large databases do not hit the function timeout.

Adapted (not in the official docs): the handler pages through the records by key and stops at the last page (see Notes).

```javascript
import { tasks } from "firebase-functions/v1";

import { getDatabase } from "firebase-admin/database";
import { getExtensions } from "firebase-admin/extensions";
import { getFunctions } from "firebase-admin/functions";

const BATCH_SIZE = 20;

export const backfilldata = tasks.taskQueue().onDispatch(async (data) => {
  // The first invocation gets no cursor and starts at the first key.
  const cursor = data?.cursor;
  let query = getDatabase()
    .ref(process.env.MESSAGE_PATH)
    .parent.parent.orderByKey();
  if (cursor) {
    query = query.startAfter(cursor);
  }
  const batch = await query.limitToFirst(BATCH_SIZE).get();

  const promises = [];
  let lastKey;
  batch.forEach((msg) => {
    lastKey = msg.key;
    if (msg.hasChild("original") && !msg.hasChild("upper")) {
      const upper = msg.child("original").val().toUpperCase();
      promises.push(msg.child("upper").ref.set(upper));
    }
  });
  await Promise.all(promises);

  if (batch.numChildren() === BATCH_SIZE) {
    const queue = getFunctions().taskQueue(
      "backfilldata",
      process.env.EXT_INSTANCE_ID
    );
    return queue.enqueue({ cursor: lastKey });
  } else {
    return getExtensions()
      .runtime()
      .setProcessingState("PROCESSING_COMPLETE", "Backfill complete.");
  }
});
```

Declare it with `taskQueueTrigger`, and register it for `onInstall`:

```yaml
resources:
  - name: makeuppercase
    ...
  - name: backfilldata
    type: firebaseextensions.v1beta.function
    description: >-
      Backfill existing messages with uppercase versions
    properties:
      runtime: "nodejs18"
      taskQueueTrigger: {}
```

```yaml
lifecycleEvents:
  onInstall:
    function: backfilldata
    processingMessage: Uppercasing existing messages
```

The extension works without backfilling, so make it optional. Append this item to the `params` list from step 6.

Adapted (not in the official docs): the option values are quoted.

```yaml
- param: DO_BACKFILL
  label: Backfill existing messages
  description: >-
    Generate uppercase versions of existing messages?
  type: select
  required: true
  options:
    - label: Yes
      value: "true"
    - label: No
      value: "false"
```

Add at the beginning of the backfill function.

Adapted (not in the official docs): the string value is compared.

```javascript
if (process.env.DO_BACKFILL !== "true") {
  return getExtensions()
    .runtime()
    .setProcessingState("PROCESSING_COMPLETE", "Backfill skipped.");
}
```

### 9. Deploy into a real project

The emulator skips installation, so test `onInstall` in a real project:

1. In the [Firebase console](https://console.firebase.google.com/), add a new project.
2. [Upgrade it](https://firebase.google.com/docs/projects/billing/firebase-pricing-plans#upgrade-spark-to-blaze) to the pay-as-you-go **Blaze** plan. Cloud Functions requires a billing account, so installing an extension does too.
3. [Enable Realtime Database](https://console.firebase.google.com/project/_/database).
4. Download the [seed data](https://raw.githubusercontent.com/firebase/extensions/next/samples/rtdb-uppercase-messages/rtdb-seed-data.json) and import it on the Realtime Database page with **(more) > Import JSON**.
5. Set the rules below. The official tutorial indexes `messages` on `upper` for its `orderByChild` query; the adapted handler in step 8 orders by key and does not need the index. These rules replace the database's rules and deny all client reads and writes, so apply them only to this new test project.

```json
{
  "rules": {
    ".read": false,
    ".write": false,
    "messages": {
      ".indexOn": "upper"
    }
  }
}
```

Create a project directory and initialize it, selecting the project you just created: `mkdir ~/extensions-live-test && cd ~/extensions-live-test`, then `firebase init database`.

Install from local source (answer "yes" to backfilling). This saves the configuration in `extensions/` and the source location in `firebase.json` (the extensions manifest):

```bash
firebase ext:install /path/to/rtdb-uppercase-messages
```

Deploying installs the extension into the live project and starts the backfill, which rewrites data. Confirm that the active project is the test project first:

```bash
firebase deploy --only extensions
```

After a few minutes the messages are upper case; add new ones to check the trigger.

### 10. Write documentation

The CLI created stubs; update them. `extension.yaml` already documents each resource and parameter for the console, Extensions Hub, and CLI. At a minimum, also write:

- `PREINSTALL.md` (shown in Extensions Hub and by `firebase ext:info`): what the extension does, prerequisites (here: set up Realtime Database, and the expected `messages` layout), and billing (Blaze plan; charges beyond the no-cost tier of Realtime Database and Cloud Functions; Eventarc fees if events are enabled).
- `POSTINSTALL.md` (shown in the console after installation; `${param:...}` references are replaced): how to try it (for this extension, `${param:MESSAGE_PATH}`) and how to monitor it.
- `CHANGELOG.md`: here one entry for version 0.0.1, the initial release.

The full sample texts are on the [official tutorial page](https://firebase.google.com/docs/extensions/publishers/get-started). A README and longer documentation are optional for this tutorial. See [user documentation](./publishers-user-documentation.md).

### 11. Publish to the Extensions Hub

The tutorial says not to publish this example. For a real extension:

1. [Register as a publisher](./publishers-register.md) to get a publisher ID.
2. Host the source in a publicly verifiable location, currently a public GitHub repository.
3. Upload it with `firebase ext:dev:upload`.
4. In the publisher dashboard, click **Publish to Extensions Hub**. Review can take a few days; if rejected, fix the reported issues and resubmit.

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/get-started (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- The `package.json` fence is an excerpt (`...`), and `extension.yaml` and code snippets are fragments to merge into the files.
- Adapted: the official step 4 code listens on `.../uppercase` and its comments name that path, while the declaration in `extension.yaml` watches `.../original` (which wins in a deployed extension) and the code writes a child named `upper`. The path and comments here match the declaration and the code. Step 6 replaces the path with `process.env.MESSAGE_PATH`.
- The role declaration matters because installing creates a per-instance service account with exactly the declared roles.
- Hooks can also be synchronous (they block the extension, for example for user preprocessing). If the user enables no events, no channel is provisioned.
- Adapted: `publish()` returns a promise, which the official step 7 fragment does not wait for. It is awaited here (`makeuppercase` is `async`), so that the function does not end before the event is sent.
- Make non-critical lifecycle handlers user-configurable, and report status with the [extension runtime API](./publishers-lifecycle-events.md).
- Adapted: step 4 calls `initializeApp()` without an import and step 7 declares `app` a second time, which fails in one file. The step 6 fragment omits the `params:` key.
- Adapted: the official backfill always reads the first 20 records ordered by `upper` and stops when a batch has nothing to update. Records without `upper` sort first, so 20 or more records that also have no `original` fill every batch, and the backfill reports completion while other records are still unprocessed.
- Adapted: the parameters page defines option `value` as a string and says to quote it to prevent type conversions. Environment variables are strings, so `!process.env.DO_BACKFILL` does not exit for `"false"`; `firebase-functions` 7.4.1 reads Boolean parameters as `process.env[name] === "true"`.
- Corrected: the official tutorial says to install Node.js 16 or newer, and its examples keep `runtime: "nodejs18"`. Both are old: `firebase-tools` 16.0.1 lists Node.js 16 as `decommissioned` (2025-01-30) and Node.js 18, used as `runtime: "nodejs18"`, as `deprecated` with a decommission date of 2025-10-30. It lists Node.js 22 and 24 as `GA`, so use `nodejs22` or `nodejs24`.

## Related

- [Build an extension](./publishers.md)
- [Parameters](./publishers-parameters.md)
- [User hooks](./publishers-user-hooks.md)
- [Publish an extension](./publishers-upload-and-publish.md)
