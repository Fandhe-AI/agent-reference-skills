---
source: https://firebase.google.com/docs/functions/local-shell
---

# Run functions in the Cloud Functions shell

`firebase functions:shell` is an interactive shell that invokes emulated functions of every trigger type with test data.

## Signature / Usage

### Set up admin credentials (optional)

If you want your functions tests to interact with Google APIs or other Firebase
APIs via the [Firebase Admin SDK](https://firebase.google.com/docs/admin/setup), you may need to set up
admin credentials.

- Cloud Firestore and Realtime Database triggers already have sufficient credentials and do not require additional setup.
- All other APIs, including Firebase APIs such as Authentication and FCM or Google APIs such as Cloud Translation, require these steps, both for the shell and for `firebase emulators:start`.

1. Open the [Service Accounts pane](https://console.cloud.google.com/iam-admin/serviceaccounts) of the Google Cloud console.
2. Make sure that **App Engine default service account** is selected, and use the options menu to select **Create key**.
3. Select **JSON** for the key type, and click **Create**.
4. Set your Google default credentials to point to the downloaded key (Unix, then Windows):

```
export GOOGLE_APPLICATION_CREDENTIALS="path/to/key.json"
firebase functions:shell
```

```
set GOOGLE_APPLICATION_CREDENTIALS=path\to\key.json
firebase functions:shell
```

After these steps, emulated functions can access Firebase and Google APIs with the Admin SDK; for example, an Authentication trigger could call `getAuth().getUserByEmail(email)` (from `firebase-admin/auth`).

### Serve functions using a Cloud Functions shell

The basic usage format is:

```
myFunctionName(data, options)
```

The `data` parameter is required for Realtime Database, Cloud Firestore, and Pub/Sub triggers, and optional for all other function types. The optional `options` parameter is valid only for Realtime Database and Cloud Firestore functions. You can also load test data from a local file:

```
var data = require('./path/to/testData.json');
myFunction(data);
```

### Install and run the shell

`firebase-tools` must be at least version 3.11.0 and `firebase-functions` at least 0.6.2. To update both, run the following in the `functions/` directory:

```
npm install --save firebase-functions@latest
npm install -g firebase-tools
```

Finally, run the shell:

```
firebase functions:shell
```

### Invoke HTTPS functions

Usage is the same as the [`request`](https://www.npmjs.com/package/request) npm module, with `request` replaced by the name of the function:

```
# invoke
myHttpsFunction()
myHttpsFunction.get()
myHttpsFunction.post()

# invoke at sub-path
myHttpsFunction('/path')
myHttpsFunction.get('/path')
myHttpsFunction.post('/path')

# send POST request with form data
myHttpsFunction.post('/path').form( {foo: 'bar' })
```

### Invoke HTTPS callable functions

```
# invoke
myCallableFunction('test data')
myCallableFunction({'foo': 'bar'})
```

Optionally, you may pass a `Firebase-Instance-ID-token` string as the second parameter:

```
# invoke with FCM registration token
myCallableFunction('test data', {instanceIdToken: 'sample token'})
```

Emulation of `context.auth` is currently unavailable.

### Invoke Realtime Database functions

Provide new data for `onCreate`, old data for `onDelete`, and both for `onUpdate` or `onWrite`:

```
# invoke onCreate function
myDatabaseFunction('new_data')

# invoke onDelete function
myDatabaseFunction('old_data')

# invoke onUpdate or onWrite function
myDatabaseFunction({before: 'old_data', after: 'new_data' })
```

Use the `params` option to mock wildcards in a path:

```
# mock wildcards in path, for example: if the path was input/{group}/{id}
myDatabaseFunction('data', {params: {group: 'a', id: 123}})
```

By default the shell runs Realtime Database functions with admin (service account) privileges. Use the `authType` or `auth` option to run as an end user or an unauthenticated user:

Adapted (not in the official docs): the unauthenticated case uses `authType: 'UNAUTHENTICATED'` instead of `authMode: 'USER'`.
```
# to mock unauthenticated user
myDatabaseFunction('data', {authType: 'UNAUTHENTICATED'})
# to mock end user
myDatabaseFunction('data', {auth: {uid: 'abcd'}})
```

### Invoke Firestore functions

Firestore data has to be key-value pairs; see [Supported data types](https://firebase.google.com/docs/firestore/manage-data/data-types).

```
# invoke onCreate function
myFirestoreFunction({foo: 'new'})

# invoke onDelete function
myFirestoreFunction({foo: 'old'})

# invoke onUpdate or onWrite function
myFirestoreFunction({before: {foo: 'old'}, after: {foo: 'new'} })
```

In addition to the `before/after` fields of the `data` object,
you can use the `params` fields on the `options` object to mock
wildcards in a document name:

```
# mock wildcards in document name, for example: if the name was input/{group}/{id}
myFirestoreFunction({foo: 'new'}, {params: {group: 'a', id: 123}})
```

The shell always runs Firestore functions with administrative privileges.

### Invoke Pub/Sub functions

Insert your message payload in a `Buffer` and optionally add data attributes:

Adapted (not in the official docs): the deprecated `new Buffer()` is replaced with `Buffer.from()`.
```
// invokes a function with the JSON message { hello: 'world' } and attributes { foo: 'bar' }
myPubsubFunction({data: Buffer.from('{"hello":"world"}'), attributes: {foo: 'bar'}})
```

### Invoke Storage and Auth functions

Invoke the local function with the test data that you'd like to see inside the function, following the corresponding data formats ([`ObjectMetadata`](https://firebase.google.com/docs/reference/functions/firebase-functions.storage.objectmetadata) for Cloud Storage, [`UserRecord`](https://firebase.google.com/docs/reference/functions/firebase-functions.auth#authuserrecord) for Authentication). Specify only the fields that your code depends on, or none.

## Notes

- A service account key is a long-lived secret. Keep it outside the repository, never commit or deploy it, delete it when you are done, and prefer a test project. The App Engine default service account can have broad roles.
- Corrected: the official text shows `{authMode: 'USER'}` for an unauthenticated user. The shell in `firebase-tools` 16.0.1 reads `authType`, with the values `ADMIN`, `USER`, and `UNAUTHENTICATED`.
- Omitted: the official step that writes legacy runtime configuration to `.runtimeconfig.json` with `functions:config:get` (see [Configure your environment](./config-env.md) for the replacement), and the Analytics invocation example, which uses an undefined variable `userDim`.
- Adapted: the official text calls `admin.auth().getUserByEmail(email)`; the modular Admin SDK uses `getAuth()`.
- Source: https://firebase.google.com/docs/functions/local-shell (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Run functions locally](./local-emulator.md)
- [Unit testing of Cloud Functions](./unit-testing.md)
- [Configure your environment](./config-env.md)
