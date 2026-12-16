---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html
---

# AWS CloudHSM IAM actions, resources and condition keys (`cloudhsm`)

## Signature / Usage

Use `cloudhsm:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudhsm` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cloudhsm/latest/userguide/identity-access-management.html (lines 126-137 of its Markdown twin https://docs.aws.amazon.com/cloudhsm/latest/userguide/identity-access-management.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": {
      "Effect": "Allow",
      "Action": [
         "cloudhsm:DescribeClusters",
         "cloudhsm:DescribeBackups",
         "cloudhsm:ListTags"
      ],
      "Resource": "*"
   }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudhsm:CopyBackupToRegion` | Grants permission to create a copy of a backup in the specified region | Write | backup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudhsm:CreateCluster` | Grants permission to create a new AWS CloudHSM cluster | Write | backup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudhsm:CreateHsm` | Grants permission to create a new hardware security module (HSM) in the specified AWS CloudHSM cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:DeleteBackup` | Grants permission to delete the specified CloudHSM backup | Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:DeleteCluster` | Grants permission to delete the specified AWS CloudHSM cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:DeleteHsm` | Grants permission to delete the specified HSM | Write | not listed | not listed |
| `cloudhsm:DeleteResourcePolicy` | Grants permission to delete the policy attached to CloudHSM resources | Permissions management, Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:DescribeBackups` | Grants permission to get information about backups of AWS CloudHSM clusters | Read | not listed | not listed |
| `cloudhsm:DescribeClusters` | Grants permission to get information about AWS CloudHSM clusters | Read | not listed | not listed |
| `cloudhsm:GetResourcePolicy` | Grants permission to get information about the policy attached to a AWS CloudHSM resource | Read | backup\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:InitializeCluster` | Grants permission to claim an AWS CloudHSM cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:ListTags` | Grants permission to get a list of tags for the specified AWS CloudHSM cluster | Read | backup, cluster | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:ModifyBackupAttributes` | Grants permission to modify attributes for an AWS CloudHSM backup | Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:ModifyCluster` | Grants permission to modify AWS CloudHSM cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:PutResourcePolicy` | Grants permission to attach a policy to an AWS CloudHSM resource | Permissions management, Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:RestoreBackup` | Grants permission to restore the specified CloudHSM backup | Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `cloudhsm:TagResource` | Grants permission to add or overwrite one or more tags for the specified AWS CloudHSM cluster | Tagging, Write | backup, cluster | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudhsm:UntagResource` | Grants permission to remove the specified tag or tags from the specified AWS CloudHSM cluster | Tagging, Write | backup, cluster | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `backup` | `arn:${Partition}:cloudhsm:${Region}:${Account}:backup/${CloudHsmBackupInstanceName}` | `aws:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:cloudhsm:${Region}:${Account}:cluster/${CloudHsmClusterInstanceName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateHsm` | `cloudhsm` | `cloudhsm:CreateHsm`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateNetworkInterface`, `ec2:CreateSecurityGroup`, `ec2:DeleteNetworkInterface`, `ec2:DescribeNetworkInterfaces`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:RevokeSecurityGroupEgress` |
| `DeleteHsm` | `cloudhsm` | `cloudhsm:DeleteHsm`, `ec2:DeleteNetworkInterface` |
| `CopyBackupToRegion` | `cloudhsmv2` | `cloudhsm:CopyBackupToRegion`, `cloudhsm:TagResource`, `cloudhsm:UntagResource` |
| `CreateCluster` | `cloudhsmv2` | `cloudhsm:CreateCluster`, `cloudhsm:TagResource`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateSecurityGroup`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:RevokeSecurityGroupEgress` |
| `CreateHsm` | `cloudhsmv2` | `cloudhsm:CreateHsm`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateNetworkInterface`, `ec2:CreateSecurityGroup`, `ec2:DeleteNetworkInterface`, `ec2:DescribeNetworkInterfaces`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:RevokeSecurityGroupEgress` |
| `DeleteBackup` | `cloudhsmv2` | `cloudhsm:DeleteBackup` |
| `DeleteCluster` | `cloudhsmv2` | `cloudhsm:DeleteCluster` |
| `DeleteHsm` | `cloudhsmv2` | `cloudhsm:DeleteHsm`, `ec2:DeleteNetworkInterface` |
| `DeleteResourcePolicy` | `cloudhsmv2` | `cloudhsm:DeleteResourcePolicy` |
| `DescribeBackups` | `cloudhsmv2` | `cloudhsm:DescribeBackups` |
| `DescribeClusters` | `cloudhsmv2` | `cloudhsm:DescribeClusters` |
| `GetResourcePolicy` | `cloudhsmv2` | `cloudhsm:GetResourcePolicy` |
| `InitializeCluster` | `cloudhsmv2` | `cloudhsm:InitializeCluster` |
| `ListTags` | `cloudhsmv2` | `cloudhsm:ListTags` |
| `ModifyBackupAttributes` | `cloudhsmv2` | `cloudhsm:ModifyBackupAttributes` |
| `ModifyCluster` | `cloudhsmv2` | `cloudhsm:ModifyCluster` |
| `PutResourcePolicy` | `cloudhsmv2` | `cloudhsm:PutResourcePolicy` |
| `RestoreBackup` | `cloudhsmv2` | `cloudhsm:RestoreBackup` |
| `TagResource` | `cloudhsmv2` | `cloudhsm:TagResource` |
| `UntagResource` | `cloudhsmv2` | `cloudhsm:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cloudhsm/latest/userguide/identity-access-management.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cloudhsm/latest/userguide/identity-access-management.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
