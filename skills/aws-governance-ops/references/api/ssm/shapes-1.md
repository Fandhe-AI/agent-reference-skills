---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) data types (ssm) (part 1/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json#L3473-L3483 (shape `AttachmentHashType`, lines 3473-3483 of the model file, verbatim):

```json
    "com.amazonaws.ssm#AttachmentHashType": {
      "type": "enum",
      "members": {
        "SHA256": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Sha256"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- The requester doesn't have permissions to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AccessRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `Approved` |  |
| `Rejected` |  |
| `Revoked` |  |
| `Expired` |  |
| `Pending` |  |

### AccessType

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `JustInTime` |  |

### AccountSharingInfo

- Kind: structure
- Information includes the Amazon Web Services account ID where the current document is shared and the version shared with that account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^(?i)all\|[0-9]{12}$` | The Amazon Web Services account ID where the current document is shared. |
| `SharedDocumentVersion` | string | no | length 0..8; pattern `^([$]LATEST\|[$]DEFAULT\|[$]ALL)$` | The version of the current document shared with the account. |

### Alarm

- Kind: structure
- A CloudWatch alarm you apply to an automation or command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^(?!\s*$).+$` | The name of your CloudWatch alarm. |

### AlarmConfiguration

- Kind: structure
- The details for the CloudWatch alarm you want to apply to an automation or command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IgnorePollAlarmFailure` | boolean | no | model default `false` | When this value is true, your automation or command continues to run in cases where we can’t retrieve alarm status information from CloudWatch. In cases where we successfully retrieve an alarm status of OK or INSUFFICIENT_DATA, the automation or command continues to run, regardless of this value. Default is false. |
| `Alarms` | list<[Alarm](shapes-1.md#alarm)> | yes | length 1..1 | The name of the CloudWatch alarm specified in the configuration. |

### AlarmStateInformation

- Kind: structure
- The details about the state of your CloudWatch alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^(?!\s*$).+$` | The name of your CloudWatch alarm. |
| `State` | [ExternalAlarmState](shapes-1.md#externalalarmstate) | yes |  | The state of your CloudWatch alarm. |

### AlreadyExistsException

- Kind: structure (error, client)
- Error returned if an attempt is made to register a patch group with a patch baseline that is already registered with a different patch baseline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AssociatedInstances

- Kind: structure (error, client)
- You must disassociate a document from all managed nodes before you can delete it.

(no members)

### AssociationAlreadyExists

- Kind: structure (error, client)
- The specified association already exists.

(no members)

### AssociationComplianceSeverity

- Kind: enum

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `UNSPECIFIED` |  |

### AssociationDoesNotExist

- Kind: structure (error, client)
- The specified association doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AssociationExecution

- Kind: structure
- Includes information about the specified association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | The association version. |
| `ExecutionId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The execution ID for the association. |
| `Status` | string | no |  | The status of the association execution. |
| `DetailedStatus` | string | no |  | Detailed status information about the execution. |
| `CreatedTime` | timestamp | no |  | The time the execution started. |
| `LastExecutionDate` | timestamp | no |  | The date of the last execution. |
| `ResourceCountByStatus` | string | no |  | An aggregate status of the resources in the execution based on the status type. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarms that were invoked by the association. |

### AssociationExecutionDoesNotExist

- Kind: structure (error, client)
- The specified execution ID doesn't exist. Verify the ID number and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AssociationExecutionFilter

- Kind: structure
- Filters used in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [AssociationExecutionFilterKey](shapes-1.md#associationexecutionfilterkey) | yes |  | The key value used in the request. |
| `Value` | string | yes | length 1.. | The value specified for the key. |
| `Type` | [AssociationFilterOperatorType](shapes-1.md#associationfilteroperatortype) | yes |  | The filter type specified in the request. |

### AssociationExecutionFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `ExecutionId` |  |
| `Status` |  |
| `CreatedTime` |  |

### AssociationExecutionTargetsFilter

- Kind: structure
- Filters for the association execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [AssociationExecutionTargetsFilterKey](shapes-1.md#associationexecutiontargetsfilterkey) | yes |  | The key value used in the request. |
| `Value` | string | yes | length 1.. | The value specified for the key. |

### AssociationExecutionTargetsFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `Status` |  |
| `ResourceId` |  |
| `ResourceType` |  |

### AssociationFilter

- Kind: structure
- Describes a filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [AssociationFilterKey](shapes-1.md#associationfilterkey) | yes |  | The name of the filter.<br>Note:<br>`InstanceId` has been deprecated. |
| `value` | string | yes | length 1.. | The filter value. |

### AssociationFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `InstanceId` |  |
| `Name` |  |
| `AssociationId` |  |
| `AssociationStatusName` |  |
| `LastExecutedBefore` |  |
| `LastExecutedAfter` |  |
| `AssociationName` |  |
| `ResourceGroupName` |  |
| `CloudConnectorId` |  |

### AssociationFilterOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `EQUAL` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |

### AssociationLimitExceeded

- Kind: structure (error, client)
- You can have at most 2,000 active associations.

(no members)

### AssociationOverview

- Kind: structure
- Information about the association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The status of the association. Status can be: Pending, Success, or Failed. |
| `DetailedStatus` | string | no |  | A detailed status of the association. |
| `AssociationStatusAggregatedCount` | map<string, integer> | no |  | Returns the number of targets for the association status. For example, if you created an association with two managed nodes, and one of them was successful, this would return the count of managed nodes by status. |

### AssociationStatus

- Kind: structure
- Describes an association status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | yes |  | The date when the status changed. |
| `Name` | [AssociationStatusName](shapes-1.md#associationstatusname) | yes |  | The status. |
| `Message` | string | yes | length 1..1024 | The reason for the status. |
| `AdditionalInfo` | string | no | length 0..1024 | A user-defined string. |

### AssociationStatusName

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Success` |  |
| `Failed` |  |

### AssociationSyncCompliance

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### AssociationVersionLimitExceeded

- Kind: structure (error, client)
- You have reached the maximum number versions allowed for an association. Each association has a limit of 1,000 versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AttachmentContent

- Kind: structure
- A structure that includes attributes that describe a document attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of an attachment. |
| `Size` | long | no | model default `0` | The size of an attachment in bytes. |
| `Hash` | string | no | length 0..256 | The cryptographic hash value of the document content. |
| `HashType` | [AttachmentHashType](shapes-1.md#attachmenthashtype) | no |  | The hash algorithm used to calculate the hash value. |
| `Url` | string | no |  | The URL location of the attachment content. |

### AttachmentHashType

- Kind: enum

| Value | Description |
|---|---|
| `Sha256` |  |

### AttachmentInformation

- Kind: structure
- An attribute of an attachment, such as the attachment name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the attachment. |

### AttachmentsSource

- Kind: structure
- Identifying information about a document attachment, including the file name and a key-value pair that identifies the location of an attachment to a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [AttachmentsSourceKey](shapes-1.md#attachmentssourcekey) | no |  | The key of a key-value pair that identifies the location of an attachment to a document. |
| `Values` | list<string> | no | length 1..1 | The value of a key-value pair that identifies the location of an attachment to a document. The format for Value depends on the type of key you specify.<br>- For the key SourceUrl, the value is an S3 bucket location. For example:<br>`"Values": [ "s3://amzn-s3-demo-bucket/my-prefix" ]`<br>- For the key S3FileUrl, the value is a file in an S3 bucket. For example:<br>`"Values": [ "s3://amzn-s3-demo-bucket/my-prefix/my-file.py" ]`<br>- For the key AttachmentReference, the value is constructed from the name of another SSM document in your account, a version number of that document, and a file attached to that document version that you want to reuse. For example:<br>`"Values": [ "MyOtherDocument/3/my-other-file.py" ]`<br>However, if the SSM document is shared with you from another account, the full SSM document ARN must be specified instead of the document name only. For example:<br>`"Values": [ "arn:aws:ssm:us-east-2:111122223333:document/OtherAccountDocument/3/their-file.py" ]` |
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document attachment file. |

### AttachmentsSourceKey

- Kind: enum

| Value | Description |
|---|---|
| `SourceUrl` |  |
| `S3FileUrl` |  |
| `AttachmentReference` |  |

### AutomationDefinitionNotApprovedException

- Kind: structure (error, client)
- Indicates that the Change Manager change template used in the change request was rejected or is still in a pending state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomationDefinitionNotFoundException

- Kind: structure (error, client)
- An Automation runbook with the specified name couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomationDefinitionVersionNotFoundException

- Kind: structure (error, client)
- An Automation runbook with the specified name and version couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomationExecutionFilter

- Kind: structure
- A filter used to match specific automation executions. This is used to limit the scope of Automation execution information returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [AutomationExecutionFilterKey](shapes-1.md#automationexecutionfilterkey) | yes |  | One or more keys to limit the results. |
| `Values` | list<string> | yes | length 1..10 | The values used to limit the execution information associated with the filter's key. |

### AutomationExecutionFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `DocumentNamePrefix` |  |
| `ExecutionStatus` |  |
| `ExecutionId` |  |
| `ParentExecutionId` |  |
| `CurrentAction` |  |
| `StartTimeBefore` |  |
| `StartTimeAfter` |  |
| `AutomationType` |  |
| `TagKey` |  |
| `TargetResourceGroup` |  |
| `AutomationSubtype` |  |
| `OpsItemId` |  |

### AutomationExecutionLimitExceededException

- Kind: structure (error, client)
- The number of simultaneously running Automation executions exceeded the allowable limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomationExecutionNotFoundException

- Kind: structure (error, client)
- There is no automation execution information for the requested automation execution ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomationExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Waiting` |  |
| `Success` |  |
| `TimedOut` |  |
| `Cancelling` |  |
| `Cancelled` |  |
| `Failed` |  |
| `PendingApproval` |  |
| `Approved` |  |
| `Rejected` |  |
| `Scheduled` |  |
| `RunbookInProgress` |  |
| `PendingChangeCalendarOverride` |  |
| `ChangeCalendarOverrideApproved` |  |
| `ChangeCalendarOverrideRejected` |  |
| `CompletedWithSuccess` |  |
| `CompletedWithFailure` |  |
| `Exited` |  |

### AutomationStepNotFoundException

- Kind: structure (error, client)
- The specified step name and execution ID don't exist. Verify the information and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomationSubtype

- Kind: enum

| Value | Description |
|---|---|
| `ChangeRequest` |  |
| `AccessRequest` |  |

### AutomationType

- Kind: enum

| Value | Description |
|---|---|
| `CrossAccount` |  |
| `Local` |  |

### AzureConfiguration

- Kind: structure
- The access details and targets for connecting to a Microsoft Azure tenant, including the application registration used for authentication and the subscriptions to target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | yes | length 1..256; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the Azure tenant. |
| `TenantDisplayName` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The display name of the Azure tenant. |
| `ApplicationId` | string | yes | length 1..256; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the Azure application registration used for authentication. |
| `ApplicationDisplayName` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The display name of the Azure application registration. |
| `Targets` | [ConfigurationTargets](shapes-1.md#configurationtargets) | no |  | The target Azure subscriptions for the cloud connector. |

### AzureSubscription

- Kind: structure
- Information about an Azure subscription targeted by the cloud connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..256; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the Azure subscription. |
| `DisplayName` | string | no | length 0..128; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The display name of the Azure subscription. |

### CalendarState

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `CLOSED` |  |

### CloudConnectorConfiguration

- Kind: union
- The configuration that provides access details and targets for connecting to a third-party cloud environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AzureConfiguration` | [AzureConfiguration](shapes-1.md#azureconfiguration) | no |  | The access details and targets for connecting to a Microsoft Azure environment. |
| `GcpConfiguration` | [GcpConfiguration](shapes-1.md#gcpconfiguration) | no |  | The access details and targets for connecting to a Google Cloud Platform (GCP) environment. |

### CloudConnectorFilter

- Kind: structure
- A filter for listing cloud connectors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterKey` | [CloudConnectorFilterKey](shapes-1.md#cloudconnectorfilterkey) | no |  | The name of the filter key. |
| `FilterValues` | list<string> | no | length 1..1 | The filter values. Valid values for each filter key are as follows:<br>SubscriptionId<br>The Azure subscription ID to filter by. To return only tenant-level connectors, specify `NONE`.<br>TenantId<br>The Azure tenant ID to filter by. Filters the results to connectors that target the specified tenant.<br>ProjectId<br>The Google Cloud Platform (GCP) project ID to filter by. Filters the results to connectors that target the specified project.<br>OrganizationId<br>The GCP organization ID to filter by. Filters the results to connectors that target the entire specified organization.<br>You can't combine Azure filter keys (`SubscriptionId` and `TenantId`) with GCP filter keys (`ProjectId` and `OrganizationId`) in the same request. |

### CloudConnectorFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `SubscriptionId` |  |
| `TenantId` |  |
| `ProjectId` |  |
| `OrganizationId` |  |

### CloudProvider

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `Azure` |  |
| `GCP` |  |

### CloudWatchOutputConfig

- Kind: structure
- Configuration options for sending command output to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogGroupName` | string | no | length 1..512 | The name of the CloudWatch Logs log group where you want to send command output. If you don't specify a group name, Amazon Web Services Systems Manager automatically creates a log group for you. The log group uses the following naming format:<br>`aws/ssm/SystemsManagerDocumentName` |
| `CloudWatchOutputEnabled` | boolean | no | model default `false` | Enables Systems Manager to send command output to CloudWatch Logs. |

### CommandFilter

- Kind: structure
- Describes a command filter.<br>Note:<br>A managed node ID can't be specified when a command status is `Pending` because the command hasn't run on the node yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [CommandFilterKey](shapes-1.md#commandfilterkey) | yes |  | The name of the filter.<br>Note:<br>The `ExecutionStage` filter can't be used with the `ListCommandInvocations` operation, only with `ListCommands`. |
| `value` | string | yes | length 1..128 | The filter value. Valid values for each filter key are as follows:<br>- InvokedAfter: Specify a timestamp to limit your results. For example, specify `2024-07-07T00:00:00Z` to see a list of command executions occurring July 7, 2021, and later.<br>- InvokedBefore: Specify a timestamp to limit your results. For example, specify `2024-07-07T00:00:00Z` to see a list of command executions from before July 7, 2021.<br>- Status: Specify a valid command status to see a list of all command executions with that status. The status choices depend on the API you call.<br>The status values you can specify for `ListCommands` are:<br>- `Pending`<br>- `InProgress`<br>- `Success`<br>- `Cancelled`<br>- `Failed`<br>- `TimedOut` (this includes both Delivery and Execution time outs)<br>- `AccessDenied`<br>- `DeliveryTimedOut`<br>- `ExecutionTimedOut`<br>- `Incomplete`<br>- `NoInstancesInTag`<br>- `LimitExceeded`<br>The status values you can specify for `ListCommandInvocations` are:<br>- `Pending`<br>- `InProgress`<br>- `Delayed`<br>- `Success`<br>- `Cancelled`<br>- `Failed`<br>- `TimedOut` (this includes both Delivery and Execution time outs)<br>- `AccessDenied`<br>- `DeliveryTimedOut`<br>- `ExecutionTimedOut`<br>- `Undeliverable`<br>- `InvalidPlatform`<br>- `Terminated`<br>- DocumentName: Specify name of the Amazon Web Services Systems Manager document (SSM document) for which you want to see command execution results. For example, specify `AWS-RunPatchBaseline` to see command executions that used this SSM document to perform security patching operations on managed nodes.<br>- ExecutionStage: Specify one of the following values (`ListCommands` operations only):<br>- `Executing`: Returns a list of command executions that are currently still running.<br>- `Complete`: Returns a list of command executions that have already completed. |

### CommandFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `InvokedAfter` |  |
| `InvokedBefore` |  |
| `Status` |  |
| `ExecutionStage` |  |
| `DocumentName` |  |

### CommandInvocationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Delayed` |  |
| `Success` |  |
| `Cancelled` |  |
| `TimedOut` |  |
| `Failed` |  |
| `Cancelling` |  |

### CommandPlugin

- Kind: structure
- Describes plugin details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 4.. | The name of the plugin. Must be one of the following: `aws:updateAgent`, `aws:domainjoin`, `aws:applications`, `aws:runPowerShellScript`, `aws:psmodule`, `aws:cloudWatch`, `aws:runShellScript`, or `aws:updateSSMAgent`. |
| `Status` | [CommandPluginStatus](shapes-1.md#commandpluginstatus) | no |  | The status of this plugin. You can run a document with multiple plugins. |
| `StatusDetails` | string | no | length 0..100 | A detailed status of the plugin execution. `StatusDetails` includes more information than Status because it includes states resulting from error and concurrency control parameters. StatusDetails can show different results than Status. For more information about these statuses, see [Understanding command statuses](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitor-commands.html) in the Amazon Web Services Systems Manager User Guide. StatusDetails can be one of the following values:<br>- Pending: The command hasn't been sent to the managed node.<br>- In Progress: The command has been sent to the managed node but hasn't reached a terminal state.<br>- Success: The execution of the command or plugin was successfully completed. This is a terminal state.<br>- Delivery Timed Out: The command wasn't delivered to the managed node before the delivery timeout expired. Delivery timeouts don't count against the parent command's `MaxErrors` limit, but they do contribute to whether the parent command status is Success or Incomplete. This is a terminal state.<br>- Execution Timed Out: Command execution started on the managed node, but the execution wasn't complete before the execution timeout expired. Execution timeouts count against the `MaxErrors` limit of the parent command. This is a terminal state.<br>- Failed: The command wasn't successful on the managed node. For a plugin, this indicates that the result code wasn't zero. For a command invocation, this indicates that the result code for one or more plugins wasn't zero. Invocation failures count against the MaxErrors limit of the parent command. This is a terminal state.<br>- Cancelled: The command was terminated before it was completed. This is a terminal state.<br>- Undeliverable: The command can't be delivered to the managed node. The managed node might not exist, or it might not be responding. Undeliverable invocations don't count against the parent command's MaxErrors limit, and they don't contribute to whether the parent command status is Success or Incomplete. This is a terminal state.<br>- Terminated: The parent command exceeded its MaxErrors limit and subsequent command invocations were canceled by the system. This is a terminal state. |
| `ResponseCode` | integer | no | model default `0` | A numeric response code generated after running the plugin. |
| `ResponseStartDateTime` | timestamp | no |  | The time the plugin started running. |
| `ResponseFinishDateTime` | timestamp | no |  | The time the plugin stopped running. Could stop prematurely if, for example, a cancel command was sent. |
| `Output` | string | no | length 0..2500 | Output of the plugin execution. |
| `StandardOutputUrl` | string | no |  | The URL for the complete text written by the plugin to stdout in Amazon S3. If the S3 bucket for the command wasn't specified, then this string is empty. |
| `StandardErrorUrl` | string | no |  | The URL for the complete text written by the plugin to stderr. If execution isn't yet complete, then this string is empty. |
| `OutputS3Region` | string | no | length 3..20 | (Deprecated) You can no longer specify this parameter. The system ignores it. Instead, Amazon Web Services Systems Manager automatically determines the S3 bucket region. |
| `OutputS3BucketName` | string | no | length 3..63 | The S3 bucket where the responses to the command executions should be stored. This was requested when issuing the command. For example, in the following response:<br>`amzn-s3-demo-bucket/my-prefix/i-02573cafcfEXAMPLE/awsrunShellScript`<br>`amzn-s3-demo-bucket` is the name of the S3 bucket;<br>`my-prefix` is the name of the S3 prefix;<br>`i-02573cafcfEXAMPLE` is the managed node ID;<br>`awsrunShellScript` is the name of the plugin. |
| `OutputS3KeyPrefix` | string | no | length 0..500 | The S3 directory path inside the bucket where the responses to the command executions should be stored. This was requested when issuing the command. For example, in the following response:<br>`amzn-s3-demo-bucket/my-prefix/i-02573cafcfEXAMPLE/awsrunShellScript`<br>`amzn-s3-demo-bucket` is the name of the S3 bucket;<br>`my-prefix` is the name of the S3 prefix;<br>`i-02573cafcfEXAMPLE` is the managed node ID;<br>`awsrunShellScript` is the name of the plugin. |

### CommandPluginStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Success` |  |
| `TimedOut` |  |
| `Cancelled` |  |
| `Failed` |  |

### CommandStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Success` |  |
| `Cancelled` |  |
| `Failed` |  |
| `TimedOut` |  |
| `Cancelling` |  |

### ComplianceExecutionSummary

- Kind: structure
- A summary of the call execution that includes an execution ID, the type of execution (for example, `Command`), and the date/time of the execution using a datetime object that is saved in the following format: `yyyy-MM-dd'T'HH:mm:ss'Z'`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionTime` | timestamp | yes |  | The time the execution ran as a datetime object that is saved in the following format: `yyyy-MM-dd'T'HH:mm:ss'Z'`<br>Important:<br>For State Manager associations, this timestamp represents when the compliance status was captured and reported by the Systems Manager service, not when the underlying association was actually executed on the managed node. To track actual association execution times, use the DescribeAssociationExecutionTargets command or check the association execution history in the Systems Manager console. |
| `ExecutionId` | string | no | length 0..100 | An ID created by the system when `PutComplianceItems` was called. For example, `CommandID` is a valid execution ID. You can use this ID in subsequent calls. |
| `ExecutionType` | string | no | length 0..50 | The type of execution. For example, `Command` is a valid execution type. |

### ComplianceItem

- Kind: structure
- Information about the compliance as defined by the resource type. For example, for a patch resource type, `Items` includes information about the PatchSeverity, Classification, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceType` | string | no | length 1..100; pattern `^([A-Za-z0-9_\-]\w+\|Custom:[a-zA-Z0-9_\-]\w+)$` | The compliance type. For example, Association (for a State Manager association), Patch, or Custom:`string` are all valid compliance types. |
| `ResourceType` | string | no | length 1..50 | The type of resource. `ManagedInstance` is currently the only supported resource type. |
| `ResourceId` | string | no | length 1..100 | An ID for the resource. For a managed node, this is the node ID. |
| `Id` | string | no |  | An ID for the compliance item. For example, if the compliance item is a Windows patch, the ID could be the number of the KB article; for example: KB4010320. |
| `Title` | string | no | length 0..500 | A title for the compliance item. For example, if the compliance item is a Windows patch, the title could be the title of the KB article for the patch; for example: Security Update for Active Directory Federation Services. |
| `Status` | [ComplianceStatus](shapes-1.md#compliancestatus) | no |  | The status of the compliance item. An item is either COMPLIANT, NON_COMPLIANT, or an empty string (for Windows patches that aren't applicable). |
| `Severity` | [ComplianceSeverity](shapes-1.md#complianceseverity) | no |  | The severity of the compliance status. Severity can be one of the following: Critical, High, Medium, Low, Informational, Unspecified. |
| `ExecutionSummary` | [ComplianceExecutionSummary](shapes-1.md#complianceexecutionsummary) | no |  | A summary for the compliance item. The summary includes an execution ID, the execution type (for example, command), and the execution time.<br>Important:<br>For State Manager associations, the `ExecutionTime` value represents when the compliance status was captured and aggregated by the Systems Manager service, not necessarily when the underlying association was executed on the managed node. State Manager updates compliance status for all associations on an instance whenever any association executes, which means multiple associations may show the same execution time even if they were executed at different times. |
| `Details` | map<string, string> | no |  | A "Key": "Value" tag combination for the compliance item. |

### ComplianceItemEntry

- Kind: structure
- Information about a compliance item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The compliance item ID. For example, if the compliance item is a Windows patch, the ID could be the number of the KB article. |
| `Title` | string | no | length 0..500 | The title of the compliance item. For example, if the compliance item is a Windows patch, the title could be the title of the KB article for the patch; for example: Security Update for Active Directory Federation Services. |
| `Severity` | [ComplianceSeverity](shapes-1.md#complianceseverity) | yes |  | The severity of the compliance status. Severity can be one of the following: Critical, High, Medium, Low, Informational, Unspecified. |
| `Status` | [ComplianceStatus](shapes-1.md#compliancestatus) | yes |  | The status of the compliance item. An item is either COMPLIANT or NON_COMPLIANT. |
| `Details` | map<string, string> | no |  | A "Key": "Value" tag combination for the compliance item. |

### ComplianceQueryOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `EQUAL` |  |
| `NOT_EQUAL` |  |
| `BEGIN_WITH` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |

### ComplianceSeverity

- Kind: enum

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `INFORMATIONAL` |  |
| `UNSPECIFIED` |  |

### ComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANT` |  |
| `NON_COMPLIANT` |  |

### ComplianceStringFilter

- Kind: structure
- One or more filters. Use a filter to return a more specific list of results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..200 | The name of the filter. |
| `Values` | list<string> | no | length 1..20 | The value for which to search. |
| `Type` | [ComplianceQueryOperatorType](shapes-1.md#compliancequeryoperatortype) | no |  | The type of comparison that should be performed for the value: Equal, NotEqual, BeginWith, LessThan, or GreaterThan. |

### ComplianceTypeCountLimitExceededException

- Kind: structure (error, client)
- You specified too many custom compliance types. You can specify a maximum of 10 different types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ComplianceUploadType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `PARTIAL` |  |

### ConfigurationTargets

- Kind: union
- The target resources in the third-party cloud environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subscriptions` | list<[AzureSubscription](shapes-1.md#azuresubscription)> | no | length 1..75 | A list of Azure subscriptions to target. |

### ConflictException

- Kind: structure (error, client)
- An error occurred because of a conflict with a concurrent request or the current state of the resource. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `connected` |  |
| `notconnected` |  |

### Credentials

- Kind: structure
- The temporary security credentials, which include an access key ID, a secret access key, and a security (or session) token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | yes | pattern `^\w{16,128}$` | The access key ID that identifies the temporary security credentials. |
| `SecretAccessKey` | string | yes | sensitive | The secret access key that can be used to sign requests. |
| `SessionToken` | string | yes | sensitive | The token that users must pass to the service API to use the temporary credentials. |
| `ExpirationTime` | timestamp | yes |  | The datetime on which the current credentials expire. |

### CustomSchemaCountLimitExceededException

- Kind: structure (error, client)
- You have exceeded the limit for custom schemas. Delete one or more custom schemas and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DHMCPermissionModel

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_MANAGED` |  |
| `SELF_MANAGED` |  |

### DeletionMode

- Kind: enum

| Value | Description |
|---|---|
| `RemoveSharing` |  |
| `RollbackMigration` |  |

### DescribeActivationsFilter

- Kind: structure
- Filter for the DescribeActivation API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterKey` | [DescribeActivationsFilterKeys](shapes-1.md#describeactivationsfilterkeys) | no |  | The name of the filter. |
| `FilterValues` | list<string> | no |  | The filter values. |

### DescribeActivationsFilterKeys

- Kind: enum

| Value | Description |
|---|---|
| `ActivationIds` |  |
| `DefaultInstanceName` |  |
| `IamRole` |  |

### DocumentAlreadyExists

- Kind: structure (error, client)
- The specified document already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DocumentDefaultVersionDescription

- Kind: structure
- A default version of a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document. |
| `DefaultVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The default version of the document. |
| `DefaultVersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The default version of the artifact associated with the document. |

### DocumentFilter

- Kind: structure
- This data type is deprecated. Instead, use DocumentKeyValuesFilter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [DocumentFilterKey](shapes-1.md#documentfilterkey) | yes |  | The name of the filter. |
| `value` | string | yes | length 1.. | The value of the filter. |

### DocumentFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `Owner` |  |
| `PlatformTypes` |  |
| `DocumentType` |  |

### DocumentFormat

- Kind: enum

| Value | Description |
|---|---|
| `YAML` |  |
| `JSON` |  |
| `TEXT` |  |

### DocumentHashType

- Kind: enum

| Value | Description |
|---|---|
| `Sha256` |  |
| `Sha1` |  |

### DocumentKeyValuesFilter

- Kind: structure
- One or more filters. Use a filter to return a more specific list of documents.<br>For keys, you can specify one or more tags that have been applied to a document.<br>You can also use Amazon Web Services-provided keys, some of which have specific allowed values. These keys and their associated values are as follows:<br>CloudProviders<br>Returns documents whose default version can run against any of the specified cloud providers. The `CloudProviders` key supports the following values:<br>- `AWS` - Documents that run against Amazon Web Services resources.<br>- `Azure` - Documents that run against Microsoft Azure resources.<br>- `GCP` - Documents that run against Google Cloud resources.<br>If you created a document before Systems Manager supported cloud providers, the document runs against `AWS`.<br>DocumentType<br>- `ApplicationConfiguration`<br>- `ApplicationConfigurationSchema`<br>- `Automation`<br>- `ChangeCalendar`<br>- `Command`<br>- `Package`<br>- `Policy`<br>- `Session`<br>Owner<br>Note that only one `Owner` can be specified in a request. For example: `Key=Owner,Values=Self`.<br>- `Amazon`<br>- `Private`<br>- `Public`<br>- `Self`<br>- `ThirdParty`<br>PlatformTypes<br>- `Linux`<br>- `Windows`<br>`Name` is another Amazon Web Services-provided key. If you use `Name` as a key, you can use a name prefix to return a list of documents. For example, in the Amazon Web Services CLI, to return a list of all documents that begin with `Te`, run the following command:<br>`aws ssm list-documents --filters Key=Name,Values=Te`<br>You can also use the `TargetType` Amazon Web Services-provided key. For a list of valid resource type values that can be used with this key, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide.<br>If you specify more than two keys, only documents that are identified by all the tags are returned in the results. If you specify more than two values for a key, documents that are identified by any of the values are returned in the results.<br>To specify a custom key-value pair, use the format `Key=tag:tagName,Values=valueName`.<br>For example, if you created a key called region and are using the Amazon Web Services CLI to call the `list-documents` command:<br>`aws ssm list-documents --filters Key=tag:region,Values=east,west Key=Owner,Values=Self`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The name of the filter key. |
| `Values` | list<string> | no |  | The value for the filter key. |

### DocumentLimitExceeded

- Kind: structure (error, client)
- You can have at most 500 active SSM documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DocumentMetadataEnum

- Kind: enum

| Value | Description |
|---|---|
| `DocumentReviews` |  |

### DocumentParameter

- Kind: structure
- Parameters specified in a Systems Manager document that run on the server when the command is run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the parameter. |
| `Type` | [DocumentParameterType](shapes-1.md#documentparametertype) | no |  | The type of parameter. The type can be either String or StringList. |
| `Description` | string | no |  | A description of what the parameter does, how to use it, the default value, and whether or not the parameter is optional. |
| `DefaultValue` | string | no |  | If specified, the default values for the parameters. Parameters without a default value are required. Parameters with a default value are optional. |

### DocumentParameterType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `StringList` |  |

### DocumentPermissionLimit

- Kind: structure (error, client)
- The document can't be shared with more Amazon Web Services accounts. You can specify a maximum of 20 accounts per API operation to share a private document.<br>By default, you can share a private document with a maximum of 1,000 accounts and publicly share up to five documents.<br>If you need to increase the quota for privately or publicly shared Systems Manager documents, contact Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DocumentPermissionType

- Kind: enum

| Value | Description |
|---|---|
| `Share` |  |

### DocumentRequires

- Kind: structure
- An SSM document required by the current document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the required SSM document. The name can be an Amazon Resource Name (ARN). |
| `Version` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version required by the current document. |
| `RequireType` | string | no | length 0..128; pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The document type of the required SSM document. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | An optional field specifying the version of the artifact associated with the document. For example, 12.6. This value is unique across all versions of a document, and can't be changed. |

### DocumentReviewAction

- Kind: enum

| Value | Description |
|---|---|
| `SendForReview` |  |
| `UpdateReview` |  |
| `Approve` |  |
| `Reject` |  |

### DocumentReviewCommentSource

- Kind: structure
- Information about comments added to a document review request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DocumentReviewCommentType](shapes-1.md#documentreviewcommenttype) | no |  | The type of information added to a review request. Currently, only the value `Comment` is supported. |
| `Content` | string | no | length 1..1024; pattern `^(?!\s*$).+$` | The content of a comment entered by a user who requests a review of a new document version, or who reviews the new version. |

### DocumentReviewCommentType

- Kind: enum

| Value | Description |
|---|---|
| `Comment` |  |

### DocumentReviews

- Kind: structure
- Information about a document approval review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [DocumentReviewAction](shapes-1.md#documentreviewaction) | yes |  | The action to take on a document approval review request. |
| `Comment` | list<[DocumentReviewCommentSource](shapes-1.md#documentreviewcommentsource)> | no | length 0..1 | A comment entered by a user in your organization about the document review request. |

### DocumentStatus

- Kind: enum
- The status of a document.

| Value | Description |
|---|---|
| `Creating` |  |
| `Active` |  |
| `Updating` |  |
| `Deleting` |  |
| `Failed` |  |

### DocumentType

- Kind: enum

| Value | Description |
|---|---|
| `Command` |  |
| `Policy` |  |
| `Automation` |  |
| `Session` |  |
| `Package` |  |
| `ApplicationConfiguration` |  |
| `ApplicationConfigurationSchema` |  |
| `DeploymentStrategy` |  |
| `ChangeCalendar` |  |
| `Automation.ChangeTemplate` |  |
| `ProblemAnalysis` |  |
| `ProblemAnalysisTemplate` |  |
| `CloudFormation` |  |
| `ConformancePackTemplate` |  |
| `QuickSetup` |  |
| `ManualApprovalPolicy` |  |
| `AutoApprovalPolicy` |  |

### DocumentVersionLimitExceeded

- Kind: structure (error, client)
- The document has too many versions. Delete one or more document versions and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DoesNotExistException

- Kind: structure (error, client)
- Error returned when the ID specified for a resource, such as a maintenance window or patch baseline, doesn't exist.<br>For information about resource quotas in Amazon Web Services Systems Manager, see [Systems Manager service quotas](https://docs.aws.amazon.com/general/latest/gr/ssm.html#limits_ssm) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateDocumentContent

- Kind: structure (error, client)
- The content of the association document matches another document. Change the content of the document and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateDocumentVersionName

- Kind: structure (error, client)
- The version name has already been used in this document. Specify a different version name, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateInstanceId

- Kind: structure (error, client)
- You can't specify a managed node ID in more than one association.

(no members)

### ExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `Auto` |  |
| `Interactive` |  |

### ExecutionPreviewStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Success` |  |
| `Failed` |  |

### ExternalAlarmState

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `ALARM` |  |

### FailureDetails

- Kind: structure
- Information about an Automation failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureStage` | string | no |  | The stage of the Automation execution when the failure occurred. The stages include the following: InputValidation, PreVerification, Invocation, PostVerification. |
| `FailureType` | string | no |  | The type of Automation failure. Failure types include the following: Action, Permission, Throttling, Verification, Internal. |
| `Details` | map<string, list<string>> | no | length 1..200 | Detailed information about the Automation step failure. |

### Fault

- Kind: enum

| Value | Description |
|---|---|
| `Client` |  |
| `Server` |  |
| `Unknown` |  |

### FeatureNotAvailableException

- Kind: structure (error, client)
- You attempted to register a `LAMBDA` or `STEP_FUNCTIONS` task in a region where the corresponding service isn't available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### GcpConfiguration

- Kind: structure
- The access details and targets for connecting to a Google Cloud Platform (GCP) environment, including the workload identity pool provider and service account used for authentication and the projects to target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationId` | string | no | length 1..19; pattern `^[1-9][0-9]{0,18}$` | The ID of the GCP organization. |
| `WorkloadIdentityPoolProvider` | string | yes | length 1..256; pattern `^projects/[1-9][0-9]{0,18}/locations/global/workloadIdentityPools\/[a-z0-9-]{4,32}/providers/[a-z0-9-]{4,32}$` | The full resource name of the GCP workload identity pool provider used for authentication. |
| `ServiceAccountEmail` | string | yes | length 1..256; pattern `^[a-z][a-z0-9\-]*[a-z0-9]@[a-z][a-z0-9\-]*[a-z0-9]\.iam\.gserviceaccount\.com$` | The email address of the GCP service account used for authentication. |
| `Targets` | [GcpConfigurationTargets](shapes-1.md#gcpconfigurationtargets) | no |  | The target GCP projects for the cloud connector. |

### GcpConfigurationTargets

- Kind: union
- The target resources in the GCP environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Projects` | list<[GcpProject](shapes-1.md#gcpproject)> | no | length 1..75 | A list of GCP projects to target. |

### GcpProject

- Kind: structure
- Information about a GCP project targeted by the cloud connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectId` | string | yes | length 6..30; pattern `^[a-z][a-z0-9-]{4,28}[a-z0-9]$` | The ID of the GCP project. |
| `ProjectDisplayName` | string | no | length 0..128; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The display name of the GCP project. |

### GetResourcePoliciesResponseEntry

- Kind: structure
- A resource policy helps you to define the IAM entity (for example, an Amazon Web Services account) that can manage your Systems Manager resources. Currently, `OpsItemGroup` is the only resource that supports Systems Manager resource policies. The resource policy for `OpsItemGroup` enables Amazon Web Services accounts to view and interact with OpsCenter operational work items (OpsItems).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | no |  | A policy ID. |
| `PolicyHash` | string | no |  | ID of the current policy version. The hash helps to prevent a situation where multiple users attempt to overwrite a policy. You must provide this hash when updating or deleting a policy. |
| `Policy` | string | no | pattern `^(?!\s*$).+$` | A resource policy helps you to define the IAM entity (for example, an Amazon Web Services account) that can manage your Systems Manager resources. Currently, `OpsItemGroup` is the only resource that supports Systems Manager resource policies. The resource policy for `OpsItemGroup` enables Amazon Web Services accounts to view and interact with OpsCenter operational work items (OpsItems). |

### HierarchyLevelLimitExceededException

- Kind: structure (error, client)
- A hierarchy can have a maximum of 15 levels. For more information, see [Requirements and constraints for parameter names](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-parameter-name-constraints.html) in the Amazon Web Services Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A hierarchy can have a maximum of 15 levels. For more information, see [About requirements and constraints for parameter names](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-su-create.html#sysman-parameter-name-constraints) in the Amazon Web Services Systems Manager User Guide. |

### HierarchyTypeMismatchException

- Kind: structure (error, client)
- Parameter Store doesn't support changing a parameter type in a hierarchy. For example, you can't change a parameter from a `String` type to a `SecureString` type. You must create a new, unique parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Parameter Store doesn't support changing a parameter type in a hierarchy. For example, you can't change a parameter from a `String` type to a `SecureString` type. You must create a new, unique parameter. |

### IdempotentParameterMismatch

- Kind: structure (error, client)
- Error returned when an idempotent operation is retried and the parameters don't match the original call to the API with the same idempotency token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ImpactType

- Kind: enum

| Value | Description |
|---|---|
| `Mutating` |  |
| `NonMutating` |  |
| `Undetermined` |  |

### IncompatiblePolicyException

- Kind: structure (error, client)
- There is a conflict in the policies specified for this parameter. You can't, for example, specify two Expiration policies for a parameter. Review your policies, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InstanceAggregatedAssociationOverview

- Kind: structure
- Status information about the aggregated associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetailedStatus` | string | no |  | Detailed status information about the aggregated associations. |
| `InstanceAssociationStatusAggregatedCount` | map<string, integer> | no |  | The number of associations for the managed nodes. |

### InstanceAssociation

- Kind: structure
- One or more association documents on the managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `Content` | string | no | length 1.. | The content of the association document for the managed nodes. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | Version information for the association on the managed node. |

### InstanceInformationFilter

- Kind: structure
- Describes a filter for a specific list of managed nodes. You can filter node information by using tags. You specify tags by using a key-value mapping.<br>Use this operation instead of the DescribeInstanceInformationRequest$InstanceInformationFilterList method. The `InstanceInformationFilterList` method is a legacy method and doesn't support tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [InstanceInformationFilterKey](shapes-1.md#instanceinformationfilterkey) | yes |  | The name of the filter. |
| `valueSet` | list<string> | yes | length 1..100 | The filter values. |

### InstanceInformationFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `InstanceIds` |  |
| `AgentVersion` |  |
| `PingStatus` |  |
| `PlatformTypes` |  |
| `ActivationIds` |  |
| `IamRole` |  |
| `ResourceType` |  |
| `AssociationStatus` |  |

### InstanceInformationStringFilter

- Kind: structure
- The filters to describe or get information about your managed nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1.. | The filter key name to describe your managed nodes.<br>Valid filter key values: ActivationIds \| AgentVersion \| AssociationStatus \| IamRole \| InstanceIds \| PingStatus \| PlatformTypes \| ResourceType \| SourceIds \| SourceTypes \| "tag-key" \| "tag:`{keyname}`<br>- Valid values for the `AssociationStatus` filter key: Success \| Pending \| Failed<br>- Valid values for the `PingStatus` filter key: Online \| ConnectionLost \| Inactive (deprecated)<br>- Valid values for the `PlatformTypes` filter key: Windows \| Linux \| MacOS<br>- Valid values for the `ResourceType` filter key: EC2Instance \| ManagedInstance<br>- Valid values for the `SourceType` filter key: AWS::EC2::Instance \| AWS::SSM::ManagedInstance \| AWS::IoT::Thing \| Microsoft.Compute/virtualMachines \| compute.googleapis.com/Instance<br>- Valid tag examples: `Key=tag-key,Values=Purpose` \| `Key=tag:Purpose,Values=Test`. |
| `Values` | list<string> | yes | length 1..100 | The filter values. |

### InstancePatchStateFilter

- Kind: structure
- Defines a filter used in DescribeInstancePatchStatesForPatchGroup to scope down the information returned by the API.<br>Example: To filter for all managed nodes in a patch group having more than three patches with a `FailedCount` status, use the following for the filter:<br>- Value for `Key`: `FailedCount`<br>- Value for `Type`: `GreaterThan`<br>- Value for `Values`: `3`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..200 | The key for the filter. Supported values include the following:<br>- `InstalledCount`<br>- `InstalledOtherCount`<br>- `InstalledPendingRebootCount`<br>- `InstalledRejectedCount`<br>- `MissingCount`<br>- `FailedCount`<br>- `UnreportedNotApplicableCount`<br>- `NotApplicableCount` |
| `Values` | list<string> | yes | length 1..1 | The value for the filter. Must be an integer greater than or equal to 0. |
| `Type` | [InstancePatchStateOperatorType](shapes-1.md#instancepatchstateoperatortype) | yes |  | The type of comparison that should be performed for the value. |

### InstancePatchStateOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |
| `NotEqual` |  |
| `LessThan` |  |
| `GreaterThan` |  |

### InstancePropertyFilter

- Kind: structure
- Describes a filter for a specific list of managed nodes. You can filter node information by using tags. You specify tags by using a key-value mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [InstancePropertyFilterKey](shapes-1.md#instancepropertyfilterkey) | yes |  | The name of the filter. |
| `valueSet` | list<string> | yes | length 1..40 | The filter values. |

### InstancePropertyFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `InstanceIds` |  |
| `AgentVersion` |  |
| `PingStatus` |  |
| `PlatformTypes` |  |
| `DocumentName` |  |
| `ActivationIds` |  |
| `IamRole` |  |
| `ResourceType` |  |
| `AssociationStatus` |  |

### InstancePropertyFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `Equal` |  |
| `NotEqual` |  |
| `BeginWith` |  |
| `LessThan` |  |
| `GreaterThan` |  |

### InstancePropertyStringFilter

- Kind: structure
- The filters to describe or get information about your managed nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..100000; pattern `^.{1,100000}$` | The filter key name to describe your managed nodes. |
| `Values` | list<string> | yes | length 1..40 | The filter key name to describe your managed nodes. |
| `Operator` | [InstancePropertyFilterOperator](shapes-1.md#instancepropertyfilteroperator) | no |  | The operator used by the filter call. |

### InternalServerError

- Kind: structure (error, server)
- An error occurred on the server side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidActivation

- Kind: structure (error, client)
- The activation isn't valid. The activation might have been deleted, or the ActivationId and the ActivationCode don't match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidActivationId

- Kind: structure (error, client)
- The activation ID isn't valid. Verify that you entered the correct ActivationId or ActivationCode and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAggregatorException

- Kind: structure (error, client)
- The specified aggregator isn't valid for the group type. Verify that the aggregator you provided is supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAllowedPatternException

- Kind: structure (error, client)
- The request doesn't meet the regular expression requirement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The request doesn't meet the regular expression requirement. |

### InvalidAssociation

- Kind: structure (error, client)
- The association isn't valid or doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAssociationVersion

- Kind: structure (error, client)
- The version you specified isn't valid. Use ListAssociationVersions to view all versions of an association according to the association ID. Or, use the `$LATEST` parameter to view the latest version of the association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAutomationExecutionParametersException

- Kind: structure (error, client)
- The supplied parameters for invoking the specified Automation runbook are incorrect. For example, they may not match the set of parameters permitted for the specified Automation document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAutomationSignalException

- Kind: structure (error, client)
- The signal isn't valid for the current Automation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAutomationStatusUpdateException

- Kind: structure (error, client)
- The specified update status operation isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidCommandId

- Kind: structure (error, client)
- The specified command ID isn't valid. Verify the ID and try again.

(no members)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `AssociationFilter`: the model description of `key` says "InstanceId has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: members of the data type `CommandPlugin`: the model description of `OutputS3Region` says "(Deprecated) You can no longer specify this parameter. The system ignores it. Instead, Amazon Web Services Systems Manager automatically determines the S3 bucket region.".
- Deprecated: the model description of the data type `DocumentFilter` says "This data type is deprecated. Instead, use DocumentKeyValuesFilter.".
- Mentions deprecation: members of the data type `InstanceInformationStringFilter`: the model description of `Key` says "Valid values for the PingStatus filter key: Online | ConnectionLost | Inactive (deprecated)" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
