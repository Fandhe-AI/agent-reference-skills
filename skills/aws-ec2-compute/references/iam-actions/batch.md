---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html
---

# AWS Batch IAM actions, resources and condition keys (`batch`)

## Signature / Usage

Use `batch:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `batch` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/batch/latest/userguide/CWE_IAM_role.html (lines 43-54 of its Markdown twin https://docs.aws.amazon.com/batch/latest/userguide/CWE_IAM_role.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "batch:SubmitJob"
       ],
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `batch:CancelJob` | Grants permission to cancel a job in an AWS Batch job queue in your account | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `batch:CreateComputeEnvironment` | Grants permission to create an AWS Batch compute environment in your account | Write | compute-environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:CreateConsumableResource` | Grants permission to create an AWS Batch consumable resource in your account | Write | consumable-resource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:CreateJobQueue` | Grants permission to create an AWS Batch job queue in your account | Write | compute-environment, job-queue\*, scheduling-policy, service-environment | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:CreateQuotaShare` | Grants permission to create an AWS Batch quota share in your account | Write | job-queue\*, quota-share\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:CreateSchedulingPolicy` | Grants permission to create an AWS Batch scheduling policy in your account | Write | scheduling-policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:CreateServiceEnvironment` | Grants permission to create an AWS Batch service environment in your account | Write | service-environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:DeleteComputeEnvironment` | Grants permission to delete an AWS Batch compute environment in your account | Write | compute-environment\* | `aws:ResourceTag/${TagKey}` |
| `batch:DeleteConsumableResource` | Grants permission to delete an AWS Batch consumable resource in your account | Write | consumable-resource\* | `aws:ResourceTag/${TagKey}` |
| `batch:DeleteJobQueue` | Grants permission to delete an AWS Batch job queue in your account | Write | job-queue\* | `aws:ResourceTag/${TagKey}` |
| `batch:DeleteQuotaShare` | Grants permission to delete an AWS Batch quota share in your account | Write | quota-share\* | `aws:ResourceTag/${TagKey}` |
| `batch:DeleteSchedulingPolicy` | Grants permission to delete an AWS Batch scheduling policy in your account | Write | scheduling-policy\* | `aws:ResourceTag/${TagKey}` |
| `batch:DeleteServiceEnvironment` | Grants permission to delete an AWS Batch service environment in your account | Write | service-environment\* | `aws:ResourceTag/${TagKey}` |
| `batch:DeregisterJobDefinition` | Grants permission to deregister an AWS Batch job definition in your account | Write | job-definition-revision\* | `aws:ResourceTag/${TagKey}` |
| `batch:DescribeComputeEnvironments` | Grants permission to describe one or more AWS Batch compute environments in your account | Read | not listed | not listed |
| `batch:DescribeConsumableResource` | Grants permission to describe one or more AWS Batch consumable resource in your account | Read | consumable-resource\* | `aws:ResourceTag/${TagKey}` |
| `batch:DescribeJobDefinitions` | Grants permission to describe one or more AWS Batch job definitions in your account | Read | not listed | not listed |
| `batch:DescribeJobQueues` | Grants permission to describe one or more AWS Batch job queues in your account | Read | not listed | not listed |
| `batch:DescribeJobs` | Grants permission to describe a list of AWS Batch jobs in your account | Read | not listed | not listed |
| `batch:DescribeQuotaShare` | Grants permission to describe an AWS Batch quota share in your account | Read | quota-share\* | `aws:ResourceTag/${TagKey}` |
| `batch:DescribeSchedulingPolicies` | Grants permission to describe one or more AWS Batch scheduling policies in your account | Read | not listed | not listed |
| `batch:DescribeServiceEnvironments` | Grants permission to describe one or more AWS Batch service environments in your account | Read | not listed | not listed |
| `batch:DescribeServiceJob` | Grants permission to describe a AWS Batch service job in your account | Read | not listed | not listed |
| `batch:GetJobQueueSnapshot` | Grants permission to get a snapshot of an AWS Batch job queue in your account | Read | job-queue\* | `aws:ResourceTag/${TagKey}` |
| `batch:ListConsumableResources` | Grants permission to list AWS Batch consumable resources in your account | List | not listed | not listed |
| `batch:ListJobs` | Grants permission to list jobs for a specified AWS Batch job queue in your account | List | not listed | not listed |
| `batch:ListJobsByConsumableResource` | Grants permission to list AWS Batch jobs that require a specific consumable resource in your account | List | consumable-resource\* | `aws:ResourceTag/${TagKey}` |
| `batch:ListQuotaShares` | Grants permission to list AWS Batch quota shares in your account | List | job-queue\* | `aws:ResourceTag/${TagKey}` |
| `batch:ListSchedulingPolicies` | Grants permission to list AWS Batch scheduling policies in your account | Read | not listed | not listed |
| `batch:ListServiceJobs` | Grants permission to list service jobs for a specified AWS Batch job queue in your account | List | not listed | not listed |
| `batch:ListTagsForResource` | Grants permission to list tags for an AWS Batch resource in your account | Read | compute-environment, consumable-resource, job, job-definition-revision, job-queue, quota-share, scheduling-policy, service-environment, service-job | `aws:ResourceTag/${TagKey}` |
| `batch:RegisterJobDefinition` | Grants permission to register an AWS Batch job definition in your account | Write | consumable-resource, job-definition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `batch:AWSLogsCreateGroup`, `batch:AWSLogsGroup`, `batch:AWSLogsRegion`, `batch:AWSLogsStreamPrefix`, `batch:EKSImage`, `batch:EKSNamespace`, `batch:EKSPrivileged`, `batch:EKSRunAsGroup`, `batch:EKSRunAsUser`, `batch:EKSServiceAccountName`, `batch:Image`, `batch:LogDriver`, `batch:Privileged`, `batch:User` |
| `batch:SubmitJob` | Grants permission to submit an AWS Batch job from a job definition in your account | Write | consumable-resource, job\*, job-definition, job-definition-revision, job-queue\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `batch:EKSImage`, `batch:EKSNamespace`, `batch:ShareIdentifier` |
| `batch:SubmitServiceJob` | Grants permission to submit an AWS Batch service job | Write | job-queue\*, quota-share, service-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `batch:SchedulingPriority`, `batch:ShareIdentifier` |
| `batch:TagResource` | Grants permission to tag an AWS Batch resource in your account | Tagging, Write | compute-environment, consumable-resource, job, job-definition-revision, job-queue, quota-share, scheduling-policy, service-environment, service-job | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:TerminateJob` | Grants permission to terminate a job in an AWS Batch job queue in your account | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `batch:TerminateServiceJob` | Grants permission to terminate a service job in an AWS Batch job queue in your account | Write | service-job\* | `aws:ResourceTag/${TagKey}` |
| `batch:UntagResource` | Grants permission to untag an AWS Batch resource in your account | Tagging, Write | compute-environment, consumable-resource, job, job-definition-revision, job-queue, quota-share, scheduling-policy, service-environment, service-job | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `batch:UpdateComputeEnvironment` | Grants permission to update an AWS Batch compute environment in your account | Write | compute-environment\* | `aws:ResourceTag/${TagKey}` |
| `batch:UpdateConsumableResource` | Grants permission to update an AWS Batch consumable resource in your account | Write | consumable-resource\* | `aws:ResourceTag/${TagKey}` |
| `batch:UpdateJobQueue` | Grants permission to update an AWS Batch job queue in your account | Write | compute-environment, job-queue\*, scheduling-policy | `aws:ResourceTag/${TagKey}` |
| `batch:UpdateQuotaShare` | Grants permission to update an AWS Batch quota share in your account | Write | quota-share\* | `aws:ResourceTag/${TagKey}` |
| `batch:UpdateSchedulingPolicy` | Grants permission to update an AWS Batch scheduling policy in your account | Write | scheduling-policy\* | `aws:ResourceTag/${TagKey}` |
| `batch:UpdateServiceEnvironment` | Grants permission to update an AWS Batch service environment in your account | Write | service-environment\* | `aws:ResourceTag/${TagKey}` |
| `batch:UpdateServiceJob` | Grants permission to update a service job in an AWS Batch job queue in your account | Write | service-job\* | `aws:ResourceTag/${TagKey}`, `batch:SchedulingPriority` |
| `batch:SetCapacityTags` | Grants permission to set capacity tags on an AWS Batch compute environment in your account | Tagging, Write | compute-environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `compute-environment` | `arn:${Partition}:batch:${Region}:${Account}:compute-environment/${ComputeEnvironmentName}` | `aws:ResourceTag/${TagKey}` |
| `consumable-resource` | `arn:${Partition}:batch:${Region}:${Account}:consumable-resource/${ConsumableResourceName}` | `aws:ResourceTag/${TagKey}` |
| `job` | `arn:${Partition}:batch:${Region}:${Account}:job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `job-definition` | `arn:${Partition}:batch:${Region}:${Account}:job-definition/${JobDefinitionName}` | not listed |
| `job-definition-revision` | `arn:${Partition}:batch:${Region}:${Account}:job-definition/${JobDefinitionName}:${Revision}` | `aws:ResourceTag/${TagKey}` |
| `job-queue` | `arn:${Partition}:batch:${Region}:${Account}:job-queue/${JobQueueName}` | `aws:ResourceTag/${TagKey}` |
| `quota-share` | `arn:${Partition}:batch:${Region}:${Account}:job-queue/${JobQueueName}/quota-share/${QuotaShareName}` | `aws:ResourceTag/${TagKey}` |
| `scheduling-policy` | `arn:${Partition}:batch:${Region}:${Account}:scheduling-policy/${SchedulingPolicyName}` | `aws:ResourceTag/${TagKey}` |
| `service-environment` | `arn:${Partition}:batch:${Region}:${Account}:service-environment/${ServiceEnvironmentName}` | `aws:ResourceTag/${TagKey}` |
| `service-job` | `arn:${Partition}:batch:${Region}:${Account}:service-job/${JobId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `batch:AWSLogsCreateGroup` | Filters access by the specified logging driver to determine whether awslogs group will be created for the logs | Bool |
| `batch:AWSLogsGroup` | Filters access by the awslogs group where the logs are located | String |
| `batch:AWSLogsRegion` | Filters access by the region where the logs are sent to | String |
| `batch:AWSLogsStreamPrefix` | Filters access by the awslogs log stream prefix | String |
| `batch:EKSImage` | Filters access by the image used to start a container for an Amazon EKS job | String |
| `batch:EKSNamespace` | Filters access by the namespace of a cluster used to run the pod for an Amazon EKS job | String |
| `batch:EKSPrivileged` | Filters access by the specified privileged parameter value that determines whether the container is given elevated privileges on the host container instance (similar to the root user) for an Amazon EKS job | Bool |
| `batch:EKSRunAsGroup` | Filters access by the specified group numeric ID (gid) used to start a container in an Amazon EKS job | Numeric |
| `batch:EKSRunAsUser` | Filters access by the specified user numeric ID (uid) used to start a a container in an Amazon EKS job | Numeric |
| `batch:EKSServiceAccountName` | Filters access by the name of the service account used to run the pod for an Amazon EKS job | String |
| `batch:Image` | Filters access by the image used to start a container | String |
| `batch:LogDriver` | Filters access by the log driver used for the container | String |
| `batch:Privileged` | Filters access by the specified privileged parameter value that determines whether the container is given elevated privileges on the host container instance (similar to the root user) | Bool |
| `batch:SchedulingPriority` | Filters access by the scheduling priority for jobs in the job queue | Numeric |
| `batch:ShareIdentifier` | Filters access by the shareIdentifier used inside submit job | String |
| `batch:User` | Filters access by user name or numeric uid used inside the container | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelJob` | not listed | `batch:CancelJob` |
| `CancelJobs` | not listed | `batch:CancelJob` |
| `CreateComputeEnvironment` | not listed | `batch:CreateComputeEnvironment`, `batch:SetCapacityTags`, `batch:TagResource`, `iam:PassRole` |
| `CreateConsumableResource` | not listed | `batch:CreateConsumableResource`, `batch:TagResource` |
| `CreateJobQueue` | not listed | `batch:CreateJobQueue`, `batch:TagResource` |
| `CreateQuotaShare` | not listed | `batch:CreateQuotaShare`, `batch:TagResource` |
| `CreateSchedulingPolicy` | not listed | `batch:CreateSchedulingPolicy`, `batch:TagResource` |
| `CreateServiceEnvironment` | not listed | `batch:CreateServiceEnvironment`, `batch:TagResource` |
| `DeleteComputeEnvironment` | not listed | `batch:DeleteComputeEnvironment` |
| `DeleteConsumableResource` | not listed | `batch:DeleteConsumableResource` |
| `DeleteJobQueue` | not listed | `batch:DeleteJobQueue` |
| `DeleteQuotaShare` | not listed | `batch:DeleteQuotaShare` |
| `DeleteSchedulingPolicy` | not listed | `batch:DeleteSchedulingPolicy` |
| `DeleteServiceEnvironment` | not listed | `batch:DeleteServiceEnvironment` |
| `DeregisterJobDefinition` | not listed | `batch:DeregisterJobDefinition` |
| `DescribeComputeEnvironments` | not listed | `batch:DescribeComputeEnvironments` |
| `DescribeConsumableResource` | not listed | `batch:DescribeConsumableResource` |
| `DescribeJobDefinitions` | not listed | `batch:DescribeJobDefinitions` |
| `DescribeJobQueues` | not listed | `batch:DescribeJobQueues` |
| `DescribeJobs` | not listed | `batch:DescribeJobs` |
| `DescribeQuotaShare` | not listed | `batch:DescribeQuotaShare` |
| `DescribeSchedulingPolicies` | not listed | `batch:DescribeSchedulingPolicies` |
| `DescribeServiceEnvironments` | not listed | `batch:DescribeServiceEnvironments` |
| `DescribeServiceJob` | not listed | `batch:DescribeServiceJob` |
| `GetJobQueueSnapshot` | not listed | `batch:GetJobQueueSnapshot` |
| `ListConsumableResources` | not listed | `batch:ListConsumableResources` |
| `ListJobs` | not listed | `batch:ListJobs` |
| `ListJobsByConsumableResource` | not listed | `batch:ListJobsByConsumableResource` |
| `ListQuotaShares` | not listed | `batch:ListQuotaShares` |
| `ListSchedulingPolicies` | not listed | `batch:ListSchedulingPolicies` |
| `ListServiceJobs` | not listed | `batch:ListServiceJobs` |
| `ListTagsForResource` | not listed | `batch:ListTagsForResource` |
| `RegisterJobDefinition` | not listed | `batch:RegisterJobDefinition`, `batch:TagResource`, `iam:PassRole` |
| `SubmitJob` | not listed | `batch:SubmitJob`, `batch:TagResource` |
| `SubmitServiceJob` | not listed | `batch:SubmitServiceJob`, `batch:TagResource`, `iam:PassRole` |
| `TagResource` | not listed | `batch:TagResource` |
| `TerminateJob` | not listed | `batch:TerminateJob` |
| `TerminateJobs` | not listed | `batch:TerminateJob` |
| `TerminateServiceJob` | not listed | `batch:TerminateServiceJob` |
| `TerminateServiceJobs` | not listed | `batch:TerminateServiceJob` |
| `UntagResource` | not listed | `batch:UntagResource` |
| `UpdateComputeEnvironment` | not listed | `batch:SetCapacityTags`, `batch:UpdateComputeEnvironment`, `iam:PassRole` |
| `UpdateConsumableResource` | not listed | `batch:UpdateConsumableResource` |
| `UpdateJobQueue` | not listed | `batch:UpdateJobQueue` |
| `UpdateQuotaShare` | not listed | `batch:UpdateQuotaShare` |
| `UpdateSchedulingPolicy` | not listed | `batch:UpdateSchedulingPolicy` |
| `UpdateServiceEnvironment` | not listed | `batch:UpdateServiceEnvironment` |
| `UpdateServiceJob` | not listed | `batch:UpdateServiceJob` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_batch.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/batch/latest/userguide/CWE_IAM_role.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/batch/latest/userguide/CWE_IAM_role.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
