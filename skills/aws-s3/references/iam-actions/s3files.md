---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3files.html
---

# Amazon S3 Files IAM actions, resources and condition keys (`s3files`)

## Signature / Usage

Use `s3files:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `s3files` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking-policy-examples.html (lines 40-54 of its Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking-policy-examples.md, retrieved 2026-12-23, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowReadOnlyBothPaths",
            "Effect": "Allow",
            "Action": [
                "s3files:CreateMountSession",
                "s3files:ClientMount",
                "s3files-endpoint:ClientMount"
            ],
            "Resource": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `s3files:CreateAccessPoint` | Grants permission to create an access point for the specified file system | Write | file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `s3files:CreateFileSystem` | Grants permission to create a new file system | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `s3files:CreateMountSession` | Grants permission to create a mount session to mount a file system using an endpoint | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:CreateMountTarget` | Grants permission to create a mount target for a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:DeleteAccessPoint` | Grants permission to delete a specified access point | Write | access-point\* | `aws:ResourceTag/${TagKey}` |
| `s3files:DeleteFileSystem` | Grants permission to delete a specified file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:DeleteFileSystemPolicy` | Grants permission to delete the IAM resource policy for a specified file system | Permissions management, Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:DeleteMountTarget` | Grants permission to delete a specified mount target | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:GetAccessPoint` | Grants permission to get resource information for a specified access point | Read | access-point\* | `aws:ResourceTag/${TagKey}` |
| `s3files:GetFileSystem` | Grants permission to get resource information for a specified file system | Read | file-system | `aws:ResourceTag/${TagKey}` |
| `s3files:GetFileSystemPolicy` | Grants permission to get the IAM resource policy for a specified file system | Read | file-system | `aws:ResourceTag/${TagKey}` |
| `s3files:GetMountTarget` | Grants permission to get resource information for a specified mount target | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:GetSynchronizationConfiguration` | Grants permission to get a synchronization configuration for a specified file system | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:ListAccessPoints` | Grants permission to get a paginated list of all access points in the account | List | access-point\* | `aws:ResourceTag/${TagKey}` |
| `s3files:ListFileSystems` | Grants permission to get a paginated list of all file systems in the account | List | file-system | `aws:ResourceTag/${TagKey}` |
| `s3files:ListMountTargets` | Grants permission to get a paginated list of all mount targets in the account | List | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:ListTagsForResource` | Grants permission to list tags for a specified S3 Files resource | Read | access-point, file-system | `aws:ResourceTag/${TagKey}` |
| `s3files:PutFileSystemPolicy` | Grants permission to add an IAM resource policy to a specified file system | Permissions management, Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:PutSynchronizationConfiguration` | Grants permission to add a synchronization configuration to a specified file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:TagResource` | Grants permission to tag a specified S3 Files resource | Tagging, Write | access-point, file-system | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3files:CreateAction` |
| `s3files:UntagResource` | Grants permission to untag a specified S3 Files resource | Tagging, Write | access-point, file-system | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `s3files:UpdateMountTarget` | Grants permission to update resource information for a specified mount target | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `s3files:ClientMount` | Grants permission to allow an NFS client read-access to a file system | Read | file-system\* | `aws:ResourceTag/${TagKey}`, `s3files:AccessedViaMountTarget`, `s3files:AccessedViaRegionalEndpoint`, `s3files:AccessPointArn` |
| `s3files:ClientRootAccess` | Grants permission to allow an NFS client root-access to a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `s3files:AccessedViaMountTarget`, `s3files:AccessedViaRegionalEndpoint`, `s3files:AccessPointArn` |
| `s3files:ClientWrite` | Grants permission to allow an NFS client write-access to a file system | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `s3files:AccessedViaMountTarget`, `s3files:AccessedViaRegionalEndpoint`, `s3files:AccessPointArn` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-point` | `arn:${Partition}:s3files:${Region}:${Account}:file-system/${FileSystemId}/access-point/${AccessPointId}` | `aws:ResourceTag/${TagKey}` |
| `file-system` | `arn:${Partition}:s3files:${Region}:${Account}:file-system/${FileSystemId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `s3files:AccessPointArn` | Filters access by the ARN of the access point used to mount the file system | ARN |
| `s3files:AccessedViaMountTarget` | Filters access by whether the file system is accessed via mount targets | Bool |
| `s3files:AccessedViaRegionalEndpoint` | Filters access by whether the file system is accessed via an endpoint | Bool |
| `s3files:CreateAction` | Filters access by the name of a resource-creating API action | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAccessPoint` | not listed | `s3files:CreateAccessPoint`, `s3files:TagResource` |
| `CreateFileSystem` | not listed | `s3files:CreateFileSystem`, `s3files:TagResource`, `iam:PassRole` |
| `CreateMountSession` | not listed | `s3files:ClientMount`, `s3files:CreateMountSession` |
| `CreateMountTarget` | not listed | `s3files:CreateMountTarget` |
| `DeleteAccessPoint` | not listed | `s3files:DeleteAccessPoint` |
| `DeleteFileSystem` | not listed | `s3files:DeleteFileSystem` |
| `DeleteFileSystemPolicy` | not listed | `s3files:DeleteFileSystemPolicy` |
| `DeleteMountTarget` | not listed | `s3files:DeleteMountTarget` |
| `GetAccessPoint` | not listed | `s3files:GetAccessPoint` |
| `GetFileSystem` | not listed | `s3files:GetFileSystem` |
| `GetFileSystemPolicy` | not listed | `s3files:GetFileSystemPolicy` |
| `GetMountTarget` | not listed | `s3files:GetMountTarget` |
| `GetSynchronizationConfiguration` | not listed | `s3files:GetSynchronizationConfiguration` |
| `ListAccessPoints` | not listed | `s3files:ListAccessPoints` |
| `ListFileSystems` | not listed | `s3files:ListFileSystems` |
| `ListMountTargets` | not listed | `s3files:ListMountTargets` |
| `ListTagsForResource` | not listed | `s3files:ListTagsForResource` |
| `PutFileSystemPolicy` | not listed | `s3files:PutFileSystemPolicy` |
| `PutSynchronizationConfiguration` | not listed | `s3files:PutSynchronizationConfiguration` |
| `TagResource` | not listed | `s3files:TagResource` |
| `UntagResource` | not listed | `s3files:UntagResource` |
| `UpdateMountTarget` | not listed | `s3files:UpdateMountTarget` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3files.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking-policy-examples.html (retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-networking-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
