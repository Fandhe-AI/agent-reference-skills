---
source: https://firebase.google.com/docs/functions/rc-events
---

# Remote Config triggers

Run a function when a new Remote Config version is published or the template is rolled back, for example to log a diff of two template versions.

## Signature / Usage

### Trigger a Remote Config function

Import the required modules:

Adapted (not in the official docs): imports that the sample does not use are removed.
```javascript
// The Cloud Functions for Firebase SDK to set up triggers and logging.
const {onConfigUpdated} = require("firebase-functions/remoteConfig");
const logger = require("firebase-functions/logger");
// The Firebase Admin SDK to obtain access tokens.
const {initializeApp, applicationDefault} = require("firebase-admin/app");
initializeApp();
const jsonDiff = require("json-diff");
```

The event object contains metadata about the template update, such as the new version number and time of the update, and the user who made it. The following function logs a diff of each updated version and the version it replaced:

Adapted (not in the official docs): the templates are read with `GET` and the `versionNumber` query parameter, HTTP errors are checked, and the first version is skipped.
```javascript
exports.showconfigdiff = onConfigUpdated(async (event) => {
  try {
    // Get the version number from the event object
    const currentVersion = Number(event.data.versionNumber);
    const prevVersion = currentVersion - 1;
    if (!(prevVersion >= 1)) {
      logger.log("No previous version to compare with.");
      return;
    }

    // Obtain the access token from the Admin SDK
    const accessTokenObj = await applicationDefault().getAccessToken();
    const accessToken = accessTokenObj.access_token;

    const getTemplate = async (version) => {
      const url = new URL(
        `https://firebaseremoteconfig.googleapis.com/v1/projects/${process.env.GCLOUD_PROJECT}/remoteConfig`,
      );
      url.searchParams.set("versionNumber", String(version));
      const response = await fetch(url, {
        headers: {Authorization: "Bearer " + accessToken},
      });
      if (!response.ok) {
        throw new Error(`Remote Config request failed: ${response.status}`);
      }
      return response.json();
    };

    // Get the templates
    const [currentTemplate, previousTemplate] = await Promise.all(
      [getTemplate(currentVersion), getTemplate(prevVersion)],
    );
    // Log the difference
    logger.log(jsonDiff.diffString(previousTemplate, currentTemplate));
  } catch (error) {
    logger.error(error);
  }
});
```

This sample uses the [`json-diff`](https://www.npmjs.com/package/json-diff) module to create the diff, and the built-in `fetch` to request the template objects.

## Notes

- Corrected: the official sample sends `POST` requests with a form body. The Remote Config REST API reads a template with `GET v1/{project}/remoteConfig` and takes `versionNumber` as a query parameter.
- Corrected: the official text mentions the `request-promise` module (deprecated on npm), which the sample does not use.
- Template diffs can contain configuration values that you do not want in logs; restrict log access or log only the changed keys.
- Source: https://firebase.google.com/docs/functions/rc-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Write and view logs](./writing-and-viewing-logs.md)
- [Configure your environment](./config-env.md)
