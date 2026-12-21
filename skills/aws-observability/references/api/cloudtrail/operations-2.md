---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json
---

# AWS CloudTrail operations (cloudtrail) (part 2/2)

## Signature / Usage

Operations of `cloudtrail` (sdkId `CloudTrail`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StartQuery`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CloudTrail_20131101.StartQuery
```

## Options / Props

### `StartQuery`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Starts a CloudTrail Lake query. Use the `QueryStatement` parameter to provide your SQL query, enclosed in single quotation marks. Use the optional `DeliveryS3Uri` parameter to deliver the query results to an S3 bucket.<br>`StartQuery` requires you specify either the `QueryStatement` parameter, or a `QueryAlias` and any `QueryParameters`. In the current release, the `QueryAlias` and `QueryParameters` parameters are used only for the queries that populate the CloudTrail Lake dashboards.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StartQuery`
- CLI: `aws cloudtrail start-query`
- boto3: `start_query` (client `cloudtrail`)
- IAM actions: `cloudtrail:StartQuery`
- Idempotent

Request (`StartQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryStatement` | string | no | length 1..10000; pattern `^(?s)` | The SQL code of your query. |
| `DeliveryS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The URI for the S3 bucket where CloudTrail delivers the query results. |
| `QueryAlias` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9._\-]*$` | The alias that identifies a query template. |
| `QueryParameters` | list<string> | no | length 1..10 | The query parameters for the specified `QueryAlias`. |
| `EventDataStoreOwnerAccountId` | string | no | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Response (`StartQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryId` | string | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the started query. |
| `EventDataStoreOwnerAccountId` | string | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InsufficientS3BucketPolicyException`](shapes-1.md#insufficients3bucketpolicyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidQueryStatementException`](shapes-1.md#invalidquerystatementexception), [`InvalidS3BucketNameException`](shapes-1.md#invalids3bucketnameexception), [`InvalidS3PrefixException`](shapes-1.md#invalids3prefixexception), [`MaxConcurrentQueriesException`](shapes-1.md#maxconcurrentqueriesexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`S3BucketDoesNotExistException`](shapes-1.md#s3bucketdoesnotexistexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StopEventDataStoreIngestion`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Stops the ingestion of live events on an event data store specified as either an ARN or the ID portion of the ARN. To stop ingestion, the event data store `Status` must be `ENABLED` and the `eventCategory` must be `Management`, `Data`, `NetworkActivity`, or `ConfigurationItem`.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StopEventDataStoreIngestion`
- CLI: `aws cloudtrail stop-event-data-store-ingestion`
- boto3: `stop_event_data_store_ingestion` (client `cloudtrail`)
- IAM actions: `cloudtrail:StopEventDataStoreIngestion`

Request (`StopEventDataStoreIngestionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the event data store for which you want to stop ingestion. |

Response (`StopEventDataStoreIngestionResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidEventDataStoreStatusException`](shapes-1.md#invalideventdatastorestatusexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StopImport`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Stops a specified import.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StopImport`
- CLI: `aws cloudtrail stop-import`
- boto3: `stop_import` (client `cloudtrail`)
- IAM actions: `cloudtrail:StopImport`

Request (`StopImportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportId` | string | yes | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the import. |

Response (`StopImportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportId` | string | length 36..36; pattern `^[a-f0-9\-]+$` | The ID for the import. |
| `ImportSource` | [ImportSource](shapes-1.md#importsource) |  | The source S3 bucket for the import. |
| `Destinations` | list<string> | length 1..1 | The ARN of the destination event data store. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) |  | The status of the import. |
| `CreatedTimestamp` | timestamp |  | The timestamp of the import's creation. |
| `UpdatedTimestamp` | timestamp |  | The timestamp of the import's last update. |
| `StartEventTime` | timestamp |  | Used with `EndEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. |
| `EndEventTime` | timestamp |  | Used with `StartEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. |
| `ImportStatistics` | [ImportStatistics](shapes-1.md#importstatistics) |  | Returns information on the stopped import. |

Errors: [`ImportNotFoundException`](shapes-1.md#importnotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StopLogging`

- Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. Under most circumstances, there is no need to use this action. You can update a trail without stopping it first. This action is the only way to stop recording. For a trail enabled in all Regions, this operation must be called from the Region in which the trail was created, or an `InvalidHomeRegionException` will occur. This operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail enabled in all Regions.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StopLogging`
- CLI: `aws cloudtrail stop-logging`
- boto3: `stop_logging` (client `cloudtrail`)
- IAM actions: `cloudtrail:StopLogging`
- Idempotent

Request (`StopLoggingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Specifies the name or the CloudTrail ARN of the trail for which CloudTrail will stop logging Amazon Web Services API calls. The following is the format of a trail ARN.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |

Response (`StopLoggingResponse`):

(no members)

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateChannel`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Updates a channel specified by a required channel ARN or UUID.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.UpdateChannel`
- CLI: `aws cloudtrail update-channel`
- boto3: `update_channel` (client `cloudtrail`)
- IAM actions: `cloudtrail:UpdateChannel`
- Idempotent

Request (`UpdateChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Channel` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN or ID (the ARN suffix) of the channel that you want to update. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | no | length 1..200 | The ARNs of event data stores that you want to log events arriving through the channel. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | Changes the name of the channel. |

Response (`UpdateChannelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the channel that was updated. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the channel that was updated. |
| `Source` | string | length 1..256; pattern `.*` | The event source of the channel that was updated. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | length 1..200 | The event data stores that log events arriving through the channel. |

Errors: [`ChannelAlreadyExistsException`](shapes-1.md#channelalreadyexistsexception), [`ChannelARNInvalidException`](shapes-1.md#channelarninvalidexception), [`ChannelNotFoundException`](shapes-1.md#channelnotfoundexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateDashboard`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Updates the specified dashboard.<br>To set a refresh schedule, CloudTrail must be granted permissions to run the `StartDashboardRefresh` operation to refresh the dashboard on your behalf. To provide permissions, run the `PutResourcePolicy` operation to attach a resource-based policy to the dashboard. For more information, see [Resource-based policy example for a dashboard](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html#security_iam_resource-based-policy-examples-dashboards) in the CloudTrail User Guide.<br>CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh. CloudTrail must be granted permissions to run the `StartQuery` operation on your behalf. To provide permissions, run the `PutResourcePolicy` operation to attach a resource-based policy to each event data store. For more information, see [Example: Allow CloudTrail to run queries to populate a dashboard](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html#security_iam_resource-based-policy-examples-eds-dashboard) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.UpdateDashboard`
- CLI: `aws cloudtrail update-dashboard`
- boto3: `update_dashboard` (client `cloudtrail`)
- IAM actions: `cloudtrail:StartDashboardRefresh`, `cloudtrail:StartQuery`, `cloudtrail:UpdateDashboard`
- Idempotent

Request (`UpdateDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | yes | pattern `^[a-zA-Z0-9._/\-:]+$` | The name or ARN of the dashboard. |
| `Widgets` | list<[RequestWidget](shapes-1.md#requestwidget)> | no |  | An array of widgets for the dashboard. A custom dashboard can have a maximum of 10 widgets.<br>To add new widgets, pass in an array that includes the existing widgets along with any new widgets. Run the `GetDashboard` operation to get the list of widgets for the dashboard.<br>To remove widgets, pass in an array that includes the existing widgets minus the widgets you want removed. |
| `RefreshSchedule` | [RefreshSchedule](shapes-1.md#refreshschedule) | no |  | The refresh schedule configuration for the dashboard. |
| `TerminationProtectionEnabled` | boolean | no |  | Specifies whether termination protection is enabled for the dashboard. If termination protection is enabled, you cannot delete the dashboard until termination protection is disabled. |

Response (`UpdateDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DashboardArn` | string | pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN for the dashboard. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-]+$` | The name for the dashboard. |
| `Type` | [DashboardType](shapes-1.md#dashboardtype) |  | The type of dashboard. |
| `Widgets` | list<[Widget](shapes-1.md#widget)> |  | An array of widgets for the dashboard. |
| `RefreshSchedule` | [RefreshSchedule](shapes-1.md#refreshschedule) |  | The refresh schedule for the dashboard, if configured. |
| `TerminationProtectionEnabled` | boolean |  | Indicates whether termination protection is enabled for the dashboard. |
| `CreatedTimestamp` | timestamp |  | The timestamp that shows when the dashboard was created. |
| `UpdatedTimestamp` | timestamp |  | The timestamp that shows when the dashboard was updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InvalidQueryStatementException`](shapes-1.md#invalidquerystatementexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateEventDataStore`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Updates an event data store. The required `EventDataStore` value is an ARN or the ID portion of the ARN. Other parameters are optional, but at least one optional parameter must be specified, or CloudTrail throws an error. `RetentionPeriod` is in days, and valid values are integers between 7 and 3653 if the `BillingMode` is set to `EXTENDABLE_RETENTION_PRICING`, or between 7 and 2557 if `BillingMode` is set to `FIXED_RETENTION_PRICING`. By default, `TerminationProtection` is enabled.<br>For event data stores for CloudTrail events, `AdvancedEventSelectors` includes or excludes management, data, or network activity events in your event data store. For more information about `AdvancedEventSelectors`, see [AdvancedEventSelectors](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedEventSelector.html).<br>For event data stores for CloudTrail Insights events, Config configuration items, Audit Manager evidence, or non-Amazon Web Services events, `AdvancedEventSelectors` includes events of that type in your event data store.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.UpdateEventDataStore`
- CLI: `aws cloudtrail update-event-data-store`
- boto3: `update_event_data_store` (client `cloudtrail`)
- IAM actions: `cloudtrail:UpdateEventDataStore`
- Idempotent

Request (`UpdateEventDataStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or the ID suffix of the ARN) of the event data store that you want to update. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The event data store name. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> | no |  | The advanced event selectors used to select events for the event data store. You can configure up to five advanced event selectors for each event data store. |
| `MultiRegionEnabled` | boolean | no |  | Specifies whether an event data store collects events from all Regions, or only from the Region in which it was created. |
| `OrganizationEnabled` | boolean | no |  | Specifies whether an event data store collects events logged for an organization in Organizations.<br>Note:<br>Only the management account for the organization can convert an organization event data store to a non-organization event data store, or convert a non-organization event data store to an organization event data store. |
| `RetentionPeriod` | integer | no | range 7..3653 | The retention period of the event data store, in days. If `BillingMode` is set to `EXTENDABLE_RETENTION_PRICING`, you can set a retention period of up to 3653 days, the equivalent of 10 years. If `BillingMode` is set to `FIXED_RETENTION_PRICING`, you can set a retention period of up to 2557 days, the equivalent of seven years.<br>CloudTrail Lake determines whether to retain an event by checking if the `eventTime` of the event is within the specified retention period. For example, if you set a retention period of 90 days, CloudTrail will remove events when the `eventTime` is older than 90 days.<br>Note:<br>If you decrease the retention period of an event data store, CloudTrail will remove any events with an `eventTime` older than the new retention period. For example, if the previous retention period was 365 days and you decrease it to 100 days, CloudTrail will remove events with an `eventTime` older than 100 days. |
| `TerminationProtectionEnabled` | boolean | no |  | Indicates that termination protection is enabled and the event data store cannot be automatically deleted. |
| `KmsKeyId` | string | no | length 1..350; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the KMS key ID to use to encrypt the events delivered by CloudTrail. The value can be an alias name prefixed by `alias/`, a fully specified ARN to an alias, a fully specified ARN to a key, or a globally unique identifier.<br>Important:<br>Disabling or deleting the KMS key, or removing CloudTrail permissions on the key, prevents CloudTrail from logging events to the event data store, and prevents users from querying the data in the event data store that was encrypted with the key. After you associate an event data store with a KMS key, the KMS key cannot be removed or changed. Before you disable or delete a KMS key that you are using with an event data store, delete or back up your event data store.<br>CloudTrail also supports KMS multi-Region keys. For more information about multi-Region keys, see [Using multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>Examples:<br>- `alias/MyAliasName`<br>- `arn:aws:kms:us-east-2:123456789012:alias/MyAliasName`<br>- `arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- `12345678-1234-1234-1234-123456789012` |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | Note:<br>You can't change the billing mode from `EXTENDABLE_RETENTION_PRICING` to `FIXED_RETENTION_PRICING`. If `BillingMode` is set to `EXTENDABLE_RETENTION_PRICING` and you want to use `FIXED_RETENTION_PRICING` instead, you'll need to stop ingestion on the event data store and create a new event data store that uses `FIXED_RETENTION_PRICING`.<br>The billing mode for the event data store determines the cost for ingesting events and the default and maximum retention period for the event data store.<br>The following are the possible values:<br>- `EXTENDABLE_RETENTION_PRICING` - This billing mode is generally recommended if you want a flexible retention period of up to 3653 days (about 10 years). The default retention period for this billing mode is 366 days.<br>- `FIXED_RETENTION_PRICING` - This billing mode is recommended if you expect to ingest more than 25 TB of event data per month and need a retention period of up to 2557 days (about 7 years). The default retention period for this billing mode is 2557 days.<br>For more information about CloudTrail pricing, see [CloudTrail Pricing](http://aws.amazon.com/cloudtrail/pricing/) and [Managing CloudTrail Lake costs](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-manage-costs.html). |

Response (`UpdateEventDataStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the event data store. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the event data store. |
| `Status` | [EventDataStoreStatus](shapes-1.md#eventdatastorestatus) |  | The status of an event data store. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> |  | The advanced event selectors that are applied to the event data store. |
| `MultiRegionEnabled` | boolean |  | Indicates whether the event data store includes events from all Regions, or only from the Region in which it was created. |
| `OrganizationEnabled` | boolean |  | Indicates whether an event data store is collecting logged events for an organization in Organizations. |
| `RetentionPeriod` | integer | range 7..3653 | The retention period, in days. |
| `TerminationProtectionEnabled` | boolean |  | Indicates whether termination protection is enabled for the event data store. |
| `CreatedTimestamp` | timestamp |  | The timestamp that shows when an event data store was first created. |
| `UpdatedTimestamp` | timestamp |  | The timestamp that shows when the event data store was last updated. `UpdatedTimestamp` is always either the same or newer than the time shown in `CreatedTimestamp`. |
| `KmsKeyId` | string | length 1..350; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode for the event data store. |
| `FederationStatus` | [FederationStatus](shapes-1.md#federationstatus) |  | Indicates the [Lake query federation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-federation.html) status. The status is `ENABLED` if Lake query federation is enabled, or `DISABLED` if Lake query federation is disabled. You cannot delete an event data store if the `FederationStatus` is `ENABLED`. |
| `FederationRoleArn` | string | length 3..125; pattern `^[a-zA-Z0-9._/\-:@=\+,\.]+$` | If Lake query federation is enabled, provides the ARN of the federation role used to access the resources for the federated event data store. |

Errors: [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreAlreadyExistsException`](shapes-1.md#eventdatastorealreadyexistsexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreHasOngoingImportException`](shapes-1.md#eventdatastorehasongoingimportexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InvalidEventSelectorsException`](shapes-1.md#invalideventselectorsexception), [`InvalidInsightSelectorsException`](shapes-1.md#invalidinsightselectorsexception), [`InvalidKmsKeyIdException`](shapes-1.md#invalidkmskeyidexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`KmsKeyNotFoundException`](shapes-1.md#kmskeynotfoundexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateTrail`

- Updates trail settings that control what events you are logging, and how to handle log files. Changes to a trail do not require stopping the CloudTrail service. Use this action to designate an existing bucket for log delivery. If the existing bucket has previously been a target for CloudTrail log files, an IAM policy exists for the bucket. `UpdateTrail` must be called from the Region in which the trail was created; otherwise, an `InvalidHomeRegionException` is thrown.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.UpdateTrail`
- CLI: `aws cloudtrail update-trail`
- boto3: `update_trail` (client `cloudtrail`)
- IAM actions: `cloudtrail:UpdateTrail`, `iam:PassRole`
- Idempotent

Request (`UpdateTrailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Specifies the name of the trail or trail ARN. If `Name` is a trail name, the string must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (\_), or dashes (-)<br>- Start with a letter or number, and end with a letter or number<br>- Be between 3 and 128 characters<br>- Have no adjacent periods, underscores or dashes. Names like `my-_namespace` and `my--namespace` are not valid.<br>- Not be in IP address format (for example, 192.168.5.4)<br>If `Name` is a trail ARN, it must be in the following format.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |
| `S3BucketName` | string | no |  | Specifies the name of the Amazon S3 bucket designated for publishing log files. See [Amazon S3 Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html). |
| `S3KeyPrefix` | string | no |  | Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file delivery. For more information, see [Finding Your CloudTrail Log Files](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/get-and-view-cloudtrail-log-files.html#cloudtrail-find-log-files). The maximum length is 200 characters. |
| `SnsTopicName` | string | no |  | Specifies the name or ARN of the Amazon SNS topic defined for notification of log file delivery. The maximum length is 256 characters. |
| `IncludeGlobalServiceEvents` | boolean | no |  | Specifies whether the trail is publishing events from global services such as IAM to the log files. Setting this value to `true` only delivers global service events to the trail if the trail is multi-Region or if the trail's home Region is the partition leader Region (for example, us-east-1). |
| `IsMultiRegionTrail` | boolean | no |  | Specifies whether the trail applies only to the current Region or to all Regions. The default is false. If the trail exists only in the current Region and this value is set to true, shadow trails (replications of the trail) will be created in the other Regions. If the trail exists in all Regions and this value is set to false, the trail will remain in the Region where it was created, and its shadow trails in other Regions will be deleted. As a best practice, consider using trails that log events in all Regions. |
| `EnableLogFileValidation` | boolean | no |  | Specifies whether log file validation is enabled. The default is false.<br>Note:<br>When you disable log file integrity validation, the chain of digest files is broken after one hour. CloudTrail does not create digest files for log files that were delivered during a period in which log file integrity validation was disabled. For example, if you enable log file integrity validation at noon on January 1, disable it at noon on January 2, and re-enable it at noon on January 10, digest files will not be created for the log files delivered from noon on January 2 to noon on January 10. The same applies whenever you stop CloudTrail logging or delete a trail. |
| `CloudWatchLogsLogGroupArn` | string | no |  | Specifies a log group name using an Amazon Resource Name (ARN), a unique identifier that represents the log group to which CloudTrail logs are delivered. You must use a log group that exists in your account.<br>Not required unless you specify `CloudWatchLogsRoleArn`. |
| `CloudWatchLogsRoleArn` | string | no |  | Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group. You must use a role that exists in your account. |
| `KmsKeyId` | string | no |  | Specifies the KMS key ID to use to encrypt the logs and digest files delivered by CloudTrail. The value can be an alias name prefixed by "alias/", a fully specified ARN to an alias, a fully specified ARN to a key, or a globally unique identifier.<br>CloudTrail also supports KMS multi-Region keys. For more information about multi-Region keys, see [Using multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>Examples:<br>- alias/MyAliasName<br>- arn:aws:kms:us-east-2:123456789012:alias/MyAliasName<br>- arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012<br>- 12345678-1234-1234-1234-123456789012 |
| `IsOrganizationTrail` | boolean | no |  | Specifies whether the trail is applied to all accounts in an organization in Organizations, or only for the current Amazon Web Services account. The default is false, and cannot be true unless the call is made on behalf of an Amazon Web Services account that is the management account for an organization in Organizations. If the trail is not an organization trail and this is set to `true`, the trail will be created in all Amazon Web Services accounts that belong to the organization. If the trail is an organization trail and this is set to `false`, the trail will remain in the current Amazon Web Services account but be deleted from all member accounts in the organization.<br>Note:<br>Only the management account for the organization can convert an organization trail to a non-organization trail, or convert a non-organization trail to an organization trail. |
| `RecursiveLogging` | boolean | no |  | Specifies whether recursive logging is enabled for the trail. If you set `RecursiveLogging` to `false`, CloudTrail suppresses events generated by CloudTrail when it delivers log files to your trail's destinations, including Amazon S3 and CloudWatch Logs. The default value is `true`. |

Response (`UpdateTrailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string |  | Specifies the name of the trail. |
| `S3BucketName` | string |  | Specifies the name of the Amazon S3 bucket designated for publishing log files. |
| `S3KeyPrefix` | string |  | Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file delivery. For more information, see [Finding Your IAM Log Files](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/get-and-view-cloudtrail-log-files.html#cloudtrail-find-log-files). |
| `SnsTopicName` | string | deprecated | This field is no longer in use. Use `SnsTopicARN`. |
| `SnsTopicARN` | string |  | Specifies the ARN of the Amazon SNS topic that CloudTrail uses to send notifications when log files are delivered. The following is the format of a topic ARN.<br>`arn:aws:sns:us-east-2:123456789012:MyTopic` |
| `IncludeGlobalServiceEvents` | boolean |  | Specifies whether the trail is publishing events from global services such as IAM to the log files. Setting this value to `true` only delivers global service events to the trail if the trail is multi-Region or if the trail's home Region is the partition leader Region (for example, us-east-1). |
| `IsMultiRegionTrail` | boolean |  | Specifies whether the trail exists in one Region or in all Regions. |
| `TrailARN` | string |  | Specifies the ARN of the trail that was updated. The following is the format of a trail ARN.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |
| `LogFileValidationEnabled` | boolean |  | Specifies whether log file integrity validation is enabled. |
| `CloudWatchLogsLogGroupArn` | string |  | Specifies the Amazon Resource Name (ARN) of the log group to which CloudTrail logs are delivered. |
| `CloudWatchLogsRoleArn` | string |  | Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group. |
| `KmsKeyId` | string |  | Specifies the KMS key ID that encrypts the logs and digest files delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `IsOrganizationTrail` | boolean |  | Specifies whether the trail is an organization trail. |
| `RecursiveLogging` | boolean |  | Specifies whether recursive logging is enabled for the trail. |

Errors: [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`CloudTrailInvalidClientTokenIdException`](shapes-1.md#cloudtrailinvalidclienttokenidexception), [`CloudWatchLogsDeliveryUnavailableException`](shapes-1.md#cloudwatchlogsdeliveryunavailableexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InsufficientS3BucketPolicyException`](shapes-1.md#insufficients3bucketpolicyexception), [`InsufficientSnsTopicPolicyException`](shapes-1.md#insufficientsnstopicpolicyexception), [`InvalidCloudWatchLogsLogGroupArnException`](shapes-1.md#invalidcloudwatchlogsloggrouparnexception), [`InvalidCloudWatchLogsRoleArnException`](shapes-1.md#invalidcloudwatchlogsrolearnexception), [`InvalidEventSelectorsException`](shapes-1.md#invalideventselectorsexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidKmsKeyIdException`](shapes-1.md#invalidkmskeyidexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3BucketNameException`](shapes-1.md#invalids3bucketnameexception), [`InvalidS3PrefixException`](shapes-1.md#invalids3prefixexception), [`InvalidSnsTopicNameException`](shapes-1.md#invalidsnstopicnameexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`KmsException`](shapes-1.md#kmsexception), [`KmsKeyDisabledException`](shapes-1.md#kmskeydisabledexception), [`KmsKeyNotFoundException`](shapes-1.md#kmskeynotfoundexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`S3BucketDoesNotExistException`](shapes-1.md#s3bucketdoesnotexistexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`TrailNotProvidedException`](shapes-1.md#trailnotprovidedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `UpdateTrail`: `SnsTopicName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudtrail/2013-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
