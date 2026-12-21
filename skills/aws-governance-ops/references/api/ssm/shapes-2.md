---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) data types (ssm) (part 2/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json#L22473-L22483 (shape `NodeAggregatorType`, lines 22473-22483 of the model file, verbatim):

```json
    "com.amazonaws.ssm#NodeAggregatorType": {
      "type": "enum",
      "members": {
        "COUNT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Count"
          }
        }
      }
    },
```

## Options / Props

### CommandInvocation

- Kind: structure
- An invocation is a copy of a command sent to a specific managed node. A command can apply to one or more managed nodes. A command invocation applies to one managed node. For example, if a user runs `SendCommand` against three managed nodes, then a command invocation is created for each requested managed node ID. A command invocation returns status and detail information about a command you ran.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandId` | string | no | length 36..36 | The command against which this invocation was requested. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID in which this invocation was requested. |
| `InstanceName` | string | no | length 0..255 | The fully qualified host name of the managed node. |
| `Comment` | string | no | length 0..100 | User-specified information about the command, such as a brief description of what the command should do. |
| `DocumentName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The document name that was requested for execution. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The Systems Manager document (SSM document) version. |
| `RequestedDateTime` | timestamp | no |  | The time and date the request was sent to this managed node. |
| `Status` | [CommandInvocationStatus](shapes-1.md#commandinvocationstatus) | no |  | Whether or not the invocation succeeded, failed, or is pending. |
| `StatusDetails` | string | no | length 0..100 | A detailed status of the command execution for each invocation (each managed node targeted by the command). StatusDetails includes more information than Status because it includes states resulting from error and concurrency control parameters. StatusDetails can show different results than Status. For more information about these statuses, see [Understanding command statuses](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitor-commands.html) in the Amazon Web Services Systems Manager User Guide. StatusDetails can be one of the following values:<br>- Pending: The command hasn't been sent to the managed node.<br>- In Progress: The command has been sent to the managed node but hasn't reached a terminal state.<br>- Success: The execution of the command or plugin was successfully completed. This is a terminal state.<br>- Delivery Timed Out: The command wasn't delivered to the managed node before the delivery timeout expired. Delivery timeouts don't count against the parent command's `MaxErrors` limit, but they do contribute to whether the parent command status is Success or Incomplete. This is a terminal state.<br>- Execution Timed Out: Command execution started on the managed node, but the execution wasn't complete before the execution timeout expired. Execution timeouts count against the `MaxErrors` limit of the parent command. This is a terminal state.<br>- Failed: The command wasn't successful on the managed node. For a plugin, this indicates that the result code wasn't zero. For a command invocation, this indicates that the result code for one or more plugins wasn't zero. Invocation failures count against the `MaxErrors` limit of the parent command. This is a terminal state.<br>- Cancelled: The command was terminated before it was completed. This is a terminal state.<br>- Undeliverable: The command can't be delivered to the managed node. The managed node might not exist or might not be responding. Undeliverable invocations don't count against the parent command's MaxErrors limit and don't contribute to whether the parent command status is Success or Incomplete. This is a terminal state.<br>- Terminated: The parent command exceeded its MaxErrors limit and subsequent command invocations were canceled by the system. This is a terminal state.<br>- Delayed: The system attempted to send the command to the managed node but wasn't successful. The system retries again. |
| `TraceOutput` | string | no | length 0..2500 | Gets the trace output sent by the agent. |
| `StandardOutputUrl` | string | no |  | The URL to the plugin's StdOut file in Amazon Simple Storage Service (Amazon S3), if the S3 bucket was defined for the parent command. For an invocation, `StandardOutputUrl` is populated if there is just one plugin defined for the command, and the S3 bucket was defined for the command. |
| `StandardErrorUrl` | string | no |  | The URL to the plugin's StdErr file in Amazon Simple Storage Service (Amazon S3), if the S3 bucket was defined for the parent command. For an invocation, `StandardErrorUrl` is populated if there is just one plugin defined for the command, and the S3 bucket was defined for the command. |
| `CommandPlugins` | list<[CommandPlugin](shapes-1.md#commandplugin)> | no |  | Plugins processed by the command. |
| `ServiceRole` | string | no |  | The Identity and Access Management (IAM) service role that Run Command, a tool in Amazon Web Services Systems Manager, uses to act on your behalf when sending notifications about command status changes on a per managed node basis. |
| `NotificationConfig` | [NotificationConfig](shapes-2.md#notificationconfig) | no |  | Configurations for sending notifications about command status changes on a per managed node basis. |
| `CloudWatchOutputConfig` | [CloudWatchOutputConfig](shapes-1.md#cloudwatchoutputconfig) | no |  | Amazon CloudWatch Logs information where you want Amazon Web Services Systems Manager to send the command output. |

### InvalidDeleteInventoryParametersException

- Kind: structure (error, client)
- One or more of the parameters specified for the delete operation isn't valid. Verify all parameters and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDeletionIdException

- Kind: structure (error, client)
- The ID specified for the delete operation doesn't exist or isn't valid. Verify the ID and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDocument

- Kind: structure (error, client)
- The specified SSM document doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The SSM document doesn't exist or the document isn't available to the user. This exception can be issued by various API operations. |

### InvalidDocumentContent

- Kind: structure (error, client)
- The content for the document isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A description of the validation error. |

### InvalidDocumentOperation

- Kind: structure (error, client)
- You attempted to delete a document while it is still shared. You must stop sharing the document before you can delete it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDocumentSchemaVersion

- Kind: structure (error, client)
- The version of the document schema isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDocumentType

- Kind: structure (error, client)
- The SSM document type isn't valid. Valid document types are described in the `DocumentType` property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDocumentVersion

- Kind: structure (error, client)
- The document version isn't valid or doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidFilter

- Kind: structure (error, client)
- The filter name isn't valid. Verify that you entered the correct name and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidFilterKey

- Kind: structure (error, client)
- The specified key isn't valid.

(no members)

### InvalidFilterOption

- Kind: structure (error, client)
- The specified filter option isn't valid. Valid options are Equals and BeginsWith. For Path filter, valid options are Recursive and OneLevel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The specified filter option isn't valid. Valid options are Equals and BeginsWith. For Path filter, valid options are Recursive and OneLevel. |

### InvalidFilterValue

- Kind: structure (error, client)
- The filter value isn't valid. Verify the value and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInstanceId

- Kind: structure (error, client)
- The following problems can cause this exception:<br>- You don't have permission to access the managed node.<br>- Amazon Web Services Systems Manager Agent (SSM Agent) isn't running. Verify that SSM Agent is running.<br>- SSM Agent isn't registered with the SSM endpoint. Try reinstalling SSM Agent.<br>- The managed node isn't in a valid state. Valid states are: `Running`, `Pending`, `Stopped`, and `Stopping`. Invalid states are: `Shutting-down` and `Terminated`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInstanceInformationFilterValue

- Kind: structure (error, client)
- The specified filter value isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidInstancePropertyFilterValue

- Kind: structure (error, client)
- The specified filter value isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidInventoryGroupException

- Kind: structure (error, client)
- The specified inventory group isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInventoryItemContextException

- Kind: structure (error, client)
- You specified invalid keys or values in the `Context` attribute for `InventoryItem`. Verify the keys and values, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInventoryRequestException

- Kind: structure (error, client)
- The request isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidItemContentException

- Kind: structure (error, client)
- One or more content items isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 1..100; pattern `^(AWS\|Custom):.*$` |  |
| `Message` | string | no |  |  |

### InvalidKeyId

- Kind: structure (error, client)
- The query key ID isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNextToken

- Kind: structure (error, client)
- The specified token isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNotificationConfig

- Kind: structure (error, client)
- One or more configuration items isn't valid. Verify that a valid Amazon Resource Name (ARN) was provided for an Amazon Simple Notification Service topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOptionException

- Kind: structure (error, client)
- The delete inventory option specified isn't valid. Verify the option and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOutputFolder

- Kind: structure (error, client)
- The S3 bucket doesn't exist.

(no members)

### InvalidOutputLocation

- Kind: structure (error, client)
- The output location isn't valid or doesn't exist.

(no members)

### InvalidParameters

- Kind: structure (error, client)
- You must specify values for all required parameters in the Amazon Web Services Systems Manager document (SSM document). You can only supply values to parameters defined in the SSM document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidPermissionType

- Kind: structure (error, client)
- The permission type isn't supported. Share is the only supported permission type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidPluginName

- Kind: structure (error, client)
- The plugin name isn't valid.

(no members)

### InvalidPolicyAttributeException

- Kind: structure (error, client)
- A policy attribute or its value is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPolicyTypeException

- Kind: structure (error, client)
- The policy type isn't supported. Parameter Store supports the following policy types: Expiration, ExpirationNotification, and NoChangeNotification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidResourceId

- Kind: structure (error, client)
- The resource ID isn't valid. Verify that you entered the correct ID and try again.

(no members)

### InvalidResourceType

- Kind: structure (error, client)
- The resource type isn't valid. For example, if you are attempting to tag an EC2 instance, the instance must be a registered managed node.

(no members)

### InvalidResultAttributeException

- Kind: structure (error, client)
- The specified inventory item result attribute isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRole

- Kind: structure (error, client)
- The role name can't contain invalid characters. Also verify that you specified an IAM role for notifications that includes the required trust policy. For information about configuring the IAM role for Run Command notifications, see [Monitoring Systems Manager status changes using Amazon SNS notifications](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitoring-sns-notifications.html) in the Amazon Web Services Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSchedule

- Kind: structure (error, client)
- The schedule is invalid. Verify your cron or rate expression and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTag

- Kind: structure (error, client)
- The specified tag key or value isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTarget

- Kind: structure (error, client)
- The target isn't valid or doesn't exist. It might not be configured for Systems Manager or you might not have permission to perform the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTargetMaps

- Kind: structure (error, client)
- TargetMap parameter isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTypeNameException

- Kind: structure (error, client)
- The parameter type name isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidUpdate

- Kind: structure (error, client)
- The update isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InventoryAggregator

- Kind: structure
- Specifies the inventory type and attribute for the aggregation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | no | length 1..1000 | The inventory type and attribute name for aggregation. |
| `Aggregators` | list<[InventoryAggregator](shapes-2.md#inventoryaggregator)> | no | length 1..10 | Nested aggregators to further refine aggregation for an inventory type. |
| `Groups` | list<[InventoryGroup](shapes-2.md#inventorygroup)> | no | length 1..15 | A user-defined set of one or more filters on which to aggregate inventory data. Groups return a count of resources that match and don't match the specified criteria. |

### InventoryAttributeDataType

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `number` |  |

### InventoryDeletionStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Complete` |  |

### InventoryDeletionStatusItem

- Kind: structure
- Status information returned by the `DeleteInventory` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeletionId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The deletion ID returned by the `DeleteInventory` operation. |
| `TypeName` | string | no | length 1..100; pattern `^(AWS\|Custom):.*$` | The name of the inventory data type. |
| `DeletionStartTime` | timestamp | no |  | The UTC timestamp when the delete operation started. |
| `LastStatus` | [InventoryDeletionStatus](shapes-2.md#inventorydeletionstatus) | no |  | The status of the operation. Possible values are InProgress and Complete. |
| `LastStatusMessage` | string | no |  | Information about the status. |
| `DeletionSummary` | [InventoryDeletionSummary](shapes-2.md#inventorydeletionsummary) | no |  | Information about the delete operation. For more information about this summary, see [Understanding the delete inventory summary](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-custom.html#delete-custom-inventory) in the Amazon Web Services Systems Manager User Guide. |
| `LastStatusUpdateTime` | timestamp | no |  | The UTC timestamp of when the last status report. |

### InventoryDeletionSummary

- Kind: structure
- Information about the delete operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCount` | integer | no | model default `0` | The total number of items to delete. This count doesn't change during the delete operation. |
| `RemainingCount` | integer | no | model default `0` | Remaining number of items to delete. |
| `SummaryItems` | list<[InventoryDeletionSummaryItem](shapes-2.md#inventorydeletionsummaryitem)> | no |  | A list of counts and versions for deleted items. |

### InventoryDeletionSummaryItem

- Kind: structure
- Either a count, remaining count, or a version number in a delete inventory summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no | pattern `^([0-9]{1,6})(\.[0-9]{1,6})$` | The inventory type version. |
| `Count` | integer | no | model default `0` | A count of the number of deleted items. |
| `RemainingCount` | integer | no | model default `0` | The remaining number of items to delete. |

### InventoryFilter

- Kind: structure
- One or more filters. Use a filter to return a more specific list of results.<br>Example formats for the `aws ssm get-inventory` command:<br>`--filters Key=AWS:InstanceInformation.AgentType,Values=amazon-ssm-agent,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.AgentVersion,Values=3.3.2299.0,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.ComputerName,Values=ip-192.0.2.0.us-east-2.compute.internal,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.InstanceId,Values=i-0a4cd6ceffEXAMPLE,i-1a2b3c4d5e6EXAMPLE,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.InstanceStatus,Values=Active,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.IpAddress,Values=198.51.100.0,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.PlatformName,Values="Amazon Linux",Type=Equal`<br>`--filters Key=AWS:InstanceInformation.PlatformType,Values=Linux,Type=Equal`<br>`--filters Key=AWS:InstanceInformation.PlatformVersion,Values=2023,Type=BeginWith`<br>`--filters Key=AWS:InstanceInformation.ResourceType,Values=EC2Instance,Type=Equal`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..200 | The name of the filter key. |
| `Values` | list<string> | yes | length 1..40 | Inventory filter values. |
| `Type` | [InventoryQueryOperatorType](shapes-2.md#inventoryqueryoperatortype) | no |  | The type of filter.<br>Note:<br>The `Exists` filter must be used with aggregators. For more information, see [Aggregating inventory data](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-aggregate.html) in the Amazon Web Services Systems Manager User Guide. |

### InventoryGroup

- Kind: structure
- A user-defined set of one or more filters on which to aggregate inventory data. Groups return a count of resources that match and don't match the specified criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..200 | The name of the group. |
| `Filters` | list<[InventoryFilter](shapes-2.md#inventoryfilter)> | yes | length 1..5 | Filters define the criteria for the group. The `matchingCount` field displays the number of resources that match the criteria. The `notMatchingCount` field displays the number of resources that don't match the criteria. |

### InventoryItem

- Kind: structure
- Information collected from managed nodes based on your inventory policy document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | The name of the inventory type. Default inventory item type names start with `AWS`. Custom inventory type names will start with Custom. Default inventory item types include the following: `AWS:AWSComponent`, `AWS:Application`, `AWS:InstanceInformation`, `AWS:Network`, and `AWS:WindowsUpdate`. |
| `SchemaVersion` | string | yes | pattern `^([0-9]{1,6})(\.[0-9]{1,6})$` | The schema version for the inventory item. |
| `CaptureTime` | string | yes | pattern `^(20)[0-9][0-9]-(0[1-9]\|1[012])-([12][0-9]\|3[01]\|0[1-9])(T)(2[0-3]\|[0-1][0-9])(:[0-5][0-9])(:[0-5][0-9])(Z)$` | The time the inventory information was collected. |
| `ContentHash` | string | no | length 0..256 | MD5 hash of the inventory item type contents. The content hash is used to determine whether to update inventory information. The PutInventory API doesn't update the inventory item type contents if the MD5 hash hasn't changed since last update. |
| `Content` | list<map<string, string>> | no | length 0..10000 | The inventory data of the inventory type. |
| `Context` | map<string, string> | no | length 0..50 | A map of associated properties for a specified inventory type. For example, with this attribute, you can specify the `ExecutionId`, `ExecutionType`, `ComplianceType` properties of the `AWS:ComplianceItem` type. |

### InventoryItemAttribute

- Kind: structure
- Attributes are the entries within the inventory item content. It contains name and value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Name of the inventory item attribute. |
| `DataType` | [InventoryAttributeDataType](shapes-2.md#inventoryattributedatatype) | yes |  | The data type of the inventory item attribute. |

### InventoryItemSchema

- Kind: structure
- The inventory item schema definition. Users can use this to compose inventory query filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | The name of the inventory type. Default inventory item type names start with Amazon Web Services. Custom inventory type names will start with Custom. Default inventory item types include the following: `AWS:AWSComponent`, `AWS:Application`, `AWS:InstanceInformation`, `AWS:Network`, and `AWS:WindowsUpdate`. |
| `Version` | string | no | pattern `^([0-9]{1,6})(\.[0-9]{1,6})$` | The schema version for the inventory item. |
| `Attributes` | list<[InventoryItemAttribute](shapes-2.md#inventoryitemattribute)> | yes | length 1..50 | The schema attributes for inventory. This contains data type and attribute name. |
| `DisplayName` | string | no |  | The alias name of the inventory type. The alias name is used for display purposes. |

### InventoryQueryOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |
| `NotEqual` |  |
| `BeginWith` |  |
| `LessThan` |  |
| `GreaterThan` |  |
| `Exists` |  |

### InventoryResultEntity

- Kind: structure
- Inventory query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | ID of the inventory result entity. For example, for managed node inventory the result will be the managed node ID. For EC2 instance inventory, the result will be the instance ID. |
| `Data` | map<string, [InventoryResultItem](shapes-2.md#inventoryresultitem)> | no |  | The data section in the inventory result entity JSON. |

### InventoryResultItem

- Kind: structure
- The inventory result item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | The name of the inventory result item type. |
| `SchemaVersion` | string | yes | pattern `^([0-9]{1,6})(\.[0-9]{1,6})$` | The schema version for the inventory result item/ |
| `CaptureTime` | string | no | pattern `^(20)[0-9][0-9]-(0[1-9]\|1[012])-([12][0-9]\|3[01]\|0[1-9])(T)(2[0-3]\|[0-1][0-9])(:[0-5][0-9])(:[0-5][0-9])(Z)$` | The time inventory item data was captured. |
| `ContentHash` | string | no | length 0..256 | MD5 hash of the inventory item type contents. The content hash is used to determine whether to update inventory information. The PutInventory API doesn't update the inventory item type contents if the MD5 hash hasn't changed since last update. |
| `Content` | list<map<string, string>> | yes | length 0..10000 | Contains all the inventory data of the item type. Results include attribute names and values. |

### InventorySchemaDeleteOption

- Kind: enum

| Value | Description |
|---|---|
| `DisableSchema` |  |
| `DeleteSchema` |  |

### InvocationDoesNotExist

- Kind: structure (error, client)
- The command ID and managed node ID you specified didn't match any invocations. Verify the command ID and the managed node ID and try again.

(no members)

### ItemContentMismatchException

- Kind: structure (error, client)
- The inventory item has invalid content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 1..100; pattern `^(AWS\|Custom):.*$` |  |
| `Message` | string | no |  |  |

### ItemSizeLimitExceededException

- Kind: structure (error, client)
- The inventory item size has exceeded the size limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 1..100; pattern `^(AWS\|Custom):.*$` |  |
| `Message` | string | no |  |  |

### LastResourceDataSyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `Successful` |  |
| `Failed` |  |
| `InProgress` |  |

### LoggingInfo

- Kind: structure
- Information about an Amazon Simple Storage Service (Amazon S3) bucket to write managed node-level logs to.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketName` | string | yes | length 3..63 | The name of an S3 bucket where execution logs are stored. |
| `S3KeyPrefix` | string | no | length 0..500 | (Optional) The S3 bucket subfolder. |
| `S3Region` | string | yes | length 3..20 | The Amazon Web Services Region where the S3 bucket is located. |

### MaintenanceWindowAutomationParameters

- Kind: structure
- The parameters for an `AUTOMATION` task type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of an Automation runbook to use during task execution. |
| `Parameters` | map<string, list<string>> | no | length 1..200 | The parameters for the `AUTOMATION` task.<br>For information about specifying and updating task parameters, see RegisterTaskWithMaintenanceWindow and UpdateMaintenanceWindowTask.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>For `AUTOMATION` task types, Amazon Web Services Systems Manager ignores any values specified for these parameters. |

### MaintenanceWindowExecution

- Kind: structure
- Describes the information about an execution of a maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window. |
| `WindowExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution. |
| `Status` | [MaintenanceWindowExecutionStatus](shapes-2.md#maintenancewindowexecutionstatus) | no |  | The status of the execution. |
| `StatusDetails` | string | no | length 0..250 | The details explaining the status. Not available for all status values. |
| `StartTime` | timestamp | no |  | The time the execution started. |
| `EndTime` | timestamp | no |  | The time the execution finished. |

### MaintenanceWindowExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `SKIPPED_OVERLAPPING` |  |

### MaintenanceWindowExecutionTaskIdentity

- Kind: structure
- Information about a task execution performed as part of a maintenance window execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution that ran the task. |
| `TaskExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the specific task execution in the maintenance window execution. |
| `Status` | [MaintenanceWindowExecutionStatus](shapes-2.md#maintenancewindowexecutionstatus) | no |  | The status of the task execution. |
| `StatusDetails` | string | no | length 0..250 | The details explaining the status of the task execution. Not available for all status values. |
| `StartTime` | timestamp | no |  | The time the task execution started. |
| `EndTime` | timestamp | no |  | The time the task execution finished. |
| `TaskArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the task that ran. |
| `TaskType` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) | no |  | The type of task that ran. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The details for the CloudWatch alarm applied to your maintenance window task. |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarm that was invoked by the maintenance window task. |

### MaintenanceWindowExecutionTaskInvocationIdentity

- Kind: structure
- Describes the information about a task invocation for a particular target as part of a task execution performed as part of a maintenance window execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution that ran the task. |
| `TaskExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the specific task execution in the maintenance window execution. |
| `InvocationId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the task invocation. |
| `ExecutionId` | string | no |  | The ID of the action performed in the service that actually handled the task invocation. If the task type is `RUN_COMMAND`, this value is the command ID. |
| `TaskType` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) | no |  | The task type. |
| `Parameters` | string | no | sensitive | The parameters that were provided for the invocation when it was run. |
| `Status` | [MaintenanceWindowExecutionStatus](shapes-2.md#maintenancewindowexecutionstatus) | no |  | The status of the task invocation. |
| `StatusDetails` | string | no | length 0..250 | The details explaining the status of the task invocation. Not available for all status values. |
| `StartTime` | timestamp | no |  | The time the invocation started. |
| `EndTime` | timestamp | no |  | The time the invocation finished. |
| `OwnerInformation` | string | no | length 1..128; sensitive | User-provided value that was specified when the target was registered with the maintenance window. This was also included in any Amazon CloudWatch Events events raised during the task invocation. |
| `WindowTargetId` | string | no | length 0..36 | The ID of the target definition in this maintenance window the invocation was performed for. |

### MaintenanceWindowFilter

- Kind: structure
- Filter used in the request. Supported filter keys depend on the API operation that includes the filter. API operations that use `MaintenanceWindowFilter>` include the following:<br>- DescribeMaintenanceWindowExecutions<br>- DescribeMaintenanceWindowExecutionTaskInvocations<br>- DescribeMaintenanceWindowExecutionTasks<br>- DescribeMaintenanceWindows<br>- DescribeMaintenanceWindowTargets<br>- DescribeMaintenanceWindowTasks

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The name of the filter. |
| `Values` | list<string> | no |  | The filter values. |

### MaintenanceWindowIdentity

- Kind: structure
- Information about the maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window. |
| `Description` | string | no | length 1..128; sensitive | A description of the maintenance window. |
| `Enabled` | boolean | no | model default `false` | Indicates whether the maintenance window is enabled. |
| `Duration` | integer | no | range 1..24 | The duration of the maintenance window in hours. |
| `Cutoff` | integer | no | range 0..23; model default `0` | The number of hours before the end of the maintenance window that Amazon Web Services Systems Manager stops scheduling new tasks for execution. |
| `Schedule` | string | no | length 1..256 | The schedule of the maintenance window in the form of a cron or rate expression. |
| `ScheduleTimezone` | string | no |  | The time zone that the scheduled maintenance window executions are based on, in Internet Assigned Numbers Authority (IANA) format. |
| `ScheduleOffset` | integer | no | range 1..6 | The number of days to wait to run a maintenance window after the scheduled cron expression date and time. |
| `EndDate` | string | no |  | The date and time, in ISO-8601 Extended format, for when the maintenance window is scheduled to become inactive. |
| `StartDate` | string | no |  | The date and time, in ISO-8601 Extended format, for when the maintenance window is scheduled to become active. |
| `NextExecutionTime` | string | no |  | The next time the maintenance window will actually run, taking into account any specified times for the maintenance window to become active or inactive. |

### MaintenanceWindowIdentityForTarget

- Kind: structure
- The maintenance window to which the specified target belongs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window. |

### MaintenanceWindowLambdaParameters

- Kind: structure
- The parameters for a `LAMBDA` task type.<br>For information about specifying and updating task parameters, see RegisterTaskWithMaintenanceWindow and UpdateMaintenanceWindowTask.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>For Lambda tasks, Systems Manager ignores any values specified for TaskParameters and LoggingInfo.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientContext` | string | no | length 1..8000 | Pass client-specific information to the Lambda function that you are invoking. You can then process the client information in your Lambda function as you choose through the context variable. |
| `Qualifier` | string | no | length 1..128 | (Optional) Specify an Lambda function version or alias name. If you specify a function version, the operation uses the qualified function Amazon Resource Name (ARN) to invoke a specific Lambda function. If you specify an alias name, the operation uses the alias ARN to invoke the Lambda function version to which the alias points. |
| `Payload` | blob | no | length 0..4096; sensitive | JSON to provide to your Lambda function as input. |

### MaintenanceWindowResourceType

- Kind: enum

| Value | Description |
|---|---|
| `INSTANCE` |  |
| `RESOURCE_GROUP` |  |

### MaintenanceWindowRunCommandParameters

- Kind: structure
- The parameters for a `RUN_COMMAND` task type.<br>For information about specifying and updating task parameters, see RegisterTaskWithMaintenanceWindow and UpdateMaintenanceWindowTask.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>For `RUN_COMMAND` tasks, Systems Manager uses specified values for `TaskParameters` and `LoggingInfo` only if no values are specified for `TaskInvocationParameters`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no | length 0..100 | Information about the commands to run. |
| `CloudWatchOutputConfig` | [CloudWatchOutputConfig](shapes-1.md#cloudwatchoutputconfig) | no |  |  |
| `DocumentHash` | string | no | length 0..256 | The SHA-256 or SHA-1 hash created by the system when the document was created. SHA-1 hashes have been deprecated. |
| `DocumentHashType` | [DocumentHashType](shapes-1.md#documenthashtype) | no |  | SHA-256 or SHA-1. SHA-1 hashes have been deprecated. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The Amazon Web Services Systems Manager document (SSM document) version to use in the request. You can specify `$DEFAULT`, `$LATEST`, or a specific version number. If you run commands by using the Amazon Web Services CLI, then you must escape the first two options by using a backslash. If you specify a version number, then you don't need to use the backslash. For example:<br>`--document-version "\$DEFAULT"`<br>`--document-version "\$LATEST"`<br>`--document-version "3"` |
| `NotificationConfig` | [NotificationConfig](shapes-2.md#notificationconfig) | no |  | Configurations for sending notifications about command status changes on a per-managed node basis. |
| `OutputS3BucketName` | string | no | length 3..63 | The name of the Amazon Simple Storage Service (Amazon S3) bucket. |
| `OutputS3KeyPrefix` | string | no | length 0..500 | The S3 bucket subfolder. |
| `Parameters` | map<string, list<string>> | no | sensitive | The parameters for the `RUN_COMMAND` task execution. |
| `ServiceRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM service role for Amazon Web Services Systems Manager to assume when running a maintenance window task. If you do not specify a service role ARN, Systems Manager uses a service-linked role in your account. If no appropriate service-linked role for Systems Manager exists in your account, it is created when you run `RegisterTaskWithMaintenanceWindow`.<br>However, for an improved security posture, we strongly recommend creating a custom policy and custom service role for running your maintenance window tasks. The policy can be crafted to provide only the permissions needed for your particular maintenance window tasks. For more information, see [Setting up Maintenance Windows](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-maintenance-permissions.html) in the in the Amazon Web Services Systems Manager User Guide. |
| `TimeoutSeconds` | integer | no | range 30..2592000 | If this time is reached and the command hasn't already started running, it doesn't run. |

### MaintenanceWindowStepFunctionsParameters

- Kind: structure
- The parameters for a `STEP_FUNCTIONS` task.<br>For information about specifying and updating task parameters, see RegisterTaskWithMaintenanceWindow and UpdateMaintenanceWindowTask.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>For Step Functions tasks, Systems Manager ignores any values specified for `TaskParameters` and `LoggingInfo`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | string | no | length 0..4096; sensitive | The inputs for the `STEP_FUNCTIONS` task. |
| `Name` | string | no | length 1..80 | The name of the `STEP_FUNCTIONS` task. |

### MaintenanceWindowTaskCutoffBehavior

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUE_TASK` |  |
| `CANCEL_TASK` |  |

### MaintenanceWindowTaskInvocationParameters

- Kind: structure
- The parameters for task execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunCommand` | [MaintenanceWindowRunCommandParameters](shapes-2.md#maintenancewindowruncommandparameters) | no |  | The parameters for a `RUN_COMMAND` task type. |
| `Automation` | [MaintenanceWindowAutomationParameters](shapes-2.md#maintenancewindowautomationparameters) | no |  | The parameters for an `AUTOMATION` task type. |
| `StepFunctions` | [MaintenanceWindowStepFunctionsParameters](shapes-2.md#maintenancewindowstepfunctionsparameters) | no |  | The parameters for a `STEP_FUNCTIONS` task type. |
| `Lambda` | [MaintenanceWindowLambdaParameters](shapes-2.md#maintenancewindowlambdaparameters) | no |  | The parameters for a `LAMBDA` task type. |

### MaintenanceWindowTaskParameterValueExpression

- Kind: structure
- Defines the values for a task parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no | sensitive | This field contains an array of 0 or more strings, each 1 to 255 characters in length. |

### MaintenanceWindowTaskType

- Kind: enum

| Value | Description |
|---|---|
| `RUN_COMMAND` |  |
| `AUTOMATION` |  |
| `STEP_FUNCTIONS` |  |
| `LAMBDA` |  |

### MalformedResourcePolicyDocumentException

- Kind: structure (error, client)
- The specified policy document is malformed or invalid, or excessive `PutResourcePolicy` or `DeleteResourcePolicy` calls have been made.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ManagedStatus

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `Managed` |  |
| `Unmanaged` |  |

### MaxDocumentSizeExceeded

- Kind: structure (error, client)
- The size limit of a document is 64 KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MetadataValue

- Kind: structure
- Metadata to assign to an Application Manager application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | length 1..4096 | Metadata value to assign to an Application Manager application. |

### NoLongerSupportedException

- Kind: structure (error, client)
- The requested operation is no longer supported by Systems Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NodeAggregator

- Kind: structure
- One or more aggregators for viewing counts of nodes using different dimensions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregatorType` | [NodeAggregatorType](shapes-2.md#nodeaggregatortype) | yes |  | The aggregator type for limiting a node summary. Currently, only `Count` is supported. |
| `TypeName` | [NodeTypeName](shapes-2.md#nodetypename) | yes |  | The data type name to use for viewing counts of nodes. Currently, only `Instance` is supported. |
| `AttributeName` | [NodeAttributeName](shapes-2.md#nodeattributename) | yes |  | The name of a node attribute on which to limit the count of nodes. |
| `Aggregators` | list<[NodeAggregator](shapes-2.md#nodeaggregator)> | no | length 1..2 | Information about aggregators used to refine a node summary. |

### NodeAggregatorType

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |

### NodeAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `AgentVersion` |  |
| `PlatformName` |  |
| `PlatformType` |  |
| `PlatformVersion` |  |
| `Region` |  |
| `ResourceType` |  |
| `SourceType` |  |
| `AvailabilityZone` |  |

### NodeFilter

- Kind: structure
- The filters for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [NodeFilterKey](shapes-2.md#nodefilterkey) | yes |  | The name of the filter. |
| `Values` | list<string> | yes | length 1..5 | A filter value supported by the specified key. For example, for the key `PlatformType`, supported values include `Linux` and `Windows`. |
| `Type` | [NodeFilterOperatorType](shapes-2.md#nodefilteroperatortype) | no |  | The type of filter operator. |

### NodeFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `AgentType` |  |
| `AgentVersion` |  |
| `ComputerName` |  |
| `InstanceId` |  |
| `InstanceStatus` |  |
| `IpAddress` |  |
| `ManagedStatus` |  |
| `PlatformName` |  |
| `PlatformType` |  |
| `PlatformVersion` |  |
| `ResourceType` |  |
| `OrganizationalUnitId` |  |
| `OrganizationalUnitPath` |  |
| `Region` |  |
| `AccountId` |  |
| `SourceType` |  |
| `SourceId` |  |
| `SourceLocation` |  |
| `AvailabilityZone` |  |
| `AvailabilityZoneId` |  |

### NodeFilterOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |
| `NotEqual` |  |
| `BeginWith` |  |

### NodeOwnerInfo

- Kind: structure
- Information about ownership of a managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the managed node. |
| `OrganizationalUnitId` | string | no | length 1..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | The ID of the organization unit (OU) that the account is part of. |
| `OrganizationalUnitPath` | string | no | length 1..512 | The path for the organizational unit (OU) that owns the managed node. The path for the OU is built using the IDs of the organization, root, and all OUs in the path down to and including the OU. For example:<br>`o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-ghi0-awsccccc/ou-jkl0-awsddddd/` |

### NodeTypeName

- Kind: enum

| Value | Description |
|---|---|
| `Instance` |  |

### NotificationConfig

- Kind: structure
- Configurations for sending notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotificationArn` | string | no |  | An Amazon Resource Name (ARN) for an Amazon Simple Notification Service (Amazon SNS) topic. Run Command pushes notifications about command status changes to this topic. |
| `NotificationEvents` | list<[NotificationEvent](shapes-2.md#notificationevent)> | no |  | The different events for which you can receive notifications. To learn more about these events, see [Monitoring Systems Manager status changes using Amazon SNS notifications](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitoring-sns-notifications.html) in the Amazon Web Services Systems Manager User Guide. |
| `NotificationType` | [NotificationType](shapes-2.md#notificationtype) | no |  | The type of notification.<br>- `Command`: Receive notification when the status of a command changes.<br>- `Invocation`: For commands sent to multiple managed nodes, receive notification on a per-node basis when the status of a command changes. |

### NotificationEvent

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `InProgress` |  |
| `Success` |  |
| `TimedOut` |  |
| `Cancelled` |  |
| `Failed` |  |

### NotificationType

- Kind: enum

| Value | Description |
|---|---|
| `Command` |  |
| `Invocation` |  |

### OperatingSystem

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS` |  |
| `AMAZON_LINUX` |  |
| `AMAZON_LINUX_2` |  |
| `AMAZON_LINUX_2022` |  |
| `UBUNTU` |  |
| `REDHAT_ENTERPRISE_LINUX` |  |
| `SUSE` |  |
| `CENTOS` |  |
| `ORACLE_LINUX` |  |
| `DEBIAN` |  |
| `MACOS` |  |
| `RASPBIAN` |  |
| `ROCKY_LINUX` |  |
| `ALMA_LINUX` |  |
| `AMAZON_LINUX_2023` |  |

### OpsAggregator

- Kind: structure
- One or more aggregators for viewing counts of OpsData using different dimensions such as `Source`, `CreatedTime`, or `Source and CreatedTime`, to name a few.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregatorType` | string | no | length 1..20; pattern `^(range\|count\|sum)$` | Either a `Range` or `Count` aggregator for limiting an OpsData summary. |
| `TypeName` | string | no | length 1..100; pattern `^(AWS\|Custom):.*$` | The data type name to use for viewing counts of OpsData. |
| `AttributeName` | string | no | length 1..128 | The name of an OpsData attribute on which to limit the count of OpsData. |
| `Values` | map<string, string> | no | length 0..5 | The aggregator value. |
| `Filters` | list<[OpsFilter](shapes-2.md#opsfilter)> | no | length 1..5 | The aggregator filters. |
| `Aggregators` | list<[OpsAggregator](shapes-2.md#opsaggregator)> | no | length 1..12 | A nested aggregator for viewing counts of OpsData. |

### OpsEntity

- Kind: structure
- The result of the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The query ID. |
| `Data` | map<string, [OpsEntityItem](shapes-2.md#opsentityitem)> | no |  | The data returned by the query. |

### OpsEntityItem

- Kind: structure
- The OpsData summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CaptureTime` | string | no | pattern `^(20)[0-9][0-9]-(0[1-9]\|1[012])-([12][0-9]\|3[01]\|0[1-9])(T)(2[0-3]\|[0-1][0-9])(:[0-5][0-9])(:[0-5][0-9])(Z)$` | The time the OpsData was captured. |
| `Content` | list<map<string, string>> | no | length 0..10000 | The details of an OpsData summary. |

### OpsFilter

- Kind: structure
- A filter for viewing OpsData summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..200 | The name of the filter. |
| `Values` | list<string> | yes | length 1..40 | The filter value. |
| `Type` | [OpsFilterOperatorType](shapes-2.md#opsfilteroperatortype) | no |  | The type of filter. |

### OpsFilterOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |
| `NotEqual` |  |
| `BeginWith` |  |
| `LessThan` |  |
| `GreaterThan` |  |
| `Exists` |  |

### OpsItemAccessDeniedException

- Kind: structure (error, client)
- You don't have permission to view OpsItems in the specified account. Verify that your account is configured either as a Systems Manager delegated administrator or that you are logged into the Organizations management account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OpsItemAlreadyExistsException

- Kind: structure (error, client)
- The OpsItem already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `OpsItemId` | string | no |  |  |

### OpsItemConflictException

- Kind: structure (error, client)
- The specified OpsItem is in the process of being deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OpsItemDataType

- Kind: enum

| Value | Description |
|---|---|
| `SearchableString` |  |
| `String` |  |

### OpsItemDataValue

- Kind: structure
- An object that defines the value of the key and its type in the OperationalData map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `^[\s\S]*\S[\s\S]*$` | The value of the OperationalData key. |
| `Type` | [OpsItemDataType](shapes-2.md#opsitemdatatype) | no |  | The type of key-value pair. Valid types include `SearchableString` and `String`. |

### OpsItemEventFilter

- Kind: structure
- Describes a filter for a specific list of OpsItem events. You can filter event information by using tags. You specify tags by using a key-value pair mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [OpsItemEventFilterKey](shapes-2.md#opsitemeventfilterkey) | yes |  | The name of the filter key. Currently, the only supported value is `OpsItemId`. |
| `Values` | list<string> | yes |  | The values for the filter, consisting of one or more OpsItem IDs. |
| `Operator` | [OpsItemEventFilterOperator](shapes-2.md#opsitemeventfilteroperator) | yes |  | The operator used by the filter call. Currently, the only supported value is `Equal`. |

### OpsItemEventFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `OpsItemId` |  |

### OpsItemEventFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |

### OpsItemEventSummary

- Kind: structure
- Summary information about an OpsItem event or that associated an OpsItem with a related item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | no |  | The ID of the OpsItem. |
| `EventId` | string | no |  | The ID of the OpsItem event. |
| `Source` | string | no |  | The source of the OpsItem event. |
| `DetailType` | string | no |  | The type of information provided as a detail. |
| `Detail` | string | no |  | Specific information about the OpsItem event. |
| `CreatedBy` | [OpsItemIdentity](shapes-2.md#opsitemidentity) | no |  | Information about the user or resource that created the OpsItem event. |
| `CreatedTime` | timestamp | no |  | The date and time the OpsItem event was created. |

### OpsItemFilter

- Kind: structure
- Describes an OpsItem filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [OpsItemFilterKey](shapes-2.md#opsitemfilterkey) | yes |  | The name of the filter. |
| `Values` | list<string> | yes |  | The filter value. |
| `Operator` | [OpsItemFilterOperator](shapes-2.md#opsitemfilteroperator) | yes |  | The operator used by the filter call. |

### OpsItemFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `Status` |  |
| `CreatedBy` |  |
| `Source` |  |
| `Priority` |  |
| `Title` |  |
| `OpsItemId` |  |
| `CreatedTime` |  |
| `LastModifiedTime` |  |
| `ActualStartTime` |  |
| `ActualEndTime` |  |
| `PlannedStartTime` |  |
| `PlannedEndTime` |  |
| `OperationalData` |  |
| `OperationalDataKey` |  |
| `OperationalDataValue` |  |
| `ResourceId` |  |
| `AutomationId` |  |
| `Category` |  |
| `Severity` |  |
| `OpsItemType` |  |
| `AccessRequestByRequesterArn` |  |
| `AccessRequestByRequesterId` |  |
| `AccessRequestByApproverArn` |  |
| `AccessRequestByApproverId` |  |
| `AccessRequestBySourceAccountId` |  |
| `AccessRequestBySourceOpsItemId` |  |
| `AccessRequestBySourceRegion` |  |
| `AccessRequestByIsReplica` |  |
| `AccessRequestByTargetResourceId` |  |
| `ChangeRequestByRequesterArn` |  |
| `ChangeRequestByRequesterName` |  |
| `ChangeRequestByApproverArn` |  |
| `ChangeRequestByApproverName` |  |
| `ChangeRequestByTemplate` |  |
| `ChangeRequestByTargetsResourceGroup` |  |
| `InsightByType` |  |
| `AccountId` |  |

### OpsItemFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |
| `Contains` |  |
| `GreaterThan` |  |
| `LessThan` |  |

### OpsItemIdentity

- Kind: structure
- Information about the user or resource that created an OpsItem event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the IAM entity that created the OpsItem event. |

### OpsItemInvalidParameterException

- Kind: structure (error, client)
- A specified parameter argument isn't valid. Verify the available arguments and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterNames` | list<string> | no |  |  |
| `Message` | string | no |  |  |

### OpsItemLimitExceededException

- Kind: structure (error, client)
- The request caused OpsItems to exceed one or more quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceTypes` | list<string> | no |  |  |
| `Limit` | integer | no | model default `0` |  |
| `LimitType` | string | no |  |  |
| `Message` | string | no |  |  |

### OpsItemNotFoundException

- Kind: structure (error, client)
- The specified OpsItem ID doesn't exist. Verify the ID and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OpsItemNotification

- Kind: structure
- A notification about the OpsItem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of an Amazon Simple Notification Service (Amazon SNS) topic where notifications are sent when this OpsItem is edited or changed. |

### OpsItemRelatedItemAlreadyExistsException

- Kind: structure (error, client)
- The Amazon Resource Name (ARN) is already associated with the OpsItem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceUri` | string | no |  |  |
| `OpsItemId` | string | no | pattern `^(oi)-[0-9a-f]{12}$` |  |

### OpsItemRelatedItemAssociationNotFoundException

- Kind: structure (error, client)
- The association wasn't found using the parameters you specified in the call. Verify the information and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OpsItemRelatedItemSummary

- Kind: structure
- Summary information about related-item resources for an OpsItem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | no | pattern `^(oi)-[0-9a-f]{12}$` | The OpsItem ID. |
| `AssociationId` | string | no |  | The association ID. |
| `ResourceType` | string | no |  | The resource type. |
| `AssociationType` | string | no |  | The association type. |
| `ResourceUri` | string | no |  | The Amazon Resource Name (ARN) of the related-item resource. |
| `CreatedBy` | [OpsItemIdentity](shapes-2.md#opsitemidentity) | no |  |  |
| `CreatedTime` | timestamp | no |  | The time the related-item association was created. |
| `LastModifiedBy` | [OpsItemIdentity](shapes-2.md#opsitemidentity) | no |  |  |
| `LastModifiedTime` | timestamp | no |  | The time the related-item association was last updated. |

### OpsItemRelatedItemsFilter

- Kind: structure
- Describes a filter for a specific list of related-item resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [OpsItemRelatedItemsFilterKey](shapes-2.md#opsitemrelateditemsfilterkey) | yes |  | The name of the filter key. Supported values include `ResourceUri`, `ResourceType`, or `AssociationId`. |
| `Values` | list<string> | yes |  | The values for the filter. |
| `Operator` | [OpsItemRelatedItemsFilterOperator](shapes-2.md#opsitemrelateditemsfilteroperator) | yes |  | The operator used by the filter call. The only supported operator is `EQUAL`. |

### OpsItemRelatedItemsFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `ResourceType` |  |
| `AssociationId` |  |
| `ResourceUri` |  |

### OpsItemRelatedItemsFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |

### OpsItemStatus

- Kind: enum

| Value | Description |
|---|---|
| `Open` |  |
| `InProgress` |  |
| `Resolved` |  |
| `Pending` |  |
| `TimedOut` |  |
| `Cancelling` |  |
| `Cancelled` |  |
| `Failed` |  |
| `CompletedWithSuccess` |  |
| `CompletedWithFailure` |  |
| `Scheduled` |  |
| `RunbookInProgress` |  |
| `PendingChangeCalendarOverride` |  |
| `ChangeCalendarOverrideApproved` |  |
| `ChangeCalendarOverrideRejected` |  |
| `PendingApproval` |  |
| `Approved` |  |
| `Revoked` |  |
| `Rejected` |  |
| `Closed` |  |

### OpsItemSummary

- Kind: structure
- A count of OpsItems.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the IAM entity that created the OpsItem. |
| `CreatedTime` | timestamp | no |  | The date and time the OpsItem was created. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the IAM entity that created the OpsItem. |
| `LastModifiedTime` | timestamp | no |  | The date and time the OpsItem was last updated. |
| `Priority` | integer | no | range 1..5 | The importance of this OpsItem in relation to other OpsItems in the system. |
| `Source` | string | no | length 1..128; pattern `^(?!\s*$).+$` | The impacted Amazon Web Services resource. |
| `Status` | [OpsItemStatus](shapes-2.md#opsitemstatus) | no |  | The OpsItem status. |
| `OpsItemId` | string | no | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem. |
| `Title` | string | no | length 1..1024; pattern `^(?!\s*$).+$` | A short heading that describes the nature of the OpsItem and the impacted resource. |
| `OperationalData` | map<string, [OpsItemDataValue](shapes-2.md#opsitemdatavalue)> | no |  | Operational data is custom data that provides useful reference details about the OpsItem. |
| `Category` | string | no | length 1..64; pattern `^(?!\s*$).+$` | A list of OpsItems by category. |
| `Severity` | string | no | length 1..64; pattern `^(?!\s*$).+$` | A list of OpsItems by severity. |
| `OpsItemType` | string | no |  | The type of OpsItem. Systems Manager supports the following types of OpsItems:<br>- `/aws/issue`<br>This type of OpsItem is used for default OpsItems created by OpsCenter.<br>- `/aws/changerequest`<br>This type of OpsItem is used by Change Manager for reviewing and approving or rejecting change requests.<br>- `/aws/insight`<br>This type of OpsItem is used by OpsCenter for aggregating and reporting on duplicate OpsItems. |
| `ActualStartTime` | timestamp | no |  | The time a runbook workflow started. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `ActualEndTime` | timestamp | no |  | The time a runbook workflow ended. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `PlannedStartTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to start. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `PlannedEndTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to end. Currently supported only for the OpsItem type `/aws/changerequest`. |

### OpsMetadata

- Kind: structure
- Operational metadata for an application in Application Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no | length 1..1024; pattern `^(?!\s*$).+$` | The ID of the Application Manager application. |
| `OpsMetadataArn` | string | no | length 1..1011; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:opsmetadata\/([a-zA-Z0-9-_\.\/]*)$` | The Amazon Resource Name (ARN) of the OpsMetadata Object or blob. |
| `LastModifiedDate` | timestamp | no |  | The date the OpsMetadata object was last updated. |
| `LastModifiedUser` | string | no |  | The user name who last updated the OpsMetadata object. |
| `CreationDate` | timestamp | no |  | The date the OpsMetadata objects was created. |

### OpsMetadataAlreadyExistsException

- Kind: structure (error, client)
- An OpsMetadata object already exists for the selected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpsMetadataFilter

- Kind: structure
- A filter to limit the number of OpsMetadata objects displayed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^(?!\s*$).+$` | A filter key. |
| `Values` | list<string> | yes | length 1..10 | A filter value. |

### OpsMetadataInvalidArgumentException

- Kind: structure (error, client)
- One of the arguments passed is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpsMetadataKeyLimitExceededException

- Kind: structure (error, client)
- The OpsMetadata object exceeds the maximum number of OpsMetadata keys that you can assign to an application in Application Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpsMetadataLimitExceededException

- Kind: structure (error, client)
- Your account reached the maximum number of OpsMetadata objects allowed by Application Manager. The maximum is 200 OpsMetadata objects. Delete one or more OpsMetadata object and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the model description of the data type `LoggingInfo` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".
- Mentions deprecation: members of the data type `MaintenanceWindowAutomationParameters`: the model description of `Parameters` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." and "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `MaintenanceWindowLambdaParameters` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." and "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `MaintenanceWindowRunCommandParameters` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." and "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `MaintenanceWindowRunCommandParameters`: the model description of `DocumentHash` says "The SHA-256 or SHA-1 hash created by the system when the document was created. SHA-1 hashes have been deprecated."; the model description of `DocumentHashType` says "SHA-256 or SHA-1. SHA-1 hashes have been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `MaintenanceWindowStepFunctionsParameters` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." and "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
