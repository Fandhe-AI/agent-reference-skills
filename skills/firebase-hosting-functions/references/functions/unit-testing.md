---
source: https://firebase.google.com/docs/functions/unit-testing
---

# Unit testing of Cloud Functions

Unit test functions with `firebase-functions-test` and Jest, in online mode (real test project) or offline mode (stubs).

## Signature / Usage
### Setup
```bash
npm install --save-dev firebase-functions-test
npm install --save-dev jest
```
```json
"scripts": {
  "test": "jest"
}
```
### Initialize the SDK
Online mode (recommended):

Adapted (not in the official docs): the backquotes inside the `storageBucket` string are removed.
```javascript
// At the top of test/index.test.js
// Make sure to use values from your actual Firebase configuration
const test = require('firebase-functions-test')({
  databaseURL: 'https://PROJECT_ID.firebaseio.com',
  storageBucket: 'PROJECT_ID.firebasestorage.app',
  projectId: 'PROJECT_ID',
}, 'path/to/serviceAccountKey.json');
```
Offline mode:
```javascript
// At the top of test/index.test.js
const test = require('firebase-functions-test')();
```
### Import your functions
To import your functions, use `require` to import your main functions file as a module. **Be sure to only do this after initializing `firebase-functions-test`, and mocking config values.**
```javascript
// after firebase-functions-test has been initialized
const myFunctions = require('../index.js'); // relative path to functions code
```
If you initialized `firebase-functions-test` in [offline mode](https://firebase.google.com/docs/reference/functions/test/test), and you have `admin.initializeApp()` in your functions code, then you need to stub it before importing your functions. In your test file, require `firebase-admin` as `admin`, then replace `initializeApp()` with a Jest mock:
```
// If initializeApp() is called in index.js, we mock it out before requiring index.js
adminInitStub = jest
  .spyOn(admin, "initializeApp")
  .mockImplementation(() => {});
// Now we can require index.js and save the exports inside a namespace called myFunctions.
myFunctions = require("../index");
```
### Wrap and invoke background functions
This section, "Construct test data", and "`wrapped` parameters" show the 1st gen call style. For 2nd gen functions, see Notes.
```javascript
// "Wrap" the makeUpperCase function from index.js
const myFunctions = require('../index.js');
const wrapped = test.wrap(myFunctions.makeUppercase);
```
```javascript
const data = ... // See next section for constructing test data

// Invoke the wrapped function without specifying the event context.
wrapped(data);

// Invoke the function, and specify params
wrapped(data, {
  params: {
    pushId: '234234'
  }
});
```
The second argument can also set `eventId`, `timestamp`, and `params`, and, for Realtime Database functions only, `auth` and `authType`.
### Construct test data
`firebase-functions-test` has a number of functions for constructing data needed to test your functions. For example, use `test.firestore.makeDocumentSnapshot` to create a Firestore `DocumentSnapshot`. The first argument is the data, and the second argument is the full reference path, and there is an [optional third argument](https://firebase.google.com/docs/reference/functions/test/test.firestore.DocumentSnapshotOptions) for other properties of the snapshot you can specify.
```javascript
// Make snapshot
const snap = test.firestore.makeDocumentSnapshot({foo: 'bar'}, 'document/path');
// Call wrapped function with the snapshot
const wrapped = test.wrap(myFunctions.myFirestoreDeleteFunction);
wrapped(snap);
```
If you are testing an `onUpdate` or `onWrite` function, you'll need to create two snapshots: one for the before state and one for the after state. Then, you can use the `makeChange` method to create a `Change` object with these snapshots.
```javascript
// Make snapshot for state of database beforehand
const beforeSnap = test.firestore.makeDocumentSnapshot({foo: 'bar'}, 'document/path');
// Make snapshot for state of database after the change
const afterSnap = test.firestore.makeDocumentSnapshot({foo: 'faz'}, 'document/path');
const change = test.makeChange(beforeSnap, afterSnap);
// Call wrapped function with the Change object
const wrapped = test.wrap(myFunctions.myFirestoreUpdateFunction);
wrapped(change);
```
`firebase-functions-test` can also generate example data. For Cloud Firestore and Realtime Database, construct custom or example data only in online mode; in offline mode use stubbed objects:
```javascript
// For Firestore onCreate or onDelete functions
const snap = test.firestore.exampleDocumentSnapshot();
// For Firestore onUpdate or onWrite functions
const change = test.firestore.exampleDocumentSnapshotChange();
```
### Offline mode with stubs
```
// Listens for new messages added to /messages/:pushId/original and creates an
// uppercase version of the message to /messages/:pushId/uppercase
exports.makeUppercase = functions.database
  .ref("/messages/{pushId}/original")
  .onCreate((snapshot, context) => {
    // Grab the current value of what was written to the Realtime Database.
    const original = snapshot.val();
    functions.logger.log("Uppercasing", context.params.pushId, original);
    const uppercase = original.toUpperCase();
    // You must return a Promise when performing asynchronous tasks inside a Functions such as
    // writing to the Firebase Realtime Database.
    // Setting an "uppercase" sibling in the Realtime Database returns a Promise.
    return snapshot.ref.parent.child("uppercase").set(uppercase);
  });
```
#### Offline assertions
```
const childParam = "uppercase";
const setParam = "INPUT";
// Spies/mocks are objects that fake and/or record function calls.
// These are excellent for verifying that functions have been called and to validate the
// parameters passed to those functions.
const setStub = jest
  .fn()
  .mockImplementation((val) => (val === setParam ? true : undefined));
const childStub = jest
  .fn()
  .mockImplementation((path) =>
    path === childParam ? {set: setStub} : undefined,
  );
// The following lines create a fake snapshot, 'snap', which returns 'input' when snap.val() is called,
// and returns true when snap.ref.parent.child('uppercase').set('INPUT') is called.
const snap = {
  val: () => "input",
  ref: {
    parent: {
      child: childStub,
    },
  },
};
// Wrap the makeUppercase function.
const wrapped = test.wrap(myFunctions.makeUppercase);
// Since we've mocked snap.ref.parent.child(childParam).set(setParam) to return true if it was
// called with the parameters we expect, we assert that it indeed returned true.
return wrapped(snap).then((makeUppercaseResult) => {
  expect(makeUppercaseResult).toBe(true);
});
```
In online mode, assert by reading the written data back with the `firebase-admin` SDK.
### HTTP functions
To test HTTP onCall functions, use the same approach as [testing background functions](#wrap-and-invoke-background-functions).

For `onRequest` functions, call the exported function with fake request and response objects. `addMessage` also writes to the Realtime Database, so stub `getDatabase()` from `firebase-admin/database` as well.
```
// A fake request object, with req.query.text set to 'input'
const req = {query: {text: "input"}};
// A fake response object, with a stubbed redirect function which asserts that it is called
// with parameters 303, 'new_ref'.
const res = {
  redirect: (code, url) => {
    expect(code).toBe(303);
    expect(url).toBe("new_ref");
    done();
  },
};

// Invoke addMessage with our fake request and response objects. This will cause the
// assertions in the response object to be evaluated.
myFunctions.addMessage(req, res);
```
### Cleanup
```javascript
test.cleanup();
```
### Test SDK modes
1. **Online mode (recommended):** Write tests that interact with a Firebase project dedicated to testing so that database writes, user creates, etc. would actually happen, and your test code can inspect the results. This also means that other Google SDKs used in your functions will work as well.
2. **Offline mode:** Write siloed and offline unit tests with no side effects. This means that any method calls that interact with a Firebase product (e.g. writing to the database or creating a user) need to be stubbed. Using offline mode is generally not recommended if you have Cloud Firestore or Realtime Database functions, since it greatly increases the complexity of your test code.
### Online mode inputs
To get your Firebase configuration values, open the Firebase console **Settings** > **General** page, and create a key file for a service account under **Service accounts**.

> [!WARNING]
> **Warning:** Use extra caution when handling service account credentials in your code. Do not commit them to a public repository, deploy them in a client app, or expose them in any way that could compromise the security of your Firebase project.

## Options / Props
### `wrapped` parameters (1st gen)
| Name | Required | Description |
|---|---|---|
| `data` | Yes | the data to send to `makeUppercase`. This directly corresponds to the first parameter sent to the function handler that you wrote. `firebase-functions-test` provides methods for constructing custom data or example data. |
| `eventContextOptions` | No | fields of the event context that you'd like to specify. The event context is the second parameter sent to the function handler that you wrote. If you do not include an `eventContextOptions` parameter when calling `wrapped`, an event context is still generated with sensible fields. You can override some of the generated fields by specifying them here. Note that you only have to include the fields that you'd like to override. Any fields that you did not override are generated. |

## Notes
- `firebase-functions-test` 4.0.0 throws from `mockConfig()` with `firebase-functions` 7 or later because `functions.config()` was removed. The mocking section of the official page is omitted; use params (see [Configure your environment](./config-env.md)).
- The HTTP sample calls `done()`, which assumes Jest's callback-style test (`test("...", (done) => { ... })`).
- The `onCreate` and `onWrite` examples use the 1st gen API (`firebase-functions/v1`), and `wrapped(data, { params })` and `wrapped(snap)` are 1st gen calls. `firebase-functions-test` 4.0.0 routes 2nd gen functions to `wrapV2`: a wrapped event handler takes one partial CloudEvent (such as `{ data, params }`) that is merged into a generated event, and a wrapped callable takes a partial request object.
- Corrected: the official page stubs `admin.database()`; the `firebase-admin` 14.7.0 root entry point has no `database` export, so use `getDatabase()` from `firebase-admin/database`.
- The offline-mode stub replaces `initializeApp` on the `firebase-admin` root module only. In `firebase-admin` 14.7.0, `firebase-admin/app` exports its own `initializeApp` binding, so the stub does not affect functions code that calls `require("firebase-admin/app").initializeApp`. Mock the `firebase-admin/app` module instead (for example with `jest.mock()`).
- Never commit the service account key used in online mode.
- Adapted: the backquotes inside the `storageBucket` string are removed.
- Source: https://firebase.google.com/docs/functions/unit-testing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Run functions locally](./local-emulator.md)
- [Cloud Firestore triggers](./firestore-events.md)
- [Realtime Database triggers](./database-events.md)
