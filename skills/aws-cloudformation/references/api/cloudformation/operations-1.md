---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json
---

# AWS CloudFormation operations (cloudformation) (part 1/2)

## Signature / Usage

Operations of `cloudformation` (sdkId `CloudFormation`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ActivateOrganizationsAccess`

- Activate trusted access with Organizations. With trusted access between StackSets and Organizations activated, the management account has permissions to create and manage StackSets for your organization.
- HTTP: `POST /` with `Action=ActivateOrganizationsAccess`
- CLI: `aws cloudformation activate-organizations-access`
- boto3: `activate_organizations_access` (client `cloudformation`)
- IAM actions: `cloudformation:ActivateOrganizationsAccess`, `iam:CreateServiceLinkedRole`, `iam:GetRole`

Request (`ActivateOrganizationsAccessInput`):

(no members)

Response (`ActivateOrganizationsAccessOutput`):

(no members)

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception)

### `ActivateType`

- Activates a public third-party extension, such as a resource or module, to make it available for use in stack templates in your current account and Region. It can also create CloudFormation Hooks, which allow you to evaluate resource configurations before CloudFormation provisions them. Hooks integrate with both CloudFormation and Cloud Control API operations.<br>After you activate an extension, you can use [SetTypeConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html) to set specific properties for the extension.<br>To see which extensions have been activated, use [ListTypes](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListTypes.html). To see configuration details for an extension, use [DescribeType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeType.html).<br>For more information, see [Activate a third-party public extension in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public-activate-extension.html) in the CloudFormation User Guide. For information about creating Hooks, see the [CloudFormation Hooks User Guide](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html).
- HTTP: `POST /` with `Action=ActivateType`
- CLI: `aws cloudformation activate-type`
- boto3: `activate_type` (client `cloudformation`)
- IAM actions: `cloudformation:ActivateType`, `iam:PassRole`
- Idempotent

Request (`ActivateTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ThirdPartyType](shapes-2.md#thirdpartytype) | no |  | The extension type.<br>Conditional: You must specify `PublicTypeArn`, or `TypeName`, `Type`, and `PublisherId`. |
| `PublicTypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}::type/.+/[0-9a-zA-Z]{12,40}/.+$` | The Amazon Resource Name (ARN) of the public extension.<br>Conditional: You must specify `PublicTypeArn`, or `TypeName`, `Type`, and `PublisherId`. |
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The ID of the extension publisher.<br>Conditional: You must specify `PublicTypeArn`, or `TypeName`, `Type`, and `PublisherId`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify `PublicTypeArn`, or `TypeName`, `Type`, and `PublisherId`. |
| `TypeNameAlias` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | An alias to assign to the public extension in this account and Region. If you specify an alias for the extension, CloudFormation treats the alias as the extension type name within this account and Region. You must use the alias to refer to the extension in your templates, API calls, and CloudFormation console.<br>An extension alias must be unique within a given account and Region. You can activate the same public resource multiple times in the same account and Region, using different type name aliases. |
| `AutoUpdate` | boolean | no |  | Whether to automatically update the extension in this account and Region when a new minor version is published by the extension publisher. Major versions released by the publisher must be manually updated.<br>The default is `true`. |
| `LoggingConfig` | [LoggingConfig](shapes-1.md#loggingconfig) | no |  | Contains logging configuration information for an extension. |
| `ExecutionRoleArn` | string | no | length 1..256; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The name of the IAM execution role to use to activate the extension. |
| `VersionBump` | [VersionBump](shapes-2.md#versionbump) | no |  | Manually updates a previously-activated type to a new major or minor version, if available. You can also use this parameter to update the value of `AutoUpdate`.<br>- `MAJOR`: CloudFormation updates the extension to the newest major version, if one is available.<br>- `MINOR`: CloudFormation updates the extension to the newest minor version, if one is available. |
| `MajorVersion` | long | no | range 1..100000 | The major version of this extension you want to activate, if multiple major versions are available. The default is the latest major version. CloudFormation uses the latest available minor version of the major version selected.<br>You can specify `MajorVersion` or `VersionBump`, but not both. |

Response (`ActivateTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:[0-9]{12}:type/.+$` | The Amazon Resource Name (ARN) of the activated extension in this account and Region. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `BatchDescribeTypeConfigurations`

- Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in your current account and Region.<br>For more information, see [Edit configuration data for extensions in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-set-configuration.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=BatchDescribeTypeConfigurations`
- CLI: `aws cloudformation batch-describe-type-configurations`
- boto3: `batch_describe_type_configurations` (client `cloudformation`)
- IAM actions: `cloudformation:BatchDescribeTypeConfigurations`

Request (`BatchDescribeTypeConfigurationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeConfigurationIdentifiers` | list<[TypeConfigurationIdentifier](shapes-2.md#typeconfigurationidentifier)> | yes | length 1.. | The list of identifiers for the desired extension configurations. |

Response (`BatchDescribeTypeConfigurationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[BatchDescribeTypeConfigurationsError](shapes-1.md#batchdescribetypeconfigurationserror)> |  | A list of information concerning any errors generated during the setting of the specified configurations. |
| `UnprocessedTypeConfigurations` | list<[TypeConfigurationIdentifier](shapes-2.md#typeconfigurationidentifier)> |  | A list of any of the specified extension configurations that CloudFormation could not process for any reason. |
| `TypeConfigurations` | list<[TypeConfigurationDetails](shapes-2.md#typeconfigurationdetails)> |  | A list of any of the specified extension configurations from the CloudFormation registry. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeConfigurationNotFoundException`](shapes-2.md#typeconfigurationnotfoundexception)

### `CancelUpdateStack`

- Cancels an update on the specified stack. If the call completes successfully, the stack rolls back the update and reverts to the previous stack configuration.<br>Note:<br>You can cancel only stacks that are in the `UPDATE_IN_PROGRESS` state.
- HTTP: `POST /` with `Action=CancelUpdateStack`
- CLI: `aws cloudformation cancel-update-stack`
- boto3: `cancel_update_stack` (client `cloudformation`)
- IAM actions: `cloudformation:CancelUpdateStack`

Request (`CancelUpdateStackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | Note:<br>If you don't pass a parameter to `StackName`, the API returns a response that describes all resources in the account.<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that's associated with the stack. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `CancelUpdateStack` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to cancel an update on a stack with the same name. You might retry `CancelUpdateStack` requests to ensure that CloudFormation successfully received them. |

Response: none

Errors: [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `ContinueUpdateRollback`

- Continues rolling back a stack from `UPDATE_ROLLBACK_FAILED` to `UPDATE_ROLLBACK_COMPLETE` state. Depending on the cause of the failure, you can manually fix the error and continue the rollback. By continuing the rollback, you can return your stack to a working state (the `UPDATE_ROLLBACK_COMPLETE` state) and then try to update the stack again.<br>A stack enters the `UPDATE_ROLLBACK_FAILED` state when CloudFormation can't roll back all changes after a failed stack update. For example, this might occur when a stack attempts to roll back to an old database that was deleted outside of CloudFormation. Because CloudFormation doesn't know the instance was deleted, it assumes the instance still exists and attempts to roll back to it, causing the update rollback to fail.<br>For more information, see [Continue rolling back an update](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html) in the CloudFormation User Guide. For information for troubleshooting a failed update rollback, see [Update rollback failed](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/troubleshooting.html#troubleshooting-errors-update-rollback-failed).<br>`ForceRollback` and `ResourcesToSkip` are mutually exclusive. For details, see the `ForceRollback` parameter.
- HTTP: `POST /` with `Action=ContinueUpdateRollback`
- CLI: `aws cloudformation continue-update-rollback`
- boto3: `continue_update_rollback` (client `cloudformation`)
- IAM actions: `cloudformation:ContinueUpdateRollback`, `iam:PassRole`

Request (`ContinueUpdateRollbackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name or the unique ID of the stack that you want to continue rolling back.<br>Note:<br>Don't specify the name of a nested stack (a stack that was created by using the `AWS::CloudFormation::Stack` resource). Instead, use this operation on the parent stack (the stack that contains the `AWS::CloudFormation::Stack` resource). |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to roll back the stack. CloudFormation uses the role's credentials to make calls on your behalf. CloudFormation always uses this role for all future operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role even if the users don't have permission to pass it. Ensure that the role grants least permission.<br>If you don't specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is available, CloudFormation uses a temporary session that's generated from your user credentials. |
| `ResourcesToSkip` | list<string> | no |  | A list of the logical IDs of the resources that CloudFormation skips during the continue update rollback operation. You can specify only resources that are in the `UPDATE_FAILED` state because a rollback failed. You can't specify resources that are in the `UPDATE_FAILED` state for other reasons, for example, because an update was canceled. To check why a resource update failed, use the DescribeStackResources action, and view the resource status reason.<br>Important:<br>Specify this property to skip rolling back resources that CloudFormation can't successfully roll back. We recommend that you [troubleshoot](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/troubleshooting.html#troubleshooting-errors-update-rollback-failed) resources before skipping them. CloudFormation sets the status of the specified resources to `UPDATE_COMPLETE` and continues to roll back the stack. After the rollback is complete, the state of the skipped resources will be inconsistent with the state of the resources in the stack template. Before performing another stack update, you must update the stack or resources to be consistent with each other. If you don't, subsequent stack updates might fail, and the stack will become unrecoverable.<br>Specify the minimum number of resources required to successfully roll back your stack. For example, a failed resource update might cause dependent resources to fail. In this case, it might not be necessary to skip the dependent resources.<br>To skip resources that are part of nested stacks, use the following format: `NestedStackName.ResourceLogicalID`. If you want to specify the logical ID of a stack resource (`Type: AWS::CloudFormation::Stack`) in the `ResourcesToSkip` list, then its corresponding embedded stack must be in one of the following states: `DELETE_IN_PROGRESS`, `DELETE_COMPLETE`, or `DELETE_FAILED`.<br>Note:<br>Don't confuse a child stack's name with its corresponding logical ID defined in the parent stack. For an example of a continue update rollback operation with nested stacks, see [Continue rolling back from failed nested stack updates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html#nested-stacks). |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `ContinueUpdateRollback` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to continue the rollback to a stack with the same name. You might retry `ContinueUpdateRollback` requests to ensure that CloudFormation successfully received them. |
| `ForceRollback` | boolean | no |  | Specifies whether CloudFormation forces the rollback to continue by skipping resources currently in the `UPDATE_FAILED` state. Use this instead of listing each resource individually in `ResourcesToSkip`. Only resources that entered the `UPDATE_FAILED` state because a rollback failed are skipped. If you don't specify a value, the default is `false` and CloudFormation doesn't skip any resources.<br>`ForceRollback` and `ResourcesToSkip` are mutually exclusive. Specifying both in the same request returns a validation error.<br>Important:<br>We recommend that you [troubleshoot](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/troubleshooting.html#troubleshooting-errors-update-rollback-failed) resources before skipping them. CloudFormation sets the status of the skipped resources to `UPDATE_COMPLETE` and continues to roll back the stack, including resources in nested stacks. After the rollback completes, the skipped resources no longer match the resources in the stack template. Before performing another stack update, you must update the stack or resources to be consistent with each other. If you don't, subsequent stack updates might fail, and the stack will become unrecoverable.<br>Drift detection reports skipped resources as `NOT_CHECKED`. For guidance, see [Continue rolling back an update](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html) in the CloudFormation User Guide. |

Response (`ContinueUpdateRollbackOutput`):

(no members)

Errors: [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `CreateChangeSet`

- Creates a list of changes that will be applied to a stack so that you can review the changes before executing them. You can create a change set for a stack that doesn't exist or an existing stack. If you create a change set for a stack that doesn't exist, the change set shows all of the resources that CloudFormation will create. If you create a change set for an existing stack, CloudFormation compares the stack's information with the information that you submit in the change set and lists the differences. Use change sets to understand which resources CloudFormation will create or change, and how it will change resources in an existing stack, before you create or update a stack.<br>To create a change set for a stack that doesn't exist, for the `ChangeSetType` parameter, specify `CREATE`. To create a change set for an existing stack, specify `UPDATE` for the `ChangeSetType` parameter. To create a change set for an import operation, specify `IMPORT` for the `ChangeSetType` parameter. After the `CreateChangeSet` call successfully completes, CloudFormation starts creating the change set. To check the status of the change set or to review it, use the DescribeChangeSet action.<br>When you are satisfied with the changes the change set will make, execute the change set by using the ExecuteChangeSet action. CloudFormation doesn't make changes until you execute the change set.<br>To create a change set for the entire stack hierarchy, set `IncludeNestedStacks` to `True`.
- HTTP: `POST /` with `Action=CreateChangeSet`
- CLI: `aws cloudformation create-change-set`
- boto3: `create_change_set` (client `cloudformation`)
- IAM actions: `cloudformation:CreateChangeSet`, `cloudformation:TagResource`, `cloudformation:UntagResource`, `iam:PassRole`

Request (`CreateChangeSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name or the unique ID of the stack for which you are creating a change set. CloudFormation generates the change set by comparing this stack's information with the information that you submit, such as a modified template or different parameter input values. |
| `TemplateBody` | string | no | length 1.. | A structure that contains the body of the revised template, with a minimum length of 1 byte and a maximum length of 51,200 bytes. CloudFormation generates the change set by comparing this template with the template of the stack that you specified.<br>Conditional: You must specify only one of the following parameters: `TemplateBody`, `TemplateURL`, or set the `UsePreviousTemplate` to `true`. |
| `TemplateURL` | string | no | length 1..5120 | The URL of the file that contains the revised template. The URL must point to a template (max size: 1 MB) that's located in an Amazon S3 bucket or a Systems Manager document. CloudFormation generates the change set by comparing this template with the stack that you specified. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>Conditional: You must specify only one of the following parameters: `TemplateBody`, `TemplateURL`, or set the `UsePreviousTemplate` to `true`. |
| `UsePreviousTemplate` | boolean | no |  | Whether to reuse the template that's associated with the stack to create the change set.<br>When using templates with the `AWS::LanguageExtensions` transform, provide the template instead of using `UsePreviousTemplate` to ensure new parameter values and Systems Manager parameter updates are applied correctly. For more information, see [AWS::LanguageExtensions transform](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-languageextensions.html).<br>Conditional: You must specify only one of the following parameters: `TemplateBody`, `TemplateURL`, or set the `UsePreviousTemplate` to `true`. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of `Parameter` structures that specify input parameters for the change set. For more information, see the Parameter data type. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order for CloudFormation to create the stack.<br>- `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`<br>Some stack templates might include resources that can affect permissions in your Amazon Web Services account, for example, by creating new IAM users. For those stacks, you must explicitly acknowledge this by specifying one of these capabilities.<br>The following IAM resources require you to specify either the `CAPABILITY_IAM` or `CAPABILITY_NAMED_IAM` capability.<br>- If you have IAM resources, you can specify either capability.<br>- If you have IAM resources with custom names, you must specify `CAPABILITY_NAMED_IAM`.<br>- If you don't specify either of these capabilities, CloudFormation returns an `InsufficientCapabilities` error.<br>If your stack template contains these resources, we suggest that you review all permissions associated with them and edit their permissions if necessary.<br>- [AWS::IAM::AccessKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-accesskey.html)<br>- [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-group.html)<br>- [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-instanceprofile.html)<br>- [AWS::IAM::ManagedPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-managedpolicy.html)<br>- [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-policy.html)<br>- [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html)<br>- [AWS::IAM::User](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-user.html)<br>- [AWS::IAM::UserToGroupAddition](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-usertogroupaddition.html)<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities).<br>- `CAPABILITY_AUTO_EXPAND`<br>Some template contain macros. Macros perform custom processing on templates; this can include simple actions like find-and-replace operations, all the way to extensive transformations of entire templates. Because of this, users typically create a change set from the processed template, so that they can review the changes resulting from the macros before actually creating the stack. If your stack template contains one or more macros, and you choose to create a stack directly from the processed template, without first reviewing the resulting changes in a change set, you must acknowledge this capability. This includes the [AWS::Include](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-include.html) and [AWS::Serverless](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-serverless.html) transforms, which are macros hosted by CloudFormation.<br>Note:<br>This capacity doesn't apply to creating change sets, and specifying it when creating change sets has no effect.<br>If you want to create a stack from a stack template that contains macros and nested stacks, you must create or update the stack directly from the template using the CreateStack or UpdateStack action, and specifying this capability.<br>For more information about macros, see [Perform custom processing on CloudFormation templates with template macros](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros.html).<br>Note:<br>Only one of the `Capabilities` and `ResourceType` parameters can be specified. |
| `ResourceTypes` | list<string> | no |  | Specifies which resource types you can work with, such as `AWS::EC2::Instance` or `Custom::MyCustomInstance`.<br>If the list of resource types doesn't include a resource type that you're updating, the stack update fails. By default, CloudFormation grants permissions to all resource types. IAM uses this parameter for condition keys in IAM policies for CloudFormation. For more information, see [Control CloudFormation access with Identity and Access Management](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html) in the CloudFormation User Guide.<br>Note:<br>Only one of the `Capabilities` and `ResourceType` parameters can be specified. |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes when executing the change set. CloudFormation uses the role's credentials to make calls on your behalf. CloudFormation uses this role for all future operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role even if the users don't have permission to pass it. Ensure that the role grants least permission.<br>If you don't specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is available, CloudFormation uses a temporary session that is generated from your user credentials. |
| `RollbackConfiguration` | [RollbackConfiguration](shapes-1.md#rollbackconfiguration) | no |  | The rollback triggers for CloudFormation to monitor during stack creation and updating operations, and for the specified monitoring period afterwards. |
| `NotificationARNs` | list<string> | no | length 0..5 | The Amazon Resource Names (ARNs) of Amazon SNS topics that CloudFormation associates with the stack. To remove all associated notification topics, specify an empty list. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | Key-value pairs to associate with this stack. CloudFormation also propagates these tags to resources in the stack. You can specify a maximum of 50 tags. |
| `ChangeSetName` | string | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the change set. The name must be unique among all change sets that are associated with the specified stack.<br>A change set name can contain only alphanumeric, case sensitive characters, and hyphens. It must start with an alphabetical character and can't exceed 128 characters. |
| `ClientToken` | string | no | length 1..128 | A unique identifier for this `CreateChangeSet` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to create another change set with the same name. You might retry `CreateChangeSet` requests to ensure that CloudFormation successfully received them. |
| `Description` | string | no | length 1..1024 | A description to help you identify this change set. |
| `ChangeSetType` | [ChangeSetType](shapes-1.md#changesettype) | no |  | The type of change set operation. To create a change set for a new stack, specify `CREATE`. To create a change set for an existing stack, specify `UPDATE`. To create a change set for an import operation, specify `IMPORT`.<br>If you create a change set for a new stack, CloudFormation creates a stack with a unique stack ID, but no template or resources. The stack will be in the `REVIEW_IN_PROGRESS` state until you execute the change set.<br>By default, CloudFormation specifies `UPDATE`. You can't use the `UPDATE` type to create a change set for a new stack or the `CREATE` type to create a change set for an existing stack. |
| `ResourcesToImport` | list<[ResourceToImport](shapes-1.md#resourcetoimport)> | no | length 0..200 | The resources to import into your stack. |
| `IncludeNestedStacks` | boolean | no |  | Creates a change set for the all nested stacks specified in the template. The default behavior of this action is set to `False`. To include nested sets in a change set, specify `True`. |
| `OnStackFailure` | [OnStackFailure](shapes-1.md#onstackfailure) | no |  | Determines what action will be taken if stack creation fails. If this parameter is specified, the `DisableRollback` parameter to the [ExecuteChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ExecuteChangeSet.html) API operation must not be specified. This must be one of these values:<br>- `DELETE` – Deletes the stack if the stack creation fails. This is only valid when the `ChangeSetType` parameter is set to `CREATE`. If the deletion of the stack fails, the status of the stack is `DELETE_FAILED`.<br>- `DO_NOTHING` – If the stack creation fails, do nothing. This is equivalent to specifying `true` for the `DisableRollback` parameter to the [ExecuteChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ExecuteChangeSet.html) API operation.<br>- `ROLLBACK` – If the stack creation fails, roll back the stack. This is equivalent to specifying `false` for the `DisableRollback` parameter to the [ExecuteChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ExecuteChangeSet.html) API operation.<br>For nested stacks, when the `OnStackFailure` parameter is set to `DELETE` for the change set for the parent stack, any failure in a child stack will cause the parent stack creation to fail and all stacks to be deleted. |
| `ImportExistingResources` | boolean | no |  | Indicates if the change set auto-imports resources that already exist. For more information, see [Import Amazon Web Services resources into a CloudFormation stack automatically](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-automatically.html) in the CloudFormation User Guide.<br>Note:<br>This parameter can only import resources that have custom names in templates. For more information, see [name type](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-name.html) in the CloudFormation User Guide. To import resources that do not accept custom names, such as EC2 instances, use the `ResourcesToImport` parameter instead. |
| `DeploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | no |  | Determines how CloudFormation handles configuration drift during deployment.<br>- `REVERT_DRIFT` – Creates a drift-aware change set that brings actual resource states in line with template definitions. Provides a three-way comparison between actual state, previous deployment state, and desired state.<br>For more information, see [Using drift-aware change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/drift-aware-change-sets.html) in the CloudFormation User Guide. |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) | no |  | The deployment configuration for this stack operation, including the deployment mode. |
| `DisableValidation` | boolean | no |  | Set to `true` to disable pre-deployment validations in changeset or stack operations.<br>Default: `false` |

Response (`CreateChangeSetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The Amazon Resource Name (ARN) of the change set. |
| `StackId` | string |  | The unique ID of the stack. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InsufficientCapabilitiesException`](shapes-1.md#insufficientcapabilitiesexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateGeneratedTemplate`

- Creates a template from existing resources that are not already managed with CloudFormation. You can check the status of the template generation using the `DescribeGeneratedTemplate` API action.
- HTTP: `POST /` with `Action=CreateGeneratedTemplate`
- CLI: `aws cloudformation create-generated-template`
- boto3: `create_generated_template` (client `cloudformation`)
- IAM actions: `cloudformation:CreateGeneratedTemplate`

Request (`CreateGeneratedTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[ResourceDefinition](shapes-1.md#resourcedefinition)> | no | length 1..500 | An optional list of resources to be included in the generated template.<br>If no resources are specified,the template will be created without any resources. Resources can be added to the template using the `UpdateGeneratedTemplate` API action. |
| `GeneratedTemplateName` | string | yes | length 1..128 | The name assigned to the generated template. |
| `StackName` | string | no |  | An optional name or ARN of a stack to use as the base stack for the generated template. |
| `TemplateConfiguration` | [TemplateConfiguration](shapes-2.md#templateconfiguration) | no |  | The configuration details of the generated template, including the `DeletionPolicy` and `UpdateReplacePolicy`. |

Response (`CreateGeneratedTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GeneratedTemplateId` | string | length 1..256 | The ID of the generated template. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentResourcesLimitExceededException`](shapes-1.md#concurrentresourceslimitexceededexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `CreateGeneratedTemplate`, lines 3156-3179 of the model file, verbatim): To create a generated template

```json
          {
            "title": "To create a generated template",
            "documentation": "This example creates a generated template with a resources file.",
            "input": {
              "Resources": [
                {
                  "ResourceType": "AWS::S3::Bucket",
                  "ResourceIdentifier": {
                    "BucketName": "jazz-bucket"
                  }
                },
                {
                  "ResourceType": "AWS::EC2::DHCPOptions",
                  "ResourceIdentifier": {
                    "DhcpOptionsId": "random-id123"
                  }
                }
              ],
              "GeneratedTemplateName": "JazzyTemplate"
            },
            "output": {
              "GeneratedTemplateId": "arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/88f09db1-d211-4cb7-964b-434e2b8469ca"
            }
          }
```

### `CreateStack`

- Creates a stack as specified in the template. After the call completes successfully, the stack creation starts. You can check the status of the stack through the DescribeStacks operation.<br>For more information about creating a stack and monitoring stack progress, see [Managing Amazon Web Services resources as a single unit with CloudFormation stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=CreateStack`
- CLI: `aws cloudformation create-stack`
- boto3: `create_stack` (client `cloudformation`)
- IAM actions: `cloudformation:CreateStack`, `cloudformation:TagResource`, `iam:PassRole`

Request (`CreateStackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name that's associated with the stack. The name must be unique in the Region in which you are creating the stack.<br>Note:<br>A stack name can contain only alphanumeric characters (case sensitive) and hyphens. It must start with an alphabetical character and can't be longer than 128 characters. |
| `TemplateBody` | string | no | length 1.. | Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must specify either `TemplateBody` or `TemplateURL`, but not both. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template (max size: 1 MB) that's located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>Conditional: You must specify either the `TemplateBody` or the `TemplateURL` parameter, but not both. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of `Parameter` structures that specify input parameters for the stack. For more information, see the [Parameter](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_Parameter.html) data type. |
| `DisableRollback` | boolean | no |  | Set to `true` to disable rollback of the stack if stack creation failed. You can specify either `DisableRollback` or `OnFailure`, but not both.<br>Default: `false` |
| `RollbackConfiguration` | [RollbackConfiguration](shapes-1.md#rollbackconfiguration) | no |  | The rollback triggers for CloudFormation to monitor during stack creation and updating operations, and for the specified monitoring period afterwards. |
| `TimeoutInMinutes` | integer | no | range 1.. | The amount of time that can pass before the stack status becomes `CREATE_FAILED`; if `DisableRollback` is not set or is set to `false`, the stack will be rolled back. |
| `NotificationARNs` | list<string> | no | length 0..5 | The Amazon SNS topic ARNs to publish stack related events. You can find your Amazon SNS topic ARNs using the Amazon SNS console or your Command Line Interface (CLI). |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | In some cases, you must explicitly acknowledge that your stack template contains certain capabilities in order for CloudFormation to create the stack.<br>- `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`<br>Some stack templates might include resources that can affect permissions in your Amazon Web Services account; for example, by creating new IAM users. For those stacks, you must explicitly acknowledge this by specifying one of these capabilities.<br>The following IAM resources require you to specify either the `CAPABILITY_IAM` or `CAPABILITY_NAMED_IAM` capability.<br>- If you have IAM resources, you can specify either capability.<br>- If you have IAM resources with custom names, you must specify `CAPABILITY_NAMED_IAM`.<br>- If you don't specify either of these capabilities, CloudFormation returns an `InsufficientCapabilities` error.<br>If your stack template contains these resources, we recommend that you review all permissions associated with them and edit their permissions if necessary.<br>- [AWS::IAM::AccessKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-accesskey.html)<br>- [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-group.html)<br>- [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-instanceprofile.html)<br>- [AWS::IAM::ManagedPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-managedpolicy.html)<br>- [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-policy.html)<br>- [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html)<br>- [AWS::IAM::User](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-user.html)<br>- [AWS::IAM::UserToGroupAddition](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-usertogroupaddition.html)<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities).<br>- `CAPABILITY_AUTO_EXPAND`<br>Some template contain macros. Macros perform custom processing on templates; this can include simple actions like find-and-replace operations, all the way to extensive transformations of entire templates. Because of this, users typically create a change set from the processed template, so that they can review the changes resulting from the macros before actually creating the stack. If your stack template contains one or more macros, and you choose to create a stack directly from the processed template, without first reviewing the resulting changes in a change set, you must acknowledge this capability. This includes the [AWS::Include](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-include.html) and [AWS::Serverless](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-serverless.html) transforms, which are macros hosted by CloudFormation.<br>If you want to create a stack from a stack template that contains macros and nested stacks, you must create the stack directly from the template using this capability.<br>Important:<br>You should only create stacks directly from a stack template that contains macros if you know what processing the macro performs.<br>Each macro relies on an underlying Lambda service function for processing stack templates. Be aware that the Lambda function owner can update the function operation without CloudFormation being notified.<br>For more information, see [Perform custom processing on CloudFormation templates with template macros](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros.html).<br>Note:<br>Only one of the `Capabilities` and `ResourceType` parameters can be specified. |
| `ResourceTypes` | list<string> | no |  | Specifies which resource types you can work with, such as `AWS::EC2::Instance` or `Custom::MyCustomInstance`.<br>If the list of resource types doesn't include a resource that you're creating, the stack creation fails. By default, CloudFormation grants permissions to all resource types. IAM uses this parameter for CloudFormation-specific condition keys in IAM policies. For more information, see [Control CloudFormation access with Identity and Access Management](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html).<br>Note:<br>Only one of the `Capabilities` and `ResourceType` parameters can be specified. |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to create the stack. CloudFormation uses the role's credentials to make calls on your behalf. CloudFormation always uses this role for all future operations on the stack. Provided that users have permission to operate on the stack, CloudFormation uses this role even if the users don't have permission to pass it. Ensure that the role grants least privilege.<br>If you don't specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is available, CloudFormation uses a temporary session that's generated from your user credentials. |
| `OnFailure` | [OnFailure](shapes-1.md#onfailure) | no |  | Determines what action will be taken if stack creation fails. This must be one of: `DO_NOTHING`, `ROLLBACK`, or `DELETE`. You can specify either `OnFailure` or `DisableRollback`, but not both.<br>Note:<br>Although the default setting is `ROLLBACK`, there is one exception. This exception occurs when a StackSet attempts to deploy a stack instance and the stack instance fails to create successfully. In this case, the `CreateStack` call overrides the default setting and sets the value of `OnFailure` to `DELETE`.<br>Default: `ROLLBACK` |
| `StackPolicyBody` | string | no | length 1..16384 | Structure that contains the stack policy body. For more information, see [Prevent updates to stack resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html) in the CloudFormation User Guide. You can specify either the `StackPolicyBody` or the `StackPolicyURL` parameter, but not both. |
| `StackPolicyURL` | string | no | length 1..5120 | Location of a file that contains the stack policy. The URL must point to a policy (maximum size: 16 KB) located in an S3 bucket in the same Region as the stack. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>You can specify either the `StackPolicyBody` or the `StackPolicyURL` parameter, but not both. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | Key-value pairs to associate with this stack. CloudFormation also propagates these tags to the resources created in the stack. A maximum number of 50 tags can be specified. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `CreateStack` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to create a stack with the same name. You might retry `CreateStack` requests to ensure that CloudFormation successfully received them.<br>All events initiated by a given stack operation are assigned the same client request token, which you can use to track operations. For example, if you execute a `CreateStack` operation with the token `token1`, then all the `StackEvents` generated by that operation will have `ClientRequestToken` set as `token1`.<br>In the console, stack operations display the client request token on the Events tab. Stack operations that are initiated from the console use the token format Console-StackOperation-ID, which helps you easily identify the stack operation . For example, if you create a stack using the console, each stack event would be assigned the same token in the following format: `Console-CreateStack-7f59c3cf-00d2-40c7-b2ff-e75db0987002`. |
| `EnableTerminationProtection` | boolean | no |  | Whether to enable termination protection on the specified stack. If a user attempts to delete a stack with termination protection enabled, the operation fails and the stack remains unchanged. For more information, see [Protect CloudFormation stacks from being deleted](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html) in the CloudFormation User Guide. Termination protection is deactivated on stacks by default.<br>For [nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html), termination protection is set on the root stack and can't be changed directly on the nested stack. |
| `RetainExceptOnCreate` | boolean | no |  | When set to `true`, newly created resources are deleted when the operation rolls back. This includes newly created resources marked with a deletion policy of `Retain`.<br>Default: `false` |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) | no |  | The deployment configuration for this stack operation, including the deployment mode. |
| `DisableValidation` | boolean | no |  | Set to `true` to disable pre-deployment validations in changeset or stack operations.<br>Default: `false` |

Response (`CreateStackOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackId` | string |  | Unique identifier of the stack. |
| `OperationId` | string |  | A unique identifier for this stack operation that can be used to track the operation's progress and events. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InsufficientCapabilitiesException`](shapes-1.md#insufficientcapabilitiesexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `CreateStackInstances`

- Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. A stack instance refers to a stack in a specific account and Region. You must specify at least one value for either `Accounts` or `DeploymentTargets`, and you must specify at least one value for `Regions`.<br>Note:<br>The maximum number of organizational unit (OUs) supported by a `CreateStackInstances` operation is 50.<br>If you need more than 50, consider the following options:<br>- Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each.<br>- Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.
- HTTP: `POST /` with `Action=CreateStackInstances`
- CLI: `aws cloudformation create-stack-instances`
- boto3: `create_stack_instances` (client `cloudformation`)
- IAM actions: `cloudformation:CreateStackInstances`

Request (`CreateStackInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to create stack instances from. |
| `Accounts` | list<string> | no |  | [Self-managed permissions] The account IDs of one or more Amazon Web Services accounts that you want to create stack instances in the specified Region(s) for.<br>You can specify `Accounts` or `DeploymentTargets`, but not both. |
| `DeploymentTargets` | [DeploymentTargets](shapes-1.md#deploymenttargets) | no |  | [Service-managed permissions] The Organizations accounts in which to create stack instances in the specified Amazon Web Services Regions.<br>You can specify `Accounts` or `DeploymentTargets`, but not both. |
| `Regions` | list<string> | yes |  | The names of one or more Amazon Web Services Regions where you want to create stack instances using the specified Amazon Web Services accounts. |
| `ParameterOverrides` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of StackSet parameters whose values you want to override in the selected stack instances.<br>Any overridden parameter values will be applied to all stack instances in the specified accounts and Amazon Web Services Regions. When specifying parameters and their values, be aware of how CloudFormation sets parameter values during stack instance operations:<br>- To override the current value for a parameter, include the parameter and specify its value.<br>- To leave an overridden parameter set to its present value, include the parameter and specify `UsePreviousValue` as `true`. (You can't specify both a value and set `UsePreviousValue` to `true`.)<br>- To set an overridden parameter back to the value specified in the StackSet, specify a parameter list but don't include the parameter in the list.<br>- To leave all parameters set to their present values, don't specify this property at all.<br>During StackSet updates, any parameter values overridden for a stack instance aren't updated, but retain their overridden value.<br>You can only override the parameter values that are specified in the StackSet; to add or delete a parameter itself, use [UpdateStackSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_UpdateStackSet.html) to update the StackSet template. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | Preferences for how CloudFormation performs this StackSet operation. |
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for this StackSet operation.<br>The operation ID also functions as an idempotency token, to ensure that CloudFormation performs the StackSet operation only once, even if you retry the request multiple times. You might retry StackSet operation requests to ensure that CloudFormation successfully received them.<br>If you don't specify an operation ID, the SDK generates one automatically.<br>Repeating this StackSet operation with a new operation ID retries all stack instances whose status is `OUTDATED`. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`CreateStackInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for this StackSet operation. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationIdAlreadyExistsException`](shapes-1.md#operationidalreadyexistsexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception), [`StaleRequestException`](shapes-2.md#stalerequestexception)

### `CreateStackRefactor`

- Creates a refactor across multiple stacks, with the list of stacks and resources that are affected.
- HTTP: `POST /` with `Action=CreateStackRefactor`
- CLI: `aws cloudformation create-stack-refactor`
- boto3: `create_stack_refactor` (client `cloudformation`)
- IAM actions: `cloudformation:CreateStackRefactor`

Request (`CreateStackRefactorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..1024 | A description to help you identify the stack refactor. |
| `EnableStackCreation` | boolean | no |  | Determines if a new stack is created with the refactor. |
| `ResourceMappings` | list<[ResourceMapping](shapes-1.md#resourcemapping)> | no |  | The mappings for the stack resource `Source` and stack resource `Destination`. |
| `StackDefinitions` | list<[StackDefinition](shapes-2.md#stackdefinition)> | yes |  | The stacks being refactored. |

Response (`CreateStackRefactorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackRefactorId` | string |  | The ID associated with the stack refactor created from the CreateStackRefactor action. |

### `CreateStackSet`

- Creates a StackSet.
- HTTP: `POST /` with `Action=CreateStackSet`
- CLI: `aws cloudformation create-stack-set`
- boto3: `create_stack_set` (client `cloudformation`)
- IAM actions: `cloudformation:CreateStackSet`, `cloudformation:TagResource`, `iam:PassRole`

Request (`CreateStackSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name to associate with the StackSet. The name must be unique in the Region where you create your StackSet.<br>Note:<br>A stack name can contain only alphanumeric characters (case-sensitive) and hyphens. It must start with an alphabetic character and can't be longer than 128 characters. |
| `Description` | string | no | length 1..1024 | A description of the StackSet. You can use the description to identify the StackSet's purpose or other important information. |
| `TemplateBody` | string | no | length 1.. | The structure that contains the template body, with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must specify either the `TemplateBody` or the `TemplateURL` parameter, but not both. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template (maximum size: 1 MB) that's located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`. S3 static website URLs are not supported.<br>Conditional: You must specify either the `TemplateBody` or the `TemplateURL` parameter, but not both. |
| `StackId` | string | no |  | The stack ID you are importing into a new StackSet. Specify the Amazon Resource Name (ARN) of the stack. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | The input parameters for the StackSet template. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | In some cases, you must explicitly acknowledge that your StackSet template contains certain capabilities in order for CloudFormation to create the StackSet and related stack instances.<br>- `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`<br>Some stack templates might include resources that can affect permissions in your Amazon Web Services account; for example, by creating new IAM users. For those StackSets, you must explicitly acknowledge this by specifying one of these capabilities.<br>The following IAM resources require you to specify either the `CAPABILITY_IAM` or `CAPABILITY_NAMED_IAM` capability.<br>- If you have IAM resources, you can specify either capability.<br>- If you have IAM resources with custom names, you must specify `CAPABILITY_NAMED_IAM`.<br>- If you don't specify either of these capabilities, CloudFormation returns an `InsufficientCapabilities` error.<br>If your stack template contains these resources, we recommend that you review all permissions associated with them and edit their permissions if necessary.<br>- [AWS::IAM::AccessKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-accesskey.html)<br>- [AWS::IAM::Group](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-group.html)<br>- [AWS::IAM::InstanceProfile](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-instanceprofile.html)<br>- [AWS::IAM::Policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-policy.html)<br>- [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html)<br>- [AWS::IAM::User](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-user.html)<br>- [AWS::IAM::UserToGroupAddition](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-usertogroupaddition.html)<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities).<br>- `CAPABILITY_AUTO_EXPAND`<br>Some templates reference macros. If your StackSet template references one or more macros, you must create the StackSet directly from the processed template, without first reviewing the resulting changes in a change set. To create the StackSet directly, you must acknowledge this capability. For more information, see [Perform custom processing on CloudFormation templates with template macros](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros.html).<br>Important:<br>With service-managed permissions, CloudFormation can process macros, nested stacks, and transforms in your StackSet template only when you provide a custom execution role template. (Macros include the [AWS::Include](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-include.html) and [AWS::Serverless](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/transform-aws-serverless.html) transforms, which are macros hosted by CloudFormation.) The default service-managed execution role can't provision them: if you reference a macro in your template, the StackSet operation fails even when you specify this capability.<br>To use macros, nested stacks, or transforms with service-managed permissions, specify a custom execution role template in `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`, and specify both `CAPABILITY_NAMED_IAM` and `CAPABILITY_AUTO_EXPAND`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The key-value pairs to associate with this StackSet and the stacks created from it. CloudFormation also propagates these tags to supported resources that are created in the stacks. A maximum number of 50 tags can be specified.<br>If you specify tags as part of a `CreateStackSet` action, CloudFormation checks to see if you have the required IAM permission to tag resources. If you don't, the entire `CreateStackSet` action fails with an `access denied` error, and the StackSet is not created. |
| `AdministrationRoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role to use to create this StackSet.<br>Specify an IAM role only if you are using customized administrator roles to control which users or groups can manage specific StackSets within the same administrator account. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html) in the CloudFormation User Guide.<br>Valid only if the permissions model is `SELF_MANAGED`. |
| `ExecutionRoleName` | string | no | length 1..64; pattern `^[a-zA-Z_0-9+=,.@-]+$` | The name of the IAM execution role that CloudFormation uses for StackSet operations in your target accounts.<br>[Self-managed permissions] If you do not specify an execution role, CloudFormation uses the `AWSCloudFormationStackSetExecutionRole` role for the StackSet operation. Specify an IAM role only if you are using customized execution roles to control which stack resources users and groups can include in their StackSets.<br>[Service-managed permissions] Set this name when you use custom execution roles. The role that your custom execution role template provisions in your target accounts must have this same name, and the name must begin with `stacksets-exec-custom-`. |
| `PermissionModel` | [PermissionModels](shapes-1.md#permissionmodels) | no |  | Describes how the IAM roles required for StackSet operations are created. By default, `SELF-MANAGED` is specified.<br>- With `self-managed` permissions, you must create the administrator and execution roles required to deploy to target accounts. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html).<br>- With `service-managed` permissions, StackSets automatically creates the IAM roles required to deploy to accounts managed by Organizations. For more information, see [Activate trusted access for StackSets with Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-activate-trusted-access.html). |
| `AutoDeployment` | [AutoDeployment](shapes-1.md#autodeployment) | no |  | Describes whether StackSets automatically deploys to Organizations accounts that are added to the target organization or organizational unit (OU). For more information, see [Enable or disable automatic deployments for StackSets in Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html) in the CloudFormation User Guide.<br>Required if the permissions model is `SERVICE_MANAGED`. (Not used with self-managed permissions.) |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- To create a StackSet with service-managed permissions while signed in to the management account, specify `SELF`.<br>- To create a StackSet with service-managed permissions while signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated admin in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide.<br>StackSets with service-managed permissions are created in the management account, including StackSets that are created by delegated administrators.<br>Valid only if the permissions model is `SERVICE_MANAGED`. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `CreateStackSet` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to create another StackSet with the same name. You might retry `CreateStackSet` requests to ensure that CloudFormation successfully received them.<br>If you don't specify an operation ID, the SDK generates one automatically. |
| `ManagedExecution` | [ManagedExecution](shapes-1.md#managedexecution) | no |  | Describes whether CloudFormation performs non-conflicting operations concurrently and queues conflicting operations. |
| `ExecutionRoleTemplateBody` | string | no | length 1.. | The body of the template that creates a custom execution role in target accounts. This parameter applies only when the permissions model is `SERVICE_MANAGED`.<br>Conditional: Specify either `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`, but not both. If you don't specify either, CloudFormation uses the default service-managed execution role in target accounts. |
| `ExecutionRoleTemplateUrl` | string | no | length 1..5120 | The URL of an Amazon S3 object that contains the template that creates a custom execution role in target accounts. This parameter applies only when the permissions model is `SERVICE_MANAGED`.<br>Conditional: Specify either `ExecutionRoleTemplateBody` or `ExecutionRoleTemplateUrl`, but not both. If you don't specify either, CloudFormation uses the default service-managed execution role in target accounts. |
| `StackSetOutputBucket` | string | no |  | The name of the Amazon S3 bucket that stores the execution role stack template body. CloudFormation uses this bucket only when you specify a custom execution role template. |

Response (`CreateStackSetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackSetId` | string |  | The ID of the StackSet that you're creating. |

Errors: [`CreatedButModifiedException`](shapes-1.md#createdbutmodifiedexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NameAlreadyExistsException`](shapes-1.md#namealreadyexistsexception)

### `DeactivateOrganizationsAccess`

- Deactivates trusted access with Organizations. If trusted access is deactivated, the management account does not have permissions to create and manage service-managed StackSets for your organization.
- HTTP: `POST /` with `Action=DeactivateOrganizationsAccess`
- CLI: `aws cloudformation deactivate-organizations-access`
- boto3: `deactivate_organizations_access` (client `cloudformation`)
- IAM actions: `cloudformation:DeactivateOrganizationsAccess`

Request (`DeactivateOrganizationsAccessInput`):

(no members)

Response (`DeactivateOrganizationsAccessOutput`):

(no members)

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception)

### `DeactivateType`

- Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you no longer use it.<br>Deactivating an extension deletes the configuration details that are associated with it. To temporarily disable a CloudFormation Hook instead, you can use [SetTypeConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html).<br>Once deactivated, an extension can't be used in any CloudFormation operation. This includes stack update operations where the stack template includes the extension, even if no updates are being made to the extension. In addition, deactivated extensions aren't automatically updated if a new version of the extension is released.<br>To see which extensions are currently activated, use [ListTypes](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListTypes.html).
- HTTP: `POST /` with `Action=DeactivateType`
- CLI: `aws cloudformation deactivate-type`
- boto3: `deactivate_type` (client `cloudformation`)
- IAM actions: `cloudformation:DeactivateType`
- Idempotent

Request (`DeactivateTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The type name of the extension in this account and Region. If you specified a type name alias when enabling the extension, use the type name alias.<br>Conditional: You must specify either `Arn`, or `TypeName` and `Type`. |
| `Type` | [ThirdPartyType](shapes-2.md#thirdpartytype) | no |  | The extension type.<br>Conditional: You must specify either `Arn`, or `TypeName` and `Type`. |
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:[0-9]{12}:type/.+$` | The Amazon Resource Name (ARN) for the extension in this account and Region.<br>Conditional: You must specify either `Arn`, or `TypeName` and `Type`. |

Response (`DeactivateTypeOutput`):

(no members)

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `DeleteChangeSet`

- Deletes the specified change set. Deleting change sets ensures that no one executes the wrong change set.<br>If the call successfully completes, CloudFormation successfully deleted the change set.<br>If `IncludeNestedStacks` specifies `True` during the creation of the nested change set, then `DeleteChangeSet` will delete all change sets that belong to the stacks hierarchy and will also delete all change sets for nested stacks with the status of `REVIEW_IN_PROGRESS`.
- HTTP: `POST /` with `Action=DeleteChangeSet`
- CLI: `aws cloudformation delete-change-set`
- boto3: `delete_change_set` (client `cloudformation`)
- IAM actions: `cloudformation:DeleteChangeSet`

Request (`DeleteChangeSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeSetName` | string | yes | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*$` | The name or Amazon Resource Name (ARN) of the change set that you want to delete. |
| `StackName` | string | no | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | If you specified the name of a change set to delete, specify the stack name or Amazon Resource Name (ARN) that's associated with it. |

Response (`DeleteChangeSetOutput`):

(no members)

Errors: [`InvalidChangeSetStatusException`](shapes-1.md#invalidchangesetstatusexception)

### `DeleteGeneratedTemplate`

- Deleted a generated template.
- HTTP: `POST /` with `Action=DeleteGeneratedTemplate`
- CLI: `aws cloudformation delete-generated-template`
- boto3: `delete_generated_template` (client `cloudformation`)
- IAM actions: `cloudformation:DeleteGeneratedTemplate`

Request (`DeleteGeneratedTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneratedTemplateName` | string | yes | length 1..128 | The name or Amazon Resource Name (ARN) of a generated template. |

Response: none

Errors: [`ConcurrentResourcesLimitExceededException`](shapes-1.md#concurrentresourceslimitexceededexception), [`GeneratedTemplateNotFoundException`](shapes-1.md#generatedtemplatenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteGeneratedTemplate`, lines 3925-3931 of the model file, verbatim): To delete a generated template

```json
          {
            "title": "To delete a generated template",
            "documentation": "This example deletes a generated template",
            "input": {
              "GeneratedTemplateName": "JazzyTemplate"
            }
          }
```

### `DeleteStack`

- Deletes a specified stack. Once the call completes successfully, stack deletion starts. Deleted stacks don't show up in the DescribeStacks operation if the deletion has been completed successfully.<br>For more information about deleting a stack, see [Delete a stack from the CloudFormation console](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-delete-stack.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=DeleteStack`
- CLI: `aws cloudformation delete-stack`
- boto3: `delete_stack` (client `cloudformation`)
- IAM actions: `cloudformation:DeleteStack`, `iam:PassRole`

Request (`DeleteStackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or the unique stack ID that's associated with the stack. |
| `RetainResources` | list<string> | no |  | For stacks in the `DELETE_FAILED` state, a list of resource logical IDs that are associated with the resources you want to retain. During deletion, CloudFormation deletes the stack but doesn't delete the retained resources.<br>Retaining resources is useful when you can't delete a resource, such as a non-empty S3 bucket, but you want to delete the stack. |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes to delete the stack. CloudFormation uses the role's credentials to make calls on your behalf.<br>If you don't specify a value, CloudFormation uses the role that was previously associated with the stack. If no role is available, CloudFormation uses a temporary session that's generated from your user credentials. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `DeleteStack` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to delete a stack with the same name. You might retry `DeleteStack` requests to ensure that CloudFormation successfully received them.<br>All events initiated by a given stack operation are assigned the same client request token, which you can use to track operations. For example, if you execute a `CreateStack` operation with the token `token1`, then all the `StackEvents` generated by that operation will have `ClientRequestToken` set as `token1`.<br>In the console, stack operations display the client request token on the Events tab. Stack operations that are initiated from the console use the token format Console-StackOperation-ID, which helps you easily identify the stack operation . For example, if you create a stack using the console, each stack event would be assigned the same token in the following format: `Console-CreateStack-7f59c3cf-00d2-40c7-b2ff-e75db0987002`. |
| `DeletionMode` | [DeletionMode](shapes-1.md#deletionmode) | no |  | Specifies the deletion mode for the stack. Possible values are:<br>- `STANDARD` - Use the standard behavior. Specifying this value is the same as not specifying this parameter.<br>- `FORCE_DELETE_STACK` - Delete the stack if it's stuck in a `DELETE_FAILED` state due to resource deletion failure. |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) | no |  | The deployment configuration for this stack operation, including the deployment mode. |

Response: none

Errors: [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `DeleteStackInstances`

- Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions.<br>Note:<br>The maximum number of organizational unit (OUs) supported by a `DeleteStackInstances` operation is 50.<br>If you need more than 50, consider the following options:<br>- Batch processing: If you don't want to expose your OU hierarchy, split up the operations into multiple calls with less than 50 OUs each.<br>- Parent OU strategy: If you don't mind exposing the OU hierarchy, target a parent OU that contains all desired child OUs.
- HTTP: `POST /` with `Action=DeleteStackInstances`
- CLI: `aws cloudformation delete-stack-instances`
- boto3: `delete_stack_instances` (client `cloudformation`)
- IAM actions: `cloudformation:DeleteStackInstances`

Request (`DeleteStackInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you want to delete stack instances for. |
| `Accounts` | list<string> | no |  | [Self-managed permissions] The account IDs of the Amazon Web Services accounts that you want to delete stack instances for.<br>You can specify `Accounts` or `DeploymentTargets`, but not both. |
| `DeploymentTargets` | [DeploymentTargets](shapes-1.md#deploymenttargets) | no |  | [Service-managed permissions] The Organizations accounts from which to delete stack instances.<br>You can specify `Accounts` or `DeploymentTargets`, but not both. |
| `Regions` | list<string> | yes |  | The Amazon Web Services Regions where you want to delete StackSet instances. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | Preferences for how CloudFormation performs this StackSet operation. |
| `RetainStacks` | boolean | yes |  | Removes the stack instances from the specified StackSet, but doesn't delete the stacks. You can't reassociate a retained stack or add an existing, saved stack to a new stack set.<br>For more information, see [StackSet operation options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-ops-options). |
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for this StackSet operation.<br>If you don't specify an operation ID, the SDK generates one automatically.<br>The operation ID also functions as an idempotency token, to ensure that CloudFormation performs the StackSet operation only once, even if you retry the request multiple times. You can retry StackSet operation requests to ensure that CloudFormation successfully received them.<br>Repeating this StackSet operation with a new operation ID retries all stack instances whose status is `OUTDATED`. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DeleteStackInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for this StackSet operation. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationIdAlreadyExistsException`](shapes-1.md#operationidalreadyexistsexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception), [`StaleRequestException`](shapes-2.md#stalerequestexception)

### `DeleteStackSet`

- Deletes a StackSet. Before you can delete a StackSet, all its member stack instances must be deleted. For more information about how to complete this, see DeleteStackInstances.
- HTTP: `POST /` with `Action=DeleteStackSet`
- CLI: `aws cloudformation delete-stack-set`
- boto3: `delete_stack_set` (client `cloudformation`)
- IAM actions: `cloudformation:DeleteStackSet`

Request (`DeleteStackSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet that you're deleting. You can obtain this value by running ListStackSets. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DeleteStackSetOutput`):

(no members)

Errors: [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackSetNotEmptyException`](shapes-2.md#stacksetnotemptyexception)

### `DeregisterType`

- Marks an extension or extension version as `DEPRECATED` in the CloudFormation registry, removing it from active use. Deprecated extensions or extension versions cannot be used in CloudFormation operations.<br>To deregister an entire extension, you must individually deregister all active versions of that extension. If an extension has only a single active version, deregistering that version results in the extension itself being deregistered and marked as deprecated in the registry.<br>You can't deregister the default version of an extension if there are other active version of that extension. If you do deregister the default version of an extension, the extension type itself is deregistered as well and marked as deprecated.<br>To view the deprecation status of an extension or extension version, use [DescribeType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeType.html).<br>For more information, see [Remove third-party private extensions from your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-private-deregister-extension.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=DeregisterType`
- CLI: `aws cloudformation deregister-type`
- boto3: `deregister_type` (client `cloudformation`)
- IAM actions: `cloudformation:DeregisterType`
- Idempotent

Request (`DeregisterTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:[0-9]{12}:type/.+$` | The Amazon Resource Name (ARN) of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `VersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The ID of a specific version of the extension. The version ID is the value at the end of the Amazon Resource Name (ARN) assigned to the extension version when it is registered. |

Response (`DeregisterTypeOutput`):

(no members)

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `DescribeAccountLimits`

- Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in your account. For more information about account limits, see [Understand CloudFormation quotas](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=DescribeAccountLimits`
- CLI: `aws cloudformation describe-account-limits`
- boto3: `describe_account_limits` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeAccountLimits`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AccountLimits`

Request (`DescribeAccountLimitsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeAccountLimitsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountLimits` | list<[AccountLimit](shapes-1.md#accountlimit)> |  | An account limit structure that contain a list of CloudFormation account limits and their values. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB in size, a string that identifies the next page of limits. If no additional page exists, this value is null. |

### `DescribeChangeSet`

- Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the change set. For more information, see [Update CloudFormation stacks using change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=DescribeChangeSet`
- CLI: `aws cloudformation describe-change-set`
- boto3: `describe_change_set` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeChangeSet`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Changes`

Request (`DescribeChangeSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeSetName` | string | yes | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*$` | The name or Amazon Resource Name (ARN) of the change set that you want to describe. |
| `StackName` | string | no | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | If you specified the name of a change set, specify the stack name or ID (ARN) of the change set you want to describe. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `IncludePropertyValues` | boolean | no |  | If `true`, the returned changes include detailed changes in the property values. |

Response (`DescribeChangeSetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeSetName` | string | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the change set. |
| `ChangeSetId` | string | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The Amazon Resource Name (ARN) of the change set. |
| `StackId` | string |  | The Amazon Resource Name (ARN) of the stack that's associated with the change set. |
| `StackName` | string |  | The name of the stack that's associated with the change set. |
| `Description` | string | length 1..1024 | Information about the change set. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | A list of `Parameter` structures that describes the input parameters and their values used to create the change set. For more information, see the [Parameter](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_Parameter.html) data type. |
| `CreationTime` | timestamp |  | The start time when the change set was created, in UTC. |
| `ExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) |  | If the change set execution status is `AVAILABLE`, you can execute the change set. If you can't execute the change set, the status indicates why. For example, a change set might be in an `UNAVAILABLE` state because CloudFormation is still creating it or in an `OBSOLETE` state because the stack was already updated. |
| `Status` | [ChangeSetStatus](shapes-1.md#changesetstatus) |  | The current status of the change set, such as `CREATE_PENDING`, `CREATE_COMPLETE`, or `FAILED`. |
| `StatusReason` | string |  | A description of the change set's status. For example, if your attempt to create a change set failed, CloudFormation shows the error message. |
| `StackDriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) |  | The drift status of the stack when the change set was created. Valid values:<br>- `DRIFTED` – The stack has drifted from its last deployment.<br>- `IN_SYNC` – The stack is in sync with its last deployment.<br>- `NOT_CHECKED` – CloudFormation doesn’t currently return this value.<br>- `UNKNOWN` – The drift status could not be determined.<br>Only present for drift-aware change sets. |
| `NotificationARNs` | list<string> | length 0..5 | The ARNs of the Amazon SNS topics that will be associated with the stack if you execute the change set. |
| `RollbackConfiguration` | [RollbackConfiguration](shapes-1.md#rollbackconfiguration) |  | The rollback triggers for CloudFormation to monitor during stack creation and updating operations, and for the specified monitoring period afterwards. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> |  | If you execute the change set, the list of capabilities that were explicitly acknowledged when the change set was created. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 0..50 | If you execute the change set, the tags that will be associated with the stack. |
| `Changes` | list<[Change](shapes-1.md#change)> |  | A list of `Change` structures that describes the resources CloudFormation changes if you execute the change set. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB, a string that identifies the next page of changes. If there is no additional page, this value is null. |
| `IncludeNestedStacks` | boolean |  | Verifies if `IncludeNestedStacks` is set to `True`. |
| `ParentChangeSetId` | string | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | Specifies the change set ID of the parent change set in the current nested change set hierarchy. |
| `RootChangeSetId` | string | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | Specifies the change set ID of the root change set in the current nested change set hierarchy. |
| `OnStackFailure` | [OnStackFailure](shapes-1.md#onstackfailure) |  | Determines what action will be taken if stack creation fails. When this parameter is specified, the `DisableRollback` parameter to the [ExecuteChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ExecuteChangeSet.html) API operation must not be specified. This must be one of these values:<br>- `DELETE` – Deletes the stack if the stack creation fails. This is only valid when the `ChangeSetType` parameter is set to `CREATE`. If the deletion of the stack fails, the status of the stack is `DELETE_FAILED`.<br>- `DO_NOTHING` – If the stack creation fails, do nothing. This is equivalent to specifying `true` for the `DisableRollback` parameter to the [ExecuteChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ExecuteChangeSet.html) API operation.<br>- `ROLLBACK` – If the stack creation fails, roll back the stack. This is equivalent to specifying `false` for the `DisableRollback` parameter to the [ExecuteChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ExecuteChangeSet.html) API operation. |
| `ImportExistingResources` | boolean |  | Indicates if the change set imports resources that already exist.<br>Note:<br>This parameter can only import resources that have [custom names](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-name.html) in templates. To import resources that do not accept custom names, such as EC2 instances, use the [resource import](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import.html) feature instead. |
| `DeploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) |  | The deployment mode specified when the change set was created. Valid value is `REVERT_DRIFT`. Only present for drift-aware change sets. |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) |  | The deployment configuration specified when the change set was created. |

Errors: [`ChangeSetNotFoundException`](shapes-1.md#changesetnotfoundexception)

### `DescribeChangeSetHooks`

- Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you run the change set.
- HTTP: `POST /` with `Action=DescribeChangeSetHooks`
- CLI: `aws cloudformation describe-change-set-hooks`
- boto3: `describe_change_set_hooks` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeChangeSetHooks`

Request (`DescribeChangeSetHooksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeSetName` | string | yes | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*$` | The name or Amazon Resource Name (ARN) of the change set that you want to describe. |
| `StackName` | string | no | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | If you specified the name of a change set, specify the stack name or stack ID (ARN) of the change set you want to describe. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `LogicalResourceId` | string | no |  | If specified, lists only the Hooks related to the specified `LogicalResourceId`. |

Response (`DescribeChangeSetHooksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeSetId` | string | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The change set identifier (stack ID). |
| `ChangeSetName` | string | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The change set name. |
| `Hooks` | list<[ChangeSetHook](shapes-1.md#changesethook)> |  | List of Hook objects. |
| `Status` | [ChangeSetHooksStatus](shapes-1.md#changesethooksstatus) |  | Provides the status of the change set Hook. |
| `NextToken` | string | length 1..1024 | Pagination token, `null` or empty if no more results. |
| `StackId` | string |  | The stack identifier (stack ID). |
| `StackName` | string |  | The stack name. |

Errors: [`ChangeSetNotFoundException`](shapes-1.md#changesetnotfoundexception)

### `DescribeEvents`

- Returns CloudFormation events based on flexible query criteria. Groups events by operation ID, enabling you to focus on individual stack operations during deployment.<br>An operation is any action performed on a stack, including stack lifecycle actions (Create, Update, Delete, Rollback), change set creation, nested stack creation, and automatic rollbacks triggered by failures. Each operation has a unique identifier (Operation ID) and represents a discrete change attempt on the stack.<br>Returns different types of events including:<br>- Progress events - Status updates during stack operation execution.<br>- Validation errors - Failures from CloudFormation Early Validations.<br>- Provisioning errors - Resource creation and update failures.<br>- Hook invocation errors - Failures from CloudFormation Hook during stack operations.<br>Note:<br>One of `ChangeSetName`, `OperationId` or `StackName` must be specified as input.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws cloudformation describe-events`
- boto3: `describe_events` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OperationEvents`

Request (`DescribeEventsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name or unique stack ID for which you want to retrieve events. If you specified the name of a change set, specify the stack name or ID (ARN) of the change set you want to describe. |
| `ChangeSetName` | string | no | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*$` | The name or Amazon Resource Name (ARN) of the change set for which you want to retrieve events. |
| `OperationId` | string | no |  | The unique identifier of the operation for which you want to retrieve events. |
| `Filters` | [EventFilter](shapes-1.md#eventfilter) | no |  | Filters to apply when retrieving events. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeEventsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationEvents` | list<[OperationEvent](shapes-1.md#operationevent)> |  | A list of operation events that match the specified criteria. |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `DescribeEvents` again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

### `DescribeGeneratedTemplate`

- Describes a generated template. The output includes details about the progress of the creation of a generated template started by a `CreateGeneratedTemplate` API action or the update of a generated template started with an `UpdateGeneratedTemplate` API action.
- HTTP: `POST /` with `Action=DescribeGeneratedTemplate`
- CLI: `aws cloudformation describe-generated-template`
- boto3: `describe_generated_template` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeGeneratedTemplate`

Request (`DescribeGeneratedTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneratedTemplateName` | string | yes | length 1..128 | The name or Amazon Resource Name (ARN) of a generated template. |

Response (`DescribeGeneratedTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GeneratedTemplateId` | string | length 1..256 | The Amazon Resource Name (ARN) of the generated template. The format is `arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}`. For example, `arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc`. |
| `GeneratedTemplateName` | string | length 1..128 | The name of the generated template. |
| `Resources` | list<[ResourceDetail](shapes-1.md#resourcedetail)> | length 1..500 | A list of objects describing the details of the resources in the template generation. |
| `Status` | [GeneratedTemplateStatus](shapes-1.md#generatedtemplatestatus) |  | The status of the template generation. Supported values are:<br>- `CreatePending` - the creation of the template is pending.<br>- `CreateInProgress` - the creation of the template is in progress.<br>- `DeletePending` - the deletion of the template is pending.<br>- `DeleteInProgress` - the deletion of the template is in progress.<br>- `UpdatePending` - the update of the template is pending.<br>- `UpdateInProgress` - the update of the template is in progress.<br>- `Failed` - the template operation failed.<br>- `Complete` - the template operation is complete. |
| `StatusReason` | string | length 1..256 | The reason for the current template generation status. This will provide more details if a failure happened. |
| `CreationTime` | timestamp |  | The time the generated template was created. |
| `LastUpdatedTime` | timestamp |  | The time the generated template was last updated. |
| `Progress` | [TemplateProgress](shapes-2.md#templateprogress) |  | An object describing the progress of the template generation. |
| `StackId` | string |  | The stack ARN of the base stack if a base stack was provided when generating the template. |
| `TemplateConfiguration` | [TemplateConfiguration](shapes-2.md#templateconfiguration) |  | The configuration details of the generated template, including the `DeletionPolicy` and `UpdateReplacePolicy`. |
| `TotalWarnings` | integer | range 0.. | The number of warnings generated for this template. The warnings are found in the details of each of the resources in the template. |

Errors: [`GeneratedTemplateNotFoundException`](shapes-1.md#generatedtemplatenotfoundexception)

### `DescribeOrganizationsAccess`

- Retrieves information about the account's `OrganizationAccess` status. This API can be called either by the management account or the delegated administrator by using the `CallAs` parameter. This API can also be called without the `CallAs` parameter by the management account.
- HTTP: `POST /` with `Action=DescribeOrganizationsAccess`
- CLI: `aws cloudformation describe-organizations-access`
- boto3: `describe_organizations_access` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeOrganizationsAccess`

Request (`DescribeOrganizationsAccessInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DescribeOrganizationsAccessOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [OrganizationStatus](shapes-1.md#organizationstatus) |  | Presents the status of the `OrganizationAccess`. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception)

### `DescribePublisher`

- Returns information about a CloudFormation extension publisher.<br>If you don't supply a `PublisherId`, and you have registered as an extension publisher, `DescribePublisher` returns information about your own publisher account.<br>For more information about registering as a publisher, see:<br>- [RegisterPublisher](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterPublisher.html)<br>- [Publishing extensions to make them available for public use](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/publish-extension.html) in the CloudFormation Command Line Interface (CLI) User Guide
- HTTP: `POST /` with `Action=DescribePublisher`
- CLI: `aws cloudformation describe-publisher`
- boto3: `describe_publisher` (client `cloudformation`)
- IAM actions: `cloudformation:DescribePublisher`
- Idempotent

Request (`DescribePublisherInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The ID of the extension publisher.<br>If you don't supply a `PublisherId`, and you have registered as an extension publisher, `DescribePublisher` returns information about your own publisher account. |

Response (`DescribePublisherOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PublisherId` | string | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The ID of the extension publisher. |
| `PublisherStatus` | [PublisherStatus](shapes-1.md#publisherstatus) |  | Whether the publisher is verified. Currently, all registered publishers are verified. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) |  | The type of account used as the identity provider when registering this publisher with CloudFormation. |
| `PublisherProfile` | string | length 0..1024; pattern `^(http:\|https:)+[^\s]+[\w]$` | The URL to the publisher's profile with the identity provider. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `DescribeResourceScan`

- Describes details of a resource scan.
- HTTP: `POST /` with `Action=DescribeResourceScan`
- CLI: `aws cloudformation describe-resource-scan`
- boto3: `describe_resource_scan` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeResourceScan`

Request (`DescribeResourceScanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceScanId` | string | yes |  | The Amazon Resource Name (ARN) of the resource scan. |

Response (`DescribeResourceScanOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceScanId` | string |  | The Amazon Resource Name (ARN) of the resource scan. The format is `arn:${Partition}:cloudformation:${Region}:${Account}:resourceScan/${Id}`. An example is `arn:aws:cloudformation:us-east-1:123456789012:resourceScan/f5b490f7-7ed4-428a-aa06-31ff25db0772`. |
| `Status` | [ResourceScanStatus](shapes-1.md#resourcescanstatus) |  | Status of the resource scan.<br>IN_PROGRESS<br>The resource scan is still in progress.<br>COMPLETE<br>The resource scan is complete.<br>EXPIRED<br>The resource scan has expired.<br>FAILED<br>The resource scan has failed. |
| `StatusReason` | string |  | The reason for the resource scan status, providing more information if a failure happened. |
| `StartTime` | timestamp |  | The time that the resource scan was started. |
| `EndTime` | timestamp |  | The time that the resource scan was finished. |
| `PercentageCompleted` | double |  | The percentage of the resource scan that has been completed. |
| `ResourceTypes` | list<string> |  | The list of resource types for the specified scan. Resource types are only available for scans with a `Status` set to `COMPLETE` or `FAILED`. |
| `ResourcesScanned` | integer |  | The number of resources that were listed. This is only available for scans with a `Status` set to `COMPLETE`, `EXPIRED`, or `FAILED`. |
| `ResourcesRead` | integer |  | The number of resources that were read. This is only available for scans with a `Status` set to `COMPLETE`, `EXPIRED`, or `FAILED`.<br>Note:<br>This field may be 0 if the resource scan failed with a `ResourceScanLimitExceededException`. |
| `ScanFilters` | list<[ScanFilter](shapes-1.md#scanfilter)> | length 1..1 | The scan filters that were used. |

Errors: [`ResourceScanNotFoundException`](shapes-1.md#resourcescannotfoundexception)

### `DescribeStackDriftDetectionStatus`

- Returns information about a stack drift detection operation. A stack drift detection operation detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. A stack is considered to have drifted if one or more of its resources have drifted. For more information about stack and resource drift, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html).<br>Use DetectStackDrift to initiate a stack drift detection operation. `DetectStackDrift` returns a `StackDriftDetectionId` you can use to monitor the progress of the operation using `DescribeStackDriftDetectionStatus`. Once the drift detection operation has completed, use DescribeStackResourceDrifts to return drift information about the stack and its resources.
- HTTP: `POST /` with `Action=DescribeStackDriftDetectionStatus`
- CLI: `aws cloudformation describe-stack-drift-detection-status`
- boto3: `describe_stack_drift_detection_status` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackDriftDetectionStatus`

Request (`DescribeStackDriftDetectionStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackDriftDetectionId` | string | yes | length 1..36 | The ID of the drift detection results of this operation.<br>CloudFormation generates new results, with a new drift detection ID, each time this operation is run. However, the number of drift results CloudFormation retains for any given stack, and for how long, may vary. |

Response (`DescribeStackDriftDetectionStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackId` | string |  | The ID of the stack. |
| `StackDriftDetectionId` | string | length 1..36 | The ID of the drift detection results of this operation.<br>CloudFormation generates new results, with a new drift detection ID, each time this operation is run. However, the number of reports CloudFormation retains for any given stack, and for how long, may vary. |
| `StackDriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) |  | Status of the stack's actual configuration compared to its expected configuration.<br>- `DRIFTED`: The stack differs from its expected template configuration. A stack is considered to have drifted if one or more of its resources have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked if the stack differs from its expected template configuration.<br>- `IN_SYNC`: The stack's actual configuration matches its expected template configuration.<br>- `UNKNOWN`: CloudFormation could not run drift detection for a resource in the stack. See the `DetectionStatusReason` for details. |
| `DetectionStatus` | [StackDriftDetectionStatus](shapes-2.md#stackdriftdetectionstatus) |  | The status of the stack drift detection operation.<br>- `DETECTION_COMPLETE`: The stack drift detection operation has successfully completed for all resources in the stack that support drift detection. (Resources that don't currently support stack detection remain unchecked.)<br>If you specified logical resource IDs for CloudFormation to use as a filter for the stack drift detection operation, only the resources with those logical IDs are checked for drift.<br>- `DETECTION_FAILED`: The stack drift detection operation has failed for at least one resource in the stack. Results will be available for resources on which CloudFormation successfully completed drift detection.<br>- `DETECTION_IN_PROGRESS`: The stack drift detection operation is currently in progress. |
| `DetectionStatusReason` | string |  | The reason the stack drift detection operation has its current status. |
| `DriftedStackResourceCount` | integer |  | Total number of stack resources that have drifted. This is NULL until the drift detection operation reaches a status of `DETECTION_COMPLETE`. This value will be 0 for stacks whose drift status is `IN_SYNC`. |
| `Timestamp` | timestamp |  | Time at which the stack drift detection operation was initiated. |

### `DescribeStackEvents`

- Returns all stack related events for a specified stack in reverse chronological order. For more information about a stack's event history, see [Understand CloudFormation stack creation events](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-resource-configuration-complete.html) in the CloudFormation User Guide.<br>Note:<br>You can list events for stacks that have failed to create or have been deleted by specifying the unique stack identifier (stack ID).
- HTTP: `POST /` with `Action=DescribeStackEvents`
- CLI: `aws cloudformation describe-stack-events`
- boto3: `describe_stack_events` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StackEvents`

Request (`DescribeStackEventsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or the unique stack ID that's associated with the stack, which aren't always interchangeable:<br>- Running stacks: You can specify either the stack's name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeStackEventsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackEvents` | list<[StackEvent](shapes-2.md#stackevent)> |  | A list of `StackEvents` structures. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB in size, a string that identifies the next page of events. If no additional page exists, this value is null. |

### `DescribeStackInstance`

- Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and Amazon Web Services Region.<br>For a list of stack instances that are associated with a specific StackSet, use ListStackInstances.
- HTTP: `POST /` with `Action=DescribeStackInstance`
- CLI: `aws cloudformation describe-stack-instance`
- boto3: `describe_stack_instance` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackInstance`

Request (`DescribeStackInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or the unique stack ID of the StackSet that you want to get stack instance information for. |
| `StackInstanceAccount` | string | yes | pattern `^[0-9]{12}$` | The ID of an Amazon Web Services account that's associated with this stack instance. |
| `StackInstanceRegion` | string | yes | pattern `^[a-zA-Z0-9-]{1,128}$` | The name of a Region that's associated with this stack instance. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DescribeStackInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackInstance` | [StackInstance](shapes-2.md#stackinstance) |  | The stack instance that matches the specified request parameters. |

Errors: [`StackInstanceNotFoundException`](shapes-2.md#stackinstancenotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `DescribeStackRefactor`

- Describes the stack refactor status.
- HTTP: `POST /` with `Action=DescribeStackRefactor`
- CLI: `aws cloudformation describe-stack-refactor`
- boto3: `describe_stack_refactor` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackRefactor`

Request (`DescribeStackRefactorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackRefactorId` | string | yes |  | The ID associated with the stack refactor created from the CreateStackRefactor action. |

Response (`DescribeStackRefactorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Description` | string | length 1..1024 | A description to help you identify the refactor. |
| `StackRefactorId` | string |  | The ID associated with the stack refactor created from the CreateStackRefactor action. |
| `StackIds` | list<string> |  | The unique ID for each stack. |
| `ExecutionStatus` | [StackRefactorExecutionStatus](shapes-2.md#stackrefactorexecutionstatus) |  | The stack refactor execution operation status that's provided after calling the ExecuteStackRefactor action. |
| `ExecutionStatusReason` | string |  | A detailed explanation for the stack refactor `ExecutionStatus`. |
| `Status` | [StackRefactorStatus](shapes-2.md#stackrefactorstatus) |  | The stack refactor operation status that's provided after calling the CreateStackRefactor action. |
| `StatusReason` | string |  | A detailed explanation for the stack refactor operation `Status`. |

Errors: [`StackRefactorNotFoundException`](shapes-2.md#stackrefactornotfoundexception)

### `DescribeStackResource`

- Returns a description of the specified resource in the specified stack.<br>For deleted stacks, DescribeStackResource returns resource information for up to 90 days after the stack has been deleted.
- HTTP: `POST /` with `Action=DescribeStackResource`
- CLI: `aws cloudformation describe-stack-resource`
- boto3: `describe_stack_resource` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackResource`

Request (`DescribeStackResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or the unique stack ID that's associated with the stack, which aren't always interchangeable:<br>- Running stacks: You can specify either the stack's name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource as specified in the template. |

Response (`DescribeStackResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackResourceDetail` | [StackResourceDetail](shapes-2.md#stackresourcedetail) |  | A `StackResourceDetail` structure that contains the description of the specified resource in the specified stack. |

### `DescribeStackResourceDrifts`

- Returns drift information for the resources that have been checked for drift in the specified stack. This includes actual and expected configuration values for resources where CloudFormation detects configuration drift.<br>For a given stack, there will be one `StackResourceDrift` for each stack resource that has been checked for drift. Resources that haven't yet been checked for drift aren't included. Resources that don't currently support drift detection aren't checked, and so not included. For a list of resources that support drift detection, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html).<br>Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect drift on all supported resources for a given stack.
- HTTP: `POST /` with `Action=DescribeStackResourceDrifts`
- CLI: `aws cloudformation describe-stack-resource-drifts`
- boto3: `describe_stack_resource_drifts` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackResourceDrifts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeStackResourceDriftsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name of the stack for which you want drift information. |
| `StackResourceDriftStatusFilters` | list<[StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus)> | no | length 1..4 | The resource drift status values to use as filters for the resource drift results returned.<br>- `DELETED`: The resource differs from its expected template configuration in that the resource has been deleted.<br>- `MODIFIED`: One or more resource properties differ from their expected template values.<br>- `IN_SYNC`: The resource's actual configuration matches its expected template configuration.<br>- `NOT_CHECKED`: CloudFormation doesn't currently return this value.<br>- `UNKNOWN`: CloudFormation could not run drift detection for the resource. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results. |

Response (`DescribeStackResourceDriftsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackResourceDrifts` | list<[StackResourceDrift](shapes-2.md#stackresourcedrift)> |  | Drift information for the resources that have been checked for drift in the specified stack. This includes actual and expected configuration values for resources where CloudFormation detects drift.<br>For a given stack, there will be one `StackResourceDrift` for each stack resource that has been checked for drift. Resources that haven't yet been checked for drift aren't included. Resources that do not currently support drift detection aren't checked, and so not included. For a list of resources that support drift detection, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html). |
| `NextToken` | string | length 1..1024 | If the request doesn't return all the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `DescribeStackResourceDrifts` again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to `null`. |

### `DescribeStackResources`

- Returns Amazon Web Services resource descriptions for running and deleted stacks. If `StackName` is specified, all the associated resources that are part of the stack are returned. If `PhysicalResourceId` is specified, the associated resources of the stack that the resource belongs to are returned.<br>Note:<br>Only the first 100 resources will be returned. If your stack has more resources than this, you should use `ListStackResources` instead.<br>For deleted stacks, `DescribeStackResources` returns resource information for up to 90 days after the stack has been deleted.<br>You must specify either `StackName` or `PhysicalResourceId`, but not both. In addition, you can specify `LogicalResourceId` to filter the returned result. For more information about resources, the `LogicalResourceId` and `PhysicalResourceId`, see the [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/).<br>Note:<br>A `ValidationError` is returned if you specify both `StackName` and `PhysicalResourceId` in the same request.
- HTTP: `POST /` with `Action=DescribeStackResources`
- CLI: `aws cloudformation describe-stack-resources`
- boto3: `describe_stack_resources` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackResources`

Request (`DescribeStackResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no |  | The name or the unique stack ID that is associated with the stack, which aren't always interchangeable:<br>- Running stacks: You can specify either the stack's name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID.<br>Required: Conditional. If you don't specify `StackName`, you must specify `PhysicalResourceId`. |
| `LogicalResourceId` | string | no |  | The logical name of the resource as specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of a resource supported by CloudFormation.<br>For example, for an Amazon Elastic Compute Cloud (EC2) instance, `PhysicalResourceId` corresponds to the `InstanceId`. You can pass the EC2 `InstanceId` to `DescribeStackResources` to find which stack the instance belongs to and what other resources are part of the stack.<br>Required: Conditional. If you don't specify `PhysicalResourceId`, you must specify `StackName`. |

Response (`DescribeStackResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackResources` | list<[StackResource](shapes-2.md#stackresource)> |  | A list of `StackResource` structures. |

### `DescribeStackSet`

- Returns the description of the specified StackSet.<br>Note:<br>This API provides strongly consistent reads meaning it will always return the most up-to-date data.
- HTTP: `POST /` with `Action=DescribeStackSet`
- CLI: `aws cloudformation describe-stack-set`
- boto3: `describe_stack_set` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackSet`

Request (`DescribeStackSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or unique ID of the StackSet whose description you want. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DescribeStackSetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackSet` | [StackSet](shapes-2.md#stackset) |  | The specified StackSet. |

Errors: [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `DescribeStackSetOperation`

- Returns the description of the specified StackSet operation.<br>Reports role provisioning and stack instances deployment progress in `StatusDetails.Stages`. A breakdown for each Amazon Web Services Region is available in `RegionalStatusDetails`.<br>Note:<br>This API provides strongly consistent reads meaning it will always return the most up-to-date data.
- HTTP: `POST /` with `Action=DescribeStackSetOperation`
- CLI: `aws cloudformation describe-stack-set-operation`
- boto3: `describe_stack_set_operation` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStackSetOperation`

Request (`DescribeStackSetOperationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes |  | The name or the unique stack ID of the StackSet for the stack operation. |
| `OperationId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique ID of the StackSet operation. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DescribeStackSetOperationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackSetOperation` | [StackSetOperation](shapes-2.md#stacksetoperation) |  | The specified StackSet operation. |

Errors: [`OperationNotFoundException`](shapes-1.md#operationnotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `DescribeStacks`

- Returns the description for the specified stack; if no stack name was specified, then it returns the description for all the stacks created. For more information about a stack's event history, see [Understand CloudFormation stack creation events](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-resource-configuration-complete.html) in the CloudFormation User Guide.<br>Note:<br>If the stack doesn't exist, a `ValidationError` is returned.
- HTTP: `POST /` with `Action=DescribeStacks`
- CLI: `aws cloudformation describe-stacks`
- boto3: `describe_stacks` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeStacks`, `cloudformation:ListStacks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Stacks`

Request (`DescribeStacksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no |  | Note:<br>If you don't pass a parameter to `StackName`, the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the ListStacks API if you're not passing a parameter to `StackName`.<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:\*:\*:stack/\*/\*" }] }<br>The name or the unique stack ID that's associated with the stack, which aren't always interchangeable:<br>- Running stacks: You can specify either the stack's name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeStacksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Stacks` | list<[Stack](shapes-2.md#stack)> |  | A list of stack structures. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB in size, a string that identifies the next page of stacks. If no additional page exists, this value is null. |

### `DescribeType`

- Returns detailed information about an extension from the CloudFormation registry in your current account and Region.<br>If you specify a `VersionId`, `DescribeType` returns information about that specific extension version. Otherwise, it returns information about the default extension version.<br>For more information, see [Edit configuration data for extensions in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-set-configuration.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `Action=DescribeType`
- CLI: `aws cloudformation describe-type`
- boto3: `describe_type` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeType`
- Idempotent

Request (`DescribeTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension.<br>Conditional: You must specify either `TypeName` and `Type`, or `Arn`. |
| `VersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The ID of a specific version of the extension. The version ID is the value at the end of the Amazon Resource Name (ARN) assigned to the extension version when it is registered.<br>If you specify a `VersionId`, `DescribeType` returns information about that specific extension version. Otherwise, it returns information about the default extension version. |
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The publisher ID of the extension publisher.<br>Extensions provided by Amazon Web Services are not assigned a publisher ID. |
| `PublicVersionNumber` | string | no | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | The version number of a public third-party extension. |

Response (`DescribeTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension. |
| `Type` | [RegistryType](shapes-1.md#registrytype) |  | The kind of extension. |
| `TypeName` | string | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>If the extension is a public third-party type you have activated with a type name alias, CloudFormation returns the type name alias. For more information, see [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html). |
| `DefaultVersionId` | string | length 1..128; pattern `^[A-Za-z0-9-]+$` | The ID of the default version of the extension. The default version is used when the extension version isn't specified.<br>This applies only to private extensions you have registered in your account. For public extensions, both those provided by Amazon Web Services and published by third parties, CloudFormation returns `null`. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html).<br>To set the default version of an extension, use SetTypeDefaultVersion. |
| `IsDefaultVersion` | boolean |  | Whether the specified extension version is set as the default version.<br>This applies only to private extensions you have registered in your account, and extensions published by Amazon Web Services. For public third-party extensions, whether they are activated in your account, CloudFormation returns `null`. |
| `TypeTestsStatus` | [TypeTestsStatus](shapes-2.md#typetestsstatus) |  | The contract test status of the registered extension version. To return the extension test status of a specific extension version, you must specify `VersionId`.<br>This applies only to registered private extension versions. CloudFormation doesn't return this information for public extensions, whether they are activated in your account.<br>- `PASSED`: The extension has passed all its contract tests.<br>An extension must have a test status of `PASSED` before it can be published. For more information, see [Publishing extensions to make them available for public use](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-publish.html) in the CloudFormation Command Line Interface (CLI) User Guide.<br>- `FAILED`: The extension has failed one or more contract tests.<br>- `IN_PROGRESS`: Contract tests are currently being performed on the extension.<br>- `NOT_TESTED`: Contract tests haven't been performed on the extension. |
| `TypeTestsStatusDescription` | string | length 1..1024; pattern `^[\s\S]+$` | The description of the test status. To return the extension test status of a specific extension version, you must specify `VersionId`.<br>This applies only to registered private extension versions. CloudFormation doesn't return this information for public extensions, whether they are activated in your account. |
| `Description` | string | length 1..1024 | The description of the extension. |
| `Schema` | string | length 1..16777216 | The schema that defines the extension.<br>For more information, see [Resource type schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html) in the CloudFormation Command Line Interface (CLI) User Guide and the [CloudFormation Hooks User Guide](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html). |
| `ProvisioningType` | [ProvisioningType](shapes-1.md#provisioningtype) |  | For resource type extensions, the provisioning behavior of the resource type. CloudFormation determines the provisioning type during registration, based on the types of handlers in the schema handler package submitted.<br>Valid values include:<br>- `FULLY_MUTABLE`: The resource type includes an update handler to process updates to the type during stack update operations.<br>- `IMMUTABLE`: The resource type doesn't include an update handler, so the type can't be updated and must instead be replaced during stack update operations.<br>- `NON_PROVISIONABLE`: The resource type doesn't include all the following handlers, and therefore can't actually be provisioned.<br>- create<br>- read<br>- delete |
| `DeprecatedStatus` | [DeprecatedStatus](shapes-1.md#deprecatedstatus) |  | The deprecation status of the extension version.<br>Valid values include:<br>- `LIVE`: The extension is activated or registered and can be used in CloudFormation operations, dependent on its provisioning behavior and visibility scope.<br>- `DEPRECATED`: The extension has been deactivated or deregistered and can no longer be used in CloudFormation operations.<br>For public third-party extensions, CloudFormation returns `null`. |
| `LoggingConfig` | [LoggingConfig](shapes-1.md#loggingconfig) |  | Contains logging configuration information for private extensions. This applies only to private extensions you have registered in your account. For public extensions, both those provided by Amazon Web Services and published by third parties, CloudFormation returns `null`. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html). |
| `RequiredActivatedTypes` | list<[RequiredActivatedType](shapes-1.md#requiredactivatedtype)> |  | For extensions that are modules, the public third-party extensions that must be activated in your account in order for the module itself to be activated. |
| `ExecutionRoleArn` | string | length 1..256; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM execution role used to register the extension. This applies only to private extensions you have registered in your account. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html).<br>If the registered extension calls any Amazon Web Services APIs, you must create an [IAM execution role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) that includes the necessary permissions to call those Amazon Web Services APIs, and provision that execution role in your account. CloudFormation then assumes that execution role to provide your extension with the appropriate credentials. |
| `Visibility` | [Visibility](shapes-2.md#visibility) |  | The scope at which the extension is visible and usable in CloudFormation operations.<br>Valid values include:<br>- `PRIVATE`: The extension is only visible and usable within the account in which it is registered. CloudFormation marks any extensions you register as `PRIVATE`.<br>- `PUBLIC`: The extension is publicly visible and usable within any Amazon Web Services account. |
| `SourceUrl` | string | length 0..4096 | The URL of the source code for the extension. |
| `DocumentationUrl` | string | length 0..4096 | The URL of a page providing detailed documentation for this extension. |
| `LastUpdated` | timestamp |  | When the specified extension version was registered. This applies only to:<br>- Private extensions you have registered in your account. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html).<br>- Public extensions you have activated in your account with auto-update specified. For more information, see [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html). |
| `TimeCreated` | timestamp |  | When the specified private extension version was registered or activated in your account. |
| `ConfigurationSchema` | string | length 1..60000; pattern `^[\s\S]+$` | A JSON string that represent the current configuration data for the extension in this account and Region.<br>To set the configuration data for an extension, use [SetTypeConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html). |
| `PublisherId` | string | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The publisher ID of the extension publisher.<br>This applies only to public third-party extensions. For private registered extensions, and extensions provided by Amazon Web Services, CloudFormation returns `null`. |
| `OriginalTypeName` | string | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | For public extensions that have been activated for this account and Region, the type name of the public extension.<br>If you specified a `TypeNameAlias` when enabling the extension in this account and Region, CloudFormation treats that alias as the extension's type name within the account and Region, not the type name of the public extension. For more information, see [Use aliases to refer to extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-alias) in the CloudFormation User Guide. |
| `OriginalTypeArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | For public extensions that have been activated for this account and Region, the Amazon Resource Name (ARN) of the public extension. |
| `PublicVersionNumber` | string | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | The version number of a public third-party extension.<br>This applies only if you specify a public extension you have activated in your account, or specify a public extension without specifying a version. For all other extensions, CloudFormation returns `null`. |
| `LatestPublicVersion` | string | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | The latest version of a public extension that is available for use.<br>This only applies if you specify a public extension, and you don't specify a version. For all other requests, CloudFormation returns `null`. |
| `IsActivated` | boolean |  | Whether the extension is activated in the account and Region.<br>This only applies to public third-party extensions. For all other extensions, CloudFormation returns `null`. |
| `AutoUpdate` | boolean |  | Whether CloudFormation automatically updates the extension in this account and Region when a new minor version is published by the extension publisher. Major versions released by the publisher must be manually updated. For more information, see [Automatically use new versions of extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-auto) in the CloudFormation User Guide. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception), [`TypeNotFoundException`](shapes-2.md#typenotfoundexception)

### `DescribeTypeRegistration`

- Returns information about an extension's registration, including its current status and type and version identifiers.<br>When you initiate a registration request using RegisterType, you can then use DescribeTypeRegistration to monitor the progress of that registration request.<br>Once the registration request has completed, use DescribeType to return detailed information about an extension.
- HTTP: `POST /` with `Action=DescribeTypeRegistration`
- CLI: `aws cloudformation describe-type-registration`
- boto3: `describe_type_registration` (client `cloudformation`)
- IAM actions: `cloudformation:DescribeTypeRegistration`
- Idempotent

Request (`DescribeTypeRegistrationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistrationToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The identifier for this registration request.<br>This registration token is generated by CloudFormation when you initiate a registration request using RegisterType. |

Response (`DescribeTypeRegistrationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProgressStatus` | [RegistrationStatus](shapes-1.md#registrationstatus) |  | The current status of the extension registration request. |
| `Description` | string | length 1..1024 | The description of the extension registration request. |
| `TypeArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of the extension being registered.<br>For registration requests with a `ProgressStatus` of other than `COMPLETE`, this will be `null`. |
| `TypeVersionArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The Amazon Resource Name (ARN) of this specific version of the extension being registered.<br>For registration requests with a `ProgressStatus` of other than `COMPLETE`, this will be `null`. |

Errors: [`CFNRegistryException`](shapes-1.md#cfnregistryexception)

### `DetectStackDrift`

- Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For each resource in the stack that supports drift detection, CloudFormation compares the actual configuration of the resource with its expected template configuration. Only resource properties explicitly defined in the stack template are checked for drift. A stack is considered to have drifted if one or more of its resources differ from their expected template configurations. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html).<br>Use `DetectStackDrift` to detect drift on all supported resources for a given stack, or DetectStackResourceDrift to detect drift on individual resources.<br>For a list of stack resources that currently support drift detection, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html).<br>`DetectStackDrift` can take up to several minutes, depending on the number of resources contained within the stack. Use DescribeStackDriftDetectionStatus to monitor the progress of a detect stack drift operation. Once the drift detection operation has completed, use DescribeStackResourceDrifts to return drift information about the stack and its resources.<br>When detecting drift on a stack, CloudFormation doesn't detect drift on any nested stacks belonging to that stack. Perform `DetectStackDrift` directly on the nested stack itself.
- HTTP: `POST /` with `Action=DetectStackDrift`
- CLI: `aws cloudformation detect-stack-drift`
- boto3: `detect_stack_drift` (client `cloudformation`)
- IAM actions: `cloudformation:DetectStackDrift`, `cloudformation:DetectStackResourceDrift`

Request (`DetectStackDriftInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name of the stack for which you want to detect drift. |
| `LogicalResourceIds` | list<string> | no | length 1..200 | The logical names of any resources you want to use as filters. |

Response (`DetectStackDriftOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackDriftDetectionId` | string | length 1..36 | The ID of the drift detection results of this operation.<br>CloudFormation generates new results, with a new drift detection ID, each time this operation is run. However, the number of drift results CloudFormation retains for any given stack, and for how long, may vary. |

### `DetectStackResourceDrift`

- Returns information about whether a resource's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. This information includes actual and expected property values for resources in which CloudFormation detects drift. Only resource properties explicitly defined in the stack template are checked for drift. For more information about stack and resource drift, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html).<br>Use `DetectStackResourceDrift` to detect drift on individual resources, or DetectStackDrift to detect drift on all resources in a given stack that support drift detection.<br>Resources that don't currently support drift detection can't be checked. For a list of resources that support drift detection, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html).
- HTTP: `POST /` with `Action=DetectStackResourceDrift`
- CLI: `aws cloudformation detect-stack-resource-drift`
- boto3: `detect_stack_resource_drift` (client `cloudformation`)
- IAM actions: `cloudformation:DetectStackResourceDrift`

Request (`DetectStackResourceDriftInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name of the stack to which the resource belongs. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource for which to return drift information. |

Response (`DetectStackResourceDriftOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackResourceDrift` | [StackResourceDrift](shapes-2.md#stackresourcedrift) |  | Information about whether the resource's actual configuration has drifted from its expected template configuration, including actual and expected property values and any differences detected. |

### `DetectStackSetDrift`

- Detect drift on a StackSet. When CloudFormation performs drift detection on a StackSet, it performs drift detection on the stack associated with each stack instance in the StackSet. For more information, see [Performing drift detection on CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-drift.html).<br>`DetectStackSetDrift` returns the `OperationId` of the StackSet drift detection operation. Use this operation id with DescribeStackSetOperation to monitor the progress of the drift detection operation. The drift detection operation may take some time, depending on the number of stack instances included in the StackSet, in addition to the number of resources included in each stack.<br>Once the operation has completed, use the following actions to return drift information:<br>- Use DescribeStackSet to return detailed information about the stack set, including detailed information about the last completed drift operation performed on the StackSet. (Information about drift operations that are in progress isn't included.)<br>- Use ListStackInstances to return a list of stack instances belonging to the StackSet, including the drift status and last drift time checked of each instance.<br>- Use DescribeStackInstance to return detailed information about a specific stack instance, including its drift status and last drift time checked.<br>You can only run a single drift detection operation on a given StackSet at one time.<br>To stop a drift detection StackSet operation, use StopStackSetOperation.
- HTTP: `POST /` with `Action=DetectStackSetDrift`
- CLI: `aws cloudformation detect-stack-set-drift`
- boto3: `detect_stack_set_drift` (client `cloudformation`)
- IAM actions: `cloudformation:DetectStackSetDrift`

Request (`DetectStackSetDriftInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes | pattern `^[a-zA-Z][-a-zA-Z0-9]*(?::[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12})?$` | The name of the StackSet on which to perform the drift detection operation. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | The user-specified preferences for how CloudFormation performs a StackSet operation.<br>For more information about maximum concurrent accounts and failure tolerance, see [StackSet operation options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-ops-options). |
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The ID of the StackSet operation. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |

Response (`DetectStackSetDriftOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The ID of the drift detection StackSet operation.<br>You can use this operation ID with DescribeStackSetOperation to monitor the progress of the drift detection operation. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `EstimateTemplateCost`

- Returns the estimated monthly cost of a template. The return value is an Amazon Web Services Simple Monthly Calculator URL with a query string that describes the resources required to run the template.
- HTTP: `POST /` with `Action=EstimateTemplateCost`
- CLI: `aws cloudformation estimate-template-cost`
- boto3: `estimate_template_cost` (client `cloudformation`)
- IAM actions: `cloudformation:EstimateTemplateCost`

Request (`EstimateTemplateCostInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateBody` | string | no | length 1.. | Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must pass `TemplateBody` or `TemplateURL`. If both are passed, only `TemplateBody` is used. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template that's located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`. URLs from S3 static websites are not supported.<br>Conditional: You must pass `TemplateURL` or `TemplateBody`. If both are passed, only `TemplateBody` is used. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of `Parameter` structures that specify input parameters. |

Response (`EstimateTemplateCostOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Url` | string |  | An Amazon Web Services Simple Monthly Calculator URL with a query string that describes the resources required to run the template. |

### `ExecuteChangeSet`

- Updates a stack using the input information that was provided when the specified change set was created. After the call successfully completes, CloudFormation starts updating the stack. Use the DescribeStacks action to view the status of the update.<br>When you execute a change set, CloudFormation deletes all other change sets associated with the stack because they aren't valid for the updated stack.<br>If a stack policy is associated with the stack, CloudFormation enforces the policy during the update. You can't specify a temporary stack policy that overrides the current policy.<br>To create a change set for the entire stack hierarchy, `IncludeNestedStacks` must have been set to `True`.
- HTTP: `POST /` with `Action=ExecuteChangeSet`
- CLI: `aws cloudformation execute-change-set`
- boto3: `execute_change_set` (client `cloudformation`)
- IAM actions: `cloudformation:ExecuteChangeSet`, `cloudformation:TagResource`, `cloudformation:UntagResource`

Request (`ExecuteChangeSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeSetName` | string | yes | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*$` | The name or Amazon Resource Name (ARN) of the change set that you want use to update the specified stack. |
| `StackName` | string | no | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | If you specified the name of a change set, specify the stack name or Amazon Resource Name (ARN) that's associated with the change set you want to execute. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique identifier for this `ExecuteChangeSet` request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to execute a change set to update a stack with the same name. You might retry `ExecuteChangeSet` requests to ensure that CloudFormation successfully received them. |
| `DisableRollback` | boolean | no |  | Preserves the state of previously provisioned resources when an operation fails. This parameter can't be specified when the `OnStackFailure` parameter to the [CreateChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateChangeSet.html) API operation was specified.<br>- `True` - if the stack creation fails, do nothing. This is equivalent to specifying `DO_NOTHING` for the `OnStackFailure` parameter to the [CreateChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateChangeSet.html) API operation.<br>- `False` - if the stack creation fails, roll back the stack. This is equivalent to specifying `ROLLBACK` for the `OnStackFailure` parameter to the [CreateChangeSet](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateChangeSet.html) API operation.<br>Default: `True` |
| `RetainExceptOnCreate` | boolean | no |  | When set to `true`, newly created resources are deleted when the operation rolls back. This includes newly created resources marked with a deletion policy of `Retain`.<br>Default: `false` |

Response (`ExecuteChangeSetOutput`):

(no members)

Errors: [`ChangeSetNotFoundException`](shapes-1.md#changesetnotfoundexception), [`InsufficientCapabilitiesException`](shapes-1.md#insufficientcapabilitiesexception), [`InvalidChangeSetStatusException`](shapes-1.md#invalidchangesetstatusexception), [`TokenAlreadyExistsException`](shapes-2.md#tokenalreadyexistsexception)

### `ExecuteStackRefactor`

- Executes the stack refactor operation.
- HTTP: `POST /` with `Action=ExecuteStackRefactor`
- CLI: `aws cloudformation execute-stack-refactor`
- boto3: `execute_stack_refactor` (client `cloudformation`)
- IAM actions: `cloudformation:ExecuteStackRefactor`

Request (`ExecuteStackRefactorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackRefactorId` | string | yes |  | The ID associated with the stack refactor created from the CreateStackRefactor action. |

Response: none

### `GetGeneratedTemplate`

- Retrieves a generated template. If the template is in an `InProgress` or `Pending` status then the template returned will be the template when the template was last in a `Complete` status. If the template has not yet been in a `Complete` status then an empty template will be returned.
- HTTP: `POST /` with `Action=GetGeneratedTemplate`
- CLI: `aws cloudformation get-generated-template`
- boto3: `get_generated_template` (client `cloudformation`)
- IAM actions: `cloudformation:GetGeneratedTemplate`

Request (`GetGeneratedTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [TemplateFormat](shapes-2.md#templateformat) | no |  | The language to use to retrieve for the generated template. Supported values are:<br>- `JSON`<br>- `YAML` |
| `GeneratedTemplateName` | string | yes | length 1..128 | The name or Amazon Resource Name (ARN) of the generated template. The format is `arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}`. For example, `arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc`. |

Response (`GetGeneratedTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [GeneratedTemplateStatus](shapes-1.md#generatedtemplatestatus) |  | The status of the template generation. Supported values are:<br>- `CreatePending` - the creation of the template is pending.<br>- `CreateInProgress` - the creation of the template is in progress.<br>- `DeletePending` - the deletion of the template is pending.<br>- `DeleteInProgress` - the deletion of the template is in progress.<br>- `UpdatePending` - the update of the template is pending.<br>- `UpdateInProgress` - the update of the template is in progress.<br>- `Failed` - the template operation failed.<br>- `Complete` - the template operation is complete. |
| `TemplateBody` | string | length 1.. | The template body of the generated template, in the language specified by the `Language` parameter. |

Errors: [`GeneratedTemplateNotFoundException`](shapes-1.md#generatedtemplatenotfoundexception)

Example from the model (`smithy.api#examples` of `GetGeneratedTemplate`, lines 7464-7474 of the model file, verbatim): To get a generated template in JSON format

```json
          {
            "title": "To get a generated template in JSON format",
            "documentation": "This example gets a generated template ins JSON format.",
            "input": {
              "GeneratedTemplateName": "JazzyTemplate"
            },
            "output": {
              "Status": "COMPLETE",
              "TemplateBody": "{\"Metadata\":{\"TemplateId\":\"arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/*\"},\"Parameters\":{\"Stage\":{\"Default\":\"beta\",\"Type\":\"String\"}},\"Resources\":{\"TestRole\":{\"Properties\":{\"AssumeRolePolicyDocument\":{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":{\"Fn::Sub\":[\"arn:${AWS::Partition}:iam::${AccountId}:root\",{\"AccountId\":{\"Fn::AccountIdFromAlias\":\"test-account-alias\"}}]}},\"Action\":\"sts:AssumeRole\"}]}},\"Type\":\"AWS::IAM::Role\",\"DeletionPolicy\":\"Delete\"},\"DocumentationPartl7ob4vsd76vs\":{\"UpdateReplacePolicy\":\"Retain\",\"Type\":\"AWS::ApiGateway::DocumentationPart\",\"DeletionPolicy\":\"Retain\",\"Properties\":{\"RestApiId\":\"l7ob4vsd76\",\"Properties\":\"{\\n  \\\"description\\\" : \\\"ListGeneratedTemplates 200 response\\\"\\n}\",\"Location\":{\"Path\":\"/ListGeneratedTemplates\",\"Type\":\"RESPONSE\",\"Method\":\"POST\",\"StatusCode\":\"200\"}}}}}"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetGeneratedTemplate`, lines 7475-7486 of the model file, verbatim): To get a generated template in YAML format

```json
          {
            "title": "To get a generated template in YAML format",
            "documentation": "This example gets a generated template in YAML format.",
            "input": {
              "GeneratedTemplateName": "JazzyTemplate",
              "Format": "YAML"
            },
            "output": {
              "Status": "COMPLETE",
              "TemplateBody": "---\nMetadata:\n  TemplateId: \"arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/*\"\nParameters:\n  Stage:\n    Default: \"beta\"\n    Type: \"String\"\nResources:\n  TestRole:\n    Properties:\n      AssumeRolePolicyDocument:\n        Version: \"2012-10-17\"\n        Statement:\n        - Effect: \"Allow\"\n          Principal:\n            AWS:\n              Fn::Sub:\n              - \"arn:${AWS::Partition}:iam::${AccountId}:root\"\n              - AccountId:\n                  Fn::AccountIdFromAlias: \"test-account-alias\"\n          Action: \"sts:AssumeRole\"\n    Type: \"AWS::IAM::Role\"\n    DeletionPolicy: \"Delete\"\n  DocumentationPartl7ob4vsd76vsnAlFMLXKVm:\n    UpdateReplacePolicy: \"Retain\"\n    Type: \"AWS::ApiGateway::DocumentationPart\"\n    DeletionPolicy: \"Retain\"\n    Properties:\n      RestApiId: \"l7ob4vsd76\"\n      Properties: \"{\\n  \\\"description\\\" : \\\"ListGeneratedTemplates 200 response\\\"\\n\\\n        }\"\n      Location:\n        Path: \"/ListGeneratedTemplates\"\n        Type: \"RESPONSE\"\n        Method: \"POST\"\n        StatusCode: \"200\"\n"
            }
          }
```

### `GetHookResult`

- Retrieves detailed information and remediation guidance for a Hook invocation result.<br>If the Hook uses a KMS key to encrypt annotations, callers of the `GetHookResult` operation must have `kms:Decrypt` permissions. For more information, see [KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-kms-key-policy.html) in the CloudFormation Hooks User Guide.
- HTTP: `POST /` with `Action=GetHookResult`
- CLI: `aws cloudformation get-hook-result`
- boto3: `get_hook_result` (client `cloudformation`)
- IAM actions: `cloudformation:GetHookResult`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`GetHookResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HookResultId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (ID) of the Hook invocation result that you want details about. You can get the ID from the [ListHookResults](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListHookResults.html) operation. |

Response (`GetHookResultOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HookResultId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the Hook result. |
| `InvocationPoint` | [HookInvocationPoint](shapes-1.md#hookinvocationpoint) |  | The specific point in the provisioning process where the Hook is invoked. |
| `FailureMode` | [HookFailureMode](shapes-1.md#hookfailuremode) |  | The failure mode of the invocation. |
| `TypeName` | string | length 10..196 | The name of the Hook that was invoked. |
| `OriginalTypeName` | string | length 10..196 | The original public type name of the Hook when an alias is used.<br>For example, if you activate `AWS::Hooks::GuardHook` with alias `MyCompany::Custom::GuardHook`, then `TypeName` will be `MyCompany::Custom::GuardHook` and `OriginalTypeName` will be `AWS::Hooks::GuardHook`. |
| `TypeVersionId` | string | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version identifier of the Hook that was invoked. |
| `TypeConfigurationVersionId` | string | length 1..128; pattern `^[A-Za-z0-9-]+$` | The version identifier of the Hook configuration data that was used during invocation. |
| `TypeArn` | string | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/hook/[A-Za-z0-9-]+/?$` | The Amazon Resource Name (ARN) of the Hook. |
| `Status` | [HookStatus](shapes-1.md#hookstatus) |  | The status of the Hook invocation. The following statuses are possible:<br>- `HOOK_IN_PROGRESS`: The Hook is currently running.<br>- `HOOK_COMPLETE_SUCCEEDED`: The Hook completed successfully.<br>- `HOOK_COMPLETE_FAILED`: The Hook completed but failed validation.<br>- `HOOK_FAILED`: The Hook encountered an error during execution. |
| `HookStatusReason` | string | length 1..1024 | A message that provides additional details about the Hook invocation status. |
| `InvokedAt` | timestamp |  | The timestamp when the Hook was invoked. |
| `Target` | [HookTarget](shapes-1.md#hooktarget) |  | Information about the target of the Hook invocation. |
| `Annotations` | list<[Annotation](shapes-1.md#annotation)> |  | A list of objects with additional information and guidance that can help you resolve a failed Hook invocation. |

Errors: [`HookResultNotFoundException`](shapes-1.md#hookresultnotfoundexception)

### `GetStackPolicy`

- Returns the stack policy for a specified stack. If a stack doesn't have a policy, a null value is returned.
- HTTP: `POST /` with `Action=GetStackPolicy`
- CLI: `aws cloudformation get-stack-policy`
- boto3: `get_stack_policy` (client `cloudformation`)
- IAM actions: `cloudformation:GetStackPolicy`

Request (`GetStackPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes |  | The name or unique stack ID that's associated with the stack whose policy you want to get. |

Response (`GetStackPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackPolicyBody` | string | length 1..16384 | Structure that contains the stack policy body. For more information, see [Prevent updates to stack resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html) in the CloudFormation User Guide. |

### `GetTemplate`

- Returns the template body for a specified stack. You can get the template for running or deleted stacks.<br>For deleted stacks, `GetTemplate` returns the template for up to 90 days after the stack has been deleted.<br>Note:<br>If the template doesn't exist, a `ValidationError` is returned.
- HTTP: `POST /` with `Action=GetTemplate`
- CLI: `aws cloudformation get-template`
- boto3: `get_template` (client `cloudformation`)
- IAM actions: `cloudformation:GetTemplate`

Request (`GetTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no |  | The name or the unique stack ID that's associated with the stack, which aren't always interchangeable:<br>- Running stacks: You can specify either the stack's name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `ChangeSetName` | string | no | length 1..1600; pattern `^[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*$` | The name or Amazon Resource Name (ARN) of a change set for which CloudFormation returns the associated template. If you specify a name, you must also specify the `StackName`. |
| `TemplateStage` | [TemplateStage](shapes-2.md#templatestage) | no |  | For templates that include transforms, the stage of the template that CloudFormation returns. To get the user-submitted template, specify `Original`. To get the template after CloudFormation has processed all transforms, specify `Processed`.<br>If the template doesn't include transforms, `Original` and `Processed` return the same template. By default, CloudFormation specifies `Processed`. |

Response (`GetTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TemplateBody` | string | length 1.. | Structure that contains the template body.<br>CloudFormation returns the same template that was used when the stack was created. |
| `StagesAvailable` | list<[TemplateStage](shapes-2.md#templatestage)> |  | The stage of the template that you can retrieve. For stacks, the `Original` and `Processed` templates are always available. For change sets, the `Original` template is always available. After CloudFormation finishes creating the change set, the `Processed` template becomes available. |

Errors: [`ChangeSetNotFoundException`](shapes-1.md#changesetnotfoundexception)

### `GetTemplateSummary`

- Returns information about a new or existing template. The `GetTemplateSummary` action is useful for viewing parameter information, such as default parameter values and parameter types, before you create or update a stack or StackSet.<br>You can use the `GetTemplateSummary` action when you submit a template, or you can get template information for a StackSet, or a running or deleted stack.<br>For deleted stacks, `GetTemplateSummary` returns the template information for up to 90 days after the stack has been deleted. If the template doesn't exist, a `ValidationError` is returned.
- HTTP: `POST /` with `Action=GetTemplateSummary`
- CLI: `aws cloudformation get-template-summary`
- boto3: `get_template_summary` (client `cloudformation`)
- IAM actions: `cloudformation:GetTemplateSummary`

Request (`GetTemplateSummaryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateBody` | string | no | length 1.. | Structure that contains the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Conditional: You must specify only one of the following parameters: `StackName`, `StackSetName`, `TemplateBody`, or `TemplateURL`. |
| `TemplateURL` | string | no | length 1..5120 | The URL of a file that contains the template body. The URL must point to a template (max size: 1 MB) that's located in an Amazon S3 bucket or a Systems Manager document. The location for an Amazon S3 bucket must start with `https://`.<br>Conditional: You must specify only one of the following parameters: `StackName`, `StackSetName`, `TemplateBody`, or `TemplateURL`. |
| `StackName` | string | no | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name or the stack ID that's associated with the stack, which aren't always interchangeable. For running stacks, you can specify either the stack's name or its unique stack ID. For deleted stack, you must specify the unique stack ID.<br>Conditional: You must specify only one of the following parameters: `StackName`, `StackSetName`, `TemplateBody`, or `TemplateURL`. |
| `StackSetName` | string | no | pattern `^[a-zA-Z][-a-zA-Z0-9]*(?::[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12})?$` | The name or unique ID of the StackSet from which the stack was created.<br>Conditional: You must specify only one of the following parameters: `StackName`, `StackSetName`, `TemplateBody`, or `TemplateURL`. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | [Service-managed permissions] Specifies whether you are acting as an account administrator in the organization's management account or as a delegated administrator in a member account.<br>By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- If you are signed in to a delegated administrator account, specify `DELEGATED_ADMIN`.<br>Your Amazon Web Services account must be registered as a delegated administrator in the management account. For more information, see [Register a delegated administrator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-delegated-admin.html) in the CloudFormation User Guide. |
| `TemplateSummaryConfig` | [TemplateSummaryConfig](shapes-2.md#templatesummaryconfig) | no |  | Specifies options for the `GetTemplateSummary` API action. |

Response (`GetTemplateSummaryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[ParameterDeclaration](shapes-1.md#parameterdeclaration)> |  | A list of parameter declarations that describe various properties for each parameter. |
| `Description` | string | length 1..1024 | The value that's defined in the `Description` property of the template. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> |  | The capabilities found within the template. If your template contains IAM resources, you must specify the `CAPABILITY_IAM` or `CAPABILITY_NAMED_IAM` value for this parameter when you use the CreateStack or UpdateStack actions with your template; otherwise, those actions return an `InsufficientCapabilities` error.<br>For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities). |
| `CapabilitiesReason` | string |  | The list of resources that generated the values in the `Capabilities` response element. |
| `ResourceTypes` | list<string> |  | A list of all the template resource types that are defined in the template, such as `AWS::EC2::Instance`, `AWS::Dynamo::Table`, and `Custom::MyCustomInstance`. |
| `Version` | string |  | The Amazon Web Services template format version, which identifies the capabilities of the template. |
| `Metadata` | string |  | The value that's defined for the `Metadata` property of the template. |
| `DeclaredTransforms` | list<string> |  | A list of the transforms that are declared in the template. |
| `ResourceIdentifierSummaries` | list<[ResourceIdentifierSummary](shapes-1.md#resourceidentifiersummary)> |  | A list of resource identifier summaries that describe the target resources of an import operation and the properties you can provide during the import to identify the target resources. For example, `BucketName` is a possible identifier property for an `AWS::S3::Bucket` resource. |
| `Warnings` | [Warnings](shapes-2.md#warnings) |  | An object that contains any warnings returned. |

Errors: [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception)

### `ImportStacksToStackSet`

- Import existing stacks into a new StackSets. Use the stack import operation to import up to 10 stacks into a new StackSet in the same account as the source stack or in a different administrator account and Region, by specifying the stack ID of the stack you intend to import.
- HTTP: `POST /` with `Action=ImportStacksToStackSet`
- CLI: `aws cloudformation import-stacks-to-stack-set`
- boto3: `import_stacks_to_stack_set` (client `cloudformation`)
- IAM actions: `cloudformation:ImportStacksToStackSet`

Request (`ImportStacksToStackSetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | yes | pattern `^[a-zA-Z][-a-zA-Z0-9]*(?::[a-zA-Z0-9]{8}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{12})?$` | The name of the StackSet. The name must be unique in the Region where you create your StackSet. |
| `StackIds` | list<string> | no |  | The IDs of the stacks you are importing into a StackSet. You import up to 10 stacks per StackSet at a time.<br>Specify either `StackIds` or `StackIdsUrl`. |
| `StackIdsUrl` | string | no | length 1..5120; pattern `^(s3://\|http(s?)://).+$` | The Amazon S3 URL which contains list of stack ids to be inputted.<br>Specify either `StackIds` or `StackIdsUrl`. |
| `OrganizationalUnitIds` | list<string> | no |  | The list of OU ID's to which the imported stacks must be mapped as deployment targets. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | The user-specified preferences for how CloudFormation performs a StackSet operation.<br>For more information about maximum concurrent accounts and failure tolerance, see [StackSet operation options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-ops-options). |
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | A unique, user defined, identifier for the StackSet operation. |
| `CallAs` | [CallAs](shapes-1.md#callas) | no |  | By default, `SELF` is specified. Use `SELF` for StackSets with self-managed permissions.<br>- If you are signed in to the management account, specify `SELF`.<br>- For service managed StackSets, specify `DELEGATED_ADMIN`. |

Response (`ImportStacksToStackSetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique identifier for the StackSet operation. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationIdAlreadyExistsException`](shapes-1.md#operationidalreadyexistsexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`StackNotFoundException`](shapes-2.md#stacknotfoundexception), [`StackSetNotFoundException`](shapes-2.md#stacksetnotfoundexception), [`StaleRequestException`](shapes-2.md#stalerequestexception)

### `ListChangeSets`

- Returns the ID and status of each active change set for a stack. For example, CloudFormation lists change sets that are in the `CREATE_IN_PROGRESS` or `CREATE_PENDING` state.
- HTTP: `POST /` with `Action=ListChangeSets`
- CLI: `aws cloudformation list-change-sets`
- boto3: `list_change_sets` (client `cloudformation`)
- IAM actions: `cloudformation:ListChangeSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`

Request (`ListChangeSetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | yes | length 1..; pattern `^([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)$` | The name or the Amazon Resource Name (ARN) of the stack for which you want to list change sets. |
| `NextToken` | string | no | length 1..1024 | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListChangeSetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summaries` | list<[ChangeSetSummary](shapes-1.md#changesetsummary)> |  | A list of `ChangeSetSummary` structures that provides the ID and status of each change set for the specified stack. |
| `NextToken` | string | length 1..1024 | If the output exceeds 1 MB, a string that identifies the next page of change sets. If there is no additional page, this value is `null`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `DeregisterType` says "Marks an extension or extension version as DEPRECATED in the CloudFormation registry, removing it from active use. Deprecated extensions or extension versions cannot be used in CloudFormation operations." and "To deregister an entire extension, you must individually deregister all active versions of that extension. If an extension has only a single active version, deregistering that version results in the extension itself being deregistered and marked as deprecated in the registry." and "You can't deregister the default version of an extension if there are other active version of that extension. If you do deregister the default version of an extension, the extension type itself is deregistered as well and marked as deprecated." and "To view the deprecation status of an extension or extension version, use DescribeType." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudcontrol.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudformation/2010-05-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `GetGeneratedTemplate` says "If the template is in an InProgress or Pending status"; the enum `GeneratedTemplateStatus` in the same model has the values `CREATE_PENDING`, `UPDATE_PENDING`, `DELETE_PENDING`, `CREATE_IN_PROGRESS`, `UPDATE_IN_PROGRESS`, `DELETE_IN_PROGRESS`, `FAILED` and `COMPLETE`; `InProgress`, `Pending` and `Complete` are not values of it. The AWS CloudFormation API Reference (GetGeneratedTemplate, response element `Status`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_GetGeneratedTemplate.html, retrieved 2026-12-03) states "Valid Values: `CREATE_PENDING | UPDATE_PENDING | DELETE_PENDING | CREATE_IN_PROGRESS | UPDATE_IN_PROGRESS | DELETE_IN_PROGRESS | FAILED | COMPLETE`". The table keeps the model text.
- Corrected from the official docs: the model documentation of `CancelUpdateStackInput.StackName` says "the API returns a response that describes all resources in the account."; that note and its IAM policy example (`cloudformation:DescribeStacks`) belong to `DescribeStacksInput.StackName`, where the same model has them; `CancelUpdateStackInput.StackName` is required and names the stack whose update is cancelled. The AWS CloudFormation API Reference (CancelUpdateStack) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CancelUpdateStack.html, retrieved 2026-12-03) states "The name or the unique stack ID that's associated with the stack.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `CreateChangeSetInput.Capabilities` says "Only one of the Capabilities and ResourceType parameters can be specified."; the model has no member `ResourceType`; the parameter of `CreateChangeSetInput` is `ResourceTypes`. The AWS CloudFormation API Reference (CreateChangeSet, request parameter `ResourceTypes`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateChangeSet.html, retrieved 2026-12-17) states "Specifies which resource types you can work with, such as `AWS::EC2::Instance` or `Custom::MyCustomInstance`.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `CreateStackInput.Capabilities` says "Only one of the Capabilities and ResourceType parameters can be specified."; the model has no member `ResourceType`; the parameter of `CreateStackInput` is `ResourceTypes`. The AWS CloudFormation API Reference (CreateStack, request parameter `ResourceTypes`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateStack.html, retrieved 2026-12-03) states "Specifies which resource types you can work with, such as `AWS::EC2::Instance` or `Custom::MyCustomInstance`.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `CreateStackSetInput.PermissionModel` says "By default, SELF-MANAGED is specified."; the enum `PermissionModels` in the same model has the values `SELF_MANAGED` and `SERVICE_MANAGED`; there is no value `SELF-MANAGED`. The AWS CloudFormation API Reference (CreateStackSet) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateStackSet.html, retrieved 2026-12-03) states "Valid Values: `SERVICE_MANAGED | SELF_MANAGED`". The table keeps the model text.
- Corrected from the official docs: the model documentation of `DescribeGeneratedTemplateOutput.Status` says "CreatePending - the creation of the template is pending."; the enum `GeneratedTemplateStatus` (the member's type) in the same model has the values `CREATE_PENDING`, `UPDATE_PENDING`, `DELETE_PENDING`, `CREATE_IN_PROGRESS`, `UPDATE_IN_PROGRESS`, `DELETE_IN_PROGRESS`, `FAILED` and `COMPLETE`; the names in the list (`CreatePending`, `CreateInProgress`, `Complete` and so on) are not the wire values. The AWS CloudFormation API Reference (GetGeneratedTemplate, response element `Status`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_GetGeneratedTemplate.html, retrieved 2026-12-03) states "Valid Values: `CREATE_PENDING | UPDATE_PENDING | DELETE_PENDING | CREATE_IN_PROGRESS | UPDATE_IN_PROGRESS | DELETE_IN_PROGRESS | FAILED | COMPLETE`". The table keeps the model text.
- Corrected from the official docs: the model documentation of `GetGeneratedTemplateOutput.Status` says "CreatePending - the creation of the template is pending."; the enum `GeneratedTemplateStatus` (the member's type) in the same model has the values `CREATE_PENDING`, `UPDATE_PENDING`, `DELETE_PENDING`, `CREATE_IN_PROGRESS`, `UPDATE_IN_PROGRESS`, `DELETE_IN_PROGRESS`, `FAILED` and `COMPLETE`; the names in the list (`CreatePending`, `CreateInProgress`, `Complete` and so on) are not the wire values. The AWS CloudFormation API Reference (GetGeneratedTemplate, response element `Status`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_GetGeneratedTemplate.html, retrieved 2026-12-03) states "Valid Values: `CREATE_PENDING | UPDATE_PENDING | DELETE_PENDING | CREATE_IN_PROGRESS | UPDATE_IN_PROGRESS | DELETE_IN_PROGRESS | FAILED | COMPLETE`". The table keeps the model text.
- Corrected from the official docs: the model documentation of `GetGeneratedTemplateOutput.TemplateBody` says "in the language specified by the Language parameter."; the input `GetGeneratedTemplateInput` in the same model has the members `Format` and `GeneratedTemplateName`; the language is set by `Format` (there is no `Language` parameter). The AWS CloudFormation API Reference (GetGeneratedTemplate, request parameter `Format`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_GetGeneratedTemplate.html, retrieved 2026-12-03) states "The language to use to retrieve for the generated template. Supported values are:". The table keeps the model text.
- Corrected from the official docs: the model documentation of `GetTemplateSummaryOutput.ResourceTypes` says `AWS::Dynamo::Table`; the DynamoDB table resource type is `AWS::DynamoDB::Table`; there is no resource type `AWS::Dynamo::Table`. The AWS CloudFormation Template Reference (AWS::DynamoDB::Table) (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-dynamodb-table.html, retrieved 2026-12-03) states "The `AWS::DynamoDB::Table` resource creates a DynamoDB table.". The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
