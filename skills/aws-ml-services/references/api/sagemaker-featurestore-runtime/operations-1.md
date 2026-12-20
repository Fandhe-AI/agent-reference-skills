---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json
---

# Amazon SageMaker Feature Store Runtime operations (sagemaker-featurestore-runtime)

## Signature / Usage

Operations of `sagemaker-featurestore-runtime` (sdkId `SageMaker FeatureStore Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchGetRecord`

- Retrieves a batch of `Records` from a `FeatureGroup`.
- HTTP: `POST /BatchGetRecord` (success 200)
- CLI: `aws sagemaker-featurestore-runtime batch-get-record`
- boto3: `batch_get_record` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:BatchGetRecord`

Request (`BatchGetRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifiers` | list<[BatchGetRecordIdentifier](shapes-1.md#batchgetrecordidentifier)> | body | yes | length 1..100 | A list containing the name or Amazon Resource Name (ARN) of the `FeatureGroup`, the list of names of `Feature`s to be retrieved, and the corresponding `RecordIdentifier` values as strings. |
| `ExpirationTimeResponse` | [ExpirationTimeResponse](shapes-1.md#expirationtimeresponse) | body | no |  | Parameter to request `ExpiresAt` in response. If `Enabled`, `BatchGetRecord` will return the value of `ExpiresAt`, if it is not null. If `Disabled` and null, `BatchGetRecord` will return null. |

Response (`BatchGetRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Records` | list<[BatchGetRecordResultDetail](shapes-1.md#batchgetrecordresultdetail)> | body | length 0.. | A list of Records you requested to be retrieved in batch. |
| `Errors` | list<[BatchGetRecordError](shapes-1.md#batchgetrecorderror)> | body | length 0.. | A list of errors that have occurred when retrieving a batch of Records. |
| `UnprocessedIdentifiers` | list<[BatchGetRecordIdentifier](shapes-1.md#batchgetrecordidentifier)> | body | length 0.. | A unprocessed list of `FeatureGroup` names, with their corresponding `RecordIdentifier` value, and Feature name. |

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`InternalFailure`](shapes-1.md#internalfailure), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

### `BatchWriteRecord`

- Writes a batch of `Records` to one or more `FeatureGroup`s. Use this API for bulk ingestion of records into the `OnlineStore` and `OfflineStore`.<br>You can set the ingested records to expire at a given time to live (TTL) duration after the record's event time by specifying the `TtlDuration` parameter. A request level `TtlDuration` applies to all entries that do not specify their own `TtlDuration`.
- HTTP: `POST /BatchWriteRecord` (success 200)
- CLI: `aws sagemaker-featurestore-runtime batch-write-record`
- boto3: `batch_write_record` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:BatchWriteRecord`, `sagemaker:PutRecord`

Request (`BatchWriteRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Entries` | list<[BatchWriteRecordEntry](shapes-1.md#batchwriterecordentry)> | body | yes | length 1..25 | A list of records to write. Each entry specifies the `FeatureGroup`, the record data, and optionally target stores and a TTL duration. |
| `TtlDuration` | [TtlDuration](shapes-1.md#ttlduration) | body | no |  | Time to live duration applied to all entries in the batch that do not specify their own `TtlDuration`; `ExpiresAt` = `EventTime` + `TtlDuration`. For information on HardDelete, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) API in the Amazon SageMaker API Reference guide. |

Response (`BatchWriteRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Errors` | list<[BatchWriteRecordError](shapes-1.md#batchwriterecorderror)> | body | length 0.. | A list of errors that occurred when writing records in the batch. |
| `UnprocessedEntries` | list<[BatchWriteRecordEntry](shapes-1.md#batchwriterecordentry)> | body | length 0.. | A list of entries that were not processed. These entries can be retried. |

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`InternalFailure`](shapes-1.md#internalfailure), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

Example from the model (`smithy.api#examples` of `BatchWriteRecord`, lines 1114-1137 of the model file, verbatim): Write records to multiple feature groups

```json
          {
            "title": "Write records to multiple feature groups",
            "input": {
              "Entries": [
                {
                  "FeatureGroupName": "my-feature-group",
                  "Record": [
                    {
                      "FeatureName": "customer_id",
                      "ValueAsString": "cust-001"
                    },
                    {
                      "FeatureName": "age",
                      "ValueAsString": "25"
                    }
                  ]
                }
              ]
            },
            "output": {
              "Errors": [],
              "UnprocessedEntries": []
            }
          }
```

### `DeleteRecord`

- Deletes a `Record` from a `FeatureGroup` in the `OnlineStore`. Feature Store supports both `SoftDelete` and `HardDelete`. For `SoftDelete` (default), feature columns are set to `null` and the record is no longer retrievable by `GetRecord` or `BatchGetRecord`. For `HardDelete`, the complete `Record` is removed from the `OnlineStore`. In both cases, Feature Store appends the deleted record marker to the `OfflineStore`. The deleted record marker is a record with the same `RecordIdentifer` as the original, but with `is_deleted` value set to `True`, `EventTime` set to the delete input `EventTime`, and other feature values set to `null`.<br>Note that the `EventTime` specified in `DeleteRecord` should be set later than the `EventTime` of the existing record in the `OnlineStore` for that `RecordIdentifer`. If it is not, the deletion does not occur:<br>- For `SoftDelete`, the existing (not deleted) record remains in the `OnlineStore`, though the delete record marker is still written to the `OfflineStore`.<br>- `HardDelete` returns `EventTime`: `400 ValidationException` to indicate that the delete operation failed. No delete record marker is written to the `OfflineStore`.<br>When a record is deleted from the `OnlineStore`, the deleted record marker is appended to the `OfflineStore`. If you have the Iceberg table format enabled for your `OfflineStore`, you can remove all history of a record from the `OfflineStore` using Amazon Athena or Apache Spark. For information on how to hard delete a record from the `OfflineStore` with the Iceberg table format enabled, see [Delete records from the offline store](https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store-delete-records.html#feature-store-delete-records-offline-store).
- HTTP: `DELETE /FeatureGroup/{FeatureGroupName}` (success 200)
- CLI: `aws sagemaker-featurestore-runtime delete-record`
- boto3: `delete_record` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:DeleteRecord`

Request (`DeleteRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureGroupName` | string | uri | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group to delete the record from. |
| `RecordIdentifierValueAsString` | string | query `RecordIdentifierValueAsString` | yes | length 0..358400; pattern `.*` | The value for the `RecordIdentifier` that uniquely identifies the record, in string format. |
| `EventTime` | string | query `EventTime` | yes | length 0..358400; pattern `.*` | Timestamp indicating when the deletion event occurred. `EventTime` can be used to query data at a certain point in time. |
| `TargetStores` | list<[TargetStore](shapes-1.md#targetstore)> | query `TargetStores` | no | length 1..2 | A list of stores from which you're deleting the record. By default, Feature Store deletes the record from all of the stores that you're using for the `FeatureGroup`. |
| `DeletionMode` | [DeletionMode](shapes-1.md#deletionmode) | query `DeletionMode` | no |  | The name of the deletion mode for deleting the record. By default, the deletion mode is set to `SoftDelete`. |

Response: none

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`InternalFailure`](shapes-1.md#internalfailure), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

### `GetRecord`

- Use for `OnlineStore` serving from a `FeatureStore`. Only the latest records stored in the `OnlineStore` can be retrieved. If no Record with `RecordIdentifierValue` is found, then an empty result is returned.
- HTTP: `GET /FeatureGroup/{FeatureGroupName}` (success 200)
- CLI: `aws sagemaker-featurestore-runtime get-record`
- boto3: `get_record` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:GetRecord`

Request (`GetRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureGroupName` | string | uri | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group from which you want to retrieve a record. |
| `RecordIdentifierValueAsString` | string | query `RecordIdentifierValueAsString` | yes | length 0..358400; pattern `.*` | The value that corresponds to `RecordIdentifier` type and uniquely identifies the record in the `FeatureGroup`. |
| `FeatureNames` | list<string> | query `FeatureName` | no | length 1.. | List of names of Features to be retrieved. If not specified, the latest value for all the Features are returned. |
| `ExpirationTimeResponse` | [ExpirationTimeResponse](shapes-1.md#expirationtimeresponse) | query `ExpirationTimeResponse` | no |  | Parameter to request `ExpiresAt` in response. If `Enabled`, `GetRecord` will return the value of `ExpiresAt`, if it is not null. If `Disabled` and null, `GetRecord` will return null. |

Response (`GetRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Record` | list<[FeatureValue](shapes-1.md#featurevalue)> | body | length 1.. | The record you requested. A list of `FeatureValues`. |
| `ExpiresAt` | string | body |  | The `ExpiresAt` ISO string of the requested record. |

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`InternalFailure`](shapes-1.md#internalfailure), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

### `ListRecords`

- Lists the `RecordIdentifier` values of all records stored in a `FeatureGroup`'s `OnlineStore`. This enables you to discover which records exist without retrieving the full record data.
- HTTP: `POST /FeatureGroup/{FeatureGroupName}/ListRecords` (success 200)
- CLI: `aws sagemaker-featurestore-runtime list-records`
- boto3: `list_records` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:ListRecords`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RecordIdentifiers`, pageSize `MaxResults`
- Read-only

Request (`ListRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureGroupName` | string | uri | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group to list records from. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of record identifiers to return in a single page of results. For the `InMemory` tier, this value is a hint and not a strict requirement. The response may contain more or fewer results than the specified `MaxResults`. |
| `NextToken` | string | body | no | length 1..8192 | A token to resume pagination of `ListRecords` results. |
| `IncludeSoftDeletedRecords` | boolean | body | no |  | If set to `true`, the result includes records that have been soft deleted. |

Response (`ListRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecordIdentifiers` | list<string> | body |  | A list of record identifier values for the records stored in the `OnlineStore`. |
| `NextToken` | string | body | length 1..8192 | A token to resume pagination if the response includes more record identifiers than `MaxResults`. |

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`InternalFailure`](shapes-1.md#internalfailure), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

### `PutRecord`

- The `PutRecord` API is used to ingest a list of `Records` into your feature group.<br>If a new record’s `EventTime` is greater, the new record is written to both the `OnlineStore` and `OfflineStore`. Otherwise, the record is a historic record and it is written only to the `OfflineStore`.<br>You can specify the ingestion to be applied to the `OnlineStore`, `OfflineStore`, or both by using the `TargetStores` request parameter.<br>You can set the ingested record to expire at a given time to live (TTL) duration after the record’s event time, `ExpiresAt` = `EventTime` + `TtlDuration`, by specifying the `TtlDuration` parameter. A record level `TtlDuration` is set when specifying the `TtlDuration` parameter using the `PutRecord` API call. If the input `TtlDuration` is `null` or unspecified, `TtlDuration` is set to the default feature group level `TtlDuration`. A record level `TtlDuration` supersedes the group level `TtlDuration`.
- HTTP: `PUT /FeatureGroup/{FeatureGroupName}` (success 200)
- CLI: `aws sagemaker-featurestore-runtime put-record`
- boto3: `put_record` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:PutRecord`

Request (`PutRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureGroupName` | string | uri | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group that you want to insert the record into. |
| `Record` | list<[FeatureValue](shapes-1.md#featurevalue)> | body | yes | length 1.. | List of FeatureValues to be inserted. This will be a full over-write. If you only want to update few of the feature values, do the following:<br>- Use `GetRecord` to retrieve the latest record.<br>- Update the record returned from `GetRecord`.<br>- Use `PutRecord` to update feature values. |
| `TargetStores` | list<[TargetStore](shapes-1.md#targetstore)> | body | no | length 1..2 | A list of stores to which you're adding the record. By default, Feature Store adds the record to all of the stores that you're using for the `FeatureGroup`. |
| `TtlDuration` | [TtlDuration](shapes-1.md#ttlduration) | body | no |  | Time to live duration, where the record is hard deleted after the expiration time is reached; `ExpiresAt` = `EventTime` + `TtlDuration`. For information on HardDelete, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) API in the Amazon SageMaker API Reference guide. |

Response: none

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`InternalFailure`](shapes-1.md#internalfailure), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

### `UpdateRecord`

- Updates one or more feature values for an existing record in the specified feature group. Features that you do not include in the request remain unchanged. You can update up to 100 features per call.<br>Important:<br>This operation is available only for feature groups that use the `Standard_V2` or `InMemory` online store type.<br>The record must already exist. If the record does not exist or has been soft-deleted, the operation returns a `ResourceNotFound` error. To create a record, use `PutRecord`.<br>If you provide an `EventTime` that is older than the record's current `EventTime`, the service rejects the update with a `ConflictException`. If the `EventTime` is equal to or newer than the current value, the service applies the update. If you omit `EventTime`, the service keeps the record's existing `EventTime` and applies the update.<br>If you specify a `TtlDuration`, you must also provide an `EventTime` in the request. Otherwise, the operation returns a `ValidationError`.
- HTTP: `POST /FeatureGroup/{FeatureGroupName}/Record` (success 200)
- CLI: `aws sagemaker-featurestore-runtime update-record`
- boto3: `update_record` (client `sagemaker-featurestore-runtime`)
- IAM actions: `sagemaker:PutRecord`

Request (`UpdateRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureGroupName` | string | uri | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The identifier for the feature group that contains the record to update. You can specify one of the following:<br>- The feature group name.<br>- The feature group Amazon Resource Name (ARN). |
| `RecordIdentifierValueAsString` | string | body | yes | length 0..358400; pattern `.*` | The value that uniquely identifies the record in the feature group. This must match the value defined by the feature group's record identifier feature. |
| `Features` | list<[FeatureValue](shapes-1.md#featurevalue)> | body | yes | length 1.. | The feature values to write to the record. |
| `TargetStores` | list<[TargetStore](shapes-1.md#targetstore)> | body | no | length 1..2 | The target stores for the record update. By default, Amazon SageMaker Feature Store updates the record in all stores associated with the `FeatureGroup`. |
| `TtlDuration` | [TtlDuration](shapes-1.md#ttlduration) | body | no |  | The time-to-live (TTL) duration for the record. Amazon SageMaker Feature Store deletes the record when `EventTime` + `TtlDuration` elapses. If you omit this parameter, the record's existing TTL setting remains unchanged. For information about `HardDelete`, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) operation in the Amazon SageMaker API Reference. |

Response: none

Errors: [`AccessForbidden`](shapes-1.md#accessforbidden), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailure`](shapes-1.md#internalfailure), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ServiceUnavailable`](shapes-1.md#serviceunavailable), [`ValidationError`](shapes-1.md#validationerror)

Example from the model (`smithy.api#examples` of `UpdateRecord`, lines 1991-2012 of the model file, verbatim): Update specific features in a record

```json
          {
            "title": "Update specific features in a record",
            "input": {
              "FeatureGroupName": "my-feature-group",
              "RecordIdentifierValueAsString": "cust-001",
              "Features": [
                {
                  "FeatureName": "age",
                  "ValueAsString": "26"
                },
                {
                  "FeatureName": "membership_tier",
                  "ValueAsString": "gold"
                },
                {
                  "FeatureName": "event_time",
                  "ValueAsString": "2026-07-26T12:00:00Z"
                }
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateRecord`, lines 2013-2034 of the model file, verbatim): Update features and set a time-to-live (TTL) duration

```json
          {
            "title": "Update features and set a time-to-live (TTL) duration",
            "input": {
              "FeatureGroupName": "my-feature-group",
              "RecordIdentifierValueAsString": "cust-001",
              "Features": [
                {
                  "FeatureName": "age",
                  "ValueAsString": "26"
                },
                {
                  "FeatureName": "event_time",
                  "ValueAsString": "2026-07-26T12:00:00Z"
                }
              ],
              "TtlDuration": {
                "Unit": "Weeks",
                "Value": 4
              }
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-featurestore-runtime/2020-07-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-featurestore-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
