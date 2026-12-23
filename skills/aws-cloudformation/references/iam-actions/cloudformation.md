---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudcontrol.html
---

# AWS Cloud Control API / AWS CloudFormation IAM actions, resources and condition keys (`cloudformation`)

## Signature / Usage

Use `cloudformation:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudformation` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html (lines 153-164 of its Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cloudformation:CreateChangeSet"
            ],
            "Resource": "arn:aws:cloudformation:us-east-1:aws:transform/Serverless-2016-10-31"
        }
    ]
}
```

## Options / Props

### Actions

#### AWS Cloud Control API (`list_cloudcontrol`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudcontrol.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudformation:CancelResourceRequest` | Grants permission to cancel resource requests in your account | Write | not listed | not listed |
| `cloudformation:CreateResource` | Grants permission to create resources in your account | Write | not listed | not listed |
| `cloudformation:DeleteResource` | Grants permission to delete resources in your account | Write | not listed | not listed |
| `cloudformation:GetResource` | Grants permission to get resources in your account | Read | not listed | not listed |
| `cloudformation:GetResourceRequestStatus` | Grants permission to get resource requests in your account | Read | not listed | not listed |
| `cloudformation:ListResourceRequests` | Grants permission to list resource requests in your account | Read | not listed | not listed |
| `cloudformation:ListResources` | Grants permission to list resources in your account | Read | not listed | not listed |
| `cloudformation:UpdateResource` | Grants permission to update resources in your account | Write | not listed | not listed |

