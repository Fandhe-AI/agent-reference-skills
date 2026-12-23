---
source: https://firebase.google.com/docs/projects/billing/avoid-surprise-bills
---

# Avoid surprise bills

Test against emulators, watch usage, and set budgets, so that costs do not grow unnoticed.

## Signature / Usage

### 1. Test locally first

Emulators do not create Firebase costs. Look for queries without a limit, and for functions that trigger each other in a loop or fan out.

Snippet taken from https://firebase.google.com/docs/cli/targets

```bash
firebase emulators:start
```

### 2. Know the normal usage

- One product: the **Usage** tab of the product in the Firebase console (Authentication, Realtime Database, Firestore, Storage, Functions, Hosting).
- The project: **Settings** > **Usage and billing**. It compares the usage with the no-cost quota.

### 3. Set budgets

Set [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts) on every Blaze project, and [spend caps](https://firebase.google.com/docs/projects/billing/spend-caps) for the services that support them.

## Options / Props

| Budget type | At the thresholds | At 100% |
| --- | --- | --- |
| Alerts-only | Email | Email only; services keep running and **costs keep growing** |
| Spend cap (one service) | Email | Cloud Billing pauses the service for the rest of the month |

## Notes

- Spend caps exist only for Firebase AI Logic, Firebase App Hosting, Cloud Functions for Firebase, and Firebase Extensions.
- The pricing plan and the usage apply to the whole project, so count all apps in it.
- Quotas have different periods: Firestore and Storage count per day, Cloud Functions per month.
- [Disabling billing from a budget notification](https://docs.cloud.google.com/billing/docs/how-to/disable-billing-with-notifications) stops the services of the project, also in production. Read that guide completely before you automate it.
- Source: https://firebase.google.com/docs/projects/billing/avoid-surprise-bills (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase pricing plans](./billing-firebase-pricing-plans.md)
- [Advanced billing alerts and logic](./billing-advanced-billing-alerts-logic.md)
- [Local Emulator Suite](../emulator-suite/overview.md)
