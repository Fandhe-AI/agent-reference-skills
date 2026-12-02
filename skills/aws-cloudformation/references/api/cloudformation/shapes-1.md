---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json
---

# AWS CloudFormation data types (cloudformation) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudformation`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json#L301-L311 (shape `AfterValueFrom`, lines 301-311 of the model file, verbatim):

```json
    "com.amazonaws.cloudformation#AfterValueFrom": {
      "type": "enum",
      "members": {
        "TEMPLATE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TEMPLATE"
          }
        }
      }
    },
```

## Options / Props

### AccountFilterType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `INTERSECTION` |  |
| `DIFFERENCE` |  |
| `UNION` |  |

### AccountGateResult

- Kind: structure
- Structure that contains the results of the account gate function which CloudFormation invokes, if present, before proceeding with a StackSet operation in an account and Region.<br>For each account and Region, CloudFormation lets you specify a Lambda function that encapsulates any requirements that must be met before CloudFormation can proceed with a StackSet operation in that account and Region. CloudFormation invokes the function each time a StackSet operation is requested for that account and Region; if the function returns `FAILED`, CloudFormation cancels the operation in that account and Region, and sets the StackSet operation result status for that account and Region to `FAILED`.<br>For more information, see [Prevent failed StackSets deployments using target account gates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-account-gating.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [AccountGateStatus](shapes-1.md#accountgatestatus) | no |  | The status of the account gate function.<br>- `SUCCEEDED`: The account gate function has determined that the account and Region passes any requirements for a StackSet operation to occur. CloudFormation proceeds with the stack operation in that account and Region.<br>- `FAILED`: The account gate function has determined that the account and Region doesn't meet the requirements for a StackSet operation to occur. CloudFormation cancels the StackSet operation in that account and Region, and sets the StackSet operation result status for that account and Region to `FAILED`.<br>- `SKIPPED`: CloudFormation has skipped calling the account gate function for this account and Region, for one of the following reasons:<br>- An account gate function hasn't been specified for the account and Region. CloudFormation proceeds with the StackSet operation in this account and Region.<br>- The `AWSCloudFormationStackSetExecutionRole` of the administration account lacks permissions to invoke the function. CloudFormation proceeds with the StackSet operation in this account and Region.<br>- Either no action is necessary, or no action is possible, on the stack. CloudFormation skips the StackSet operation in this account and Region. |
| `StatusReason` | string | no |  | The reason for the account gate status assigned to this account and Region for the StackSet operation. |

### AccountGateStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### AccountLimit

- Kind: structure
- Describes the current CloudFormation limits for your account.<br>CloudFormation has the following limits per account:<br>- Number of concurrent resources<br>- Number of stacks<br>- Number of stack outputs<br>For more information, see [Understand CloudFormation quotas](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the account limit.<br>Values: `ConcurrentResourcesLimit` \| `StackLimit` \| `StackOutputsLimit` |
| `Value` | integer | no |  | The value that's associated with the account limit name. |

### AfterValueFrom

- Kind: enum

| Value | Description |
|---|---|
| `TEMPLATE` |  |

### AlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The resource with the name requested already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### Annotation

- Kind: structure
- The `Annotation` data type.<br>A `GetHookResult` call returns detailed information and remediation guidance from Control Tower, Guard, Lambda, or custom Hooks for a Hook invocation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnnotationName` | string | no | length 1..1024 | An identifier for the evaluation logic that was used when invoking the Hook. For Control Tower, this is the control ID. For Guard, this is the rule ID. For Lambda and custom Hooks, this is a user-defined identifier. |
| `Status` | [AnnotationStatus](shapes-1.md#annotationstatus) | no |  | The status of the Hook invocation from the downstream service. |
| `StatusMessage` | string | no | length 1..16384 | The explanation for the specific status assigned to this Hook invocation. For example, "Bucket does not block public access". |
| `RemediationMessage` | string | no | length 1..16384 | Suggests what to change if your Hook returns a `FAILED` status. For example, "Block public access to the bucket". |
| `RemediationLink` | string | no | length 1..5120 | A URL that you can access for additional remediation guidance. |
| `SeverityLevel` | [AnnotationSeverityLevel](shapes-1.md#annotationseveritylevel) | no |  | The relative risk associated with any violations of this type. |

### AnnotationSeverityLevel

- Kind: enum

| Value | Description |
|---|---|
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### AnnotationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### AttributeChangeType

- Kind: enum

| Value | Description |
|---|---|
| `Add` |  |
| `Remove` |  |
| `Modify` |  |
| `SyncWithActual` |  |

### AutoDeployment

- Kind: structure
- Describes whether StackSets automatically deploys to Organizations accounts that are added to a target organization or organizational unit (OU). For more information, see [Enable or disable automatic deployments for StackSets in Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If set to `true`, StackSets automatically deploys additional stack instances to Organizations accounts that are added to a target organization or organizational unit (OU) in the specified Regions. If an account is removed from a target organization or OU, StackSets deletes stack instances from the account in the specified Regions. |
| `RetainStacksOnAccountRemoval` | boolean | no |  | If set to `true`, stack resources are retained when an account is removed from a target organization or OU. If set to `false`, stack resources are deleted. Specify only if `Enabled` is set to `True`. |
| `DependsOn` | list<string> | no |  | A list of StackSet ARNs that this StackSet depends on for auto-deployment operations. When auto-deployment is triggered, operations will be sequenced to ensure all dependencies complete successfully before this StackSet's operation begins. |

### BatchDescribeTypeConfigurationsError

- Kind: structure
- Detailed information concerning an error generated during the setting of configuration data for a CloudFormation extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 3..3 | The error code. |
| `ErrorMessage` | string | no | length 1..255 | The error message. |
| `TypeConfigurationIdentifier` | [TypeConfigurationIdentifier](shapes-2.md#typeconfigurationidentifier) | no |  | Identifying information for the configuration of a CloudFormation extension. |

### BeaconStackOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### BeforeValueFrom

- Kind: enum

| Value | Description |
|---|---|
| `PREVIOUS_DEPLOYMENT_STATE` |  |
| `ACTUAL_STATE` |  |

### CFNRegistryException

- Kind: structure (error, client, HTTP 400)
- An error occurred during a CloudFormation registry operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 | A message with details about the error that occurred. |

### CallAs

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `DELEGATED_ADMIN` |  |

### Capability

- Kind: enum

| Value | Description |
|---|---|
| `CAPABILITY_IAM` |  |
| `CAPABILITY_NAMED_IAM` |  |
| `CAPABILITY_AUTO_EXPAND` |  |

### Category

- Kind: enum

| Value | Description |
|---|---|
| `REGISTERED` |  |
| `ACTIVATED` |  |
| `THIRD_PARTY` |  |
| `AWS_TYPES` |  |
| `AWS_MANAGED` |  |

### Change

- Kind: structure
- The `Change` structure describes the changes CloudFormation will perform if you execute the change set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ChangeType](shapes-1.md#changetype) | no |  | The type of entity that CloudFormation changes.<br>- `Resource` This change is for a resource. |
| `HookInvocationCount` | integer | no | range 1..100 | Is either `null`, if no Hooks invoke for the resource, or contains the number of Hooks that will invoke for the resource. |
| `ResourceChange` | [ResourceChange](shapes-1.md#resourcechange) | no |  | A `ResourceChange` structure that describes the resource and action that CloudFormation will perform. |

### ChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `Add` |  |
| `Modify` |  |
| `Remove` |  |
| `Import` |  |
| `Dynamic` |  |
| `SyncWithActual` |  |

### ChangeSetHook

- Kind: structure
- Specifies the resource, the Hook, and the Hook version to be invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationPoint` | [HookInvocationPoint](shapes-1.md#hookinvocationpoint) | no |  | The specific point in the provisioning process where the Hook is invoked. |
| `FailureMode` | [HookFailureMode](shapes-1.md#hookfailuremode) | no |  | Specify the Hook failure mode for non-compliant resources in the followings ways.<br>- `FAIL` Stops provisioning resources.<br>- `WARN` Allows provisioning to continue with a warning message. |
| `TypeName` | string | no | length 10..196 | The unique name for your Hook. Specifies a three-part namespace for your Hook, with a recommended pattern of `Organization::Service::Hook`.<br>Note:<br>The following organization namespaces are reserved and can't be used in your Hook type names:<br>- `Alexa`<br>- `AMZN`<br>- `Amazon`<br>- `ASK`<br>- `AWS`<br>- `Custom`<br>- `Dev` |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version ID of the type specified. |
| `TypeConfigurationVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version ID of the type configuration. |
| `TargetDetails` | [ChangeSetHookTargetDetails](shapes-1.md#changesethooktargetdetails) | no |  | Specifies details about the target that the Hook will run against. |

### ChangeSetHookResourceTargetDetails

- Kind: structure
- Specifies `RESOURCE` type target details for activated Hooks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogicalResourceId` | string | no |  | The resource's logical ID, which is defined in the stack's template. |
| `ResourceType` | string | no | length 1..256; pattern `^[a-zA-Z0-9]{2,64}::[a-zA-Z0-9]{2,64}::[a-zA-Z0-9]{2,64}$` | The type of CloudFormation resource, such as `AWS::S3::Bucket`. |
| `ResourceAction` | [ChangeAction](shapes-1.md#changeaction) | no |  | Specifies the action of the resource. |

### ChangeSetHookTargetDetails

- Kind: structure
- Specifies target details for an activated Hook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [HookTargetType](shapes-1.md#hooktargettype) | no |  | The Hook target type. |
| `ResourceTargetDetails` | [ChangeSetHookResourceTargetDetails](shapes-1.md#changesethookresourcetargetdetails) | no |  | Required if `TargetType` is `RESOURCE`. |

### ChangeSetHooksStatus

- Kind: enum

| Value | Description |
|---|---|
| `PLANNING` |  |
| `PLANNED` |  |
| `UNAVAILABLE` |  |

### ChangeSetNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified change set name or ID doesn't exit. To view valid change sets for a stack, use the `ListChangeSets` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### ChangeSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `DELETE_PENDING` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_COMPLETE` |  |
| `DELETE_FAILED` |  |
| `FAILED` |  |

### ChangeSetSummary

- Kind: structure
- The `ChangeSetSummary` structure describes a change set, its status, and the stack with which it's associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackId` | string | no |  | The ID of the stack with which the change set is associated. |
| `StackName` | string | no |  | The name of the stack with which the change set is associated. |
| `ChangeSetId` | string | no | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The ID of the change set. |
| `ChangeSetName` | string | no | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the change set. |
| `ExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | If the change set execution status is `AVAILABLE`, you can execute the change set. If you can't execute the change set, the status indicates why. For example, a change set might be in an `UNAVAILABLE` state because CloudFormation is still creating it or in an `OBSOLETE` state because the stack was already updated. |
| `Status` | [ChangeSetStatus](shapes-1.md#changesetstatus) | no |  | The state of the change set, such as `CREATE_PENDING`, `CREATE_COMPLETE`, or `FAILED`. |
| `StatusReason` | string | no |  | A description of the change set's status. For example, if your change set is in the `FAILED` state, CloudFormation shows the error message. |
| `CreationTime` | timestamp | no |  | The start time when the change set was created, in UTC. |
| `Description` | string | no | length 1..1024 | Descriptive information about the change set. |
| `IncludeNestedStacks` | boolean | no |  | Specifies the current setting of `IncludeNestedStacks` for the change set. |
| `ParentChangeSetId` | string | no | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The parent change set ID. |
| `RootChangeSetId` | string | no | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The root change set ID. |
| `ImportExistingResources` | boolean | no |  | Indicates if the change set imports resources that already exist. |

### ChangeSetType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE` |  |
| `IMPORT` |  |

### ChangeSource

- Kind: enum

| Value | Description |
|---|---|
| `ResourceReference` |  |
| `ParameterReference` |  |
| `ResourceAttribute` |  |
| `DirectModification` |  |
| `Automatic` |  |
| `NoModification` |  |

### ChangeType

- Kind: enum

| Value | Description |
|---|---|
| `Resource` |  |

### ConcurrencyMode

- Kind: enum

| Value | Description |
|---|---|
| `STRICT_FAILURE_TOLERANCE` |  |
| `SOFT_FAILURE_TOLERANCE` |  |

### ConcurrentResourcesLimitExceededException

- Kind: structure (error, client, HTTP 429)
- No more than 5 generated templates can be in an `InProgress` or `Pending` status at one time. This error is also returned if a generated template that is in an `InProgress` or `Pending` status is attempted to be updated or deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### CreatedButModifiedException

- Kind: structure (error, client, HTTP 409)
- The specified resource exists, but has been changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### DeletionMode

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `FORCE_DELETE_STACK` |  |

### DeploymentConfig

- Kind: structure
- The deployment configuration for a stack operation, including the deployment mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [DeploymentConfigMode](shapes-1.md#deploymentconfigmode) | no |  | Specifies the deployment mode for the stack operation. Possible values are:<br>- `STANDARD` - Use the standard deployment behavior, ensuring resources are ready to serve traffic before completing the operation. This is the default. You do not need to specify this value explicitly.<br>- `EXPRESS` - Complete the stack operation when resource configuration is applied, without waiting for resources to become ready to serve traffic. Resources continue becoming ready in the background. |
| `DisableRollback` | boolean | no |  | Specifies whether to disable rollback of the stack if the stack operation fails.<br>Default: `false` |

### DeploymentConfigMode

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `EXPRESS` |  |

### DeploymentMode

- Kind: enum

| Value | Description |
|---|---|
| `REVERT_DRIFT` |  |

### DeploymentTargets

- Kind: structure
- Specifies the Organizations accounts where you want to create, update, or delete stack instances. You can target either your entire organization or specific accounts using organizational units (OUs) and account filter options.<br>CloudFormation doesn't deploy stack instances to the organization management account, even if the organization management account is in your organization or in an OU in your organization.<br>When performing create operations, if you specify both `OrganizationalUnitIds` and `Accounts`, you must also specify the `AccountFilterType` property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accounts` | list<string> | no |  | The Amazon Web Services account IDs where you want to perform stack operations. How these accounts are used depends on the `AccountFilterType` property.<br>If you have many account numbers, you can provide those accounts using the `AccountsUrl` property instead. |
| `AccountsUrl` | string | no | length 1..5120; pattern `^(s3://\|http(s?)://).+$` | The Amazon S3 URL path to a file that contains a list of Amazon Web Services account IDs. The file format must be either `.csv` or `.txt`, and the data can be comma-separated or new-line-separated. There is currently a 10MB limit for the data (approximately 800,000 accounts).<br>This property serves the same purpose as `Accounts` but allows you to specify a large number of accounts. |
| `OrganizationalUnitIds` | list<string> | no |  | The organization root ID or organizational unit (OU) IDs where you want to perform stack operations. CloudFormation will perform operations on accounts within these OUs and their child OUs. |
| `AccountFilterType` | [AccountFilterType](shapes-1.md#accountfiltertype) | no |  | Refines which accounts will have stack operations performed on them by specifying how to use the `Accounts` and `OrganizationalUnitIds` properties together.<br>The following values determine how CloudFormation selects target accounts:<br>- `INTERSECTION`: Performs stack operations only on specific individual accounts within the selected OUs. Only accounts that are both specified in the `Accounts` property and belong to the specified OUs will be targeted.<br>- `DIFFERENCE`: Performs stack operations on all accounts in the selected OUs except for specific accounts listed in the `Accounts` property. This enables you to exclude certain accounts within an OU, such as suspended accounts.<br>- `UNION`: Performs stack operations on the specified OUs plus additional individual accounts listed in the `Accounts` property. This is the default value if `AccountFilterType` is not provided. This lets you target an entire OU and individual accounts from a different OU in one request. Note that `UNION` is not supported for `CreateStackInstances` operations.<br>- `NONE`: Performs stack operations on all accounts in the specified organizational units (OUs). |

### DeprecatedStatus

- Kind: enum

| Value | Description |
|---|---|
| `LIVE` |  |
| `DEPRECATED` |  |

### DetailedStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONFIGURATION_COMPLETE` |  |
| `VALIDATION_FAILED` |  |

### DifferenceType

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `REMOVE` |  |
| `NOT_EQUAL` |  |

### DriftIgnoredReason

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED_BY_AWS` |  |
| `WRITE_ONLY_PROPERTY` |  |
| `SENSITIVE_PROPERTY` |  |

### EvaluationType

- Kind: enum

| Value | Description |
|---|---|
| `Static` |  |
| `Dynamic` |  |

### EventFilter

- Kind: structure
- Event filter allows you to focus on specific events in an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailedEvents` | boolean | no |  | When set to true, only returns failed events within the operation. This helps quickly identify root causes for a failed operation. |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `STACK_EVENT` |  |
| `PROGRESS_EVENT` |  |
| `VALIDATION_ERROR` |  |
| `PROVISIONING_ERROR` |  |
| `HOOK_INVOCATION_ERROR` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNAVAILABLE` |  |
| `AVAILABLE` |  |
| `EXECUTE_IN_PROGRESS` |  |
| `EXECUTE_COMPLETE` |  |
| `EXECUTE_FAILED` |  |
| `OBSOLETE` |  |

### Export

- Kind: structure
- The `Export` structure describes the exported output values for a stack.<br>For more information, see [Get exported outputs from a deployed CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportingStackId` | string | no |  | The stack that contains the exported output name and value. |
| `Name` | string | no |  | The name of exported output value. Use this name and the `Fn::ImportValue` function to import the associated value into other stacks. The name is defined in the `Export` field in the associated stack's `Outputs` section. |
| `Value` | string | no |  | The value of the exported output, such as a resource physical ID. This value is defined in the `Export` field in the associated stack's `Outputs` section. |

### GeneratedTemplateDeletionPolicy

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |
| `RETAIN` |  |

### GeneratedTemplateNotFoundException

- Kind: structure (error, client, HTTP 404)
- The generated template was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### GeneratedTemplateResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETE` |  |

### GeneratedTemplateStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `UPDATE_PENDING` |  |
| `DELETE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `UPDATE_IN_PROGRESS` |  |
| `DELETE_IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETE` |  |

### GeneratedTemplateUpdateReplacePolicy

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |
| `RETAIN` |  |

### HandlerErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `NotUpdatable` |  |
| `InvalidRequest` |  |
| `AccessDenied` |  |
| `InvalidCredentials` |  |
| `AlreadyExists` |  |
| `NotFound` |  |
| `ResourceConflict` |  |
| `Throttling` |  |
| `ServiceLimitExceeded` |  |
| `NotStabilized` |  |
| `GeneralServiceException` |  |
| `ServiceInternalError` |  |
| `NetworkFailure` |  |
| `InternalFailure` |  |
| `InvalidTypeConfiguration` |  |
| `HandlerInternalFailure` |  |
| `NonCompliant` |  |
| `Unknown` |  |
| `UnsupportedTarget` |  |

### HookCategory

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `CUSTOM` |  |

### HookFailureMode

- Kind: enum

| Value | Description |
|---|---|
| `FAIL` |  |
| `WARN` |  |

### HookInvocationPoint

- Kind: enum

| Value | Description |
|---|---|
| `PRE_PROVISION` |  |

### HookResultNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified target doesn't have any requested Hook invocations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### HookResultSummary

- Kind: structure
- A `ListHookResults` call returns a summary of a Hook invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HookResultId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for this Hook invocation result. |
| `InvocationPoint` | [HookInvocationPoint](shapes-1.md#hookinvocationpoint) | no |  | The specific point in the provisioning process where the Hook is invoked. |
| `FailureMode` | [HookFailureMode](shapes-1.md#hookfailuremode) | no |  | The failure mode of the invocation. |
| `TypeName` | string | no | length 10..196 | The name of the Hook that was invoked. |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version of the Hook that was invoked. |
| `TypeConfigurationVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version of the Hook configuration. |
| `Status` | [HookStatus](shapes-1.md#hookstatus) | no |  | The status of the Hook invocation. The following statuses are possible:<br>- `HOOK_IN_PROGRESS`: The Hook is currently running.<br>- `HOOK_COMPLETE_SUCCEEDED`: The Hook completed successfully.<br>- `HOOK_COMPLETE_FAILED`: The Hook completed but failed validation.<br>- `HOOK_FAILED`: The Hook encountered an error during execution. |
| `HookStatusReason` | string | no | length 1..1024 | A description of the Hook results status. For example, if the Hook result is in a failed state, this may contain additional information for the failed state. |
| `InvokedAt` | timestamp | no |  | The timestamp when the Hook was invoked.<br>Only shown in responses when the request does not specify `TargetType` and `TargetId` filters. |
| `TargetType` | [ListHookResultsTargetType](shapes-1.md#listhookresultstargettype) | no |  | The target type that the Hook was invoked against. |
| `TargetId` | string | no | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the Hook invocation target. |
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/hook/[A-Za-z0-9-]+/?$` | The ARN of the Hook that was invoked. |
| `HookExecutionTarget` | string | no | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the target stack or request token of the Cloud Control API operation.<br>Only shown in responses when the request does not specify `TargetType` and `TargetId` filters. |
| `HookCategory` | [HookCategory](shapes-1.md#hookcategory) | no |  | The category of the Hook, either `MANAGED` or `CUSTOM`. |

### HookStatus

- Kind: enum

| Value | Description |
|---|---|
| `HOOK_IN_PROGRESS` |  |
| `HOOK_COMPLETE_SUCCEEDED` |  |
| `HOOK_COMPLETE_FAILED` |  |
| `HOOK_FAILED` |  |

### HookTarget

- Kind: structure
- The `HookTarget` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [HookTargetType](shapes-1.md#hooktargettype) | yes |  | The target type. |
| `TargetTypeName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9]{2,64}::[a-zA-Z0-9]{2,64}::[a-zA-Z0-9]{2,64}$` | The target name, for example, `AWS::S3::Bucket`. |
| `TargetId` | string | yes | length 1..256; pattern `^[^_]*$` | The unique identifier of the Hook invocation target. |
| `Action` | [HookTargetAction](shapes-1.md#hooktargetaction) | yes |  | The action that invoked the Hook. |

### HookTargetAction

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE` |  |
| `DELETE` |  |
| `IMPORT` |  |

### HookTargetType

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE` |  |

### IdentityProvider

- Kind: enum

| Value | Description |
|---|---|
| `AWS_Marketplace` |  |
| `GitHub` |  |
| `Bitbucket` |  |

### InsufficientCapabilitiesException

- Kind: structure (error, client, HTTP 400)
- The template contains resources with capabilities that weren't specified in the Capabilities parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### InvalidChangeSetStatusException

- Kind: structure (error, client, HTTP 400)
- The specified change set can't be used to update the stack. For example, the change set status might be `CREATE_IN_PROGRESS`, or the stack status might be `UPDATE_IN_PROGRESS`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### InvalidOperationException

- Kind: structure (error, client, HTTP 400)
- The specified operation isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### InvalidStateTransitionException

- Kind: structure (error, client, HTTP 400)
- Error reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). CloudFormation doesn't return this error to users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The quota for the resource has already been reached.<br>For information about resource and stack limitations, see [CloudFormation quotas](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### ListHookResultsTargetType

- Kind: enum

| Value | Description |
|---|---|
| `CHANGE_SET` |  |
| `STACK` |  |
| `RESOURCE` |  |
| `CLOUD_CONTROL` |  |

### LiveResourceDrift

- Kind: structure
- Contains drift information for a resource property, including actual value, previous deployment value, and drift detection timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PreviousValue` | string | no |  | The configuration value from the previous CloudFormation deployment. |
| `ActualValue` | string | no |  | The current live configuration value of the resource property. |
| `DriftDetectionTimestamp` | timestamp | no |  | The timestamp when drift was detected for this resource property. |

### LoggingConfig

- Kind: structure
- Contains logging configuration information for an extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogRoleArn` | string | yes | length 1..256; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the role that CloudFormation should assume when sending log entries to CloudWatch Logs. |
| `LogGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The Amazon CloudWatch Logs group to which CloudFormation sends error logging information when invoking the extension's handlers. |

### ManagedExecution

- Kind: structure
- Describes whether StackSets performs non-conflicting operations concurrently and queues conflicting operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Active` | boolean | no |  | When `true`, CloudFormation performs non-conflicting operations concurrently and queues conflicting operations. After conflicting operations finish, CloudFormation starts queued operations in request order.<br>Note:<br>If there are already running or queued operations, CloudFormation queues all incoming operations even if they are non-conflicting.<br>You can't modify your StackSet's execution configuration while there are running or queued operations for that StackSet.<br>When `false` (default), StackSets performs one operation at a time in request order. |

### ModuleInfo

- Kind: structure
- Contains information about the module from which the resource was created, if the resource was created from a module included in the stack template.<br>For more information about modules, see [Create reusable resource configurations that can be included across templates with CloudFormation modules](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/modules.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeHierarchy` | string | no |  | A concatenated list of the module type or types that contains the resource. Module types are listed starting with the inner-most nested module, and separated by `/`.<br>In the following example, the resource was created from a module of type `AWS::First::Example::MODULE`, that's nested inside a parent module of type `AWS::Second::Example::MODULE`.<br>`AWS::First::Example::MODULE/AWS::Second::Example::MODULE` |
| `LogicalIdHierarchy` | string | no |  | A concatenated list of the logical IDs of the module or modules that contains the resource. Modules are listed starting with the inner-most nested module, and separated by `/`.<br>In the following example, the resource was created from a module, `moduleA`, that's nested inside a parent module, `moduleB`.<br>`moduleA/moduleB`<br>For more information, see [Reference module resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/module-ref-resources.html) in the CloudFormation User Guide. |

### NameAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- The specified name is already in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### OnFailure

- Kind: enum

| Value | Description |
|---|---|
| `DO_NOTHING` |  |
| `ROLLBACK` |  |
| `DELETE` |  |

### OnStackFailure

- Kind: enum

| Value | Description |
|---|---|
| `DO_NOTHING` |  |
| `ROLLBACK` |  |
| `DELETE` |  |

### OperationEntry

- Kind: structure
- Contains information about a CloudFormation operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationType` | [OperationType](shapes-1.md#operationtype) | no |  | The type of operation. |
| `OperationId` | string | no |  | The unique identifier for the operation. |

### OperationEvent

- Kind: structure
- Contains detailed information about an event that occurred during a CloudFormation operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no |  | A unique identifier for this event. |
| `StackId` | string | no |  | The unique ID name of the instance of the stack. |
| `OperationId` | string | no |  | The unique identifier of the operation this event belongs to. |
| `OperationType` | [OperationType](shapes-1.md#operationtype) | no |  | The type of operation. |
| `OperationStatus` | [BeaconStackOperationStatus](shapes-1.md#beaconstackoperationstatus) | no |  | The current status of the operation. |
| `EventType` | [EventType](shapes-1.md#eventtype) | no |  | The type of event. |
| `LogicalResourceId` | string | no |  | The logical name of the resource as specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of a resource. |
| `ResourceType` | string | no | length 1..256 | Type of resource. |
| `Timestamp` | timestamp | no |  | Time the status was updated. |
| `StartTime` | timestamp | no |  | The time when the event started. |
| `EndTime` | timestamp | no |  | The time when the event ended. |
| `ResourceStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | Current status of the resource. |
| `ResourceStatusReason` | string | no |  | Success or failure message associated with the resource. |
| `ResourceProperties` | string | no |  | The properties used to create the resource. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for the request that initiated this operation. |
| `HookType` | string | no | length 1..255 | The type name of the Hook that was invoked. |
| `HookStatus` | [HookStatus](shapes-1.md#hookstatus) | no |  | The status of the Hook invocation. |
| `HookStatusReason` | string | no | length 1..1024 | Additional information about the Hook status. |
| `HookInvocationPoint` | [HookInvocationPoint](shapes-1.md#hookinvocationpoint) | no |  | The point in the operation lifecycle when the Hook was invoked. |
| `HookFailureMode` | [HookFailureMode](shapes-1.md#hookfailuremode) | no |  | Specifies how Hook failures are handled. |
| `DetailedStatus` | [DetailedStatus](shapes-1.md#detailedstatus) | no |  | Additional status information about the operation. |
| `ValidationFailureMode` | [HookFailureMode](shapes-1.md#hookfailuremode) | no |  | Specifies how validation failures are handled. |
| `ValidationName` | string | no |  | The name of the validation that was performed. |
| `ValidationStatus` | [ValidationStatus](shapes-2.md#validationstatus) | no |  | The status of the validation. |
| `ValidationStatusReason` | string | no |  | Additional information about the validation status. |
| `ValidationPath` | string | no |  | The path within the resource where the validation was applied. |

### OperationIdAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- The specified operation ID already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### OperationInProgressException

- Kind: structure (error, client, HTTP 409)
- Another operation is currently in progress for this StackSet. Only one operation can be performed for a stack set at a given time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### OperationNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified ID refers to an operation that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### OperationResultFilter

- Kind: structure
- The status that operation results are filtered by.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OperationResultFilterName](shapes-1.md#operationresultfiltername) | no |  | The type of filter to apply. |
| `Values` | string | no | length 6..9; pattern `^\S{6,9}$` | The value to filter by. |

### OperationResultFilterName

- Kind: enum

| Value | Description |
|---|---|
| `OPERATION_RESULT_STATUS` |  |

### OperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### OperationStatusCheckFailedException

- Kind: structure (error, client, HTTP 400)
- Error reserved for use by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). CloudFormation doesn't return this error to users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_STACK` |  |
| `UPDATE_STACK` |  |
| `DELETE_STACK` |  |
| `CONTINUE_ROLLBACK` |  |
| `ROLLBACK` |  |
| `CREATE_CHANGESET` |  |

### OrganizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `DISABLED_PERMANENTLY` |  |

### Output

- Kind: structure
- The `Output` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputKey` | string | no |  | The key associated with the output. |
| `OutputValue` | string | no |  | The value associated with the output. |
| `Description` | string | no | length 1..1024 | User defined description associated with the output. |
| `ExportName` | string | no |  | The name of the export associated with the output. |

### Parameter

- Kind: structure
- The `Parameter` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterKey` | string | no |  | The key associated with the parameter. If you don't specify a key and value for a particular parameter, CloudFormation uses the default value that's specified in your template. |
| `ParameterValue` | string | no |  | The input value associated with the parameter. |
| `UsePreviousValue` | boolean | no |  | During a stack update, use the existing parameter value that the stack is using for a given parameter key. If you specify `true`, do not specify a parameter value. |
| `ResolvedValue` | string | no |  | Read-only. The value that corresponds to a Systems Manager parameter key. This field is returned only for Systems Manager parameter types in the template. For more information, see [Specify existing resources at runtime with CloudFormation-supplied parameter types](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-supplied-parameter-types.html) in the CloudFormation User Guide. |

### ParameterConstraints

- Kind: structure
- A set of criteria that CloudFormation uses to validate parameter values. Although other constraints might be defined in the stack template, CloudFormation returns only the `AllowedValues` property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedValues` | list<string> | no |  | A list of values that are permitted for a parameter. |

### ParameterDeclaration

- Kind: structure
- The `ParameterDeclaration` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterKey` | string | no |  | The name that's associated with the parameter. |
| `DefaultValue` | string | no |  | The default value of the parameter. |
| `ParameterType` | string | no |  | The type of parameter. |
| `NoEcho` | boolean | no |  | Flag that indicates whether the parameter value is shown as plain text in logs and in the Amazon Web Services Management Console. |
| `Description` | string | no | length 1..1024 | The description that's associate with the parameter. |
| `ParameterConstraints` | [ParameterConstraints](shapes-1.md#parameterconstraints) | no |  | The criteria that CloudFormation uses to validate parameter values. |

### PermissionModels

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_MANAGED` |  |
| `SELF_MANAGED` |  |

### PhysicalResourceIdContextKeyValuePair

- Kind: structure
- Context information that enables CloudFormation to uniquely identify a resource. CloudFormation uses context key-value pairs in cases where a resource's logical and physical IDs aren't enough to uniquely identify that resource. Each context key-value pair specifies a resource that contains the targeted resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | The resource context key. |
| `Value` | string | yes |  | The resource context value. |

### PolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `Delete` |  |
| `Retain` |  |
| `Snapshot` |  |
| `ReplaceAndDelete` |  |
| `ReplaceAndRetain` |  |
| `ReplaceAndSnapshot` |  |

### PropertyDifference

- Kind: structure
- Information about a resource property whose actual value differs from its expected value, as defined in the stack template and any values specified as template parameters. These will be present only for resources whose `StackResourceDriftStatus` is `MODIFIED`. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyPath` | string | yes |  | The fully-qualified path to the resource property. |
| `ExpectedValue` | string | yes |  | The expected property value of the resource property, as defined in the stack template and any values specified as template parameters. |
| `ActualValue` | string | yes |  | The actual property value of the resource property. |
| `DifferenceType` | [DifferenceType](shapes-1.md#differencetype) | yes |  | The type of property difference.<br>- `ADD`: A value has been added to a resource property that's an array or list data type.<br>- `REMOVE`: The property has been removed from the current resource configuration.<br>- `NOT_EQUAL`: The current property value differs from its expected value (as defined in the stack template and any values specified as template parameters). |

### ProvisioningType

- Kind: enum

| Value | Description |
|---|---|
| `NON_PROVISIONABLE` |  |
| `IMMUTABLE` |  |
| `FULLY_MUTABLE` |  |

### PublisherStatus

- Kind: enum

| Value | Description |
|---|---|
| `VERIFIED` |  |
| `UNVERIFIED` |  |

### RegionConcurrencyType

- Kind: enum

| Value | Description |
|---|---|
| `SEQUENTIAL` |  |
| `PARALLEL` |  |

### RegionalStackInstancesDeployment

- Kind: structure
- Provides visibility into the stack instances deployment stage for a single Region, including per-stack-instance progress counts and a completion percentage for that Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StageStatus](shapes-2.md#stagestatus) | no |  | The status of the stack instances deployment stage can be one of the following values:<br>- `NOT_APPLICABLE`: The operation does not deploy stack instances, such as a drift detection operation.<br>- `NOT_STARTED`: Stack instances deployment has not started. The operation is still provisioning roles, has not begun, or failed before this stage was reached.<br>- `IN_PROGRESS`: At least one stack instance has started deploying.<br>- `SUCCEEDED`: Deployment finished and succeeded for all stack instances that were not skipped.<br>- `PARTIAL_SUCCESS`: Deployment finished with a mix of succeeded, failed, and canceled stack instances.<br>- `FAILED`: Deployment finished and every stack instance that was not skipped failed or was canceled. |
| `SucceededStackInstancesCount` | integer | no | range 0.. | The number of stack instances that deployed successfully in this Region. |
| `FailedStackInstancesCount` | integer | no | range 0.. | The number of stack instances that failed to deploy in this Region. |
| `CompletedStackInstancesCount` | integer | no | range 0.. | The number of stack instances in this Region that have reached a final state. This count includes stack instances that succeeded, failed, were skipped, or were canceled. |
| `PendingStackInstancesCount` | integer | no | range 0.. | The number of stack instances in this Region that have not reached a final state. This is the total number of stack instances in this Region minus the completed count. |
| `CancelledStackInstancesCount` | integer | no | range 0.. | The number of stack instances in this Region that were canceled because the operation exceeded its failure tolerance or was stopped. |
| `SkippedStackInstancesCount` | integer | no | range 0.. | The number of stack instances in this Region that were skipped because role provisioning failed for their target account. |
| `TotalStackInstancesCount` | integer | no | range 0.. | The total number of stack instances targeted by this operation in this Region. |
| `PercentageCompleted` | double | no | range 0..100 | The percentage of stack instances in this Region that have reached a final state. |

### RegionalStages

- Kind: structure
- Contains the progress information for the individual stages of a StackSet operation in a single Region. Currently reports the stack instances deployment stage for the Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionalStackInstancesDeployment` | [RegionalStackInstancesDeployment](shapes-1.md#regionalstackinstancesdeployment) | no |  | The progress detail for the stack instances deployment stage in this Region. |

### RegionalStatusDetail

- Kind: structure
- Contains the progress detail for a single Region of a StackSet operation. This information is returned only by DescribeStackSetOperation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Stages` | [RegionalStages](shapes-1.md#regionalstages) | no |  | The progress information for the individual stages of the operation in this Region. |

### RegistrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### RegistryType

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE` |  |
| `MODULE` |  |
| `HOOK` |  |

### Replacement

- Kind: enum

| Value | Description |
|---|---|
| `True` |  |
| `False` |  |
| `Conditional` |  |

### RequiredActivatedType

- Kind: structure
- For extensions that are modules, a public third-party extension that must be activated in your account in order for the module itself to be activated.<br>For more information, see [Requirements for activating third-party public modules](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/module-versioning.html#requirements-for-modules) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeNameAlias` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | An alias assigned to the public extension, in this account and Region. If you specify an alias for the extension, CloudFormation treats the alias as the extension type name within this account and Region. You must use the alias to refer to the extension in your templates, API calls, and CloudFormation console. |
| `OriginalTypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The type name of the public extension.<br>If you specified a `TypeNameAlias` when enabling the extension in this account and Region, CloudFormation treats that alias as the extension's type name within the account and Region, not the type name of the public extension. For more information, see [Use aliases to refer to extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-alias) in the CloudFormation User Guide. |
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The publisher ID of the extension publisher. |
| `SupportedMajorVersions` | list<integer> | no |  | A list of the major versions of the extension type that the macro supports. |

### RequiresRecreation

- Kind: enum

| Value | Description |
|---|---|
| `Never` |  |
| `Conditionally` |  |
| `Always` |  |

### ResourceAttribute

- Kind: enum

| Value | Description |
|---|---|
| `Properties` |  |
| `Metadata` |  |
| `CreationPolicy` |  |
| `UpdatePolicy` |  |
| `DeletionPolicy` |  |
| `UpdateReplacePolicy` |  |
| `Tags` |  |

### ResourceChange

- Kind: structure
- The `ResourceChange` structure describes the resource and the action that CloudFormation will perform on it if you execute this change set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyAction` | [PolicyAction](shapes-1.md#policyaction) | no |  | The action that will be taken on the physical resource when the change set is executed.<br>- `Delete` The resource will be deleted.<br>- `Retain` The resource will be retained.<br>- `Snapshot` The resource will have a snapshot taken.<br>- `ReplaceAndDelete` The resource will be replaced and then deleted.<br>- `ReplaceAndRetain` The resource will be replaced and then retained.<br>- `ReplaceAndSnapshot` The resource will be replaced and then have a snapshot taken. |
| `Action` | [ChangeAction](shapes-1.md#changeaction) | no |  | The action that CloudFormation takes on the resource, such as `Add` (adds a new resource), `Modify` (changes a resource), `Remove` (deletes a resource), `Import` (imports a resource), `Dynamic` (exact action for the resource can't be determined), or `SyncWithActual` (resource will not be changed, only CloudFormation metadata will change). |
| `LogicalResourceId` | string | no |  | The resource's logical ID, which is defined in the stack's template. |
| `PhysicalResourceId` | string | no |  | The resource's physical ID (resource name). Resources that you are adding don't have physical IDs because they haven't been created. |
| `ResourceType` | string | no | length 1..256 | The type of CloudFormation resource, such as `AWS::S3::Bucket`. |
| `Replacement` | [Replacement](shapes-1.md#replacement) | no |  | For the `Modify` action, indicates whether CloudFormation will replace the resource by creating a new one and deleting the old one. This value depends on the value of the `RequiresRecreation` property in the `ResourceTargetDefinition` structure. For example, if the `RequiresRecreation` field is `Always` and the `Evaluation` field is `Static`, `Replacement` is `True`. If the `RequiresRecreation` field is `Always` and the `Evaluation` field is `Dynamic`, `Replacement` is `Conditional`.<br>If you have multiple changes with different `RequiresRecreation` values, the `Replacement` value depends on the change with the most impact. A `RequiresRecreation` value of `Always` has the most impact, followed by `Conditional`, and then `Never`. |
| `Scope` | list<[ResourceAttribute](shapes-1.md#resourceattribute)> | no |  | For the `Modify` action, indicates which resource attribute is triggering this update, such as a change in the resource attribute's `Metadata`, `Properties`, or `Tags`. |
| `ResourceDriftStatus` | [StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus) | no |  | The drift status of the resource. Valid values:<br>- `IN_SYNC` – The resource matches its template definition.<br>- `MODIFIED` – Resource properties were modified outside CloudFormation.<br>- `DELETED` – The resource was deleted outside CloudFormation.<br>- `NOT_CHECKED` – CloudFormation doesn’t currently return this value.<br>- `UNKNOWN` – Drift status could not be determined.<br>- `UNSUPPORTED` – Resource type does not support actual state comparison.<br>Only present for drift-aware change sets. |
| `ResourceDriftIgnoredAttributes` | list<[ResourceDriftIgnoredAttribute](shapes-1.md#resourcedriftignoredattribute)> | no |  | List of resource attributes for which drift was ignored. |
| `Details` | list<[ResourceChangeDetail](shapes-1.md#resourcechangedetail)> | no |  | For the `Modify` action, a list of `ResourceChangeDetail` structures that describes the changes that CloudFormation will make to the resource. |
| `ChangeSetId` | string | no | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The change set ID of the nested change set. |
| `ModuleInfo` | [ModuleInfo](shapes-1.md#moduleinfo) | no |  | Contains information about the module from which the resource was created, if the resource was created from a module included in the stack template. |
| `BeforeContext` | string | no |  | An encoded JSON string that contains the context of the resource before the change is executed. |
| `AfterContext` | string | no |  | An encoded JSON string that contains the context of the resource after the change is executed. |
| `PreviousDeploymentContext` | string | no |  | Information about the resource's state from the previous CloudFormation deployment. |

### ResourceChangeDetail

- Kind: structure
- For a resource with `Modify` as the action, the `ResourceChange` structure describes the changes CloudFormation will make to that resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [ResourceTargetDefinition](shapes-1.md#resourcetargetdefinition) | no |  | A `ResourceTargetDefinition` structure that describes the field that CloudFormation will change and whether the resource will be recreated. |
| `Evaluation` | [EvaluationType](shapes-1.md#evaluationtype) | no |  | Indicates whether CloudFormation can determine the target value, and whether the target value will change before you execute a change set.<br>For `Static` evaluations, CloudFormation can determine that the target value will change, and its value. For example, if you directly modify the `InstanceType` property of an EC2 instance, CloudFormation knows that this property value will change, and its value, so this is a `Static` evaluation.<br>For `Dynamic` evaluations, can't determine the target value because it depends on the result of an intrinsic function, such as a `Ref` or `Fn::GetAtt` intrinsic function, when the stack is updated. For example, if your template includes a reference to a resource that's conditionally recreated, the value of the reference (the physical ID of the resource) might change, depending on if the resource is recreated. If the resource is recreated, it will have a new physical ID, so all references to that resource will also be updated. |
| `ChangeSource` | [ChangeSource](shapes-1.md#changesource) | no |  | The group to which the `CausingEntity` value belongs. There are five entity groups:<br>- `ResourceReference` entities are `Ref` intrinsic functions that refer to resources in the template, such as `{ "Ref" : "MyEC2InstanceResource" }`.<br>- `ParameterReference` entities are `Ref` intrinsic functions that get template parameter values, such as `{ "Ref" : "MyPasswordParameter" }`.<br>- `ResourceAttribute` entities are `Fn::GetAtt` intrinsic functions that get resource attribute values, such as `{ "Fn::GetAtt" : [ "MyEC2InstanceResource", "PublicDnsName" ] }`.<br>- `DirectModification` entities are changes that are made directly to the template.<br>- `Automatic` entities are `AWS::CloudFormation::Stack` resource types, which are also known as nested stacks. If you made no changes to the `AWS::CloudFormation::Stack` resource, CloudFormation sets the `ChangeSource` to `Automatic` because the nested stack's template might have changed. Changes to a nested stack's template aren't visible to CloudFormation until you run an update on the parent stack.<br>- `NoModification` entities are changes made to the template that matches the actual state of the resource. |
| `CausingEntity` | string | no |  | The identity of the entity that triggered this change. This entity is a member of the group that's specified by the `ChangeSource` field. For example, if you modified the value of the `KeyPairName` parameter, the `CausingEntity` is the name of the parameter (`KeyPairName`).<br>If the `ChangeSource` value is `DirectModification`, no value is given for `CausingEntity`. |

### ResourceDefinition

- Kind: structure
- A resource included in a generated template. This data type is used with the `CreateGeneratedTemplate` and `UpdateGeneratedTemplate` API actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | length 1..256 | The type of the resource, such as `AWS::DynamoDB::Table`. For the list of supported resources, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) in the CloudFormation User Guide |
| `LogicalResourceId` | string | no |  | The logical resource id for this resource in the generated template. |
| `ResourceIdentifier` | map<string, string> | yes | length 1..256 | A list of up to 256 key-value pairs that identifies the scanned resource. The key is the name of one of the primary identifiers for the resource. (Primary identifiers are specified in the `primaryIdentifier` list in the resource schema.) The value is the value of that primary identifier. For example, for a `AWS::DynamoDB::Table` resource, the primary identifiers is `TableName` so the key-value pair could be `"TableName": "MyDDBTable"`. For more information, see [primaryIdentifier](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-primaryidentifier) in the CloudFormation Command Line Interface (CLI) User Guide. |

### ResourceDetail

- Kind: structure
- Details about a resource in a generated template

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The type of the resource, such as `AWS::DynamoDB::Table`. For the list of supported resources, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) In the CloudFormation User Guide |
| `LogicalResourceId` | string | no |  | The logical id for this resource in the final generated template. |
| `ResourceIdentifier` | map<string, string> | no | length 1..256 | A list of up to 256 key-value pairs that identifies the resource in the generated template. The key is the name of one of the primary identifiers for the resource. (Primary identifiers are specified in the `primaryIdentifier` list in the resource schema.) The value is the value of that primary identifier. For example, for a `AWS::DynamoDB::Table` resource, the primary identifiers is `TableName` so the key-value pair could be `"TableName": "MyDDBTable"`. For more information, see [primaryIdentifier](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-primaryidentifier) in the CloudFormation Command Line Interface (CLI) User Guide. |
| `ResourceStatus` | [GeneratedTemplateResourceStatus](shapes-1.md#generatedtemplateresourcestatus) | no |  | Status of the processing of a resource in a generated template.<br>InProgress<br>The resource processing is still in progress.<br>Complete<br>The resource processing is complete.<br>Pending<br>The resource processing is pending.<br>Failed<br>The resource processing has failed. |
| `ResourceStatusReason` | string | no |  | The reason for the resource detail, providing more information if a failure happened. |
| `Warnings` | list<[WarningDetail](shapes-2.md#warningdetail)> | no |  | The warnings generated for this resource. |

### ResourceDriftIgnoredAttribute

- Kind: structure
- The `ResourceDriftIgnoredAttribute` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | Path of the resource attribute for which drift was ignored. |
| `Reason` | [DriftIgnoredReason](shapes-1.md#driftignoredreason) | no |  | Reason why drift was ignored for the attribute, can have 3 possible values:<br>- `WRITE_ONLY_PROPERTY` – Property is not included in read response for the resource’s live state.<br>- `MANAGED_BY_AWS` – Property is managed by an Amazon Web Services service and is expected to be dynamically modified.<br>- `SENSITIVE_PROPERTY` – Property has a sensitive value, such as an Amazon Web Services Secrets Manager value. |

### ResourceIdentifierSummary

- Kind: structure
- Describes the target resources of a specific type in your import template (for example, all `AWS::S3::Bucket` resources) and the properties you can provide during the import to identify resources of that type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The template resource type of the target resources, such as `AWS::S3::Bucket`. |
| `LogicalResourceIds` | list<string> | no | length 1..200 | The logical IDs of the target resources of the specified `ResourceType`, as defined in the import template. |
| `ResourceIdentifiers` | list<string> | no |  | The resource properties you can provide during the import to identify your target resources. For example, `BucketName` is a possible identifier property for `AWS::S3::Bucket` resources. |

### ResourceLocation

- Kind: structure
- The location of the resource in a stack template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name associated with the stack. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource specified in the template. |

### ResourceMapping

- Kind: structure
- Specifies the current source of the resource and the destination of where it will be moved to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [ResourceLocation](shapes-1.md#resourcelocation) | yes |  | The source stack `StackName` and `LogicalResourceId` for the resource being refactored. |
| `Destination` | [ResourceLocation](shapes-1.md#resourcelocation) | yes |  | The destination stack `StackName` and `LogicalResourceId` for the resource being refactored. |

### ResourceScanInProgressException

- Kind: structure (error, client, HTTP 400)
- A resource scan is currently in progress. Only one can be run at a time for an account in a Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### ResourceScanLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The limit on resource scans has been exceeded. Reasons include:<br>- Exceeded the daily quota for resource scans.<br>- A resource scan recently failed. You must wait 10 minutes before starting a new resource scan.<br>- The last resource scan failed after exceeding 100,000 resources. When this happens, you must wait 24 hours before starting a new resource scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### ResourceScanNotFoundException

- Kind: structure (error, client, HTTP 400)
- The resource scan was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### ResourceScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETE` |  |
| `EXPIRED` |  |

### ResourceScanSummary

- Kind: structure
- A summary of the resource scan. This is returned by the `ListResourceScan` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceScanId` | string | no |  | The Amazon Resource Name (ARN) of the resource scan. |
| `Status` | [ResourceScanStatus](shapes-1.md#resourcescanstatus) | no |  | Status of the resource scan.<br>IN_PROGRESS<br>The resource scan is still in progress.<br>COMPLETE<br>The resource scan is complete.<br>EXPIRED<br>The resource scan has expired.<br>FAILED<br>The resource scan has failed. |
| `StatusReason` | string | no |  | The reason for the resource scan status, providing more information if a failure happened. |
| `StartTime` | timestamp | no |  | The time that the resource scan was started. |
| `EndTime` | timestamp | no |  | The time that the resource scan was finished. |
| `PercentageCompleted` | double | no |  | The percentage of the resource scan that has been completed. |
| `ScanType` | [ScanType](shapes-2.md#scantype) | no |  | The scan type that has been completed. |

### ResourceSignalStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILURE` |  |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `CREATE_COMPLETE` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |
| `DELETE_COMPLETE` |  |
| `DELETE_SKIPPED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_FAILED` |  |
| `UPDATE_COMPLETE` |  |
| `IMPORT_FAILED` |  |
| `IMPORT_COMPLETE` |  |
| `IMPORT_IN_PROGRESS` |  |
| `IMPORT_ROLLBACK_IN_PROGRESS` |  |
| `IMPORT_ROLLBACK_FAILED` |  |
| `IMPORT_ROLLBACK_COMPLETE` |  |
| `EXPORT_FAILED` |  |
| `EXPORT_COMPLETE` |  |
| `EXPORT_IN_PROGRESS` |  |
| `EXPORT_ROLLBACK_IN_PROGRESS` |  |
| `EXPORT_ROLLBACK_FAILED` |  |
| `EXPORT_ROLLBACK_COMPLETE` |  |
| `UPDATE_ROLLBACK_IN_PROGRESS` |  |
| `UPDATE_ROLLBACK_COMPLETE` |  |
| `UPDATE_ROLLBACK_FAILED` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_COMPLETE` |  |
| `ROLLBACK_FAILED` |  |

### ResourceTargetDefinition

- Kind: structure
- The field that CloudFormation will change, such as the name of a resource's property, and whether the resource will be recreated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [ResourceAttribute](shapes-1.md#resourceattribute) | no |  | Indicates which resource attribute is triggering this update, such as a change in the resource attribute's `Metadata`, `Properties`, or `Tags`. |
| `Name` | string | no |  | If the `Attribute` value is `Properties`, the name of the property. For all other attributes, the value is null. |
| `RequiresRecreation` | [RequiresRecreation](shapes-1.md#requiresrecreation) | no |  | If the `Attribute` value is `Properties`, indicates whether a change to this property causes the resource to be recreated. The value can be `Never`, `Always`, or `Conditionally`. To determine the conditions for a `Conditionally` recreation, see the update behavior for that property in the [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `Path` | string | no |  | The property path of the property. |
| `BeforeValue` | string | no |  | The value of the property before the change is executed. Large values can be truncated. |
| `AfterValue` | string | no |  | The value of the property after the change is executed. Large values can be truncated. |
| `BeforeValueFrom` | [BeforeValueFrom](shapes-1.md#beforevaluefrom) | no |  | Indicates the source of the before value. Valid values:<br>- `ACTUAL_STATE` – The before value represents current actual state.<br>- `PREVIOUS_DEPLOYMENT_STATE` – The before value represents the previous CloudFormation deployment state.<br>Only present for drift-aware change sets. |
| `AfterValueFrom` | [AfterValueFrom](shapes-1.md#aftervaluefrom) | no |  | Indicates the source of the after value. Valid value:<br>- `TEMPLATE` – The after value comes from the new template.<br>Only present for drift-aware change sets. |
| `Drift` | [LiveResourceDrift](shapes-1.md#liveresourcedrift) | no |  | Detailed drift information for the resource property, including actual values, previous deployment values, and drift detection timestamps. |
| `AttributeChangeType` | [AttributeChangeType](shapes-1.md#attributechangetype) | no |  | The type of change to be made to the property if the change is executed.<br>- `Add` The item will be added.<br>- `Remove` The item will be removed.<br>- `Modify` The item will be modified.<br>- `SyncWithActual` The drift status of this item will be reset but the item will not be modified. |

### ResourceToImport

- Kind: structure
- Describes the target resource of an import operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | length 1..256 | The type of resource to import into your stack, such as `AWS::S3::Bucket`. For a list of supported resource types, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) in the CloudFormation User Guide. |
| `LogicalResourceId` | string | yes |  | The logical ID of the target resource as specified in the template. |
| `ResourceIdentifier` | map<string, string> | yes | length 1..256 | A key-value pair that identifies the target resource. The key is an identifier property (for example, `BucketName` for `AWS::S3::Bucket` resources) and the value is the actual property value (for example, `MyS3Bucket`). |

### RoleProvisioning

- Kind: structure
- Provides visibility into the role provisioning stage of a StackSet operation, including per-account progress counts and a completion percentage. For operations that do not provision IAM roles in target accounts, the `Status` is `NOT_APPLICABLE` and the progress counts are omitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StageStatus](shapes-2.md#stagestatus) | no |  | The status of the role provisioning stage can be one of the following values:<br>- `NOT_APPLICABLE`: The operation does not provision roles. This includes self-managed operations and service-managed operations whose configuration does not require role provisioning.<br>- `NOT_STARTED`: Role provisioning has not started. The operation has not begun resolving target accounts, or it failed or stopped before the total number of target accounts was resolved.<br>- `IN_PROGRESS`: Role provisioning is actively processing target accounts.<br>- `SUCCEEDED`: Role provisioning finished and succeeded for all target accounts.<br>- `PARTIAL_SUCCESS`: Role provisioning finished, but succeeded for only a subset of target accounts; one or more accounts failed.<br>- `FAILED`: Role provisioning finished and failed for all target accounts. |
| `SucceededAccountsCount` | integer | no | range 0.. | The number of accounts for which role provisioning succeeded. |
| `FailedAccountsCount` | integer | no | range 0.. | The number of accounts for which role provisioning failed. |
| `CompletedAccountsCount` | integer | no | range 0.. | The number of accounts that have finished role provisioning, including both succeeded and failed accounts. |
| `PendingAccountsCount` | integer | no | range 0.. | The number of accounts that are still awaiting role provisioning. |
| `PercentageCompleted` | double | no | range 0..100 | The percentage of accounts that have completed role provisioning. |

### RollbackConfiguration

- Kind: structure
- Structure that contains the rollback triggers for CloudFormation to monitor during stack creation and updating operations, and for the specified monitoring period afterwards.<br>Rollback triggers enable you to have CloudFormation monitor the state of your application during stack creation and updating, and to roll back that operation if the application breaches the threshold of any of the alarms you've specified. For more information, see [Roll back your CloudFormation stack on alarm breach with rollback triggers](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-rollback-triggers.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackTriggers` | list<[RollbackTrigger](shapes-1.md#rollbacktrigger)> | no | length 0..5 | The triggers to monitor during stack creation or update actions.<br>By default, CloudFormation saves the rollback triggers specified for a stack and applies them to any subsequent update operations for the stack, unless you specify otherwise. If you do specify rollback triggers for this parameter, those triggers replace any list of triggers previously specified for the stack. This means:<br>- To use the rollback triggers previously specified for this stack, if any, don't specify this parameter.<br>- To specify new or updated rollback triggers, you must specify all the triggers that you want used for this stack, even triggers you've specified before (for example, when creating the stack or during a previous stack update). Any triggers that you don't include in the updated list of triggers are no longer applied to the stack.<br>- To remove all currently specified triggers, specify an empty list for this parameter.<br>If a specified trigger is missing, the entire stack operation fails and is rolled back. |
| `MonitoringTimeInMinutes` | integer | no | range 0..180 | The amount of time, in minutes, during which CloudFormation should monitor all the rollback triggers after the stack creation or update operation deploys all necessary resources.<br>The default is 0 minutes.<br>If you specify a monitoring period but don't specify any rollback triggers, CloudFormation still waits the specified period of time before cleaning up old resources after update operations. You can use this monitoring period to perform any manual stack validation desired, and manually cancel the stack creation or update (using [CancelUpdateStack](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CancelUpdateStack.html), for example) as necessary.<br>If you specify 0 for this parameter, CloudFormation still monitors the specified rollback triggers during stack creation and update operations. Then, for update operations, it begins disposing of old resources immediately once the operation completes. |

### RollbackTrigger

- Kind: structure
- A rollback trigger CloudFormation monitors during creation and updating of stacks. If any of the alarms you specify goes to ALARM state during the stack operation or within the specified monitoring period afterwards, CloudFormation rolls back the entire stack operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the rollback trigger.<br>If a specified trigger is missing, the entire stack operation fails and is rolled back. |
| `Type` | string | yes |  | The resource type of the rollback trigger. Specify either [AWS::CloudWatch::Alarm](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudwatch-alarm.html) or [AWS::CloudWatch::CompositeAlarm](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudwatch-compositealarm.html) resource types. |

### ScanFilter

- Kind: structure
- A filter that is used to specify which resource types to scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<string> | no | length 0..100 | An array of strings where each string represents an Amazon Web Services resource type you want to scan. Each string defines the resource type using the format `AWS::ServiceName::ResourceType`, for example, `AWS::DynamoDB::Table`. For the full list of supported resource types, see the [Resource type support](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) table in the CloudFormation User Guide.<br>To scan all resource types within a service, you can use a wildcard, represented by an asterisk (`*`). You can place an asterisk at only the end of the string, for example, `AWS::S3::*`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Corrected from the official docs: the model documentation of `ResourceScanSummary` says "This is returned by the ListResourceScan API action."; the operation is `ListResourceScans`; the model has no operation `ListResourceScan`. The AWS CloudFormation API Reference (ListResourceScans) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListResourceScans.html, retrieved 2026-12-02) states "List the resource scans from newest to oldest. By default it will return up to 10 resource scans.". The table keeps the model text.
- Source inconsistency: the model documentation of `ResourceDetail.ResourceStatus` lists `InProgress`, `Complete`, `Pending` and `Failed`; the actual values of [GeneratedTemplateResourceStatus](shapes-1.md#generatedtemplateresourcestatus) are `IN_PROGRESS`, `COMPLETE`, `PENDING` and `FAILED`. The table keeps the model text.

## Related

- [README](README.md)