#### AWS CloudFormation (`list_cloudformation`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudformation:ActivateOrganizationsAccess` | Grants permission to activate trusted access between StackSets and Organizations. With trusted access between StackSets and Organizations activated, the management account has permissions to create and manage StackSets for your organization | Write | not listed | not listed |
| `cloudformation:ActivateType` | Grants permission to activate a public third-party extension, making it available for use in stack templates | Write | not listed | not listed |
| `cloudformation:BatchDescribeTypeConfigurations` | Grants permission to return configuration data for the specified CloudFormation extensions | Read | not listed | not listed |
| `cloudformation:CancelUpdateStack` | Grants permission to cancel an update on the specified stack | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ContinueUpdateRollback` | Grants permission to continue rolling back a stack that is in the UPDATE\_ROLLBACK\_FAILED state to the UPDATE\_ROLLBACK\_COMPLETE state | Write | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:RoleArn` |
| `cloudformation:CreateChangeSet` | Grants permission to create a list of changes for a stack | Write | stack\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudformation:ChangeSetName`, `cloudformation:DisableValidation`, `cloudformation:ImportResourceTypes`, `cloudformation:ResourceTypes`, `cloudformation:RoleArn`, `cloudformation:StackPolicyUrl`, `cloudformation:TemplateUrl` |
| `cloudformation:CreateGeneratedTemplate` | Grants permission to create a template from existing resources that are not already managed with CloudFormation | Write | not listed | not listed |
| `cloudformation:CreateStack` | Grants permission to create a stack as specified in the template | Write | stack\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudformation:DisableValidation`, `cloudformation:ResourceTypes`, `cloudformation:RoleArn`, `cloudformation:StackPolicyUrl`, `cloudformation:TemplateUrl` |
| `cloudformation:CreateStackInstances` | Grants permission to create stack instances for the specified accounts, within the specified regions. The stackset-target resource type applies only to service-managed StackSets | Write | stackset\*, stackset-target, type | `aws:ResourceTag/${TagKey}`, `cloudformation:TargetRegion` |
| `cloudformation:CreateStackRefactor` | Grants permission to create a stack refactor | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:CreateStackSet` | Grants permission to create a stackset as specified in the template | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloudformation:RoleArn`, `cloudformation:TemplateUrl` |
| `cloudformation:DeactivateOrganizationsAccess` | Grants permission to deactivate trusted access between StackSets and Organizations. If trusted access is deactivated, the management account does not have permissions to create and manage service-managed StackSets for your organization | Write | not listed | not listed |
| `cloudformation:DeactivateType` | Grants permission to deactivate a public extension that was previously activated in this account and region | Write | not listed | not listed |
| `cloudformation:DeleteChangeSet` | Grants permission to delete the specified change set. Deleting change sets ensures that no one executes the wrong change set | Write | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:ChangeSetName` |
| `cloudformation:DeleteGeneratedTemplate` | Grants permission to delete a generated template | Write | not listed | not listed |
| `cloudformation:DeleteStack` | Grants permission to delete a specified stack | Write | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:RoleArn` |
| `cloudformation:DeleteStackInstances` | Grants permission to delete stack instances for the specified accounts, in the specified regions. The stackset-target resource type applies only to service-managed StackSets | Write | stackset\*, stackset-target, type | `aws:ResourceTag/${TagKey}`, `cloudformation:TargetRegion` |
| `cloudformation:DeleteStackSet` | Grants permission to delete a specified stackset | Write | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DeleteTypePolicy` | Grants permission to delete the policy that shares a private CloudFormation resource type with accounts in the caller's organization | Permissions management, Write | type\* | not listed |
| `cloudformation:DeregisterType` | Grants permission to deregister an existing CloudFormation type or type version | Write | not listed | not listed |
| `cloudformation:DescribeAccountLimits` | Grants permission to retrieve your account's AWS CloudFormation limits | Read | not listed | not listed |
| `cloudformation:DescribeChangeSet` | Grants permission to return the description for the specified change set | Read | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:ChangeSetName` |
| `cloudformation:DescribeChangeSetHooks` | Grants permission to return the Hook invocation information for the specified change set | Read | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:ChangeSetName` |
| `cloudformation:DescribeEvents` | Grants permission to return all related events for a specified operation | Read | changeset, stack | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeGeneratedTemplate` | Grants permission to describe a generated template. The output includes details about the progress of the creation of a generated template | Read | not listed | not listed |
| `cloudformation:DescribeOrganizationsAccess` | Grants permission to return information about the account's OrganizationAccess status | Read | not listed | not listed |
| `cloudformation:DescribePublisher` | Grants permission to return information about a CloudFormation extension publisher | Read | not listed | not listed |
| `cloudformation:DescribeResourceScan` | Grants permission to describe details of a resource scan | Read | not listed | not listed |
| `cloudformation:DescribeStackDriftDetectionStatus` | Grants permission to return information about a stack drift detection operation | Read | not listed | not listed |
| `cloudformation:DescribeStackEvents` | Grants permission to return all stack related events for a specified stack | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackInstance` | Grants permission to return the stack instance that's associated with the specified stack set, AWS account, and region | Read | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackRefactor` | Grants permission to return the description for the specified stack refactor | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackResource` | Grants permission to return a description of the specified resource in the specified stack | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackResourceDrifts` | Grants permission to return drift information for the resources that have been checked for drift in the specified stack | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackResources` | Grants permission to return AWS resource descriptions for running and deleted stacks | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackSet` | Grants permission to return the description of the specified stack set | Read | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStackSetOperation` | Grants permission to return the description of the specified stack set operation | Read | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeStacks` | Grants permission to return the description for the specified stack, and to all stacks when used in combination with the ListStacks action | List | stack | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DescribeType` | Grants permission to return information about the CloudFormation type requested | Read | not listed | not listed |
| `cloudformation:DescribeTypeRegistration` | Grants permission to return information about the registration process for a CloudFormation type | Read | not listed | not listed |
| `cloudformation:DetectStackDrift` | Grants permission to detects whether a stack's actual configuration differs, or has drifted, from it's expected configuration, as defined in the stack template and any values specified as template parameters | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DetectStackResourceDrift` | Grants permission to return information about whether a resource's actual configuration differs, or has drifted, from it's expected configuration, as defined in the stack template and any values specified as template parameters | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:DetectStackSetDrift` | Grants permission to enable users to detect drift on a stack set and the stack instances that belong to that stack set | Read | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:EstimateTemplateCost` | Grants permission to return the estimated monthly cost of a template | Read | not listed | `cloudformation:TemplateUrl` |
| `cloudformation:ExecuteChangeSet` | Grants permission to update a stack using the input information that was provided when the specified change set was created | Write | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:ChangeSetName` |
| `cloudformation:ExecuteStackRefactor` | Grants permission to execute a stack refactor using the input information that was provided when the specified stack refactor was created | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:GetGeneratedTemplate` | Grants permission to retrieve a generated template | Read | not listed | not listed |
| `cloudformation:GetHookResult` | Grants permission to return detailed information about a specific hook invocation result | Read | not listed | `cloudformation:TypeArn` |
| `cloudformation:GetStackPolicy` | Grants permission to return the stack policy for a specified stack | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:GetTemplate` | Grants permission to return the template body for a specified stack | Read | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:GetTemplateSummary` | Grants permission to return information about a new or existing template | Read | stack, stackset | `aws:ResourceTag/${TagKey}`, `cloudformation:TemplateUrl` |
| `cloudformation:GetTypePolicy` | Grants permission to return the policy that shares a private CloudFormation resource type with accounts in the caller's organization | Read | type\* | not listed |
| `cloudformation:ImportStacksToStackSet` | Grants permission to enable users to import existing stacks to a new or existing stackset | Write | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListAllHookResults` | Grants permission to return Hook invocations result information for a specified Hook, a combination of Hook and status, or all Hooks | List | not listed | `cloudformation:TypeArn` |
| `cloudformation:ListChangeSets` | Grants permission to return the ID and status of each active change set for a stack. For example, AWS CloudFormation lists change sets that are in the CREATE\_IN\_PROGRESS or CREATE\_PENDING state | List | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListExports` | Grants permission to list all exported output values in the account and region in which you call this action | List | not listed | not listed |
| `cloudformation:ListGeneratedTemplates` | Grants permission to list your generated templates in this Region | List | not listed | not listed |
| `cloudformation:ListHookResults` | Grants permission to return Hook invocations result information for the specified target | List | stack | `aws:ResourceTag/${TagKey}`, `cloudformation:ChangeSetName` |
| `cloudformation:ListImports` | Grants permission to list all stacks that are importing an exported output value | List | not listed | not listed |
| `cloudformation:ListResourceScanRelatedResources` | Grants permission to list the related resources for a list of resources from a resource scan. The response indicates whether each returned resource is already managed by CloudFormation | List | not listed | not listed |
| `cloudformation:ListResourceScanResources` | Grants permission to list the resources from a resource scan. The results can be filtered by resource identifier, resource type prefix, tag key, and tag value | List | not listed | not listed |
| `cloudformation:ListResourceScans` | Grants permission to list the resource scans from newest to oldest. By default it will return up to 10 resource scans | List | not listed | not listed |
| `cloudformation:ListStackInstanceResourceDrifts` | Grants permission to return drift information for the resources that have been checked for drift in the specified stack instance | List | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackInstances` | Grants permission to return summary information about stack instances that are associated with the specified stack set | List | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackRefactorActions` | Grants permission to return the list of actions of the specified stack refactor | List | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackRefactors` | Grants permission to return the ID and status of each active stack refactor | List | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackResources` | Grants permission to return descriptions of all resources of the specified stack | List | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackSetAutoDeploymentTargets` | Grants permission to return summary information about StackSet Auto Deployment Targets | List | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackSetOperationResults` | Grants permission to return summary information about the results of a stack set operation | List | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackSetOperations` | Grants permission to return summary information about operations performed on a stack set | List | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ListStackSets` | Grants permission to return summary information about stack sets that are associated with the user | List | not listed | not listed |
| `cloudformation:ListStacks` | Grants permission to return the summary information for stacks whose status matches the specified StackStatusFilter. In combination with the DescribeStacks action, grants permission to list descriptions for stacks | List | not listed | not listed |
| `cloudformation:ListTypeRegistrations` | Grants permission to list CloudFormation type registration attempts | List | not listed | not listed |
| `cloudformation:ListTypeVersions` | Grants permission to list versions of a particular CloudFormation type | List | not listed | not listed |
| `cloudformation:ListTypes` | Grants permission to list available CloudFormation types | List | not listed | not listed |
| `cloudformation:PublishType` | Grants permission to publish the specified extension to the CloudFormation registry as a public extension in this region | Write | not listed | not listed |
| `cloudformation:PutTypePolicy` | Grants permission to create or update the policy that shares a private CloudFormation resource type with accounts in the caller's organization | Permissions management, Write | type\* | not listed |
| `cloudformation:RecordHandlerProgress` | Grants permission to record the handler progress | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:RegisterPublisher` | Grants permission to register account as a publisher of public extensions in the CloudFormation registry | Write | not listed | not listed |
| `cloudformation:RegisterType` | Grants permission to register a new CloudFormation type | Write | not listed | not listed |
| `cloudformation:RemoveAlias` | Grants permission to remove an alias from the stack it is associated with | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:RollbackStack` | Grants permission to rollback the stack to the last stable state | Write | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:RoleArn` |
| `cloudformation:SetAlias` | Grants permission to set an alias for the specified stack | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:SetStackPolicy` | Grants permission to set a stack policy for a specified stack | Permissions management, Write | stack\* | `aws:ResourceTag/${TagKey}`, `cloudformation:StackPolicyUrl` |
| `cloudformation:SetTypeConfiguration` | Grants permission to set the configuration data for a registered CloudFormation extension, in the given account and region | Write | not listed | not listed |
| `cloudformation:SetTypeDefaultVersion` | Grants permission to set which version of a CloudFormation type applies to CloudFormation operations | Write | not listed | not listed |
| `cloudformation:SignalResource` | Grants permission to send a signal to the specified resource with a success or failure status | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:StartResourceScan` | Grants permission to start a scan of the resources in this account in this Region | Write | not listed | not listed |
| `cloudformation:StopStackSetOperation` | Grants permission to stop an in-progress operation on a stack set and its associated stack instances | Write | stackset\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:TagResource` | Grants permission to tag cloudformation resources | Tagging, Write | changeset, stack, stackset | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudformation:CreateAction` |
| `cloudformation:TestType` | Grants permission to test a registered extension to make sure it meets all necessary requirements for being published in the CloudFormation registry | Write | not listed | not listed |
| `cloudformation:UntagResource` | Grants permission to untag cloudformation resources | Tagging, Write | changeset, stack, stackset | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudformation:CreateAction` |
| `cloudformation:UpdateGeneratedTemplate` | Grants permission to update a generated template. This can be used to change the name, add and remove resources, refresh resources, and change the DeletionPolicy and UpdateReplacePolicy settings | Write | not listed | not listed |
| `cloudformation:UpdateStack` | Grants permission to update a stack as specified in the template | Write | stack\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudformation:DisableValidation`, `cloudformation:ResourceTypes`, `cloudformation:RoleArn`, `cloudformation:StackPolicyUrl`, `cloudformation:TemplateUrl` |
| `cloudformation:UpdateStackInstances` | Grants permission to update the parameter values for stack instances for the specified accounts, within the specified regions. The stackset-target resource type applies only to service-managed StackSets | Write | stackset\*, stackset-target, type | `aws:ResourceTag/${TagKey}`, `cloudformation:TargetRegion` |
| `cloudformation:UpdateStackSet` | Grants permission to update a stackset as specified in the template. The stackset-target resource type applies only to service-managed StackSets | Write | stackset\*, stackset-target, type | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudformation:RoleArn`, `cloudformation:TargetRegion`, `cloudformation:TemplateUrl` |
| `cloudformation:UpdateTerminationProtection` | Grants permission to update termination protection for the specified stack | Write | stack\* | `aws:ResourceTag/${TagKey}` |
| `cloudformation:ValidateTemplate` | Grants permission to validate a specified template | Read | not listed | `cloudformation:TemplateUrl` |
| `cloudformation:CreateUploadBucket` | Grants permission to upload templates to Amazon S3 buckets. Used only by the AWS CloudFormation console and is not documented in the API reference | Write | not listed | not listed |

