---
source: https://firebase.google.com/docs/perf-mon/alerts
---

# Performance alerts

Get an email, or run a function, when a metric crosses a threshold.

## Signature / Usage

Send alerts to Discord with Cloud Functions (Blaze plan).

Adapted (not in the official docs): the excerpts are combined into one function; the percentile, app version, and sample count lines, the emojis, and the `try`/`catch` are removed; and the imports, the secret, and the request to the webhook, with mentions turned off, are added. Snippet taken from https://firebase.google.com/docs/functions/alert-events

```javascript
const {onThresholdAlertPublished} = require("firebase-functions/alerts/performance");
const {defineSecret} = require("firebase-functions/params");
const logger = require("firebase-functions/logger");

const discordWebhookUrl = defineSecret("DISCORD_WEBHOOK_URL");

exports.postperformancealerttodiscord = onThresholdAlertPublished(
  {secrets: [discordWebhookUrl]},
  async (event) => {
    // construct a helpful message to send to Discord
    const {
      eventName,
      metricType,
      eventType,
      thresholdValue,
      thresholdUnit,
      violationValue,
      violationUnit,
      investigateUri,
    } = event.data.payload;
    const message = `
Performance Alert for ${metricType} of ${eventType}: **${eventName}**

App id: ${event.appId}
Alert condition: ${thresholdValue} ${thresholdUnit}
Violation: ${violationValue} ${violationUnit}

**Investigate more:** ${investigateUri}
`;

    const response = await fetch(discordWebhookUrl.value(), {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({username: "Firebase Performance Bot", content: message, allowed_mentions: {parse: []}}),
    });
    if (response.ok) {
      logger.info(
        `Posted Firebase Performance alert ${eventName} to Discord`,
        event.data.payload,
      );
    } else {
      throw new Error(`Discord returned status code ${response.status}`);
    }
  },
);
```

## Options / Props

| Alert for | Metric | No repeat for the same threshold |
| --- | --- | --- |
| App start | Duration; on by default, 5 seconds at the 90th percentile | In the latest app version |
| Custom code trace | Duration | Web: 3 days; mobile: latest app version |
| Network request | Response time; success rate (mobile) | 3 days |
| Screen rendering | Slow frames, frozen frames | In the latest app version |
| Page load | First input delay, first contentful paint, first paint | 3 days |

| Optional payload field | Missing when |
| --- | --- |
| `conditionPercentile` | The metric has no percentile |
| `appVersion` | Network request alerts, and web apps |

## Notes

- An alert needs at least 100 samples in the last hour and a real-time compatible SDK (web: 7.14.0+).
- Set thresholds with **Alert settings** in the menu of a trace row or metric card. Settings apply to the whole project; each member can turn off the emails for their own account.
- Configuring and receiving alerts needs `firebaseperformance.config.update` (Owner, Editor, Firebase Admin, Quality Admin, Performance Admin). Emails do not go to Google Groups.
- Alerts without data for 90 days are removed automatically.
- Set alerts on custom URL patterns. Automatic patterns can change, and the alert does not follow.
- Recommended for screens: 1% frozen and 5% slow frames.
- There is no built-in Slack, Jira, or PagerDuty integration for these alerts.
- Store the webhook URL as a secret: `firebase functions:secrets:set DISCORD_WEBHOOK_URL`. The function was checked against the `firebase-functions` 7.4.1 types but not run.
- `allowed_mentions` with an empty `parse` list keeps text from outside, such as `@everyone` in a name or title, from notifying people ([Discord reference](https://docs.discord.com/developers/resources/message#allowed-mentions-object)).
- Source: https://firebase.google.com/docs/perf-mon/alerts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Console](./console.md)
- [Custom URL patterns](./custom-url-patterns.md)
