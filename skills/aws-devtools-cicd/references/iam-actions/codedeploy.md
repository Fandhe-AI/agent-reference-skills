---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy.html
---

# AWS CodeDeploy IAM actions, resources and condition keys (`codedeploy`)

## Signature / Usage

Use `codedeploy:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codedeploy` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html (lines 228-247 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Stmt1487980617000",
            "Effect": "Allow",
            "Action": [
                "codebuild:*",
                "codecommit:*",
                "codedeploy:*"
            ],
            "Resource": [
                "arn:aws:codebuild:us-east-2:123456789012:project/my-demo-project",
                "arn:aws:codecommit:us-east-2:123456789012:MyDemoRepo",
                "arn:aws:codedeploy:us-east-2:123456789012:application:WordPress_App",
                "arn:aws:codedeploy:us-east-2:123456789012:instance/AssetTag*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codedeploy:AddTagsToOnPremisesInstances` | Grants permission to add tags to one or more on-premises instances | Tagging, Write | instance\* | not listed |
| `codedeploy:BatchGetApplicationRevisions` | Grants permission to get information about one or more application revisions | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:BatchGetApplications` | Grants permission to get information about multiple applications associated with the IAM user | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:BatchGetDeploymentGroups` | Grants permission to get information about one or more deployment groups | Read | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:BatchGetDeploymentInstances` | Grants permission to get information about one or more instance that are part of a deployment group | Read | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:BatchGetDeploymentTargets` | Grants permission to return an array of one or more targets associated with a deployment. This method works with all compute types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets that can be returned is 25 | Read | not listed | not listed |
| `codedeploy:BatchGetDeployments` | Grants permission to get information about multiple deployments associated with the IAM user | Read | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:BatchGetOnPremisesInstances` | Grants permission to get information about one or more on-premises instances | Read | instance\* | not listed |
| `codedeploy:ContinueDeployment` | Grants permission to start the process of rerouting traffic from instances in the original environment to instances in thereplacement environment without waiting for a specified wait time to elapse | Write | not listed | not listed |
| `codedeploy:CreateApplication` | Grants permission to create an application associated with the IAM user | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codedeploy:CreateDeployment` | Grants permission to create a deployment for an application associated with the IAM user | Write | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:CreateDeploymentConfig` | Grants permission to create a custom deployment configuration associated with the IAM user | Write | deploymentconfig\* | not listed |
| `codedeploy:CreateDeploymentGroup` | Grants permission to create a deployment group for an application associated with the IAM user | Write | deploymentgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codedeploy:DeleteApplication` | Grants permission to delete an application associated with the IAM user | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:DeleteDeploymentConfig` | Grants permission to delete a custom deployment configuration associated with the IAM user | Write | deploymentconfig\* | not listed |
| `codedeploy:DeleteDeploymentGroup` | Grants permission to delete a deployment group for an application associated with the IAM user | Write | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:DeleteGitHubAccountToken` | Grants permission to delete a GitHub account connection | Write | not listed | not listed |
| `codedeploy:DeleteResourcesByExternalId` | Grants permission to delete resources associated with the given external Id | Write | not listed | not listed |
| `codedeploy:DeregisterOnPremisesInstance` | Grants permission to deregister an on-premises instance | Write | instance\* | not listed |
| `codedeploy:GetApplication` | Grants permission to get information about a single application associated with the IAM user | List | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:GetApplicationRevision` | Grants permission to get information about a single application revision for an application associated with the IAM user | List | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:GetDeployment` | Grants permission to get information about a single deployment to a deployment group for an application associated with the IAM user | List | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:GetDeploymentConfig` | Grants permission to get information about a single deployment configuration associated with the IAM user | List | deploymentconfig\* | not listed |
| `codedeploy:GetDeploymentGroup` | Grants permission to get information about a single deployment group for an application associated with the IAM user | List | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:GetDeploymentInstance` | Grants permission to get information about a single instance in a deployment associated with the IAM user | List | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:GetDeploymentTarget` | Grants permission to return information about a deployment target | Read | not listed | not listed |
| `codedeploy:GetOnPremisesInstance` | Grants permission to get information about a single on-premises instance | List | instance\* | not listed |
| `codedeploy:ListApplicationRevisions` | Grants permission to get information about all application revisions for an application associated with the IAM user | List | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:ListApplications` | Grants permission to get information about all applications associated with the IAM user | List | not listed | not listed |
| `codedeploy:ListDeploymentConfigs` | Grants permission to get information about all deployment configurations associated with the IAM user | List | not listed | not listed |
| `codedeploy:ListDeploymentGroups` | Grants permission to get information about all deployment groups for an application associated with the IAM user | List | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:ListDeploymentInstances` | Grants permission to get information about all instances in a deployment associated with the IAM user | List | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:ListDeploymentTargets` | Grants permission to return an array of target IDs that are associated a deployment | List | not listed | not listed |
| `codedeploy:ListDeployments` | Grants permission to get information about all deployments to a deployment group associated with the IAM user, or to get all deployments associated with the IAM user | List | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:ListGitHubAccountTokenNames` | Grants permission to list the names of stored connections to GitHub accounts | List | not listed | not listed |
| `codedeploy:ListOnPremisesInstances` | Grants permission to get a list of one or more on-premises instance names | List | not listed | not listed |
| `codedeploy:ListTagsForResource` | Grants permission to return a list of tags for the resource identified by a specified ARN. Tags are used to organize and categorize your CodeDeploy resources | List | application, deploymentgroup | `aws:ResourceTag/${TagKey}` |
| `codedeploy:PutLifecycleEventHookExecutionStatus` | Grants permission to notify a lifecycle event hook execution status for associated deployment with the IAM user | Write | not listed | not listed |
| `codedeploy:RegisterApplicationRevision` | Grants permission to register information about an application revision for an application associated with the IAM user | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:RegisterOnPremisesInstance` | Grants permission to register an on-premises instance | Write | instance\* | not listed |
| `codedeploy:RemoveTagsFromOnPremisesInstances` | Grants permission to remove tags from one or more on-premises instances | Tagging, Write | instance\* | not listed |
| `codedeploy:SkipWaitTimeForInstanceTermination` | Grants permission to override any specified wait time and starts terminating instances immediately after the traffic routing is complete. This action applies to blue-green deployments only | Write | not listed | not listed |
| `codedeploy:StopDeployment` | Grants permission to stop a deployment | Write | not listed | not listed |
| `codedeploy:TagResource` | Grants permission to associate the list of tags in the input Tags parameter with the resource identified by the ResourceArn input parameter | Tagging, Write | application, deploymentgroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codedeploy:UntagResource` | Grants permission to disassociate a resource from a list of tags. The resource is identified by the ResourceArn input parameter. The tags are identfied by the list of keys in the TagKeys input parameter | Tagging, Write | application, deploymentgroup | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codedeploy:UpdateApplication` | Grants permission to update an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:UpdateDeploymentGroup` | Grants permission to change information about a single deployment group for an application associated with the IAM user | Write | deploymentgroup\* | `aws:ResourceTag/${TagKey}` |
| `codedeploy:CreateCloudFormationDeployment` | Grants permission to create CloudFormation deployment to cooperate ochestration for a CloudFormation stack update | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:codedeploy:${Region}:${Account}:application:${ApplicationName}` | `aws:ResourceTag/${TagKey}` |
| `deploymentconfig` | `arn:${Partition}:codedeploy:${Region}:${Account}:deploymentconfig:${DeploymentConfigurationName}` | not listed |
| `deploymentgroup` | `arn:${Partition}:codedeploy:${Region}:${Account}:deploymentgroup:${ApplicationName}/${DeploymentGroupName}` | `aws:ResourceTag/${TagKey}` |
| `instance` | `arn:${Partition}:codedeploy:${Region}:${Account}:instance:${InstanceName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTagsToOnPremisesInstances` | not listed | `codedeploy:AddTagsToOnPremisesInstances` |
| `BatchGetApplicationRevisions` | not listed | `codedeploy:BatchGetApplicationRevisions` |
| `BatchGetApplications` | not listed | `codedeploy:BatchGetApplications` |
| `BatchGetDeploymentGroups` | not listed | `codedeploy:BatchGetDeploymentGroups` |
| `BatchGetDeploymentInstances` | not listed | `codedeploy:BatchGetDeploymentInstances` |
| `BatchGetDeploymentTargets` | not listed | `codedeploy:BatchGetDeploymentTargets` |
| `BatchGetDeployments` | not listed | `codedeploy:BatchGetDeployments` |
| `BatchGetOnPremisesInstances` | not listed | `codedeploy:BatchGetOnPremisesInstances` |
| `ContinueDeployment` | not listed | `codedeploy:ContinueDeployment` |
| `CreateApplication` | not listed | `codedeploy:CreateApplication`, `codedeploy:TagResource` |
| `CreateDeployment` | not listed | `codedeploy:CreateDeployment`, `codedeploy:GetApplicationRevision`, `codedeploy:GetDeploymentConfig`, `codedeploy:RegisterApplicationRevision`, `codedeploy:StopDeployment`, `codedeploy:UpdateDeploymentGroup` |
| `CreateDeploymentConfig` | not listed | `codedeploy:CreateDeploymentConfig` |
| `CreateDeploymentGroup` | not listed | `codedeploy:CreateDeploymentGroup`, `codedeploy:TagResource`, `iam:PassRole` |
| `DeleteApplication` | not listed | `codedeploy:DeleteApplication` |
| `DeleteDeploymentConfig` | not listed | `codedeploy:DeleteDeploymentConfig` |
| `DeleteDeploymentGroup` | not listed | `codedeploy:DeleteDeploymentGroup` |
| `DeleteGitHubAccountToken` | not listed | `codedeploy:DeleteGitHubAccountToken` |
| `DeleteResourcesByExternalId` | not listed | `codedeploy:DeleteResourcesByExternalId` |
| `DeregisterOnPremisesInstance` | not listed | `codedeploy:DeregisterOnPremisesInstance` |
| `GetApplication` | not listed | `codedeploy:GetApplication` |
| `GetApplicationRevision` | not listed | `codedeploy:GetApplicationRevision` |
| `GetDeployment` | not listed | `codedeploy:GetDeployment` |
| `GetDeploymentConfig` | not listed | `codedeploy:GetDeploymentConfig` |
| `GetDeploymentGroup` | not listed | `codedeploy:GetDeploymentGroup` |
| `GetDeploymentInstance` | not listed | `codedeploy:GetDeploymentInstance` |
| `GetDeploymentTarget` | not listed | `codedeploy:GetDeploymentTarget` |
| `GetOnPremisesInstance` | not listed | `codedeploy:GetOnPremisesInstance` |
| `ListApplicationRevisions` | not listed | `codedeploy:ListApplicationRevisions` |
| `ListApplications` | not listed | `codedeploy:ListApplications` |
| `ListDeploymentConfigs` | not listed | `codedeploy:ListDeploymentConfigs` |
| `ListDeploymentGroups` | not listed | `codedeploy:ListDeploymentGroups` |
| `ListDeploymentInstances` | not listed | `codedeploy:ListDeploymentInstances` |
| `ListDeploymentTargets` | not listed | `codedeploy:ListDeploymentTargets` |
| `ListDeployments` | not listed | `codedeploy:ListDeployments` |
| `ListGitHubAccountTokenNames` | not listed | `codedeploy:ListGitHubAccountTokenNames` |
| `ListOnPremisesInstances` | not listed | `codedeploy:ListOnPremisesInstances` |
| `ListTagsForResource` | not listed | `codedeploy:ListTagsForResource` |
| `PutLifecycleEventHookExecutionStatus` | not listed | `codedeploy:CreateCloudFormationDeployment`, `codedeploy:PutLifecycleEventHookExecutionStatus` |
| `RegisterApplicationRevision` | not listed | `codedeploy:RegisterApplicationRevision` |
| `RegisterOnPremisesInstance` | not listed | `codedeploy:RegisterOnPremisesInstance` |
| `RemoveTagsFromOnPremisesInstances` | not listed | `codedeploy:RemoveTagsFromOnPremisesInstances` |
| `SkipWaitTimeForInstanceTermination` | not listed | `codedeploy:SkipWaitTimeForInstanceTermination` |
| `StopDeployment` | not listed | `codedeploy:CreateCloudFormationDeployment`, `codedeploy:StopDeployment` |
| `TagResource` | not listed | `codedeploy:TagResource` |
| `UntagResource` | not listed | `codedeploy:UntagResource` |
| `UpdateApplication` | not listed | `codedeploy:UpdateApplication` |
| `UpdateDeploymentGroup` | not listed | `codedeploy:UpdateDeploymentGroup`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