### Resource types

#### AWS CloudFormation (`list_cloudformation`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `changeset` | `arn:${Partition}:cloudformation:${Region}:${Account}:changeSet/${ChangeSetName}/${Id}` | `aws:ResourceTag/${TagKey}` |
| `generatedtemplate` | `arn:${Partition}:cloudformation:${Region}:${Account}:generatedTemplate/${Id}` | not listed |
| `resourcescan` | `arn:${Partition}:cloudformation:${Region}:${Account}:resourceScan/${Id}` | not listed |
| `stack` | `arn:${Partition}:cloudformation:${Region}:${Account}:stack/${StackName}/${Id}` | `aws:ResourceTag/${TagKey}` |
| `stackset` | `arn:${Partition}:cloudformation:${Region}:${Account}:stackset/${StackSetName}:${Id}` | `aws:ResourceTag/${TagKey}` |
| `stackset-target` | `arn:${Partition}:cloudformation:${Region}:${Account}:stackset-target/${StackSetTarget}` | not listed |
| `type` | `arn:${Partition}:cloudformation:${Region}:${Account}:type/resource/${Type}` | not listed |
| `typeHook` | `arn:${Partition}:cloudformation:${Region}:${Account}:type/hook/${Type}` | not listed |

### Condition keys

#### AWS CloudFormation (`list_cloudformation`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `cloudformation:ChangeSetName` | Filters access by an AWS CloudFormation change set name. Use to control which change sets IAM users can execute or delete | String |
| `cloudformation:CreateAction` | Filters access by the name of a resource-mutating API action. Use to control which APIs IAM users can use to add or remove tags on a stack or stack set | String |
| `cloudformation:DisableValidation` | Filters access by whether pre-deployment validation is disabled in the request. Use to control which IAM users can skip pre-deployment validation when they create or update stacks or create change sets | Bool |
| `cloudformation:ImportResourceTypes` | Filters access by the template resource types, such as AWS::EC2::Instance. Use to control which resource types IAM users can work with when they want to import a resource into a stack | String |
| `cloudformation:ResourceTypes` | Filters access by the template resource types, such as AWS::EC2::Instance. Use to control which resource types IAM users can work with when they create or update a stack | ArrayOfString |
| `cloudformation:RoleArn` | Filters access by the ARN of an IAM service role. Use to control which service role IAM users can use to work with stacks or change sets | ARN |
| `cloudformation:StackPolicyUrl` | Filters access by an Amazon S3 stack policy URL. Use to control which stack policies IAM users can associate with a stack during a create or update stack action | String |
| `cloudformation:TargetRegion` | Filters access by stack set target region. Use to control which regions IAM users can use when they create or update stack sets | ArrayOfString |
| `cloudformation:TemplateUrl` | Filters access by an Amazon S3 template URL. Use to control which templates IAM users can use when they create or update stacks | String |
| `cloudformation:TypeArn` | Filters access by the ARN of a CloudFormation extension | ARN |

