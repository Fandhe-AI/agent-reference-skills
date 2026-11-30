---
source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/overview
---

# Apigee monetization overview

With Apigee monetization you add a rate plan to an API product so you can charge developers for using your APIs, and optionally share API revenue with them. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Exclude a transaction from billing

A response value can be captured into the predefined `transactionSuccess` monetization variable with a DataCapture policy `Capture` element; the example assigns the `bookingStatus` response header.

Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/monetization/capture-monetization-data

```xml
<Capture>
  <Collect>
    <Source>response</Source>
    <Header name="bookingStatus">
      <Pattern ignoreCase="true">{$}</Pattern>
    </Header>
  </Collect>
  <DataCollector scope="monetization">transactionSuccess</DataCollector>
</Capture>
```

## Options / Props

### Components you configure

| Component | Description |
|---|---|
| API proxies | Attach VerifyAPIKey or the VerifyAccessToken operation of the OAuth2 policy (checks for the active published rate plan); the MonetizationLimitsCheck policy (validates that the developer has purchased the API product and has sufficient wallet balance); the Quota policy (uses the quota configured in the API product); the DataCapture policy (overrides monetization-related usage data). |
| API product | The collection of API proxies offered as a monetized bundle; configures access limits (quotas), API key approval method, rate plan and other details. The product name must not contain trailing spaces. |
| Rate plan | Billing configuration, fees and charges for using the product's APIs; can share API revenue with developers. If an active rate plan is associated, the product is considered monetized. An API product can have multiple rate plans but only one can be active at any point of time. |

### Billing types

| Type | Behavior |
|---|---|
| Postpaid | Developers make no upfront payment and are billed after using your API products. Apigee does not provide invoice generation; you handle billing settlement with developers. |
| Prepaid | Developers pay in advance into a wallet; setup fee (if any), per-transaction cost and recurring fees are deducted from the wallet. If the wallet holds less than the setup fee at purchase, the purchase fails with an insufficient funds error. |

### AppGroup features in monetization

| Feature |
|---|
| AppGroups subscribed to API products with rate plans |
| AppGroup billing types: `PREPAID` or `POSTPAID` |
| Prepaid AppGroup wallets debited according to the rate plan |
| Top-ups for prepaid AppGroup account balances |
| Admin manual adjustment of AppGroup balances |
| Consumption and revenue sharing charges reported for AppGroups, similarly to developers |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- To access an API in a monetized product, developers must have a subscription and obtain API keys. They get subscriptions directly (you provide a way to purchase: integrate monetization with your Drupal-based portal, or build a custom portal using the API to purchase and manage subscriptions) or through membership in an AppGroup that has a subscription. The email for an AppGroup must be set before purchasing a subscription for it.
- Quotas: configure business-level quotas on the API product and attach Quota policies to the proxies so the product-level quota is used. If you add a quota after the product has been in use, quota calculation starts from the next monetized transaction.
- Usage data collected from the rate plan configuration and the developer's API key can be used for monetization reports and to generate billing invoices.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/monetization/capture-monetization-data (retrieved 2026-11-30; the source page has no code of its own).

## Related

- [monetization-enable.md](./monetization-enable.md)
- [enforce-monetization-limits.md](./enforce-monetization-limits.md)
- [capture-monetization-data.md](./capture-monetization-data.md)
