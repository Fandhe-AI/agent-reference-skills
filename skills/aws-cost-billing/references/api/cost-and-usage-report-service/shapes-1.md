---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-and-usage-report-service/service/2017-01-06/cost-and-usage-report-service-2017-01-06.json
---

# AWS Cost and Usage Report Service data types (cost-and-usage-report-service)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cost-and-usage-report-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-and-usage-report-service/service/2017-01-06/cost-and-usage-report-service-2017-01-06.json#L1281-L1292 (shape `DuplicateReportNameException`, lines 1281-1292 of the model file, verbatim):

```json
    "com.amazonaws.costandusagereportservice#DuplicateReportNameException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.costandusagereportservice#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A report with the specified name already exists in the account. Specify a different report name.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AWSRegion

- Kind: enum
- The region of the S3 bucket that Amazon Web Services delivers the report into.

| Value | Description |
|---|---|
| `af-south-1` |  |
| `ap-east-1` |  |
| `ap-south-1` |  |
| `ap-south-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-northeast-3` |  |
| `ca-central-1` |  |
| `eu-central-1` |  |
| `eu-central-2` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `eu-north-1` |  |
| `eu-south-1` |  |
| `eu-south-2` |  |
| `me-central-1` |  |
| `me-south-1` |  |
| `sa-east-1` |  |
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `cn-north-1` |  |
| `cn-northwest-1` |  |

### AdditionalArtifact

- Kind: enum
- The types of manifest that you want Amazon Web Services to create for this report.

| Value | Description |
|---|---|
| `REDSHIFT` |  |
| `QUICKSIGHT` |  |
| `ATHENA` |  |

### CompressionFormat

- Kind: enum
- The compression format that Amazon Web Services uses for the report.

| Value | Description |
|---|---|
| `ZIP` |  |
| `GZIP` |  |
| `Parquet` |  |

### DuplicateReportNameException

- Kind: structure (error, client)
- A report with the specified name already exists in the account. Specify a different report name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalErrorException

- Kind: structure (error, server)
- An error on the server occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LastStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `ERROR_PERMISSIONS` |  |
| `ERROR_NO_BUCKET` |  |

### ReportDefinition

- Kind: structure
- The definition of Amazon Web Services Cost and Usage Report. You can specify the report name, time unit, report format, compression format, S3 bucket, additional artifacts, and schema elements in the definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportName` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()]+$` |  |
| `TimeUnit` | [TimeUnit](shapes-1.md#timeunit) | yes |  |  |
| `Format` | [ReportFormat](shapes-1.md#reportformat) | yes |  |  |
| `Compression` | [CompressionFormat](shapes-1.md#compressionformat) | yes |  |  |
| `AdditionalSchemaElements` | list<[SchemaElement](shapes-1.md#schemaelement)> | yes |  | A list of strings that indicate additional content that Amazon Web Services includes in the report, such as individual resource IDs. |
| `S3Bucket` | string | yes | length 0..256; pattern `^[A-Za-z0-9_\.\-]+$` |  |
| `S3Prefix` | string | yes | length 0..256; pattern `^[0-9A-Za-z!\-_.*\'()/]*$` |  |
| `S3Region` | [AWSRegion](shapes-1.md#awsregion) | yes |  |  |
| `AdditionalArtifacts` | list<[AdditionalArtifact](shapes-1.md#additionalartifact)> | no |  | A list of manifests that you want Amazon Web Services to create for this report. |
| `RefreshClosedReports` | boolean | no |  | Whether you want Amazon Web Services to update your reports after they have been finalized if Amazon Web Services detects charges related to previous months. These charges can include refunds, credits, or support fees. |
| `ReportVersioning` | [ReportVersioning](shapes-1.md#reportversioning) | no |  | Whether you want Amazon Web Services to overwrite the previous version of each report or to deliver the report in addition to the previous versions. |
| `BillingViewArn` | string | no | length 0..128; pattern `^(arn:aws(-cn)?:billing::[0-9]{12}:billingview/)?[a-zA-Z0-9_\+=\.\-@].{1,30}$` | The Amazon resource name of the billing view. The `BillingViewArn` is needed to create Amazon Web Services Cost and Usage Report for each billing group maintained in the Amazon Web Services Billing Conductor service. The `BillingViewArn` for a billing group can be constructed as: `arn:aws:billing::payer-account-id:billingview/billing-group-primary-account-id` |
| `ReportStatus` | [ReportStatus](shapes-1.md#reportstatus) | no |  | The status of the report. |

### ReportFormat

- Kind: enum
- The format that Amazon Web Services saves the report in.

| Value | Description |
|---|---|
| `textORcsv` |  |
| `Parquet` |  |

### ReportLimitReachedException

- Kind: structure (error, client)
- This account already has five reports defined. To define a new report, you must delete an existing report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ReportStatus

- Kind: structure
- A two element dictionary with a `lastDelivery` and `lastStatus` key whose values describe the date and status of the last delivered report for a particular report definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastDelivery` | string | no | length 16..20; pattern `^[0-9]{8}[T][0-9]{6}([Z]\|[+-][0-9]{4})$` | A timestamp that gives the date of a report delivery. |
| `lastStatus` | [LastStatus](shapes-1.md#laststatus) | no |  | An enum that gives the status of a report delivery. |

### ReportVersioning

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_NEW_REPORT` |  |
| `OVERWRITE_REPORT` |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified report (`ReportName`) in the request doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SchemaElement

- Kind: enum
- Whether or not Amazon Web Services includes resource IDs in the report.

| Value | Description |
|---|---|
| `RESOURCES` |  |
| `SPLIT_COST_ALLOCATION_DATA` |  |
| `MANUAL_DISCOUNT_COMPATIBILITY` |  |

### Tag

- Kind: structure
- Describes a tag. A tag is a key-value pair. You can add up to 50 tags to a report definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `.*` | The key of the tag. Tag keys are case sensitive. Each report definition can only have up to one tag with the same key. If you try to add an existing tag with the same key, the existing tag value will be updated to the new value. |
| `Value` | string | yes | length 0..256; pattern `.*` | The value of the tag. Tag values are case-sensitive. This can be an empty string. |

### TimeUnit

- Kind: enum
- The length of time covered by the report.

| Value | Description |
|---|---|
| `HOURLY` |  |
| `DAILY` |  |
| `MONTHLY` |  |

### ValidationException

- Kind: structure (error, client)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-and-usage-report-service/service/2017-01-06/cost-and-usage-report-service-2017-01-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
