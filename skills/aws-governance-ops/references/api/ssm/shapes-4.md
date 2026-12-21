---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) data types (ssm) (part 4/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json#L31866-L31877 (shape `TooManyTagsError`, lines 31866-31877 of the model file, verbatim):

```json
    "com.amazonaws.ssm#TooManyTagsError": {
      "type": "structure",
      "members": {},
      "traits": {
        "aws.protocols#awsQueryError": {
          "code": "TooManyTagsError",
          "httpResponseCode": 400
        },
        "smithy.api#documentation": "<p>The <code>Targets</code> parameter includes too many tags. Remove one or more tags and try\n   the command again.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### Activation

- Kind: structure
- An activation registers one or more on-premises servers or virtual machines (VMs) with Amazon Web Services so that you can configure those servers or VMs using Run Command. A server or VM that has been registered with Amazon Web Services Systems Manager is called a managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID created by Systems Manager when you submitted the activation. |
| `Description` | string | no | length 0..256 | A user defined description of the activation. |
| `DefaultInstanceName` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A name for the managed node when it is created. |
| `IamRole` | string | no | length 0..64 | The Identity and Access Management (IAM) role to assign to the managed node. |
| `RegistrationLimit` | integer | no | range 1..1000 | The maximum number of managed nodes that can be registered using this activation. |
| `RegistrationsCount` | integer | no | range 1..1000 | The number of managed nodes already registered with this activation. |
| `ExpirationDate` | timestamp | no |  | The date when this activation can no longer be used to register managed nodes. |
| `Expired` | boolean | no | model default `false` | Whether or not the activation is expired. |
| `CreatedDate` | timestamp | no |  | The date the activation was created. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Tags assigned to the activation. |

### Association

- Kind: structure
- Describes an association of a Amazon Web Services Systems Manager document (SSM document) and a managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID created by the system when you create an association. An association is a binding between a document and a set of targets with a schedule. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | The association version. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the document used in the association. If you change a document version for a State Manager association, Systems Manager immediately runs the association unless you previously specifed the `apply-only-at-cron-interval` parameter.<br>Important:<br>State Manager doesn't support running associations that use a new version of a document if that document is shared from another account. State Manager always runs the `default` version of a document if shared from another account, even though the Systems Manager console shows that a new version was processed. If you want to run an association using a new version of a document shared form another account, you must set the document version to `default`. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The managed nodes targeted by the request to create an association. You can target all managed nodes in an Amazon Web Services account by specifying the `InstanceIds` key with a value of `*`. |
| `LastExecutionDate` | timestamp | no |  | The date on which the association was last run. |
| `Overview` | [AssociationOverview](shapes-1.md#associationoverview) | no |  | Information about the association. |
| `ScheduleExpression` | string | no | length 1..256 | A cron expression that specifies a schedule when the association runs. The schedule runs in Coordinated Universal Time (UTC). |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The association name. |
| `ScheduleOffset` | integer | no | range 1..6 | Number of days to wait after the scheduled day to run an association. |
| `Duration` | integer | no | range 1..24 | The number of hours that an association can run on specified targets. After the resulting cutoff time passes, associations that are currently running are cancelled, and no pending executions are started on remaining targets. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |

### AssociationDescription

- Kind: structure
- Describes the parameters for a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | The association version. |
| `Date` | timestamp | no |  | The date when the association was made. |
| `LastUpdateAssociationDate` | timestamp | no |  | The date when the association was last updated. |
| `Status` | [AssociationStatus](shapes-1.md#associationstatus) | no |  | The association status. |
| `Overview` | [AssociationOverview](shapes-1.md#associationoverview) | no |  | Information about the association. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version. |
| `AutomationTargetParameterName` | string | no | length 1..50 | Choose the parameter that will define how your automation will branch out. This target is required for associations that use an Automation runbook and target resources by using rate controls. Automation is a tool in Amazon Web Services Systems Manager. |
| `Parameters` | map<string, list<string>> | no | sensitive | A description of the parameters for a document. |
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The managed nodes targeted by the request. |
| `ScheduleExpression` | string | no | length 1..256 | A cron expression that specifies a schedule when the association runs. |
| `OutputLocation` | [InstanceAssociationOutputLocation](shapes-3.md#instanceassociationoutputlocation) | no |  | An S3 bucket where you want to store the output details of the request. |
| `LastExecutionDate` | timestamp | no |  | The date on which the association was last run. |
| `LastSuccessfulExecutionDate` | timestamp | no |  | The last date on which the association was successfully run. |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The association name. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The number of errors that are allowed before the system stops sending requests to run the association on additional targets. You can specify either an absolute number of errors, for example 10, or a percentage of the target set, for example 10%. If you specify 3, for example, the system stops sending requests when the fourth error is received. If you specify 0, then the system stops sending requests after the first error is returned. If you run an association on 50 managed nodes and set `MaxError` to 10%, then the system stops sending the request when the sixth error is received.<br>Executions that are already running an association when `MaxErrors` is reached are allowed to complete, but some of these executions may fail as well. If you need to ensure that there won't be more than max-errors failed executions, set `MaxConcurrency` to 1 so that executions proceed one at a time. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run the association at the same time. You can specify a number, for example 10, or a percentage of the target set, for example 10%. The default value is 100%, which means all targets run the association at the same time.<br>If a new managed node starts and attempts to run an association while Systems Manager is running `MaxConcurrency` associations, the association is allowed to run. During the next association interval, the new managed node will process its association within the limit specified for `MaxConcurrency`. |
| `ComplianceSeverity` | [AssociationComplianceSeverity](shapes-1.md#associationcomplianceseverity) | no |  | The severity level that is assigned to the association. |
| `SyncCompliance` | [AssociationSyncCompliance](shapes-1.md#associationsynccompliance) | no |  | The mode for generating association compliance. You can specify `AUTO` or `MANUAL`. In `AUTO` mode, the system uses the status of the association execution to determine the compliance status. If the association execution runs successfully, then the association is `COMPLIANT`. If the association execution doesn't run successfully, the association is `NON-COMPLIANT`.<br>In `MANUAL` mode, you must specify the `AssociationId` as a parameter for the PutComplianceItems API operation. In this case, compliance data isn't managed by State Manager, a tool in Amazon Web Services Systems Manager. It is managed by your direct call to the PutComplianceItems API operation.<br>By default, all associations use `AUTO` mode. |
| `ApplyOnlyAtCronInterval` | boolean | no | model default `false` | By default, when you create a new associations, the system runs it immediately after it is created and then according to the schedule you specified. Specify this option if you don't want an association to run immediately after you create it. This parameter isn't supported for rate expressions. |
| `CalendarNames` | list<string> | no |  | The names or Amazon Resource Names (ARNs) of the Change Calendar type documents your associations are gated under. The associations only run when that change calendar is open. For more information, see [Amazon Web Services Systems Manager Change Calendar](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-change-calendar) in the Amazon Web Services Systems Manager User Guide. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | The combination of Amazon Web Services Regions and Amazon Web Services accounts where you want to run the association. |
| `ScheduleOffset` | integer | no | range 1..6 | Number of days to wait after the scheduled day to run an association. |
| `Duration` | integer | no | range 1..24 | The number of hours that an association can run on specified targets. After the resulting cutoff time passes, associations that are currently running are cancelled, and no pending executions are started on remaining targets. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarm that was invoked during the association. |
| `AssociationDispatchAssumeRole` | string | no | length 1..512; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | A role used by association to take actions on your behalf. State Manager will assume this role and call required APIs when dispatching configurations to nodes. If not specified, [service-linked role for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/using-service-linked-roles.html) will be used by default. |

### AssociationVersionInfo

- Kind: structure
- Information about the association version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID created by the system when the association was created. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | The association version. |
| `CreatedDate` | timestamp | no |  | The date the association version was created. |
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name specified when the association was created. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of an Amazon Web Services Systems Manager document (SSM document) used when the association version was created. |
| `Parameters` | map<string, list<string>> | no | sensitive | Parameters specified when the association version was created. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets specified for the association when the association version was created. |
| `ScheduleExpression` | string | no | length 1..256 | The cron or rate schedule specified for the association when the association version was created. |
| `OutputLocation` | [InstanceAssociationOutputLocation](shapes-3.md#instanceassociationoutputlocation) | no |  | The location in Amazon S3 specified for the association when the association version was created. |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name specified for the association version when the association version was created. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The number of errors that are allowed before the system stops sending requests to run the association on additional targets. You can specify either an absolute number of errors, for example 10, or a percentage of the target set, for example 10%. If you specify 3, for example, the system stops sending requests when the fourth error is received. If you specify 0, then the system stops sending requests after the first error is returned. If you run an association on 50 managed nodes and set `MaxError` to 10%, then the system stops sending the request when the sixth error is received.<br>Executions that are already running an association when `MaxErrors` is reached are allowed to complete, but some of these executions may fail as well. If you need to ensure that there won't be more than max-errors failed executions, set `MaxConcurrency` to 1 so that executions proceed one at a time. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run the association at the same time. You can specify a number, for example 10, or a percentage of the target set, for example 10%. The default value is 100%, which means all targets run the association at the same time.<br>If a new managed node starts and attempts to run an association while Systems Manager is running `MaxConcurrency` associations, the association is allowed to run. During the next association interval, the new managed node will process its association within the limit specified for `MaxConcurrency`. |
| `ComplianceSeverity` | [AssociationComplianceSeverity](shapes-1.md#associationcomplianceseverity) | no |  | The severity level that is assigned to the association. |
| `SyncCompliance` | [AssociationSyncCompliance](shapes-1.md#associationsynccompliance) | no |  | The mode for generating association compliance. You can specify `AUTO` or `MANUAL`. In `AUTO` mode, the system uses the status of the association execution to determine the compliance status. If the association execution runs successfully, then the association is `COMPLIANT`. If the association execution doesn't run successfully, the association is `NON-COMPLIANT`.<br>In `MANUAL` mode, you must specify the `AssociationId` as a parameter for the PutComplianceItems API operation. In this case, compliance data isn't managed by State Manager, a tool in Amazon Web Services Systems Manager. It is managed by your direct call to the PutComplianceItems API operation.<br>By default, all associations use `AUTO` mode. |
| `ApplyOnlyAtCronInterval` | boolean | no | model default `false` | By default, when you create new associations, the system runs it immediately after it is created and then according to the schedule you specified. Specify this option if you don't want an association to run immediately after you create it. This parameter isn't supported for rate expressions. |
| `CalendarNames` | list<string> | no |  | The names or Amazon Resource Names (ARNs) of the Change Calendar type documents your associations are gated under. The associations for this version only run when that Change Calendar is open. For more information, see [Amazon Web Services Systems Manager Change Calendar](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-change-calendar) in the Amazon Web Services Systems Manager User Guide. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | The combination of Amazon Web Services Regions and Amazon Web Services accounts where you wanted to run the association when this association version was created. |
| `ScheduleOffset` | integer | no | range 1..6 | Number of days to wait after the scheduled day to run an association. |
| `Duration` | integer | no | range 1..24 | The number of hours that an association can run on specified targets. After the resulting cutoff time passes, associations that are currently running are cancelled, and no pending executions are started on remaining targets. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `AssociationDispatchAssumeRole` | string | no | length 1..512; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | A role used by association to take actions on your behalf. State Manager will assume this role and call required APIs when dispatching configurations to nodes. If not specified, [service-linked role for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/using-service-linked-roles.html) will be used by default. |

### AutomationExecution

- Kind: structure
- Detailed information about the current state of an individual Automation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomationExecutionId` | string | no | length 36..36 | The execution ID. |
| `DocumentName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the Automation runbook used during the execution. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the document to use during execution. |
| `ExecutionStartTime` | timestamp | no |  | The time the execution started. |
| `ExecutionEndTime` | timestamp | no |  | The time the execution finished. |
| `AutomationExecutionStatus` | [AutomationExecutionStatus](shapes-1.md#automationexecutionstatus) | no |  | The execution status of the Automation. |
| `StepExecutions` | list<[StepExecution](shapes-4.md#stepexecution)> | no |  | A list of details about the current state of all steps that comprise an execution. An Automation runbook contains a list of steps that are run in order. |
| `StepExecutionsTruncated` | boolean | no | model default `false` | A boolean value that indicates if the response contains the full list of the Automation step executions. If true, use the DescribeAutomationStepExecutions API operation to get the full list of step executions. |
| `Parameters` | map<string, list<string>> | no | length 1..200 | The key-value map of execution parameters, which were supplied when calling StartAutomationExecution. |
| `Outputs` | map<string, list<string>> | no | length 1..200 | The list of execution outputs as defined in the Automation runbook. |
| `FailureMessage` | string | no |  | A message describing why an execution has failed, if the status is set to Failed. |
| `WarningMessage` | string | no |  | A message that describes a non-critical issue that occurred during the automation execution. |
| `Mode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The automation execution mode. |
| `ParentAutomationExecutionId` | string | no | length 36..36 | The AutomationExecutionId of the parent automation. |
| `ExecutedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who ran the automation. |
| `CurrentStepName` | string | no |  | The name of the step that is currently running. |
| `CurrentAction` | string | no |  | The action of the step that is currently running. |
| `TargetParameterName` | string | no | length 1..50 | The parameter name. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The specified targets. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | The specified key-value mapping of document parameters to target resources. |
| `ResolvedTargets` | [ResolvedTargets](shapes-3.md#resolvedtargets) | no |  | A list of resolved targets in the rate control execution. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The `MaxConcurrency` value specified by the user when the execution started. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The MaxErrors value specified by the user when the execution started. |
| `Target` | string | no |  | The target of the execution. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | The combination of Amazon Web Services Regions and/or Amazon Web Services accounts where you want to run the Automation. |
| `ProgressCounters` | [ProgressCounters](shapes-3.md#progresscounters) | no |  | An aggregate of step execution statuses displayed in the Amazon Web Services Systems Manager console for a multi-Region and multi-account Automation execution. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The details for the CloudWatch alarm applied to your automation. |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarm that was invoked by the automation. |
| `TargetLocationsURL` | string | no | pattern `^https:\/\/[-a-zA-Z0-9@:%._\+~#=]{1,253}\.s3(\.[a-z\d-]{9,16})?\.amazonaws\.com\/.{1,2000}$` | A publicly accessible URL for a file that contains the `TargetLocations` body. Currently, only files in presigned Amazon S3 buckets are supported |
| `AutomationSubtype` | [AutomationSubtype](shapes-1.md#automationsubtype) | no |  | The subtype of the Automation operation. Currently, the only supported value is `ChangeRequest`. |
| `ScheduledTime` | timestamp | no |  | The date and time the Automation operation is scheduled to start. |
| `Runbooks` | list<[Runbook](shapes-4.md#runbook)> | no | length 1..1 | Information about the Automation runbooks that are run as part of a runbook workflow.<br>Note:<br>The Automation runbooks specified for the runbook workflow can't run until all required approvals for the change request have been received. |
| `OpsItemId` | string | no |  | The ID of an OpsItem that is created to represent a Change Manager change request. |
| `AssociationId` | string | no |  | The ID of a State Manager association used in the Automation operation. |
| `ChangeRequestName` | string | no | length 1..1024 | The name of the Change Manager change request. |
| `Variables` | map<string, list<string>> | no | length 1..200 | Variables defined for the automation. |
| `TargetsSummary` | [TargetsSummary](shapes-4.md#targetssummary) | no |  | A summary of the child executions that a rate control execution started for its targets. This field is returned only for rate control executions. |

### AutomationExecutionInputs

- Kind: structure
- Information about the optional inputs that can be specified for an automation execution preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Parameters` | map<string, list<string>> | no | length 1..200 | Information about parameters that can be specified for the preview operation. |
| `TargetParameterName` | string | no | length 1..50 | The name of the parameter used as the target resource for the rate-controlled execution. Required if you specify targets. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..1 | Information about the resources that would be included in the actual runbook execution, if it were to be run. Both Targets and TargetMaps can't be specified together. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | Information about the Amazon Web Services Regions and Amazon Web Services accounts targeted by the Automation execution preview operation. |
| `TargetLocationsURL` | string | no | pattern `^https:\/\/[-a-zA-Z0-9@:%._\+~#=]{1,253}\.s3(\.[a-z\d-]{9,16})?\.amazonaws\.com\/.{1,2000}$` | A publicly accessible URL for a file that contains the `TargetLocations` body. Currently, only files in presigned Amazon S3 buckets are supported. |

### AutomationExecutionMetadata

- Kind: structure
- Details about a specific Automation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomationExecutionId` | string | no | length 36..36 | The execution ID. |
| `DocumentName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the Automation runbook used during execution. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version used during the execution. |
| `AutomationExecutionStatus` | [AutomationExecutionStatus](shapes-1.md#automationexecutionstatus) | no |  | The status of the execution. |
| `ExecutionStartTime` | timestamp | no |  | The time the execution started. |
| `ExecutionEndTime` | timestamp | no |  | The time the execution finished. This isn't populated if the execution is still in progress. |
| `ExecutedBy` | string | no |  | The IAM role ARN of the user who ran the automation. |
| `LogFile` | string | no |  | An S3 bucket where execution information is stored. |
| `Outputs` | map<string, list<string>> | no | length 1..200 | The list of execution outputs as defined in the Automation runbook. |
| `Mode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The Automation execution mode. |
| `ParentAutomationExecutionId` | string | no | length 36..36 | The execution ID of the parent automation. |
| `CurrentStepName` | string | no |  | The name of the step that is currently running. |
| `CurrentAction` | string | no |  | The action of the step that is currently running. |
| `FailureMessage` | string | no |  | A message that describes a failure that occurred during the automation execution. |
| `WarningMessage` | string | no |  | A message that describes a non-critical issue that occurred during the automation execution. |
| `TargetParameterName` | string | no | length 1..50 | The list of execution outputs as defined in the Automation runbook. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets defined by the user when starting the automation. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | The specified key-value mapping of document parameters to target resources. |
| `ResolvedTargets` | [ResolvedTargets](shapes-3.md#resolvedtargets) | no |  | A list of targets that resolved during the execution. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The `MaxConcurrency` value specified by the user when starting the automation. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The `MaxErrors` value specified by the user when starting the automation. |
| `Target` | string | no |  | The list of execution outputs as defined in the Automation runbook. |
| `AutomationType` | [AutomationType](shapes-1.md#automationtype) | no |  | Use this filter with DescribeAutomationExecutions. Specify either Local or CrossAccount. CrossAccount is an Automation that runs in multiple Amazon Web Services Regions and Amazon Web Services accounts. For more information, see [Running automations in multiple Amazon Web Services Regions and accounts](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-automation-multiple-accounts-and-regions.html) in the Amazon Web Services Systems Manager User Guide. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The details for the CloudWatch alarm applied to your automation. |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarm that was invoked by the automation. |
| `TargetLocationsURL` | string | no | pattern `^https:\/\/[-a-zA-Z0-9@:%._\+~#=]{1,253}\.s3(\.[a-z\d-]{9,16})?\.amazonaws\.com\/.{1,2000}$` | A publicly accessible URL for a file that contains the `TargetLocations` body. Currently, only files in presigned Amazon S3 buckets are supported |
| `AutomationSubtype` | [AutomationSubtype](shapes-1.md#automationsubtype) | no |  | The subtype of the Automation operation. Currently, the only supported value is `ChangeRequest`. |
| `ScheduledTime` | timestamp | no |  | The date and time the Automation operation is scheduled to start. |
| `Runbooks` | list<[Runbook](shapes-4.md#runbook)> | no | length 1..1 | Information about the Automation runbooks that are run during a runbook workflow in Change Manager.<br>Note:<br>The Automation runbooks specified for the runbook workflow can't run until all required approvals for the change request have been received. |
| `OpsItemId` | string | no |  | The ID of an OpsItem that is created to represent a Change Manager change request. |
| `AssociationId` | string | no |  | The ID of a State Manager association used in the Automation operation. |
| `ChangeRequestName` | string | no | length 1..1024 | The name of the Change Manager change request. |

### AutomationExecutionPreview

- Kind: structure
- Information about the results of the execution preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepPreviews` | map<[ImpactType](shapes-1.md#impacttype), integer> | no |  | Information about the type of impact a runbook step would have on a resource.<br>- `Mutating`: The runbook step would make changes to the targets through actions that create, modify, or delete resources.<br>- `Non_Mutating`: The runbook step would retrieve data about resources but not make changes to them. This category generally includes `Describe*`, `List*`, `Get*`, and similar read-only API actions.<br>- `Undetermined`: An undetermined step invokes executions performed by another orchestration service like Lambda, Step Functions, or Amazon Web Services Systems Manager Run Command. An undetermined step might also call a third-party API. Systems Manager Automation doesn't know the outcome of the orchestration processes or third-party API executions, so the results of the steps are undetermined. |
| `Regions` | list<string> | no | length 1..50 | Information about the Amazon Web Services Regions targeted by the execution preview. |
| `TargetPreviews` | list<[TargetPreview](shapes-4.md#targetpreview)> | no | length 0..50 | Information that provides a preview of what the impact of running the specified Automation runbook would be. |
| `TotalAccounts` | integer | no | model default `0` | Information about the Amazon Web Services accounts that were included in the execution preview. |

### Command

- Kind: structure
- Describes a command request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandId` | string | no | length 36..36 | A unique identifier for this command. |
| `DocumentName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document requested for execution. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The Systems Manager document (SSM document) version. |
| `Comment` | string | no | length 0..100 | User-specified information about the command, such as a brief description of what the command should do. |
| `ExpiresAfter` | timestamp | no |  | If a command expires, it changes status to `DeliveryTimedOut` for all invocations that have the status `InProgress`, `Pending`, or `Delayed`. `ExpiresAfter` is calculated based on the total timeout for the overall command. For more information, see [Understanding command timeout values](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitor-commands.html?icmpid=docs_ec2_console#monitor-about-status-timeouts) in the Amazon Web Services Systems Manager User Guide. |
| `Parameters` | map<string, list<string>> | no | sensitive | The parameter values to be inserted in the document when running the command. |
| `InstanceIds` | list<string> | no | length 0..50 | The managed node IDs against which this command was requested. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | An array of search criteria that targets managed nodes using a Key,Value combination that you specify. Targets is required if you don't provide one or more managed node IDs in the call. |
| `RequestedDateTime` | timestamp | no |  | The date and time the command was requested. |
| `Status` | [CommandStatus](shapes-1.md#commandstatus) | no |  | The status of the command. |
| `StatusDetails` | string | no | length 0..100 | A detailed status of the command execution. `StatusDetails` includes more information than `Status` because it includes states resulting from error and concurrency control parameters. `StatusDetails` can show different results than Status. For more information about these statuses, see [Understanding command statuses](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitor-commands.html) in the Amazon Web Services Systems Manager User Guide. StatusDetails can be one of the following values:<br>- Pending: The command hasn't been sent to any managed nodes.<br>- In Progress: The command has been sent to at least one managed node but hasn't reached a final state on all managed nodes.<br>- Success: The command successfully ran on all invocations. This is a terminal state.<br>- Delivery Timed Out: The value of MaxErrors or more command invocations shows a status of Delivery Timed Out. This is a terminal state.<br>- Execution Timed Out: The value of MaxErrors or more command invocations shows a status of Execution Timed Out. This is a terminal state.<br>- Failed: The value of MaxErrors or more command invocations shows a status of Failed. This is a terminal state.<br>- Incomplete: The command was attempted on all managed nodes and one or more invocations doesn't have a value of Success but not enough invocations failed for the status to be Failed. This is a terminal state.<br>- Cancelled: The command was terminated before it was completed. This is a terminal state.<br>- Rate Exceeded: The number of managed nodes targeted by the command exceeded the account limit for pending invocations. The system has canceled the command before running it on any managed node. This is a terminal state.<br>- Delayed: The system attempted to send the command to the managed node but wasn't successful. The system retries again. |
| `OutputS3Region` | string | no | length 3..20 | (Deprecated) You can no longer specify this parameter. The system ignores it. Instead, Systems Manager automatically determines the Amazon Web Services Region of the S3 bucket. |
| `OutputS3BucketName` | string | no | length 3..63 | The S3 bucket where the responses to the command executions should be stored. This was requested when issuing the command. |
| `OutputS3KeyPrefix` | string | no | length 0..500 | The S3 directory path inside the bucket where the responses to the command executions should be stored. This was requested when issuing the command. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of managed nodes that are allowed to run the command at the same time. You can specify a number of managed nodes, such as 10, or a percentage of nodes, such as 10%. The default value is 50. For more information about how to use `MaxConcurrency`, see [Amazon Web Services Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html) in the Amazon Web Services Systems Manager User Guide. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors allowed before the system stops sending the command to additional targets. You can specify a number of errors, such as 10, or a percentage or errors, such as 10%. The default value is `0`. For more information about how to use `MaxErrors`, see [Amazon Web Services Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html) in the Amazon Web Services Systems Manager User Guide. |
| `TargetCount` | integer | no | model default `0` | The number of targets for the command. |
| `CompletedCount` | integer | no | model default `0` | The number of targets for which the command invocation reached a terminal state. Terminal states include the following: Success, Failed, Execution Timed Out, Delivery Timed Out, Cancelled, Terminated, or Undeliverable. |
| `ErrorCount` | integer | no | model default `0` | The number of targets for which the status is Failed or Execution Timed Out. |
| `DeliveryTimedOutCount` | integer | no | model default `0` | The number of targets for which the status is Delivery Timed Out. |
| `ServiceRole` | string | no |  | The Identity and Access Management (IAM) service role that Run Command, a tool in Amazon Web Services Systems Manager, uses to act on your behalf when sending notifications about command status changes. |
| `NotificationConfig` | [NotificationConfig](shapes-2.md#notificationconfig) | no |  | Configurations for sending notifications about command status changes. |
| `CloudWatchOutputConfig` | [CloudWatchOutputConfig](shapes-1.md#cloudwatchoutputconfig) | no |  | Amazon CloudWatch Logs information where you want Amazon Web Services Systems Manager to send the command output. |
| `TimeoutSeconds` | integer | no | range 30..2592000 | The `TimeoutSeconds` value specified for a command. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The details for the CloudWatch alarm applied to your command. |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarm that was invoked by the command. |

### CreateAssociationBatchRequestEntry

- Kind: structure
- Describes the association of a Amazon Web Services Systems Manager document (SSM document) and a managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document that contains the configuration information for the managed node. You can specify Command or Automation runbooks.<br>You can specify Amazon Web Services-predefined documents, documents you created, or a document that is shared with you from another account.<br>For SSM documents that are shared with you from other Amazon Web Services accounts, you must specify the complete SSM document ARN, in the following format:<br>`arn:aws:ssm:region:account-id:document/document-name`<br>For example:<br>`arn:aws:ssm:us-east-2:12345678912:document/My-Shared-Document`<br>For Amazon Web Services-predefined documents and SSM documents you created in your account, you only need to specify the document name. For example, `AWS-ApplyPatchBaseline` or `My-Document`. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID.<br>Note:<br>`InstanceId` has been deprecated. To specify a managed node ID for an association, use the `Targets` parameter. Requests that include the parameter `InstanceID` with Systems Manager documents (SSM documents) that use schema version 2.0 or later will fail. In addition, if you use the parameter `InstanceId`, you can't use the parameters `AssociationName`, `DocumentVersion`, `MaxErrors`, `MaxConcurrency`, `OutputLocation`, or `ScheduleExpression`. To use these parameters, you must use the `Targets` parameter. |
| `Parameters` | map<string, list<string>> | no | sensitive | A description of the parameters for a document. |
| `AutomationTargetParameterName` | string | no | length 1..50 | Specify the target for the association. This target is required for associations that use an Automation runbook and target resources by using rate controls. Automation is a tool in Amazon Web Services Systems Manager. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The managed nodes targeted by the request. |
| `ScheduleExpression` | string | no | length 1..256 | A cron expression that specifies a schedule when the association runs. |
| `OutputLocation` | [InstanceAssociationOutputLocation](shapes-3.md#instanceassociationoutputlocation) | no |  | An S3 bucket where you want to store the results of this request. |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | Specify a descriptive name for the association. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The number of errors that are allowed before the system stops sending requests to run the association on additional targets. You can specify either an absolute number of errors, for example 10, or a percentage of the target set, for example 10%. If you specify 3, for example, the system stops sending requests when the fourth error is received. If you specify 0, then the system stops sending requests after the first error is returned. If you run an association on 50 managed nodes and set `MaxError` to 10%, then the system stops sending the request when the sixth error is received.<br>Executions that are already running an association when `MaxErrors` is reached are allowed to complete, but some of these executions may fail as well. If you need to ensure that there won't be more than max-errors failed executions, set `MaxConcurrency` to 1 so that executions proceed one at a time. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run the association at the same time. You can specify a number, for example 10, or a percentage of the target set, for example 10%. The default value is 100%, which means all targets run the association at the same time.<br>If a new managed node starts and attempts to run an association while Systems Manager is running `MaxConcurrency` associations, the association is allowed to run. During the next association interval, the new managed node will process its association within the limit specified for `MaxConcurrency`. |
| `ComplianceSeverity` | [AssociationComplianceSeverity](shapes-1.md#associationcomplianceseverity) | no |  | The severity level to assign to the association. |
| `SyncCompliance` | [AssociationSyncCompliance](shapes-1.md#associationsynccompliance) | no |  | The mode for generating association compliance. You can specify `AUTO` or `MANUAL`. In `AUTO` mode, the system uses the status of the association execution to determine the compliance status. If the association execution runs successfully, then the association is `COMPLIANT`. If the association execution doesn't run successfully, the association is `NON-COMPLIANT`.<br>In `MANUAL` mode, you must specify the `AssociationId` as a parameter for the PutComplianceItems API operation. In this case, compliance data isn't managed by State Manager, a tool in Amazon Web Services Systems Manager. It is managed by your direct call to the PutComplianceItems API operation.<br>By default, all associations use `AUTO` mode. |
| `ApplyOnlyAtCronInterval` | boolean | no | model default `false` | By default, when you create a new association, the system runs it immediately after it is created and then according to the schedule you specified and when target changes are detected. Specify `true` for `ApplyOnlyAtCronInterval` if you want the association to run only according to the schedule you specified.<br>For more information, see [Understanding when associations are applied to resources](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-about.html#state-manager-about-scheduling) and [>About target updates with Automation runbooks](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-about.html#runbook-target-updates) in the Amazon Web Services Systems Manager User Guide.<br>This parameter isn't supported for rate expressions. |
| `CalendarNames` | list<string> | no |  | The names or Amazon Resource Names (ARNs) of the Change Calendar type documents your associations are gated under. The associations only run when that Change Calendar is open. For more information, see [Amazon Web Services Systems Manager Change Calendar](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-change-calendar) in the Amazon Web Services Systems Manager User Guide. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | Use this action to create an association in multiple Regions and multiple accounts. |
| `ScheduleOffset` | integer | no | range 1..6 | Number of days to wait after the scheduled day to run an association. |
| `Duration` | integer | no | range 1..24 | The number of hours the association can run before it is canceled. Duration applies to associations that are currently running, and any pending and in progress commands on all targets. If a target was taken offline for the association to run, it is made available again immediately, without a reboot.<br>The `Duration` parameter applies only when both these conditions are true:<br>- The association for which you specify a duration is cancelable according to the parameters of the SSM command document or Automation runbook associated with this execution.<br>- The command specifies the `[ApplyOnlyAtCronInterval](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_CreateAssociationBatchRequestEntry.html#systemsmanager-Type-CreateAssociationBatchRequestEntry-ApplyOnlyAtCronInterval)` parameter, which means that the association doesn't run immediately after it is created, but only according to the specified schedule. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |

### DocumentDescription

- Kind: structure
- Describes an Amazon Web Services Systems Manager document (SSM document).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sha1` | string | no |  | The SHA1 hash of the document, which you can use for verification. |
| `Hash` | string | no | length 0..256 | The Sha256 or Sha1 hash created by the system when the document was created.<br>Note:<br>Sha1 hashes have been deprecated. |
| `HashType` | [DocumentHashType](shapes-1.md#documenthashtype) | no |  | The hash type of the document. Valid values include `Sha256` or `Sha1`.<br>Note:<br>Sha1 hashes have been deprecated. |
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `DisplayName` | string | no | length 0..1024; pattern `^[\w\.\-\:\/ ]*$` | The friendly name of the SSM document. This value can differ for each version of the document. If you want to update this value, see UpdateDocument. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The version of the artifact associated with the document. |
| `Owner` | string | no |  | The Amazon Web Services user that created the document. |
| `CreatedDate` | timestamp | no |  | The date when the document was created. |
| `Status` | [DocumentStatus](shapes-1.md#documentstatus) | no |  | The status of the SSM document. |
| `StatusInformation` | string | no |  | A message returned by Amazon Web Services Systems Manager that explains the `Status` value. For example, a `Failed` status might be explained by the `StatusInformation` message, "The specified S3 bucket doesn't exist. Verify that the URL of the S3 bucket is correct." |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version. |
| `Description` | string | no |  | A description of the document. |
| `Parameters` | list<[DocumentParameter](shapes-1.md#documentparameter)> | no |  | A description of the parameters for a document. |
| `PlatformTypes` | list<[PlatformType](shapes-3.md#platformtype)> | no |  | The list of operating system (OS) platforms compatible with this SSM document. |
| `DocumentType` | [DocumentType](shapes-1.md#documenttype) | no |  | The type of document. |
| `SchemaVersion` | string | no | pattern `^([0-9]+)\.([0-9]+)$` | The schema version. |
| `LatestVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The latest version of the document. |
| `DefaultVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The default version. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | no |  | The document format, either JSON or YAML. |
| `TargetType` | string | no | length 0..200; pattern `^\/[\w\.\-\:\/]*$` | The target type which defines the kinds of resources the document can run on. For example, `/AWS::EC2::Instance`. For a list of valid resource types, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | The tags, or metadata, that have been applied to the document. |
| `AttachmentsInformation` | list<[AttachmentInformation](shapes-1.md#attachmentinformation)> | no |  | Details about the document attachments, including names, locations, sizes, and so on. |
| `Requires` | list<[DocumentRequires](shapes-1.md#documentrequires)> | no | length 1.. | A list of SSM documents required by a document. For example, an `ApplicationConfiguration` document requires an `ApplicationConfigurationSchema` document. |
| `Author` | string | no |  | The user in your organization who created the document. |
| `ReviewInformation` | list<[ReviewInformation](shapes-3.md#reviewinformation)> | no | length 1.. | Details about the review of a document. |
| `ApprovedVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the document currently approved for use in the organization. |
| `PendingReviewVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the document that is currently under review. |
| `ReviewStatus` | [ReviewStatus](shapes-3.md#reviewstatus) | no |  | The current status of the review. |
| `Category` | list<string> | no | length 0..3 | The classification of a document to help you identify and categorize its use. |
| `CategoryEnum` | list<string> | no | length 0..3 | The value that identifies a document's category. |
| `CloudProviders` | list<[CloudProvider](shapes-1.md#cloudprovider)> | no | length 1..10 | This field specifies the cloud providers that the returned version of the document can run against. |

### DocumentIdentifier

- Kind: structure
- Describes the name of a SSM document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `CreatedDate` | timestamp | no |  | The date the SSM document was created. |
| `DisplayName` | string | no | length 0..1024; pattern `^[\w\.\-\:\/ ]*$` | An optional field where you can specify a friendly name for the SSM document. This value can differ for each version of the document. If you want to update this value, see UpdateDocument. |
| `Owner` | string | no |  | The Amazon Web Services user that created the document. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | An optional field specifying the version of the artifact associated with the document. For example, 12.6. This value is unique across all versions of a document, and can't be changed. |
| `PlatformTypes` | list<[PlatformType](shapes-3.md#platformtype)> | no |  | The operating system platform. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version. |
| `DocumentType` | [DocumentType](shapes-1.md#documenttype) | no |  | The document type. |
| `SchemaVersion` | string | no | pattern `^([0-9]+)\.([0-9]+)$` | The schema version. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | no |  | The document format, either JSON or YAML. |
| `TargetType` | string | no | length 0..200; pattern `^\/[\w\.\-\:\/]*$` | The target type which defines the kinds of resources the document can run on. For example, `/AWS::EC2::Instance`. For a list of valid resource types, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | The tags, or metadata, that have been applied to the document. |
| `Requires` | list<[DocumentRequires](shapes-1.md#documentrequires)> | no | length 1.. | A list of SSM documents required by a document. For example, an `ApplicationConfiguration` document requires an `ApplicationConfigurationSchema` document. |
| `ReviewStatus` | [ReviewStatus](shapes-3.md#reviewstatus) | no |  | The current status of a document review. |
| `Author` | string | no |  | The user in your organization who created the document. |
| `CloudProviders` | list<[CloudProvider](shapes-1.md#cloudprovider)> | no | length 1..10 | This field specifies the cloud providers that the default version of the document can run against. |

### ExecutionInputs

- Kind: union
- Information about the inputs for an execution preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Automation` | [AutomationExecutionInputs](shapes-4.md#automationexecutioninputs) | no |  | Information about the optional inputs that can be specified for an automation execution preview. |

### ExecutionPreview

- Kind: union
- Information about the changes that would be made if an execution were run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Automation` | [AutomationExecutionPreview](shapes-4.md#automationexecutionpreview) | no |  | Information about the changes that would be made if an Automation workflow were run. |

### FailedCreateAssociation

- Kind: structure
- Describes a failed association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entry` | [CreateAssociationBatchRequestEntry](shapes-4.md#createassociationbatchrequestentry) | no |  | The association. |
| `Message` | string | no |  | A description of the failure. |
| `Fault` | [Fault](shapes-1.md#fault) | no |  | The source of the failure. |

### MaintenanceWindowTarget

- Kind: structure
- The target registered with the maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window to register the target with. |
| `WindowTargetId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the target. |
| `ResourceType` | [MaintenanceWindowResourceType](shapes-2.md#maintenancewindowresourcetype) | no |  | The type of target that is being registered with the maintenance window. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets, either managed nodes or tags.<br>Specify managed nodes using the following format:<br>`Key=instanceids,Values=<instanceid1>,<instanceid2>`<br>Tags are specified using the following format:<br>`Key=<tag name>,Values=<tag value>`. |
| `OwnerInformation` | string | no | length 1..128; sensitive | A user-provided value that will be included in any Amazon CloudWatch Events events that are raised while running tasks for these targets in this maintenance window. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name for the maintenance window target. |
| `Description` | string | no | length 1..128; sensitive | A description for the target. |

### MaintenanceWindowTask

- Kind: structure
- Information about a task defined for a maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window where the task is registered. |
| `WindowTaskId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The task ID. |
| `TaskArn` | string | no | length 1..1600 | The resource that the task uses during execution. For `RUN_COMMAND` and `AUTOMATION` task types, `TaskArn` is the Amazon Web Services Systems Manager (SSM document) name or ARN. For `LAMBDA` tasks, it's the function name or ARN. For `STEP_FUNCTIONS` tasks, it's the state machine ARN.<br>Note:<br>Maintenance Window does not validate the TaskArn when you register a task. A successful registration does not guarantee that the TaskArn is valid. |
| `Type` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) | no |  | The type of task. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets (either managed nodes or tags). Managed nodes are specified using `Key=instanceids,Values=<instanceid1>,<instanceid2>`. Tags are specified using `Key=<tag name>,Values=<tag value>`. |
| `TaskParameters` | map<string, [MaintenanceWindowTaskParameterValueExpression](shapes-2.md#maintenancewindowtaskparametervalueexpression)> | no | sensitive | The parameters that should be passed to the task when it is run.<br>Note:<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `Priority` | integer | no | range 0..; model default `0` | The priority of the task in the maintenance window. The lower the number, the higher the priority. Tasks that have the same priority are scheduled in parallel. |
| `LoggingInfo` | [LoggingInfo](shapes-2.md#logginginfo) | no |  | Information about an S3 bucket to write task-level logs to.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `ServiceRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM service role for Amazon Web Services Systems Manager to assume when running a maintenance window task. If you do not specify a service role ARN, Systems Manager uses a service-linked role in your account. If no appropriate service-linked role for Systems Manager exists in your account, it is created when you run `RegisterTaskWithMaintenanceWindow`.<br>However, for an improved security posture, we strongly recommend creating a custom policy and custom service role for running your maintenance window tasks. The policy can be crafted to provide only the permissions needed for your particular maintenance window tasks. For more information, see [Setting up Maintenance Windows](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-maintenance-permissions.html) in the in the Amazon Web Services Systems Manager User Guide. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets this task can be run for, in parallel.<br>Note:<br>Although this element is listed as "Required: No", a value can be omitted only when you are registering or updating a [targetless task](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) You must provide a value in all other cases.<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`. This value doesn't affect the running of your task. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors allowed before this task stops being scheduled.<br>Note:<br>Although this element is listed as "Required: No", a value can be omitted only when you are registering or updating a [targetless task](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) You must provide a value in all other cases.<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`. This value doesn't affect the running of your task. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The task name. |
| `Description` | string | no | length 1..128; sensitive | A description of the task. |
| `CutoffBehavior` | [MaintenanceWindowTaskCutoffBehavior](shapes-2.md#maintenancewindowtaskcutoffbehavior) | no |  | The specification for whether tasks should continue to run after the cutoff time specified in the maintenance windows is reached. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The details for the CloudWatch alarm applied to your maintenance window task. |

### Runbook

- Kind: structure
- Information about an Automation runbook used in a runbook workflow in Change Manager.<br>Note:<br>The Automation runbooks specified for the runbook workflow can't run until all required approvals for the change request have been received.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentName` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the Automation runbook used in a runbook workflow. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the Automation runbook used in a runbook workflow. |
| `Parameters` | map<string, list<string>> | no | length 1..200 | The key-value map of execution parameters, which were supplied when calling `StartChangeRequestExecution`. |
| `TargetParameterName` | string | no | length 1..50 | The name of the parameter used as the target resource for the rate-controlled runbook workflow. Required if you specify `Targets`. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | A key-value mapping to target resources that the runbook operation performs tasks on. Required if you specify `TargetParameterName`. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of runbook parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The `MaxConcurrency` value specified by the user when the operation started, indicating the maximum number of resources that the runbook operation can run on at the same time. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The `MaxErrors` value specified by the user when the execution started, indicating the maximum number of errors that can occur during the operation before the updates are stopped or rolled back. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | Information about the Amazon Web Services Regions and Amazon Web Services accounts targeted by the current Runbook operation. |

### StepExecution

- Kind: structure
- Detailed information about an the execution state of an Automation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepName` | string | no |  | The name of this execution step. |
| `Action` | string | no | pattern `^aws:[a-zA-Z]{3,40}$` | The action this step performs. The action determines the behavior of the step. |
| `TimeoutSeconds` | long | no |  | The timeout seconds of the step. |
| `OnFailure` | string | no |  | The action to take if the step fails. The default value is `Abort`. |
| `MaxAttempts` | integer | no |  | The maximum number of tries to run the action of the step. The default value is `1`. |
| `ExecutionStartTime` | timestamp | no |  | If a step has begun execution, this contains the time the step started. If the step is in Pending status, this field isn't populated. |
| `ExecutionEndTime` | timestamp | no |  | If a step has finished execution, this contains the time the execution ended. If the step hasn't yet concluded, this field isn't populated. |
| `StepStatus` | [AutomationExecutionStatus](shapes-1.md#automationexecutionstatus) | no |  | The execution status for this step. |
| `ResponseCode` | string | no |  | The response code returned by the execution of the step. |
| `Inputs` | map<string, string> | no |  | Fully-resolved values passed into the step before execution. |
| `Outputs` | map<string, list<string>> | no | length 1..200 | Returned values from the execution of the step. |
| `Response` | string | no |  | A message associated with the response code for an execution. |
| `FailureMessage` | string | no |  | If a step failed, this message explains why the execution failed. |
| `WarningMessage` | string | no |  | A message that describes a non-critical issue that occurred during the step execution. Present only if the step status includes a warning. |
| `FailureDetails` | [FailureDetails](shapes-1.md#failuredetails) | no |  | Information about the Automation failure. |
| `StepExecutionId` | string | no |  | The unique ID of a step execution. |
| `OverriddenParameters` | map<string, list<string>> | no | length 1..200 | A user-specified list of parameters to override when running a step. |
| `IsEnd` | boolean | no |  | The flag which can be used to end automation no matter whether the step succeeds or fails. |
| `NextStep` | string | no |  | The next step after the step succeeds. |
| `IsCritical` | boolean | no |  | The flag which can be used to help decide whether the failure of current step leads to the Automation failure. |
| `ValidNextSteps` | list<string> | no |  | Strategies used when step fails, we support Continue and Abort. Abort will fail the automation when the step fails. Continue will ignore the failure of current step and allow automation to run the next step. With conditional branching, we add step:stepName to support the automation to go to another specific step. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets for the step execution. |
| `TargetLocation` | [TargetLocation](shapes-4.md#targetlocation) | no |  | The combination of Amazon Web Services Regions and Amazon Web Services accounts targeted by the current Automation execution. |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | no | length 1..1 | The CloudWatch alarms that were invoked by the automation. |
| `ParentStepDetails` | [ParentStepDetails](shapes-3.md#parentstepdetails) | no |  | Information about the parent step. |

### Tag

- Kind: structure
- Metadata that you assign to your Amazon Web Services resources. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. In Amazon Web Services Systems Manager, you can apply tags to Systems Manager documents (SSM documents), managed nodes, maintenance windows, parameters, patch baselines, OpsItems, and OpsMetadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the tag. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag. |

### Target

- Kind: structure
- An array of search criteria that targets managed nodes using a key-value pair that you specify.<br>Note:<br>One or more targets must be specified for maintenance window Run Command-type tasks. Depending on the task, targets are optional for other maintenance window task types (Automation, Lambda, and Step Functions). For more information about running tasks that don't specify targets, see [Registering maintenance window tasks without targets](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) in the Amazon Web Services Systems Manager User Guide.<br>Supported formats include the following.<br>For all Systems Manager tools:<br>- `Key=tag-key,Values=tag-value-1,tag-value-2`<br>For Automation and Change Manager:<br>- `Key=tag:tag-key,Values=tag-value`<br>- `Key=ResourceGroup,Values=resource-group-name`<br>- `Key=ParameterValues,Values=value-1,value-2,value-3`<br>- To target all instances in the Amazon Web Services Region:<br>- `Key=AWS::EC2::Instance,Values=*`<br>- `Key=InstanceIds,Values=*`<br>- Automation only, to target Microsoft Azure or Google Cloud Platform (GCP) resources:<br>- `Key=CloudConnector,Values=cloud-connector-id`<br>- `Key=CloudConnector,Values={"CloudConnectorId":"cloud-connector-id","SsmManagedNodeFilter":"MANAGED","CloudProviderRegions":["eastus"]}`<br>Instead of `CloudConnector`, you can use `AzureCloudConnector` or `GcpCloudConnector` for a cloud connector to that provider. You must specify exactly one value. A cloud connector ID alone targets every running virtual machine (VM) in the cloud connector's scope. In the JSON value, `CloudConnectorId` is required, and the following optional keys narrow that scope:<br>- For both providers: `SsmManagedNodeFilter`, which filters VMs by whether they are Systems Manager managed nodes.<br>- For Microsoft Azure: `CloudProviderRegions`, `AzureSubscriptions`, `AzureResourceGroups`, `AzureTag`, `AzureVmPowerStates`, and `AzureResourceType`.<br>- For GCP: `Zones`, `GcpProjects`, `IncludesLabels`, `ExcludesLabels`, `GcpInstanceStates`, `OsPolicyComplianceFilter`, `OsPolicyOrchestratorName`, `OsPolicyOrchestratorId`, and `GcpAssetType`.<br>For descriptions, valid values, and defaults of these keys, see [Cloud Connector target reference](https://docs.aws.amazon.com/systems-manager/latest/userguide/automation-cloud-connector-target.html) in the Amazon Web Services Systems Manager User Guide.<br>For Run Command and Maintenance Windows:<br>- `Key=InstanceIds,Values=instance-id-1,instance-id-2,instance-id-3`<br>- `Key=tag:tag-key,Values=tag-value-1,tag-value-2`<br>- `Key=resource-groups:Name,Values=resource-group-name`<br>- Additionally, Maintenance Windows support targeting resource types:<br>- `Key=resource-groups:ResourceTypeFilters,Values=resource-type-1,resource-type-2`<br>For State Manager:<br>- `Key=InstanceIds,Values=instance-id-1,instance-id-2,instance-id-3`<br>- `Key=tag:tag-key,Values=tag-value-1,tag-value-2`<br>- To target all instances in the Amazon Web Services Region:<br>- `Key=InstanceIds,Values=*`<br>- For associations that run an Automation runbook, to target Microsoft Azure or Google Cloud Platform (GCP) resources:<br>- `Key=CloudConnector,Values=cloud-connector-id`<br>- `Key=CloudConnector,Values={"CloudConnectorId":"cloud-connector-id","SsmManagedNodeFilter":"UNMANAGED"}`<br>Supported JSON keys: `CloudConnectorId` (required), `SsmManagedNodeFilter`, and `CloudProviderRegions`.<br>For more information about how to send commands that target managed nodes using `Key,Value` parameters, see [Targeting multiple managed nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/send-commands-multiple.html#send-commands-targeting) in the Amazon Web Services Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..163; pattern `^[\p{L}\p{Z}\p{N}_.:/=\-@]*$\|resource-groups:ResourceTypeFilters\|resource-groups:Name$` | User-defined criteria for sending commands that target managed nodes that meet the criteria. |
| `Values` | list<string> | no | length 0..50 | User-defined criteria that maps to `Key`. For example, if you specified `tag:ServerRole`, you could specify `value:WebServer` to run a command on instances that include EC2 tags of `ServerRole,WebServer`.<br>Depending on the type of target, the maximum number of values for a key might be lower than the global maximum of 50. |

### TargetInUseException

- Kind: structure (error, client)
- You specified the `Safe` option for the DeregisterTargetFromMaintenanceWindow operation, but the target is still referenced in a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TargetLocation

- Kind: structure
- The combination of Amazon Web Services Regions and Amazon Web Services accounts targeted by the current Automation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accounts` | list<string> | no | length 1..50 | The Amazon Web Services accounts targeted by the current Automation execution. |
| `Regions` | list<string> | no | length 1..50 | The Amazon Web Services Regions targeted by the current Automation execution. |
| `TargetLocationMaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of Amazon Web Services Regions and Amazon Web Services accounts allowed to run the Automation concurrently. `TargetLocationMaxConcurrency` has a default value of 1. |
| `TargetLocationMaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors allowed before the system stops queueing additional Automation executions for the currently running Automation. `TargetLocationMaxErrors` has a default value of 0. |
| `ExecutionRoleName` | string | no | length 1..64; pattern `^[\w+=,.@/-]+$` | The Automation execution role used by the currently running Automation. If not specified, the default value is `AWS-SystemsManager-AutomationExecutionRole`. |
| `TargetLocationAlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |
| `IncludeChildOrganizationUnits` | boolean | no | model default `false` | Indicates whether to include child organizational units (OUs) that are children of the targeted OUs. The default is `false`. |
| `ExcludeAccounts` | list<string> | no | length 1..5000 | Amazon Web Services accounts or organizational units to exclude as expanded targets. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..1 | A list of key-value mappings to target resources. If you specify values for this data type, you must also specify a value for `TargetParameterName`.<br>This `Targets` parameter takes precedence over the `StartAutomationExecution:Targets` parameter if both are supplied. |
| `TargetsMaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run this task in parallel. This `TargetsMaxConcurrency` takes precedence over the `StartAutomationExecution:MaxConcurrency` parameter if both are supplied. |
| `TargetsMaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors that are allowed before the system stops running the automation on additional targets. This `TargetsMaxErrors` parameter takes precedence over the `StartAutomationExecution:MaxErrors` parameter if both are supplied. |

### TargetNotConnected

- Kind: structure (error, client)
- The specified target managed node for the session isn't fully configured for use with Session Manager. For more information, see [Setting up Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-getting-started.html) in the Amazon Web Services Systems Manager User Guide. This error is also returned if you attempt to start a session on a managed node that is located in a different account or Region

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TargetPreview

- Kind: structure
- Information about the resources that would be included in the actual runbook execution, if it were to be run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | model default `0` | The number of resources of a certain type included in an execution preview. |
| `TargetType` | string | no |  | A type of resource that was included in the execution preview. |

### TargetsSummary

- Kind: structure
- The number of targets in a rate control execution, and the status of the child executions that it started for those targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCount` | integer | no | model default `0` | The total number of targets in the rate control execution. |
| `StartedCount` | integer | no | model default `0` | The number of child executions that started. |
| `CompletedCount` | integer | no | model default `0` | The number of child executions that finished, whether they succeeded or failed. |
| `SuccessfulCount` | integer | no | model default `0` | The number of child executions that succeeded. |
| `FailedCount` | integer | no | model default `0` | The number of child executions that failed, timed out, or were canceled. |

### ThrottlingException

- Kind: structure (error, client)
- The request or operation couldn't be performed because the service is throttling requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `QuotaCode` | string | no |  | The quota code recognized by the Amazon Web Services Service Quotas service. |
| `ServiceCode` | string | no |  | The code for the Amazon Web Services service that owns the quota. |

### TooManyTagsError

- Kind: structure (error, client)
- The `Targets` parameter includes too many tags. Remove one or more tags and try the command again.

(no members)

### TooManyUpdates

- Kind: structure (error, client)
- There are concurrent updates for a resource that supports one update at a time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TotalSizeLimitExceededException

- Kind: structure (error, client)
- The size of inventory data has exceeded the total size limit for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedCalendarException

- Kind: structure (error, client)
- The calendar entry contained in the specified SSM document isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedFeatureRequiredException

- Kind: structure (error, client)
- Patching for applications released by Microsoft is only available on EC2 instances and advanced instances. To patch applications released by Microsoft on on-premises servers and VMs, you must enable advanced instances. For more information, see [Turning on the advanced-instances tier](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances-advanced.html) in the Amazon Web Services Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedInventoryItemContextException

- Kind: structure (error, client)
- The `Context` attribute that you specified for the `InventoryItem` isn't allowed for this inventory type. You can only use the `Context` attribute with inventory types like `AWS:ComplianceItem`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 1..100; pattern `^(AWS\|Custom):.*$` |  |
| `Message` | string | no |  |  |

### UnsupportedInventorySchemaVersionException

- Kind: structure (error, client)
- Inventory item type schema version has to match supported versions in the service. Check output of GetInventorySchema to see the available schema version for each type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedOperatingSystem

- Kind: structure (error, client)
- The operating systems you specified isn't supported, or the operation isn't supported for the operating system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedOperationException

- Kind: structure (error, client)
- This operation is not supported for the current account. You must first enable the Systems Manager integrated experience in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedParameterType

- Kind: structure (error, client)
- The parameter type isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedPlatformType

- Kind: structure (error, client)
- The document doesn't support the platform type of the given managed node IDs. For example, you sent an document for a Windows managed node to a Linux node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client)
- The request isn't valid. Verify that you entered valid contents for the command and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ReasonCode` | string | no |  | The reason code for the invalid request. |

### ValidationFinding

- Kind: structure
- A validation finding from a cloud connector validation check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ValidationFindingType](shapes-4.md#validationfindingtype) | no |  | The type of the validation finding. |
| `Code` | [ValidationFindingCode](shapes-4.md#validationfindingcode) | no |  | A code that identifies the specific validation finding. |
| `Message` | string | no |  | A message that describes the validation finding. |
| `ProviderMessage` | string | no |  | A message from the third-party cloud provider related to the validation finding. |
| `Scope` | [ValidationFindingScope](shapes-4.md#validationfindingscope) | no |  | The scope of the validation finding, identifying the specific resource affected. |

### ValidationFindingCode

- Kind: enum

| Value | Description |
|---|---|
| `TargetInaccessible` |  |
| `TargetUnusable` |  |
| `TargetMissingPermissions` |  |
| `TargetApiDisabled` |  |
| `TargetStateWarning` |  |
| `AwsRoleAssumptionFailed` |  |
| `WebIdentityTokenFailed` |  |
| `OutboundWebIdentityFederationDisabled` |  |
| `ProviderCredentialCreationFailed` |  |
| `TenantSummary` |  |
| `SubscriptionAccessible` |  |

### ValidationFindingScope

- Kind: structure
- Identifies the specific resource scope of a validation finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ValidationFindingScopeType](shapes-4.md#validationfindingscopetype) | no |  | The type of the resource scope. |
| `Id` | string | no |  | The ID of the resource within the scope. |

### ValidationFindingScopeType

- Kind: enum

| Value | Description |
|---|---|
| `azure:tenant` |  |
| `azure:subscription` |  |
| `gcp:organization` |  |
| `gcp:project` |  |

### ValidationFindingType

- Kind: enum

| Value | Description |
|---|---|
| `INFO` |  |
| `WARN` |  |
| `ERROR` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `Command`: the model description of `OutputS3Region` says "(Deprecated) You can no longer specify this parameter. The system ignores it. Instead, Systems Manager automatically determines the Amazon Web Services Region of the S3 bucket.".
- Deprecated: members of the data type `CreateAssociationBatchRequestEntry`: the model description of `InstanceId` says "InstanceId has been deprecated. To specify a managed node ID for an association, use the Targets parameter. Requests that include the parameter InstanceID with Systems Manager documents (SSM documents) that use schema version 2.0 or later will fail. In addition, if you use the parameter InstanceId, you can't use the parameters AssociationName, DocumentVersion, MaxErrors, MaxConcurrency, OutputLocation, or ScheduleExpression. To use these parameters, you must use the Targets parameter.".
- Mentions deprecation: members of the data type `DocumentDescription`: the model description of `Hash` says "Sha1 hashes have been deprecated."; the model description of `HashType` says "Sha1 hashes have been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: members of the data type `MaintenanceWindowTask`: the model description of `TaskParameters` says "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters."; the model description of `LoggingInfo` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".

## Related

- [README](README.md)
