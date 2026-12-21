---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json
---

# AWS CloudTrail operations (cloudtrail) (part 1/2)

## Signature / Usage

Operations of `cloudtrail` (sdkId `CloudTrail`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddTags`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CloudTrail_20131101.AddTags
```

## Options / Props

### `AddTags`

- Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. Overwrites an existing tag's value when a new value is specified for an existing tag key. Tag key names must be unique; you cannot have two keys with the same name but different values. If you specify a key without a value, the tag will be created with the specified key and a value of null. You can tag a trail or event data store that applies to all Amazon Web Services Regions only from the Region in which the trail or event data store was created (also known as its home Region).
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.AddTags`
- CLI: `aws cloudtrail add-tags`
- boto3: `add_tags` (client `cloudtrail`)
- IAM actions: `cloudtrail:AddTags`
- Idempotent

Request (`AddTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes |  | Specifies the ARN of the trail, event data store, dashboard, or channel to which one or more tags will be added.<br>The format of a trail ARN is: `arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>The format of an event data store ARN is: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>The format of a dashboard ARN is: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>The format of a channel ARN is: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | Contains a list of tags, up to a limit of 50 |

Response (`AddTagsResponse`):

(no members)

Errors: [`ChannelARNInvalidException`](shapes-1.md#channelarninvalidexception), [`ChannelNotFoundException`](shapes-1.md#channelnotfoundexception), [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`TagsLimitExceededException`](shapes-1.md#tagslimitexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CancelQuery`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Cancels a query if the query is not in a terminated state, such as `CANCELLED`, `FAILED`, `TIMED_OUT`, or `FINISHED`. The ID of the query that you want to cancel is also required. When you run `CancelQuery`, the query status might show as `CANCELLED` even if the operation is not yet finished.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.CancelQuery`
- CLI: `aws cloudtrail cancel-query`
- boto3: `cancel_query` (client `cloudtrail`)
- IAM actions: `cloudtrail:CancelQuery`
- Idempotent

Request (`CancelQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$`; deprecated: EventDataStore is no longer required by CancelQueryRequest | The ARN (or the ID suffix of the ARN) of an event data store on which the specified query is running. |
| `QueryId` | string | yes | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the query that you want to cancel. The `QueryId` comes from the response of a `StartQuery` operation. |
| `EventDataStoreOwnerAccountId` | string | no | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Response (`CancelQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryId` | string | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the canceled query. |
| `QueryStatus` | [QueryStatus](shapes-1.md#querystatus) |  | Shows the status of a query after a `CancelQuery` request. Typically, the values shown are either `RUNNING` or `CANCELLED`. |
| `EventDataStoreOwnerAccountId` | string | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InactiveQueryException`](shapes-1.md#inactivequeryexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`QueryIdNotFoundException`](shapes-1.md#queryidnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateChannel`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Creates a channel for CloudTrail to ingest events from a partner or external source. After you create a channel, a CloudTrail Lake event data store can log events from the partner or source that you specify.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.CreateChannel`
- CLI: `aws cloudtrail create-channel`
- boto3: `create_channel` (client `cloudtrail`)
- IAM actions: `cloudtrail:AddTags`, `cloudtrail:CreateChannel`

Request (`CreateChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the channel. |
| `Source` | string | yes | length 1..256; pattern `.*` | The name of the partner or external event source. You cannot change this name after you create the channel. A maximum of one channel is allowed per source.<br>A source can be either `Custom` for all valid non-Amazon Web Services events, or the name of a partner event source. For information about the source names for available partners, see [Additional information about integration partners](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-event-data-store-integration.html#cloudtrail-lake-partner-information) in the CloudTrail User Guide. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | yes | length 1..200 | One or more event data stores to which events arriving through a channel will be logged. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 |  |

Response (`CreateChannelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the new channel. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the new channel. |
| `Source` | string | length 1..256; pattern `.*` | The partner or external event source name. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | length 1..200 | The event data stores that log the events arriving through the channel. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 |  |

Errors: [`ChannelAlreadyExistsException`](shapes-1.md#channelalreadyexistsexception), [`ChannelMaxLimitExceededException`](shapes-1.md#channelmaxlimitexceededexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSourceException`](shapes-1.md#invalidsourceexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`TagsLimitExceededException`](shapes-1.md#tagslimitexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateDashboard`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Creates a custom dashboard or the Highlights dashboard.<br>- Custom dashboards - Custom dashboards allow you to query events in any event data store type. You can add up to 10 widgets to a custom dashboard. You can manually refresh a custom dashboard, or you can set a refresh schedule.<br>- Highlights dashboard - You can create the Highlights dashboard to see a summary of key user activities and API usage across all your event data stores. CloudTrail Lake manages the Highlights dashboard and refreshes the dashboard every 6 hours. To create the Highlights dashboard, you must set and enable a refresh schedule.<br>CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh. CloudTrail must be granted permissions to run the `StartQuery` operation on your behalf. To provide permissions, run the `PutResourcePolicy` operation to attach a resource-based policy to each event data store. For more information, see [Example: Allow CloudTrail to run queries to populate a dashboard](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html#security_iam_resource-based-policy-examples-eds-dashboard) in the CloudTrail User Guide.<br>To set a refresh schedule, CloudTrail must be granted permissions to run the `StartDashboardRefresh` operation to refresh the dashboard on your behalf. To provide permissions, run the `PutResourcePolicy` operation to attach a resource-based policy to the dashboard. For more information, see [Resource-based policy example for a dashboard](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html#security_iam_resource-based-policy-examples-dashboards) in the CloudTrail User Guide.<br>For more information about dashboards, see [CloudTrail Lake dashboards](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-dashboard.html) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.CreateDashboard`
- CLI: `aws cloudtrail create-dashboard`
- boto3: `create_dashboard` (client `cloudtrail`)
- IAM actions: `cloudtrail:AddTags`, `cloudtrail:CreateDashboard`, `cloudtrail:StartDashboardRefresh`, `cloudtrail:StartQuery`
- Idempotent

Request (`CreateDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..128; pattern `^[a-zA-Z0-9_\-]+$` | The name of the dashboard. The name must be unique to your account.<br>To create the Highlights dashboard, the name must be `AWSCloudTrail-Highlights`. |
| `RefreshSchedule` | [RefreshSchedule](shapes-1.md#refreshschedule) | no |  | The refresh schedule configuration for the dashboard.<br>To create the Highlights dashboard, you must set a refresh schedule and set the `Status` to `ENABLED`. The `Unit` for the refresh schedule must be `HOURS` and the `Value` must be `6`. |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 |  |
| `TerminationProtectionEnabled` | boolean | no |  | Specifies whether termination protection is enabled for the dashboard. If termination protection is enabled, you cannot delete the dashboard until termination protection is disabled. |
| `Widgets` | list<[RequestWidget](shapes-1.md#requestwidget)> | no |  | An array of widgets for a custom dashboard. A custom dashboard can have a maximum of ten widgets.<br>You do not need to specify widgets for the Highlights dashboard. |

Response (`CreateDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DashboardArn` | string | pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN for the dashboard. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-]+$` | The name of the dashboard. |
| `Type` | [DashboardType](shapes-1.md#dashboardtype) |  | The dashboard type. |
| `Widgets` | list<[Widget](shapes-1.md#widget)> |  | An array of widgets for the dashboard. |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | length 0..200 |  |
| `RefreshSchedule` | [RefreshSchedule](shapes-1.md#refreshschedule) |  | The refresh schedule for the dashboard, if configured. |
| `TerminationProtectionEnabled` | boolean |  | Indicates whether termination protection is enabled for the dashboard. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InvalidQueryStatementException`](shapes-1.md#invalidquerystatementexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateEventDataStore`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Creates a new event data store.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.CreateEventDataStore`
- CLI: `aws cloudtrail create-event-data-store`
- boto3: `create_event_data_store` (client `cloudtrail`)
- IAM actions: `cloudtrail:AddTags`, `cloudtrail:CreateEventDataStore`

Request (`CreateEventDataStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the event data store. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> | no |  | The advanced event selectors to use to select the events for the data store. You can configure up to five advanced event selectors for each event data store.<br>For more information about how to use advanced event selectors to log CloudTrail events, see [Log events by using advanced event selectors](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html#creating-data-event-selectors-advanced) in the CloudTrail User Guide.<br>For more information about how to use advanced event selectors to include Config configuration items in your event data store, see [Create an event data store for Config configuration items](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-eds-cli.html#lake-cli-create-eds-config) in the CloudTrail User Guide.<br>For more information about how to use advanced event selectors to include events outside of Amazon Web Services events in your event data store, see [Create an integration to log events from outside Amazon Web Services](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-integrations-cli.html#lake-cli-create-integration) in the CloudTrail User Guide. |
| `MultiRegionEnabled` | boolean | no |  | Specifies whether the event data store includes events from all Regions, or only from the Region in which the event data store is created. |
| `OrganizationEnabled` | boolean | no |  | Specifies whether an event data store collects events logged for an organization in Organizations. |
| `RetentionPeriod` | integer | no | range 7..3653 | The retention period of the event data store, in days. If `BillingMode` is set to `EXTENDABLE_RETENTION_PRICING`, you can set a retention period of up to 3653 days, the equivalent of 10 years. If `BillingMode` is set to `FIXED_RETENTION_PRICING`, you can set a retention period of up to 2557 days, the equivalent of seven years.<br>CloudTrail Lake determines whether to retain an event by checking if the `eventTime` of the event is within the specified retention period. For example, if you set a retention period of 90 days, CloudTrail will remove events when the `eventTime` is older than 90 days.<br>Note:<br>If you plan to copy trail events to this event data store, we recommend that you consider both the age of the events that you want to copy as well as how long you want to keep the copied events in your event data store. For example, if you copy trail events that are 5 years old and specify a retention period of 7 years, the event data store will retain those events for two years. |
| `TerminationProtectionEnabled` | boolean | no |  | Specifies whether termination protection is enabled for the event data store. If termination protection is enabled, you cannot delete the event data store until termination protection is disabled. |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 |  |
| `KmsKeyId` | string | no | length 1..350; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the KMS key ID to use to encrypt the events delivered by CloudTrail. The value can be an alias name prefixed by `alias/`, a fully specified ARN to an alias, a fully specified ARN to a key, or a globally unique identifier.<br>Important:<br>Disabling or deleting the KMS key, or removing CloudTrail permissions on the key, prevents CloudTrail from logging events to the event data store, and prevents users from querying the data in the event data store that was encrypted with the key. After you associate an event data store with a KMS key, the KMS key cannot be removed or changed. Before you disable or delete a KMS key that you are using with an event data store, delete or back up your event data store.<br>CloudTrail also supports KMS multi-Region keys. For more information about multi-Region keys, see [Using multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>Examples:<br>- `alias/MyAliasName`<br>- `arn:aws:kms:us-east-2:123456789012:alias/MyAliasName`<br>- `arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- `12345678-1234-1234-1234-123456789012` |
| `StartIngestion` | boolean | no |  | Specifies whether the event data store should start ingesting live events. The default is true. |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode for the event data store determines the cost for ingesting events and the default and maximum retention period for the event data store.<br>The following are the possible values:<br>- `EXTENDABLE_RETENTION_PRICING` - This billing mode is generally recommended if you want a flexible retention period of up to 3653 days (about 10 years). The default retention period for this billing mode is 366 days.<br>- `FIXED_RETENTION_PRICING` - This billing mode is recommended if you expect to ingest more than 25 TB of event data per month and need a retention period of up to 2557 days (about 7 years). The default retention period for this billing mode is 2557 days.<br>The default value is `EXTENDABLE_RETENTION_PRICING`.<br>For more information about CloudTrail pricing, see [CloudTrail Pricing](http://aws.amazon.com/cloudtrail/pricing/) and [Managing CloudTrail Lake costs](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-manage-costs.html). |

Response (`CreateEventDataStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the event data store. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the event data store. |
| `Status` | [EventDataStoreStatus](shapes-1.md#eventdatastorestatus) |  | The status of event data store creation. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> |  | The advanced event selectors that were used to select the events for the data store. |
| `MultiRegionEnabled` | boolean |  | Indicates whether the event data store collects events from all Regions, or only from the Region in which it was created. |
| `OrganizationEnabled` | boolean |  | Indicates whether an event data store is collecting logged events for an organization in Organizations. |
| `RetentionPeriod` | integer | range 7..3653 | The retention period of an event data store, in days. |
| `TerminationProtectionEnabled` | boolean |  | Indicates whether termination protection is enabled for the event data store. |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | length 0..200 |  |
| `CreatedTimestamp` | timestamp |  | The timestamp that shows when the event data store was created. |
| `UpdatedTimestamp` | timestamp |  | The timestamp that shows when an event data store was updated, if applicable. `UpdatedTimestamp` is always either the same or newer than the time shown in `CreatedTimestamp`. |
| `KmsKeyId` | string | length 1..350; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode for the event data store. |

Errors: [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreAlreadyExistsException`](shapes-1.md#eventdatastorealreadyexistsexception), [`EventDataStoreMaxLimitExceededException`](shapes-1.md#eventdatastoremaxlimitexceededexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InvalidEventSelectorsException`](shapes-1.md#invalideventselectorsexception), [`InvalidKmsKeyIdException`](shapes-1.md#invalidkmskeyidexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`KmsKeyNotFoundException`](shapes-1.md#kmskeynotfoundexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateTrail`

- Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.CreateTrail`
- CLI: `aws cloudtrail create-trail`
- boto3: `create_trail` (client `cloudtrail`)
- IAM actions: `cloudtrail:AddTags`, `cloudtrail:CreateTrail`, `iam:PassRole`
- Idempotent

Request (`CreateTrailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Specifies the name of the trail. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (\_), or dashes (-)<br>- Start with a letter or number, and end with a letter or number<br>- Be between 3 and 128 characters<br>- Have no adjacent periods, underscores or dashes. Names like `my-_namespace` and `my--namespace` are not valid.<br>- Not be in IP address format (for example, 192.168.5.4) |
| `S3BucketName` | string | yes |  | Specifies the name of the Amazon S3 bucket designated for publishing log files. For information about bucket naming rules, see [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) in the Amazon Simple Storage Service User Guide. |
| `S3KeyPrefix` | string | no |  | Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file delivery. For more information, see [Finding Your CloudTrail Log Files](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/get-and-view-cloudtrail-log-files.html#cloudtrail-find-log-files). The maximum length is 200 characters. |
| `SnsTopicName` | string | no |  | Specifies the name or ARN of the Amazon SNS topic defined for notification of log file delivery. The maximum length is 256 characters. |
| `IncludeGlobalServiceEvents` | boolean | no |  | Specifies whether the trail is publishing events from global services such as IAM to the log files. Setting this value to `true` only delivers global service events to the trail if the trail is multi-Region or if the trail's home Region is the partition leader Region (for example, us-east-1). |
| `IsMultiRegionTrail` | boolean | no |  | Specifies whether the trail is created in the current Region or in all Regions. The default is false, which creates a trail only in the Region where you are signed in. As a best practice, consider creating trails that log events in all Regions. |
| `EnableLogFileValidation` | boolean | no |  | Specifies whether log file integrity validation is enabled. The default is false.<br>Note:<br>When you disable log file integrity validation, the chain of digest files is broken after one hour. CloudTrail does not create digest files for log files that were delivered during a period in which log file integrity validation was disabled. For example, if you enable log file integrity validation at noon on January 1, disable it at noon on January 2, and re-enable it at noon on January 10, digest files will not be created for the log files delivered from noon on January 2 to noon on January 10. The same applies whenever you stop CloudTrail logging or delete a trail. |
| `CloudWatchLogsLogGroupArn` | string | no |  | Specifies a log group name using an Amazon Resource Name (ARN), a unique identifier that represents the log group to which CloudTrail logs will be delivered. You must use a log group that exists in your account.<br>Not required unless you specify `CloudWatchLogsRoleArn`. |
| `CloudWatchLogsRoleArn` | string | no |  | Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group. You must use a role that exists in your account. |
| `KmsKeyId` | string | no |  | Specifies the KMS key ID to use to encrypt the logs and digest files delivered by CloudTrail. The value can be an alias name prefixed by `alias/`, a fully specified ARN to an alias, a fully specified ARN to a key, or a globally unique identifier.<br>CloudTrail also supports KMS multi-Region keys. For more information about multi-Region keys, see [Using multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>Examples:<br>- `alias/MyAliasName`<br>- `arn:aws:kms:us-east-2:123456789012:alias/MyAliasName`<br>- `arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012`<br>- `12345678-1234-1234-1234-123456789012` |
| `IsOrganizationTrail` | boolean | no |  | Specifies whether the trail is created for all accounts in an organization in Organizations, or only for the current Amazon Web Services account. The default is false, and cannot be true unless the call is made on behalf of an Amazon Web Services account that is the management account or delegated administrator account for an organization in Organizations. |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 |  |
| `RecursiveLogging` | boolean | no |  | Specifies whether recursive logging is enabled for the trail. If you set `RecursiveLogging` to `false`, CloudTrail suppresses events generated by CloudTrail when it delivers log files to your trail's destinations, including Amazon S3 and CloudWatch Logs. The default value is `true`. |

Response (`CreateTrailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string |  | Specifies the name of the trail. |
| `S3BucketName` | string |  | Specifies the name of the Amazon S3 bucket designated for publishing log files. |
| `S3KeyPrefix` | string |  | Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file delivery. For more information, see [Finding Your CloudTrail Log Files](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/get-and-view-cloudtrail-log-files.html#cloudtrail-find-log-files). |
| `SnsTopicName` | string | deprecated | This field is no longer in use. Use `SnsTopicARN`. |
| `SnsTopicARN` | string |  | Specifies the ARN of the Amazon SNS topic that CloudTrail uses to send notifications when log files are delivered. The format of a topic ARN is:<br>`arn:aws:sns:us-east-2:123456789012:MyTopic` |
| `IncludeGlobalServiceEvents` | boolean |  | Specifies whether the trail is publishing events from global services such as IAM to the log files. Setting this value to `true` only delivers global service events to the trail if the trail is multi-Region or if the trail's home Region is the partition leader Region (for example, us-east-1). |
| `IsMultiRegionTrail` | boolean |  | Specifies whether the trail exists in one Region or in all Regions. |
| `TrailARN` | string |  | Specifies the ARN of the trail that was created. The format of a trail ARN is:<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |
| `LogFileValidationEnabled` | boolean |  | Specifies whether log file integrity validation is enabled. |
| `CloudWatchLogsLogGroupArn` | string |  | Specifies the Amazon Resource Name (ARN) of the log group to which CloudTrail logs will be delivered. |
| `CloudWatchLogsRoleArn` | string |  | Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group. |
| `KmsKeyId` | string |  | Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `IsOrganizationTrail` | boolean |  | Specifies whether the trail is an organization trail. |
| `RecursiveLogging` | boolean |  | Specifies whether recursive logging is enabled for the trail. |

Errors: [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`CloudTrailInvalidClientTokenIdException`](shapes-1.md#cloudtrailinvalidclienttokenidexception), [`CloudWatchLogsDeliveryUnavailableException`](shapes-1.md#cloudwatchlogsdeliveryunavailableexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InsufficientS3BucketPolicyException`](shapes-1.md#insufficients3bucketpolicyexception), [`InsufficientSnsTopicPolicyException`](shapes-1.md#insufficientsnstopicpolicyexception), [`InvalidCloudWatchLogsLogGroupArnException`](shapes-1.md#invalidcloudwatchlogsloggrouparnexception), [`InvalidCloudWatchLogsRoleArnException`](shapes-1.md#invalidcloudwatchlogsrolearnexception), [`InvalidKmsKeyIdException`](shapes-1.md#invalidkmskeyidexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3BucketNameException`](shapes-1.md#invalids3bucketnameexception), [`InvalidS3PrefixException`](shapes-1.md#invalids3prefixexception), [`InvalidSnsTopicNameException`](shapes-1.md#invalidsnstopicnameexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`KmsException`](shapes-1.md#kmsexception), [`KmsKeyDisabledException`](shapes-1.md#kmskeydisabledexception), [`KmsKeyNotFoundException`](shapes-1.md#kmskeynotfoundexception), [`MaximumNumberOfTrailsExceededException`](shapes-1.md#maximumnumberoftrailsexceededexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`S3BucketDoesNotExistException`](shapes-1.md#s3bucketdoesnotexistexception), [`TagsLimitExceededException`](shapes-1.md#tagslimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailAlreadyExistsException`](shapes-1.md#trailalreadyexistsexception), [`TrailNotProvidedException`](shapes-1.md#trailnotprovidedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteChannel`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Deletes a channel.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DeleteChannel`
- CLI: `aws cloudtrail delete-channel`
- boto3: `delete_channel` (client `cloudtrail`)
- IAM actions: `cloudtrail:DeleteChannel`

Request (`DeleteChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Channel` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN or the `UUID` value of the channel that you want to delete. |

Response (`DeleteChannelResponse`):

(no members)

Errors: [`ChannelARNInvalidException`](shapes-1.md#channelarninvalidexception), [`ChannelNotFoundException`](shapes-1.md#channelnotfoundexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteDashboard`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Deletes the specified dashboard. You cannot delete a dashboard that has termination protection enabled.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DeleteDashboard`
- CLI: `aws cloudtrail delete-dashboard`
- boto3: `delete_dashboard` (client `cloudtrail`)
- IAM actions: `cloudtrail:DeleteDashboard`
- Idempotent

Request (`DeleteDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | yes | pattern `^[a-zA-Z0-9._/\-:]+$` | The name or ARN for the dashboard. |

Response (`DeleteDashboardResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteEventDataStore`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Disables the event data store specified by `EventDataStore`, which accepts an event data store ARN. After you run `DeleteEventDataStore`, the event data store enters a `PENDING_DELETION` state, and is automatically deleted after a wait period of seven days. `TerminationProtectionEnabled` must be set to `False` on the event data store and the `FederationStatus` must be `DISABLED`. You cannot delete an event data store if `TerminationProtectionEnabled` is `True` or the `FederationStatus` is `ENABLED`.<br>After you run `DeleteEventDataStore` on an event data store, you cannot run `ListQueries`, `DescribeQuery`, or `GetQueryResults` on queries that are using an event data store in a `PENDING_DELETION` state. An event data store in the `PENDING_DELETION` state does not incur costs.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DeleteEventDataStore`
- CLI: `aws cloudtrail delete-event-data-store`
- boto3: `delete_event_data_store` (client `cloudtrail`)
- IAM actions: `cloudtrail:DeleteEventDataStore`

Request (`DeleteEventDataStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or the ID suffix of the ARN) of the event data store to delete. |

Response (`DeleteEventDataStoreResponse`):

(no members)

Errors: [`ChannelExistsForEDSException`](shapes-1.md#channelexistsforedsexception), [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreFederationEnabledException`](shapes-1.md#eventdatastorefederationenabledexception), [`EventDataStoreHasOngoingImportException`](shapes-1.md#eventdatastorehasongoingimportexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`EventDataStoreTerminationProtectedException`](shapes-1.md#eventdatastoreterminationprotectedexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteResourcePolicy`

- Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DeleteResourcePolicy`
- CLI: `aws cloudtrail delete-resource-policy`
- boto3: `delete_resource_policy` (client `cloudtrail`)
- IAM actions: `cloudtrail:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel you're deleting the resource-based policy from.<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceARNNotValidException`](shapes-1.md#resourcearnnotvalidexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourcePolicyNotFoundException`](shapes-1.md#resourcepolicynotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteTrail`

- Deletes a trail. This operation must be called from the Region in which the trail was created. `DeleteTrail` cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all Regions.<br>Important:<br>While deleting a CloudTrail trail is an irreversible action, CloudTrail does not delete log files in the Amazon S3 bucket for that trail, the Amazon S3 bucket itself, or the CloudWatchlog group to which the trail delivers events. Deleting a multi-Region trail will stop logging of events in all Amazon Web Services Regions enabled in your Amazon Web Services account. Deleting a single-Region trail will stop logging of events in that Region only. It will not stop logging of events in other Regions even if the trails in those other Regions have identical names to the deleted trail.<br>For information about account closure and deletion of CloudTrail trails, see [https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html).
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DeleteTrail`
- CLI: `aws cloudtrail delete-trail`
- boto3: `delete_trail` (client `cloudtrail`)
- IAM actions: `cloudtrail:DeleteTrail`
- Idempotent

Request (`DeleteTrailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Specifies the name or the CloudTrail ARN of the trail to be deleted. The following is the format of a trail ARN. `arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |

Response (`DeleteTrailResponse`):

(no members)

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeregisterOrganizationDelegatedAdmin`

- Removes CloudTrail delegated administrator permissions from a member account in an organization.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DeregisterOrganizationDelegatedAdmin`
- CLI: `aws cloudtrail deregister-organization-delegated-admin`
- boto3: `deregister_organization_delegated_admin` (client `cloudtrail`)
- IAM actions: `cloudtrail:DeregisterOrganizationDelegatedAdmin`
- Idempotent

Request (`DeregisterOrganizationDelegatedAdminRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegatedAdminAccountId` | string | yes | length 12..16; pattern `^\d+$` | A delegated administrator account ID. This is a member account in an organization that is currently designated as a delegated administrator. |

Response (`DeregisterOrganizationDelegatedAdminResponse`):

(no members)

Errors: [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AccountNotRegisteredException`](shapes-1.md#accountnotregisteredexception), [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotOrganizationManagementAccountException`](shapes-1.md#notorganizationmanagementaccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeQuery`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns metadata about a query, including query run time in milliseconds, number of events scanned and matched, and query status. If the query results were delivered to an S3 bucket, the response also provides the S3 URI and the delivery status.<br>You must specify either `QueryId` or `QueryAlias`. Specifying the `QueryAlias` parameter returns information about the last query run for the alias. You can provide `RefreshId` along with `QueryAlias` to view the query results of a dashboard query for the specified `RefreshId`.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DescribeQuery`
- CLI: `aws cloudtrail describe-query`
- boto3: `describe_query` (client `cloudtrail`)
- IAM actions: `cloudtrail:DescribeQuery`
- Idempotent

Request (`DescribeQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$`; deprecated: EventDataStore is no longer required by DescribeQueryRequest | The ARN (or the ID suffix of the ARN) of an event data store on which the specified query was run. |
| `QueryId` | string | no | length 36..36; pattern `^[a-f0-9\-]+$` | The query ID. |
| `QueryAlias` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9._\-]*$` | The alias that identifies a query template. |
| `RefreshId` | string | no | length 10..20; pattern `^\d+$` | The ID of the dashboard refresh. |
| `EventDataStoreOwnerAccountId` | string | no | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Response (`DescribeQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryId` | string | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the query. |
| `QueryString` | string | length 1..10000; pattern `^(?s)` | The SQL code of a query. |
| `QueryStatus` | [QueryStatus](shapes-1.md#querystatus) |  | The status of a query. Values for `QueryStatus` include `QUEUED`, `RUNNING`, `FINISHED`, `FAILED`, `TIMED_OUT`, or `CANCELLED` |
| `QueryStatistics` | [QueryStatisticsForDescribeQuery](shapes-1.md#querystatisticsfordescribequery) |  | Metadata about a query, including the number of events that were matched, the total number of events scanned, the query run time in milliseconds, and the query's creation time. |
| `ErrorMessage` | string | length 4..1000; pattern `.*` | The error message returned if a query failed. |
| `DeliveryS3Uri` | string | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The URI for the S3 bucket where CloudTrail delivered query results, if applicable. |
| `DeliveryStatus` | [DeliveryStatus](shapes-1.md#deliverystatus) |  | The delivery status. |
| `Prompt` | string | length 3..500; pattern `^[ -~\n]*$` | The prompt used for a generated query. For information about generated queries, see [Create CloudTrail Lake queries from natural language prompts](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-query-generator.html) in the CloudTrail user guide. |
| `EventDataStoreOwnerAccountId` | string | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`QueryIdNotFoundException`](shapes-1.md#queryidnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeTrails`

- Retrieves settings for one or more trails associated with the current Region for your account.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DescribeTrails`
- CLI: `aws cloudtrail describe-trails`
- boto3: `describe_trails` (client `cloudtrail`)
- IAM actions: `cloudtrail:DescribeTrails`
- Idempotent

Request (`DescribeTrailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trailNameList` | list<string> | no |  | Specifies a list of trail names, trail ARNs, or both, of the trails to describe. The format of a trail ARN is:<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>If an empty list is specified, information for the trail in the current Region is returned.<br>- If an empty list is specified and `IncludeShadowTrails` is false, then information for all trails in the current Region is returned.<br>- If an empty list is specified and IncludeShadowTrails is null or true, then information for all trails in the current Region and any associated shadow trails in other Regions is returned.<br>Note:<br>If one or more trail names are specified, information is returned only if the names match the names of trails belonging only to the current Region and current account. To return information about a trail in another Region, you must specify its trail ARN. |
| `includeShadowTrails` | boolean | no |  | Specifies whether to include shadow trails in the response. A shadow trail is the replication in a Region of a trail that was created in a different Region, or in the case of an organization trail, the replication of an organization trail in member accounts. If you do not include shadow trails, organization trails in a member account and Region replication trails will not be returned. The default is true. |

Response (`DescribeTrailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `trailList` | list<[Trail](shapes-1.md#trail)> |  | The list of trail objects. Trail objects with string values are only returned if values for the objects exist in a trail's configuration. For example, `SNSTopicName` and `SNSTopicARN` are only returned in results if a trail is configured to send SNS notifications. Similarly, `KMSKeyId` only appears in results if a trail's log files are encrypted with KMS customer managed keys. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DisableFederation`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Disables Lake query federation on the specified event data store. When you disable federation, CloudTrail disables the integration with Glue, Lake Formation, and Amazon Athena. After disabling Lake query federation, you can no longer query your event data in Amazon Athena.<br>No CloudTrail Lake data is deleted when you disable federation and you can continue to run queries in CloudTrail Lake.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.DisableFederation`
- CLI: `aws cloudtrail disable-federation`
- boto3: `disable_federation` (client `cloudtrail`)
- IAM actions: `cloudtrail:DisableFederation`

Request (`DisableFederationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the event data store for which you want to disable Lake query federation. |

Response (`DisableFederationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the event data store for which you disabled Lake query federation. |
| `FederationStatus` | [FederationStatus](shapes-1.md#federationstatus) |  | The federation status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `EnableFederation`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Enables Lake query federation on the specified event data store. Federating an event data store lets you view the metadata associated with the event data store in the Glue [Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/components-overview.html#data-catalog-intro) and run SQL queries against your event data using Amazon Athena. The table metadata stored in the Glue Data Catalog lets the Athena query engine know how to find, read, and process the data that you want to query.<br>When you enable Lake query federation, CloudTrail creates a managed database named `aws:cloudtrail` (if the database doesn't already exist) and a managed federated table in the Glue Data Catalog. The event data store ID is used for the table name. CloudTrail registers the role ARN and event data store in [Lake Formation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-federation-lake-formation.html), the service responsible for allowing fine-grained access control of the federated resources in the Glue Data Catalog.<br>For more information about Lake query federation, see [Federate an event data store](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-federation.html).
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.EnableFederation`
- CLI: `aws cloudtrail enable-federation`
- boto3: `enable_federation` (client `cloudtrail`)
- IAM actions: `cloudtrail:EnableFederation`, `iam:PassRole`

Request (`EnableFederationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the event data store for which you want to enable Lake query federation. |
| `FederationRoleArn` | string | yes | length 3..125; pattern `^[a-zA-Z0-9._/\-:@=\+,\.]+$` | The ARN of the federation role to use for the event data store. Amazon Web Services services like Lake Formation use this federation role to access data for the federated event data store. The federation role must exist in your account and provide the [required minimum permissions](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-federation.html#query-federation-permissions-role). |

Response (`EnableFederationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the event data store for which you enabled Lake query federation. |
| `FederationStatus` | [FederationStatus](shapes-1.md#federationstatus) |  | The federation status. |
| `FederationRoleArn` | string | length 3..125; pattern `^[a-zA-Z0-9._/\-:@=\+,\.]+$` | The ARN of the federation role. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreFederationEnabledException`](shapes-1.md#eventdatastorefederationenabledexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GenerateQuery`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Generates a query from a natural language prompt. This operation uses generative artificial intelligence (generative AI) to produce a ready-to-use SQL query from the prompt.<br>The prompt can be a question or a statement about the event data in your event data store. For example, you can enter prompts like "What are my top errors in the past month?" and “Give me a list of users that used SNS.”<br>The prompt must be in English. For information about limitations, permissions, and supported Regions, see [Create CloudTrail Lake queries from natural language prompts](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-query-generator.html) in the CloudTrail user guide.<br>Note:<br>Do not include any personally identifying, confidential, or sensitive information in your prompts.<br>This feature uses generative AI large language models (LLMs); we recommend double-checking the LLM response.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GenerateQuery`
- CLI: `aws cloudtrail generate-query`
- boto3: `generate_query` (client `cloudtrail`)
- IAM actions: `cloudtrail:GenerateQuery`
- Idempotent

Request (`GenerateQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStores` | list<string> | yes | length 1..1 | The ARN (or ID suffix of the ARN) of the event data store that you want to query. You can only specify one event data store. |
| `Prompt` | string | yes | length 3..500; pattern `^[ -~\n]*$` | The prompt that you want to use to generate the query. The prompt must be in English. For example prompts, see [Example prompts](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-query-generator.html#lake-query-generator-examples) in the CloudTrail user guide. |

Response (`GenerateQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryStatement` | string | length 1..10000; pattern `^(?s)` | The SQL query statement generated from the prompt. |
| `QueryAlias` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9._\-]*$` | An alias that identifies the prompt. When you run the `StartQuery` operation, you can pass in either the `QueryAlias` or `QueryStatement` parameter. |
| `EventDataStoreOwnerAccountId` | string | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`GenerateResponseException`](shapes-1.md#generateresponseexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetChannel`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns information about a specific channel.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetChannel`
- CLI: `aws cloudtrail get-channel`
- boto3: `get_channel` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetChannel`
- Idempotent

Request (`GetChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Channel` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN or `UUID` of a channel. |

Response (`GetChannelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChannelArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of an channel returned by a `GetChannel` request. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the CloudTrail channel. For service-linked channels, the name is `aws-service-channel/service-name/custom-suffix` where `service-name` represents the name of the Amazon Web Services service that created the channel and `custom-suffix` represents the suffix generated by the Amazon Web Services service. |
| `Source` | string | length 1..256; pattern `.*` | The source for the CloudTrail channel. |
| `SourceConfig` | [SourceConfig](shapes-1.md#sourceconfig) |  | Provides information about the advanced event selectors configured for the channel, and whether the channel applies to all Regions or a single Region. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | length 1..200 | The destinations for the channel. For channels created for integrations, the destinations are the event data stores that log events arriving through the channel. For service-linked channels, the destination is the Amazon Web Services service that created the service-linked channel to receive events. |
| `IngestionStatus` | [IngestionStatus](shapes-1.md#ingestionstatus) |  | A table showing information about the most recent successful and failed attempts to ingest events. |

Errors: [`ChannelARNInvalidException`](shapes-1.md#channelarninvalidexception), [`ChannelNotFoundException`](shapes-1.md#channelnotfoundexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetDashboard`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns the specified dashboard.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetDashboard`
- CLI: `aws cloudtrail get-dashboard`
- boto3: `get_dashboard` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetDashboard`
- Idempotent

Request (`GetDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | yes | pattern `^[a-zA-Z0-9._/\-:]+$` | The name or ARN for the dashboard. |

Response (`GetDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DashboardArn` | string | pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN for the dashboard. |
| `Type` | [DashboardType](shapes-1.md#dashboardtype) |  | The type of dashboard. |
| `Status` | [DashboardStatus](shapes-1.md#dashboardstatus) |  | The status of the dashboard. |
| `Widgets` | list<[Widget](shapes-1.md#widget)> |  | An array of widgets for the dashboard. |
| `RefreshSchedule` | [RefreshSchedule](shapes-1.md#refreshschedule) |  | The refresh schedule for the dashboard, if configured. |
| `CreatedTimestamp` | timestamp |  | The timestamp that shows when the dashboard was created. |
| `UpdatedTimestamp` | timestamp |  | The timestamp that shows when the dashboard was last updated. |
| `LastRefreshId` | string | length 10..20; pattern `^\d+$` | The ID of the last dashboard refresh. |
| `LastRefreshFailureReason` | string | length 4..1000; pattern `.*` | Provides information about failures for the last scheduled refresh. |
| `TerminationProtectionEnabled` | boolean |  | Indicates whether termination protection is enabled for the dashboard. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetEventConfiguration`

- Retrieves the current event configuration settings for the specified event data store or trail. The response includes maximum event size configuration, the context key selectors configured for the event data store, and any aggregation settings configured for the trail.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetEventConfiguration`
- CLI: `aws cloudtrail get-event-configuration`
- boto3: `get_event_configuration` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetEventConfiguration`
- Idempotent

Request (`GetEventConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | no |  | The name of the trail for which you want to retrieve event configuration settings. |
| `EventDataStore` | string | no |  | The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which you want to retrieve event configuration settings. |

Response (`GetEventConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | The Amazon Resource Name (ARN) of the trail for which the event configuration settings are returned. |
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which the event configuration settings are returned. |
| `MaxEventSize` | [MaxEventSize](shapes-1.md#maxeventsize) |  | The maximum allowed size for events stored in the specified event data store. |
| `ContextKeySelectors` | list<[ContextKeySelector](shapes-1.md#contextkeyselector)> | length 0..2 | The list of context key selectors that are configured for the event data store. |
| `AggregationConfigurations` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | length 0..1 | The list of aggregation configurations that are configured for the trail. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidEventDataStoreStatusException`](shapes-1.md#invalideventdatastorestatusexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetEventDataStore`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns information about an event data store specified as either an ARN or the ID portion of the ARN.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetEventDataStore`
- CLI: `aws cloudtrail get-event-data-store`
- boto3: `get_event_data_store` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetEventDataStore`
- Idempotent

Request (`GetEventDataStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the event data store about which you want information. |

Response (`GetEventDataStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The event data store Amazon Resource Number (ARN). |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the event data store. |
| `Status` | [EventDataStoreStatus](shapes-1.md#eventdatastorestatus) |  | The status of an event data store. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> |  | The advanced event selectors used to select events for the data store. |
| `MultiRegionEnabled` | boolean |  | Indicates whether the event data store includes events from all Regions, or only from the Region in which it was created. |
| `OrganizationEnabled` | boolean |  | Indicates whether an event data store is collecting logged events for an organization in Organizations. |
| `RetentionPeriod` | integer | range 7..3653 | The retention period of the event data store, in days. |
| `TerminationProtectionEnabled` | boolean |  | Indicates that termination protection is enabled. |
| `CreatedTimestamp` | timestamp |  | The timestamp of the event data store's creation. |
| `UpdatedTimestamp` | timestamp |  | Shows the time that an event data store was updated, if applicable. `UpdatedTimestamp` is always either the same or newer than the time shown in `CreatedTimestamp`. |
| `KmsKeyId` | string | length 1..350; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode for the event data store. |
| `FederationStatus` | [FederationStatus](shapes-1.md#federationstatus) |  | Indicates the [Lake query federation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-federation.html) status. The status is `ENABLED` if Lake query federation is enabled, or `DISABLED` if Lake query federation is disabled. You cannot delete an event data store if the `FederationStatus` is `ENABLED`. |
| `FederationRoleArn` | string | length 3..125; pattern `^[a-zA-Z0-9._/\-:@=\+,\.]+$` | If Lake query federation is enabled, provides the ARN of the federation role used to access the resources for the federated event data store. |
| `PartitionKeys` | list<[PartitionKey](shapes-1.md#partitionkey)> | length 0..2 | The partition keys for the event data store. To improve query performance and efficiency, CloudTrail Lake organizes event data into partitions based on values derived from partition keys. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetEventSelectors`

- Describes the settings for the event selectors that you configured for your trail. The information returned for your event selectors includes the following:<br>- If your event selector includes read-only events, write-only events, or all events. This applies to management events, data events, and network activity events.<br>- If your event selector includes management events.<br>- If your event selector includes network activity events, the event sources for which you are logging network activity events.<br>- If your event selector includes data events, the resources on which you are logging data events.<br>For more information about logging management, data, and network activity events, see the following topics in the CloudTrail User Guide:<br>- [Logging management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html)<br>- [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html)<br>- [Logging network activity events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-network-events-with-cloudtrail.html)
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetEventSelectors`
- CLI: `aws cloudtrail get-event-selectors`
- boto3: `get_event_selectors` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetEventSelectors`
- Idempotent

Request (`GetEventSelectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | yes |  | Specifies the name of the trail or trail ARN. If you specify a trail name, the string must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (\_), or dashes (-)<br>- Start with a letter or number, and end with a letter or number<br>- Be between 3 and 128 characters<br>- Have no adjacent periods, underscores or dashes. Names like `my-_namespace` and `my--namespace` are not valid.<br>- Not be in IP address format (for example, 192.168.5.4)<br>If you specify a trail ARN, it must be in the format:<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |

Response (`GetEventSelectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | The specified trail ARN that has the event selectors. |
| `EventSelectors` | list<[EventSelector](shapes-1.md#eventselector)> |  | The event selectors that are configured for the trail. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> |  | The advanced event selectors that are configured for the trail. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetImport`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns information about a specific import.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetImport`
- CLI: `aws cloudtrail get-import`
- boto3: `get_import` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetImport`

Request (`GetImportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportId` | string | yes | length 36..36; pattern `^[a-f0-9\-]+$` | The ID for the import. |

Response (`GetImportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportId` | string | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the import. |
| `Destinations` | list<string> | length 1..1 | The ARN of the destination event data store. |
| `ImportSource` | [ImportSource](shapes-1.md#importsource) |  | The source S3 bucket. |
| `StartEventTime` | timestamp |  | Used with `EndEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. |
| `EndEventTime` | timestamp |  | Used with `StartEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) |  | The status of the import. |
| `CreatedTimestamp` | timestamp |  | The timestamp of the import's creation. |
| `UpdatedTimestamp` | timestamp |  | The timestamp of when the import was updated. |
| `ImportStatistics` | [ImportStatistics](shapes-1.md#importstatistics) |  | Provides statistics for the import. CloudTrail does not update import statistics in real-time. Returned values for parameters such as `EventsCompleted` may be lower than the actual value, because CloudTrail updates statistics incrementally over the course of the import. |

Errors: [`ImportNotFoundException`](shapes-1.md#importnotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetInsightSelectors`

- Describes the settings for the Insights event selectors that you configured for your trail or event data store. `GetInsightSelectors` shows if CloudTrail Insights logging is enabled and which Insights types are configured with corresponding event categories. If you run `GetInsightSelectors` on a trail or event data store that does not have Insights events enabled, the operation throws the exception `InsightNotEnabledException`<br>Specify either the `EventDataStore` parameter to get Insights event selectors for an event data store, or the `TrailName` parameter to the get Insights event selectors for a trail. You cannot specify these parameters together.<br>For more information, see [Working with CloudTrail Insights](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-insights-events-with-cloudtrail.html) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetInsightSelectors`
- CLI: `aws cloudtrail get-insight-selectors`
- boto3: `get_insight_selectors` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetInsightSelectors`
- Idempotent

Request (`GetInsightSelectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | no |  | Specifies the name of the trail or trail ARN. If you specify a trail name, the string must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (\_), or dashes (-)<br>- Start with a letter or number, and end with a letter or number<br>- Be between 3 and 128 characters<br>- Have no adjacent periods, underscores or dashes. Names like `my-_namespace` and `my--namespace` are not valid.<br>- Not be in IP address format (for example, 192.168.5.4)<br>If you specify a trail ARN, it must be in the format:<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>You cannot use this parameter with the `EventDataStore` parameter. |
| `EventDataStore` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the ARN (or ID suffix of the ARN) of the event data store for which you want to get Insights selectors.<br>You cannot use this parameter with the `TrailName` parameter. |

Response (`GetInsightSelectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | The Amazon Resource Name (ARN) of a trail for which you want to get Insights selectors. |
| `InsightSelectors` | list<[InsightSelector](shapes-1.md#insightselector)> |  | Contains the Insights types that are enabled on a trail or event data store. It also specifies the event categories on which a particular Insight type is enabled. `ApiCallRateInsight` and `ApiErrorRateInsight` are valid Insight types.The EventCategory field can specify `Management` or `Data` events or both. For event data store, you can log Insights for management events only. |
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the source event data store that enabled Insights events. |
| `InsightsDestination` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the destination event data store that logs Insights events. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`InsightNotEnabledException`](shapes-1.md#insightnotenabledexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetQueryResults`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Gets event data results of a query. You must specify the `QueryID` value returned by the `StartQuery` operation.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetQueryResults`
- CLI: `aws cloudtrail get-query-results`
- boto3: `get_query_results` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetQueryResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`GetQueryResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$`; deprecated: EventDataStore is no longer required by GetQueryResultsRequest | The ARN (or ID suffix of the ARN) of the event data store against which the query was run. |
| `QueryId` | string | yes | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the query for which you want to get results. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of query results. |
| `MaxQueryResults` | integer | no | range 1..1000 | The maximum number of query results to display on a single page. |
| `EventDataStoreOwnerAccountId` | string | no | length 12..16; pattern `^\d+$` | The account ID of the event data store owner. |

Response (`GetQueryResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryStatus` | [QueryStatus](shapes-1.md#querystatus) |  | The status of the query. Values include `QUEUED`, `RUNNING`, `FINISHED`, `FAILED`, `TIMED_OUT`, or `CANCELLED`. |
| `QueryStatistics` | [QueryStatistics](shapes-1.md#querystatistics) |  | Shows the count of query results. |
| `QueryResultRows` | list<list<map<string, string>>> |  | Contains the individual event results of the query. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of query results. |
| `ErrorMessage` | string | length 4..1000; pattern `.*` | The error message returned if a query failed. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`QueryIdNotFoundException`](shapes-1.md#queryidnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetResourcePolicy`

- Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store, dashboard, or channel.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetResourcePolicy`
- CLI: `aws cloudtrail get-resource-policy`
- boto3: `get_resource_policy` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetResourcePolicy`
- Idempotent

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel attached to the resource-based policy.<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel attached to resource-based policy.<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |
| `ResourcePolicy` | string | length 1..8192 | A JSON-formatted string that contains the resource-based policy attached to the CloudTrail event data store, dashboard, or channel. |
| `DelegatedAdminResourcePolicy` | string | length 1..8192 | The default resource-based policy that is automatically generated for the delegated administrator of an Organizations organization. This policy will be evaluated in tandem with any policy you submit for the resource. For more information about this policy, see [Default resource policy for delegated administrators](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-organizations.html#cloudtrail-lake-organizations-eds-rbp). |

Errors: [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceARNNotValidException`](shapes-1.md#resourcearnnotvalidexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourcePolicyNotFoundException`](shapes-1.md#resourcepolicynotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetTrail`

- Returns settings information for a specified trail.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetTrail`
- CLI: `aws cloudtrail get-trail`
- boto3: `get_trail` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetTrail`
- Idempotent

Request (`GetTrailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name or the Amazon Resource Name (ARN) of the trail for which you want to retrieve settings information. |

Response (`GetTrailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Trail` | [Trail](shapes-1.md#trail) |  |  |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetTrailStatus`

- Returns a JSON-formatted list of information about the specified trail. Fields include information on delivery errors, Amazon SNS and Amazon S3 errors, and start and stop logging times for each trail. This operation returns trail status from a single Region. To return trail status from all Regions, you must call the operation on each Region.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.GetTrailStatus`
- CLI: `aws cloudtrail get-trail-status`
- boto3: `get_trail_status` (client `cloudtrail`)
- IAM actions: `cloudtrail:GetTrailStatus`
- Idempotent

Request (`GetTrailStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Specifies the name or the CloudTrail ARN of the trail for which you are requesting status. To get the status of a shadow trail (a replication of the trail in another Region), you must specify its ARN.<br>The following is the format of a trail ARN: `arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>Note:<br>If the trail is an organization trail and you are a member account in the organization in Organizations, you must provide the full ARN of that trail, and not just the name. |

Response (`GetTrailStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IsLogging` | boolean |  | Whether the CloudTrail trail is currently logging Amazon Web Services API calls. |
| `LatestDeliveryError` | string |  | Displays any Amazon S3 error that CloudTrail encountered when attempting to deliver log files to the designated bucket. For more information, see [Error Responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html) in the Amazon S3 API Reference.<br>Note:<br>This error occurs only when there is a problem with the destination S3 bucket, and does not occur for requests that time out. To resolve the issue, fix the [bucket policy](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html) so that CloudTrail can write to the bucket; or create a new bucket and call `UpdateTrail` to specify the new bucket. |
| `LatestNotificationError` | string |  | Displays any Amazon SNS error that CloudTrail encountered when attempting to send a notification. For more information about Amazon SNS errors, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/welcome.html). |
| `LatestDeliveryTime` | timestamp |  | Specifies the date and time that CloudTrail last delivered log files to an account's Amazon S3 bucket. |
| `LatestNotificationTime` | timestamp |  | Specifies the date and time of the most recent Amazon SNS notification that CloudTrail has written a new log file to an account's Amazon S3 bucket. |
| `StartLoggingTime` | timestamp |  | Specifies the most recent date and time when CloudTrail started recording API calls for an Amazon Web Services account. |
| `StopLoggingTime` | timestamp |  | Specifies the most recent date and time when CloudTrail stopped recording API calls for an Amazon Web Services account. |
| `LatestCloudWatchLogsDeliveryError` | string |  | Displays any CloudWatch Logs error that CloudTrail encountered when attempting to deliver logs to CloudWatch Logs. |
| `LatestCloudWatchLogsDeliveryTime` | timestamp |  | Displays the most recent date and time when CloudTrail delivered logs to CloudWatch Logs. |
| `LatestDigestDeliveryTime` | timestamp |  | Specifies the date and time that CloudTrail last delivered a digest file to an account's Amazon S3 bucket. |
| `LatestDigestDeliveryError` | string |  | Displays any Amazon S3 error that CloudTrail encountered when attempting to deliver a digest file to the designated bucket. For more information, see [Error Responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html) in the Amazon S3 API Reference.<br>Note:<br>This error occurs only when there is a problem with the destination S3 bucket, and does not occur for requests that time out. To resolve the issue, fix the [bucket policy](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html) so that CloudTrail can write to the bucket; or create a new bucket and call `UpdateTrail` to specify the new bucket. |
| `LatestDeliveryAttemptTime` | string |  | This field is no longer in use. |
| `LatestNotificationAttemptTime` | string |  | This field is no longer in use. |
| `LatestNotificationAttemptSucceeded` | string |  | This field is no longer in use. |
| `LatestDeliveryAttemptSucceeded` | string |  | This field is no longer in use. |
| `TimeLoggingStarted` | string |  | This field is no longer in use. |
| `TimeLoggingStopped` | string |  | This field is no longer in use. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListChannels`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Lists the channels in the current account, and their source names.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListChannels`
- CLI: `aws cloudtrail list-channels`
- boto3: `list_channels` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListChannels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListChannelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of CloudTrail channels to display on a single page. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | The token to use to get the next page of results after a previous API call. This token must be passed in with the same parameters that were specified in the original call. For example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters. |

Response (`ListChannelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Channels` | list<[Channel](shapes-1.md#channel)> |  | The list of channels in the account. |
| `NextToken` | string | length 4..1000; pattern `.*` | The token to use to get the next page of results after a previous API call. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListDashboards`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns information about all dashboards in the account, in the current Region.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListDashboards`
- CLI: `aws cloudtrail list-dashboards`
- boto3: `list_dashboards` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListDashboards`
- Idempotent

Request (`ListDashboardsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-]+$` | Specify a name prefix to filter on. |
| `Type` | [DashboardType](shapes-1.md#dashboardtype) | no |  | Specify a dashboard type to filter on: `CUSTOM` or `MANAGED`. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of dashboard results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of dashboards to display on a single page. |

Response (`ListDashboardsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Dashboards` | list<[DashboardDetail](shapes-1.md#dashboarddetail)> |  | Contains information about dashboards in the account, in the current Region that match the applied filters. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of dashboard results. |

Errors: [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListEventDataStores`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns information about all event data stores in the account, in the current Region.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListEventDataStores`
- CLI: `aws cloudtrail list-event-data-stores`
- boto3: `list_event_data_stores` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListEventDataStores`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListEventDataStoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of event data store results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of event data stores to display on a single page. |

Response (`ListEventDataStoresResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStores` | list<[EventDataStore](shapes-1.md#eventdatastore)> |  | Contains information about event data stores in the account, in the current Region. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of results. |

Errors: [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListImportFailures`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns a list of failures for the specified import.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListImportFailures`
- CLI: `aws cloudtrail list-import-failures`
- boto3: `list_import_failures` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListImportFailures`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Failures`, pageSize `MaxResults`
- Idempotent

Request (`ListImportFailuresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportId` | string | yes | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the import. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of failures to display on a single page. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of import failures. |

Response (`ListImportFailuresResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Failures` | list<[ImportFailureListItem](shapes-1.md#importfailurelistitem)> |  | Contains information about the import failures. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListImports`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns information on all imports, or a select set of imports by `ImportStatus` or `Destination`.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListImports`
- CLI: `aws cloudtrail list-imports`
- boto3: `list_imports` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListImports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Imports`, pageSize `MaxResults`
- Idempotent

Request (`ListImportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of imports to display on a single page. |
| `Destination` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the destination event data store. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) | no |  | The status of the import. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of import results. |

Response (`ListImportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Imports` | list<[ImportsListItem](shapes-1.md#importslistitem)> |  | The list of returned imports. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of import results. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListInsightsData`

- Returns Insights events generated on a trail that logs data events. You can list Insights events that occurred in a Region within the last 90 days.<br>ListInsightsData supports the following Dimensions for Insights events:<br>- Event ID<br>- Event name<br>- Event source<br>All dimensions are optional. The default number of results returned is 50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of results.<br>The rate of ListInsightsData requests is limited to two per second, per account, per Region. If this limit is exceeded, a throttling error occurs.<br>Note:<br>For data event Insights on organization trails, only the management account and delegated administrator accounts can call `ListInsightsData`. For these callers, the API returns Insights events only for the caller's own account. Member accounts cannot call this API on organization trails.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListInsightsData`
- CLI: `aws cloudtrail list-insights-data`
- boto3: `list_insights_data` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListInsightsData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `MaxResults`
- Idempotent

Request (`ListInsightsDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightSource` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name(ARN) of the trail for which you want to retrieve Insights events. |
| `DataType` | [ListInsightsDataType](shapes-1.md#listinsightsdatatype) | yes |  | Specifies the category of events returned. To fetch Insights events, specify `InsightsEvents` as the value of `DataType` |
| `Dimensions` | map<[ListInsightsDataDimensionKey](shapes-1.md#listinsightsdatadimensionkey), string> | no | length 1..1 | Contains a map of dimensions. Currently the map can contain only one item. |
| `StartTime` | timestamp | no |  | Specifies that only events that occur after or at the specified time are returned. If the specified start time is after the specified end time, an error is returned. |
| `EndTime` | timestamp | no |  | Specifies that only events that occur before or at the specified time are returned. If the specified end time is before the specified start time, an error is returned. |
| `MaxResults` | integer | no | range 1..50 | The number of events to return. Possible values are 1 through 50. The default is 50. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | The token to use to get the next page of results after a previous API call. This token must be passed in with the same parameters that were specified in the original call. For example, if the original call specified a EventName as a dimension with `PutObject` as a value, the call with NextToken should include those same parameters. |

Response (`ListInsightsDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Events` | list<[Event](shapes-1.md#event)> |  | A list of events returned based on the InsightSource, DataType or Dimensions specified. The events list is sorted by time. The most recent event is listed first. |
| `NextToken` | string | length 4..1000; pattern `.*` | The token to use to get the next page of results after a previous API call. If the token does not appear, there are no more results to return. The token must be passed in with the same parameters as the previous call. For example, if the original call specified a EventName as a dimension with `PutObject` as a value, the call with NextToken should include those same parameters. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListInsightsMetricData`

- Returns Insights metrics data for trails that have enabled Insights. The request must include the `EventSource`, `EventName`, and `InsightType` parameters.<br>If the `InsightType` is set to `ApiErrorRateInsight`, the request must also include the `ErrorCode` parameter.<br>The following are the available time periods for `ListInsightsMetricData`. Each cutoff is inclusive.<br>- Data points with a period of 60 seconds (1-minute) are available for 15 days.<br>- Data points with a period of 300 seconds (5-minute) are available for 63 days.<br>- Data points with a period of 3600 seconds (1 hour) are available for 90 days.<br>To use `ListInsightsMetricData` operation, you must have the following permissions:<br>- If `ListInsightsMetricData` is invoked with `TrailName` parameter, access to the `ListInsightsMetricData` API operation is linked to the `cloudtrail:LookupEvents` action and `cloudtrail:ListInsightsData`. To use this operation, you must have permissions to perform the `cloudtrail:LookupEvents` and `cloudtrail:ListInsightsData` action on the specific trail.<br>- If `ListInsightsMetricData` is invoked without `TrailName` parameter, access to the `ListInsightsMetricData` API operation is linked to the `cloudtrail:LookupEvents` action only. To use this operation, you must have permissions to perform the `cloudtrail:LookupEvents` action.<br>Note:<br>For data event Insights on organization trails, only the management account and delegated administrator accounts can call `ListInsightsMetricData`. For these callers, the API returns Insights metrics only for the caller's own account. Member accounts cannot call this API on organization trails.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListInsightsMetricData`
- CLI: `aws cloudtrail list-insights-metric-data`
- boto3: `list_insights_metric_data` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListInsightsData`, `cloudtrail:LookupEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListInsightsMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | no |  | The Amazon Resource Name(ARN) or name of the trail for which you want to retrieve Insights metrics data. This parameter should only be provided to fetch Insights metrics data generated on trails logging data events. This parameter is not required for Insights metric data generated on trails logging management events. |
| `EventSource` | string | yes | length 0..256; pattern `^[a-z0-9_-]+\.amazonaws\.com$` | The Amazon Web Services service to which the request was made, such as `iam.amazonaws.com` or `s3.amazonaws.com`. |
| `EventName` | string | yes | length 0..128; pattern `^[A-Za-z0-9_]+$` | The name of the event, typically the Amazon Web Services API on which unusual levels of activity were recorded. |
| `InsightType` | [InsightType](shapes-1.md#insighttype) | yes |  | The type of CloudTrail Insights event, which is either `ApiCallRateInsight` or `ApiErrorRateInsight`. The `ApiCallRateInsight` Insights type analyzes write-only management API calls that are aggregated per minute against a baseline API call volume. The `ApiErrorRateInsight` Insights type analyzes management API calls that result in error codes. |
| `ErrorCode` | string | no | length 0..128; pattern `^[\w\d\s_.,\-:\[\]]+$` | Conditionally required if the `InsightType` parameter is set to `ApiErrorRateInsight`.<br>If returning metrics for the `ApiErrorRateInsight` Insights type, this is the error to retrieve data for. For example, `AccessDenied`. |
| `StartTime` | timestamp | no |  | Specifies, in UTC, the start time for time-series data. The value specified is inclusive; results include data points with the specified time stamp.<br>The default is 90 days before the time of request. |
| `EndTime` | timestamp | no |  | Specifies, in UTC, the end time for time-series data. The value specified is exclusive; results include data points up to the specified time stamp.<br>The default is the time of request. |
| `Period` | integer | no | range 60..3600 | Granularity of data to retrieve, in seconds. Valid values are `60`, `300`, and `3600`. If you specify any other value, you will get an error. The default is 3600 seconds. |
| `DataType` | [InsightsMetricDataType](shapes-1.md#insightsmetricdatatype) | no |  | Type of data points to return. Valid values are `NonZeroData` and `FillWithZeros`. The default is `NonZeroData`. |
| `MaxResults` | integer | no | range 1..21600 | The maximum number of data points to return. Valid values are integers from 1 to 21600. The default value is 21600. |
| `NextToken` | string | no | length 1..5000 | Returned if all datapoints can't be returned in a single call. For example, due to reaching `MaxResults`.<br>Add this parameter to the request to continue retrieving results starting from the last evaluated point. |

Response (`ListInsightsMetricDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | Specifies the ARN of the trail. This is only returned when Insights is enabled on a trail logging data events. |
| `EventSource` | string | length 0..256; pattern `^[a-z0-9_-]+\.amazonaws\.com$` | The Amazon Web Services service to which the request was made, such as `iam.amazonaws.com` or `s3.amazonaws.com`. |
| `EventName` | string | length 0..128; pattern `^[A-Za-z0-9_]+$` | The name of the event, typically the Amazon Web Services API on which unusual levels of activity were recorded. |
| `InsightType` | [InsightType](shapes-1.md#insighttype) |  | The type of CloudTrail Insights event, which is either `ApiCallRateInsight` or `ApiErrorRateInsight`. The `ApiCallRateInsight` Insights type analyzes write-only management API calls that are aggregated per minute against a baseline API call volume. The `ApiErrorRateInsight` Insights type analyzes management API calls that result in error codes. |
| `ErrorCode` | string | length 0..128; pattern `^[\w\d\s_.,\-:\[\]]+$` | Only returned if `InsightType` parameter was set to `ApiErrorRateInsight`.<br>If returning metrics for the `ApiErrorRateInsight` Insights type, this is the error to retrieve data for. For example, `AccessDenied`. |
| `Timestamps` | list<timestamp> |  | List of timestamps at intervals corresponding to the specified time period. |
| `Values` | list<double> |  | List of values representing the API call rate or error rate at each timestamp. The number of values is equal to the number of timestamps. |
| `NextToken` | string | length 1..5000 | Only returned if the full results could not be returned in a single query. You can set the `NextToken` parameter in the next request to this value to continue retrieval. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListPublicKeys`

- Returns all public keys whose private keys were used to sign the digest files within the specified time range. The public key is needed to validate digest files that were signed with its corresponding private key.<br>Note:<br>CloudTrail uses different private and public key pairs per Region. Each digest file is signed with a private key unique to its Region. When you validate a digest file from a specific Region, you must look in the same Region for its corresponding public key.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListPublicKeys`
- CLI: `aws cloudtrail list-public-keys`
- boto3: `list_public_keys` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListPublicKeys`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PublicKeyList`
- Idempotent

Request (`ListPublicKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | Optionally specifies, in UTC, the start of the time range to look up public keys for CloudTrail digest files. If not specified, the current time is used, and the current public key is returned. |
| `EndTime` | timestamp | no |  | Optionally specifies, in UTC, the end of the time range to look up public keys for CloudTrail digest files. If not specified, the current time is used. |
| `NextToken` | string | no |  | Reserved for future use. |

Response (`ListPublicKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PublicKeyList` | list<[PublicKey](shapes-1.md#publickey)> |  | Contains an array of PublicKey objects.<br>Note:<br>The returned public keys may have validity time ranges that overlap. |
| `NextToken` | string |  | Reserved for future use. |

Errors: [`InvalidTimeRangeException`](shapes-1.md#invalidtimerangeexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListQueries`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Returns a list of queries and query statuses for the past seven days. You must specify an ARN value for `EventDataStore`. Optionally, to shorten the list of results, you can specify a time range, formatted as timestamps, by adding `StartTime` and `EndTime` parameters, and a `QueryStatus` value. Valid values for `QueryStatus` include `QUEUED`, `RUNNING`, `FINISHED`, `FAILED`, `TIMED_OUT`, or `CANCELLED`.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListQueries`
- CLI: `aws cloudtrail list-queries`
- boto3: `list_queries` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListQueries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListQueriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or the ID suffix of the ARN) of an event data store on which queries were run. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of queries to show on a page. |
| `StartTime` | timestamp | no |  | Use with `EndTime` to bound a `ListQueries` request, and limit its results to only those queries run within a specified time period. |
| `EndTime` | timestamp | no |  | Use with `StartTime` to bound a `ListQueries` request, and limit its results to only those queries run within a specified time period. |
| `QueryStatus` | [QueryStatus](shapes-1.md#querystatus) | no |  | The status of queries that you want to return in results. Valid values for `QueryStatus` include `QUEUED`, `RUNNING`, `FINISHED`, `FAILED`, `TIMED_OUT`, or `CANCELLED`. |

Response (`ListQueriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Queries` | list<[Query](shapes-1.md#query)> |  | Lists matching query results, and shows query ID, status, and creation time of each query. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of results. |

Errors: [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidDateRangeException`](shapes-1.md#invaliddaterangeexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidQueryStatusException`](shapes-1.md#invalidquerystatusexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListTags`

- Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListTags`
- CLI: `aws cloudtrail list-tags`
- boto3: `list_tags` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceTagList`
- Idempotent

Request (`ListTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdList` | list<string> | yes |  | Specifies a list of trail, event data store, dashboard, or channel ARNs whose tags will be listed. The list has a limit of 20 ARNs.<br>Example trail ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |
| `NextToken` | string | no |  | Reserved for future use. |

Response (`ListTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceTagList` | list<[ResourceTag](shapes-1.md#resourcetag)> |  | A list of resource tags. |
| `NextToken` | string |  | Reserved for future use. |

Errors: [`ChannelARNInvalidException`](shapes-1.md#channelarninvalidexception), [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListTrails`

- Lists trails that are in the current account.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.ListTrails`
- CLI: `aws cloudtrail list-trails`
- boto3: `list_trails` (client `cloudtrail`)
- IAM actions: `cloudtrail:ListTrails`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Trails`
- Idempotent

Request (`ListTrailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token to use to get the next page of results after a previous API call. This token must be passed in with the same parameters that were specified in the original call. For example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters. |

Response (`ListTrailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Trails` | list<[TrailInfo](shapes-1.md#trailinfo)> |  | Returns the name, ARN, and home Region of trails in the current account. |
| `NextToken` | string |  | The token to use to get the next page of results after a previous API call. If the token does not appear, there are no more results to return. The token must be passed in with the same parameters as the previous call. For example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters. |

Errors: [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `LookupEvents`

- Looks up [management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html#cloudtrail-concepts-management-events) or [CloudTrail Insights events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html#cloudtrail-concepts-insights-events) that are captured by CloudTrail. You can look up events that occurred in a Region within the last 90 days.<br>Note:<br>`LookupEvents` returns recent Insights events for trails that enable Insights. To view Insights events for an event data store, you can run queries on your Insights event data store, and you can also view the Lake dashboard for Insights.<br>Lookup supports the following attributes for management events:<br>- Amazon Web Services access key<br>- Event ID<br>- Event name<br>- Event source<br>- Read only<br>- Resource name<br>- Resource type<br>- User name<br>Lookup supports the following attributes for Insights events:<br>- Event ID<br>- Event name<br>- Event source<br>All attributes are optional. The default number of results returned is 50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of results.<br>Important:<br>The rate of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a throttling error occurs.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.LookupEvents`
- CLI: `aws cloudtrail lookup-events`
- boto3: `lookup_events` (client `cloudtrail`)
- IAM actions: `cloudtrail:LookupEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `MaxResults`
- Idempotent

Request (`LookupEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LookupAttributes` | list<[LookupAttribute](shapes-1.md#lookupattribute)> | no |  | Contains a list of lookup attributes. Currently the list can contain only one item. |
| `StartTime` | timestamp | no |  | Specifies that only events that occur after or at the specified time are returned. If the specified start time is after the specified end time, an error is returned. |
| `EndTime` | timestamp | no |  | Specifies that only events that occur before or at the specified time are returned. If the specified end time is before the specified start time, an error is returned. |
| `EventCategory` | [EventCategory](shapes-1.md#eventcategory) | no |  | Specifies the event category. If you do not specify an event category, events of the category are not returned in the response. For example, if you do not specify `insight` as the value of `EventCategory`, no Insights events are returned. |
| `MaxResults` | integer | no | range 1..50 | The number of events to return. Possible values are 1 through 50. The default is 50. |
| `NextToken` | string | no |  | The token to use to get the next page of results after a previous API call. This token must be passed in with the same parameters that were specified in the original call. For example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters. |

Response (`LookupEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Events` | list<[Event](shapes-1.md#event)> |  | A list of events returned based on the lookup attributes specified and the CloudTrail event. The events list is sorted by time. The most recent event is listed first. |
| `NextToken` | string |  | The token to use to get the next page of results after a previous API call. If the token does not appear, there are no more results to return. The token must be passed in with the same parameters as the previous call. For example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters. |

Errors: [`InvalidEventCategoryException`](shapes-1.md#invalideventcategoryexception), [`InvalidLookupAttributesException`](shapes-1.md#invalidlookupattributesexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidTimeRangeException`](shapes-1.md#invalidtimerangeexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `PutEventConfiguration`

- Updates the event configuration settings for the specified event data store or trail. This operation supports updating the maximum event size, adding or modifying context key selectors for event data store, and configuring aggregation settings for the trail.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.PutEventConfiguration`
- CLI: `aws cloudtrail put-event-configuration`
- boto3: `put_event_configuration` (client `cloudtrail`)
- IAM actions: `cloudtrail:PutEventConfiguration`
- Idempotent

Request (`PutEventConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | no |  | The name of the trail for which you want to update event configuration settings. |
| `EventDataStore` | string | no |  | The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which event configuration settings are updated. |
| `MaxEventSize` | [MaxEventSize](shapes-1.md#maxeventsize) | no |  | The maximum allowed size for events to be stored in the specified event data store. If you are using context key selectors, MaxEventSize must be set to Large. |
| `ContextKeySelectors` | list<[ContextKeySelector](shapes-1.md#contextkeyselector)> | no | length 0..2 | A list of context key selectors that will be included to provide enriched event data. |
| `AggregationConfigurations` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | no | length 0..1 | The list of aggregation configurations that you want to configure for the trail. |

Response (`PutEventConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | The Amazon Resource Name (ARN) of the trail that has aggregation enabled. |
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which the event configuration settings were updated. |
| `MaxEventSize` | [MaxEventSize](shapes-1.md#maxeventsize) |  | The maximum allowed size for events stored in the specified event data store. |
| `ContextKeySelectors` | list<[ContextKeySelector](shapes-1.md#contextkeyselector)> | length 0..2 | The list of context key selectors that are configured for the event data store. |
| `AggregationConfigurations` | list<[AggregationConfiguration](shapes-1.md#aggregationconfiguration)> | length 0..1 | A list of aggregation configurations that are configured for the trail. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InsufficientIAMAccessPermissionException`](shapes-1.md#insufficientiamaccesspermissionexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidEventDataStoreStatusException`](shapes-1.md#invalideventdatastorestatusexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `PutEventSelectors`

- Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your trail. You can use either `AdvancedEventSelectors` or `EventSelectors`, but not both. If you apply `AdvancedEventSelectors` to a trail, any existing `EventSelectors` are overwritten.<br>You can use `AdvancedEventSelectors` to log management events, data events for all resource types, and network activity events.<br>You can use `EventSelectors` to log management events and data events for the following resource types:<br>- `AWS::DynamoDB::Table`<br>- `AWS::Lambda::Function`<br>- `AWS::S3::Object`<br>You can't use `EventSelectors` to log network activity events.<br>If you want your trail to log Insights events, be sure the event selector or advanced event selector enables logging of the Insights event types you want configured for your trail. For more information about logging Insights events, see [Working with CloudTrail Insights](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-insights-events-with-cloudtrail.html) in the CloudTrail User Guide. By default, trails created without specific event selectors are configured to log all read and write management events, and no data events or network activity events.<br>When an event occurs in your account, CloudTrail evaluates the event selectors or advanced event selectors in all trails. For each trail, if the event matches any event selector, the trail processes and logs the event. If the event doesn't match any event selector, the trail doesn't log the event.<br>Example<br>- You create an event selector for a trail and specify that you want to log write-only events.<br>- The EC2 `GetConsoleOutput` and `RunInstances` API operations occur in your account.<br>- CloudTrail evaluates whether the events match your event selectors.<br>- The `RunInstances` is a write-only event and it matches your event selector. The trail logs the event.<br>- The `GetConsoleOutput` is a read-only event that doesn't match your event selector. The trail doesn't log the event.<br>The `PutEventSelectors` operation must be called from the Region in which the trail was created; otherwise, an `InvalidHomeRegionException` exception is thrown.<br>You can configure up to five event selectors for each trail.<br>You can add advanced event selectors, and conditions for your advanced event selectors, up to a maximum of 500 values for all conditions and selectors on a trail. For more information, see [Logging management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html), [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html), [Logging network activity events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-network-events-with-cloudtrail.html), and [Quotas in CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/WhatIsCloudTrail-Limits.html) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.PutEventSelectors`
- CLI: `aws cloudtrail put-event-selectors`
- boto3: `put_event_selectors` (client `cloudtrail`)
- IAM actions: `cloudtrail:PutEventSelectors`
- Idempotent

Request (`PutEventSelectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | yes |  | Specifies the name of the trail or trail ARN. If you specify a trail name, the string must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (\_), or dashes (-)<br>- Start with a letter or number, and end with a letter or number<br>- Be between 3 and 128 characters<br>- Have no adjacent periods, underscores or dashes. Names like `my-_namespace` and `my--namespace` are not valid.<br>- Not be in IP address format (for example, 192.168.5.4)<br>If you specify a trail ARN, it must be in the following format.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |
| `EventSelectors` | list<[EventSelector](shapes-1.md#eventselector)> | no |  | Specifies the settings for your event selectors. You can use event selectors to log management events and data events for the following resource types:<br>- `AWS::DynamoDB::Table`<br>- `AWS::Lambda::Function`<br>- `AWS::S3::Object`<br>You can't use event selectors to log network activity events.<br>You can configure up to five event selectors for a trail. You can use either `EventSelectors` or `AdvancedEventSelectors` in a `PutEventSelectors` request, but not both. If you apply `EventSelectors` to a trail, any existing `AdvancedEventSelectors` are overwritten. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> | no |  | Specifies the settings for advanced event selectors. You can use advanced event selectors to log management events, data events for all resource types, and network activity events.<br>You can add advanced event selectors, and conditions for your advanced event selectors, up to a maximum of 500 values for all conditions and selectors on a trail. You can use either `AdvancedEventSelectors` or `EventSelectors`, but not both. If you apply `AdvancedEventSelectors` to a trail, any existing `EventSelectors` are overwritten. For more information about advanced event selectors, see [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) and [Logging network activity events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-network-events-with-cloudtrail.html) in the CloudTrail User Guide. |

Response (`PutEventSelectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | Specifies the ARN of the trail that was updated with event selectors. The following is the format of a trail ARN.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |
| `EventSelectors` | list<[EventSelector](shapes-1.md#eventselector)> |  | Specifies the event selectors configured for your trail. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> |  | Specifies the advanced event selectors configured for your trail. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidEventSelectorsException`](shapes-1.md#invalideventselectorsexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `PutInsightSelectors`

- Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that you want to enable on an existing trail or event data store. You also use `PutInsightSelectors` to turn off Insights event logging, by passing an empty list of Insights types. The valid Insights event types are `ApiErrorRateInsight` and `ApiCallRateInsight`, and valid EventCategories are `Management` and `Data`.<br>Note:<br>Insights on data events are not supported on event data stores. For event data stores, you can only enable Insights on management events.<br>To enable Insights on an event data store, you must specify the ARNs (or ID suffix of the ARNs) for the source event data store (`EventDataStore`) and the destination event data store (`InsightsDestination`). The source event data store logs management events and enables Insights. The destination event data store logs Insights events based upon the management event activity of the source event data store. The source and destination event data stores must belong to the same Amazon Web Services account.<br>To log Insights events for a trail, you must specify the name (`TrailName`) of the CloudTrail trail for which you want to change or add Insights selectors.<br>- For Management events Insights: To log CloudTrail Insights on the API call rate, the trail or event data store must log `write` management events. To log CloudTrail Insights on the API error rate, the trail or event data store must log `read` or `write` management events.<br>- For Data events Insights: To log CloudTrail Insights on the API call rate or API error rate, the trail must log `read` or `write` data events. Data events Insights are not supported on event data store.<br>To log CloudTrail Insights events on API call volume, the trail or event data store must log `write` management events. To log CloudTrail Insights events on API error rate, the trail or event data store must log `read` or `write` management events. You can call `GetEventSelectors` on a trail to check whether the trail logs management events. You can call `GetEventDataStore` on an event data store to check whether the event data store logs management events.<br>For more information, see [Working with CloudTrail Insights](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-insights-events-with-cloudtrail.html) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.PutInsightSelectors`
- CLI: `aws cloudtrail put-insight-selectors`
- boto3: `put_insight_selectors` (client `cloudtrail`)
- IAM actions: `cloudtrail:PutInsightSelectors`
- Idempotent

Request (`PutInsightSelectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailName` | string | no |  | The name of the CloudTrail trail for which you want to change or add Insights selectors.<br>You cannot use this parameter with the `EventDataStore` and `InsightsDestination` parameters. |
| `InsightSelectors` | list<[InsightSelector](shapes-1.md#insightselector)> | yes |  | Contains the Insights types you want to log on a specific category of events on a trail or event data store. `ApiCallRateInsight` and `ApiErrorRateInsight` are valid Insight types.The EventCategory field can specify `Management` or `Data` events or both. For event data store, you can log Insights for management events only.<br>The `ApiCallRateInsight` Insights type analyzes write-only management API calls or read and write data API calls that are aggregated per minute against a baseline API call volume.<br>The `ApiErrorRateInsight` Insights type analyzes management and data API calls that result in error codes. The error is shown if the API call is unsuccessful. |
| `EventDataStore` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the source event data store for which you want to change or add Insights selectors. To enable Insights on an event data store, you must provide both the `EventDataStore` and `InsightsDestination` parameters.<br>You cannot use this parameter with the `TrailName` parameter. |
| `InsightsDestination` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the destination event data store that logs Insights events. To enable Insights on an event data store, you must provide both the `EventDataStore` and `InsightsDestination` parameters.<br>You cannot use this parameter with the `TrailName` parameter. |

Response (`PutInsightSelectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrailARN` | string |  | The Amazon Resource Name (ARN) of a trail for which you want to change or add Insights selectors. |
| `InsightSelectors` | list<[InsightSelector](shapes-1.md#insightselector)> |  | Contains the Insights types you want to log on a specific category of events in a trail or event data store. `ApiCallRateInsight` and `ApiErrorRateInsight` are valid Insight types.The EventCategory field can specify `Management` or `Data` events or both. For event data store, you can only log Insights for management events only. |
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the source event data store for which you want to change or add Insights selectors. |
| `InsightsDestination` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the destination event data store that logs Insights events. |

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InsufficientS3BucketPolicyException`](shapes-1.md#insufficients3bucketpolicyexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidInsightSelectorsException`](shapes-1.md#invalidinsightselectorsexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`KmsException`](shapes-1.md#kmsexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`S3BucketDoesNotExistException`](shapes-1.md#s3bucketdoesnotexistexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `PutResourcePolicy`

- Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. For more information about resource-based policies, see [CloudTrail resource-based policy examples](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.PutResourcePolicy`
- CLI: `aws cloudtrail put-resource-policy`
- boto3: `put_resource_policy` (client `cloudtrail`)
- IAM actions: `cloudtrail:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel attached to the resource-based policy.<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |
| `ResourcePolicy` | string | yes | length 1..8192 | A JSON-formatted string for an Amazon Web Services resource-based policy.<br>For example resource-based policies, see [CloudTrail resource-based policy examples](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html) in the CloudTrail User Guide. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel attached to the resource-based policy.<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |
| `ResourcePolicy` | string | length 1..8192 | The JSON-formatted string of the Amazon Web Services resource-based policy attached to the CloudTrail event data store, dashboard, or channel. |
| `DelegatedAdminResourcePolicy` | string | length 1..8192 | The default resource-based policy that is automatically generated for the delegated administrator of an Organizations organization. This policy will be evaluated in tandem with any policy you submit for the resource. For more information about this policy, see [Default resource policy for delegated administrators](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-organizations.html#cloudtrail-lake-organizations-eds-rbp). |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceARNNotValidException`](shapes-1.md#resourcearnnotvalidexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourcePolicyNotValidException`](shapes-1.md#resourcepolicynotvalidexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `RegisterOrganizationDelegatedAdmin`

- Registers an organization’s member account as the CloudTrail [delegated administrator](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-delegated-administrator.html).
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.RegisterOrganizationDelegatedAdmin`
- CLI: `aws cloudtrail register-organization-delegated-admin`
- boto3: `register_organization_delegated_admin` (client `cloudtrail`)
- IAM actions: `cloudtrail:RegisterOrganizationDelegatedAdmin`
- Idempotent

Request (`RegisterOrganizationDelegatedAdminRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemberAccountId` | string | yes | length 12..16; pattern `^\d+$` | An organization member account ID that you want to designate as a delegated administrator. |

Response (`RegisterOrganizationDelegatedAdminResponse`):

(no members)

Errors: [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AccountRegisteredException`](shapes-1.md#accountregisteredexception), [`CannotDelegateManagementAccountException`](shapes-1.md#cannotdelegatemanagementaccountexception), [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`ConflictException`](shapes-1.md#conflictexception), [`DelegatedAdminAccountLimitExceededException`](shapes-1.md#delegatedadminaccountlimitexceededexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InsufficientIAMAccessPermissionException`](shapes-1.md#insufficientiamaccesspermissionexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotOrganizationManagementAccountException`](shapes-1.md#notorganizationmanagementaccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `RemoveTags`

- Removes the specified tags from a trail, event data store, dashboard, or channel.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.RemoveTags`
- CLI: `aws cloudtrail remove-tags`
- boto3: `remove_tags` (client `cloudtrail`)
- IAM actions: `cloudtrail:RemoveTags`
- Idempotent

Request (`RemoveTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes |  | Specifies the ARN of the trail, event data store, dashboard, or channel from which tags should be removed.<br>Example trail ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>Example event data store ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>Example dashboard ARN format: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>Example channel ARN format: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890` |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | Specifies a list of tags to be removed. |

Response (`RemoveTagsResponse`):

(no members)

Errors: [`ChannelARNInvalidException`](shapes-1.md#channelarninvalidexception), [`ChannelNotFoundException`](shapes-1.md#channelnotfoundexception), [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `RestoreEventDataStore`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Restores a deleted event data store specified by `EventDataStore`, which accepts an event data store ARN. You can only restore a deleted event data store within the seven-day wait period after deletion. Restoring an event data store can take several minutes, depending on the size of the event data store.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.RestoreEventDataStore`
- CLI: `aws cloudtrail restore-event-data-store`
- boto3: `restore_event_data_store` (client `cloudtrail`)
- IAM actions: `cloudtrail:RestoreEventDataStore`

Request (`RestoreEventDataStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or the ID suffix of the ARN) of the event data store that you want to restore. |

Response (`RestoreEventDataStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDataStoreArn` | string | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The event data store ARN. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the event data store. |
| `Status` | [EventDataStoreStatus](shapes-1.md#eventdatastorestatus) |  | The status of the event data store. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> |  | The advanced event selectors that were used to select events. |
| `MultiRegionEnabled` | boolean |  | Indicates whether the event data store is collecting events from all Regions, or only from the Region in which the event data store was created. |
| `OrganizationEnabled` | boolean |  | Indicates whether an event data store is collecting logged events for an organization in Organizations. |
| `RetentionPeriod` | integer | range 7..3653 | The retention period, in days. |
| `TerminationProtectionEnabled` | boolean |  | Indicates that termination protection is enabled and the event data store cannot be automatically deleted. |
| `CreatedTimestamp` | timestamp |  | The timestamp of an event data store's creation. |
| `UpdatedTimestamp` | timestamp |  | The timestamp that shows when an event data store was updated, if applicable. `UpdatedTimestamp` is always either the same or newer than the time shown in `CreatedTimestamp`. |
| `KmsKeyId` | string | length 1..350; pattern `^[a-zA-Z0-9._/\-:]+$` | Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode for the event data store. |

Errors: [`CloudTrailAccessNotEnabledException`](shapes-1.md#cloudtrailaccessnotenabledexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreMaxLimitExceededException`](shapes-1.md#eventdatastoremaxlimitexceededexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidEventDataStoreStatusException`](shapes-1.md#invalideventdatastorestatusexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`OrganizationsNotInUseException`](shapes-1.md#organizationsnotinuseexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `SearchSampleQueries`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Searches sample queries and returns a list of sample queries that are sorted by relevance. To search for sample queries, provide a natural language `SearchPhrase` in English.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.SearchSampleQueries`
- CLI: `aws cloudtrail search-sample-queries`
- boto3: `search_sample_queries` (client `cloudtrail`)
- IAM actions: `cloudtrail:SearchSampleQueries`
- Idempotent

Request (`SearchSampleQueriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchPhrase` | string | yes | length 2..1000; pattern `^[ -~\n]*$` | The natural language phrase to use for the semantic search. The phrase must be in English. The length constraint is in characters, not words. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of results to return on a single page. The default value is 10. |
| `NextToken` | string | no | length 4..1000; pattern `.*` | A token you can use to get the next page of results. The length constraint is in characters, not words. |

Response (`SearchSampleQueriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SearchResults` | list<[SearchSampleQueriesSearchResult](shapes-1.md#searchsamplequeriessearchresult)> |  | A list of objects containing the search results ordered from most relevant to least relevant. |
| `NextToken` | string | length 4..1000; pattern `.*` | A token you can use to get the next page of results. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartDashboardRefresh`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Starts a refresh of the specified dashboard.<br>Each time a dashboard is refreshed, CloudTrail runs queries to populate the dashboard's widgets. CloudTrail must be granted permissions to run the `StartQuery` operation on your behalf. To provide permissions, run the `PutResourcePolicy` operation to attach a resource-based policy to each event data store. For more information, see [Example: Allow CloudTrail to run queries to populate a dashboard](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html#security_iam_resource-based-policy-examples-eds-dashboard) in the CloudTrail User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StartDashboardRefresh`
- CLI: `aws cloudtrail start-dashboard-refresh`
- boto3: `start_dashboard_refresh` (client `cloudtrail`)
- IAM actions: `cloudtrail:StartDashboardRefresh`, `cloudtrail:StartQuery`
- Idempotent

Request (`StartDashboardRefreshRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | yes | pattern `^[a-zA-Z0-9._/\-:]+$` | The name or ARN of the dashboard. |
| `QueryParameterValues` | map<string, string> | no |  | The query parameter values for the dashboard<br>For custom dashboards, the following query parameters are valid: `$StartTime$`, `$EndTime$`, and `$Period$`.<br>For managed dashboards, the following query parameters are valid: `$StartTime$`, `$EndTime$`, `$Period$`, and `$EventDataStoreId$`. The `$EventDataStoreId$` query parameter is required. |

Response (`StartDashboardRefreshResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RefreshId` | string | length 10..20; pattern `^\d+$` | The refresh ID for the dashboard. |

Errors: [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartEventDataStoreIngestion`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Starts the ingestion of live events on an event data store specified as either an ARN or the ID portion of the ARN. To start ingestion, the event data store `Status` must be `STOPPED_INGESTION` and the `eventCategory` must be `Management`, `Data`, `NetworkActivity`, or `ConfigurationItem`.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StartEventDataStoreIngestion`
- CLI: `aws cloudtrail start-event-data-store-ingestion`
- boto3: `start_event_data_store_ingestion` (client `cloudtrail`)
- IAM actions: `cloudtrail:StartEventDataStoreIngestion`

Request (`StartEventDataStoreIngestionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStore` | string | yes | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN (or ID suffix of the ARN) of the event data store for which you want to start ingestion. |

Response (`StartEventDataStoreIngestionResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidEventDataStoreStatusException`](shapes-1.md#invalideventdatastorestatusexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartImport`

- Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Starts an import of logged trail events from a source S3 bucket to a destination event data store. By default, CloudTrail only imports events contained in the S3 bucket's `CloudTrail` prefix and the prefixes inside the `CloudTrail` prefix, and does not check prefixes for other Amazon Web Services services. If you want to import CloudTrail events contained in another prefix, you must include the prefix in the `S3LocationUri`. For more considerations about importing trail events, see [Considerations for copying trail events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-copy-trail-to-lake.html#cloudtrail-trail-copy-considerations) in the CloudTrail User Guide.<br>When you start a new import, the `Destinations` and `ImportSource` parameters are required. Before starting a new import, disable any access control lists (ACLs) attached to the source S3 bucket. For more information about disabling ACLs, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html).<br>When you retry an import, the `ImportID` parameter is required.<br>Note:<br>If the destination event data store is for an organization, you must use the management account to import trail events. You cannot use the delegated administrator account for the organization.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StartImport`
- CLI: `aws cloudtrail start-import`
- boto3: `start_import` (client `cloudtrail`)
- IAM actions: `cloudtrail:StartImport`, `iam:PassRole`

Request (`StartImportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destinations` | list<string> | no | length 1..1 | The ARN of the destination event data store. Use this parameter for a new import. |
| `ImportSource` | [ImportSource](shapes-1.md#importsource) | no |  | The source S3 bucket for the import. Use this parameter for a new import. |
| `StartEventTime` | timestamp | no |  | Use with `EndEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. When you specify a time range, CloudTrail checks the prefix and log file names to verify the names contain a date between the specified `StartEventTime` and `EndEventTime` before attempting to import events. |
| `EndEventTime` | timestamp | no |  | Use with `StartEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. When you specify a time range, CloudTrail checks the prefix and log file names to verify the names contain a date between the specified `StartEventTime` and `EndEventTime` before attempting to import events. |
| `ImportId` | string | no | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the import. Use this parameter when you are retrying an import. |

Response (`StartImportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportId` | string | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the import. |
| `Destinations` | list<string> | length 1..1 | The ARN of the destination event data store. |
| `ImportSource` | [ImportSource](shapes-1.md#importsource) |  | The source S3 bucket for the import. |
| `StartEventTime` | timestamp |  | Used with `EndEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. |
| `EndEventTime` | timestamp |  | Used with `StartEventTime` to bound a `StartImport` request, and limit imported trail events to only those events logged within a specified time period. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) |  | Shows the status of the import after a `StartImport` request. An import finishes with a status of `COMPLETED` if there were no failures, or `FAILED` if there were failures. |
| `CreatedTimestamp` | timestamp |  | The timestamp for the import's creation. |
| `UpdatedTimestamp` | timestamp |  | The timestamp of the import's last update, if applicable. |

Errors: [`AccountHasOngoingImportException`](shapes-1.md#accounthasongoingimportexception), [`EventDataStoreARNInvalidException`](shapes-1.md#eventdatastorearninvalidexception), [`EventDataStoreNotFoundException`](shapes-1.md#eventdatastorenotfoundexception), [`ImportNotFoundException`](shapes-1.md#importnotfoundexception), [`InactiveEventDataStoreException`](shapes-1.md#inactiveeventdatastoreexception), [`InsufficientEncryptionPolicyException`](shapes-1.md#insufficientencryptionpolicyexception), [`InvalidEventDataStoreCategoryException`](shapes-1.md#invalideventdatastorecategoryexception), [`InvalidEventDataStoreStatusException`](shapes-1.md#invalideventdatastorestatusexception), [`InvalidImportSourceException`](shapes-1.md#invalidimportsourceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartLogging`

- Starts the recording of Amazon Web Services API calls and log file delivery for a trail. For a trail that is enabled in all Regions, this operation must be called from the Region in which the trail was created. This operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all Regions.
- HTTP: `POST /` with `X-Amz-Target: CloudTrail_20131101.StartLogging`
- CLI: `aws cloudtrail start-logging`
- boto3: `start_logging` (client `cloudtrail`)
- IAM actions: `cloudtrail:StartLogging`
- Idempotent

Request (`StartLoggingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Specifies the name or the CloudTrail ARN of the trail for which CloudTrail logs Amazon Web Services API calls. The following is the format of a trail ARN.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |

Response (`StartLoggingResponse`):

(no members)

Errors: [`CloudTrailARNInvalidException`](shapes-1.md#cloudtrailarninvalidexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientDependencyServiceAccessPermissionException`](shapes-1.md#insufficientdependencyserviceaccesspermissionexception), [`InvalidHomeRegionException`](shapes-1.md#invalidhomeregionexception), [`InvalidTrailNameException`](shapes-1.md#invalidtrailnameexception), [`NoManagementAccountSLRExistsException`](shapes-1.md#nomanagementaccountslrexistsexception), [`NotOrganizationMasterAccountException`](shapes-1.md#notorganizationmasteraccountexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TrailNotFoundException`](shapes-1.md#trailnotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CancelQuery`: `EventDataStore` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "EventDataStore is no longer required by CancelQueryRequest").
- Deprecated: output members of the operation `CreateTrail`: `SnsTopicName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: input members of the operation `DescribeQuery`: `EventDataStore` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "EventDataStore is no longer required by DescribeQueryRequest").
- Deprecated: input members of the operation `GetQueryResults`: `EventDataStore` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "EventDataStore is no longer required by GetQueryResultsRequest").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudtrail/2013-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `CancelQuery` says "You must specify an ARN value for EventDataStore."; the request member `CancelQueryRequest.EventDataStore` is optional in the same model, whose deprecation message for it says "EventDataStore is no longer required by CancelQueryRequest", and the API Reference page of `CancelQuery` (https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_CancelQuery.html, retrieved 2026-12-13) marks the parameter "This parameter has been deprecated." with "Required: No" while repeating the model text in the operation description. The AWS CloudTrail API Reference (CancelQuery, request parameter `EventDataStore`) (https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_CancelQuery.html, retrieved 2026-12-13) states "The ARN (or the ID suffix of the ARN) of an event data store on which the specified query is running. Type: String Length Constraints: Minimum length of 3. Maximum length of 256.". The page shows the corrected text "Important:<br>CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see [CloudTrail Lake availability change](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html).<br>Cancels a query if the query is not in a terminated state, such as `CANCELLED`, `FAILED`, `TIMED_OUT`, or `FINISHED`. The ID of the query that you want to cancel is also required. When you run `CancelQuery`, the query status might show as `CANCELLED` even if the operation is not yet finished." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
