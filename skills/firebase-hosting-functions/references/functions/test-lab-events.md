---
source: https://firebase.google.com/docs/functions/test-lab-events
---

# Firebase Test Lab triggers

Run code when a Firebase Test Lab test matrix completes (`onTestMatrixCompleted`).

## Signature / Usage
### Import
```javascript
 // The Cloud Functions for Firebase SDK to set up triggers and logging.
const {onTestMatrixCompleted} = require("firebase-functions/testLab");
const {logger} = require("firebase-functions");
```
### Handle matrix completion
To trigger a Firebase Test Lab function, define a handler for the test matrix completion event. In this example, the function triggers on test completion, retrieves the test matrix data from the CloudEvent object, and sends the corresponding test results to a Slack channel:
```javascript
exports.posttestresultstoslack = onTestMatrixCompleted(
  {secrets: ["SLACK_WEBHOOK_URL"]},
  async (event) => {
    // Obtain Test Matrix properties from the CloudEvent
    const {testMatrixId, state, outcomeSummary} = event.data;

    // Create the title of the message
    const title = `${getSlackmoji(state)} ${getSlackmoji(
      outcomeSummary,
    )} ${testMatrixId}`;

    // Create the details of the message
    const details = `Status: *${state}* ${getSlackmoji(
      state,
    )}\nOutcome: *${outcomeSummary}* ${getSlackmoji(outcomeSummary)}
    `;

    // Post the message to slack
    const slackResponse = await postToSlack(title, details);

    // Log the response
    logger.log(slackResponse);
  },
);
```
### Access client details
Test matrices may be created from different sources or workflows. It is therefore often desirable to create functions that perform different actions based on the source or other important context of the test. To help with this, `gcloud` allows you to pass arbitrary information when starting a test that can be accessed later in your function. For example:

Adapted (not in the official docs): the `--client-details` value is quoted.
```bash
gcloud beta firebase test android run \
    --app=path/to/app.apk \
    --client-details "testType=pr,link=<path/to/pull-request>"
```
And then to access the information in your function:
```javascript
const testType = event.data.clientInfo.details.testType;
const link = event.data.clientInfo.details.link;
```

## Notes
- `getSlackmoji` and `postToSlack` are placeholders.
- Keep the webhook URL in a secret, as the `secrets` option in the sample does.
- Adapted: the `--client-details` value is quoted, because an unquoted `<...>` placeholder is a shell redirection.
- Source: https://firebase.google.com/docs/functions/test-lab-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Firebase Alerts triggers](./alert-events.md)
- [Configure your environment](./config-env.md)
- [Write and view logs](./writing-and-viewing-logs.md)
