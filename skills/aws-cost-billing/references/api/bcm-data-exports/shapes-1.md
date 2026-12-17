---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json
---

# AWS Billing and Cost Management Data Exports data types (bcm-data-exports)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bcm-data-exports`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json#L1385-L1395 (shape `FrequencyOption`, lines 1385-1395 of the model file, verbatim):

```json
    "com.amazonaws.bcmdataexports#FrequencyOption": {
      "type": "enum",
      "members": {
        "SYNCHRONOUS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SYNCHRONOUS"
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
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### Column

- Kind: structure
- Includes basic information for a data column such as its description, name, and type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..1024; pattern `^[\S\s]*$` | The column name. |
| `Type` | string | no | length 0..1024; pattern `^[\S\s]*$` | The kind of data a column stores. |
| `Description` | string | no | length 0..1024; pattern `^[\S\s]*$` | The description for a column. |

### CompressionOption

- Kind: enum

| Value | Description |
|---|---|
| `GZIP` |  |
| `PARQUET` |  |
| `ZIP` |  |

### DataQuery

- Kind: structure
- The SQL query of column selections and row filters from the data table you want.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryStatement` | string | yes | length 1..36000; pattern `^[\S\s]*$` | The query statement. |
| `TableConfigurations` | map<string, map<string, string>> | no |  | The table configuration. |

### DestinationConfigurations

- Kind: structure
- The destinations used for data exports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Destination` | [S3Destination](shapes-1.md#s3destination) | yes |  | An object that describes the destination of the data exports file. |

### ExecutionReference

- Kind: structure
- The reference for the data export update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionId` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The ID for this specific execution. |
| `ExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The status of this specific execution. |

### ExecutionStatus

- Kind: structure
- The status of the execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [ExecutionStatusCode](shapes-1.md#executionstatuscode) | no |  | The code for the status of the execution. |
| `StatusReason` | [ExecutionStatusReason](shapes-1.md#executionstatusreason) | no |  | The reason for the failed status. |
| `CreatedAt` | timestamp | no |  | The time when the execution was created. |
| `CompletedAt` | timestamp | no |  | The time when the execution was completed. |
| `LastUpdatedAt` | timestamp | no |  | The time when the execution was last updated. |

### ExecutionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `INITIATION_IN_PROCESS` |  |
| `QUERY_QUEUED` |  |
| `QUERY_IN_PROCESS` |  |
| `QUERY_FAILURE` |  |
| `DELIVERY_IN_PROCESS` |  |
| `DELIVERY_SUCCESS` |  |
| `DELIVERY_FAILURE` |  |

### ExecutionStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `INSUFFICIENT_PERMISSION` |  |
| `BILL_OWNER_CHANGED` |  |
| `INTERNAL_FAILURE` |  |
| `DEPRECATED` |  |

### Export

- Kind: structure
- The details that are available for an export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |
| `Name` | string | yes | length 1..128; pattern `^[0-9A-Za-z\-_]+$` | The name of this specific data export. |
| `Description` | string | no | length 0..1024; pattern `^[\S\s]*$` | The description for this specific data export. |
| `DataQuery` | [DataQuery](shapes-1.md#dataquery) | yes |  | The data query for this specific data export. |
| `DestinationConfigurations` | [DestinationConfigurations](shapes-1.md#destinationconfigurations) | yes |  | The destination configuration for this specific data export. |
| `RefreshCadence` | [RefreshCadence](shapes-1.md#refreshcadence) | yes |  | The cadence for Amazon Web Services to update the export in your S3 bucket. |

### ExportReference

- Kind: structure
- The reference details for a given export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(bcm-data-exports):[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) for this export. |
| `ExportName` | string | yes | length 1..128; pattern `^[0-9A-Za-z\-_]+$` | The name of this specific data export. |
| `ExportStatus` | [ExportStatus](shapes-1.md#exportstatus) | yes |  | The status of this specific data export. |

### ExportStatus

- Kind: structure
- The status of the data export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [ExportStatusCode](shapes-1.md#exportstatuscode) | no |  | The status code for the request. |
| `StatusReason` | [ExecutionStatusReason](shapes-1.md#executionstatusreason) | no |  | The description for the status code. |
| `CreatedAt` | timestamp | no |  | The timestamp of when the export was created. |
| `LastUpdatedAt` | timestamp | no |  | The timestamp of when the export was updated. |
| `LastRefreshedAt` | timestamp | no |  | The timestamp of when the export was last generated. |

### ExportStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |

### FormatOption

- Kind: enum

| Value | Description |
|---|---|
| `TEXT_OR_CSV` |  |
| `PARQUET` |  |

### FrequencyOption

- Kind: enum

| Value | Description |
|---|---|
| `SYNCHRONOUS` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An error on the server occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |

### OverwriteOption

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_NEW_REPORT` |  |
| `OVERWRITE_REPORT` |  |

