---
source: https://firebase.google.com/docs/remote-config/use-cases/slack-email-updates
---

# Slack or email notifications for template updates

Tell the team who published a Remote Config template, with a Cloud Functions background trigger.

## Signature / Usage

Adapted (not in the official docs): the handler only logs the event; replace the log call with your Slack or email call. Snippet taken from https://firebase.google.com/docs/remote-config/extend-with-functions

```javascript
const {onConfigUpdated} = require("firebase-functions/remoteConfig");
const logger = require("firebase-functions/logger");

exports.notifyconfigupdate = onConfigUpdated((event) => {
  const {versionNumber, updateUser, updateType} = event.data;
  logger.log(`Template version ${versionNumber}: ${updateType} by ${updateUser?.email}`);
});
```

## Options / Props

| Part | Role |
| --- | --- |
| Remote Config background trigger | Runs the function in near real time after a publish or rollback |
| Remote Config REST API | Reads the versions, for example to send a diff |
| Slack or email service | Delivers the notification |

## Notes

- eBay published [an implementation](https://github.com/eBay/firebase-remote-config-monitor/tree/master/functions) that posts a template diff to a Slack channel.
- Store webhook URLs and API keys as function secrets, not in code or in Remote Config.
- Source: https://firebase.google.com/docs/remote-config/use-cases/slack-email-updates (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Extend Remote Config with Cloud Functions](./extend-with-functions.md)
- [Modify templates programmatically](./automate-rc.md)
- [Use cases](./use-cases.md)
