---
source: https://firebase.google.com/docs/projects/billing/spend-caps
---

# Spend caps (Preview)

A spend cap budget pauses **one service in one project** for the rest of the month when its costs reach the budget.

## Signature / Usage

### Configure

1. In the Firebase console, open **Settings** > **Usage and billing** > **Details & settings**.
2. In the **Service-level spend caps** card, find the service, enter the monthly amount, and click **Configure**.

### Handle the pause in the app

While a service is paused, calls from your app fail. Handle the error:

Snippet taken from https://firebase.google.com/docs/functions/callable

```javascript
import { getFunctions, httpsCallable } from "firebase/functions";

const functions = getFunctions();
const addMessage = httpsCallable(functions, 'addMessage');
addMessage({ text: messageText })
  .then((result) => {
    // Read result of the Cloud Function.
    /** @type {any} */
    const data = result.data;
    const sanitizedMessage = data.text;
  })
  .catch((error) => {
    // Getting the Error details.
    const code = error.code;
    const message = error.message;
    const details = error.details;
    // ...
  });
```

### Continue in the same month

1. Click **Lift** for the service. You cannot change the amount while the cap is enforced.
2. Wait until the state is **Lifted**. The service can need up to one hour.
3. Enter an amount that is **higher than the costs of this month so far**. Otherwise the cap pauses the service again immediately.

Without step 3, the service runs **without a limit** until the end of the month.

## Options / Props

### Services

| Firebase service | Capped service |
| --- | --- |
| AI Logic | Gemini Developer API, or Agent Platform Gemini API (formerly Vertex AI) |
| App Hosting | Cloud Run |
| Cloud Functions | Cloud Run functions |
| Extensions | Cloud Run functions |

### States

| State | Meaning |
| --- | --- |
| Configured | Cloud Billing watches the costs |
| Enforced | 100% reached. New usage is paused until the next month |
| Lifted | You removed the pause. No limit until the next month |

### Thresholds

| Costs | Effect |
| --- | --- |
| 50%, 80% | Email to billing administrators, project owners, and essential contacts |
| 100% | Email, banners in the consoles, and the service is paused |

### Permissions (one of these)

| Role | On |
| --- | --- |
| Billing Account Administrator | Billing account |
| Project Owner | Project |
| Billing Account Costs Manager **and** Project Editor | Billing account **and** project |

## Notes

- **A spend cap is not a hard cap.** Enforcement can be several minutes late, and you pay for the usage until then. Set the amount below your real limit.
- The cap applies to the whole underlying service. For example, a cap for Cloud Functions also pauses functions of extensions, and it stops production traffic.
- Every change of the budget, also a new name, sets the state to **Configured**.
- At the start of each month, the state is **Configured** again with the last saved amount.
- Example: with a cap of $10 and actual costs of $11, a new cap of $20 leaves about $9 for this month.
- The costs are calculated without savings and credits.
- Source: https://firebase.google.com/docs/projects/billing/spend-caps (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Budget alerts](./billing-budget-alerts.md)
- [Advanced billing alerts and logic](./billing-advanced-billing-alerts-logic.md)
- [Limitations in the Google Cloud documentation](https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps#limitations)
