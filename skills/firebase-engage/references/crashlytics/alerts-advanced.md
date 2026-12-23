---
source: https://firebase.google.com/docs/crashlytics/alerts-advanced
---

# Advanced Crashlytics alerts

Send alerts to any channel: custom alerts with Cloud Monitoring (recommended), or default alerts forwarded by Cloud Functions.

## Signature / Usage

Post new fatal issues to Discord with Cloud Functions.

Adapted (not in the official docs): the excerpts are combined into one function, and the imports, the secret, and the request to the webhook, with mentions turned off, are added. Snippet taken from https://firebase.google.com/docs/functions/alert-events

```javascript
const {onNewFatalIssuePublished} = require("firebase-functions/alerts/crashlytics");
const {defineSecret} = require("firebase-functions/params");
const logger = require("firebase-functions/logger");

const discordWebhookUrl = defineSecret("DISCORD_WEBHOOK_URL");

exports.postfatalissuetodiscord = onNewFatalIssuePublished(
  {secrets: [discordWebhookUrl]},
  async (event) => {
    // construct a helpful message to send to Discord
    const appId = event.appId;
    const {id, title, subtitle, appVersion} = event.data.payload.issue;
    const message = `
New fatal issue for ${appId} in version ${appVersion}

**${title}**

${subtitle}

id: \`${id}\`
`;

    const response = await fetch(discordWebhookUrl.value(), {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({username: "Crashlytics Bot", content: message, allowed_mentions: {parse: []}}),
    });
    if (response.ok) {
      logger.info(
        `Posted fatal Crashlytics alert ${id} for ${appId} to Discord`,
        event.data.payload,
      );
    } else {
      throw new Error(`Discord returned status code ${response.status}`);
    }
  },
);
```

## Options / Props

| Function (`firebase-functions/alerts/crashlytics`) | Event |
| --- | --- |
| `onNewFatalIssuePublished` | New fatal issue |
| `onNewNonfatalIssuePublished` | New non-fatal issue |
| `onNewAnrIssuePublished` | New ANR issue |
| `onRegressionAlertPublished` | Regressed issue |
| `onStabilityDigestPublished` | Trending issues digest |
| `onVelocityAlertPublished` | Increasing velocity |

| Option | Data | Content |
| --- | --- | --- |
| Cloud Monitoring | Any Crashlytics or sessions log in Cloud Logging | Fully customized |
| Cloud Functions | Default Crashlytics alerts | Customized message |

## Notes

- `allowed_mentions` with an empty `parse` list keeps text from outside, such as `@everyone` in a name or title, from notifying people ([Discord reference](https://docs.discord.com/developers/resources/message#allowed-mentions-object)).
- Both options need the Blaze plan.
- Each function takes a handler, an app ID and a handler, or an options object and a handler.
- For web apps, use [Cloud Monitoring](./cloud-logging-custom-alerts.md). The official page does not say which of these events are published for web apps.
- Store webhook URLs as secrets: `firebase functions:secrets:set DISCORD_WEBHOOK_URL`.
- Function names come from the `firebase-functions` 7.4.1 type definitions. The combined function was checked against them but not run.
- Source: https://firebase.google.com/docs/crashlytics/alerts-advanced (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Custom alerts with Cloud Monitoring](./cloud-logging-custom-alerts.md)
- [Alerts](./alerts.md)
