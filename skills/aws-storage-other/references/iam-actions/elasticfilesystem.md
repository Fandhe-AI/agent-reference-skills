---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html
---

# Amazon Elastic File System IAM actions, resources and condition keys (`elasticfilesystem`)

## Signature / Usage

Use `elasticfilesystem:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `elasticfilesystem` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `elasticfilesystem:CreateAccessPoint` | Grants permission to create an access point for the specified file system | Write | file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticfilesystem:CreateFileSystem` | Grants permission to create a new, empty file system | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `elasticfilesystem:Encrypted` |
| `elasticfilesystem:CreateMountTarget` | Grants permission to create a mount target for a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:CreateReplicationConfiguration` | Grants permission to create a new replication configuration | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:CreateTags` | Grants permission to create or overwrite tags associated with a file system; deprecated, see TagResource | Tagging, Write | file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticfilesystem:DeleteAccessPoint` | Grants permission to delete the specified access point | Write | access-point\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DeleteFileSystem` | Grants permission to delete a file system, permanently severing access to its contents | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DeleteFileSystemPolicy` | Grants permission to delete the resource-level policy for a file system | Permissions management, Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DeleteMountTarget` | Grants permission to delete the specified mount target | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DeleteReplicationConfiguration` | Grants permission to delete a replication configuration | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DeleteTags` | Grants permission to delete the specified tags from a file system; deprecated, see UntagResource | Tagging, Write | file-system\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticfilesystem:DescribeAccessPoints` | Grants permission to view the descriptions of Amazon EFS access points | List | access-point, file-system | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeAccountPreferences` | Grants permission to view the account preferences in effect for an account | List | not listed | not listed |
| `elasticfilesystem:DescribeBackupPolicy` | Grants permission to view the BackupPolicy object for an Amazon EFS file system | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeFileSystemPolicy` | Grants permission to view the resource-level policy for an Amazon EFS file system | Read | file-system | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeFileSystems` | Grants permission to view the description of an Amazon EFS file system specified by file system CreationToken or FileSystemId; or to view the description of all file systems owned by the caller's AWS account in the AWS region of the endpoint that is being called | List | file-system | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeLifecycleConfiguration` | Grants permission to view the LifecycleConfiguration object for an Amazon EFS file system | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeMountTargetSecurityGroups` | Grants permission to view the security groups in effect for a mount target | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeMountTargets` | Grants permission to view the descriptions of all mount targets, or a specific mount target, for a file system | Read | access-point, file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeReplicationConfigurations` | Grants permission to view the description of an Amazon EFS replication configuration specified by FileSystemId; or to view the description of all replication configurations owned by the caller's AWS account in the AWS region of the endpoint that is being called | List | file-system | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:DescribeTags` | Grants permission to view the tags associated with a file system | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:ListTagsForResource` | Grants permission to view the tags associated with the specified Amazon EFS resource | Read | access-point, file-system | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:ModifyMountTargetSecurityGroups` | Grants permission to modify the set of security groups in effect for a mount target | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:PutAccountPreferences` | Grants permission to set the account preferences of an account | Write | not listed | not listed |
| `elasticfilesystem:PutBackupPolicy` | Grants permission to enable or disable automatic backups with AWS Backup by creating a new BackupPolicy object | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:PutFileSystemPolicy` | Grants permission to apply a resource-level policy that defines the actions allowed or denied from given actors for the specified file system | Permissions management, Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:PutLifecycleConfiguration` | Grants permission to enable lifecycle management by creating a new LifecycleConfiguration object | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:TagResource` | Grants permission to create or overwrite tags associated with the specified Amazon EFS resource | Tagging, Write | access-point, file-system | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticfilesystem:CreateAction` |
| `elasticfilesystem:UntagResource` | Grants permission to delete the specified tags from an Amazon EFS resource | Tagging, Write | access-point, file-system | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticfilesystem:UpdateFileSystem` | Grants permission to update the throughput mode or the amount of provisioned throughput of an existing file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:UpdateFileSystemProtection` | Grants permission to update the file system protection of an existing file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:Backup` | Grants permission to start a backup job for an existing file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:ClientMount` | Grants permission to allow an NFS client read-access to a file system | Read | file-system\* | `aws:ResourceTag/${TagKey}`, `elasticfilesystem:AccessedViaMountTarget`, `elasticfilesystem:AccessPointArn` |
| `elasticfilesystem:ClientRootAccess` | Grants permission to allow an NFS client root-access to a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `elasticfilesystem:AccessedViaMountTarget`, `elasticfilesystem:AccessPointArn` |
| `elasticfilesystem:ClientWrite` | Grants permission to allow an NFS client write-access to a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `elasticfilesystem:AccessedViaMountTarget`, `elasticfilesystem:AccessPointArn` |
| `elasticfilesystem:ReplicationRead` | Grants permission to read file system data for replication | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:ReplicationWrite` | Grants permission to replicate data to a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `elasticfilesystem:Restore` | Grants permission to start a restore job for a backup of a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-point` | `arn:${Partition}:elasticfilesystem:${Region}:${Account}:access-point/${AccessPointId}` | `aws:ResourceTag/${TagKey}` |
| `file-system` | `arn:${Partition}:elasticfilesystem:${Region}:${Account}:file-system/${FileSystemId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `elasticfilesystem:AccessPointArn` | Filters access by the ARN of the access point used to mount the file system | ARN |
| `elasticfilesystem:AccessedViaMountTarget` | Filters access by whether the file system is accessed via mount targets | Bool |
| `elasticfilesystem:CreateAction` | Filters access by the name of a resource-creating API action | String |
| `elasticfilesystem:Encrypted` | Filters access by whether users can create only encrypted or unencrypted file systems | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAccessPoint` | not listed | `elasticfilesystem:CreateAccessPoint`, `elasticfilesystem:TagResource` |
| `CreateFileSystem` | not listed | `elasticfilesystem:CreateFileSystem`, `elasticfilesystem:TagResource` |
| `CreateMountTarget` | not listed | `elasticfilesystem:CreateMountTarget` |
| `CreateReplicationConfiguration` | not listed | `elasticfilesystem:CreateReplicationConfiguration`, `iam:PassRole` |
| `CreateTags` | not listed | `elasticfilesystem:CreateTags` |
| `DeleteAccessPoint` | not listed | `elasticfilesystem:DeleteAccessPoint` |
| `DeleteFileSystem` | not listed | `elasticfilesystem:DeleteFileSystem` |
| `DeleteFileSystemPolicy` | not listed | `elasticfilesystem:DeleteFileSystemPolicy` |
| `DeleteMountTarget` | not listed | `elasticfilesystem:DeleteMountTarget` |
| `DeleteReplicationConfiguration` | not listed | `elasticfilesystem:DeleteReplicationConfiguration` |
| `DeleteTags` | not listed | `elasticfilesystem:DeleteTags` |
| `DescribeAccessPoints` | not listed | `elasticfilesystem:DescribeAccessPoints` |
| `DescribeAccountPreferences` | not listed | `elasticfilesystem:DescribeAccountPreferences` |
| `DescribeBackupPolicy` | not listed | `elasticfilesystem:DescribeBackupPolicy` |
| `DescribeFileSystemPolicy` | not listed | `elasticfilesystem:DescribeFileSystemPolicy` |
| `DescribeFileSystems` | not listed | `elasticfilesystem:DescribeFileSystems` |
| `DescribeLifecycleConfiguration` | not listed | `elasticfilesystem:DescribeLifecycleConfiguration` |
| `DescribeMountTargetSecurityGroups` | not listed | `elasticfilesystem:DescribeMountTargetSecurityGroups` |
| `DescribeMountTargets` | not listed | `elasticfilesystem:DescribeMountTargets` |
| `DescribeReplicationConfigurations` | not listed | `elasticfilesystem:DescribeReplicationConfigurations` |
| `DescribeTags` | not listed | `elasticfilesystem:DescribeTags` |
| `ListTagsForResource` | not listed | `elasticfilesystem:ListTagsForResource` |
| `ModifyMountTargetSecurityGroups` | not listed | `elasticfilesystem:ModifyMountTargetSecurityGroups` |
| `PutAccountPreferences` | not listed | `elasticfilesystem:PutAccountPreferences` |
| `PutBackupPolicy` | not listed | `elasticfilesystem:PutBackupPolicy` |
| `PutFileSystemPolicy` | not listed | `elasticfilesystem:PutFileSystemPolicy` |
| `PutLifecycleConfiguration` | not listed | `elasticfilesystem:PutLifecycleConfiguration` |
| `TagResource` | not listed | `elasticfilesystem:TagResource` |
| `UntagResource` | not listed | `elasticfilesystem:UntagResource` |
| `UpdateFileSystem` | not listed | `elasticfilesystem:UpdateFileSystem` |
| `UpdateFileSystemProtection` | not listed | `elasticfilesystem:UpdateFileSystemProtection` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `elasticfilesystem:`.
- Not published: the Service Authorization Reference JSON lists 1 actions, 1 condition keys for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).

## Related

- [README](README.md)
