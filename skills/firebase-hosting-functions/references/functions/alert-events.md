---
source: https://firebase.google.com/docs/functions/alert-events
---

# Firebase Alerts triggers

Run code when Firebase emits an alert from Crashlytics, Performance Monitoring, or App Distribution.

## Signature / Usage
### Crashlytics: new fatal issue
The function listens for the event corresponding to Firebase publishing a new fatal issue:
```javascript
exports.postfatalissuetodiscord = onNewFatalIssuePublished(async (event) => {
```
The function then parses the returned event object, parsing useful information from the event payload and constructing a message to post to the Discord channel:
```javascript
  // construct a helpful message to send to Discord
  const appId = event.appId;
  const {id, title, subtitle, appVersion} = event.data.payload.issue;
  const message = `
🚨 New fatal issue for ${appId} in version ${appVersion} 🚨

**${title}**

${subtitle}

id: \`${id}\`
`;
```
Finally, the function sends the constructed message to Discord through an HTTP request:
```javascript
const response = await postMessageToDiscord("Crashlytics Bot", message);
if (response.ok) {
  logger.info(
    `Posted fatal Crashlytics alert ${id} for ${appId} to Discord`,
    event.data.payload,
  );
} else {
  throw new Error(`Discord returned status code ${response.status}`);
}
```
### Performance Monitoring and App Distribution
Handlers for the other sources follow the same pattern: read `event.appId` and `event.data.payload`, then act on the payload.

## Options / Props
| Source | Handler in the sample | Reference |
| --- | --- | --- |
| Crashlytics | `onNewFatalIssuePublished` | [Crashlytics alerts](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.alerts.crashlytics) |
| Performance Monitoring | `onThresholdAlertPublished` | [Performance Monitoring alerts](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.alerts.performance) |
| App Distribution | `onNewTesterIosDevicePublished` | [App Distribution alerts](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.alerts.appdistribution) |

## Notes
- The handlers come from the `firebase-functions/v2/alerts` subpackages.
- `postMessageToDiscord` is a placeholder for your own HTTP call; keep the webhook URL in a secret.
- Omitted: the Performance Monitoring and App Distribution samples (same pattern as the Crashlytics sample).
- Source: https://firebase.google.com/docs/functions/alert-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Create and handle custom event triggers](./custom-events.md)
- [Firebase Test Lab triggers](./test-lab-events.md)
- [Write and view logs](./writing-and-viewing-logs.md)
