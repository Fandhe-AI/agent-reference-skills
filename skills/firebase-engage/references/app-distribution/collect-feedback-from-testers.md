---
source: https://firebase.google.com/docs/app-distribution/collect-feedback-from-testers
---

# Tester feedback and in-app update alerts

Let testers send feedback from the app and see new builds in the app with the optional App Distribution SDKs, and process feedback with Cloud Functions.

## Signature / Usage

Test the Android integration locally. In dev mode, feedback is not submitted:

```bash
adb shell setprop debug.firebase.appdistro.devmode true
```

After the test:

```bash
adb shell setprop debug.firebase.appdistro.devmode false
```

Process new feedback with a function (Blaze plan).

Adapted (not in the official docs): shortened from the feedback-to-Jira sample; the handler logs identifiers instead of creating an issue. Snippet taken from https://github.com/firebase/functions-samples/blob/main/Node/app-distribution-feedback-to-jira/functions/index.js

```javascript
import {onInAppFeedbackPublished} from "firebase-functions/alerts/appDistribution";
import * as logger from "firebase-functions/logger";

export const logfeedback = onInAppFeedbackPublished((event) => {
  const {feedbackReport, feedbackConsoleUri, appVersion, screenshotUri} =
    event.data.payload;
  logger.info("New in-app feedback", {
    appId: event.appId,
    feedbackReport,
    feedbackConsoleUri,
    appVersion,
    hasScreenshot: Boolean(screenshotUri),
  });
});
```

## Options / Props

| SDK feature | Android | Apple |
| --- | --- | --- |
| Alert for a new build | `updateIfNewReleaseAvailable()` | `checkForUpdate()` |
| Feedback with screenshot | `showFeedbackNotification()` or `startFeedback()` | Not described |
| Sign-in without an update check | `signInTester()`, `isTesterSignedIn` | `signInTester()`, `isTesterSignedIn` |

| `InAppFeedbackPayload` field | Content |
| --- | --- |
| `feedbackReport` | Resource name of the report |
| `feedbackConsoleUri` | Link to the Firebase console |
| `testerEmail`, `testerName` | Tester; the name is optional |
| `appVersion` | Version name and code, or the two bundle versions on iOS |
| `text` | Text entered by the tester |
| `screenshotUri` | Optional download link that expires fast |

## Notes

- Enable the Firebase App Testers API (`firebaseapptesters.googleapis.com`) in the Google Cloud console first. If the API key of the app is restricted, allow this API for the key.
- The SDKs are beta. Their Swift, Objective-C, Kotlin, and Java examples are not copied; see [in-app alerts](https://firebase.google.com/docs/app-distribution/set-up-alerts) and [feedback](https://firebase.google.com/docs/app-distribution/collect-feedback-from-testers).
- Google Play: include only `firebase-appdistribution-api` in the release variant. The full `firebase-appdistribution` library contains self-update code, which can get the app removed from Google Play even if the code never runs.
- `showFeedbackNotification()` needs the `POST_NOTIFICATIONS` runtime permission on Android 13 and higher.
- Enabling alerts or feedback is one sign-in per device. It lasts until the app is uninstalled or `signOutTester()` is called.
- In-app alerts cannot be tested on an iOS simulator; use a device that can install App Distribution builds.
- By default, every project member with `firebase.projects.update` (included in Owner, Editor, and Firebase Admin) gets an email for each new feedback; members can opt out one by one. Delete reports in the **Tester feedback** tab of a release.
- Feedback contains the tester's email address and free text. Send it to another service only if the testers were told so. The complete [Jira sample](https://github.com/firebase/functions-samples/tree/main/Node/app-distribution-feedback-to-jira) forwards both.
- Download the screenshot in the function itself; do not store `screenshotUri`.
- Field names come from the `firebase-functions` 7.4.1 type definitions. The function was checked against them but not run.
- Source: https://firebase.google.com/docs/app-distribution/collect-feedback-from-testers (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/app-distribution/set-up-alerts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Troubleshooting](./troubleshooting.md)
- [Overview](./overview.md)
