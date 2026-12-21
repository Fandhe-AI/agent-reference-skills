---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json
---

# AWS CloudTrail data types (cloudtrail)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudtrail`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json#L4133-L4143 (shape `EventCategoryAggregation`, lines 4133-4143 of the model file, verbatim):

```json
    "com.amazonaws.cloudtrail#EventCategoryAggregation": {
      "type": "enum",
      "members": {
        "Data": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Data"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### AccountHasOngoingImportException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when you start a new import and a previous import is still in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### AccountNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the specified account is not found or not part of an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### AccountNotRegisteredException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified account is not registered as the CloudTrail delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### AccountRegisteredException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the account is already registered as the CloudTrail delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### AdvancedEventSelector

- Kind: structure
- Advanced event selectors let you create fine-grained selectors for CloudTrail management, data, and network activity events. They help you control costs by logging only those events that are important to you. For more information about configuring advanced event selectors, see the [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html), [Logging network activity events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-network-events-with-cloudtrail.html), and [Logging management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html) topics in the CloudTrail User Guide.<br>You cannot apply both event selectors and advanced event selectors to a trail.<br>For information about configurable advanced event selector fields, see [AdvancedEventSelector](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedEventSelector.html) in the CloudTrail API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..1000; pattern `.*` | An optional, descriptive name for an advanced event selector, such as "Log data events for only two S3 buckets". |
| `FieldSelectors` | list<[AdvancedFieldSelector](shapes-1.md#advancedfieldselector)> | yes | length 1.. | Contains all selector statements in an advanced event selector. |

### AdvancedFieldSelector

- Kind: structure
- A single selector statement in an advanced event selector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | yes | length 1..1000; pattern `^[\w\|\d\|\.\|_]+$` | A field in a CloudTrail event record on which to filter events to be logged. For event data stores for CloudTrail Insights events, Config configuration items, Audit Manager evidence, or events outside of Amazon Web Services, the field is used only for selecting events as filtering is not supported.<br>For more information, see [AdvancedFieldSelector](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedFieldSelector.html) in the CloudTrail API Reference.<br>Note:<br>Selectors don't support the use of wildcards like `*` . To match multiple values with a single condition, you may use `StartsWith`, `EndsWith`, `NotStartsWith`, or `NotEndsWith` to explicitly match the beginning or end of the event field. |
| `Equals` | list<string> | no | length 1.. | An operator that includes events that match the exact value of the event record field specified as the value of `Field`. This is the only valid operator that you can use with the `readOnly`, `eventCategory`, and `resources.type` fields. |
| `StartsWith` | list<string> | no | length 1.. | An operator that includes events that match the first few characters of the event record field specified as the value of `Field`. |
| `EndsWith` | list<string> | no | length 1.. | An operator that includes events that match the last few characters of the event record field specified as the value of `Field`. |
| `NotEquals` | list<string> | no | length 1.. | An operator that excludes events that match the exact value of the event record field specified as the value of `Field`. |
| `NotStartsWith` | list<string> | no | length 1.. | An operator that excludes events that match the first few characters of the event record field specified as the value of `Field`. |
| `NotEndsWith` | list<string> | no | length 1.. | An operator that excludes events that match the last few characters of the event record field specified as the value of `Field`. |

### AggregationConfiguration

- Kind: structure
- An object that contains configuration settings for aggregating events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Templates` | list<[Template](shapes-1.md#template)> | yes | length 1..50 | A list of aggregation templates that can be used to configure event aggregation. |
| `EventCategory` | [EventCategoryAggregation](shapes-1.md#eventcategoryaggregation) | yes |  | Specifies the event category for which aggregation should be performed. |

### BillingMode

- Kind: enum

| Value | Description |
|---|---|
| `EXTENDABLE_RETENTION_PRICING` |  |
| `FIXED_RETENTION_PRICING` |  |

### CannotDelegateManagementAccountException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the management account of an organization is registered as the CloudTrail delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### Channel

- Kind: structure
- Contains information about a returned CloudTrail channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelArn` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The Amazon Resource Name (ARN) of a channel. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the CloudTrail channel. For service-linked channels, the name is `aws-service-channel/service-name/custom-suffix` where `service-name` represents the name of the Amazon Web Services service that created the channel and `custom-suffix` represents the suffix created by the Amazon Web Services service. |

### ChannelARNInvalidException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified value of `ChannelARN` is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ChannelAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided channel already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ChannelExistsForEDSException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified event data store cannot yet be deleted because it is in use by a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ChannelMaxLimitExceededException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the maximum number of channels limit is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ChannelNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when CloudTrail cannot find the specified channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### CloudTrailARNInvalidException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when an operation is called with an ARN that is not valid.<br>The following is the format of a trail ARN: `arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail`<br>The following is the format of an event data store ARN: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>The following is the format of a dashboard ARN: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>The following is the format of a channel ARN: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### CloudTrailAccessNotEnabledException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when trusted access has not been enabled between CloudTrail and Organizations. For more information, see [How to enable or disable trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html#orgs_how-to-enable-disable-trusted-access) in the Organizations User Guide and [Prepare For Creating a Trail For Your Organization](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-an-organizational-trail-prepare.html) in the CloudTrail User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### CloudTrailInvalidClientTokenIdException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a call results in the `InvalidClientTokenId` error code. This can occur when you are creating or updating a trail to send notifications to an Amazon SNS topic that is in a suspended Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### CloudWatchLogsDeliveryUnavailableException

- Kind: structure (error, client, HTTP 400)
- Cannot set a CloudWatch Logs delivery for this Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 400)
- You are trying to update a resource when another request is in progress. Allow sufficient wait time for the previous request to complete, then retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This exception is thrown when the specified resource is not ready for an operation. This can occur when you try to run an operation on a resource before CloudTrail has time to fully load the resource, or because another operation is modifying the resource. If this exception occurs, wait a few minutes, and then try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ContextKeySelector

- Kind: structure
- An object that contains information types to be included in CloudTrail enriched events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [Type](shapes-1.md#type) | yes |  | Specifies the type of the event record field in ContextKeySelector. Valid values include RequestContext, TagContext. |
| `Equals` | list<string> | yes | length 1..50 | A list of keys defined by Type to be included in CloudTrail enriched events. |

### DashboardDetail

- Kind: structure
- Provides information about a CloudTrail Lake dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardArn` | string | no | pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN for the dashboard. |
| `Type` | [DashboardType](shapes-1.md#dashboardtype) | no |  | The type of dashboard. |

### DashboardStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `UPDATING` |  |
| `UPDATED` |  |
| `DELETING` |  |

### DashboardType

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `CUSTOM` |  |

### DataResource

- Kind: structure
- You can configure the `DataResource` in an `EventSelector` to log data events for the following three resource types:<br>- `AWS::DynamoDB::Table`<br>- `AWS::Lambda::Function`<br>- `AWS::S3::Object`<br>To log data events for all other resource types including objects stored in [directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html), you must use [AdvancedEventSelectors](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedEventSelector.html). You must also use `AdvancedEventSelectors` if you want to filter on the `eventName` field.<br>Configure the `DataResource` to specify the resource type and resource ARNs for which you want to log data events.<br>Note:<br>The total number of allowed data resources is 250. This number can be distributed between 1 and 5 event selectors, but the total cannot exceed 250 across all selectors for the trail.<br>The following example demonstrates how logging works when you configure logging of all data events for a general purpose bucket named `amzn-s3-demo-bucket1`. In this example, the CloudTrail user specified an empty prefix, and the option to log both `Read` and `Write` data events.<br>- A user uploads an image file to `amzn-s3-demo-bucket1`.<br>- The `PutObject` API operation is an Amazon S3 object-level API. It is recorded as a data event in CloudTrail. Because the CloudTrail user specified an S3 bucket with an empty prefix, events that occur on any object in that bucket are logged. The trail processes and logs the event.<br>- A user uploads an object to an Amazon S3 bucket named `arn:aws:s3:::amzn-s3-demo-bucket2`.<br>- The `PutObject` API operation occurred for an object in an S3 bucket that the CloudTrail user didn't specify for the trail. The trail doesn’t log the event.<br>The following example demonstrates how logging works when you configure logging of Lambda data events for a Lambda function named MyLambdaFunction, but not for all Lambda functions.<br>- A user runs a script that includes a call to the MyLambdaFunction function and the MyOtherLambdaFunction function.<br>- The `Invoke` API operation on MyLambdaFunction is an Lambda API. It is recorded as a data event in CloudTrail. Because the CloudTrail user specified logging data events for MyLambdaFunction, any invocations of that function are logged. The trail processes and logs the event.<br>- The `Invoke` API operation on MyOtherLambdaFunction is an Lambda API. Because the CloudTrail user did not specify logging data events for all Lambda functions, the `Invoke` operation for MyOtherLambdaFunction does not match the function specified for the trail. The trail doesn’t log the event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The resource type in which you want to log data events. You can specify the following basic event selector resource types:<br>- `AWS::DynamoDB::Table`<br>- `AWS::Lambda::Function`<br>- `AWS::S3::Object`<br>Additional resource types are available through advanced event selectors. For more information, see [AdvancedEventSelector](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedEventSelector.html). |
| `Values` | list<string> | no |  | An array of Amazon Resource Name (ARN) strings or partial ARN strings for the specified resource type.<br>- To log data events for all objects in all S3 buckets in your Amazon Web Services account, specify the prefix as `arn:aws:s3`.<br>Note:<br>This also enables logging of data event activity performed by any user or role in your Amazon Web Services account, even if that activity is performed on a bucket that belongs to another Amazon Web Services account.<br>- To log data events for all objects in an S3 bucket, specify the bucket and an empty object prefix such as `arn:aws:s3:::amzn-s3-demo-bucket1/`. The trail logs data events for all objects in this S3 bucket.<br>- To log data events for specific objects, specify the S3 bucket and object prefix such as `arn:aws:s3:::amzn-s3-demo-bucket1/example-images`. The trail logs data events for objects in this S3 bucket that match the prefix.<br>- To log data events for all Lambda functions in your Amazon Web Services account, specify the prefix as `arn:aws:lambda`.<br>Note:<br>This also enables logging of `Invoke` activity performed by any user or role in your Amazon Web Services account, even if that activity is performed on a function that belongs to another Amazon Web Services account.<br>- To log data events for a specific Lambda function, specify the function ARN.<br>Note:<br>Lambda function ARNs are exact. For example, if you specify a function ARN arn:aws:lambda:us-west-2:111111111111:function:helloworld, data events will only be logged for arn:aws:lambda:us-west-2:111111111111:function:helloworld. They will not be logged for arn:aws:lambda:us-west-2:111111111111:function:helloworld2.<br>- To log data events for all DynamoDB tables in your Amazon Web Services account, specify the prefix as `arn:aws:dynamodb`. |

### DelegatedAdminAccountLimitExceededException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the maximum number of CloudTrail delegated administrators is reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### DeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILED` |  |
| `FAILED_SIGNING_FILE` |  |
| `PENDING` |  |
| `RESOURCE_NOT_FOUND` |  |
| `ACCESS_DENIED` |  |
| `ACCESS_DENIED_SIGNING_FILE` |  |
| `CANCELLED` |  |
| `UNKNOWN` |  |

### Destination

- Kind: structure
- Contains information about the destination receiving events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DestinationType](shapes-1.md#destinationtype) | yes |  | The type of destination for events arriving from a channel. For channels used for a CloudTrail Lake integration, the value is `EVENT_DATA_STORE`. For service-linked channels, the value is `AWS_SERVICE`. |
| `Location` | string | yes | length 3..1024; pattern `^[a-zA-Z0-9._/\-:*]+$` | For channels used for a CloudTrail Lake integration, the location is the ARN of an event data store that receives events from a channel. For service-linked channels, the location is the name of the Amazon Web Services service. |

### DestinationType

- Kind: enum

| Value | Description |
|---|---|
| `EVENT_DATA_STORE` |  |
| `AWS_SERVICE` |  |

### Event

- Kind: structure
- Contains information about an event that was returned by a lookup request. The result includes a representation of a CloudTrail event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no |  | The CloudTrail ID of the event returned. |
| `EventName` | string | no |  | The name of the event returned. |
| `ReadOnly` | string | no |  | Information about whether the event is a write event or a read event. |
| `AccessKeyId` | string | no |  | The Amazon Web Services access key ID that was used to sign the request. If the request was made with temporary security credentials, this is the access key ID of the temporary credentials. |
| `EventTime` | timestamp | no |  | The date and time of the event returned. |
| `EventSource` | string | no |  | The Amazon Web Services service to which the request was made. |
| `Username` | string | no |  | A user name or role name of the requester that called the API in the event returned. |
| `Resources` | list<[Resource](shapes-1.md#resource)> | no |  | A list of resources referenced by the event returned. |
| `CloudTrailEvent` | string | no |  | A JSON string that contains a representation of the event returned. |

### EventCategory

- Kind: enum
- Specifies the event category. Valid value is `insight`.

| Value | Description |
|---|---|
| `insight` |  |

### EventCategoryAggregation

- Kind: enum

| Value | Description |
|---|---|
| `Data` |  |

### EventDataStore

- Kind: structure
- A storage lake of event data against which you can run complex SQL-based queries. An event data store can include events that you have logged on your account. To select events for an event data store, use [advanced event selectors](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-concepts.html#adv-event-selectors).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDataStoreArn` | string | no | length 3..256; pattern `^[a-zA-Z0-9._/\-:]+$` | The ARN of the event data store. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9._\-]+$` | The name of the event data store. |
| `TerminationProtectionEnabled` | boolean | no | deprecated: TerminationProtectionEnabled is no longer returned by ListEventDataStores | Indicates whether the event data store is protected from termination. |
| `Status` | [EventDataStoreStatus](shapes-1.md#eventdatastorestatus) | no | deprecated: Status is no longer returned by ListEventDataStores | The status of an event data store. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> | no | deprecated: AdvancedEventSelectors is no longer returned by ListEventDataStores | The advanced event selectors that were used to select events for the data store. |
| `MultiRegionEnabled` | boolean | no | deprecated: MultiRegionEnabled is no longer returned by ListEventDataStores | Indicates whether the event data store includes events from all Regions, or only from the Region in which it was created. |
| `OrganizationEnabled` | boolean | no | deprecated: OrganizationEnabled is no longer returned by ListEventDataStores | Indicates that an event data store is collecting logged events for an organization. |
| `RetentionPeriod` | integer | no | range 7..3653; deprecated: RetentionPeriod is no longer returned by ListEventDataStores | The retention period, in days. |
| `CreatedTimestamp` | timestamp | no | deprecated: CreatedTimestamp is no longer returned by ListEventDataStores | The timestamp of the event data store's creation. |
| `UpdatedTimestamp` | timestamp | no | deprecated: UpdatedTimestamp is no longer returned by ListEventDataStores | The timestamp showing when an event data store was updated, if applicable. `UpdatedTimestamp` is always either the same or newer than the time shown in `CreatedTimestamp`. |

### EventDataStoreARNInvalidException

- Kind: structure (error, client, HTTP 400)
- The specified event data store ARN is not valid or does not map to an event data store in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventDataStoreAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- An event data store with that name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventDataStoreFederationEnabledException

- Kind: structure (error, client, HTTP 400)
- You cannot delete the event data store because Lake query federation is enabled. To delete the event data store, run the `DisableFederation` operation to disable Lake query federation on the event data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventDataStoreHasOngoingImportException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when you try to update or delete an event data store that currently has an import in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventDataStoreMaxLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Your account has used the maximum number of event data stores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventDataStoreNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified event data store was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventDataStoreStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `ENABLED` |  |
| `PENDING_DELETION` |  |
| `STARTING_INGESTION` |  |
| `STOPPING_INGESTION` |  |
| `STOPPED_INGESTION` |  |

### EventDataStoreTerminationProtectedException

- Kind: structure (error, client, HTTP 400)
- The event data store cannot be deleted because termination protection is enabled for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### EventSelector

- Kind: structure
- Use event selectors to further specify the management and data event settings for your trail. By default, trails created without specific event selectors will be configured to log all read and write management events, and no data events. When an event occurs in your account, CloudTrail evaluates the event selector for all trails. For each trail, if the event matches any event selector, the trail processes and logs the event. If the event doesn't match any event selector, the trail doesn't log the event.<br>You can configure up to five event selectors for a trail.<br>You cannot apply both event selectors and advanced event selectors to a trail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadWriteType` | [ReadWriteType](shapes-1.md#readwritetype) | no |  | Specify if you want your trail to log read-only events, write-only events, or all. For example, the EC2 `GetConsoleOutput` is a read-only API operation and `RunInstances` is a write-only API operation.<br>By default, the value is `All`. |
| `IncludeManagementEvents` | boolean | no |  | Specify if you want your event selector to include management events for your trail.<br>For more information, see [Management Events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html) in the CloudTrail User Guide.<br>By default, the value is `true`.<br>The first copy of management events is free. You are charged for additional copies of management events that you are logging on any subsequent trail in the same Region. For more information about CloudTrail pricing, see [CloudTrail Pricing](http://aws.amazon.com/cloudtrail/pricing/). |
| `DataResources` | list<[DataResource](shapes-1.md#dataresource)> | no |  | CloudTrail supports data event logging for Amazon S3 objects in standard S3 buckets, Lambda functions, and Amazon DynamoDB tables with basic event selectors. You can specify up to 250 resources for an individual event selector, but the total number of data resources cannot exceed 250 across all event selectors in a trail. This limit does not apply if you configure resource logging for all data events.<br>For more information, see [Data Events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) and [Limits in CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/WhatIsCloudTrail-Limits.html) in the CloudTrail User Guide.<br>Note:<br>To log data events for all other resource types including objects stored in [directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html), you must use [AdvancedEventSelectors](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedEventSelector.html). You must also use `AdvancedEventSelectors` if you want to filter on the `eventName` field. |
| `ExcludeManagementEventSources` | list<string> | no |  | An optional list of service event sources from which you do not want management events to be logged on your trail. In this release, the list can be empty (disables the filter), or it can filter out Key Management Service or Amazon RDS Data API events by containing `kms.amazonaws.com` or `rdsdata.amazonaws.com`. By default, `ExcludeManagementEventSources` is empty, and KMS and Amazon RDS Data API events are logged to your trail. You can exclude management event sources only in Regions that support the event source. |

### FederationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |

### GenerateResponseException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a valid query could not be generated for the provided prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ImportFailureListItem

- Kind: structure
- Provides information about an import failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | no |  | The location of the failure in the S3 bucket. |
| `Status` | [ImportFailureStatus](shapes-1.md#importfailurestatus) | no |  | The status of the import. |
| `ErrorType` | string | no |  | The type of import error. |
| `ErrorMessage` | string | no |  | Provides the reason the import failed. |
| `LastUpdatedTime` | timestamp | no |  | When the import was last updated. |

### ImportFailureStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `RETRY` |  |
| `SUCCEEDED` |  |

### ImportNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified import was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ImportSource

- Kind: structure
- The import source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3ImportSource](shapes-1.md#s3importsource) | yes |  | The source S3 bucket. |

### ImportStatistics

- Kind: structure
- Provides statistics for the specified `ImportID`. CloudTrail does not update import statistics in real-time. Returned values for parameters such as `EventsCompleted` may be lower than the actual value, because CloudTrail updates statistics incrementally over the course of the import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixesFound` | long | no |  | The number of S3 prefixes found for the import. |
| `PrefixesCompleted` | long | no |  | The number of S3 prefixes that completed import. |
| `FilesCompleted` | long | no |  | The number of log files that completed import. |
| `EventsCompleted` | long | no |  | The number of trail events imported into the event data store. |
| `FailedEntries` | long | no |  | The number of failed entries. |

### ImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZING` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `STOPPED` |  |
| `COMPLETED` |  |

### ImportsListItem

- Kind: structure
- Contains information about an import that was returned by a lookup request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportId` | string | no | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of the import. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) | no |  | The status of the import. |
| `Destinations` | list<string> | no | length 1..1 | The ARN of the destination event data store. |
| `CreatedTimestamp` | timestamp | no |  | The timestamp of the import's creation. |
| `UpdatedTimestamp` | timestamp | no |  | The timestamp of the import's last update. |

### InactiveEventDataStoreException

- Kind: structure (error, client, HTTP 400)
- The event data store is inactive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InactiveQueryException

- Kind: structure (error, client, HTTP 400)
- The specified query cannot be canceled because it is in the `FINISHED`, `FAILED`, `TIMED_OUT`, or `CANCELLED` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### IngestionStatus

- Kind: structure
- A table showing information about the most recent successful and failed attempts to ingest events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LatestIngestionSuccessTime` | timestamp | no |  | The time stamp of the most recent successful ingestion of events for the channel. |
| `LatestIngestionSuccessEventID` | string | no | length 36..36; pattern `^[a-f0-9\-]+$` | The event ID of the most recent successful ingestion of events. |
| `LatestIngestionErrorCode` | string | no | length 4..1000; pattern `.*` | The error code for the most recent failure to ingest events. |
| `LatestIngestionAttemptTime` | timestamp | no |  | The time stamp of the most recent attempt to ingest events on the channel. |
| `LatestIngestionAttemptEventID` | string | no | length 36..36; pattern `^[a-f0-9\-]+$` | The event ID of the most recent attempt to ingest events. |

### InsightNotEnabledException

- Kind: structure (error, client, HTTP 400)
- If you run `GetInsightSelectors` on a trail or event data store that does not have Insights events enabled, the operation throws the exception `InsightNotEnabledException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InsightSelector

- Kind: structure
- A JSON string that contains a list of Insights types that are logged on a trail or event data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightType` | [InsightType](shapes-1.md#insighttype) | no |  | The type of Insights events to log on a trail or event data store. `ApiCallRateInsight` and `ApiErrorRateInsight` are valid Insight types.<br>The `ApiCallRateInsight` Insights type analyzes write-only management API calls or read and write data API calls that are aggregated per minute against a baseline API call volume.<br>The `ApiErrorRateInsight` Insights type analyzes management and data API calls that result in error codes. The error is shown if the API call is unsuccessful. |
| `EventCategories` | list<[SourceEventCategory](shapes-1.md#sourceeventcategory)> | no |  | Select the event category on which Insights should be enabled.<br>- If EventCategories is not provided, the specified Insights types are enabled on management API calls by default.<br>- If EventCategories is provided, the given event categories will overwrite the existing ones. For example, if a trail already has Insights enabled on management events, and then a PutInsightSelectors request is made with only data events specified in EventCategories, Insights on management events will be disabled. |

### InsightType

- Kind: enum

| Value | Description |
|---|---|
| `ApiCallRateInsight` |  |
| `ApiErrorRateInsight` |  |

### InsightsMetricDataType

- Kind: enum

| Value | Description |
|---|---|
| `FillWithZeros` |  |
| `NonZeroData` |  |

### InsufficientDependencyServiceAccessPermissionException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the IAM identity that is used to create the organization resource lacks one or more required permissions for creating an organization resource in a required service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InsufficientEncryptionPolicyException

- Kind: structure (error, client, HTTP 400)
- For the `CreateTrail` `PutInsightSelectors`, `UpdateTrail`, `StartQuery`, and `StartImport` operations, this exception is thrown when the policy on the S3 bucket or KMS key does not have sufficient permissions for the operation.<br>For all other operations, this exception is thrown when the policy for the KMS key does not have sufficient permissions for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InsufficientIAMAccessPermissionException

- Kind: structure (error, client, HTTP 400)
- The task can't be completed because you are signed in with an account that lacks permissions to view or create a service-linked role. Sign in with an account that has the required permissions and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InsufficientS3BucketPolicyException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when the policy on the S3 bucket is not sufficient.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InsufficientSnsTopicPolicyException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when the policy on the Amazon SNS topic is not sufficient.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidCloudWatchLogsLogGroupArnException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided CloudWatch Logs log group is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidCloudWatchLogsRoleArnException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided role is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidDateRangeException

- Kind: structure (error, client, HTTP 400)
- A date range for the query was specified that is not valid. Be sure that the start time is chronologically before the end time. For more information about writing a query, see [Create or edit a query](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-create-edit-query.html) in the CloudTrail User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidEventCategoryException

- Kind: structure (error, client, HTTP 400)
- Occurs if an event category that is not valid is specified as a value of `EventCategory`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidEventDataStoreCategoryException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when event categories of specified event data stores are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidEventDataStoreStatusException

- Kind: structure (error, client, HTTP 400)
- The event data store is not in a status that supports the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidEventSelectorsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the `PutEventSelectors` operation is called with a number of event selectors, advanced event selectors, or data resources that is not valid. The combination of event selectors or advanced event selectors and data resources is not valid. A trail can have up to 5 event selectors. If a trail uses advanced event selectors, a maximum of 500 total values for all conditions in all advanced event selectors is allowed. A trail is limited to 250 data resources. These data resources can be distributed across event selectors, but the overall total cannot exceed 250.<br>You can:<br>- Specify a valid number of event selectors (1 to 5) for a trail.<br>- Specify a valid number of data resources (1 to 250) for an event selector. The limit of number of resources on an individual event selector is configurable up to 250. However, this upper limit is allowed only if the total number of data resources does not exceed 250 across all event selectors for a trail.<br>- Specify up to 500 values for all conditions in all advanced event selectors for a trail.<br>- Specify a valid value for a parameter. For example, specifying the `ReadWriteType` parameter with a value of `read-only` is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidHomeRegionException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when an operation is called on a trail from a Region other than the Region in which the trail was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidImportSourceException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided source S3 bucket is not valid for import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidInsightSelectorsException

- Kind: structure (error, client, HTTP 400)
- For `PutInsightSelectors`, this exception is thrown when the formatting or syntax of the `InsightSelectors` JSON statement is not valid, or the specified `InsightType` in the `InsightSelectors` statement is not valid. Valid values for `InsightType` are `ApiCallRateInsight` and `ApiErrorRateInsight`. To enable Insights on an event data store, the destination event data store specified by the `InsightsDestination` parameter must log Insights events and the source event data store specified by the `EventDataStore` parameter must log management events.<br>For `UpdateEventDataStore`, this exception is thrown if Insights are enabled on the event data store and the updated advanced event selectors are not compatible with the configured `InsightSelectors`. If the `InsightSelectors` includes an `InsightType` of `ApiCallRateInsight`, the source event data store must log `write` management events. If the `InsightSelectors` includes an `InsightType` of `ApiErrorRateInsight`, the source event data store must log management events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidKmsKeyIdException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the KMS key ARN is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidLookupAttributesException

- Kind: structure (error, client, HTTP 400)
- Occurs when a lookup attribute is specified that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidMaxResultsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown if the limit specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- A token that is not valid, or a token that was previously used in a request with different parameters. This exception is thrown if the token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the combination of parameters provided is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- The request includes a parameter that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidQueryStatementException

- Kind: structure (error, client, HTTP 400)
- The query that was submitted has validation errors, or uses incorrect syntax or unsupported keywords. For more information about writing a query, see [Create or edit a query](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-create-edit-query.html) in the CloudTrail User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidQueryStatusException

- Kind: structure (error, client, HTTP 400)
- The query status is not valid for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidS3BucketNameException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided S3 bucket name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidS3PrefixException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided S3 prefix is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidSnsTopicNameException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided SNS topic name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidSourceException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified value of `Source` is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidTagParameterException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified tag key or values are not valid. It can also occur if there are duplicate tags or too many tags on the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidTimeRangeException

- Kind: structure (error, client, HTTP 400)
- Occurs if the timestamp values are not valid. Either the start time occurs after the end time, or the time range is outside the range of possible values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidTokenException

- Kind: structure (error, client, HTTP 400)
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### InvalidTrailNameException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided trail name is not valid. Trail names must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (\_), or dashes (-)<br>- Start with a letter or number, and end with a letter or number<br>- Be between 3 and 128 characters<br>- Have no adjacent periods, underscores or dashes. Names like `my-_namespace` and `my--namespace` are not valid.<br>- Not be in IP address format (for example, 192.168.5.4)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### KmsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when there is an issue with the specified KMS key and the trail or event data store can't be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### KmsKeyDisabledException

- Kind: structure (error, client, HTTP 400)
- Deprecated
- This exception is no longer in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### KmsKeyNotFoundException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the KMS key does not exist, when the S3 bucket and the KMS key are not in the same Region, or when the KMS key associated with the Amazon SNS topic either does not exist or is not in the same Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ListInsightsDataDimensionKey

- Kind: enum

| Value | Description |
|---|---|
| `EventId` |  |
| `EventName` |  |
| `EventSource` |  |

### ListInsightsDataType

- Kind: enum

| Value | Description |
|---|---|
| `InsightsEvents` |  |

### LookupAttribute

- Kind: structure
- Specifies an attribute and value that filter the events returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeKey` | [LookupAttributeKey](shapes-1.md#lookupattributekey) | yes |  | Specifies an attribute on which to filter the events returned. |
| `AttributeValue` | string | yes | length 1..2000 | Specifies a value for the specified `AttributeKey`.<br>The maximum length for the `AttributeValue` is 2000 characters. The following characters ('`_`', '', '`,`', '`\\n`') count as two characters towards the 2000 character limit. |

### LookupAttributeKey

- Kind: enum

| Value | Description |
|---|---|
| `EventId` |  |
| `EventName` |  |
| `ReadOnly` |  |
| `Username` |  |
| `ResourceType` |  |
| `ResourceName` |  |
| `EventSource` |  |
| `AccessKeyId` |  |

### MaxConcurrentQueriesException

- Kind: structure (error, client, HTTP 429)
- You are already running the maximum number of concurrent queries. The maximum number of concurrent queries is 10. Wait a minute for some queries to finish, and then run the query again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### MaxEventSize

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Large` |  |

### MaximumNumberOfTrailsExceededException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when the maximum number of trails is reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### NoManagementAccountSLRExistsException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when the management account does not have a service-linked role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### NotOrganizationManagementAccountException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when the account making the request is not the organization's management account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### NotOrganizationMasterAccountException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the Amazon Web Services account making the request to create or update an organization trail or event data store is not the management account for an organization in Organizations. For more information, see [Prepare For Creating a Trail For Your Organization](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-an-organizational-trail-prepare.html) or [Organization event data stores](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-organizations.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### OperationNotPermittedException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the requested operation is not permitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### OrganizationNotInAllFeaturesModeException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Organizations is not configured to support all features. All features must be enabled in Organizations to support creating an organization trail or event data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### OrganizationsNotInUseException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the request is made from an Amazon Web Services account that is not a member of an organization. To make this request, sign in using the credentials of an account that belongs to an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### PartitionKey

- Kind: structure
- Contains information about a partition key for an event data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partition key. |
| `Type` | string | yes | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the partition key. For example, `bigint` or `string`. |

### PublicKey

- Kind: structure
- Contains information about a returned public key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | blob | no |  | The DER encoded public key value in PKCS#1 format. |
| `ValidityStartTime` | timestamp | no |  | The starting time of validity of the public key. |
| `ValidityEndTime` | timestamp | no |  | The ending time of validity of the public key. |
| `Fingerprint` | string | no |  | The fingerprint of the public key. |

### Query

- Kind: structure
- A SQL string of criteria about events that you want to collect in an event data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | no | length 36..36; pattern `^[a-f0-9\-]+$` | The ID of a query. |
| `QueryStatus` | [QueryStatus](shapes-1.md#querystatus) | no |  | The status of the query. This can be `QUEUED`, `RUNNING`, `FINISHED`, `FAILED`, `TIMED_OUT`, or `CANCELLED`. |
| `CreationTime` | timestamp | no |  | The creation time of a query. |

### QueryIdNotFoundException

- Kind: structure (error, client, HTTP 404)
- The query ID does not exist or does not map to a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### QueryStatistics

- Kind: structure
- Metadata about a query, such as the number of results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultsCount` | integer | no |  | The number of results returned. |
| `TotalResultsCount` | integer | no |  | The total number of results returned by a query. |
| `BytesScanned` | long | no |  | The total bytes that the query scanned in the event data store. This value matches the number of bytes for which your account is billed for the query, unless the query is still running. |

### QueryStatisticsForDescribeQuery

- Kind: structure
- Gets metadata about a query, including the number of events that were matched, the total number of events scanned, the query run time in milliseconds, and the query's creation time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventsMatched` | long | no |  | The number of events that matched a query. |
| `EventsScanned` | long | no |  | The number of events that the query scanned in the event data store. |
| `BytesScanned` | long | no |  | The total bytes that the query scanned in the event data store. This value matches the number of bytes for which your account is billed for the query, unless the query is still running. |
| `ExecutionTimeInMillis` | integer | no |  | The query's run time, in milliseconds. |
| `CreationTime` | timestamp | no |  | The creation time of the query. |

### QueryStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `RUNNING` |  |
| `FINISHED` |  |
| `FAILED` |  |
| `CANCELLED` |  |
| `TIMED_OUT` |  |

### ReadWriteType

- Kind: enum

| Value | Description |
|---|---|
| `ReadOnly` |  |
| `WriteOnly` |  |
| `All` |  |

### RefreshSchedule

- Kind: structure
- The schedule for a dashboard refresh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Frequency` | [RefreshScheduleFrequency](shapes-1.md#refreshschedulefrequency) | no |  | The frequency at which you want the dashboard refreshed. |
| `Status` | [RefreshScheduleStatus](shapes-1.md#refreshschedulestatus) | no |  | Specifies whether the refresh schedule is enabled. Set the value to `ENABLED` to enable the refresh schedule, or to `DISABLED` to turn off the refresh schedule. |
| `TimeOfDay` | string | no | pattern `^[0-9]{2}:[0-9]{2}$` | The time of day in UTC to run the schedule; for hourly only refer to minutes; default is 00:00. |

### RefreshScheduleFrequency

- Kind: structure
- Specifies the frequency for a dashboard refresh schedule.<br>For a custom dashboard, you can schedule a refresh for every 1, 6, 12, or 24 hours, or every day.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Unit` | [RefreshScheduleFrequencyUnit](shapes-1.md#refreshschedulefrequencyunit) | no |  | The unit to use for the refresh.<br>For custom dashboards, the unit can be `HOURS` or `DAYS`.<br>For the Highlights dashboard, the `Unit` must be `HOURS`. |
| `Value` | integer | no |  | The value for the refresh schedule.<br>For custom dashboards, the following values are valid when the unit is `HOURS`: `1`, `6`, `12`, `24`<br>For custom dashboards, the only valid value when the unit is `DAYS` is `1`.<br>For the Highlights dashboard, the `Value` must be `6`. |

### RefreshScheduleFrequencyUnit

- Kind: enum

| Value | Description |
|---|---|
| `HOURS` |  |
| `DAYS` |  |

### RefreshScheduleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RequestWidget

- Kind: structure
- Contains information about a widget on a CloudTrail Lake dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryStatement` | string | yes | length 1..10000; pattern `^(?s)` | The query statement for the widget. For custom dashboard widgets, you can query across multiple event data stores as long as all event data stores exist in your account.<br>Note:<br>When a query uses `?` with `eventTime`, `?` must be surrounded by single quotes as follows: `'?'`. |
| `QueryParameters` | list<string> | no | length 1..10 | The optional query parameters. The following query parameters are valid: `$StartTime$`, `$EndTime$`, and `$Period$`. |
| `ViewProperties` | map<string, string> | yes |  | The view properties for the widget. For more information about view properties, see [View properties for widgets](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-widget-properties.html) in the CloudTrail User Guide. |

### Resource

- Kind: structure
- Specifies the type and name of a resource referenced by an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The type of a resource referenced by the event returned. When the resource type cannot be determined, null is returned. Some examples of resource types are: Instance for EC2, Trail for CloudTrail, DBInstance for Amazon RDS, and AccessKey for IAM. To learn more about how to look up and filter events by the resource types supported for a service, see [Filtering CloudTrail Events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html#filtering-cloudtrail-events). |
| `ResourceName` | string | no |  | The name of the resource referenced by the event returned. These are user-created names whose values will depend on the environment. For example, the resource name might be "auto-scaling-test-group" for an Auto Scaling Group or "i-1234567" for an EC2 Instance. |

### ResourceARNNotValidException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provided resource does not exist, or the ARN format of the resource is not valid.<br>The following is the format of an event data store ARN: `arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE`<br>The following is the format of a dashboard ARN: `arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash`<br>The following is the format of a channel ARN: `arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified resource is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ResourcePolicyNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the specified resource policy is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ResourcePolicyNotValidException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the resouce-based policy has syntax errors, or contains a principal that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### ResourceTag

- Kind: structure
- A resource tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | Specifies the ARN of the resource. |
| `TagsList` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags. |

### ResourceTypeNotSupportedException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified resource type is not supported by CloudTrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### S3BucketDoesNotExistException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the specified S3 bucket does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### S3ImportSource

- Kind: structure
- The settings for the source S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3LocationUri` | string | yes |  | The URI for the source S3 bucket. |
| `S3BucketRegion` | string | yes |  | The Region associated with the source S3 bucket. |
| `S3BucketAccessRoleArn` | string | yes |  | The IAM ARN role used to access the source S3 bucket. |

### SearchSampleQueriesSearchResult

- Kind: structure
- A search result returned by the `SearchSampleQueries` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of a sample query. |
| `Description` | string | no |  | A longer description of a sample query. |
| `SQL` | string | no |  | The SQL code of the sample query. |
| `Relevance` | float | no | model default `0` | A value between 0 and 1 indicating the similarity between the search phrase and result. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the quota is exceeded. For information about CloudTrail quotas, see [Service quotas](https://docs.aws.amazon.com/general/latest/gr/ct.html#limits_cloudtrail) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### SourceConfig

- Kind: structure
- Contains configuration information about the channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplyToAllRegions` | boolean | no |  | Specifies whether the channel applies to a single Region or to all Regions. |
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> | no |  | The advanced event selectors that are configured for the channel. |

### SourceEventCategory

- Kind: enum

| Value | Description |
|---|---|
| `Management` |  |
| `Data` |  |

### Tag

- Kind: structure
- A custom key-value pair associated with a resource such as a CloudTrail trail, event data store, dashboard, or channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key in a key-value pair. The key must be must be no longer than 128 Unicode characters. The key must be unique for the resource to which it applies. |
| `Value` | string | no | length 1..256 | The value in a key-value pair of a tag. The value must be no longer than 256 Unicode characters. |

### TagsLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The number of tags per trail, event data store, dashboard, or channel has exceeded the permitted amount. Currently, the limit is 50.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### Template

- Kind: enum
- Specifies the type of the aggregation templates in the aggregation configuration. Valid values include API_ACTIVITY, RESOURCE_ACCESS and USER_ACTIONS.

| Value | Description |
|---|---|
| `API_ACTIVITY` |  |
| `RESOURCE_ACCESS` |  |
| `USER_ACTIONS` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- This exception is thrown when the request rate exceeds the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### Trail

- Kind: structure
- The settings for a trail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the trail set by calling CreateTrail. The maximum length is 128 characters. |
| `S3BucketName` | string | no |  | Name of the Amazon S3 bucket into which CloudTrail delivers your trail files. See [Amazon S3 Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html). |
| `S3KeyPrefix` | string | no |  | Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file delivery. For more information, see [Finding Your CloudTrail Log Files](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/get-and-view-cloudtrail-log-files.html#cloudtrail-find-log-files). The maximum length is 200 characters. |
| `SnsTopicName` | string | no | deprecated | This field is no longer in use. Use `SnsTopicARN`. |
| `SnsTopicARN` | string | no |  | Specifies the ARN of the Amazon SNS topic that CloudTrail uses to send notifications when log files are delivered. The following is the format of a topic ARN.<br>`arn:aws:sns:us-east-2:123456789012:MyTopic` |
| `IncludeGlobalServiceEvents` | boolean | no |  | Set to True to include Amazon Web Services API calls from Amazon Web Services global services such as IAM. Otherwise, False. Setting this value to `true` only delivers global service events to the trail if the trail is multi-Region or if the trail's home Region is the partition leader Region (for example, us-east-1). |
| `IsMultiRegionTrail` | boolean | no |  | Specifies whether the trail exists only in one Region or exists in all Regions. |
| `HomeRegion` | string | no |  | The Region in which the trail was created. |
| `TrailARN` | string | no |  | Specifies the ARN of the trail. The following is the format of a trail ARN.<br>`arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail` |
| `LogFileValidationEnabled` | boolean | no |  | Specifies whether log file validation is enabled. |
| `CloudWatchLogsLogGroupArn` | string | no |  | Specifies an Amazon Resource Name (ARN), a unique identifier that represents the log group to which CloudTrail logs will be delivered. |
| `CloudWatchLogsRoleArn` | string | no |  | Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group. |
| `KmsKeyId` | string | no |  | Specifies the KMS key ID that encrypts the logs and digest files delivered by CloudTrail. The value is a fully specified ARN to a KMS key in the following format.<br>`arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012` |
| `HasCustomEventSelectors` | boolean | no |  | Specifies if the trail has custom event selectors. |
| `HasInsightSelectors` | boolean | no |  | Specifies whether a trail has insight types specified in an `InsightSelector` list. |
| `IsOrganizationTrail` | boolean | no |  | Specifies whether the trail is an organization trail. |
| `RecursiveLogging` | boolean | no |  | Specifies whether recursive logging is enabled for the trail. If you set `RecursiveLogging` to `false`, CloudTrail suppresses events generated by CloudTrail when it delivers log files to your trail's destinations, including Amazon S3 and CloudWatch Logs. The default value is `true`. |

### TrailAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified trail already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### TrailInfo

- Kind: structure
- Information about a CloudTrail trail, including the trail's name, home Region, and Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrailARN` | string | no |  | The ARN of a trail. |
| `Name` | string | no |  | The name of a trail. |
| `HomeRegion` | string | no |  | The Amazon Web Services Region in which a trail was created. |

### TrailNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the trail with the given name is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### TrailNotProvidedException

- Kind: structure (error, client, HTTP 404)
- This exception is no longer in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `TagContext` |  |
| `RequestContext` |  |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the requested operation is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 4..1000; pattern `.*` | Brief description of the exception returned by the request. |

### Widget

- Kind: structure
- A widget on a CloudTrail Lake dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryAlias` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9._\-]*$` | The query alias used to identify the query for the widget. |
| `QueryStatement` | string | no | length 1..10000; pattern `^(?s)` | The SQL query statement for the widget. |
| `QueryParameters` | list<string> | no | length 1..10 | The query parameters for the widget. |
| `ViewProperties` | map<string, string> | no |  | The view properties for the widget. For more information about view properties, see [View properties for widgets](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/lake-widget-properties.html) in the CloudTrail User Guide.. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the data type `KmsKeyDisabledException` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: members of the data type `EventDataStore`: `TerminationProtectionEnabled` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "TerminationProtectionEnabled is no longer returned by ListEventDataStores"); `Status` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Status is no longer returned by ListEventDataStores"); `AdvancedEventSelectors` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AdvancedEventSelectors is no longer returned by ListEventDataStores"); `MultiRegionEnabled` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "MultiRegionEnabled is no longer returned by ListEventDataStores"); `OrganizationEnabled` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "OrganizationEnabled is no longer returned by ListEventDataStores"); `RetentionPeriod` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "RetentionPeriod is no longer returned by ListEventDataStores"); `CreatedTimestamp` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "CreatedTimestamp is no longer returned by ListEventDataStores"); `UpdatedTimestamp` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "UpdatedTimestamp is no longer returned by ListEventDataStores").
- Deprecated: members of the data type `Trail`: `SnsTopicName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Corrected from the official docs: the model documentation of `DataResource` says "A user uploads an object to an Amazon S3 bucket named arn:aws:s3:::amzn-s3-demo-bucket1."; the example configures logging of all data events for `amzn-s3-demo-bucket1`, so an upload to the same bucket would be logged; the next item says the bucket was not specified for the trail. The same example in the AWS CloudTrail User Guide uses a second bucket for the event that is not logged. The API Reference page of `DataResource` (https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_DataResource.html, retrieved 2026-12-13) repeats the model text. The AWS CloudTrail User Guide (Logging data events, "Logging data events for all S3 objects in an S3 bucket") (https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html, retrieved 2026-12-13) states "Another user uploads an object to `amzn-s3-demo-bucket2`.". The page shows the corrected text "You can configure the `DataResource` in an `EventSelector` to log data events for the following three resource types:<br>- `AWS::DynamoDB::Table`<br>- `AWS::Lambda::Function`<br>- `AWS::S3::Object`<br>To log data events for all other resource types including objects stored in [directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html), you must use [AdvancedEventSelectors](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AdvancedEventSelector.html). You must also use `AdvancedEventSelectors` if you want to filter on the `eventName` field.<br>Configure the `DataResource` to specify the resource type and resource ARNs for which you want to log data events.<br>Note:<br>The total number of allowed data resources is 250. This number can be distributed between 1 and 5 event selectors, but the total cannot exceed 250 across all selectors for the trail.<br>The following example demonstrates how logging works when you configure logging of all data events for a general purpose bucket named `amzn-s3-demo-bucket1`. In this example, the CloudTrail user specified an empty prefix, and the option to log both `Read` and `Write` data events.<br>- A user uploads an image file to `amzn-s3-demo-bucket1`.<br>- The `PutObject` API operation is an Amazon S3 object-level API. It is recorded as a data event in CloudTrail. Because the CloudTrail user specified an S3 bucket with an empty prefix, events that occur on any object in that bucket are logged. The trail processes and logs the event.<br>- A user uploads an object to an Amazon S3 bucket named `arn:aws:s3:::amzn-s3-demo-bucket2`.<br>- The `PutObject` API operation occurred for an object in an S3 bucket that the CloudTrail user didn't specify for the trail. The trail doesn’t log the event.<br>The following example demonstrates how logging works when you configure logging of Lambda data events for a Lambda function named MyLambdaFunction, but not for all Lambda functions.<br>- A user runs a script that includes a call to the MyLambdaFunction function and the MyOtherLambdaFunction function.<br>- The `Invoke` API operation on MyLambdaFunction is an Lambda API. It is recorded as a data event in CloudTrail. Because the CloudTrail user specified logging data events for MyLambdaFunction, any invocations of that function are logged. The trail processes and logs the event.<br>- The `Invoke` API operation on MyOtherLambdaFunction is an Lambda API. Because the CloudTrail user did not specify logging data events for all Lambda functions, the `Invoke` operation for MyOtherLambdaFunction does not match the function specified for the trail. The trail doesn’t log the event." instead of the model text.
- Corrected from the official docs: the model documentation of `EventCategory` says "Specifies the event category for which aggregation configuration is enabled. Valid value is Data."; this enum is the type of the `LookupEvents` request parameter `EventCategory` and its only value in the same model is `insight`, while `Data` is the only value of `EventCategoryAggregation`, the type of `AggregationConfiguration.EventCategory`, whose API Reference page (https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_AggregationConfiguration.html, retrieved 2026-12-13) describes it as "Specifies the event category for which aggregation should be performed." with "Valid Values: `Data`". The AWS CloudTrail API Reference (LookupEvents, request parameter `EventCategory`) (https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_LookupEvents.html, retrieved 2026-12-13) states "Specifies the event category. If you do not specify an event category, events of the category are not returned in the response. For example, if you do not specify `insight` as the value of `EventCategory`, no Insights events are returned. Type: String Valid Values: `insight`". The page shows the corrected text "Specifies the event category. Valid value is `insight`." instead of the model text.

## Related

- [README](README.md)
