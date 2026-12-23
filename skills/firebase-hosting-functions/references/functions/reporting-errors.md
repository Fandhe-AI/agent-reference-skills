---
source: https://firebase.google.com/docs/functions/reporting-errors
---

# Report errors

Report function errors to Cloud Error Reporting.

## Signature / Usage
### Automatic reporting
You can emit an error from a function to [Error Reporting](https://cloud.google.com/error-reporting/docs) as shown below:
```javascript
// These WILL be reported to Error Reporting
throw new Error('I failed you'); // Will cause a cold start if not caught
```
If you would like more fine-grained error reporting, you can use the [Error Reporting client libraries](https://cloud.google.com/error-reporting/docs/reference/libraries).
### Manual reporting
To report an error to [Error Reporting](https://cloud.google.com/error-reporting/docs) from a function, import the `error` function from the Cloud Functions [logger](https://firebase.google.com/docs/reference/functions/firebase-functions.logger) SDK:
```javascript
// All available logging functions
const {
  log,
  info,
  debug,
  warn,
  error,
  write,
} = require("firebase-functions/logger");
```
The `error` function from the Cloud Functions [logger](https://firebase.google.com/docs/reference/functions/firebase-functions.logger) SDK will report errors to both Cloud Logging and [Error Reporting](https://cloud.google.com/error-reporting/docs). To include more context from the error as [structured data](https://cloud.google.com/logging/docs/structured-logging), pass an error object as the second argument:
```javascript
} catch (err) {
 // Attach an error object as the second argument
 error("Unable to read quote from Firestore, sending default instead", err);
```

## Options / Props
### Behavior
You can view the reported errors in [Error Reporting](https://console.cloud.google.com/errors) in the Google Cloud console. You can also see the errors reported from a particular function when you select it from the [list of functions](https://console.cloud.google.com/functions) in the Google Cloud console.

Uncaught exceptions produced by your function will appear in Error Reporting. Note that some types of uncaught exceptions (such as those thrown asynchronously) will cause a [cold start](https://cloud.google.com/functions/docs/bestpractices/tips) to occur upon a future function invocation. This increases the amount of time your function will take to run.

## Notes
- View reports in [Error Reporting](https://console.cloud.google.com/errors).
- Uncaught asynchronous exceptions can cause a cold start on a later invocation.
- Source: https://firebase.google.com/docs/functions/reporting-errors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Write and view logs](./writing-and-viewing-logs.md)
- [Retry asynchronous functions](./retries.md)
