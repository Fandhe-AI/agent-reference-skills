---
source: https://firebase.google.com/docs/functions/faq-and-troubleshooting
---

# FAQ and troubleshooting

Frequently asked questions about runtime support, billing, and no-cost usage.

## Signature / Usage
### Set the Node.js version
Snippet taken from https://firebase.google.com/docs/functions/manage-functions
Adapted (not in the official docs): version `20` is changed to `22`.
```json
"engines": {"node": "22"}
```
### Upgrade to a supported Node.js version
1. Make sure you're on the [pay-as-you-go Blaze pricing plan](https://console.firebase.google.com/project/_/overview?purchaseBillingPlan=metered).
2. Make sure you are using the latest version of the Firebase CLI.
3. [Update the `engines` field](https://firebase.google.com/docs/functions/manage-functions#set-node.js) in your functions' `package.json`.
4. Optionally, test your changes using the [Firebase Local Emulator Suite](https://firebase.google.com/docs/emulator-suite).
5. Redeploy all functions.
### Check which runtime a function uses
1. In the Firebase console, go to the **Hosting \& Serverless** \> [**Functions** dashboard](https://console.firebase.google.com/project/_/functions/list)
2. Select a function, and then check the function's language under **Additional details**.
### Pricing
> [!CAUTION]
> Since Cloud Functions for Firebase requires that your project be on the Blaze pricing plan, we strongly recommend that you set up [**budget alerts**](https://firebase.google.com/docs/projects/billing/budget-alerts) and [**spend caps on *Cloud Run functions***](https://firebase.google.com/docs/projects/billing/spend-caps). Cloud Functions for Firebase (both 1st and 2nd gen) relies on Cloud Run functions, so a spend cap on Cloud Run functions is essentially a spend cap on Cloud Functions for Firebase, too.
#### Why do I need a billing account to use Cloud Functions for Firebase?
Cloud Functions for Firebase relies on some paid Google services. New function deployments with Firebase CLI 11.2.0 and higher rely on [Cloud Build](https://cloud.google.com/cloud-build) and [Artifact Registry](https://cloud.google.com/artifact-registry/). Deployments to earlier versions use Cloud Build in the same way, but rely on [Container Registry](https://cloud.google.com/container-registry/) and [Cloud Storage](https://cloud.google.com/storage) for storage instead of Artifact Registry. Usage of these services will be billed in addition to existing pricing.

[Artifact Registry](https://cloud.google.com/artifact-registry) provides the containers in which functions run. Artifact Registry provides the first 500MB at no cost, so your first function deployments may not incur any fees. If you exceed that threshold, each additional GB of storage is billed at $0.10 per month.
#### Does Cloud Functions for Firebase still have no-cost usage?
Yes. Even on the pay-as-you-go Blaze pricing plan, Cloud Functions provides a no-cost tier for invocations, compute time, and internet traffic. The first 2,000,000 invocations, 400,000 GB-sec, 200,000 CPU-sec, and 5 GB of Internet egress traffic is provided at no cost each month. You'll be charged only for usage that exceeds those thresholds.

After the first 500MB of no-cost storage, each deployment operation will incur small-scale charges for the storage space used for the function's container. If your development process depends on deploying functions for testing, you can further minimize costs by using the [Firebase Local Emulator Suite](https://firebase.google.com/docs/emulator-suite) during development.

See [Firebase Pricing plans](https://firebase.google.com/pricing#cloud-functions) and the [Cloud Functions Pricing](https://cloud.google.com/functions/pricing#pricing_examples) example scenarios.
#### Is Firebase planning to raise the quotas and limits for Cloud Functions for Firebase?
No. There are no plans to change the quotas except for the removal of a maximum build time limit; instead of receiving errors or warnings when the daily build quota of 120 minutes is reached, you'll be billed under the terms of the pay-as-you-go Blaze pricing plan. See [Quotas and limits](./quotas.md).
#### Can I get the Google Cloud $300 credit?
Yes, you can create a Cloud Billing account in the Google Cloud console to get the $300 credit, then link that Cloud Billing account to a Firebase project.

Learn more about the [Google Cloud credit](https://cloud.google.com/free/docs/gcp-free-tier#free-trial).

Note that if you do this, you have to then [set up](https://console.firebase.google.com/project/_/overview?purchaseBillingPlan=metered) the Blaze pricing plan in the Firebase console in order for your project to continue working after the $300 credit is exhausted.
#### I want to follow a codelab to learn about Firebase. Can you give me a temporary billing account?
No, sorry. You can use the [Firebase Local Emulator Suite](https://firebase.google.com/docs/emulator-suite) for development without having a Cloud Billing account. Alternatively, try applying for a [Google Cloud free trial](https://cloud.google.com/free/docs/gcp-free-tier#free-trial). If you're still having trouble paying your bill because of this change, contact Firebase Support.
#### I'm worried I'm going to rack up a huge bill.
You can [set up alerts-only budgets](https://firebase.google.com/docs/projects/billing/budget-alerts) in the Google Cloud console to help control costs. Also, you can [set limits](./manage-functions.md) on the number of billed instances created for each of your functions. To get an idea of costing for typical scenarios, see the [Cloud Functions Pricing](https://cloud.google.com/functions/pricing#pricing_examples) examples.
#### How can I check my current billing charges?
In the Firebase console, go to the **Settings** \> [**Usage and billing** dashboard](https://console.firebase.google.com/project/_/usage).

## Notes
- The code sample is borrowed from the manage-functions page because this page has no code of its own.
- Adapted: the borrowed `engines` sample uses `22` where the official manage-functions page shows `20`. The runtime table bundled with `firebase-tools` 16.0.1 gives decommission dates of 2025-10-30 for Node.js 18 and 2026-10-30 for Node.js 20, after which the CLI refuses to deploy them; Node.js 22 and 24 are GA and 26 is beta (checked 2026-12-23). The CLI itself requires Node.js 22 or later.
- Omitted: storage pricing for Firebase CLI 11.1.x and earlier, and the questions about Firebase Extensions.
- Source: https://firebase.google.com/docs/functions/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Manage functions](./manage-functions.md)
- [Quotas and limits](./quotas.md)
- [Run functions locally](./local-emulator.md)
