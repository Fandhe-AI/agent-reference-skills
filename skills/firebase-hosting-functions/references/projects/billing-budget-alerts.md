---
source: https://firebase.google.com/docs/projects/billing/budget-alerts
---

# Budget alerts

Alerts-only budgets send email when the costs of a Blaze project reach thresholds. **They do not stop any service.**

## Signature / Usage

You need the *Billing Account Administrator* role on the linked billing account.

1. In the Firebase console, open **Settings** > **Usage and billing** > **Details & settings**.
2. Under **Budgets alerts**, click **Create first budget**. The Google Cloud console opens.
3. Enter a name and the scope. *All services* is a good start.
4. Choose a fixed amount, or the amount of the last month for an app that grows steadily.
5. Set the thresholds and who gets the email.

The same with the gcloud CLI, for a budget with thresholds for the actual and the forecasted costs:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/billing/budgets/create

```bash
gcloud billing budgets create --billing-account=123 --display-name="BUDGET1" --budget-amount=100.75USD --threshold-rule=percent=0.50 --threshold-rule=percent=0.75,basis=forecasted-spend
```

This budget covers the whole billing account. Add `--filter-projects=projects/PROJECT_ID` for one project. The currency must be the currency of the billing account.

## Options / Props

| Setting | Values |
| --- | --- |
| Scope | Billing account, organizations, folders, projects, services, or labels |
| Period | Monthly, quarterly, yearly, or custom |
| Thresholds for a test | 1%, 2%, 5%, and 50% of *Actual* |
| Thresholds for production | 50% and 100% of *Actual*, 150% of *Forecasted* |
| Recipients | By default, Billing Account Administrators and Billing Account Users. Others through a Cloud Monitoring notification channel |

## Notes

- The email for a low threshold can take from a few hours to a few days, so costs can be higher when you read it.
- Use only a few thresholds in production, so that people keep reading the emails.
- To stop a service automatically, use a [spend cap](./billing-spend-caps.md). To run your own code, use [budget notifications](./billing-advanced-billing-alerts-logic.md).
- When you upgrade to Blaze in the Firebase console, it asks you to create an alerts-only budget.
- Source: https://firebase.google.com/docs/projects/billing/budget-alerts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Avoid surprise bills](./billing-avoid-surprise-bills.md)
- [Firebase pricing plans](./billing-firebase-pricing-plans.md)
