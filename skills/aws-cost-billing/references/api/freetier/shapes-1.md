---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/freetier/service/2023-09-07/freetier-2023-09-07.json
---

# AWS Free Tier data types (freetier)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `freetier`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/freetier/service/2023-09-07/freetier-2023-09-07.json#L980-L990 (shape `CurrencyCode`, lines 980-990 of the model file, verbatim):

```json
    "com.amazonaws.freetier#CurrencyCode": {
      "type": "enum",
      "members": {
        "USD": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "USD"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### AccountPlanStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `ACTIVE` |  |
| `EXPIRED` |  |

### AccountPlanType

- Kind: enum

| Value | Description |
|---|---|
| `FREE` |  |
| `PAID` |  |

### ActivityReward

- Kind: union
- The summary of the rewards granted as a result of activities completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credit` | [MonetaryAmount](shapes-1.md#monetaryamount) | no |  | The credits gained by activity rewards. |

### ActivityStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `EXPIRING` |  |

### ActivitySummary

- Kind: structure
- The summary of activities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityId` | string | yes | length 32..32; pattern `^[a-zA-Z0-9]+$` | A unique identifier that identifies the activity. |
| `title` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The title of the activity. |
| `reward` | [ActivityReward](shapes-1.md#activityreward) | yes |  | The reward for the activity. |
| `status` | [ActivityStatus](shapes-1.md#activitystatus) | yes |  | The current status of the activity. |

### CurrencyCode

- Kind: enum

| Value | Description |
|---|---|
| `USD` |  |

### Dimension

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE` |  |
| `OPERATION` |  |
| `USAGE_TYPE` |  |
| `REGION` |  |
| `FREE_TIER_TYPE` |  |
| `DESCRIPTION` |  |
| `USAGE_PERCENTAGE` |  |

### DimensionValues

- Kind: structure
- Contains the specifications for the filters to use for your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [Dimension](shapes-1.md#dimension) | yes |  | The name of the dimension that you want to filter on. |
| `Values` | list<string> | yes | length 1.. | The metadata values you can specify to filter upon, so that the results all match at least one of the specified values. |
| `MatchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | yes |  | The match options that you can use to filter your results. You can specify only one of these values in the array. |

### Expression

- Kind: structure
- Use `Expression` to filter in the `GetFreeTierUsage` API operation.<br>You can use the following patterns:<br>- Simple dimension values (`Dimensions` root operator)<br>- Complex expressions with logical operators (`AND`, `NOT`, and `OR` root operators).<br>For simple dimension values, you can set the dimension name, values, and match type for the filters that you plan to use.<br>Example for simple dimension values<br>You can filter to match exactly for `REGION==us-east-1 OR REGION==us-west-1`.<br>The corresponding `Expression` appears like the following: `{ "Dimensions": { "Key": "REGION", "Values": [ "us-east-1", "us-west-1" ], "MatchOptions": ["EQUALS"] } }`<br>As shown in the previous example, lists of dimension values are combined with `OR` when you apply the filter.<br>For complex expressions with logical operators, you can have nested expressions to use the logical operators and specify advanced filtering.<br>Example for complex expressions with logical operators<br>You can filter by `((REGION == us-east-1 OR REGION == us-west-1) OR (SERVICE CONTAINS AWSLambda)) AND (USAGE_TYPE !CONTAINS DataTransfer)`.<br>The corresponding `Expression` appears like the following: `{ "And": [ {"Or": [ {"Dimensions": { "Key": "REGION", "Values": [ "us-east-1", "us-west-1" ], "MatchOptions": ["EQUALS"] }}, {"Dimensions": { "Key": "SERVICE", "Values": ["AWSLambda"], "MatchOptions": ["CONTAINS"] } } ]}, {"Not": {"Dimensions": { "Key": "USAGE_TYPE", "Values": ["DataTransfer"], "MatchOptions": ["CONTAINS"] }}} ] }`<br>In the following Contents, you must specify exactly one of the following root operators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Or` | list<[Expression](shapes-1.md#expression)> | no |  | Return results that match any of the `Expressions` that you specified. in the array. |
| `And` | list<[Expression](shapes-1.md#expression)> | no |  | Return results that match all `Expressions` that you specified in the array. |
| `Not` | [Expression](shapes-1.md#expression) | no |  | Return results that don’t match the `Expression` that you specified. |
| `Dimensions` | [DimensionValues](shapes-1.md#dimensionvalues) | no |  | The specific dimension, values, and match type to filter objects with. |

### FreeTierUsage

- Kind: structure
- Consists of a Amazon Web Services Free Tier offer’s metadata and your data usage for the offer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | no | length 0..1024; pattern `^[\S\s]*$` | The name of the Amazon Web Services service providing the Free Tier offer. For example, this can be Amazon Elastic Compute Cloud. |
| `operation` | string | no | length 0..1024; pattern `^[\S\s]*$` | Describes `usageType` more granularly with the specific Amazon Web Services service API operation. For example, this can be the `RunInstances` API operation for Amazon Elastic Compute Cloud. |
| `usageType` | string | no | length 0..1024; pattern `^[\S\s]*$` | Describes the usage details of the offer. For example, this might be `Global-BoxUsage:freetrial`. |
| `region` | string | no | length 0..1024; pattern `^[\S\s]*$` | Describes the Amazon Web Services Region for which this offer is applicable |
| `actualUsageAmount` | double | no | model default `0` | Describes the actual usage accrued month-to-day (MTD) that you've used so far. |
| `forecastedUsageAmount` | double | no | model default `0` | Describes the forecasted usage by the month that you're expected to use. |
| `limit` | double | no | model default `0` | Describes the maximum usage allowed in Free Tier. |
| `unit` | string | no | length 0..1024; pattern `^[\S\s]*$` | Describes the unit of the `usageType`, such as `Hrs`. |
| `description` | string | no | length 0..1024; pattern `^[\S\s]*$` | The description of the Free Tier offer. |
| `freeTierType` | string | no | length 0..1024; pattern `^[\S\s]*$` | Describes the type of the Free Tier offer. For example, the offer can be `"12 Months Free"`, `"Always Free"`, and `"Free Trial"`. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred during the processing of your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### LanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |
| `en-GB` |  |
| `id-ID` |  |
| `de-DE` |  |
| `es-ES` |  |
| `fr-FR` |  |
| `ja-JP` |  |
| `it-IT` |  |
| `pt-PT` |  |
| `ko-KR` |  |
| `zh-CN` |  |
| `zh-TW` |  |
| `tr-TR` |  |

### MatchOption

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |
| `GREATER_THAN_OR_EQUAL` |  |

### MonetaryAmount

- Kind: structure
- The monetary amount of the credit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | double | yes | model default `0` | The aggregated monetary amount of credits earned. |
| `unit` | [CurrencyCode](shapes-1.md#currencycode) | yes |  | The unit that the monetary amount is given in. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the requested resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/freetier/service/2023-09-07/freetier-2023-09-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
