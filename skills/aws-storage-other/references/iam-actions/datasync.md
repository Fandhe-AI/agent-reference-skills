---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html
---

# AWS DataSync IAM actions, resources and condition keys (`datasync`)

## Signature / Usage

Use `datasync:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `datasync` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/datasync/latest/userguide/supported-iam-actions-tagging.html (lines 21-30 of its Markdown twin https://docs.aws.amazon.com/datasync/latest/userguide/supported-iam-actions-tagging.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "datasync:TagResource",
            "Resource": "arn:aws:datasync:us-east-1:444455556666:agent/*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `datasync:AddStorageSystem` | Grants permission to create a storage system | Write | agent\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CancelTaskExecution` | Grants permission to cancel execution of a sync task | Write | taskexecution\* | `aws:ResourceTag/${TagKey}` |
| `datasync:CreateAgent` | Grants permission to activate an agent that you have deployed on your host | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationAzureBlob` | Grants permission to create an endpoint for a Microsoft Azure Blob Storage container | Write | agent | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationEfs` | Grants permission to create an endpoint for an Amazon EFS file system | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationFsxLustre` | Grants permission to create an endpoint for an Amazon Fsx Lustre | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationFsxOntap` | Grants permission to create an endpoint for Amazon FSx for ONTAP | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationFsxOpenZfs` | Grants permission to create an endpoint for Amazon FSx for OpenZFS | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationFsxWindows` | Grants permission to create an endpoint for an Amazon FSx Windows File Server file system | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationHdfs` | Grants permission to create an endpoint for an Amazon Hdfs | Write | agent\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationNfs` | Grants permission to create an endpoint for a NFS file system | Write | agent\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationObjectStorage` | Grants permission to create an endpoint for a self-managed object storage bucket | Write | agent | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationS3` | Grants permission to create an endpoint for an Amazon S3 bucket | Write | agent | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateLocationSmb` | Grants permission to create an endpoint for an SMB file system | Write | agent\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:CreateTask` | Grants permission to create a sync task | Write | agent, location\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:DeleteAgent` | Grants permission to delete an agent | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DeleteLocation` | Grants permission to delete a location used by AWS DataSync | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DeleteTask` | Grants permission to delete a sync task | Write | task\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeAgent` | Grants permission to view metadata such as name, network interfaces, and the status (that is, whether the agent is running or not) about a sync agent | Read | agent\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeDiscoveryJob` | Grants permission to describe metadata about a discovery job | Read | discoveryjob\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationAzureBlob` | Grants permission to view metadata, such as the path information about an Azure Blob Storage sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationEfs` | Grants permission to view metadata, such as the path information about an Amazon EFS sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationFsxLustre` | Grants permission to view metadata, such as the path information about an Amazon FSx Lustre sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationFsxOntap` | Grants permission to view metadata, such as the path information about an Amazon FSx for ONTAP sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationFsxOpenZfs` | Grants permission to view metadata, such as the path information about an Amazon FSx OpenZFS sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationFsxWindows` | Grants permission to view metadata, such as the path information about an Amazon FSx Windows sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationHdfs` | Grants permission to view metadata, such as the path information about an Amazon HDFS sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationNfs` | Grants permission to view metadata, such as the path information, about a NFS sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationObjectStorage` | Grants permission to view metadata about a self-managed object storage server location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationS3` | Grants permission to view metadata, such as bucket name, about an Amazon S3 bucket sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeLocationSmb` | Grants permission to view metadata, such as the path information, about an SMB sync location | Read | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeStorageSystem` | Grants permission to view metadata about a storage system | Read | storagesystem\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeStorageSystemResourceMetrics` | Grants permission to describe resource metrics collected by a discovery job | List | discoveryjob\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeStorageSystemResources` | Grants permission to describe resources identified by a discovery job | List | discoveryjob\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeTask` | Grants permission to view metadata about a sync task | Read | task\* | `aws:ResourceTag/${TagKey}` |
| `datasync:DescribeTaskExecution` | Grants permission to view metadata about a sync task that is being executed | Read | taskexecution\* | `aws:ResourceTag/${TagKey}` |
| `datasync:GenerateRecommendations` | Grants permission to generate recommendations for a resource identified by a discovery job | Write | discoveryjob\* | `aws:ResourceTag/${TagKey}` |
| `datasync:ListAgents` | Grants permission to list agents owned by an AWS account in a region specified in the request | List | not listed | not listed |
| `datasync:ListDiscoveryJobs` | Grants permission to list discovery jobs | List | not listed | not listed |
| `datasync:ListLocations` | Grants permission to list source and destination sync locations | List | not listed | not listed |
| `datasync:ListStorageSystems` | Grants permission to list storage systems | List | not listed | not listed |
| `datasync:ListTagsForResource` | Grants permission to list tags that have been added to the specified resource | Read | agent, discoveryjob, location, storagesystem, task, taskexecution | `aws:ResourceTag/${TagKey}` |
| `datasync:ListTaskExecutions` | Grants permission to list executed sync tasks | List | not listed | `aws:ResourceTag/${TagKey}` |
| `datasync:ListTasks` | Grants permission to list of all the sync tasks | List | not listed | not listed |
| `datasync:RemoveStorageSystem` | Grants permission to delete a storage system | Write | storagesystem\* | `aws:ResourceTag/${TagKey}` |
| `datasync:StartDiscoveryJob` | Grants permission to start a discovery job for a storage system | Write | storagesystem\* | `aws:ResourceTag/${TagKey}` |
| `datasync:StartTaskExecution` | Grants permission to start a specific invocation of a sync task | Write | task\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:StopDiscoveryJob` | Grants permission to stop a discovery job | Write | discoveryjob\* | `aws:ResourceTag/${TagKey}` |
| `datasync:TagResource` | Grants permission to apply a key-value pair to an AWS resource | Tagging, Write | agent, discoveryjob, location, storagesystem, task, taskexecution | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:UntagResource` | Grants permission to remove one or more tags from the specified resource | Tagging, Write | agent, discoveryjob, location, storagesystem, task, taskexecution | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datasync:UpdateAgent` | Grants permission to update the name of an agent | Write | agent\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateDiscoveryJob` | Grants permission to update a discovery job | Write | discoveryjob\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationAzureBlob` | Grants permission to update an Azure Blob Storage sync location | Write | agent, location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationEfs` | Grants permission to update an EFS sync Location | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationFsxLustre` | Grants permission to update an FSx Lustre sync Location | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationFsxOntap` | Grants permission to update an FSx ONTAP sync Location | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationFsxOpenZfs` | Grants permission to update an FSx OpenZFS sync Location | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationFsxWindows` | Grants permission to update an FSx Windows sync Location | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationHdfs` | Grants permission to update an HDFS sync Location | Write | agent, location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationNfs` | Grants permission to update an NFS sync Location | Write | agent, location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationObjectStorage` | Grants permission to update a self-managed object storage server location | Write | agent, location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationS3` | Grants permission to update an S3 sync Location | Write | location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateLocationSmb` | Grants permission to update a SMB sync location | Write | agent, location\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateStorageSystem` | Grants permission to update a storage system | Write | storagesystem\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateTask` | Grants permission to update metadata associated with a sync task | Write | task\* | `aws:ResourceTag/${TagKey}` |
| `datasync:UpdateTaskExecution` | Grants permission to update execution of a sync task | Write | taskexecution\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agent` | `arn:${Partition}:datasync:${Region}:${AccountId}:agent/${AgentId}` | `aws:ResourceTag/${TagKey}` |
| `discoveryjob` | `arn:${Partition}:datasync:${Region}:${AccountId}:system/${StorageSystemId}/job/${DiscoveryJobId}` | `aws:ResourceTag/${TagKey}` |
| `location` | `arn:${Partition}:datasync:${Region}:${AccountId}:location/${LocationId}` | `aws:ResourceTag/${TagKey}` |
| `storagesystem` | `arn:${Partition}:datasync:${Region}:${AccountId}:system/${StorageSystemId}` | `aws:ResourceTag/${TagKey}` |
| `task` | `arn:${Partition}:datasync:${Region}:${AccountId}:task/${TaskId}` | `aws:ResourceTag/${TagKey}` |
| `taskexecution` | `arn:${Partition}:datasync:${Region}:${AccountId}:task/${TaskId}/execution/${ExecutionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelTaskExecution` | not listed | `datasync:CancelTaskExecution` |
| `CreateAgent` | not listed | `datasync:CreateAgent`, `datasync:TagResource` |
| `CreateLocationAzureBlob` | not listed | `datasync:CreateLocationAzureBlob`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationEfs` | not listed | `datasync:CreateLocationEfs`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationFsxLustre` | not listed | `datasync:CreateLocationFsxLustre`, `datasync:TagResource` |
| `CreateLocationFsxOntap` | not listed | `datasync:CreateLocationFsxOntap`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationFsxOpenZfs` | not listed | `datasync:CreateLocationFsxOpenZfs`, `datasync:TagResource` |
| `CreateLocationFsxWindows` | not listed | `datasync:CreateLocationFsxWindows`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationHdfs` | not listed | `datasync:CreateLocationHdfs`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationNfs` | not listed | `datasync:CreateLocationNfs`, `datasync:TagResource` |
| `CreateLocationObjectStorage` | not listed | `datasync:CreateLocationObjectStorage`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationS3` | not listed | `datasync:CreateLocationS3`, `datasync:TagResource`, `iam:PassRole` |
| `CreateLocationSmb` | not listed | `datasync:CreateLocationSmb`, `datasync:TagResource`, `iam:PassRole` |
| `CreateTask` | not listed | `datasync:CreateTask`, `datasync:TagResource`, `iam:PassRole` |
| `DeleteAgent` | not listed | `datasync:DeleteAgent` |
| `DeleteLocation` | not listed | `datasync:DeleteLocation` |
| `DeleteTask` | not listed | `datasync:DeleteTask` |
| `DescribeAgent` | not listed | `datasync:DescribeAgent` |
| `DescribeLocationAzureBlob` | not listed | `datasync:DescribeLocationAzureBlob` |
| `DescribeLocationEfs` | not listed | `datasync:DescribeLocationEfs` |
| `DescribeLocationFsxLustre` | not listed | `datasync:DescribeLocationFsxLustre` |
| `DescribeLocationFsxOntap` | not listed | `datasync:DescribeLocationFsxOntap` |
| `DescribeLocationFsxOpenZfs` | not listed | `datasync:DescribeLocationFsxOpenZfs` |
| `DescribeLocationFsxWindows` | not listed | `datasync:DescribeLocationFsxWindows` |
| `DescribeLocationHdfs` | not listed | `datasync:DescribeLocationHdfs` |
| `DescribeLocationNfs` | not listed | `datasync:DescribeLocationNfs` |
| `DescribeLocationObjectStorage` | not listed | `datasync:DescribeLocationObjectStorage` |
| `DescribeLocationS3` | not listed | `datasync:DescribeLocationS3` |
| `DescribeLocationSmb` | not listed | `datasync:DescribeLocationSmb` |
| `DescribeTask` | not listed | `datasync:DescribeTask` |
| `DescribeTaskExecution` | not listed | `datasync:DescribeTaskExecution` |
| `ListAgents` | not listed | `datasync:ListAgents` |
| `ListLocations` | not listed | `datasync:ListLocations` |
| `ListTagsForResource` | not listed | `datasync:ListTagsForResource` |
| `ListTaskExecutions` | not listed | `datasync:ListTaskExecutions` |
| `ListTasks` | not listed | `datasync:ListTasks` |
| `StartTaskExecution` | not listed | `datasync:StartTaskExecution`, `datasync:TagResource`, `iam:PassRole` |
| `TagResource` | not listed | `datasync:TagResource` |
| `UntagResource` | not listed | `datasync:UntagResource` |
| `UpdateAgent` | not listed | `datasync:UpdateAgent` |
| `UpdateLocationAzureBlob` | not listed | `datasync:UpdateLocationAzureBlob`, `iam:PassRole` |
| `UpdateLocationEfs` | not listed | `datasync:UpdateLocationEfs`, `iam:PassRole` |
| `UpdateLocationFsxLustre` | not listed | `datasync:UpdateLocationFsxLustre` |
| `UpdateLocationFsxOntap` | not listed | `datasync:UpdateLocationFsxOntap`, `iam:PassRole` |
| `UpdateLocationFsxOpenZfs` | not listed | `datasync:UpdateLocationFsxOpenZfs` |
| `UpdateLocationFsxWindows` | not listed | `datasync:UpdateLocationFsxWindows`, `iam:PassRole` |
| `UpdateLocationHdfs` | not listed | `datasync:UpdateLocationHdfs`, `iam:PassRole` |
| `UpdateLocationNfs` | not listed | `datasync:UpdateLocationNfs` |
| `UpdateLocationObjectStorage` | not listed | `datasync:UpdateLocationObjectStorage`, `iam:PassRole` |
| `UpdateLocationS3` | not listed | `datasync:UpdateLocationS3`, `iam:PassRole` |
| `UpdateLocationSmb` | not listed | `datasync:UpdateLocationSmb`, `iam:PassRole` |
| `UpdateTask` | not listed | `datasync:UpdateTask`, `iam:PassRole` |
| `UpdateTaskExecution` | not listed | `datasync:UpdateTaskExecution` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/datasync/latest/userguide/supported-iam-actions-tagging.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/datasync/latest/userguide/supported-iam-actions-tagging.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 21-30 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{444455556666}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
