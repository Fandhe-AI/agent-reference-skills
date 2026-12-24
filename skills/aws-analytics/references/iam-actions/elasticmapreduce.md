---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html
---

# Amazon Elastic MapReduce IAM actions, resources and condition keys (`elasticmapreduce`)

## Signature / Usage

Use `elasticmapreduce:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `elasticmapreduce` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-auto-termination-policy.html (lines 82-94 of its Markdown twin https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-auto-termination-policy.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version": "2012-10-17",
  "Statement": {
      "Sid": "AllowAutoTerminationPolicyActions",
      "Effect": "Allow",
      "Action": [
        "elasticmapreduce:PutAutoTerminationPolicy",
        "elasticmapreduce:GetAutoTerminationPolicy",
        "elasticmapreduce:RemoveAutoTerminationPolicy"
      ],
      "Resource": "arn:aws:elasticmapreduce:us-east-1:111122223333:cluster/*"
    }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `elasticmapreduce:AccessAllEventLogs` | Grants permission to view all event logs in a persistent application history server | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:AddInstanceFleet` | Grants permission to add an instance fleet to a running cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:AddInstanceGroups` | Grants permission to add instance groups to a running cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:AddJobFlowSteps` | Grants permission to add new steps to a running cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ExecutionRoleArn`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:AddTags` | Grants permission to add tags to an Amazon EMR resource | Tagging, Write | cluster, editor, notebook-execution, session, studio | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:RequestTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:CancelSteps` | Grants permission to cancel a pending step or steps in a running cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:CreatePersistentAppUI` | Grants permission to create a persistent application history server | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:CreateSecurityConfiguration` | Grants permission to create a security configuration | Write | not listed | not listed |
| `elasticmapreduce:CreateStudio` | Grants permission to create an EMR Studio | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:RequestTag/${TagKey}` |
| `elasticmapreduce:CreateStudioPresignedUrl` | Grants permission to launch an EMR Studio using IAM authentication mode | Write | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:CreateStudioSessionMapping` | Grants permission to create an EMR Studio session mapping | Write | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DeleteSecurityConfiguration` | Grants permission to delete a security configuration | Write | not listed | not listed |
| `elasticmapreduce:DeleteStudio` | Grants permission to delete an EMR Studio | Write | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DeleteStudioSessionMapping` | Grants permission to delete an EMR Studio session mapping | Write | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeCluster` | Grants permission to get details about a cluster, including status, hardware and software configuration, VPC settings, and so on | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeJobFlows` | Grants permission to describe details of clusters (job flows). This API is deprecated and will eventually be removed. We recommend you use ListClusters, DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeNotebookExecution` | Grants permission to view information about a notebook execution | Read | notebook-execution\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribePersistentAppUI` | Grants permission to describe a persistent application history server | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeReleaseLabel` | Grants permission to view information about an EMR release, such as which applications are supported | Read | not listed | not listed |
| `elasticmapreduce:DescribeSecurityConfiguration` | Grants permission to get details of a security configuration | Read | not listed | not listed |
| `elasticmapreduce:DescribeStep` | Grants permission to get details about a cluster step | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeStudio` | Grants permission to view information about an EMR Studio | Read | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetAutoTerminationPolicy` | Grants permission to retrieve the auto-termination policy associated with a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetBlockPublicAccessConfiguration` | Grants permission to retrieve the EMR block public access configuration for the AWS account in the Region | Read | not listed | not listed |
| `elasticmapreduce:GetClusterSessionCredentials` | Grants permission to retrieve HTTP basic credentials associated with a given execution IAM Role for a fine-grained access control enabled EMR Cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ExecutionRoleArn`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetManagedScalingPolicy` | Grants permission to retrieve the managed scaling policy associated with a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetOnClusterAppUIPresignedURL` | Grants permission to get a presigned URL for an application history server running on the cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetPersistentAppUIPresignedURL` | Grants permission to get a presigned URL for a persistent application history server | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ExecutionRoleArn`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetSession` | Grants permission to get details of a Spark Connect session | Read | session\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetSessionEndpoint` | Grants permission to get the endpoint and credentials for a Spark Connect session | Write | session\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetStudioSessionMapping` | Grants permission to view information about an EMR Studio session mapping | Read | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:GetSystemTablesConfiguration` | Grants permission to retrieve the Amazon EMR system tables configuration for the AWS account in the Region | Read | not listed | not listed |
| `elasticmapreduce:ListBootstrapActions` | Grants permission to get details about the bootstrap actions associated with a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ListClusters` | Grants permission to get the status of accessible clusters | List | not listed | not listed |
| `elasticmapreduce:ListInstanceFleets` | Grants permission to get details of instance fleets in a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ListInstanceGroups` | Grants permission to get details of instance groups in a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ListInstances` | Grants permission to get details about the Amazon EC2 instances in a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ListNotebookExecutions` | Grants permission to list summary information for notebook executions | List | not listed | not listed |
| `elasticmapreduce:ListReleaseLabels` | Grants permission to list and filter the available EMR releases in the current region | List | not listed | not listed |
| `elasticmapreduce:ListSecurityConfigurations` | Grants permission to list available security configurations in this account by name, along with creation dates and times | List | not listed | not listed |
| `elasticmapreduce:ListSessions` | Grants permission to list Spark Connect sessions on an Amazon EMR cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ListSteps` | Grants permission to list steps associated with a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ListStudioSessionMappings` | Grants permission to list summary information about EMR Studio session mappings | List | not listed | not listed |
| `elasticmapreduce:ListStudios` | Grants permission to list summary information about EMR Studios | List | not listed | not listed |
| `elasticmapreduce:ListSupportedInstanceTypes` | Grants permission to list the Amazon EC2 instance types that an Amazon EMR release supports | List | not listed | not listed |
| `elasticmapreduce:ModifyCluster` | Grants permission to change cluster settings such as number of steps that can be executed concurrently for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ModifyInstanceFleet` | Grants permission to change the target On-Demand and target Spot capacities for a instance fleet | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:ModifyInstanceGroups` | Grants permission to change the number and configuration of EC2 instances for an instance group | Write | cluster | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:PutAutoScalingPolicy` | Grants permission to create or update an automatic scaling policy for a core instance group or task instance group | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:PutAutoTerminationPolicy` | Grants permission to create or update the auto-termination policy associated with a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:PutBlockPublicAccessConfiguration` | Grants permission to create or update the EMR block public access configuration for the AWS account in the Region | Permissions management, Write | not listed | not listed |
| `elasticmapreduce:PutManagedScalingPolicy` | Grants permission to create or update the managed scaling policy associated with a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:PutSystemTablesConfiguration` | Grants permission to enable or disable Amazon EMR system tables for the AWS account in the Region | Write | not listed | not listed |
| `elasticmapreduce:RemoveAutoScalingPolicy` | Grants permission to remove an automatic scaling policy from an instance group | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:RemoveAutoTerminationPolicy` | Grants permission to remove the auto-termination policy associated with a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:RemoveManagedScalingPolicy` | Grants permission to remove the managed scaling policy associated with a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:RemoveTags` | Grants permission to remove tags from an Amazon EMR resource | Tagging, Write | cluster, editor, notebook-execution, session, studio | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:RunJobFlow` | Grants permission to create and launch a cluster (job flow) | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:RequestTag/${TagKey}` |
| `elasticmapreduce:SetKeepJobFlowAliveWhenNoSteps` | Grants permission to add and remove auto terminate after step execution for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:SetTerminationProtection` | Grants permission to add and remove termination protection for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:SetUnhealthyNodeReplacement` | Grants permission to enable or disable unhealthy node replacement for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:SetVisibleToAllUsers` | Grants permission to set whether all AWS Identity and Access Management (IAM) users in the AWS account can view a cluster. This API is deprecated and your cluster may be visible to all users in your account. To restrict cluster access using an IAM policy, see AWS Identity and Access Management for Amazon EMR (https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-access-iam.html) | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:StartNotebookExecution` | Grants permission to start an EMR notebook execution | Write | cluster\*, editor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:RequestTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:StartSession` | Grants permission to start a Spark Connect session on an Amazon EMR cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:ExecutionRoleArn`, `elasticmapreduce:RequestTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:StopNotebookExecution` | Grants permission to stop notebook execution | Write | notebook-execution\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:TerminateJobFlows` | Grants permission to terminate a cluster (job flow) | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:TerminateSession` | Grants permission to terminate a Spark Connect session on an Amazon EMR cluster | Write | session\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:UpdateStudio` | Grants permission to update information about an EMR Studio | Write | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:UpdateStudioSessionMapping` | Grants permission to update an EMR Studio session mapping | Write | studio\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:AttachEditor` | Grants permission to attach an EMR notebook to a compute engine | Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:CreateEditor` | Grants permission to create an EMR notebook | Write | cluster | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticmapreduce:RequestTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:CreateRepository` | Grants permission to create an EMR notebook repository | Write | not listed | not listed |
| `elasticmapreduce:DeleteEditor` | Grants permission to delete an EMR notebook | Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DeleteRepository` | Grants permission to delete an EMR notebook repository | Write | not listed | not listed |
| `elasticmapreduce:DeleteWorkspaceAccess` | Grants permission to block an identity from opening a collaborative workspace | Permissions management, Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeEditor` | Grants permission to view information about a notebook, including status, user, role, tags, location, and more | Read | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:DescribeRepository` | Grants permission to describe an EMR notebook repository | Read | not listed | not listed |
| `elasticmapreduce:DetachEditor` | Grants permission to detach an EMR notebook from a compute engine | Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:LinkRepository` | Grants permission to link an EMR notebook repository to EMR notebooks | Write | not listed | not listed |
| `elasticmapreduce:ListEditors` | Grants permission to list summary information for accessible EMR notebooks | List | not listed | not listed |
| `elasticmapreduce:ListRepositories` | Grants permission to list existing EMR notebook repositories | List | not listed | not listed |
| `elasticmapreduce:ListWorkspaceAccessIdentities` | Grants permission to list identities that are granted access to a workspace | List | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:OpenEditorInConsole` | Grants permission to launch the Jupyter notebook editor for an EMR notebook from within the console | Write | cluster, editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:PutWorkspaceAccess` | Grants permission to allow an identity to open a collaborative workspace | Permissions management, Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:StartEditor` | Grants permission to start an EMR notebook | Write | cluster, editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:StopEditor` | Grants permission to shut down an EMR notebook | Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:UnlinkRepository` | Grants permission to unlink an EMR notebook repository from EMR notebooks | Write | not listed | not listed |
| `elasticmapreduce:UpdateEditor` | Grants permission to update an EMR notebook | Write | editor\* | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `elasticmapreduce:UpdateRepository` | Grants permission to update an EMR notebook repository | Write | not listed | not listed |
| `elasticmapreduce:ViewEventsFromAllClustersInConsole` | Grants permission to use the EMR console to view events from all clusters | List | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:elasticmapreduce:${Region}:${Account}:cluster/${ClusterId}` | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `editor` | `arn:${Partition}:elasticmapreduce:${Region}:${Account}:editor/${EditorId}` | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `notebook-execution` | `arn:${Partition}:elasticmapreduce:${Region}:${Account}:notebook-execution/${NotebookExecutionId}` | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `session` | `arn:${Partition}:elasticmapreduce:${Region}:${Account}:cluster/${ClusterId}/session/${SessionId}` | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |
| `studio` | `arn:${Partition}:elasticmapreduce:${Region}:${Account}:studio/${StudioId}` | `aws:ResourceTag/${TagKey}`, `elasticmapreduce:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by whether the tag and value pair is provided with the action | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag and value pair associated with an Amazon EMR resource | String |
| `aws:TagKeys` | Filters access by whether the tag keys are provided with the action regardless of tag value | ArrayOfString |
| `elasticmapreduce:ExecutionRoleArn` | Filters access by whether the execution role ARN is provided with the action | ARN |
| `elasticmapreduce:RequestTag/${TagKey}` | Filters access by whether the tag and value pair is provided with the action | String |
| `elasticmapreduce:ResourceTag/${TagKey}` | Filters access by the tag and value pair associated with an Amazon EMR resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddInstanceFleet` | not listed | `elasticmapreduce:AddInstanceFleet` |
| `AddInstanceGroups` | not listed | `elasticmapreduce:AddInstanceGroups` |
| `AddJobFlowSteps` | not listed | `elasticmapreduce:AddJobFlowSteps` |
| `AddTags` | not listed | `elasticmapreduce:AddTags` |
| `CancelSteps` | not listed | `elasticmapreduce:CancelSteps` |
| `CreatePersistentAppUI` | not listed | `elasticmapreduce:AccessAllEventLogs`, `elasticmapreduce:AddTags`, `elasticmapreduce:CreatePersistentAppUI` |
| `CreateSecurityConfiguration` | not listed | `elasticmapreduce:CreateSecurityConfiguration` |
| `CreateStudio` | not listed | `elasticmapreduce:AddTags`, `elasticmapreduce:CreateStudio`, `iam:PassRole` |
| `CreateStudioSessionMapping` | not listed | `elasticmapreduce:CreateStudioSessionMapping` |
| `DeleteSecurityConfiguration` | not listed | `elasticmapreduce:DeleteSecurityConfiguration` |
| `DeleteStudio` | not listed | `elasticmapreduce:DeleteStudio` |
| `DeleteStudioSessionMapping` | not listed | `elasticmapreduce:DeleteStudioSessionMapping` |
| `DescribeCluster` | not listed | `elasticmapreduce:DescribeCluster` |
| `DescribeJobFlows` | not listed | `elasticmapreduce:DescribeJobFlows` |
| `DescribeNotebookExecution` | not listed | `elasticmapreduce:DescribeNotebookExecution` |
| `DescribePersistentAppUI` | not listed | `elasticmapreduce:DescribePersistentAppUI` |
| `DescribeReleaseLabel` | not listed | `elasticmapreduce:DescribeReleaseLabel` |
| `DescribeSecurityConfiguration` | not listed | `elasticmapreduce:DescribeSecurityConfiguration` |
| `DescribeStep` | not listed | `elasticmapreduce:DescribeStep` |
| `DescribeStudio` | not listed | `elasticmapreduce:DescribeStudio` |
| `GetAutoTerminationPolicy` | not listed | `elasticmapreduce:GetAutoTerminationPolicy` |
| `GetBlockPublicAccessConfiguration` | not listed | `elasticmapreduce:GetBlockPublicAccessConfiguration` |
| `GetClusterSessionCredentials` | not listed | `elasticmapreduce:GetClusterSessionCredentials` |
| `GetManagedScalingPolicy` | not listed | `elasticmapreduce:GetManagedScalingPolicy` |
| `GetOnClusterAppUIPresignedURL` | not listed | `elasticmapreduce:GetOnClusterAppUIPresignedURL` |
| `GetPersistentAppUIPresignedURL` | not listed | `elasticmapreduce:GetPersistentAppUIPresignedURL` |
| `GetSession` | not listed | `elasticmapreduce:GetSession` |
| `GetSessionEndpoint` | not listed | `elasticmapreduce:GetSessionEndpoint` |
| `GetStudioSessionMapping` | not listed | `elasticmapreduce:GetStudioSessionMapping` |
| `GetSystemTablesConfiguration` | not listed | `elasticmapreduce:GetSystemTablesConfiguration` |
| `ListBootstrapActions` | not listed | `elasticmapreduce:ListBootstrapActions` |
| `ListClusters` | not listed | `elasticmapreduce:ListClusters` |
| `ListInstanceFleets` | not listed | `elasticmapreduce:ListInstanceFleets` |
| `ListInstanceGroups` | not listed | `elasticmapreduce:ListInstanceGroups` |
| `ListInstances` | not listed | `elasticmapreduce:ListInstances` |
| `ListNotebookExecutions` | not listed | `elasticmapreduce:ListNotebookExecutions` |
| `ListReleaseLabels` | not listed | `elasticmapreduce:ListReleaseLabels` |
| `ListSecurityConfigurations` | not listed | `elasticmapreduce:ListSecurityConfigurations` |
| `ListSessions` | not listed | `elasticmapreduce:ListSessions` |
| `ListSteps` | not listed | `elasticmapreduce:ListSteps` |
| `ListStudioSessionMappings` | not listed | `elasticmapreduce:ListStudioSessionMappings` |
| `ListStudios` | not listed | `elasticmapreduce:ListStudios` |
| `ListSupportedInstanceTypes` | not listed | `elasticmapreduce:ListSupportedInstanceTypes` |
| `ModifyCluster` | not listed | `elasticmapreduce:ModifyCluster` |
| `ModifyInstanceFleet` | not listed | `elasticmapreduce:ModifyInstanceFleet` |
| `ModifyInstanceGroups` | not listed | `elasticmapreduce:ModifyInstanceGroups` |
| `PutAutoScalingPolicy` | not listed | `elasticmapreduce:PutAutoScalingPolicy` |
| `PutAutoTerminationPolicy` | not listed | `elasticmapreduce:PutAutoTerminationPolicy` |
| `PutBlockPublicAccessConfiguration` | not listed | `elasticmapreduce:PutBlockPublicAccessConfiguration` |
| `PutManagedScalingPolicy` | not listed | `elasticmapreduce:PutManagedScalingPolicy` |
| `PutSystemTablesConfiguration` | not listed | `elasticmapreduce:PutSystemTablesConfiguration` |
| `RemoveAutoScalingPolicy` | not listed | `elasticmapreduce:RemoveAutoScalingPolicy` |
| `RemoveAutoTerminationPolicy` | not listed | `elasticmapreduce:RemoveAutoTerminationPolicy` |
| `RemoveManagedScalingPolicy` | not listed | `elasticmapreduce:RemoveManagedScalingPolicy` |
| `RemoveTags` | not listed | `elasticmapreduce:RemoveTags` |
| `RunJobFlow` | not listed | `elasticmapreduce:AddTags`, `elasticmapreduce:RunJobFlow`, `iam:PassRole` |
| `SetKeepJobFlowAliveWhenNoSteps` | not listed | `elasticmapreduce:SetKeepJobFlowAliveWhenNoSteps` |
| `SetTerminationProtection` | not listed | `elasticmapreduce:SetTerminationProtection` |
| `SetUnhealthyNodeReplacement` | not listed | `elasticmapreduce:SetUnhealthyNodeReplacement` |
| `SetVisibleToAllUsers` | not listed | `elasticmapreduce:SetVisibleToAllUsers` |
| `StartNotebookExecution` | not listed | `elasticmapreduce:AddTags`, `elasticmapreduce:StartNotebookExecution`, `iam:PassRole` |
| `StartSession` | not listed | `elasticmapreduce:AddTags`, `elasticmapreduce:StartSession`, `iam:PassRole` |
| `StopNotebookExecution` | not listed | `elasticmapreduce:StopNotebookExecution` |
| `TerminateJobFlows` | not listed | `elasticmapreduce:TerminateJobFlows` |
| `TerminateSession` | not listed | `elasticmapreduce:TerminateSession` |
| `UpdateStudio` | not listed | `elasticmapreduce:UpdateStudio`, `iam:PassRole` |
| `UpdateStudioSessionMapping` | not listed | `elasticmapreduce:UpdateStudioSessionMapping` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-auto-termination-policy.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-auto-termination-policy.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 82-94 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
