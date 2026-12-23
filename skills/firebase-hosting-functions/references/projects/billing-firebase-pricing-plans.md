---
source: https://firebase.google.com/docs/projects/billing/firebase-pricing-plans
---

# Firebase pricing plans

The no-cost Spark plan and the pay-as-you-go Blaze plan, and what changes when a project moves between them. For prices, see the [pricing page](https://firebase.google.com/pricing).

## Signature / Usage

A project is on the Blaze plan when a Cloud Billing account is linked to it. Some features need the Blaze plan, for example the deployment of Cloud Functions:

Snippet taken from https://firebase.google.com/docs/functions/get-started

```bash
firebase deploy --only functions
```

### What changes the plan

| Change | Caused by |
| --- | --- |
| Spark to Blaze | Upgrade in the Firebase console, or linking a Cloud Billing account in the Google Cloud console, which also happens when you start to use paid Google Cloud services or Google Maps APIs |
| Blaze to Spark | Downgrade in the console, unlinking the billing account, or closing the account, also when Google closes it because of the payment status |

### After a downgrade to Spark

- Paid Google Cloud services (Pub/Sub, Cloud Run, BigQuery streaming for Analytics) stop being available.
- Non-default Realtime Database instances and Storage buckets become inaccessible to the app, the console, and REST. The data is **not** deleted. Upgrade again to reach it.
- Functions cannot be deployed, neither new nor existing ones.

## Options / Props

| | Spark | Blaze |
| --- | --- | --- |
| Payment method | None | Cloud Billing account |
| No-cost products | Full use | Full use |
| Paid products | No-cost quota | No-cost quota, then pay as you go |
| Cloud Functions | Not included | No-cost quota, then pay as you go |
| Paid Google Cloud products | Not included | Included |
| Over the quota | The product is **shut off for the rest of the month**, for all apps in the project | Charged |

| Group | Products |
| --- | --- |
| No-cost | A/B Testing, App Check, App Distribution, Authentication (most options), Cloud Messaging, Crashlytics, Firebase ML (model deployment), In-App Messaging, Performance Monitoring |
| Paid tier | App Hosting, Hosting, Authentication (phone), Phone Number Verification, SQL Connect, Extensions, Firestore, Storage, Cloud Functions, Realtime Database, Test Lab, Firebase AI Logic, Remote Config |

## Notes

- The plan applies to the project, not to one app. Several projects can use one billing account.
- The no-cost quota can differ between Spark and Blaze for the same product.
- Linking a billing account that has trial credits also upgrades the project to Blaze.
- On Blaze, set [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts). They do **not** limit usage or charges.
- Even within the quota, Cloud Functions can cost a small amount for [storage](../functions/faq-and-troubleshooting.md).
- Source: https://firebase.google.com/docs/projects/billing/firebase-pricing-plans (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Avoid surprise bills](./billing-avoid-surprise-bills.md)
- [Functions FAQ](../functions/faq-and-troubleshooting.md)
- [Hosting usage, quotas, and pricing](../hosting/usage-quotas-pricing.md)
