---
source: https://firebase.google.com/docs/test-lab/extend-with-functions
---

# Extend Test Lab with Cloud Functions

Run a function when a test matrix completes.

## Signature / Usage

```javascript
 // The Cloud Functions for Firebase SDK to set up triggers and logging.
const {onTestMatrixCompleted} = require("firebase-functions/testLab");
const {logger} = require("firebase-functions");
```

React to the result and to the details passed with `--client-details`.

Adapted (not in the official docs): the two excerpts are combined, and the details are read with optional chaining because a test can be started without them.

```javascript
const {onTestMatrixCompleted} = require("firebase-functions/testLab");
const {logger} = require("firebase-functions");

exports.logtestresults = onTestMatrixCompleted((event) => {
  // Obtain Test Matrix properties from the CloudEvent
  const {testMatrixId, state, outcomeSummary, clientInfo, resultStorage} = event.data;

  const testType = clientInfo?.details?.testType;
  const link = clientInfo?.details?.link;

  if (state === "FINISHED" && outcomeSummary === "SUCCESS") {
    logger.info(`Test matrix ${testMatrixId} passed`, {testType, link});
    return;
  }
  logger.warn(`Test matrix ${testMatrixId}: ${state} ${outcomeSummary}`, {
    testType,
    link,
    resultsUri: resultStorage?.resultsUri,
  });
});
```

## Options / Props

| `event.data` field | Values |
| --- | --- |
| `testMatrixId`, `createTime` | ID and creation time |
| `state` | `VALIDATING`, `PENDING`, `FINISHED`, `ERROR`, `INVALID`, `TEST_STATE_UNSPECIFIED` |
| `outcomeSummary` | `SUCCESS`, `FAILURE`, `INCONCLUSIVE`, `SKIPPED`, `OUTCOME_SUMMARY_UNSPECIFIED` |
| `invalidMatrixDetails` | Reason for `INVALID` |
| `resultStorage` | `resultsUri`, `gcsPath`, `toolResultsHistory`, `toolResultsExecution` |
| `clientInfo` | `client`, such as `gcloud`, and `details` |

## Notes

- `outcomeSummary` says something about the tests only if `state` is `FINISHED`.
- `onTestMatrixCompleted` is marked as alpha in the `firebase-functions` 7.4.1 type definitions, and Test Lab shuts down on September 30, 2027.
- A complete function that posts to Slack is in [samples](../../samples/test-lab-results-to-slack.md).
- The function was checked against the type definitions but not run.
- Source: https://firebase.google.com/docs/test-lab/extend-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Migrate](./migrate.md)
