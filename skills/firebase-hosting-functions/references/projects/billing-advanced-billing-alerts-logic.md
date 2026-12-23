---
source: https://firebase.google.com/docs/projects/billing/advanced-billing-alerts-logic
---

# Advanced billing alerts and logic

Alert on resource usage with Cloud Monitoring, or run a function when Cloud Billing publishes a budget notification to Pub/Sub.

## Signature / Usage

### Cloud Monitoring

Look at a metric in the [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer), for example Firestore document reads or function invocations, then create an [alerting policy](https://docs.cloud.google.com/monitoring/alerts) on it. Examples: more document reads in 30 minutes than a limit, or invocations that grow too fast.

### Pub/Sub and Cloud Functions

1. In the Google Cloud console, open the budget under **Billing** > **Budgets and alerts**, and select **Connect a Pub/Sub topic to this budget**.
2. Deploy a function that listens to the topic.

Example message:

Snippet taken from https://docs.cloud.google.com/billing/docs/how-to/listen-to-notifications

```json
{
    "budgetDisplayName": "name-of-budget",
    "alertThresholdExceeded": 1.0,
    "costAmount": 100.01,
    "costIntervalStart": "2019-01-01T00:00:00Z",
    "budgetAmount": 100.00,
    "budgetAmountType": "SPECIFIED_AMOUNT",
    "currencyCode": "USD"
}
```

Adapted (not in the official docs): a handler for this message, based on the official [Pub/Sub trigger](../functions/pubsub-events.md) example. It only writes a log entry, and ignores messages without valid amounts.

```javascript
const {onMessagePublished} = require("firebase-functions/pubsub");
const logger = require("firebase-functions/logger");

exports.budgetalert = onMessagePublished("budget-notifications", (event) => {
  let budget;
  try {
    budget = event.data.message.json;
  } catch (e) {
    logger.error("PubSub message was not JSON", e);
    return;
  }
  const {costAmount, budgetAmount, currencyCode} = budget ?? {};
  if (!Number.isFinite(costAmount) || !Number.isFinite(budgetAmount)) {
    logger.error("Budget message has no valid amounts");
    return;
  }
  if (costAmount > budgetAmount) {
    logger.warn(`Over budget: ${costAmount} of ${budgetAmount} ${currencyCode}`);
  }
});
```

Replace `budget-notifications` with the name of your topic.

## Options / Props

| | Budget email | Cloud Monitoring | Pub/Sub |
| --- | --- | --- | --- |
| Based on | Cost | Resource usage | Cost |
| Frequency | Typically once per day | Usually sooner than budget emails | About every 20 minutes |
| Reaction | Email | SMS, Slack, PagerDuty, webhook, and others | Your code |

## Notes

- Pub/Sub notifications arrive even when nothing changed, and carry no history. Store the last state, for example in Firestore, so that you do not send the same alert again.
- `alertThresholdExceeded` is absent while no threshold is exceeded.
- Possible reactions: post to [Slack](https://docs.cloud.google.com/billing/docs/how-to/send-notifications-to-slack), change the app with [Remote Config](https://firebase.google.com/docs/remote-config/automate-rc), or [remove billing](https://docs.cloud.google.com/billing/docs/how-to/disable-billing-with-notifications), which stops the services of the project.
- Budget alerts do not limit charges. For Firebase AI Logic, App Hosting, Cloud Functions, and Extensions, also set [spend caps](https://firebase.google.com/docs/projects/billing/spend-caps).
- Source: https://firebase.google.com/docs/projects/billing/advanced-billing-alerts-logic (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Avoid surprise bills](./billing-avoid-surprise-bills.md)
- [Pub/Sub triggers](../functions/pubsub-events.md)
