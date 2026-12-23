---
source: https://firebase.google.com/docs/functions/writing-and-viewing-logs
---

# Write and view logs

Write structured logs with the `firebase-functions/logger` SDK and read them with the CLI or Cloud Logging.

## Signature / Usage
### Logger SDK
The Cloud Functions logger SDK provides a standard interface to report status from functions to Cloud Logging. You can use this SDK to log events with [structured data](https://cloud.google.com/logging/docs/structured-logging), enabling easier analysis and monitoring.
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
```javascript
exports.helloWorld = onRequest((request, response) => {
  // sends a log to Cloud Logging
  log("Hello logs!");

  response.send("Hello from Firebase!");
});
```
Use different log levels for different types of log in your function code. Structured data can be attached to a log as the last argument. Here is an example of how a function can use each log type:

Attach an error object as the second argument, for example `error("Unable to read quote from Firestore, sending default instead", err)`; use `debug()`, `warn()`, and `info()` the same way with a structured object.

With `logger.write()`, you can write log entries with additional log severity levels of `CRITICAL`, `ALERT`, and `EMERGENCY`. See [LogSeverity](https://cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry#logseverity).
```javascript
exports.appHasARegression = onRegressionAlertPublished((event) => {
  write({
    // write() lets you set additional severity levels
    // beyond the built-in logger functions
    severity: "EMERGENCY",
    message: "Regression in production app",
    issue: event.data.payload.issue,
    lastOccurred: event.data.payload.resolveTime,
  });
});
```
### Use `console.log`
The recommended solution for logging from a function is to use the logger SDK for your platform. With Node.js, you can instead use standard JavaScript logging calls such as `console.log` and `console.error`, but you first need to require a special module to patch the standard methods to work correctly:
```javascript
require("firebase-functions/logger/compat");
```
Once you have required the logger compatibility module, you can use `console.log()` methods as normal in your code:
```javascript
exports.helloError = functions.https.onRequest((request, response) => {
  console.log('I am a log entry!');
  response.send('Hello World...');
});
```
### View logs with the CLI
```bash
firebase functions:log
```
```bash
firebase functions:log --only <FUNCTION_NAME>
```
```bash
firebase help functions:log
```

## Options / Props
### Logger severity
- `logger.log()` commands have the **INFO** log level.

- `logger.info()` commands have the **INFO** log level.

- `logger.warn()` commands have the **WARNING** log level.

- `logger.error()` commands have the **ERROR** log level.

- `logger.debug()` commands have the **DEBUG** log level.

- Internal system messages have the **DEBUG** log level.
### `console` severity
- `console.log()` commands have the **INFO** log level.
- `console.info()` commands have the **INFO** log level.
- `console.warn()` commands have the **ERROR** log level.
- `console.error()` commands have the **ERROR** log level.
- Internal system messages have the **DEBUG** log level.
### Where to view
Logs for Cloud Functions are viewable either in the [Google Cloud console](https://console.cloud.google.com/functions/list), Cloud Logging UI, or via the `firebase` command-line tool.

You can [view logs for Cloud Functions](https://console.cloud.google.com/project/_/logs?service=cloudfunctions.googleapis.com&&advancedFilter=resource.type%3D%22cloud_function%22%0A) in the Cloud Logging UI.

Once you have created logs-based metrics to monitor your functions, you can create charts and alerts based on these metrics. For example, you could create a chart to visualize latency over time, or create an alert to let you know if a certain error occurs too often.
### Execution IDs
By default, Cloud Run functions (2nd gen) supports concurrent execution of multiple requests within a single function instance. This means logs from different requests can be interleaved, making it harder to follow the flow of a single execution.

To help with this, functions deployed using Firebase CLI version 13.33.0 and later automatically deploy with an option to associate an execution ID with each log entry emitted during handling of that execution.

The execution ID uniquely identifies all logs associated with a single request handled by your function. No code changes are required; the execution ID will be automatically added to your logs.

To disable logging execution ID in your log entries, set the [environment variable](./config-env.md) `LOG_EXECUTION_ID` to false in your dotenv file.

1. Expand the log entry from your function. The execution ID is located within the structured log data, nested under labels as `labels.execution_id`.

2. Click the value of the `execution_id` and select "Show matching entries" from the drop-down menu to see all other logs associated with that same function execution.

## Notes
- The official page says `console.warn()` has the ERROR level; `firebase-functions/logger/compat` in 7.4.1 maps `console.warn` to `WARNING`.
- Cloud Logging is billed beyond the no-cost quota.
- Do not log secrets, tokens, or personal data.
- Source: https://firebase.google.com/docs/functions/writing-and-viewing-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Report errors](./reporting-errors.md)
- [Run functions locally](./local-emulator.md)
- [Manage functions](./manage-functions.md)
