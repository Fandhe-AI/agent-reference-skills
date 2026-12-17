---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json
---

# AWS Savings Plans data types (savingsplans)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `savingsplans`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json#L2344-L2360 (shape `SavingsPlanOfferingFilterAttribute`, lines 2344-2360 of the model file, verbatim):

```json
    "com.amazonaws.savingsplans#SavingsPlanOfferingFilterAttribute": {
      "type": "enum",
      "members": {
        "region": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "region"
          }
        },
        "instanceFamily": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "instanceFamily"
          }
        }
      }
    },
```

## Options / Props

### CurrencyCode

- Kind: enum

| Value | Description |
|---|---|
| `CNY` |  |
| `USD` |  |
| `EUR` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ParentSavingsPlanOffering

- Kind: structure
- Information about a Savings Plan offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | no | pattern `^[a-f0-9]+(-[a-f0-9]+)*$` | The ID of the offering. |
| `paymentOption` | [SavingsPlanPaymentOption](shapes-1.md#savingsplanpaymentoption) | no |  | The payment option. |
| `planType` | [SavingsPlanType](shapes-1.md#savingsplantype) | no |  | The plan type. |
| `durationSeconds` | long | no | range 0..; model default `0` | The duration, in seconds. |
| `currency` | [CurrencyCode](shapes-1.md#currencycode) | no |  | The currency. |
| `planDescription` | string | no | pattern `^[a-zA-Z0-9_\- ]+$` | The description. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SavingsPlan

- Kind: structure
- Information about a Savings Plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | no |  | The ID of the offering. |
| `savingsPlanId` | string | no |  | The ID of the Savings Plan. |
| `savingsPlanArn` | string | no | pattern `^arn:aws:[a-z]+:([a-z]{2}-[a-z]+-\d{1}\|):(\d{12}):savingsplan\/([0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of the Savings Plan. |
| `description` | string | no |  | The description. |
| `start` | string | no |  | The start time. |
| `end` | string | no |  | The end time. |
| `state` | [SavingsPlanState](shapes-1.md#savingsplanstate) | no |  | The current state. |
| `region` | string | no |  | The Amazon Web Services Region. |
| `ec2InstanceFamily` | string | no |  | The EC2 instance family. |
| `savingsPlanType` | [SavingsPlanType](shapes-1.md#savingsplantype) | no |  | The plan type. |
| `paymentOption` | [SavingsPlanPaymentOption](shapes-1.md#savingsplanpaymentoption) | no |  | The payment option. |
| `productTypes` | list<[SavingsPlanProductType](shapes-1.md#savingsplanproducttype)> | no |  | The product types. |
| `currency` | [CurrencyCode](shapes-1.md#currencycode) | no |  | The currency. |
| `commitment` | string | no |  | The hourly commitment amount in the specified currency. |
| `upfrontPaymentAmount` | string | no |  | The up-front payment amount. |
| `recurringPaymentAmount` | string | no |  | The recurring payment amount. |
| `termDurationInSeconds` | long | no | model default `0` | The duration of the term, in seconds. |
| `tags` | map<string, string> | no |  | One or more tags. |
| `returnableUntil` | string | no |  | The time until when a return for the Savings Plan can be requested. If the Savings Plan is not returnable, the field reflects the Savings Plans start time. |

### SavingsPlanFilter

- Kind: structure
- Information about a Savings Plan filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SavingsPlansFilterName](shapes-1.md#savingsplansfiltername) | no |  | The filter name. |
| `values` | list<string> | no |  | The filter value. |

### SavingsPlanOffering

- Kind: structure
- Information about a Savings Plan offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | no | pattern `^[a-f0-9]+(-[a-f0-9]+)*$` | The ID of the offering. |
| `productTypes` | list<[SavingsPlanProductType](shapes-1.md#savingsplanproducttype)> | no |  | The product type. |
| `planType` | [SavingsPlanType](shapes-1.md#savingsplantype) | no |  | The plan type. |
| `description` | string | no | pattern `^[a-zA-Z0-9_\- ]+$` | The description. |
| `paymentOption` | [SavingsPlanPaymentOption](shapes-1.md#savingsplanpaymentoption) | no |  | The payment option. |
| `durationSeconds` | long | no | range 0..; model default `0` | The duration, in seconds. |
| `currency` | [CurrencyCode](shapes-1.md#currencycode) | no |  | The currency. |
| `serviceCode` | string | no | length 0..255; pattern `^[a-zA-Z]+$` | The service. |
| `usageType` | string | no | length 0..255; pattern `^[a-zA-Z0-9_ \/.:-]+$` | The usage details of the line item in the billing report. |
| `operation` | string | no | length 0..255; pattern `^[a-zA-Z0-9_ \/.:-]*$` | The specific Amazon Web Services operation for the line item in the billing report. |
| `properties` | list<[SavingsPlanOfferingProperty](shapes-1.md#savingsplanofferingproperty)> | no |  | The properties. |

### SavingsPlanOfferingFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `instanceFamily` |  |

### SavingsPlanOfferingFilterElement

- Kind: structure
- Information about a Savings Plan offering filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SavingsPlanOfferingFilterAttribute](shapes-1.md#savingsplanofferingfilterattribute) | no |  | The filter name. |
| `values` | list<string> | no |  | The filter values. |

### SavingsPlanOfferingProperty

- Kind: structure
- Information about a Savings Plan offering property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SavingsPlanOfferingPropertyKey](shapes-1.md#savingsplanofferingpropertykey) | no |  | The property name. |
| `value` | string | no | pattern `^[a-zA-Z0-9_ \/.\:\-\(\)]+$` | The property value. |

### SavingsPlanOfferingPropertyKey

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `instanceFamily` |  |

### SavingsPlanOfferingRate

- Kind: structure
- Information about a Savings Plan offering rate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsPlanOffering` | [ParentSavingsPlanOffering](shapes-1.md#parentsavingsplanoffering) | no |  | The Savings Plan offering. |
| `rate` | string | no |  | The Savings Plan rate. |
| `unit` | [SavingsPlanRateUnit](shapes-1.md#savingsplanrateunit) | no |  | The unit. |
| `productType` | [SavingsPlanProductType](shapes-1.md#savingsplanproducttype) | no |  | The product type. |
| `serviceCode` | [SavingsPlanRateServiceCode](shapes-1.md#savingsplanrateservicecode) | no |  | The service. |
| `usageType` | string | no | length 0..255; pattern `^[a-zA-Z0-9_ \/.:-]+$` | The usage details of the line item in the billing report. |
| `operation` | string | no | length 0..255; pattern `^[a-zA-Z0-9_ \/.:-]*$` | The specific Amazon Web Services operation for the line item in the billing report. |
| `properties` | list<[SavingsPlanOfferingRateProperty](shapes-1.md#savingsplanofferingrateproperty)> | no |  | The properties. |

### SavingsPlanOfferingRateFilterElement

- Kind: structure
- Information about a Savings Plan offering rate filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SavingsPlanRateFilterAttribute](shapes-1.md#savingsplanratefilterattribute) | no |  | The filter name. |
| `values` | list<string> | no |  | The filter values. |

### SavingsPlanOfferingRateProperty

- Kind: structure
- Information about a Savings Plan offering rate property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^[a-zA-Z0-9_ \/.\:\-\(\)]+$` | The property name. |
| `value` | string | no | pattern `^[a-zA-Z0-9_ \/.\:\-\(\)]+$` | The property value. |

### SavingsPlanPaymentOption

- Kind: enum

| Value | Description |
|---|---|
| `All Upfront` |  |
| `Partial Upfront` |  |
| `No Upfront` |  |

### SavingsPlanProductType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `Fargate` |  |
| `Lambda` |  |
| `SageMaker` |  |
| `RDS` |  |
| `DSQL` |  |
| `DynamoDB` |  |
| `ElastiCache` |  |
| `DocDB` |  |
| `Neptune` |  |
| `Timestream` |  |
| `Keyspaces` |  |
| `DMS` |  |
| `OpenSearch` |  |

### SavingsPlanRate

- Kind: structure
- Information about a Savings Plan rate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rate` | string | no |  | The rate. |
| `currency` | [CurrencyCode](shapes-1.md#currencycode) | no |  | The currency. |
| `unit` | [SavingsPlanRateUnit](shapes-1.md#savingsplanrateunit) | no |  | The unit. |
| `productType` | [SavingsPlanProductType](shapes-1.md#savingsplanproducttype) | no |  | The product type. |
| `serviceCode` | [SavingsPlanRateServiceCode](shapes-1.md#savingsplanrateservicecode) | no |  | The service. |
| `usageType` | string | no | length 0..255; pattern `^[a-zA-Z0-9_ \/.:-]+$` | The usage details of the line item in the billing report. |
| `operation` | string | no | length 0..255; pattern `^[a-zA-Z0-9_ \/.:-]*$` | The specific Amazon Web Services operation for the line item in the billing report. |
| `properties` | list<[SavingsPlanRateProperty](shapes-1.md#savingsplanrateproperty)> | no |  | The properties. |

### SavingsPlanRateFilter

- Kind: structure
- Information about a Savings Plan rate filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SavingsPlanRateFilterName](shapes-1.md#savingsplanratefiltername) | no |  | The filter name. |
| `values` | list<string> | no |  | The filter values. |

### SavingsPlanRateFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `instanceFamily` |  |
| `instanceType` |  |
| `productDescription` |  |
| `tenancy` |  |
| `productId` |  |

### SavingsPlanRateFilterName

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `instanceType` |  |
| `productDescription` |  |
| `tenancy` |  |
| `productType` |  |
| `serviceCode` |  |
| `usageType` |  |
| `operation` |  |

### SavingsPlanRateProperty

- Kind: structure
- Information about a Savings Plan rate property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SavingsPlanRatePropertyKey](shapes-1.md#savingsplanratepropertykey) | no |  | The property name. |
| `value` | string | no | pattern `^[a-zA-Z0-9_ \/.\:\-\(\)]+$` | The property value. |

### SavingsPlanRatePropertyKey

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `instanceType` |  |
| `instanceFamily` |  |
| `productDescription` |  |
| `tenancy` |  |

### SavingsPlanRateServiceCode

- Kind: enum

| Value | Description |
|---|---|
| `AmazonEC2` |  |
| `AmazonECS` |  |
| `AmazonEKS` |  |
| `AWSLambda` |  |
| `AmazonSageMaker` |  |
| `AmazonRDS` |  |
| `AuroraDSQL` |  |
| `AmazonDynamoDB` |  |
| `AmazonElastiCache` |  |
| `AmazonDocDB` |  |
| `AmazonNeptune` |  |
| `AmazonTimestream` |  |
| `AmazonMCS` |  |
| `AWSDatabaseMigrationSvc` |  |
| `AmazonES` |  |

### SavingsPlanRateUnit

- Kind: enum

| Value | Description |
|---|---|
| `Hrs` |  |
| `Lambda-GB-Second` |  |
| `Request` |  |
| `ACU-Hr` |  |
| `ReadRequestUnits` |  |
| `WriteRequestUnits` |  |
| `ReadCapacityUnit-Hrs` |  |
| `WriteCapacityUnit-Hrs` |  |
| `ReplicatedWriteRequestUnits` |  |
| `ReplicatedWriteCapacityUnit-Hrs` |  |
| `GB-Hours` |  |
| `DPU` |  |
| `ElastiCacheProcessingUnit` |  |
| `DCU-Hr` |  |
| `NCU-hr` |  |
| `OCU-hours` |  |
| `Jobs` |  |

### SavingsPlanState

- Kind: enum

| Value | Description |
|---|---|
| `payment-pending` |  |
| `payment-failed` |  |
| `active` |  |
| `retired` |  |
| `queued` |  |
| `queued-deleted` |  |
| `pending-return` |  |
| `returned` |  |

### SavingsPlanType

- Kind: enum

| Value | Description |
|---|---|
| `Compute` |  |
| `EC2Instance` |  |
| `SageMaker` |  |
| `Database` |  |

### SavingsPlansFilterName

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `ec2-instance-family` |  |
| `commitment` |  |
| `upfront` |  |
| `term` |  |
| `savings-plan-type` |  |
| `payment-option` |  |
| `start` |  |
| `end` |  |
| `instance-family` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A service quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- One of the input parameters is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
