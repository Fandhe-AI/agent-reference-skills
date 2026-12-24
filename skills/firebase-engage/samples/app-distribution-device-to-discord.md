---
source: https://github.com/firebase/functions-samples/blob/main/Node/alerts-to-discord/functions/index.js
---

# New iOS tester devices to Discord

Tell the team that a tester registered an iOS device, so that its UDID can be added to the provisioning profile.

## Signature / Usage

### 1. Store the webhook URL

```bash
firebase functions:secrets:set DISCORD_WEBHOOK_URL
```

### 2. Function

Adapted (not in the official docs): the webhook URL is a bound secret, the message leaves out the email address, mentions are turned off, and a failed post makes the function fail instead of being logged only.

```javascript
const {
  onNewTesterIosDevicePublished,
} = require("firebase-functions/alerts/appDistribution");
const {defineSecret} = require("firebase-functions/params");
const logger = require("firebase-functions/logger");

const discordWebhookUrl = defineSecret("DISCORD_WEBHOOK_URL");

exports.postnewduuidtodiscord = onNewTesterIosDevicePublished(
  {secrets: [discordWebhookUrl]},
  async (event) => {
    const appId = event.appId;
    const {testerDeviceIdentifier, testerDeviceModelName, testerName} =
      event.data.payload;
    const message = `
New iOS device registered by ${testerName} for ${appId}

UDID **${testerDeviceIdentifier}** for ${testerDeviceModelName}
`;

    const response = await fetch(discordWebhookUrl.value(), {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        content: message,
        username: "AppDistribution Bot",
        allowed_mentions: {parse: []},
      }),
    });
    if (!response.ok) {
      throw new Error(`Discord returned status code ${response.status}`);
    }
    logger.info(`Posted iOS device registration for ${appId} to Discord`);
  },
);
```

### 3. Deploy

```bash
firebase deploy --only functions:postnewduuidtodiscord
```

## Notes

- `allowed_mentions` with an empty `parse` list keeps text from outside, such as `@everyone` in a name or title, from notifying people ([Discord reference](https://docs.discord.com/developers/resources/message#allowed-mentions-object)).
- The UDID and the name identify a person and a device. Use a private channel.
- `onNewTesterIosDevicePublished` also accepts an `appId` option to limit it to one app.
- Cloud Functions for alerts need the Blaze plan.
- The function was checked against the `firebase-functions` 7.4.1 types but not run.
- Source: https://github.com/firebase/functions-samples/blob/main/Node/alerts-to-discord/functions/index.js (retrieved 2026-12-23; Apache 2.0)

## Related

- [Register additional devices](../references/app-distribution/register-additional-devices.md)
- [Performance alerts](../references/perf-mon/alerts.md)
