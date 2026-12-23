# Get Price Tiers for an App Submission

Microsoft Store submission API method that returns the legacy price tiers and market-specific retail prices for an existing app submission. It is read-only and applies to legacy pricing only: it does not change prices or add support for Pricing Version 2, free-form prices, or scheduled sales.

## Signature / Usage

`GET https://manage.devcenter.microsoft.com/v1.0/my/applications/{applicationId}/submissions/{submissionId}/priceTiers`

```http
GET https://manage.devcenter.microsoft.com/v1.0/my/applications/{applicationId}/submissions/{submissionId}/priceTiers?markets=US HTTP/1.1
Authorization: Bearer <your access token>
```

Abbreviated response (amounts are illustrative, not a price guarantee):

```json
{
  "domainDataVersion": 1,
  "isAdvancedPricingModel": true,
  "markets": [
    {
      "marketCode": "US",
      "currencyCode": "USD"
    }
  ],
  "tiers": [
    {
      "tierId": 0,
      "priceId": "Free",
      "retailPrices": {
        "US": 0.0
      }
    },
    {
      "tierId": 1012,
      "priceId": "Tier1012",
      "retailPrices": {
        "US": 0.99
      }
    }
  ]
}
```

## Options / Props

| Name | Type | Description |
|---|---|---|
| `Authorization` (header) | string | Required. Microsoft Entra ID access token as `Bearer <token>` |
| `applicationId` | string | Required. Store ID of the app |
| `submissionId` | string | Required. ID of the submission whose price table you want |
| `markets` (query) | string | Optional. Comma-separated market codes (`US,GB,IN`) or repeated parameter; omit for all valid markets |
| `domainDataVersion` | integer | Version of the price table associated with the submission |
| `isAdvancedPricingModel` | boolean | Read-only; whether the submission uses advanced legacy price tiers (not Pricing Version 2) |
| `markets[]` | array | `marketCode` and `currencyCode` of each selected market |
| `tiers[].tierId` | integer | Numeric identifier of the tier (not its Partner Center label); free tier is `0` |
| `tiers[].priceId` | string or null | Price identifier such as `Free` or `Tier1012`; do not select a row with a null or omitted value |
| `tiers[].retailPrices` | object | Market code to numeric retail price; a missing market means no price is available, not zero |

| Error code | Description |
|---|---|
| 400 | Submission ID is zero or negative, or the market filter has an empty or unsupported code |
| 401 | Request is not authenticated |
| 403 | No permission to access the app or developer account |
| 404 | Submission not found, or malformed / out-of-range submission ID |
| 500 | The price table could not be retrieved |

## Notes

- Market codes are case-insensitive; surrounding whitespace is trimmed and duplicates ignored. Both `markets` and each tier's `retailPrices` contain only the selected markets. Unknown or empty codes, including `markets=` or a trailing comma, return HTTP 400. The method has no request body.
- Markets that share a currency can have different prices: select by market code, not currency code.
- Copy a non-null `priceId` into `pricing.priceId` (base price) or `pricing.marketSpecificPricings` (per market), preserve the rest of the submission data, then update and commit the submission. Use the returned `priceId` instead of constructing one from `tierId`, a label, or an amount.
- Source: https://learn.microsoft.com/en-us/windows/uwp/monetize/get-price-tiers-for-an-app-submission (ms.date 2026-11-09, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Submission API MSIX](./submission-api-msix.md)
- [Pricing and Availability](./pricing-and-availability.md)
