---
source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/capture-monetization-data
---

# Capture monetization data

Apigee uses predefined monetization variables for rating, calculating revenue share and analytics. You assign request or response values to them with the DataCapture policy. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### currency

Assigns the value of the `booking[0].currency` JSON element in the response:

```xml
<Capture>
  <Collect>
    <Source>response</Source>
    <JSONPayload>
      <JSONPath>booking[0].currency</JSONPath>
    </JSONPayload>
  </Collect>
  <DataCollector scope="monetization">currency</DataCollector>
</Capture>
```

### perUnitPriceMultiplier

Assigns the value of the `booking[0].factor` JSON element in the response:

```xml
<Capture>
  <Collect>
    <Source>response</Source>
    <JSONPayload>
      <JSONPath>booking[0].factor</JSONPath>
    </JSONPayload>
  </Collect>
  <DataCollector scope="monetization">perUnitPriceMultiplier</DataCollector>
</Capture>
```

### revShareGrossPrice

Assigns the value of the `minPrice` response header:

```xml
<Capture>
  <Collect>
    <Source>response</Source>
    <Header name="minPrice">
      <Pattern ignoreCase="true">{$}</Pattern>
    </Header>
  </Collect>
  <DataCollector scope="monetization">revShareGrossPrice</DataCollector>
</Capture>
```

### transactionSuccess

Assigns the value of the `bookingStatus` response header:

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

### Monetization variables

| Monetization variable | Data type | Description |
|---|---|---|
| `currency` | String | Currency for calculating the revenue from a transaction. |
| `perUnitPriceMultiplier` | Float | Factor by which the per-transaction cost (rate plan "Consumption-based fees") is multiplied. Applied only if the transaction is monetizable: `transactionSuccess` is `true`, or `transactionSuccess` is `NULL` and `message.status.code` is `2xx`. |
| `revShareGrossPrice` | Float | Revenue of the transaction for calculating the app developer's or AppGroup's share; calculated only if revenue sharing is enabled in the rate plan. |
| `transactionSuccess` | boolean | `true` monetizes the transaction, `false` does not. If not specified, the transaction is monetized based on `message.status.code`: not monetized if the response status code is NULL or >=300, monetized for all other codes. If the value is anything other than a boolean, the DataCapture policy evaluates the `mint.tx_success_result` variable to `false`. |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- The variable names are predefined: you cannot create, edit or delete them, you cannot use other names, and they are case sensitive. They are not visible on the Admin > Data Collectors page and not listed by the `organizations.datacollectors.list` API.
- To override monetization variables, capture them with the DataCapture policy.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/capture-monetization-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monetization-overview.md](./monetization-overview.md)
- [enforce-monetization-limits.md](./enforce-monetization-limits.md)
