---
source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits
---

# Enforce monetization limits

Enforce monetization limits by attaching policies to the API proxies of a monetized API product: an authentication policy, the MonetizationLimitsCheck policy and the Quota policy. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Enforce monetization quotas in API proxies

Defining a quota on an API product does not enforce it. Add Quota policies to the proxies referenced by the product and enable the `<UseQuotaConfigInAPIProduct>` element so that the product-level quota is used:

Adapted (not in the official docs): `type="calendar"` is added to `<Quota>` because the sample sets `<StartTime>`.

```xml
<Quota continueOnError="false" enabled="true" name="impose-quota" type="calendar">
    <DisplayName>Impose Quota</DisplayName>
    <UseQuotaConfigInAPIProduct stepName="verify-api-key">
        <DefaultConfig>
            <Allow>10000</Allow>
            <Interval>1</Interval>
            <TimeUnit>week</TimeUnit>
        </DefaultConfig>
    </UseQuotaConfigInAPIProduct>
    <Distributed>true</Distributed>
    <Synchronous>true</Synchronous>
    <StartTime>2021-01-01 12:00:00</StartTime>
</Quota>
```

## Options / Props

### Policies to attach

| Purpose | Policy | Effect |
|---|---|---|
| Authentication | VerifyAPIKey policy, or the VerifyAccessToken operation of the OAuth2 policy | Determines whether an incoming request is monetizable by checking for the active published rate plan. |
| Subscriptions | MonetizationLimitsCheck policy | If no active rate plan exists for the product, the product is deemed non-monetized and the policy has no effect. If a rate plan is found but no subscription exists for the developer or AppGroup, the policy raises a fault and blocks the API call. |
| Quotas | Quota policy | Uses the quota configuration defined on the API product. |

### Flow variables populated

| Policy | Variables |
|---|---|
| MonetizationLimitsCheck | `mint.limitscheck.*` and `mint.subscription_*` |
| Quota | `ratelimit.*` |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Defining a quota value on a product does not enforce it; you must add Quota policies. For monetization quotas the source recommends setting the quota value when creating the API product. If you add a quota after the product has been in use, quota calculation starts from the next monetized transaction.
- You can define `<DefaultConfig>` for use if the quota configuration is not defined on the product, but the product-level quota takes precedence. When `<UseQuotaConfigInAPIProduct>` is added, Apigee ignores any `<Allow>`, `<Interval>` and `<TimeUnit>` child elements of `<Quota>`.
- To prevent specific transactions from being billed use the `transactionSuccess` monetization variable (see the capture monetization data page).
- Attach policies to the proxy with the Apigee UI or the API; use Debug to monitor the authentication, MonetizationLimitsCheck and Quota policies.
- Corrected from the official docs: the source's Quota sample sets `<StartTime>2021-01-01 12:00:00</StartTime>` without a `type` attribute, so the policy uses the `default` type. The Quota policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy, retrieved 2026-11-30) says, for the `StartTimeNotSupported` deployment error, "The `<StartTime>` element is supported only for the `calendar` quota type." The sample adds `type="calendar"`; to keep a non-calendar quota, remove `<StartTime>` instead.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monetization-overview.md](./monetization-overview.md)
- [capture-monetization-data.md](./capture-monetization-data.md)
- [create-api-products.md](./create-api-products.md)
