---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-geospatial/service/2020-05-27/sagemaker-geospatial-2020-05-27.json
---

# Amazon SageMaker geospatial capabilities operations (sagemaker-geospatial)

## Signature / Usage

Operations of `sagemaker-geospatial` (sdkId `SageMaker Geospatial`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteEarthObservationJob`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /earth-observation-jobs/{Arn} HTTP/1.1
```

## Options / Props

### `DeleteEarthObservationJob`

- Use this operation to delete an Earth Observation job.
- HTTP: `DELETE /earth-observation-jobs/{Arn}` (success 200)
- CLI: `aws sagemaker-geospatial delete-earth-observation-job`
- boto3: `delete_earth_observation_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:DeleteEarthObservationJob`
- Idempotent

Request (`DeleteEarthObservationJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Earth Observation job being deleted. |

Response (`DeleteEarthObservationJobOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteVectorEnrichmentJob`

- Use this operation to delete a Vector Enrichment job.
- HTTP: `DELETE /vector-enrichment-jobs/{Arn}` (success 200)
- CLI: `aws sagemaker-geospatial delete-vector-enrichment-job`
- boto3: `delete_vector_enrichment_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:DeleteVectorEnrichmentJob`
- Idempotent

Request (`DeleteVectorEnrichmentJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Vector Enrichment job being deleted. |

Response (`DeleteVectorEnrichmentJobOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExportEarthObservationJob`

- Use this operation to export results of an Earth Observation job and optionally source images used as input to the EOJ to an Amazon S3 location.
- HTTP: `POST /export-earth-observation-job` (success 200)
- CLI: `aws sagemaker-geospatial export-earth-observation-job`
- boto3: `export_earth_observation_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:ExportEarthObservationJob`, `iam:PassRole`

Request (`ExportEarthObservationJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The input Amazon Resource Name (ARN) of the Earth Observation job being exported. |
| `ClientToken` | string | body | no | length 36..64 | A unique token that guarantees that the call to this API is idempotent. |
| `ExecutionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `OutputConfig` | [OutputConfigInput](shapes-1.md#outputconfiginput) | body | yes |  | An object containing information about the output file. |
| `ExportSourceImages` | boolean | body | no |  | The source images provided to the Earth Observation job being exported. |

Response (`ExportEarthObservationJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The output Amazon Resource Name (ARN) of the Earth Observation job being exported. |
| `CreationTime` | timestamp | body |  | The creation time. |
| `ExportStatus` | string | body |  | The status of the results of the Earth Observation job being exported. |
| `ExecutionRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `OutputConfig` | [OutputConfigInput](shapes-1.md#outputconfiginput) | body |  | An object containing information about the output file. |
| `ExportSourceImages` | boolean | body |  | The source images provided to the Earth Observation job being exported. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExportVectorEnrichmentJob`

- Use this operation to copy results of a Vector Enrichment job to an Amazon S3 location.
- HTTP: `POST /export-vector-enrichment-jobs` (success 200)
- CLI: `aws sagemaker-geospatial export-vector-enrichment-job`
- boto3: `export_vector_enrichment_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:ExportVectorEnrichmentJob`, `iam:PassRole`
- Read-only

Request (`ExportVectorEnrichmentJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Vector Enrichment job. |
| `ClientToken` | string | body | no | length 36..64 | A unique token that guarantees that the call to this API is idempotent. |
| `ExecutionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM rolewith permission to upload to the location in OutputConfig. |
| `OutputConfig` | [ExportVectorEnrichmentJobOutputConfig](shapes-1.md#exportvectorenrichmentjoboutputconfig) | body | yes |  | Output location information for exporting Vector Enrichment Job results. |

Response (`ExportVectorEnrichmentJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Vector Enrichment job being exported. |
| `CreationTime` | timestamp | body |  | The creation time. |
| `ExecutionRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role with permission to upload to the location in OutputConfig. |
| `ExportStatus` | string | body |  | The status of the results the Vector Enrichment job being exported. |
| `OutputConfig` | [ExportVectorEnrichmentJobOutputConfig](shapes-1.md#exportvectorenrichmentjoboutputconfig) | body |  | Output location information for exporting Vector Enrichment Job results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEarthObservationJob`

- Get the details for a previously initiated Earth Observation job.
- HTTP: `GET /earth-observation-jobs/{Arn}` (success 200)
- CLI: `aws sagemaker-geospatial get-earth-observation-job`
- boto3: `get_earth_observation_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:GetEarthObservationJob`
- Read-only

Request (`GetEarthObservationJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Earth Observation job. |

Response (`GetEarthObservationJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the Earth Observation job. |
| `Name` | string | body |  | The name of the Earth Observation job. |
| `CreationTime` | timestamp | body |  | The creation time of the initiated Earth Observation job. |
| `DurationInSeconds` | integer | body |  | The duration of Earth Observation job, in seconds. |
| `Status` | string | body |  | The status of a previously initiated Earth Observation job. |
| `KmsKeyId` | string | body | length 0..2048 | The Key Management Service key ID for server-side encryption. |
| `InputConfig` | [InputConfigOutput](shapes-1.md#inputconfigoutput) | body |  | Input data for the Earth Observation job. |
| `JobConfig` | [JobConfigInput](shapes-1.md#jobconfiginput) | body |  | An object containing information about the job configuration. |
| `OutputBands` | list<[OutputBand](shapes-1.md#outputband)> | body |  | Bands available in the output of an operation. |
| `ExecutionRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `ErrorDetails` | [EarthObservationJobErrorDetails](shapes-1.md#earthobservationjoberrordetails) | body |  | Details about the errors generated during the Earth Observation job. |
| `ExportStatus` | string | body |  | The status of the Earth Observation job. |
| `ExportErrorDetails` | [ExportErrorDetails](shapes-1.md#exporterrordetails) | body |  | Details about the errors generated during ExportEarthObservationJob. |
| `Tags` | map<string, string> | body |  | Each tag consists of a key and a value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRasterDataCollection`

- Use this operation to get details of a specific raster data collection.
- HTTP: `GET /raster-data-collection/{Arn}` (success 200)
- CLI: `aws sagemaker-geospatial get-raster-data-collection`
- boto3: `get_raster_data_collection` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:GetRasterDataCollection`
- Read-only

Request (`GetRasterDataCollectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:raster-data-collection/(public\|premium\|user)/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the raster data collection. |

Response (`GetRasterDataCollectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body |  | The name of the raster data collection. |
| `Arn` | string | body | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:raster-data-collection/(public\|premium\|user)/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the raster data collection. |
| `Type` | string | body |  | The raster data collection type. |
| `Description` | string | body |  | A description of the raster data collection. |
| `DescriptionPageUrl` | string | body |  | The URL of the description page. |
| `SupportedFilters` | list<[Filter](shapes-1.md#filter)> | body |  | The filters supported by the raster data collection. |
| `ImageSourceBands` | list<string> | body |  | The list of image source bands in the raster data collection. |
| `Tags` | map<string, string> | body |  | Each tag consists of a key and a value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTile`

- Gets a web mercator tile for the given Earth Observation job.
- HTTP: `GET /tile/{z}/{x}/{y}` (success 200)
- CLI: `aws sagemaker-geospatial get-tile`
- boto3: `get_tile` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:GetTile`, `iam:PassRole`
- Read-only

Request (`GetTileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `x` | integer | uri | yes |  | The x coordinate of the tile input. |
| `y` | integer | uri | yes |  | The y coordinate of the tile input. |
| `z` | integer | uri | yes |  | The z coordinate of the tile input. |
| `ImageAssets` | list<string> | query `ImageAssets` | yes | length 1.. | The particular assets or bands to tile. |
| `Target` | string | query `Target` | yes |  | Determines what part of the Earth Observation job to tile. 'INPUT' or 'OUTPUT' are the valid options. |
| `Arn` | string | query `Arn` | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the tile operation. |
| `ImageMask` | boolean | query `ImageMask` | no |  | Determines whether or not to return a valid data mask. |
| `OutputFormat` | string | query `OutputFormat` | no |  | The data format of the output tile. The formats include .npy, .png and .jpg. |
| `TimeRangeFilter` | string | query `TimeRangeFilter` | no |  | Time range filter applied to imagery to find the images to tile. |
| `PropertyFilters` | string | query `PropertyFilters` | no |  | Property filters for the imagery to tile. |
| `OutputDataType` | string | query `OutputDataType` | no |  | The output data type of the tile operation. |
| `ExecutionRoleArn` | string | query `ExecutionRoleArn` | no | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specify. |

Response (`GetTileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BinaryFile` | blob | payload | model default `""` | The output binary file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetVectorEnrichmentJob`

- Retrieves details of a Vector Enrichment Job for a given job Amazon Resource Name (ARN).
- HTTP: `GET /vector-enrichment-jobs/{Arn}` (success 200)
- CLI: `aws sagemaker-geospatial get-vector-enrichment-job`
- boto3: `get_vector_enrichment_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:GetVectorEnrichmentJob`
- Read-only

Request (`GetVectorEnrichmentJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Vector Enrichment job. |

Response (`GetVectorEnrichmentJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the Vector Enrichment job. |
| `Type` | string | body |  | The type of the Vector Enrichment job being initiated. |
| `Name` | string | body |  | The name of the Vector Enrichment job. |
| `CreationTime` | timestamp | body |  | The creation time. |
| `DurationInSeconds` | integer | body |  | The duration of the Vector Enrichment job, in seconds. |
| `Status` | string | body |  | The status of the initiated Vector Enrichment job. |
| `KmsKeyId` | string | body | length 0..2048 | The Key Management Service key ID for server-side encryption. |
| `InputConfig` | [VectorEnrichmentJobInputConfig](shapes-1.md#vectorenrichmentjobinputconfig) | body |  | Input configuration information for the Vector Enrichment job. |
| `JobConfig` | [VectorEnrichmentJobConfig](shapes-1.md#vectorenrichmentjobconfig) | body |  | An object containing information about the job configuration. |
| `ExecutionRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `ErrorDetails` | [VectorEnrichmentJobErrorDetails](shapes-1.md#vectorenrichmentjoberrordetails) | body |  | Details about the errors generated during the Vector Enrichment job. |
| `ExportStatus` | string | body |  | The export status of the Vector Enrichment job being initiated. |
| `ExportErrorDetails` | [VectorEnrichmentJobExportErrorDetails](shapes-1.md#vectorenrichmentjobexporterrordetails) | body |  | Details about the errors generated during the ExportVectorEnrichmentJob. |
| `Tags` | map<string, string> | body |  | Each tag consists of a key and a value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEarthObservationJobs`

- Use this operation to get a list of the Earth Observation jobs associated with the calling Amazon Web Services account.
- HTTP: `POST /list-earth-observation-jobs` (success 200)
- CLI: `aws sagemaker-geospatial list-earth-observation-jobs`
- boto3: `list_earth_observation_jobs` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:ListEarthObservationJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EarthObservationJobSummaries`
- Read-only

Request (`ListEarthObservationJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatusEquals` | string | body | no |  | A filter that retrieves only jobs with a specific status. |
| `SortOrder` | string | body | no |  | An optional value that specifies whether you want the results sorted in `Ascending` or `Descending` order. |
| `SortBy` | string | body | no |  | The parameter by which to sort the results. |
| `NextToken` | string | body | no | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | body | no | range 1..20 | The total number of items to return. |

Response (`ListEarthObservationJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EarthObservationJobSummaries` | list<[ListEarthObservationJobOutputConfig](shapes-1.md#listearthobservationjoboutputconfig)> | body |  | Contains summary information about the Earth Observation jobs. |
| `NextToken` | string | body | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRasterDataCollections`

- Use this operation to get raster data collections.
- HTTP: `GET /raster-data-collections` (success 200)
- CLI: `aws sagemaker-geospatial list-raster-data-collections`
- boto3: `list_raster_data_collections` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:ListRasterDataCollections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RasterDataCollectionSummaries`
- Read-only

Request (`ListRasterDataCollectionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..20 | The total number of items to return. |

Response (`ListRasterDataCollectionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RasterDataCollectionSummaries` | list<[RasterDataCollectionMetadata](shapes-1.md#rasterdatacollectionmetadata)> | body |  | Contains summary information about the raster data collection. |
| `NextToken` | string | body | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags attached to the resource.
- HTTP: `GET /tags/{ResourceArn}`
- CLI: `aws sagemaker-geospatial list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource you want to tag. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | Each tag consists of a key and a value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListVectorEnrichmentJobs`

- Retrieves a list of vector enrichment jobs.
- HTTP: `POST /list-vector-enrichment-jobs` (success 200)
- CLI: `aws sagemaker-geospatial list-vector-enrichment-jobs`
- boto3: `list_vector_enrichment_jobs` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:ListVectorEnrichmentJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VectorEnrichmentJobSummaries`
- Read-only

Request (`ListVectorEnrichmentJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatusEquals` | string | body | no |  | A filter that retrieves only jobs with a specific status. |
| `SortOrder` | string | body | no |  | An optional value that specifies whether you want the results sorted in `Ascending` or `Descending` order. |
| `SortBy` | string | body | no |  | The parameter by which to sort the results. |
| `NextToken` | string | body | no | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | body | no | range 1..20 | The maximum number of items to return. |

Response (`ListVectorEnrichmentJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VectorEnrichmentJobSummaries` | list<[ListVectorEnrichmentJobOutputConfig](shapes-1.md#listvectorenrichmentjoboutputconfig)> | body |  | Contains summary information about the Vector Enrichment jobs. |
| `NextToken` | string | body | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SearchRasterDataCollection`

- Allows you run image query on a specific raster data collection to get a list of the satellite imagery matching the selected filters.
- HTTP: `POST /search-raster-data-collection` (success 200)
- CLI: `aws sagemaker-geospatial search-raster-data-collection`
- boto3: `search_raster_data_collection` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:SearchRasterDataCollection`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`SearchRasterDataCollectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:raster-data-collection/(public\|premium\|user)/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the raster data collection. |
| `RasterDataCollectionQuery` | [RasterDataCollectionQueryWithBandFilterInput](shapes-1.md#rasterdatacollectionquerywithbandfilterinput) | body | yes |  | RasterDataCollectionQuery consisting of [AreaOfInterest(AOI)](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_AreaOfInterest.html), [PropertyFilters](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_PropertyFilter.html) and [TimeRangeFilterInput](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_TimeRangeFilterInput.html) used in [SearchRasterDataCollection](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_SearchRasterDataCollection.html). |
| `NextToken` | string | body | no | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |

Response (`SearchRasterDataCollectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApproximateResultCount` | integer | body |  | Approximate number of results in the response. |
| `NextToken` | string | body | length ..8192; sensitive | If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results. |
| `Items` | list<[ItemSource](shapes-1.md#itemsource)> | body |  | List of items matching the Raster DataCollectionQuery. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartEarthObservationJob`

- Use this operation to create an Earth observation job.
- HTTP: `POST /earth-observation-jobs` (success 200)
- CLI: `aws sagemaker-geospatial start-earth-observation-job`
- boto3: `start_earth_observation_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:StartEarthObservationJob`, `sagemaker-geospatial:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartEarthObservationJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length ..200 | The name of the Earth Observation job. |
| `ClientToken` | string | body | no | length 36..64 | A unique token that guarantees that the call to this API is idempotent. |
| `KmsKeyId` | string | body | no | length 0..2048 | The Key Management Service key ID for server-side encryption. |
| `InputConfig` | [InputConfigInput](shapes-1.md#inputconfiginput) | body | yes |  | Input configuration information for the Earth Observation job. |
| `JobConfig` | [JobConfigInput](shapes-1.md#jobconfiginput) | body | yes |  | An object containing information about the job configuration. |
| `ExecutionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `Tags` | map<string, string> | body | no |  | Each tag consists of a key and a value. |

Response (`StartEarthObservationJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body |  | The name of the Earth Observation job. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the Earth Observation job. |
| `CreationTime` | timestamp | body |  | The creation time. |
| `DurationInSeconds` | integer | body |  | The duration of the session, in seconds. |
| `Status` | string | body |  | The status of the Earth Observation job. |
| `KmsKeyId` | string | body | length 0..2048 | The Key Management Service key ID for server-side encryption. |
| `InputConfig` | [InputConfigOutput](shapes-1.md#inputconfigoutput) | body |  | Input configuration information for the Earth Observation job. |
| `JobConfig` | [JobConfigInput](shapes-1.md#jobconfiginput) | body |  | An object containing information about the job configuration. |
| `ExecutionRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `Tags` | map<string, string> | body |  | Each tag consists of a key and a value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartVectorEnrichmentJob`

- Creates a Vector Enrichment job for the supplied job type. Currently, there are two supported job types: reverse geocoding and map matching.
- HTTP: `POST /vector-enrichment-jobs` (success 200)
- CLI: `aws sagemaker-geospatial start-vector-enrichment-job`
- boto3: `start_vector_enrichment_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:StartVectorEnrichmentJob`, `sagemaker-geospatial:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartVectorEnrichmentJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length ..200 | The name of the Vector Enrichment job. |
| `ClientToken` | string | body | no | length 36..64 | A unique token that guarantees that the call to this API is idempotent. |
| `KmsKeyId` | string | body | no | length 0..2048 | The Key Management Service key ID for server-side encryption. |
| `InputConfig` | [VectorEnrichmentJobInputConfig](shapes-1.md#vectorenrichmentjobinputconfig) | body | yes |  | Input configuration information for the Vector Enrichment job. |
| `JobConfig` | [VectorEnrichmentJobConfig](shapes-1.md#vectorenrichmentjobconfig) | body | yes |  | An object containing information about the job configuration. |
| `ExecutionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `Tags` | map<string, string> | body | no |  | Each tag consists of a key and a value. |

Response (`StartVectorEnrichmentJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body |  | The name of the Vector Enrichment job. |
| `Arn` | string | body | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Vector Enrichment job. |
| `Type` | string | body |  | The type of the Vector Enrichment job. |
| `CreationTime` | timestamp | body |  | The creation time. |
| `DurationInSeconds` | integer | body |  | The duration of the Vector Enrichment job, in seconds. |
| `Status` | string | body |  | The status of the Vector Enrichment job being started. |
| `KmsKeyId` | string | body | length 0..2048 | The Key Management Service key ID for server-side encryption. |
| `InputConfig` | [VectorEnrichmentJobInputConfig](shapes-1.md#vectorenrichmentjobinputconfig) | body |  | Input configuration information for starting the Vector Enrichment job. |
| `JobConfig` | [VectorEnrichmentJobConfig](shapes-1.md#vectorenrichmentjobconfig) | body |  | An object containing information about the job configuration. |
| `ExecutionRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::([0-9]{12}):role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the job. |
| `Tags` | map<string, string> | body |  | Each tag consists of a key and a value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopEarthObservationJob`

- Use this operation to stop an existing earth observation job.
- HTTP: `POST /earth-observation-jobs/stop` (success 200)
- CLI: `aws sagemaker-geospatial stop-earth-observation-job`
- boto3: `stop_earth_observation_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:StopEarthObservationJob`

Request (`StopEarthObservationJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Earth Observation job being stopped. |

Response (`StopEarthObservationJobOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopVectorEnrichmentJob`

- Stops the Vector Enrichment job for a given job ARN.
- HTTP: `POST /vector-enrichment-jobs/stop` (success 200)
- CLI: `aws sagemaker-geospatial stop-vector-enrichment-job`
- boto3: `stop_vector_enrichment_job` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:StopVectorEnrichmentJob`
- Idempotent

Request (`StopVectorEnrichmentJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the Vector Enrichment job. |

Response (`StopVectorEnrichmentJobOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- The resource you want to tag.
- HTTP: `PUT /tags/{ResourceArn}`
- CLI: `aws sagemaker-geospatial tag-resource`
- boto3: `tag_resource` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource you want to tag. |
| `Tags` | map<string, string> | body | yes |  | Each tag consists of a key and a value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- The resource you want to untag.
- HTTP: `DELETE /tags/{ResourceArn}`
- CLI: `aws sagemaker-geospatial untag-resource`
- boto3: `untag_resource` (client `sagemaker-geospatial`)
- IAM actions: `sagemaker-geospatial:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource you want to untag. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | Keys of the tags you want to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-geospatial/service/2020-05-27/sagemaker-geospatial-2020-05-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-geospatial.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-geospatial/2020-05-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-geospatial/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
