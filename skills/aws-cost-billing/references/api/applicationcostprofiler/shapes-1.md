---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/applicationcostprofiler/service/2020-09-10/applicationcostprofiler-2020-09-10.json
---

# AWS Application Cost Profiler data types (applicationcostprofiler)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `applicationcostprofiler`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/applicationcostprofiler/service/2020-09-10/applicationcostprofiler-2020-09-10.json#L844-L856 (shape `AccessDeniedException`, lines 844-856 of the model file, verbatim):

```json
    "com.amazonaws.applicationcostprofiler#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.applicationcostprofiler#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have permission to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Format

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `PARQUET` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReportDefinition

- Kind: structure
- The configuration of a report in AWS Application Cost Profiler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | no | length 1..255; pattern `^[0-9A-Za-z\.\-_]+$` | The ID of the report. |
| `reportDescription` | string | no | length 1..1024; pattern `\S` | Description of the report |
| `reportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | no |  | The cadence at which the report is generated. |
| `format` | [Format](shapes-1.md#format) | no |  | The format used for the generated reports. |
| `destinationS3Location` | [S3Location](shapes-1.md#s3location) | no |  | The location in Amazon Simple Storage Service (Amazon S3) the reports should be saved to. |
| `createdAt` | timestamp | no |  | Timestamp (milliseconds) when this report definition was created. |
| `lastUpdatedAt` | timestamp | no |  | Timestamp (milliseconds) when this report definition was last updated. |

### ReportFrequency

- Kind: enum

| Value | Description |
|---|---|
| `MONTHLY` |  |
| `DAILY` |  |
| `ALL` |  |

### S3BucketRegion

- Kind: enum

| Value | Description |
|---|---|
| `ap-east-1` |  |
| `me-south-1` |  |
| `eu-south-1` |  |
| `af-south-1` |  |

### S3Location

- Kind: structure
- Represents the Amazon Simple Storage Service (Amazon S3) location where AWS Application Cost Profiler reports are generated and then written to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^(?=^.{3,63}$)(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)$` | Name of the S3 bucket. |
| `prefix` | string | yes | length 1..512; pattern `\S` | Prefix for the location to write to. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Your request exceeds one or more of the service quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceS3Location

- Kind: structure
- Represents the Amazon Simple Storage Service (Amazon S3) location where usage data is read from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^(?=^.{3,63}$)(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)$` | Name of the bucket. |
| `key` | string | yes | length 1..512; pattern `\S` | Key of the object. |
| `region` | [S3BucketRegion](shapes-1.md#s3bucketregion) | no |  | Region of the bucket. Only required for Regions that are disabled by default. For more infomration about Regions that are disabled by default, see [Enabling a Region](https://docs.aws.amazon.com/general/latest/gr/rande-manage.html#rande-manage-enable) in the AWS General Reference guide. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The calls to AWS Application Cost Profiler API are throttled. The request was denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints for the API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/applicationcostprofiler/service/2020-09-10/applicationcostprofiler-2020-09-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
