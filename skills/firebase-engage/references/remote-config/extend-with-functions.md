---
source: https://firebase.google.com/docs/remote-config/extend-with-functions
---

# Extend Remote Config with Cloud Functions

Run a background function when a template version is published or rolled back, for example to log the difference between two versions.

## Signature / Usage

Adapted (not in the official docs): the templates are read with `GET` and the `versionNumber` query parameter, HTTP errors are reported, the first version is skipped, and unused imports are removed.

```javascript
// The Cloud Functions for Firebase SDK to set up triggers and logging.
const {onConfigUpdated} = require("firebase-functions/remoteConfig");
const logger = require("firebase-functions/logger");
// The Firebase Admin SDK to obtain access tokens.
const {initializeApp, applicationDefault} = require("firebase-admin/app");
initializeApp();
const jsonDiff = require("json-diff");

async function getTemplate(versionNumber, accessToken) {
  const remoteConfigApi = new URL(
    `https://firebaseremoteconfig.googleapis.com/v1/projects/${process.env.GCLOUD_PROJECT}/remoteConfig`,
  );
  remoteConfigApi.searchParams.set("versionNumber", String(versionNumber));
  const response = await fetch(remoteConfigApi, {
    headers: {Authorization: "Bearer " + accessToken},
  });
  if (!response.ok) {
    throw new Error(`Failed to get template ${versionNumber}: HTTP ${response.status}`);
  }
  return response.json();
}

exports.showconfigdiff = onConfigUpdated(async (event) => {
  // Get the version number from the event object
  const currentVersion = Number(event.data.versionNumber);
  const prevVersion = currentVersion - 1;
  if (prevVersion < 1) {
    logger.log("No previous template version to compare with.");
    return;
  }

  // Obtain the access token from the Admin SDK
  const accessTokenObj = await applicationDefault().getAccessToken();
  const accessToken = accessTokenObj.access_token;

  // Get the templates
  const [currentTemplate, previousTemplate] = await Promise.all([
    getTemplate(currentVersion, accessToken),
    getTemplate(prevVersion, accessToken),
  ]);

  // Figure out the differences of the templates and log them
  const diff = jsonDiff.diffString(previousTemplate, currentTemplate);
  logger.log(diff);
});
```

## Options / Props

| `event.data` field | Description |
| --- | --- |
| `versionNumber` | Version of the published template |
| `updateTime` | Time of publishing |
| `updateUser` | `name`, `email`, `imageUrl` of the account |
| `description` | Description given by the user |
| `updateOrigin` | `CONSOLE`, `REST_API`, `ADMIN_SDK_NODE`, or `REMOTE_CONFIG_UPDATE_ORIGIN_UNSPECIFIED` |
| `updateType` | `INCREMENTAL_UPDATE`, `FORCED_UPDATE`, `ROLLBACK`, or `REMOTE_CONFIG_UPDATE_TYPE_UNSPECIFIED` |
| `rollbackSource` | Version that was rolled back to; only for rollbacks |

## Notes

- The function's service account needs permission to read templates, such as the Remote Config Viewer role.
- The page names the App Engine default service account (`PROJECT_ID@appspot.gserviceaccount.com`). `onConfigUpdated` from `firebase-functions/remoteConfig` is a 2nd gen function, which runs as the Compute Engine default service account unless you configure another one, so grant the role to the account the function really uses.
- Install the [`json-diff`](https://www.npmjs.com/package/json-diff) package in the `functions` directory.
- Official example correction: the page sends `POST` requests with a form body to `/remoteConfig`. The REST definition (revision 20261215) offers only `GET` (with `versionNumber`) and `PUT` on that path, so those requests cannot return a template. The page also names the `request-promise` module, which the code does not use.
- The previous version may have been deleted (300-version and 90-day limits). `getTemplate()` then throws and the error appears in the function log.
- The event field list comes from the `firebase-functions` 7.4.1 type definitions.
- Do not publish a template from this function without a stop condition, because every publish triggers it again.
- Source: https://firebase.google.com/docs/remote-config/extend-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Modify templates programmatically](./automate-rc.md)
- [Templates and versioning](./templates.md)
- [Use cases](./use-cases.md)