### API operations and the actions they authorize

#### AWS Cloud Control API (`list_cloudcontrol`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudcontrol.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelResourceRequest` | not listed | `cloudformation:CancelResourceRequest` |
| `CreateResource` | not listed | `cloudformation:CreateResource`, `iam:PassRole` |
| `DeleteResource` | not listed | `cloudformation:DeleteResource`, `iam:PassRole` |
| `GetResource` | not listed | `cloudformation:GetResource`, `iam:PassRole` |
| `GetResourceRequestStatus` | not listed | `cloudformation:GetResourceRequestStatus` |
| `ListResourceRequests` | not listed | `cloudformation:ListResourceRequests` |
| `ListResources` | not listed | `cloudformation:ListResources`, `iam:PassRole` |
| `UpdateResource` | not listed | `cloudformation:UpdateResource`, `iam:PassRole` |

#### AWS CloudFormation (`list_cloudformation`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `ActivateOrganizationsAccess` | not listed | `cloudformation:ActivateOrganizationsAccess`, `iam:CreateServiceLinkedRole`, `iam:GetRole` |
| `ActivateType` | not listed | `cloudformation:ActivateType`, `iam:PassRole` |
| `BatchDescribeTypeConfigurations` | not listed | `cloudformation:BatchDescribeTypeConfigurations` |
| `CancelUpdateStack` | not listed | `cloudformation:CancelUpdateStack` |
| `ContinueUpdateRollback` | not listed | `cloudformation:ContinueUpdateRollback`, `iam:PassRole` |
| `CreateChangeSet` | not listed | `cloudformation:CreateChangeSet`, `cloudformation:TagResource`, `cloudformation:UntagResource`, `iam:PassRole` |
| `CreateGeneratedTemplate` | not listed | `cloudformation:CreateGeneratedTemplate` |
| `CreateStack` | not listed | `cloudformation:CreateStack`, `cloudformation:TagResource`, `iam:PassRole` |
| `CreateStackInstances` | not listed | `cloudformation:CreateStackInstances` |
| `CreateStackRefactor` | not listed | `cloudformation:CreateStackRefactor` |
| `CreateStackSet` | not listed | `cloudformation:CreateStackSet`, `cloudformation:TagResource`, `iam:PassRole` |
| `DeactivateOrganizationsAccess` | not listed | `cloudformation:DeactivateOrganizationsAccess` |
| `DeactivateType` | not listed | `cloudformation:DeactivateType` |
| `DeleteChangeSet` | not listed | `cloudformation:DeleteChangeSet` |
| `DeleteGeneratedTemplate` | not listed | `cloudformation:DeleteGeneratedTemplate` |
| `DeleteStack` | not listed | `cloudformation:DeleteStack`, `iam:PassRole` |
| `DeleteStackInstances` | not listed | `cloudformation:DeleteStackInstances` |
| `DeleteStackSet` | not listed | `cloudformation:DeleteStackSet` |
| `DeleteTypePolicy` | not listed | `cloudformation:DeleteTypePolicy` |
| `DeregisterType` | not listed | `cloudformation:DeregisterType` |
| `DescribeAccountLimits` | not listed | `cloudformation:DescribeAccountLimits` |
| `DescribeChangeSet` | not listed | `cloudformation:DescribeChangeSet` |
| `DescribeChangeSetHooks` | not listed | `cloudformation:DescribeChangeSetHooks` |
| `DescribeEvents` | not listed | `cloudformation:DescribeEvents` |
| `DescribeGeneratedTemplate` | not listed | `cloudformation:DescribeGeneratedTemplate` |
| `DescribeOrganizationsAccess` | not listed | `cloudformation:DescribeOrganizationsAccess` |
| `DescribePublisher` | not listed | `cloudformation:DescribePublisher` |
| `DescribeResourceScan` | not listed | `cloudformation:DescribeResourceScan` |
| `DescribeStackDriftDetectionStatus` | not listed | `cloudformation:DescribeStackDriftDetectionStatus` |
| `DescribeStackEvents` | not listed | `cloudformation:DescribeStackEvents` |
| `DescribeStackInstance` | not listed | `cloudformation:DescribeStackInstance` |
| `DescribeStackRefactor` | not listed | `cloudformation:DescribeStackRefactor` |
| `DescribeStackResource` | not listed | `cloudformation:DescribeStackResource` |
| `DescribeStackResourceDrifts` | not listed | `cloudformation:DescribeStackResourceDrifts` |
| `DescribeStackResources` | not listed | `cloudformation:DescribeStackResources` |
| `DescribeStackSet` | not listed | `cloudformation:DescribeStackSet` |
| `DescribeStackSetOperation` | not listed | `cloudformation:DescribeStackSetOperation` |
| `DescribeStacks` | not listed | `cloudformation:DescribeStacks`, `cloudformation:ListStacks` |
| `DescribeType` | not listed | `cloudformation:DescribeType` |
| `DescribeTypeRegistration` | not listed | `cloudformation:DescribeTypeRegistration` |
| `DetectStackDrift` | not listed | `cloudformation:DetectStackDrift`, `cloudformation:DetectStackResourceDrift` |
| `DetectStackResourceDrift` | not listed | `cloudformation:DetectStackResourceDrift` |
| `DetectStackSetDrift` | not listed | `cloudformation:DetectStackSetDrift` |
| `EstimateTemplateCost` | not listed | `cloudformation:EstimateTemplateCost` |
| `ExecuteChangeSet` | not listed | `cloudformation:ExecuteChangeSet`, `cloudformation:TagResource`, `cloudformation:UntagResource` |
| `ExecuteStackRefactor` | not listed | `cloudformation:ExecuteStackRefactor` |
| `GetGeneratedTemplate` | not listed | `cloudformation:GetGeneratedTemplate` |
| `GetHookResult` | not listed | `cloudformation:GetHookResult` |
| `GetStackPolicy` | not listed | `cloudformation:GetStackPolicy` |
| `GetTemplate` | not listed | `cloudformation:GetTemplate` |
| `GetTemplateSummary` | not listed | `cloudformation:GetTemplateSummary` |
| `GetTypePolicy` | not listed | `cloudformation:GetTypePolicy` |
| `ImportStacksToStackSet` | not listed | `cloudformation:ImportStacksToStackSet` |
| `ListChangeSets` | not listed | `cloudformation:ListChangeSets` |
| `ListExports` | not listed | `cloudformation:ListExports` |
| `ListGeneratedTemplates` | not listed | `cloudformation:ListGeneratedTemplates` |
| `ListHookResults` | not listed | `cloudformation:ListAllHookResults`, `cloudformation:ListHookResults` |
| `ListImports` | not listed | `cloudformation:ListImports` |
| `ListResourceScanRelatedResources` | not listed | `cloudformation:ListResourceScanRelatedResources` |
| `ListResourceScanResources` | not listed | `cloudformation:ListResourceScanResources` |
| `ListResourceScans` | not listed | `cloudformation:ListResourceScans` |
| `ListStackInstanceResourceDrifts` | not listed | `cloudformation:ListStackInstanceResourceDrifts` |
| `ListStackInstances` | not listed | `cloudformation:ListStackInstances` |
| `ListStackRefactorActions` | not listed | `cloudformation:ListStackRefactorActions` |
| `ListStackRefactors` | not listed | `cloudformation:ListStackRefactors` |
| `ListStackResources` | not listed | `cloudformation:ListStackResources` |
| `ListStackSetAutoDeploymentTargets` | not listed | `cloudformation:ListStackSetAutoDeploymentTargets` |
| `ListStackSetOperationResults` | not listed | `cloudformation:ListStackSetOperationResults` |
| `ListStackSetOperations` | not listed | `cloudformation:ListStackSetOperations` |
| `ListStackSets` | not listed | `cloudformation:ListStackSets` |
| `ListStacks` | not listed | `cloudformation:ListStacks` |
| `ListTypeRegistrations` | not listed | `cloudformation:ListTypeRegistrations` |
| `ListTypeVersions` | not listed | `cloudformation:ListTypeVersions` |
| `ListTypes` | not listed | `cloudformation:ListTypes` |
| `PublishType` | not listed | `cloudformation:PublishType` |
| `PutTypePolicy` | not listed | `cloudformation:PutTypePolicy` |
| `RecordHandlerProgress` | not listed | `cloudformation:RecordHandlerProgress` |
| `RegisterPublisher` | not listed | `cloudformation:RegisterPublisher` |
| `RegisterType` | not listed | `cloudformation:RegisterType`, `iam:PassRole` |
| `RemoveAlias` | not listed | `cloudformation:RemoveAlias` |
| `RollbackStack` | not listed | `cloudformation:RollbackStack`, `iam:PassRole` |
| `SetAlias` | not listed | `cloudformation:SetAlias` |
| `SetStackPolicy` | not listed | `cloudformation:SetStackPolicy` |
| `SetTypeConfiguration` | not listed | `cloudformation:SetTypeConfiguration` |
| `SetTypeDefaultVersion` | not listed | `cloudformation:SetTypeDefaultVersion` |
| `SignalResource` | not listed | `cloudformation:SignalResource` |
| `StartResourceScan` | not listed | `cloudformation:StartResourceScan` |
| `StopStackSetOperation` | not listed | `cloudformation:StopStackSetOperation` |
| `TestType` | not listed | `cloudformation:TestType` |
| `UpdateGeneratedTemplate` | not listed | `cloudformation:UpdateGeneratedTemplate` |
| `UpdateStack` | not listed | `cloudformation:SetStackPolicy`, `cloudformation:TagResource`, `cloudformation:UntagResource`, `cloudformation:UpdateStack`, `iam:PassRole` |
| `UpdateStackInstances` | not listed | `cloudformation:UpdateStackInstances` |
| `UpdateStackSet` | not listed | `cloudformation:TagResource`, `cloudformation:UntagResource`, `cloudformation:UpdateStackSet`, `iam:PassRole` |
| `UpdateTerminationProtection` | not listed | `cloudformation:UpdateTerminationProtection` |
| `ValidateTemplate` | not listed | `cloudformation:ValidateTemplate` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudcontrol.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 153-164 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- The documentation lists this prefix in 2 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
