---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticfilesystem-endpoint.html
---

# Amazon Elastic File System Endpoint IAM actions, resources and condition keys (`elasticfilesystem-endpoint`)

## Signature / Usage

Use `elasticfilesystem-endpoint:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `elasticfilesystem-endpoint` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/efs/latest/ug/efs-networking-policy-examples.html (lines 247-258 of its Markdown twin https://docs.aws.amazon.com/efs/latest/ug/efs-networking-policy-examples.md, retrieved 2026-12-23, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyEndpointAccess",
            "Effect": "Deny",
            "Principal": "*",
            "Action": "elasticfilesystem-endpoint:*",
            "Resource": "arn:aws:elasticfilesystem:us-east-1:111122223333:file-system/fs-0123456789abcdef0"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `elasticfilesystem-endpoint:ClientMount` | Grants permission to allow an NFS client read-access to a file system using an endpoint | Read | file-system\* | `aws:ResourceTag/${TagKey}`, `elasticfilesystem:AccessedViaMountTarget`, `elasticfilesystem:AccessedViaRegionalEndpoint`, `elasticfilesystem:AccessPointArn` |
| `elasticfilesystem-endpoint:ClientRootAccess` | Grants permission to allow an NFS client root-access to a file system using an endpoint | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `elasticfilesystem:AccessedViaMountTarget`, `elasticfilesystem:AccessedViaRegionalEndpoint`, `elasticfilesystem:AccessPointArn` |
| `elasticfilesystem-endpoint:ClientWrite` | Grants permission to allow an NFS client write-access to a file system using an endpoint | Write | file-system\* | `aws:ResourceTag/${TagKey}`, `elasticfilesystem:AccessedViaMountTarget`, `elasticfilesystem:AccessedViaRegionalEndpoint`, `elasticfilesystem:AccessPointArn` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-point` | `arn:${Partition}:elasticfilesystem:${Region}:${Account}:access-point/${AccessPointId}` | `aws:ResourceTag/${TagKey}` |
| `file-system` | `arn:${Partition}:elasticfilesystem:${Region}:${Account}:file-system/${FileSystemId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `elasticfilesystem:AccessPointArn` | Filters access by the ARN of the access point used to mount the file system | ARN |
| `elasticfilesystem:AccessedViaMountTarget` | Filters access by whether the file system is accessed via mount targets | Bool |
| `elasticfilesystem:AccessedViaRegionalEndpoint` | Filters access by whether the file system is accessed via an endpoint | Bool |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticfilesystem-endpoint.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/efs/latest/ug/efs-networking-policy-examples.html (retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/efs/latest/ug/efs-networking-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
