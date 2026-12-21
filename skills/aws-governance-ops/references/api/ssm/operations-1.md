---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) operations (ssm) (part 1/3)

## Signature / Usage

Operations of `ssm` (sdkId `SSM`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddTagsToResource`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonSSM.AddTagsToResource
```

## Options / Props

### `AddTagsToResource`

- Adds or overwrites one or more tags for the specified resource. Tags are metadata that you can assign to your automations, documents, managed nodes, maintenance windows, Parameter Store parameters, and patch baselines. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. Each tag consists of a key and an optional value, both of which you define. For example, you could define a set of tags for your account's managed nodes that helps you track each node's owner and stack level. For example:<br>- `Key=Owner,Value=DbAdmin`<br>- `Key=Owner,Value=SysAdmin`<br>- `Key=Owner,Value=Dev`<br>- `Key=Stack,Value=Production`<br>- `Key=Stack,Value=Pre-Production`<br>- `Key=Stack,Value=Test`<br>Most resources can have a maximum of 50 tags. Automations can have a maximum of 5 tags.<br>We recommend that you devise a set of tag keys that meets your needs for each resource type. Using a consistent set of tag keys makes it easier for you to manage your resources. You can search and filter the resources based on the tags you add. Tags don't have any semantic meaning to and are interpreted strictly as a string of characters.<br>For more information about using tags with Amazon Elastic Compute Cloud (Amazon EC2) instances, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.AddTagsToResource`
- CLI: `aws ssm add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`

Request (`AddTagsToResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceTypeForTagging](shapes-3.md#resourcetypefortagging) | yes |  | Specifies the type of resource you are tagging.<br>Note:<br>The `ManagedInstance` type for this API operation is for on-premises managed nodes. You must specify the name of the managed node in the following format: `mi-ID_number`. For example, `mi-1a2b3c4d5e6f`. |
| `ResourceId` | string | yes |  | The resource ID you want to tag.<br>Use the ID of the resource. Here are some examples:<br>`MaintenanceWindow`: `mw-012345abcde`<br>`PatchBaseline`: `pb-012345abcde`<br>`Automation`: `example-c160-4567-8519-012345abcde`<br>`OpsMetadata` object: `ResourceID` for tagging is created from the Amazon Resource Name (ARN) for the object. Specifically, `ResourceID` is created from the strings that come after the word `opsmetadata` in the ARN. For example, an OpsMetadata object with an ARN of `arn:aws:ssm:us-east-2:1234567890:opsmetadata/aws/ssm/MyGroup/appmanager` has a `ResourceID` of either `aws/ssm/MyGroup/appmanager` or `/aws/ssm/MyGroup/appmanager`.<br>For the `Document` and `Parameter` values, use the name of the resource. If you're tagging a shared document, you must use the full ARN of the document.<br>`ManagedInstance`: `mi-012345abcde`<br>Note:<br>The `ManagedInstance` type for this API operation is only for on-premises managed nodes. You must specify the name of the managed node in the following format: `mi-ID_number`. For example, `mi-1a2b3c4d5e6f`. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | yes | length 0..1000 | One or more tags. The value parameter is required.<br>Important:<br>Don't enter personally identifiable information in this field. |

Response (`AddTagsToResourceResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`InvalidResourceType`](shapes-2.md#invalidresourcetype), [`TooManyTagsError`](shapes-4.md#toomanytagserror), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `AssociateOpsItemRelatedItem`

- Associates a related item to a Systems Manager OpsCenter OpsItem. For example, you can associate an Incident Manager incident or analysis with an OpsItem. Incident Manager and OpsCenter are tools in Amazon Web Services Systems Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.AssociateOpsItemRelatedItem`
- CLI: `aws ssm associate-ops-item-related-item`
- boto3: `associate_ops_item_related_item` (client `ssm`)
- IAM actions: `ssm:AssociateOpsItemRelatedItem`

Request (`AssociateOpsItemRelatedItemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | yes | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem to which you want to associate a resource as a related item. |
| `AssociationType` | string | yes |  | The type of association that you want to create between an OpsItem and a resource. OpsCenter supports `IsParentOf` and `RelatesTo` association types. |
| `ResourceType` | string | yes |  | The type of resource that you want to associate with an OpsItem. OpsCenter supports the following types:<br>`AWS::SSMIncidents::IncidentRecord`: an Incident Manager incident.<br>`AWS::SSM::Document`: a Systems Manager (SSM) document. |
| `ResourceUri` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Web Services resource that you want to associate with the OpsItem. |

Response (`AssociateOpsItemRelatedItemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationId` | string |  | The association ID. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemConflictException`](shapes-2.md#opsitemconflictexception), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception), [`OpsItemLimitExceededException`](shapes-2.md#opsitemlimitexceededexception), [`OpsItemNotFoundException`](shapes-2.md#opsitemnotfoundexception), [`OpsItemRelatedItemAlreadyExistsException`](shapes-2.md#opsitemrelateditemalreadyexistsexception)

### `CancelCommand`

- Attempts to cancel the command specified by the Command ID. There is no guarantee that the command will be terminated and the underlying process stopped.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CancelCommand`
- CLI: `aws ssm cancel-command`
- boto3: `cancel_command` (client `ssm`)
- IAM actions: `ssm:CancelCommand`

Request (`CancelCommandRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandId` | string | yes | length 36..36 | The ID of the command you want to cancel. |
| `InstanceIds` | list<string> | no | length 0..50 | (Optional) A list of managed node IDs on which you want to cancel the command. If not provided, the command is canceled on every node on which it was requested. |

Response (`CancelCommandResult`):

(no members)

Errors: [`DuplicateInstanceId`](shapes-1.md#duplicateinstanceid), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidCommandId`](shapes-1.md#invalidcommandid), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid)

### `CancelMaintenanceWindowExecution`

- Stops a maintenance window execution that is already in progress and cancels any tasks in the window that haven't already starting running. Tasks already in progress will continue to completion.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CancelMaintenanceWindowExecution`
- CLI: `aws ssm cancel-maintenance-window-execution`
- boto3: `cancel_maintenance_window_execution` (client `ssm`)
- IAM actions: `ssm:CancelMaintenanceWindowExecution`

Request (`CancelMaintenanceWindowExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution to stop. |

Response (`CancelMaintenanceWindowExecutionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutionId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution that has been stopped. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `CreateActivation`

- Generates an activation code and activation ID you can use to register your on-premises servers, edge devices, or virtual machine (VM) with Amazon Web Services Systems Manager. Registering these machines with Systems Manager makes it possible to manage them using Systems Manager tools. You use the activation code and ID when installing SSM Agent on machines in your hybrid environment. For more information about requirements for managing on-premises machines using Systems Manager, see [Using Amazon Web Services Systems Manager in hybrid and multicloud environments](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-hybrid-multicloud.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>Amazon Elastic Compute Cloud (Amazon EC2) instances, edge devices, and on-premises servers and VMs that are configured for Systems Manager are all called managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateActivation`
- CLI: `aws ssm create-activation`
- boto3: `create_activation` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateActivation`, `iam:PassRole`

Request (`CreateActivationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..256 | A user-defined description of the resource that you want to register with Systems Manager.<br>Important:<br>Don't enter personally identifiable information in this field. |
| `DefaultInstanceName` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the registered, managed node as it will appear in the Amazon Web Services Systems Manager console or when you use the Amazon Web Services command line tools to list Systems Manager resources.<br>Important:<br>Don't enter personally identifiable information in this field. |
| `IamRole` | string | yes | length 0..64 | The name of the Identity and Access Management (IAM) role that you want to assign to the managed node. This IAM role must provide AssumeRole permissions for the Amazon Web Services Systems Manager service principal `ssm.amazonaws.com`. For more information, see [Create the IAM service role required for Systems Manager in a hybrid and multicloud environments](https://docs.aws.amazon.com/systems-manager/latest/userguide/hybrid-multicloud-service-role.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>You can't specify an IAM service-linked role for this parameter. You must create a unique role. |
| `RegistrationLimit` | integer | no | range 1..1000 | Specify the maximum number of managed nodes you want to register. The default value is `1`. |
| `ExpirationDate` | timestamp | no |  | The date by which this activation request should expire, in timestamp format, such as "2024-07-07T00:00:00". You can specify a date up to 30 days in advance. If you don't provide an expiration date, the activation code expires in 24 hours. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag an activation to identify which servers or virtual machines (VMs) in your on-premises environment you intend to activate. In this case, you could specify the following key-value pairs:<br>- `Key=OS,Value=Windows`<br>- `Key=Environment,Value=Production`<br>Important:<br>When you install SSM Agent on your on-premises servers and VMs, you specify an activation ID and code. When you specify the activation ID and code, tags assigned to the activation are automatically applied to the on-premises servers or VMs.<br>You can't add tags to or delete tags from an existing activation. You can tag your on-premises servers, edge devices, and VMs after they connect to Systems Manager for the first time and are assigned a managed node ID. This means they are listed in the Amazon Web Services Systems Manager console with an ID that is prefixed with "mi-". For information about how to add tags to your managed nodes, see AddTagsToResource. For information about how to remove tags from your managed nodes, see RemoveTagsFromResource. |
| `RegistrationMetadata` | list<[RegistrationMetadataItem](shapes-3.md#registrationmetadataitem)> | no |  | Reserved for internal use. |

Response (`CreateActivationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActivationId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID number generated by the system when it processed the activation. The activation ID functions like a user name. |
| `ActivationCode` | string | length 20..250 | The code the system generates when it processes the activation. The activation code functions like a password to validate the activation ID. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameters`](shapes-2.md#invalidparameters)

### `CreateAssociation`

- A State Manager association defines the state that you want to maintain on your managed nodes. For example, an association can specify that anti-virus software must be installed and running on your managed nodes, or that certain ports must be closed. For static targets, the association specifies a schedule for when the configuration is reapplied. For dynamic targets, such as an Amazon Web Services resource group or an Amazon Web Services autoscaling group, State Manager, a tool in Amazon Web Services Systems Manager applies the configuration when new managed nodes are added to the group. The association also specifies actions to take when applying the configuration. For example, an association for anti-virus software might run once a day. If the software isn't installed, then State Manager installs it. If the software is installed, but the service isn't running, then the association might instruct State Manager to start the service.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateAssociation`
- CLI: `aws ssm create-association`
- boto3: `create_association` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateAssociation`, `iam:PassRole`

Request (`CreateAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM Command document or Automation runbook that contains the configuration information for the managed node.<br>You can specify Amazon Web Services-predefined documents, documents you created, or a document that is shared with you from another Amazon Web Services account.<br>For Systems Manager documents (SSM documents) that are shared with you from other Amazon Web Services accounts, you must specify the complete SSM document ARN, in the following format:<br>`arn:partition:ssm:region:account-id:document/document-name`<br>For example:<br>`arn:aws:ssm:us-east-2:12345678912:document/My-Shared-Document`<br>For Amazon Web Services-predefined documents and SSM documents you created in your account, you only need to specify the document name. For example, `AWS-ApplyPatchBaseline` or `My-Document`. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version you want to associate with the targets. Can be a specific version or the default version.<br>Important:<br>State Manager doesn't support running associations that use a new version of a document if that document is shared from another account. State Manager always runs the `default` version of a document if shared from another account, even though the Systems Manager console shows that a new version was processed. If you want to run an association using a new version of a document shared form another account, you must set the document version to `default`. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID.<br>Note:<br>`InstanceId` has been deprecated. To specify a managed node ID for an association, use the `Targets` parameter. Requests that include the parameter `InstanceID` with Systems Manager documents (SSM documents) that use schema version 2.0 or later will fail. In addition, if you use the parameter `InstanceId`, you can't use the parameters `AssociationName`, `DocumentVersion`, `MaxErrors`, `MaxConcurrency`, `OutputLocation`, or `ScheduleExpression`. To use these parameters, you must use the `Targets` parameter. |
| `Parameters` | map<string, list<string>> | no | sensitive | The parameters for the runtime configuration of the document. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets for the association. You can target managed nodes by using tags, Amazon Web Services resource groups, all managed nodes in an Amazon Web Services account, or individual managed node IDs. You can target all managed nodes in an Amazon Web Services account by specifying the `InstanceIds` key with a value of `*`. For more information about choosing targets for an association, see [Understanding targets and rate controls in State Manager associations](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-state-manager-targets-and-rate-controls.html) in the Amazon Web Services Systems Manager User Guide. |
| `ScheduleExpression` | string | no | length 1..256 | A cron expression when the association will be applied to the targets. |
| `OutputLocation` | [InstanceAssociationOutputLocation](shapes-3.md#instanceassociationoutputlocation) | no |  | An Amazon Simple Storage Service (Amazon S3) bucket where you want to store the output details of the request. |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | Specify a descriptive name for the association. |
| `AutomationTargetParameterName` | string | no | length 1..50 | Choose the parameter that will define how your automation will branch out. This target is required for associations that use an Automation runbook and target resources by using rate controls. Automation is a tool in Amazon Web Services Systems Manager. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The number of errors that are allowed before the system stops sending requests to run the association on additional targets. You can specify either an absolute number of errors, for example 10, or a percentage of the target set, for example 10%. If you specify 3, for example, the system stops sending requests when the fourth error is received. If you specify 0, then the system stops sending requests after the first error is returned. If you run an association on 50 managed nodes and set `MaxError` to 10%, then the system stops sending the request when the sixth error is received.<br>Executions that are already running an association when `MaxErrors` is reached are allowed to complete, but some of these executions may fail as well. If you need to ensure that there won't be more than max-errors failed executions, set `MaxConcurrency` to 1 so that executions proceed one at a time. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run the association at the same time. You can specify a number, for example 10, or a percentage of the target set, for example 10%. The default value is 100%, which means all targets run the association at the same time.<br>If a new managed node starts and attempts to run an association while Systems Manager is running `MaxConcurrency` associations, the association is allowed to run. During the next association interval, the new managed node will process its association within the limit specified for `MaxConcurrency`. |
| `ComplianceSeverity` | [AssociationComplianceSeverity](shapes-1.md#associationcomplianceseverity) | no |  | The severity level to assign to the association. |
| `SyncCompliance` | [AssociationSyncCompliance](shapes-1.md#associationsynccompliance) | no |  | The mode for generating association compliance. You can specify `AUTO` or `MANUAL`. In `AUTO` mode, the system uses the status of the association execution to determine the compliance status. If the association execution runs successfully, then the association is `COMPLIANT`. If the association execution doesn't run successfully, the association is `NON-COMPLIANT`.<br>In `MANUAL` mode, you must specify the `AssociationId` as a parameter for the PutComplianceItems API operation. In this case, compliance data isn't managed by State Manager. It is managed by your direct call to the PutComplianceItems API operation.<br>By default, all associations use `AUTO` mode. |
| `ApplyOnlyAtCronInterval` | boolean | no | model default `false` | By default, when you create a new association, the system runs it immediately after it is created and then according to the schedule you specified and when target changes are detected. Specify `true` for `ApplyOnlyAtCronInterval`if you want the association to run only according to the schedule you specified.<br>For more information, see [Understanding when associations are applied to resources](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-about.html#state-manager-about-scheduling) and [>About target updates with Automation runbooks](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-about.html#runbook-target-updates) in the Amazon Web Services Systems Manager User Guide.<br>This parameter isn't supported for rate expressions. |
| `CalendarNames` | list<string> | no |  | The names of Amazon Resource Names (ARNs) of the Change Calendar type documents you want to gate your associations under. The associations only run when that change calendar is open. For more information, see [Amazon Web Services Systems Manager Change Calendar](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-change-calendar) in the Amazon Web Services Systems Manager User Guide. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | A location is a combination of Amazon Web Services Regions and Amazon Web Services accounts where you want to run the association. Use this action to create an association in multiple Regions and multiple accounts.<br>Note:<br>The `TargetLocationAlarmConfiguration` parameter is not supported by State Manager. |
| `ScheduleOffset` | integer | no | range 1..6 | Number of days to wait after the scheduled day to run an association. For example, if you specified a cron schedule of `cron(0 0 ? * THU#2 *)`, you could specify an offset of 3 to run the association each Sunday after the second Thursday of the month. For more information about cron schedules for associations, see [Reference: Cron and rate expressions for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/reference-cron-and-rate-expressions.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>To use offsets, you must specify the `ApplyOnlyAtCronInterval` parameter. This option tells the system not to run an association immediately after you create it. |
| `Duration` | integer | no | range 1..24 | The number of hours the association can run before it is canceled. Duration applies to associations that are currently running, and any pending and in progress commands on all targets. If a target was taken offline for the association to run, it is made available again immediately, without a reboot.<br>The `Duration` parameter applies only when both these conditions are true:<br>- The association for which you specify a duration is cancelable according to the parameters of the SSM command document or Automation runbook associated with this execution.<br>- The command specifies the `[ApplyOnlyAtCronInterval](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_CreateAssociation.html#systemsmanager-CreateAssociation-request-ApplyOnlyAtCronInterval)` parameter, which means that the association doesn't run immediately after it is created, but only according to the specified schedule. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Adds or overwrites one or more tags for a State Manager association. Tags are metadata that you can assign to your Amazon Web Services resources. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. Each tag consists of a key and an optional value, both of which you define. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |
| `AssociationDispatchAssumeRole` | string | no | length 1..512; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | A role used by association to take actions on your behalf. State Manager will assume this role and call required APIs when dispatching configurations to nodes. If not specified, [service-linked role for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/using-service-linked-roles.html) will be used by default.<br>Note:<br>It is recommended that you define a custom IAM role so that you have full control of the permissions that State Manager has when taking actions on your behalf.<br>Service-linked role support in State Manager is being phased out. Associations relying on service-linked role may require updates in the future to continue functioning properly. |

Response (`CreateAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationDescription` | [AssociationDescription](shapes-4.md#associationdescription) |  | Information about the association. |

Errors: [`AssociationAlreadyExists`](shapes-1.md#associationalreadyexists), [`AssociationLimitExceeded`](shapes-1.md#associationlimitexceeded), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidOutputLocation`](shapes-2.md#invalidoutputlocation), [`InvalidParameters`](shapes-2.md#invalidparameters), [`InvalidSchedule`](shapes-2.md#invalidschedule), [`InvalidTag`](shapes-2.md#invalidtag), [`InvalidTarget`](shapes-2.md#invalidtarget), [`InvalidTargetMaps`](shapes-2.md#invalidtargetmaps), [`UnsupportedPlatformType`](shapes-4.md#unsupportedplatformtype)

### `CreateAssociationBatch`

- Associates the specified Amazon Web Services Systems Manager document (SSM document) with the specified managed nodes or targets.<br>When you associate a document with one or more managed nodes using IDs or tags, Amazon Web Services Systems Manager Agent (SSM Agent) running on the managed node processes the document and configures the node as specified.<br>If you associate a document with a managed node that already has an associated document, the system returns the AssociationAlreadyExists exception.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateAssociationBatch`
- CLI: `aws ssm create-association-batch`
- boto3: `create_association_batch` (client `ssm`)
- IAM actions: `ssm:CreateAssociation`, `ssm:CreateAssociationBatch`, `iam:PassRole`

Request (`CreateAssociationBatchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entries` | list<[CreateAssociationBatchRequestEntry](shapes-4.md#createassociationbatchrequestentry)> | yes | length 1.. | One or more associations. |
| `AssociationDispatchAssumeRole` | string | no | length 1..512; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | A role used by association to take actions on your behalf. State Manager will assume this role and call required APIs when dispatching configurations to nodes. If not specified, [service-linked role for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/using-service-linked-roles.html) will be used by default.<br>Note:<br>It is recommended that you define a custom IAM role so that you have full control of the permissions that State Manager has when taking actions on your behalf.<br>Service-linked role support in State Manager is being phased out. Associations relying on service-linked role may require updates in the future to continue functioning properly. |

Response (`CreateAssociationBatchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[AssociationDescription](shapes-4.md#associationdescription)> |  | Information about the associations that succeeded. |
| `Failed` | list<[FailedCreateAssociation](shapes-4.md#failedcreateassociation)> |  | Information about the associations that failed. |

Errors: [`AssociationLimitExceeded`](shapes-1.md#associationlimitexceeded), [`DuplicateInstanceId`](shapes-1.md#duplicateinstanceid), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidOutputLocation`](shapes-2.md#invalidoutputlocation), [`InvalidParameters`](shapes-2.md#invalidparameters), [`InvalidSchedule`](shapes-2.md#invalidschedule), [`InvalidTarget`](shapes-2.md#invalidtarget), [`InvalidTargetMaps`](shapes-2.md#invalidtargetmaps), [`UnsupportedPlatformType`](shapes-4.md#unsupportedplatformtype)

### `CreateCloudConnector`

- Creates a cloud connector that establishes a connection between Systems Manager and a third-party cloud environment.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateCloudConnector`
- CLI: `aws ssm create-cloud-connector`
- boto3: `create_cloud_connector` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateCloudConnector`, `iam:PassRole`

Request (`CreateCloudConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayName` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | A friendly name for the cloud connector. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z0-9-]*:iam::\d{12}:role\/[\w-\/.@+=,]{1,1017}$` | The Amazon Resource Name (ARN) of the IAM role that the cloud connector uses to communicate with the third-party cloud environment. |
| `Description` | string | no | length 0..1024; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | A description for the cloud connector. |
| `Configuration` | [CloudConnectorConfiguration](shapes-1.md#cloudconnectorconfiguration) | yes |  | The configuration details for connecting to the third-party cloud environment. |
| `ConfigConnectorArn` | string | no | length 1..512; pattern `^arn:aws(-cn\|-us-gov)?:config:([^:]+):\d{12}:connector/.+$` | The ARN of the Amazon Web Services Config connector to associate with this cloud connector. If you omit it, the cloud connector is created without Amazon Web Services Config integration. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. |

Response (`CreateCloudConnectorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CloudConnectorId` | string | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector that was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception)

### `CreateDocument`

- Creates a Amazon Web Services Systems Manager (SSM document). An SSM document defines the actions that Systems Manager performs on your managed nodes. For more information about SSM documents, including information about supported schemas, features, and syntax, see [Amazon Web Services Systems Manager Documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateDocument`
- CLI: `aws ssm create-document`
- boto3: `create_document` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateDocument`, `ssm:GetDocument`, `iam:PassRole`

Request (`CreateDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | yes | length 1.. | The content for the new SSM document in JSON or YAML format. The content of the document must not exceed 64KB. This quota also includes the content specified for input parameters at runtime. We recommend storing the contents for your new document in an external JSON or YAML file and referencing the file in a command.<br>For examples, see the following topics in the Amazon Web Services Systems Manager User Guide.<br>- [Create an SSM document (console)](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents-using.html#create-ssm-console)<br>- [Create an SSM document (command line)](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents-using.html#create-ssm-document-cli)<br>- [Create an SSM document (API)](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents-using.html#create-ssm-document-api) |
| `Requires` | list<[DocumentRequires](shapes-1.md#documentrequires)> | no | length 1.. | A list of SSM documents required by a document. This parameter is used exclusively by AppConfig. When a user creates an AppConfig configuration in an SSM document, the user must also specify a required document for validation purposes. In this case, an `ApplicationConfiguration` document requires an `ApplicationConfigurationSchema` document for validation purposes. For more information, see [What is AppConfig?](https://docs.aws.amazon.com/appconfig/latest/userguide/what-is-appconfig.html) in the AppConfig User Guide. |
| `Attachments` | list<[AttachmentsSource](shapes-1.md#attachmentssource)> | no | length 0..20 | A list of key-value pairs that describe attachments to a version of a document. |
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | A name for the SSM document.<br>Important:<br>You can't use the following strings as document name prefixes. These are reserved by Amazon Web Services for use as document name prefixes:<br>- `aws`<br>- `amazon`<br>- `amzn`<br>- `AWSEC2`<br>- `AWSConfigRemediation`<br>- `AWSSupport` |
| `DisplayName` | string | no | length 0..1024; pattern `^[\w\.\-\:\/ ]*$` | An optional field where you can specify a friendly name for the SSM document. This value can differ for each version of the document. You can update this value at a later time using the UpdateDocument operation. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | An optional field specifying the version of the artifact you are creating with the document. For example, `Release12.1`. This value is unique across all versions of a document, and can't be changed. |
| `DocumentType` | [DocumentType](shapes-1.md#documenttype) | no |  | The type of document to create.<br>Note:<br>The `DeploymentStrategy` document type is an internal-use-only document type reserved for AppConfig. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | no |  | Specify the document format for the request. The document format can be JSON, YAML, or TEXT. JSON is the default format. |
| `TargetType` | string | no | length 0..200; pattern `^\/[\w\.\-\:\/]*$` | Specify a target type to define the kinds of resources the document can run on. For example, to run a document on EC2 instances, specify the following value: `/AWS::EC2::Instance`. If you specify a value of '/' the document can run on all types of resources. If you don't specify a value, the document can't run on any resources. For a list of valid resource types, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag an SSM document to identify the types of targets or the environment where it will run. In this case, you could specify the following key-value pairs:<br>- `Key=OS,Value=Windows`<br>- `Key=Environment,Value=Production`<br>Note:<br>To add tags to an existing SSM document, use the AddTagsToResource operation. |
| `CloudProviders` | list<[CloudProvider](shapes-1.md#cloudprovider)> | no | length 1..10 | The cloud providers that the document can run against. Valid values include the following:<br>- `AWS` - The document runs against Amazon Web Services resources.<br>- `Azure` - The document runs against Microsoft Azure resources.<br>- `GCP` - The document runs against Google Cloud resources.<br>If you don't specify a value, the default is `AWS`. |

Response (`CreateDocumentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentDescription` | [DocumentDescription](shapes-4.md#documentdescription) |  | Information about the SSM document. |

Errors: [`DocumentAlreadyExists`](shapes-1.md#documentalreadyexists), [`DocumentLimitExceeded`](shapes-1.md#documentlimitexceeded), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocumentContent`](shapes-2.md#invaliddocumentcontent), [`InvalidDocumentSchemaVersion`](shapes-2.md#invaliddocumentschemaversion), [`MaxDocumentSizeExceeded`](shapes-2.md#maxdocumentsizeexceeded), [`NoLongerSupportedException`](shapes-2.md#nolongersupportedexception), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `CreateMaintenanceWindow`

- Creates a new maintenance window.<br>Note:<br>The value you specify for `Duration` determines the specific end time for the maintenance window based on the time it begins. No maintenance window tasks are permitted to start after the resulting endtime minus the number of hours you specify for `Cutoff`. For example, if the maintenance window starts at 3 PM, the duration is three hours, and the value you specify for `Cutoff` is one hour, no maintenance window tasks can start after 5 PM.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateMaintenanceWindow`
- CLI: `aws ssm create-maintenance-window`
- boto3: `create_maintenance_window` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateMaintenanceWindow`

Request (`CreateMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window. |
| `Description` | string | no | length 1..128; sensitive | An optional description for the maintenance window. We recommend specifying a description to help you organize your maintenance windows. |
| `StartDate` | string | no |  | The date and time, in ISO-8601 Extended format, for when you want the maintenance window to become active. `StartDate` allows you to delay activation of the maintenance window until the specified future date.<br>Note:<br>When using a rate schedule, if you provide a start date that occurs in the past, the current date and time are used as the start date. |
| `EndDate` | string | no |  | The date and time, in ISO-8601 Extended format, for when you want the maintenance window to become inactive. `EndDate` allows you to set a date and time in the future when the maintenance window will no longer run. |
| `Schedule` | string | yes | length 1..256 | The schedule of the maintenance window in the form of a cron or rate expression. |
| `ScheduleTimezone` | string | no |  | The time zone that the scheduled maintenance window executions are based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the [Time Zone Database](https://www.iana.org/time-zones) on the IANA website. |
| `ScheduleOffset` | integer | no | range 1..6 | The number of days to wait after the date and time specified by a cron expression before running the maintenance window.<br>For example, the following cron expression schedules a maintenance window to run on the third Tuesday of every month at 11:30 PM.<br>`cron(30 23 ? * TUE#3 *)`<br>If the schedule offset is `2`, the maintenance window won't run until two days later. |
| `Duration` | integer | yes | range 1..24 | The duration of the maintenance window in hours. |
| `Cutoff` | integer | yes | range 0..23; model default `0` | The number of hours before the end of the maintenance window that Amazon Web Services Systems Manager stops scheduling new tasks for execution. |
| `AllowUnassociatedTargets` | boolean | yes | model default `false` | Enables a maintenance window task to run on managed nodes, even if you haven't registered those nodes as targets. If enabled, then you must specify the unregistered managed nodes (by node ID) when you register a task with the maintenance window.<br>If you don't enable this option, then you must specify previously-registered targets when you register a task with the maintenance window. |
| `ClientToken` | string | no | length 1..64 | User-provided idempotency token. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag a maintenance window to identify the type of tasks it will run, the types of targets, and the environment it will run in. In this case, you could specify the following key-value pairs:<br>- `Key=TaskType,Value=AgentUpdate`<br>- `Key=OS,Value=Windows`<br>- `Key=Environment,Value=Production`<br>Note:<br>To add tags to an existing maintenance window, use the AddTagsToResource operation. |

Response (`CreateMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the created maintenance window. |

Errors: [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception)

### `CreateOpsItem`

- Creates a new OpsItem. You must have permission in Identity and Access Management (IAM) to create a new OpsItem. For more information, see [Set up OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-setup.html) in the Amazon Web Services Systems Manager User Guide.<br>Operations engineers and IT professionals use Amazon Web Services Systems Manager OpsCenter to view, investigate, and remediate operational issues impacting the performance and health of their Amazon Web Services resources. For more information, see [Amazon Web Services Systems Manager OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateOpsItem`
- CLI: `aws ssm create-ops-item`
- boto3: `create_ops_item` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateOpsItem`

Request (`CreateOpsItemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | yes | length 1..2048; pattern `^[\s\S]*\S[\s\S]*$` | User-defined text that contains information about the OpsItem, in Markdown format.<br>Note:<br>Provide enough information so that users viewing this OpsItem for the first time understand the issue. |
| `OpsItemType` | string | no |  | The type of OpsItem to create. Systems Manager supports the following types of OpsItems:<br>- `/aws/issue`<br>This type of OpsItem is used for default OpsItems created by OpsCenter.<br>- `/aws/insight`<br>This type of OpsItem is used by OpsCenter for aggregating and reporting on duplicate OpsItems.<br>- `/aws/changerequest`<br>This type of OpsItem is used by Change Manager for reviewing and approving or rejecting change requests.<br>Important:<br>Amazon Web Services Systems Manager Change Manager is no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see [Amazon Web Services Systems Manager Change Manager availability change](https://docs.aws.amazon.com/systems-manager/latest/userguide/change-manager-availability-change.html). |
| `OperationalData` | map<string, [OpsItemDataValue](shapes-2.md#opsitemdatavalue)> | no |  | Operational data is custom data that provides useful reference details about the OpsItem. For example, you can specify log files, error strings, license keys, troubleshooting tips, or other relevant data. You enter operational data as key-value pairs. The key has a maximum length of 128 characters. The value has a maximum size of 20 KB.<br>Important:<br>Operational data keys can't begin with the following: `amazon`, `aws`, `amzn`, `ssm`, `/amazon`, `/aws`, `/amzn`, `/ssm`.<br>You can choose to make the data searchable by other users in the account or you can restrict search access. Searchable data means that all users with access to the OpsItem Overview page (as provided by the DescribeOpsItems API operation) can view and search on the specified data. Operational data that isn't searchable is only viewable by users who have access to the OpsItem (as provided by the GetOpsItem API operation).<br>Use the `/aws/resources` key in OperationalData to specify a related resource in the request. Use the `/aws/automations` key in OperationalData to associate an Automation runbook with the OpsItem. To view Amazon Web Services CLI example commands that use these keys, see [Create OpsItems manually](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-manually-create-OpsItems.html) in the Amazon Web Services Systems Manager User Guide. |
| `Notifications` | list<[OpsItemNotification](shapes-2.md#opsitemnotification)> | no |  | The Amazon Resource Name (ARN) of an SNS topic where notifications are sent when this OpsItem is edited or changed. |
| `Priority` | integer | no | range 1..5 | The importance of this OpsItem in relation to other OpsItems in the system. |
| `RelatedOpsItems` | list<[RelatedOpsItem](shapes-3.md#relatedopsitem)> | no |  | One or more OpsItems that share something in common with the current OpsItems. For example, related OpsItems can include OpsItems with similar error messages, impacted resources, or statuses for the impacted resource. |
| `Source` | string | yes | length 1..128; pattern `^(?!\s*$).+$` | The origin of the OpsItem, such as Amazon EC2 or Systems Manager.<br>Note:<br>The source name can't contain the following strings: `aws`, `amazon`, and `amzn`. |
| `Title` | string | yes | length 1..1024; pattern `^(?!\s*$).+$` | A short heading that describes the nature of the OpsItem and the impacted resource. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource.<br>Tags use a key-value pair. For example:<br>`Key=Department,Value=Finance`<br>Important:<br>To add tags to a new OpsItem, a user must have IAM permissions for both the `ssm:CreateOpsItems` operation and the `ssm:AddTagsToResource` operation. To add tags to an existing OpsItem, use the AddTagsToResource operation. |
| `Category` | string | no | length 1..64; pattern `^(?!\s*$).+$` | Specify a category to assign to an OpsItem. |
| `Severity` | string | no | length 1..64; pattern `^(?!\s*$).+$` | Specify a severity to assign to an OpsItem. |
| `ActualStartTime` | timestamp | no |  | The time a runbook workflow started. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `ActualEndTime` | timestamp | no |  | The time a runbook workflow ended. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `PlannedStartTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to start. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `PlannedEndTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to end. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The target Amazon Web Services account where you want to create an OpsItem. To make this call, your account must be configured to work with OpsItems across accounts. For more information, see [Set up OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-setup.html) in the Amazon Web Services Systems Manager User Guide. |

Response (`CreateOpsItemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpsItemId` | string |  | The ID of the OpsItem. |
| `OpsItemArn` | string | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[0-9]{12}:opsitem` | The OpsItem Amazon Resource Name (ARN). |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemAccessDeniedException`](shapes-2.md#opsitemaccessdeniedexception), [`OpsItemAlreadyExistsException`](shapes-2.md#opsitemalreadyexistsexception), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception), [`OpsItemLimitExceededException`](shapes-2.md#opsitemlimitexceededexception)

### `CreateOpsMetadata`

- If you create a new application in Application Manager, Amazon Web Services Systems Manager calls this API operation to specify information about the new application, including the application type.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateOpsMetadata`
- CLI: `aws ssm create-ops-metadata`
- boto3: `create_ops_metadata` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreateOpsMetadata`

Request (`CreateOpsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..1024; pattern `^(?!\s*$).+$` | A resource ID for a new Application Manager application. |
| `Metadata` | map<string, [MetadataValue](shapes-2.md#metadatavalue)> | no | length 1..5 | Metadata for a new Application Manager application. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. You can specify a maximum of five tags for an OpsMetadata object. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag an OpsMetadata object to identify an environment or target Amazon Web Services Region. In this case, you could specify the following key-value pairs:<br>- `Key=Environment,Value=Production`<br>- `Key=Region,Value=us-east-2` |

Response (`CreateOpsMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpsMetadataArn` | string | length 1..1011; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:opsmetadata\/([a-zA-Z0-9-_\.\/]*)$` | The Amazon Resource Name (ARN) of the OpsMetadata Object or blob created by the call. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsMetadataAlreadyExistsException`](shapes-2.md#opsmetadataalreadyexistsexception), [`OpsMetadataInvalidArgumentException`](shapes-2.md#opsmetadatainvalidargumentexception), [`OpsMetadataLimitExceededException`](shapes-2.md#opsmetadatalimitexceededexception), [`OpsMetadataTooManyUpdatesException`](shapes-3.md#opsmetadatatoomanyupdatesexception)

### `CreatePatchBaseline`

- Creates a patch baseline.<br>Note:<br>For information about valid key-value pairs in `PatchFilters` for each supported operating system type, see PatchFilter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreatePatchBaseline`
- CLI: `aws ssm create-patch-baseline`
- boto3: `create_patch_baseline` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:CreatePatchBaseline`

Request (`CreatePatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) | no |  | Defines the operating system the patch baseline applies to. The default value is `WINDOWS`. |
| `Name` | string | yes | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the patch baseline. |
| `GlobalFilters` | [PatchFilterGroup](shapes-3.md#patchfiltergroup) | no |  | A set of global filters used to include patches in the baseline.<br>Important:<br>The `GlobalFilters` parameter can be configured only by using the CLI or an Amazon Web Services SDK. It can't be configured from the Patch Manager console, and its value isn't displayed in the console. |
| `ApprovalRules` | [PatchRuleGroup](shapes-3.md#patchrulegroup) | no |  | A set of rules used to include patches in the baseline. |
| `ApprovedPatches` | list<string> | no | length 0..50 | A list of explicitly approved patches for the baseline.<br>For information about accepted formats for lists of approved patches and rejected patches, see [Package name formats for approved and rejected patch lists](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-approved-rejected-package-name-formats.html) in the Amazon Web Services Systems Manager User Guide. |
| `ApprovedPatchesComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) | no |  | Defines the compliance level for approved patches. When an approved patch is reported as missing, this value describes the severity of the compliance violation. The default value is `UNSPECIFIED`. |
| `ApprovedPatchesEnableNonSecurity` | boolean | no |  | Indicates whether the list of approved patches includes non-security updates that should be applied to the managed nodes. The default value is `false`. Applies to Linux managed nodes only. |
| `RejectedPatches` | list<string> | no | length 0..50 | A list of explicitly rejected patches for the baseline.<br>For information about accepted formats for lists of approved patches and rejected patches, see [Package name formats for approved and rejected patch lists](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-approved-rejected-package-name-formats.html) in the Amazon Web Services Systems Manager User Guide. |
| `RejectedPatchesAction` | [PatchAction](shapes-3.md#patchaction) | no |  | The action for Patch Manager to take on patches included in the `RejectedPackages` list.<br>ALLOW_AS_DEPENDENCY<br>Linux and macOS: A package in the rejected patches list is installed only if it is a dependency of another package. It is considered compliant with the patch baseline, and its status is reported as `INSTALLED_OTHER`. This is the default action if no option is specified.<br>Windows Server: Windows Server doesn't support the concept of package dependencies. If a package in the rejected patches list and already installed on the node, its status is reported as `INSTALLED_OTHER`. Any package not already installed on the node is skipped. This is the default action if no option is specified.<br>BLOCK<br>All OSs: Packages in the rejected patches list, and packages that include them as dependencies, aren't installed by Patch Manager under any circumstances.<br>State value assignment for patch compliance:<br>- If a package was installed before it was added to the rejected patches list, or is installed outside of Patch Manager afterward, it's considered noncompliant with the patch baseline and its status is reported as `INSTALLED_REJECTED`.<br>- If an update attempts to install a dependency package that is now rejected by the baseline, when previous versions of the package were not rejected, the package being updated is reported as `MISSING` for `SCAN` operations and as `FAILED` for `INSTALL` operations. |
| `Description` | string | no | length 1..1024 | A description of the patch baseline. |
| `Sources` | list<[PatchSource](shapes-3.md#patchsource)> | no | length 0..20 | Information about the patches to use to update the managed nodes, including target operating systems and source repositories. Applies to Linux managed nodes only. |
| `AvailableSecurityUpdatesComplianceStatus` | [PatchComplianceStatus](shapes-3.md#patchcompliancestatus) | no |  | Indicates the status you want to assign to security patches that are available but not approved because they don't meet the installation criteria specified in the patch baseline.<br>Example scenario: Security patches that you might want installed can be skipped if you have specified a long period to wait after a patch is released before installation. If an update to the patch is released during your specified waiting period, the waiting period for installing the patch starts over. If the waiting period is too long, multiple versions of the patch could be released but never installed.<br>Supported for Windows Server managed nodes only. |
| `ClientToken` | string | no | length 1..64 | User-provided idempotency token. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag a patch baseline to identify the severity level of patches it specifies and the operating system family it applies to. In this case, you could specify the following key-value pairs:<br>- `Key=PatchSeverity,Value=Critical`<br>- `Key=OS,Value=Windows`<br>Note:<br>To add tags to an existing patch baseline, use the AddTagsToResource operation. |

Response (`CreatePatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the created patch baseline. |

Errors: [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception)

### `CreateResourceDataSync`

- A resource data sync helps you view data from multiple sources in a single location. Amazon Web Services Systems Manager offers two types of resource data sync: `SyncToDestination` and `SyncFromSource`.<br>You can configure Systems Manager Inventory to use the `SyncToDestination` type to synchronize Inventory data from multiple Amazon Web Services Regions to a single Amazon Simple Storage Service (Amazon S3) bucket. For more information, see [Creating a resource data sync for Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-create-resource-data-sync.html) in the Amazon Web Services Systems Manager User Guide.<br>You can configure Systems Manager Explorer to use the `SyncFromSource` type to synchronize operational work items (OpsItems) and operational data (OpsData) from multiple Amazon Web Services Regions to a single Amazon S3 bucket. This type can synchronize OpsItems and OpsData from multiple Amazon Web Services accounts and Amazon Web Services Regions or `EntireOrganization` by using Organizations. For more information, see [Setting up Systems Manager Explorer to display data from multiple accounts and Regions](https://docs.aws.amazon.com/systems-manager/latest/userguide/Explorer-resource-data-sync.html) in the Amazon Web Services Systems Manager User Guide.<br>A resource data sync is an asynchronous operation that returns immediately. After a successful initial sync is completed, the system continuously syncs data. To check the status of a sync, use the ListResourceDataSync.<br>Note:<br>By default, data isn't encrypted in Amazon S3. We strongly recommend that you enable encryption in Amazon S3 to ensure secure data storage. We also recommend that you secure access to the Amazon S3 bucket by creating a restrictive bucket policy.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.CreateResourceDataSync`
- CLI: `aws ssm create-resource-data-sync`
- boto3: `create_resource_data_sync` (client `ssm`)
- IAM actions: `ssm:CreateResourceDataSync`

Request (`CreateResourceDataSyncRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | yes | length 1..64 | A name for the configuration. |
| `S3Destination` | [ResourceDataSyncS3Destination](shapes-3.md#resourcedatasyncs3destination) | no |  | Amazon S3 configuration details for the sync. This parameter is required if the `SyncType` value is SyncToDestination. |
| `SyncType` | string | no | length 1..64 | Specify `SyncToDestination` to create a resource data sync that synchronizes data to an S3 bucket for Inventory. If you specify `SyncToDestination`, you must provide a value for `S3Destination`. Specify `SyncFromSource` to synchronize data from a single account and multiple Regions, or multiple Amazon Web Services accounts and Amazon Web Services Regions, as listed in Organizations for Explorer. If you specify `SyncFromSource`, you must provide a value for `SyncSource`. The default value is `SyncToDestination`. |
| `SyncSource` | [ResourceDataSyncSource](shapes-3.md#resourcedatasyncsource) | no |  | Specify information about the data sources to synchronize. This parameter is required if the `SyncType` value is SyncFromSource. |

Response (`CreateResourceDataSyncResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceDataSyncAlreadyExistsException`](shapes-3.md#resourcedatasyncalreadyexistsexception), [`ResourceDataSyncCountExceededException`](shapes-3.md#resourcedatasynccountexceededexception), [`ResourceDataSyncInvalidConfigurationException`](shapes-3.md#resourcedatasyncinvalidconfigurationexception)

### `DeleteActivation`

- Deletes an activation. You aren't required to delete an activation. If you delete an activation, you can no longer use it to register additional managed nodes. Deleting an activation doesn't de-register managed nodes. You must manually de-register managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteActivation`
- CLI: `aws ssm delete-activation`
- boto3: `delete_activation` (client `ssm`)
- IAM actions: `ssm:DeleteActivation`

Request (`DeleteActivationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivationId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the activation that you want to delete. |

Response (`DeleteActivationResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidActivation`](shapes-1.md#invalidactivation), [`InvalidActivationId`](shapes-1.md#invalidactivationid), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `DeleteAssociation`

- Disassociates the specified Amazon Web Services Systems Manager document (SSM document) from the specified managed node. If you created the association by using the `Targets` parameter, then you must delete the association by using the association ID.<br>When you disassociate a document from a managed node, it doesn't change the configuration of the node. To change the configuration state of a managed node after you disassociate a document, you must create a new document with the desired configuration and associate it with the node.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteAssociation`
- CLI: `aws ssm delete-association`
- boto3: `delete_association` (client `ssm`)
- IAM actions: `ssm:DeleteAssociation`

Request (`DeleteAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID.<br>Note:<br>`InstanceId` has been deprecated. To specify a managed node ID for an association, use the `Targets` parameter. Requests that include the parameter `InstanceID` with Systems Manager documents (SSM documents) that use schema version 2.0 or later will fail. In addition, if you use the parameter `InstanceId`, you can't use the parameters `AssociationName`, `DocumentVersion`, `MaxErrors`, `MaxConcurrency`, `OutputLocation`, or `ScheduleExpression`. To use these parameters, you must use the `Targets` parameter. |
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID that you want to delete. |

Response (`DeleteAssociationResult`):

(no members)

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `DeleteCloudConnector`

- Deletes a cloud connector.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteCloudConnector`
- CLI: `aws ssm delete-cloud-connector`
- boto3: `delete_cloud_connector` (client `ssm`)
- IAM actions: `ssm:DeleteCloudConnector`

Request (`DeleteCloudConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudConnectorId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector to delete. |

Response (`DeleteCloudConnectorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CloudConnectorId` | string | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector that was deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `DeleteDocument`

- Deletes the Amazon Web Services Systems Manager document (SSM document) and all managed node associations to the document.<br>Before you delete the document, we recommend that you use DeleteAssociation to disassociate all managed nodes that are associated with the document.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteDocument`
- CLI: `aws ssm delete-document`
- boto3: `delete_document` (client `ssm`)
- IAM actions: `ssm:DeleteDocument`

Request (`DeleteDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the document that you want to delete. If not provided, all versions of the document are deleted. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The version name of the document that you want to delete. If not provided, all versions of the document are deleted. |
| `Force` | boolean | no | model default `false` | Some SSM document types require that you specify a `Force` flag before you can delete the document. For example, you must specify a `Force` flag to delete a document of type `ApplicationConfigurationSchema`. You can restrict access to the `Force` flag in an Identity and Access Management (IAM) policy. |

Response (`DeleteDocumentResult`):

(no members)

Errors: [`AssociatedInstances`](shapes-1.md#associatedinstances), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentOperation`](shapes-2.md#invaliddocumentoperation), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `DeleteInventory`

- Delete a custom inventory type or the data associated with a custom Inventory type. Deleting a custom inventory type is also referred to as deleting a custom inventory schema.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteInventory`
- CLI: `aws ssm delete-inventory`
- boto3: `delete_inventory` (client `ssm`)
- IAM actions: `ssm:DeleteInventory`

Request (`DeleteInventoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | The name of the custom inventory type for which you want to delete either all previously collected data or the inventory type itself. |
| `SchemaDeleteOption` | [InventorySchemaDeleteOption](shapes-2.md#inventoryschemadeleteoption) | no |  | Use the `SchemaDeleteOption` to delete a custom inventory type (schema). If you don't choose this option, the system only deletes existing inventory data associated with the custom inventory type. Choose one of the following options:<br>DisableSchema: If you choose this option, the system ignores all inventory data for the specified version, and any earlier versions. To enable this schema again, you must call the `PutInventory` operation for a version greater than the disabled version.<br>DeleteSchema: This option deletes the specified custom type from the Inventory service. You can recreate the schema later, if you want. |
| `DryRun` | boolean | no | model default `false` | Use this option to view a summary of the deletion request without deleting any data or the data type. This option is useful when you only want to understand what will be deleted. Once you validate that the data to be deleted is what you intend to delete, you can run the same command without specifying the `DryRun` option. |
| `ClientToken` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | User-provided idempotency token. |

Response (`DeleteInventoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletionId` | string | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Every `DeleteInventory` operation is assigned a unique ID. This option returns a unique ID. You can use this ID to query the status of a delete operation. This option is useful for ensuring that a delete operation has completed before you begin other operations. |
| `TypeName` | string | length 1..100; pattern `^(AWS\|Custom):.*$` | The name of the inventory data type specified in the request. |
| `DeletionSummary` | [InventoryDeletionSummary](shapes-2.md#inventorydeletionsummary) |  | A summary of the delete operation. For more information about this summary, see [Deleting custom inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-custom.html#delete-custom-inventory-summary) in the Amazon Web Services Systems Manager User Guide. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDeleteInventoryParametersException`](shapes-2.md#invaliddeleteinventoryparametersexception), [`InvalidInventoryRequestException`](shapes-2.md#invalidinventoryrequestexception), [`InvalidOptionException`](shapes-2.md#invalidoptionexception), [`InvalidTypeNameException`](shapes-2.md#invalidtypenameexception)

### `DeleteMaintenanceWindow`

- Deletes a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteMaintenanceWindow`
- CLI: `aws ssm delete-maintenance-window`
- boto3: `delete_maintenance_window` (client `ssm`)
- IAM actions: `ssm:DeleteMaintenanceWindow`

Request (`DeleteMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window to delete. |

Response (`DeleteMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the deleted maintenance window. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DeleteOpsItem`

- Delete an OpsItem. You must have permission in Identity and Access Management (IAM) to delete an OpsItem.<br>Important:<br>Note the following important information about this operation.<br>- Deleting an OpsItem is irreversible. You can't restore a deleted OpsItem.<br>- This operation uses an eventual consistency model, which means the system can take a few minutes to complete this operation. If you delete an OpsItem and immediately call, for example, GetOpsItem, the deleted OpsItem might still appear in the response.<br>- This operation is idempotent. The system doesn't throw an exception if you repeatedly call this operation for the same OpsItem. If the first call is successful, all additional calls return the same successful response as the first call.<br>- This operation doesn't support cross-account calls. A delegated administrator or management account can't delete OpsItems in other accounts, even if OpsCenter has been set up for cross-account administration. For more information about cross-account administration, see [Setting up OpsCenter to centrally manage OpsItems across accounts](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-setting-up-cross-account.html) in the Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteOpsItem`
- CLI: `aws ssm delete-ops-item`
- boto3: `delete_ops_item` (client `ssm`)
- IAM actions: `ssm:DeleteOpsItem`

Request (`DeleteOpsItemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | yes | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem that you want to delete. |

Response (`DeleteOpsItemResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception)

### `DeleteOpsMetadata`

- Delete OpsMetadata related to an application.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteOpsMetadata`
- CLI: `aws ssm delete-ops-metadata`
- boto3: `delete_ops_metadata` (client `ssm`)
- IAM actions: `ssm:DeleteOpsMetadata`

Request (`DeleteOpsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsMetadataArn` | string | yes | length 1..1011; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:opsmetadata\/([a-zA-Z0-9-_\.\/]*)$` | The Amazon Resource Name (ARN) of an OpsMetadata Object to delete. |

Response (`DeleteOpsMetadataResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsMetadataInvalidArgumentException`](shapes-2.md#opsmetadatainvalidargumentexception), [`OpsMetadataNotFoundException`](shapes-3.md#opsmetadatanotfoundexception)

### `DeleteParameter`

- Delete a parameter from the system. After deleting a parameter, wait for at least 30 seconds to create a parameter with the same name.<br>Note:<br>This operation is authorized against the `ssm:DeleteParameter` action. Denying that action alone doesn't restrict DeleteParameters, which is authorized against its own action. For more information, see [Restricting access to specific parameters and paths](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-restrict-parameter-access.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteParameter`
- CLI: `aws ssm delete-parameter`
- boto3: `delete_parameter` (client `ssm`)
- IAM actions: `ssm:DeleteParameter`

Request (`DeleteParameterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048 | The name of the parameter to delete.<br>Note:<br>You can't enter the Amazon Resource Name (ARN) for a parameter, only the parameter name itself. |

Response (`DeleteParameterResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ParameterNotFound`](shapes-3.md#parameternotfound)

### `DeleteParameters`

- Delete a list of parameters. After deleting a parameter, wait for at least 30 seconds to create a parameter with the same name.<br>Important:<br>This operation is authorized against the `ssm:DeleteParameters` action, not against `ssm:DeleteParameter`. Denying `ssm:DeleteParameter` for a parameter doesn't prevent a principal from deleting that parameter with this operation. For more information, see [Restricting access to specific parameters and paths](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-restrict-parameter-access.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteParameters`
- CLI: `aws ssm delete-parameters`
- boto3: `delete_parameters` (client `ssm`)
- IAM actions: `ssm:DeleteParameters`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:DeleteParameter`

Request (`DeleteParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes | length 1..10 | The names of the parameters to delete. After deleting a parameter, wait for at least 30 seconds to create a parameter with the same name.<br>Note:<br>You can't enter the Amazon Resource Name (ARN) for a parameter, only the parameter name itself. |

Response (`DeleteParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletedParameters` | list<string> | length 1..10 | The names of the deleted parameters. |
| `InvalidParameters` | list<string> | length 1..10 | The names of parameters that weren't deleted because the parameters aren't valid. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DeletePatchBaseline`

- Deletes a patch baseline.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeletePatchBaseline`
- CLI: `aws ssm delete-patch-baseline`
- boto3: `delete_patch_baseline` (client `ssm`)
- IAM actions: `ssm:DeletePatchBaseline`

Request (`DeletePatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline to delete. |

Response (`DeletePatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the deleted patch baseline. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceInUseException`](shapes-3.md#resourceinuseexception)

### `DeleteResourceDataSync`

- Deletes a resource data sync configuration. After the configuration is deleted, changes to data on managed nodes are no longer synced to or from the target. Deleting a sync configuration doesn't delete data.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteResourceDataSync`
- CLI: `aws ssm delete-resource-data-sync`
- boto3: `delete_resource_data_sync` (client `ssm`)
- IAM actions: `ssm:DeleteResourceDataSync`

Request (`DeleteResourceDataSyncRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | yes | length 1..64 | The name of the configuration to delete. |
| `SyncType` | string | no | length 1..64 | Specify the type of resource data sync to delete. |

Response (`DeleteResourceDataSyncResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceDataSyncInvalidConfigurationException`](shapes-3.md#resourcedatasyncinvalidconfigurationexception), [`ResourceDataSyncNotFoundException`](shapes-3.md#resourcedatasyncnotfoundexception)

### `DeleteResourcePolicy`

- Deletes a Systems Manager resource policy. A resource policy helps you to define the IAM entity (for example, an Amazon Web Services account) that can manage your Systems Manager resources. The following resources support Systems Manager resource policies.<br>- `OpsItemGroup` - The resource policy for `OpsItemGroup` enables Amazon Web Services accounts to view and interact with OpsCenter operational work items (OpsItems).<br>- `Parameter` - The resource policy is used to share a parameter with other accounts using Resource Access Manager (RAM). For more information about cross-account sharing of parameters, see [Working with shared parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-shared-parameters.html) in the Amazon Web Services Systems Manager User Guide.<br>- `Document` – Shares the document using Resource Access Manager (RAM). For more information about sharing documents, see [Sharing Systems Manager documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents-ssm-sharing.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeleteResourcePolicy`
- CLI: `aws ssm delete-resource-policy`
- boto3: `delete_resource_policy` (client `ssm`)
- IAM actions: `ssm:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | Amazon Resource Name (ARN) of the resource to which the policies are attached. |
| `PolicyId` | string | yes |  | The policy ID. |
| `PolicyHash` | string | yes |  | ID of the current policy version. The hash helps to prevent multiple calls from attempting to overwrite a policy. |
| `DeletionMode` | [DeletionMode](shapes-1.md#deletionmode) | no |  | Specifies the intended outcome of the operation. Applies only to the `Document` resource type. The operation ignores this parameter for other resource types. Optional. Defaults to `RemoveSharing`.<br>- `RemoveSharing` – Deletes the resource policy and removes sharing of the document.<br>- `RollbackMigration` – Reverts the document to Custom sharing, preserving existing consumer access, instead of removing the policy. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`MalformedResourcePolicyDocumentException`](shapes-2.md#malformedresourcepolicydocumentexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ResourcePolicyConflictException`](shapes-3.md#resourcepolicyconflictexception), [`ResourcePolicyInvalidParameterException`](shapes-3.md#resourcepolicyinvalidparameterexception), [`ResourcePolicyNotFoundException`](shapes-3.md#resourcepolicynotfoundexception)

### `DeregisterDefaultHostManagementConfiguration`

- Removes the Default Host Management Configuration (DHMC) for an Amazon Web Services account and Amazon Web Services Region. After you deregister DHMC, Amazon EC2 instances are no longer automatically managed as managed nodes by Amazon Web Services Systems Manager.<br>To use this operation, you must have the following permissions:<br>- You need the `ssm:GetServiceSetting` and `ssm:ResetServiceSetting` permissions for the `/ssm/managed-instance/default-ec2-instance-management-role` service setting.<br>If the registered role is service-managed, you also need the `iam:DeleteRole` permission so that Amazon Web Services Systems Manager can remove the role it created.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeregisterDefaultHostManagementConfiguration`
- CLI: `aws ssm deregister-default-host-management-configuration`
- boto3: `deregister_default_host_management_configuration` (client `ssm`)
- IAM actions: `ssm:DeregisterDefaultHostManagementConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:GetServiceSetting`, `ssm:ResetServiceSetting`, `iam:DeleteRole`
- Idempotent

Request (`DeregisterDefaultHostManagementConfigurationRequest`):

(no members)

Response (`DeregisterDefaultHostManagementConfigurationResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DeregisterManagedInstance`

- Removes the server or virtual machine from the list of registered servers.<br>If you want to reregister an on-premises server, edge device, or VM, you must use a different Activation Code and Activation ID than used to register the machine previously. The Activation Code and Activation ID must not have already been used on the maximum number of activations specified when they were created. For more information, see [Deregistering managed nodes in a hybrid and multicloud environment](https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-manager-deregister-hybrid-nodes.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeregisterManagedInstance`
- CLI: `aws ssm deregister-managed-instance`
- boto3: `deregister_managed_instance` (client `ssm`)
- IAM actions: `ssm:DeregisterManagedInstance`

Request (`DeregisterManagedInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 20..124; pattern `^(^mi-[0-9a-f]{17}$)\|(^eks_c:[0-9A-Za-z][A-Za-z0-9\-_]{0,99}_\w{17}$)$` | The ID assigned to the managed node when you registered it using the activation process. |

Response (`DeregisterManagedInstanceResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid)

### `DeregisterPatchBaselineForPatchGroup`

- Removes a patch group from a patch baseline.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeregisterPatchBaselineForPatchGroup`
- CLI: `aws ssm deregister-patch-baseline-for-patch-group`
- boto3: `deregister_patch_baseline_for_patch_group` (client `ssm`)
- IAM actions: `ssm:DeregisterPatchBaselineForPatchGroup`

Request (`DeregisterPatchBaselineForPatchGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline to deregister the patch group from. |
| `PatchGroup` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group that should be deregistered from the patch baseline. |

Response (`DeregisterPatchBaselineForPatchGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline the patch group was deregistered from. |
| `PatchGroup` | string | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group deregistered from the patch baseline. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid)

### `DeregisterTargetFromMaintenanceWindow`

- Removes a target from a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeregisterTargetFromMaintenanceWindow`
- CLI: `aws ssm deregister-target-from-maintenance-window`
- boto3: `deregister_target_from_maintenance_window` (client `ssm`)
- IAM actions: `ssm:DeregisterTargetFromMaintenanceWindow`

Request (`DeregisterTargetFromMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window the target should be removed from. |
| `WindowTargetId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the target definition to remove. |
| `Safe` | boolean | no |  | The system checks if the target is being referenced by a task. If the target is being referenced, the system returns an error and doesn't deregister the target from the maintenance window. |

Response (`DeregisterTargetFromMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window the target was removed from. |
| `WindowTargetId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the removed target definition. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror), [`TargetInUseException`](shapes-4.md#targetinuseexception)

### `DeregisterTaskFromMaintenanceWindow`

- Removes a task from a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DeregisterTaskFromMaintenanceWindow`
- CLI: `aws ssm deregister-task-from-maintenance-window`
- boto3: `deregister_task_from_maintenance_window` (client `ssm`)
- IAM actions: `ssm:DeregisterTaskFromMaintenanceWindow`

Request (`DeregisterTaskFromMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window the task should be removed from. |
| `WindowTaskId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the task to remove from the maintenance window. |

Response (`DeregisterTaskFromMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window the task was removed from. |
| `WindowTaskId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the task removed from the maintenance window. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeActivations`

- Describes details about the activation, such as the date and time the activation was created, its expiration date, the Identity and Access Management (IAM) role assigned to the managed nodes in the activation, and the number of nodes registered by using this activation.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeActivations`
- CLI: `aws ssm describe-activations`
- boto3: `describe_activations` (client `ssm`)
- IAM actions: `ssm:DescribeActivations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActivationList`, pageSize `MaxResults`

Request (`DescribeActivationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[DescribeActivationsFilter](shapes-1.md#describeactivationsfilter)> | no |  | A filter to view information about your activations. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`DescribeActivationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActivationList` | list<[Activation](shapes-4.md#activation)> |  | A list of activations for your Amazon Web Services account. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeAssociation`

- Describes the association for the specified target or managed node. If you created the association by using the `Targets` parameter, then you must retrieve the association by using the association ID.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeAssociation`
- CLI: `aws ssm describe-association`
- boto3: `describe_association` (client `ssm`)
- IAM actions: `ssm:DescribeAssociation`

Request (`DescribeAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID for which you want information. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | Specify the association version to retrieve. To view the latest version, either specify `$LATEST` for this parameter, or omit this parameter. To view a list of all associations for a managed node, use ListAssociations. To get a list of versions for a specific association, use ListAssociationVersions. |

Response (`DescribeAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationDescription` | [AssociationDescription](shapes-4.md#associationdescription) |  | Information about the association. |

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAssociationVersion`](shapes-1.md#invalidassociationversion), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid)

### `DescribeAssociationExecutionTargets`

- Views information about a specific execution of a specific association.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeAssociationExecutionTargets`
- CLI: `aws ssm describe-association-execution-targets`
- boto3: `describe_association_execution_targets` (client `ssm`)
- IAM actions: `ssm:DescribeAssociationExecutionTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AssociationExecutionTargets`, pageSize `MaxResults`

Request (`DescribeAssociationExecutionTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID that includes the execution for which you want to view details. |
| `ExecutionId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The execution ID for which you want to view details. |
| `Filters` | list<[AssociationExecutionTargetsFilter](shapes-1.md#associationexecutiontargetsfilter)> | no | length 1.. | Filters for the request. You can specify the following filters and values.<br>Status (EQUAL)<br>ResourceId (EQUAL)<br>ResourceType (EQUAL) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`DescribeAssociationExecutionTargetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationExecutionTargets` | list<[AssociationExecutionTarget](shapes-3.md#associationexecutiontarget)> |  | Information about the execution. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`AssociationExecutionDoesNotExist`](shapes-1.md#associationexecutiondoesnotexist), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeAssociationExecutions`

- Views all executions for a specific association ID.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeAssociationExecutions`
- CLI: `aws ssm describe-association-executions`
- boto3: `describe_association_executions` (client `ssm`)
- IAM actions: `ssm:DescribeAssociationExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AssociationExecutions`, pageSize `MaxResults`

Request (`DescribeAssociationExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID for which you want to view execution history details. |
| `Filters` | list<[AssociationExecutionFilter](shapes-1.md#associationexecutionfilter)> | no | length 1.. | Filters for the request. You can specify the following filters and values.<br>ExecutionId (EQUAL)<br>Status (EQUAL)<br>CreatedTime (EQUAL, GREATER_THAN, LESS_THAN) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`DescribeAssociationExecutionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationExecutions` | list<[AssociationExecution](shapes-1.md#associationexecution)> |  | A list of the executions for the specified association ID. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeAutomationExecutions`

- Provides details about all active and terminated Automation executions.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeAutomationExecutions`
- CLI: `aws ssm describe-automation-executions`
- boto3: `describe_automation_executions` (client `ssm`)
- IAM actions: `ssm:DescribeAutomationExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AutomationExecutionMetadataList`, pageSize `MaxResults`

Request (`DescribeAutomationExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[AutomationExecutionFilter](shapes-1.md#automationexecutionfilter)> | no | length 1..10 | Filters used to limit the scope of executions that are requested. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeAutomationExecutionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutomationExecutionMetadataList` | list<[AutomationExecutionMetadata](shapes-4.md#automationexecutionmetadata)> |  | The list of details about each automation execution which has occurred which matches the filter specification, if any. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidFilterValue`](shapes-2.md#invalidfiltervalue), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeAutomationStepExecutions`

- Information about all active and terminated step executions in an Automation workflow.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeAutomationStepExecutions`
- CLI: `aws ssm describe-automation-step-executions`
- boto3: `describe_automation_step_executions` (client `ssm`)
- IAM actions: `ssm:DescribeAutomationStepExecutions`, `iam:PassRole`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StepExecutions`, pageSize `MaxResults`

Request (`DescribeAutomationStepExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomationExecutionId` | string | yes | length 36..36 | The Automation execution ID for which you want step execution descriptions. |
| `Filters` | list<[StepExecutionFilter](shapes-3.md#stepexecutionfilter)> | no | length 1..6 | One or more filters to limit the number of step executions returned by the request. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `ReverseOrder` | boolean | no |  | Indicates whether to list step executions in reverse order by start time. The default value is 'false'. |

Response (`DescribeAutomationStepExecutionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StepExecutions` | list<[StepExecution](shapes-4.md#stepexecution)> |  | A list of details about the current state of all steps that make up an execution. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`AutomationExecutionNotFoundException`](shapes-1.md#automationexecutionnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidFilterValue`](shapes-2.md#invalidfiltervalue), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeAvailablePatches`

- Lists all patches eligible to be included in a patch baseline.<br>Note:<br>Currently, `DescribeAvailablePatches` supports only the Amazon Linux 1, Amazon Linux 2, and Windows Server operating systems.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeAvailablePatches`
- CLI: `aws ssm describe-available-patches`
- boto3: `describe_available_patches` (client `ssm`)
- IAM actions: `ssm:DescribeAvailablePatches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Patches`, pageSize `MaxResults`

Request (`DescribeAvailablePatchesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[PatchOrchestratorFilter](shapes-3.md#patchorchestratorfilter)> | no | length 0..5 | Each element in the array is a structure containing a key-value pair.<br>Windows Server<br>Supported keys for Windows Server managed node patches include the following:<br>- `PATCH_SET`<br>Sample values: `OS` \| `APPLICATION`<br>- `PRODUCT`<br>Sample values: `WindowsServer2012` \| `Office 2010` \| `MicrosoftDefenderAntivirus`<br>- `PRODUCT_FAMILY`<br>Sample values: `Windows` \| `Office`<br>- `MSRC_SEVERITY`<br>Sample values: `ServicePacks` \| `Important` \| `Moderate`<br>- `CLASSIFICATION`<br>Sample values: `ServicePacks` \| `SecurityUpdates` \| `DefinitionUpdates`<br>- `PATCH_ID`<br>Sample values: `KB123456` \| `KB4516046`<br>Linux<br>Important:<br>When specifying filters for Linux patches, you must specify a key-pair for `PRODUCT`. For example, using the Command Line Interface (CLI), the following command fails:<br>`aws ssm describe-available-patches --filters Key=CVE_ID,Values=CVE-2018-3615`<br>However, the following command succeeds:<br>`aws ssm describe-available-patches --filters Key=PRODUCT,Values=AmazonLinux2018.03 Key=CVE_ID,Values=CVE-2018-3615`<br>Supported keys for Linux managed node patches include the following:<br>- `PRODUCT`<br>Sample values: `AmazonLinux2018.03` \| `AmazonLinux2.0`<br>- `NAME`<br>Sample values: `kernel-headers` \| `samba-python` \| `php`<br>- `SEVERITY`<br>Sample values: `Critical` \| `Important` \| `Medium` \| `Low`<br>- `EPOCH`<br>Sample values: `0` \| `1`<br>- `VERSION`<br>Sample values: `78.6.1` \| `4.10.16`<br>- `RELEASE`<br>Sample values: `9.56.amzn1` \| `1.amzn2`<br>- `ARCH`<br>Sample values: `i686` \| `x86_64`<br>- `REPOSITORY`<br>Sample values: `Core` \| `Updates`<br>- `ADVISORY_ID`<br>Sample values: `ALAS-2018-1058` \| `ALAS2-2021-1594`<br>- `CVE_ID`<br>Sample values: `CVE-2018-3615` \| `CVE-2020-1472`<br>- `BUGZILLA_ID`<br>Sample values: `1463241` |
| `MaxResults` | integer | no | range 1..100 | The maximum number of patches to return (per page). |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeAvailablePatchesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Patches` | list<[Patch](shapes-3.md#patch)> |  | An array of patches. Each entry in the array is a patch structure. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeDocument`

- Describes the specified Amazon Web Services Systems Manager document (SSM document).
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeDocument`
- CLI: `aws ssm describe-document`
- boto3: `describe_document` (client `ssm`)
- IAM actions: `ssm:DescribeDocument`

Request (`DescribeDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document.<br>Note:<br>If you're calling a shared SSM document from a different Amazon Web Services account, `Name` is the full Amazon Resource Name (ARN) of the document. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version for which you want information. Can be a specific version or the default version. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | An optional field specifying the version of the artifact associated with the document. For example, 12.6. This value is unique across all versions of a document, and can't be changed. |

Response (`DescribeDocumentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Document` | [DocumentDescription](shapes-4.md#documentdescription) |  | Information about the SSM document. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion)

### `DescribeDocumentPermission`

- Describes the permissions for a Amazon Web Services Systems Manager document (SSM document). If you created the document, you are the owner. If a document is shared, it can either be shared privately (by specifying a user's Amazon Web Services account ID) or publicly (All).
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeDocumentPermission`
- CLI: `aws ssm describe-document-permission`
- boto3: `describe_document_permission` (client `ssm`)
- IAM actions: `ssm:DescribeDocumentPermission`

Request (`DescribeDocumentPermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document for which you are the owner. |
| `PermissionType` | [DocumentPermissionType](shapes-1.md#documentpermissiontype) | yes |  | The permission type for the document. The permission type can be Share. |
| `MaxResults` | integer | no | range 1..200 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeDocumentPermissionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountIds` | list<string> | length 0..20 | The account IDs that have permission to use this document. The ID can be either an Amazon Web Services account number or `all`. |
| `AccountSharingInfoList` | list<[AccountSharingInfo](shapes-1.md#accountsharinginfo)> |  | A list of Amazon Web Services accounts where the current document is shared and the version shared with each account. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentOperation`](shapes-2.md#invaliddocumentoperation), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`InvalidPermissionType`](shapes-2.md#invalidpermissiontype)

### `DescribeEffectiveInstanceAssociations`

- All associations for the managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeEffectiveInstanceAssociations`
- CLI: `aws ssm describe-effective-instance-associations`
- boto3: `describe_effective_instance_associations` (client `ssm`)
- IAM actions: `ssm:DescribeEffectiveInstanceAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Associations`, pageSize `MaxResults`

Request (`DescribeEffectiveInstanceAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID for which you want to view all associations. |
| `MaxResults` | integer | no | range 1..5 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeEffectiveInstanceAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | list<[InstanceAssociation](shapes-1.md#instanceassociation)> |  | The associations for the requested managed node. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeEffectivePatchesForPatchBaseline`

- Retrieves the current effective patches (the patch and the approval state) for the specified patch baseline. Applies to patch baselines for Windows only.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeEffectivePatchesForPatchBaseline`
- CLI: `aws ssm describe-effective-patches-for-patch-baseline`
- boto3: `describe_effective_patches_for_patch_baseline` (client `ssm`)
- IAM actions: `ssm:DescribeEffectivePatchesForPatchBaseline`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EffectivePatches`, pageSize `MaxResults`

Request (`DescribeEffectivePatchesForPatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline to retrieve the effective patches for. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of patches to return (per page). |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeEffectivePatchesForPatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EffectivePatches` | list<[EffectivePatch](shapes-3.md#effectivepatch)> |  | An array of patches and patch status. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`UnsupportedOperatingSystem`](shapes-4.md#unsupportedoperatingsystem)

### `DescribeInstanceAssociationsStatus`

- The status of the associations for the managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInstanceAssociationsStatus`
- CLI: `aws ssm describe-instance-associations-status`
- boto3: `describe_instance_associations_status` (client `ssm`)
- IAM actions: `ssm:DescribeInstanceAssociationsStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceAssociationStatusInfos`, pageSize `MaxResults`

Request (`DescribeInstanceAssociationsStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node IDs for which you want association status information. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeInstanceAssociationsStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceAssociationStatusInfos` | list<[InstanceAssociationStatusInfo](shapes-3.md#instanceassociationstatusinfo)> |  | Status information about the association. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeInstanceInformation`

- Provides information about one or more of your managed nodes, including the operating system platform, SSM Agent version, association status, and IP address. This operation does not return information for nodes that are either Stopped or Terminated.<br>If you specify one or more node IDs, the operation returns information for those managed nodes. If you don't specify node IDs, it returns information for all your managed nodes. If you specify a node ID that isn't valid or a node that you don't own, you receive an error.<br>Note:<br>The `IamRole` field returned for this API operation is the role assigned to an Amazon EC2 instance configured with a Systems Manager Quick Setup host management configuration or the role assigned to an on-premises managed node.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInstanceInformation`
- CLI: `aws ssm describe-instance-information`
- boto3: `describe_instance_information` (client `ssm`)
- IAM actions: `ssm:DescribeInstanceInformation`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceInformationList`, pageSize `MaxResults`

Request (`DescribeInstanceInformationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceInformationFilterList` | list<[InstanceInformationFilter](shapes-1.md#instanceinformationfilter)> | no | length 0.. | This is a legacy method. We recommend that you don't use this method. Instead, use the `Filters` data type. `Filters` enables you to return node information by filtering based on tags applied to managed nodes.<br>Note:<br>Attempting to use `InstanceInformationFilterList` and `Filters` leads to an exception error. |
| `Filters` | list<[InstanceInformationStringFilter](shapes-1.md#instanceinformationstringfilter)> | no | length 0.. | One or more filters. Use a filter to return a more specific list of managed nodes. You can filter based on tags applied to your managed nodes. Tag filters can't be combined with other filter types. Use this `Filters` data type instead of `InstanceInformationFilterList`, which is deprecated. |
| `MaxResults` | integer | no | range 5..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. The default value is 10 items. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeInstanceInformationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceInformationList` | list<[InstanceInformation](shapes-3.md#instanceinformation)> |  | The managed node information list. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidInstanceInformationFilterValue`](shapes-2.md#invalidinstanceinformationfiltervalue), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeInstancePatchStates`

- Retrieves the high-level patch state of one or more managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInstancePatchStates`
- CLI: `aws ssm describe-instance-patch-states`
- boto3: `describe_instance_patch_states` (client `ssm`)
- IAM actions: `ssm:DescribeInstancePatchStates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstancePatchStates`, pageSize `MaxResults`

Request (`DescribeInstancePatchStatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes | length 0..50 | The ID of the managed node for which patch state information should be retrieved. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 10..100 | The maximum number of managed nodes to return (per page). |

Response (`DescribeInstancePatchStatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstancePatchStates` | list<[InstancePatchState](shapes-3.md#instancepatchstate)> |  | The high-level patch state for the requested managed nodes. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeInstancePatchStatesForPatchGroup`

- Retrieves the high-level patch state for the managed nodes in the specified patch group.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInstancePatchStatesForPatchGroup`
- CLI: `aws ssm describe-instance-patch-states-for-patch-group`
- boto3: `describe_instance_patch_states_for_patch_group` (client `ssm`)
- IAM actions: `ssm:DescribeInstancePatchStatesForPatchGroup`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstancePatchStates`, pageSize `MaxResults`

Request (`DescribeInstancePatchStatesForPatchGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchGroup` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group for which the patch state information should be retrieved. |
| `Filters` | list<[InstancePatchStateFilter](shapes-1.md#instancepatchstatefilter)> | no | length 0..4 | Each entry in the array is a structure containing:<br>- Key (string between 1 and 200 characters)<br>- Values (array containing a single string)<br>- Type (string "Equal", "NotEqual", "LessThan", "GreaterThan") |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 10..100 | The maximum number of patches to return (per page). |

Response (`DescribeInstancePatchStatesForPatchGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstancePatchStates` | list<[InstancePatchState](shapes-3.md#instancepatchstate)> | length 1..5 | The high-level patch state for the requested managed nodes. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeInstancePatches`

- Retrieves information about the patches on the specified managed node and their state relative to the patch baseline being used for the node.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInstancePatches`
- CLI: `aws ssm describe-instance-patches`
- boto3: `describe_instance_patches` (client `ssm`)
- IAM actions: `ssm:DescribeInstancePatches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Patches`, pageSize `MaxResults`

Request (`DescribeInstancePatchesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The ID of the managed node whose patch state information should be retrieved. |
| `Filters` | list<[PatchOrchestratorFilter](shapes-3.md#patchorchestratorfilter)> | no | length 0..5 | Each element in the array is a structure containing a key-value pair.<br>Supported keys for `DescribeInstancePatches`include the following:<br>- `Classification`<br>Sample values: `Security` \| `SecurityUpdates`<br>- `KBId`<br>Sample values: `KB4480056` \| `java-1.7.0-openjdk.x86_64`<br>- `Severity`<br>Sample values: `Important` \| `Medium` \| `Low`<br>- `State`<br>Sample values: `Installed` \| `InstalledOther` \| `InstalledPendingReboot`<br>For lists of all `State` values, see [Patch compliance state values](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-compliance-states.html) in the Amazon Web Services Systems Manager User Guide. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 10..100 | The maximum number of patches to return (per page). |

Response (`DescribeInstancePatchesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Patches` | list<[PatchComplianceData](shapes-3.md#patchcompliancedata)> |  | Each entry in the array is a structure containing:<br>- Title (string)<br>- KBId (string)<br>- Classification (string)<br>- Severity (string)<br>- State (string, such as "INSTALLED" or "FAILED")<br>- InstalledTime (DateTime)<br>- InstalledBy (string) |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeInstanceProperties`

- An API operation used by the Systems Manager console to display information about Systems Manager managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInstanceProperties`
- CLI: `aws ssm describe-instance-properties`
- boto3: `describe_instance_properties` (client `ssm`)
- IAM actions: `ssm:DescribeInstanceProperties`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceProperties`, pageSize `MaxResults`

Request (`DescribeInstancePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstancePropertyFilterList` | list<[InstancePropertyFilter](shapes-1.md#instancepropertyfilter)> | no | length 1..40 | An array of instance property filters. |
| `FiltersWithOperator` | list<[InstancePropertyStringFilter](shapes-1.md#instancepropertystringfilter)> | no | length 1..40 | The request filters to use with the operator. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for the call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token provided by a previous request to use to return the next set of properties. |

Response (`DescribeInstancePropertiesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProperties` | list<[InstanceProperty](shapes-3.md#instanceproperty)> |  | Properties for the managed instances. |
| `NextToken` | string |  | The token for the next set of properties to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidActivationId`](shapes-1.md#invalidactivationid), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidInstancePropertyFilterValue`](shapes-2.md#invalidinstancepropertyfiltervalue), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeInventoryDeletions`

- Describes a specific delete inventory operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeInventoryDeletions`
- CLI: `aws ssm describe-inventory-deletions`
- boto3: `describe_inventory_deletions` (client `ssm`)
- IAM actions: `ssm:DescribeInventoryDeletions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InventoryDeletions`, pageSize `MaxResults`

Request (`DescribeInventoryDeletionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeletionId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Specify the delete inventory ID for which you want information. This ID was returned by the `DeleteInventory` operation. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`DescribeInventoryDeletionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InventoryDeletions` | list<[InventoryDeletionStatusItem](shapes-2.md#inventorydeletionstatusitem)> |  | A list of status items for deleted inventory. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDeletionIdException`](shapes-2.md#invaliddeletionidexception), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribeMaintenanceWindowExecutionTaskInvocations`

- Retrieves the individual task executions (one per target) for a particular task run as part of a maintenance window execution.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowExecutionTaskInvocations`
- CLI: `aws ssm describe-maintenance-window-execution-task-invocations`
- boto3: `describe_maintenance_window_execution_task_invocations` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowExecutionTaskInvocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WindowExecutionTaskInvocationIdentities`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowExecutionTaskInvocationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution the task is part of. |
| `TaskId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the specific task in the maintenance window task that should be retrieved. |
| `Filters` | list<[MaintenanceWindowFilter](shapes-2.md#maintenancewindowfilter)> | no | length 0..5 | Optional filters used to scope down the returned task invocations. The supported filter key is `STATUS` with the corresponding values `PENDING`, `IN_PROGRESS`, `SUCCESS`, `FAILED`, `TIMED_OUT`, `CANCELLING`, and `CANCELLED`. |
| `MaxResults` | integer | no | range 10..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowExecutionTaskInvocationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutionTaskInvocationIdentities` | list<[MaintenanceWindowExecutionTaskInvocationIdentity](shapes-2.md#maintenancewindowexecutiontaskinvocationidentity)> |  | Information about the task invocation results per invocation. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeMaintenanceWindowExecutionTasks`

- For a given maintenance window execution, lists the tasks that were run.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowExecutionTasks`
- CLI: `aws ssm describe-maintenance-window-execution-tasks`
- boto3: `describe_maintenance_window_execution_tasks` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowExecutionTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WindowExecutionTaskIdentities`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowExecutionTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution whose task executions should be retrieved. |
| `Filters` | list<[MaintenanceWindowFilter](shapes-2.md#maintenancewindowfilter)> | no | length 0..5 | Optional filters used to scope down the returned tasks. The supported filter key is `STATUS` with the corresponding values `PENDING`, `IN_PROGRESS`, `SUCCESS`, `FAILED`, `TIMED_OUT`, `CANCELLING`, and `CANCELLED`. |
| `MaxResults` | integer | no | range 10..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowExecutionTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutionTaskIdentities` | list<[MaintenanceWindowExecutionTaskIdentity](shapes-2.md#maintenancewindowexecutiontaskidentity)> |  | Information about the task executions. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeMaintenanceWindowExecutions`

- Lists the executions of a maintenance window. This includes information about when the maintenance window was scheduled to be active, and information about tasks registered and run with the maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowExecutions`
- CLI: `aws ssm describe-maintenance-window-executions`
- boto3: `describe_maintenance_window_executions` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WindowExecutions`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window whose executions should be retrieved. |
| `Filters` | list<[MaintenanceWindowFilter](shapes-2.md#maintenancewindowfilter)> | no | length 0..5 | Each entry in the array is a structure containing:<br>- Key. A string between 1 and 128 characters. Supported keys include `ExecutedBefore` and `ExecutedAfter`.<br>- Values. An array of strings, each between 1 and 256 characters. Supported values are date/time strings in a valid ISO 8601 date/time format, such as `2024-11-04T05:00:00Z`. |
| `MaxResults` | integer | no | range 10..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowExecutionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutions` | list<[MaintenanceWindowExecution](shapes-2.md#maintenancewindowexecution)> |  | Information about the maintenance window executions. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeMaintenanceWindowSchedule`

- Retrieves information about upcoming executions of a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowSchedule`
- CLI: `aws ssm describe-maintenance-window-schedule`
- boto3: `describe_maintenance_window_schedule` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowSchedule`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduledWindowExecutions`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window to retrieve information about. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The managed node ID or key-value pair to retrieve information about. |
| `ResourceType` | [MaintenanceWindowResourceType](shapes-2.md#maintenancewindowresourcetype) | no |  | The type of resource you want to retrieve information about. For example, `INSTANCE`. |
| `Filters` | list<[PatchOrchestratorFilter](shapes-3.md#patchorchestratorfilter)> | no | length 0..5 | Filters used to limit the range of results. For example, you can limit maintenance window executions to only those scheduled before or after a certain date and time. |
| `MaxResults` | integer | no | range 1.. | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowScheduleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledWindowExecutions` | list<[ScheduledWindowExecution](shapes-3.md#scheduledwindowexecution)> |  | Information about maintenance window executions scheduled for the specified time range. |
| `NextToken` | string |  | The token for the next set of items to return. (You use this token in the next call.) |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeMaintenanceWindowTargets`

- Lists the targets registered with the maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowTargets`
- CLI: `aws ssm describe-maintenance-window-targets`
- boto3: `describe_maintenance_window_targets` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Targets`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window whose targets should be retrieved. |
| `Filters` | list<[MaintenanceWindowFilter](shapes-2.md#maintenancewindowfilter)> | no | length 0..5 | Optional filters that can be used to narrow down the scope of the returned window targets. The supported filter keys are `Type`, `WindowTargetId`, and `OwnerInformation`. |
| `MaxResults` | integer | no | range 10..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowTargetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Targets` | list<[MaintenanceWindowTarget](shapes-4.md#maintenancewindowtarget)> |  | Information about the targets in the maintenance window. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeMaintenanceWindowTasks`

- Lists the tasks in a maintenance window.<br>Note:<br>For maintenance window tasks without a specified target, you can't supply values for `--max-errors` and `--max-concurrency`. Instead, the system inserts a placeholder value of `1`, which may be reported in the response to this command. These values don't affect the running of your task and can be ignored.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowTasks`
- CLI: `aws ssm describe-maintenance-window-tasks`
- boto3: `describe_maintenance_window_tasks` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tasks`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window whose tasks should be retrieved. |
| `Filters` | list<[MaintenanceWindowFilter](shapes-2.md#maintenancewindowfilter)> | no | length 0..5 | Optional filters used to narrow down the scope of the returned tasks. The supported filter keys are `WindowTaskId`, `TaskArn`, `Priority`, and `TaskType`. |
| `MaxResults` | integer | no | range 10..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tasks` | list<[MaintenanceWindowTask](shapes-4.md#maintenancewindowtask)> |  | Information about the tasks in the maintenance window. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateAssociation`: the model description of `InstanceId` says "InstanceId has been deprecated. To specify a managed node ID for an association, use the Targets parameter. Requests that include the parameter InstanceID with Systems Manager documents (SSM documents) that use schema version 2.0 or later will fail. In addition, if you use the parameter InstanceId, you can't use the parameters AssociationName, DocumentVersion, MaxErrors, MaxConcurrency, OutputLocation, or ScheduleExpression. To use these parameters, you must use the Targets parameter.".
- Deprecated: input members of the operation `DeleteAssociation`: the model description of `InstanceId` says "InstanceId has been deprecated. To specify a managed node ID for an association, use the Targets parameter. Requests that include the parameter InstanceID with Systems Manager documents (SSM documents) that use schema version 2.0 or later will fail. In addition, if you use the parameter InstanceId, you can't use the parameters AssociationName, DocumentVersion, MaxErrors, MaxConcurrency, OutputLocation, or ScheduleExpression. To use these parameters, you must use the Targets parameter.".
- Mentions deprecation: input members of the operation `DescribeInstanceInformation`: the model description of `Filters` says "One or more filters. Use a filter to return a more specific list of managed nodes. You can filter based on tags applied to your managed nodes. Tag filters can't be combined with other filter types. Use this Filters data type instead of InstanceInformationFilterList, which is deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm/2014-11-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