### RefreshCadence

- Kind: structure
- The cadence for Amazon Web Services to update the data export in your S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Frequency` | [FrequencyOption](shapes-1.md#frequencyoption) | yes |  | The frequency that data exports are updated. The export refreshes each time the source data updates, up to three times daily. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified Amazon Resource Name (ARN) in the request doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |
| `ResourceId` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The identifier of the resource that was not found. |
| `ResourceType` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The type of the resource that was not found. |

### ResourceTag

- Kind: structure
- The tag structure that contains a tag key and value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key that's associated with the tag. |
| `Value` | string | yes | length 0..256 | The value that's associated with the tag. |

### S3Destination

- Kind: structure
- Describes the destination Amazon Simple Storage Service (Amazon S3) bucket name and object keys of a data exports file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The name of the Amazon S3 bucket used as the destination of a data export file. |
| `S3BucketOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the S3 bucket used as the destination for the data export. |
| `S3Prefix` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The S3 path prefix you want prepended to the name of your data export. |
| `S3Region` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The S3 bucket Region. |
| `S3OutputConfigurations` | [S3OutputConfigurations](shapes-1.md#s3outputconfigurations) | yes |  | The output configuration for the data export. |

### S3OutputConfigurations

- Kind: structure
- The compression type, file format, and overwrite preference for the data export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputType` | [S3OutputType](shapes-1.md#s3outputtype) | yes |  | The output type for the data export. |
| `Format` | [FormatOption](shapes-1.md#formatoption) | yes |  | The file format for the data export. |
| `Compression` | [CompressionOption](shapes-1.md#compressionoption) | yes |  | The compression type for the data export. |
| `Overwrite` | [OverwriteOption](shapes-1.md#overwriteoption) | yes |  | The rule to follow when generating a version of the data export file. You have the choice to overwrite the previous version or to be delivered in addition to the previous versions. Overwriting exports can save on Amazon S3 storage costs. Creating new export versions allows you to track the changes in cost and usage data over time. |

### S3OutputType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `ATHENA` |  |
| `REDSHIFT` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You've reached the limit on the number of resources you can create, or exceeded the size of an individual resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |
| `ResourceId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The identifier of the resource that exceeded quota. |
| `ResourceType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The type of the resource that exceeded quota. |
| `QuotaCode` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The quota code that was exceeded. |
| `ServiceCode` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The service code that exceeded quota. It will always be “AWSBillingAndCostManagementDataExports”. |

### Table

- Kind: structure
- The details for the data export table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 0..1024; pattern `^[\S\s]*$` | The name of the table. |
| `Description` | string | no | length 0..1024; pattern `^[\S\s]*$` | The description for the table. |
| `TableProperties` | list<[TablePropertyDescription](shapes-1.md#tablepropertydescription)> | no |  | The properties for the table. |

### TablePropertyDescription

- Kind: structure
- The properties for the data export table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..1024; pattern `^[\S\s]*$` | The name of the table. |
| `ValidValues` | list<string> | no |  | The valid values for the table. |
| `DefaultValue` | string | no | length 0..1024; pattern `^[\S\s]*$` | The default value for the table. |
| `Description` | string | no | length 0..1024; pattern `^[\S\s]*$` | The description for the table. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |
| `QuotaCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The quota code that exceeded the throttling limit. |
| `ServiceCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The service code that exceeded the throttling limit. It will always be “AWSBillingAndCostManagementDataExports”. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the validation exception. |
| `Fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of fields that are invalid. |

### ValidationExceptionField

- Kind: structure
- The input failed to meet the constraints specified by the Amazon Web Services service in a specified field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The field name where the invalid entry was detected. |
| `Message` | string | yes | length 0..1024; pattern `^[\S\s]*$` | A message with the reason for the validation exception error. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
