---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3files-endpoint.html
---

# Amazon S3 Files Endpoint IAM actions, resources and condition keys (`s3files-endpoint`)

## Signature / Usage

Use `s3files-endpoint:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `s3files-endpoint` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html (lines 124-135 of its Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.md, retrieved 2026-12-23, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyEndpointAccess",
            "Effect": "Deny",
            "Principal": "*",
            "Action": "s3files-endpoint:*",
            "Resource": "arn:aws:s3files:us-east-1:111122223333:file-system/fs-0123456789abcdef0"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `s3files-endpoint:ClientMount` | Grants permission to allow an NFS client read-access to a file system using an endpoint | Read | file-system\* | `aws:ResourceTag/${TagKey}`, `s3files:AccessedViaMountTarget`, `s3files:AccessedViaRegionalEndpoint`, `s3files:AccessPointArn` |
| `s3files-endpoint:ClientRootAccess` | Grants permission to allow an NFS client root-access to a file system using an endpoint | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `s3files:AccessedViaMountTarget`, `s3files:AccessedViaRegionalEndpoint`, `s3files:AccessPointArn` |
| `s3files-endpoint:ClientWrite` | Grants permission to allow an NFS client write-access to a file system using an endpoint | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `s3files:AccessedViaMountTarget`, `s3files:AccessedViaRegionalEndpoint`, `s3files:AccessPointArn` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-point` | `arn:${Partition}:s3files:${Region}:${Account}:file-system/${FileSystemId}/access-point/${AccessPointId}` | `aws:ResourceTag/${TagKey}` |
| `file-system` | `arn:${Partition}:s3files:${Region}:${Account}:file-system/${FileSystemId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `s3files:AccessPointArn` | Filters access by the ARN of the access point used to mount the file system | ARN |
| `s3files:AccessedViaMountTarget` | Filters access by whether the file system is accessed via mount targets | Bool |
| `s3files:AccessedViaRegionalEndpoint` | Filters access by whether the file system is accessed via an endpoint | Bool |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3files-endpoint.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.html (retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files-security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
