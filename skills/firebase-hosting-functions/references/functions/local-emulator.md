---
source: https://firebase.google.com/docs/functions/local-emulator
---

# Run functions locally

Run and test functions with the Cloud Functions emulator in the Firebase Local Emulator Suite.

## Signature / Usage
### Install and start
```
npm install -g firebase-tools
```
```
firebase emulators:start
```
The `emulators:start` command will start emulators for Cloud Functions, Cloud Firestore, Realtime Database, and Firebase Hosting based on the products you have initialized in your local project using `firebase init`. If you want to start a particular emulator, use the `--only` flag:
```
firebase emulators:start --only functions
```
If you want to run a test suite or testing script after the emulators have started, use the `emulators:exec` command:
```
firebase emulators:exec "./my-test.sh"
```
### Connect a web app to callable functions
```javascript
import { getApp } from "firebase/app";
import { getFunctions, connectFunctionsEmulator } from "firebase/functions";

const functions = getFunctions(getApp());
connectFunctionsEmulator(functions, "127.0.0.1", 5001);
```
### HTTPS function URL
Each HTTPS function in your code will be served from the local emulator using the following URL format:

`http://$HOST:$PORT/$PROJECT/$REGION/$NAME`

For example a simple `helloWorld` function with the default host port and region would be served at:

Adapted (not in the official docs): the scheme is changed from `https` to `http` to match the URL format above.

`http://localhost:5001/$PROJECT/us-central1/helloWorld`
### Admin credentials (optional)
- Cloud Firestore and Realtime Database triggers already have sufficient credentials, and do **not** require additional setup.
- All other APIs, including Firebase APIs such as Authentication and FCM or Google APIs such as Cloud Translation or Cloud Speech, require the setup steps described in this section. This applies whether you're using the Cloud Functions shell or `firebase emulators:start`.
```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/key.json"
firebase emulators:start
```
```bat
set GOOGLE_APPLICATION_CREDENTIALS=path\to\key.json
firebase emulators:start
```
After completing these steps, your functions tests can access Firebase and Google APIs using the [Admin SDK](https://firebase.google.com/docs/admin/setup). For example, when testing an Authentication trigger, the emulated function could call `getAuth().getUserByEmail(email)` (`getAuth` from `firebase-admin/auth`).
### Supported triggers
- HTTPS functions
- Callable functions
- Task queue functions
- Background functions triggered from Firebase Authentication, Realtime Database, Cloud Firestore, Cloud Storage, supported Firebase alerts, and Cloud Pub/Sub.
### Task queue functions
The emulator automatically sets up emulated task queues based on trigger definitions, and the Admin SDK reroutes enqueued requests to the emulator if it detects that it is running via the `CLOUD_TASKS_EMULATOR_HOST` environment variable.

Note that the dispatch system used in production is more complex than the one implemented in the emulator, so you should not expect emulated behavior to precisely mirror production environments. The parameters within the emulator provide upper bounds to the rate at which tasks get dispatched and retried.
### Background and custom events
- Realtime Database emulator
- Cloud Firestore emulator
- Authentication emulator
- Pub/Sub emulator
- Firebase alerts emulator

To trigger background events, modify back-end resources using the Emulator Suite UI, or by connecting your app or test code to the emulators using the SDK for your platform.

To test custom event handlers for extensions that emit events, you must install the Cloud Functions and Eventarc emulators.

The Cloud Functions runtime sets the `CLOUD_EVENTARC_EMULATOR_HOST` environment variable (by default to `http://127.0.0.1:9299`) in the current process if the Eventarc emulator is running. The Firebase Admin SDKs automatically connect to the Eventarc emulator when this variable is set. You can modify the default port as discussed under [Configure Local Emulator Suite](../emulator-suite/install_and_configure.md).

When environment variables are properly configured, the Firebase Admin SDK automatically sends events to the Eventarc emulator. In turn, the Eventarc emulator makes a call back to the Cloud Functions emulator to trigger any registered handlers.
### Cross-emulator behavior
If you have functions that use the Firebase Admin SDK to write to Cloud Firestore, these writes will be sent to the Cloud Firestore emulator if it is running. If further functions are triggered by those writes, they will be run in the Cloud Functions emulator.

If you have functions that use the Firebase Admin SDK (version 9.7.0 or greater) to write to Cloud Storage, these writes will be sent to the Cloud Storage emulator if it is running. If further functions are triggered by those writes, they will be run in the Cloud Functions emulator.

If you have functions that use the Firebase Admin SDK (version 9.3.0 or greater) to write to Firebase Authentication, these writes will be sent to the Auth emulator if it is running. If further functions are triggered by those writes, they will be run in the Cloud Functions emulator.

If you're using Cloud Functions to [generate dynamic content for Firebase Hosting](https://firebase.google.com/docs/hosting/functions), `firebase emulators:start` uses your local HTTP functions as proxies for hosting.

In any project that includes at least one supported Firebase alert trigger, the emulator UI includes a **FireAlerts** tab. To emulate an alert trigger:

1. Open the **FireAlerts** tab. This tab displays a dropdown populated with the alert types that have triggers associated with them (for example, if you have an onNewFatalIssuePublished trigger, then crashlytics.newFatalIssue is displayed).
2. Select an alert type. The form auto populates with default values, which can be edited. You can edit the fields of the event (other information from the alert event is either inferred, mock values, or randomly generated).
3. Select **Send Alert** to send a synthetic alert to the functions emulator, with logging available in **Alerts** in the Firebase console (as well as in logs).
### Logs and region
After startup, the emulator streams logs from your functions to the terminal window where it runs. It displays all output from `console.log()`, `console.info()`, `console.error()`, and `console.warn()` statements inside your functions.

Note that emulator output simulates deployment of functions by default in a specific region (`us-central1`) that may not match the actual production deployment default region. See [Cloud Functions locations](https://firebase.google.com/docs/functions/locations) for more information about regions.

## Options / Props
### Requirements
| Package | Version |
|---|---|
| `firebase-admin` | `8.0.0` or higher |
| `firebase-functions` | `3.0.0` or higher |

## Notes
- Admin credentials come from a service account key. Do not commit the key file, and prefer least privilege over the App Engine default service account.
- Corrected: the official page calls `admin.auth()`; the `firebase-admin` 14.7.0 root entry point has no `auth` export, so use `getAuth()` from `firebase-admin/auth`.
- Corrected: the official page names the Eventarc variable `EVENTARC_EMULATOR`; `firebase-tools` 16.0.1 sets, and `firebase-admin` 14.7.0 reads, `CLOUD_EVENTARC_EMULATOR_HOST`.
- Omitted: the `.runtimeconfig.json` steps, which apply to `functions.config()` (removed in `firebase-functions` 7.0.0), and the namespaced web API.
- Emulated triggers default to `us-central1`, which may differ from your production region.
- Adapted: the `helloWorld` emulator URL uses `http` instead of `https`.
- Source: https://firebase.google.com/docs/functions/local-emulator (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Unit testing of Cloud Functions](./unit-testing.md)
- [Enqueue functions with Cloud Tasks](./task-functions.md)
- [Call functions from your app](./callable.md)
