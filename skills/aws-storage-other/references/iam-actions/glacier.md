---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glacier.html
---

# Amazon S3 Glacier IAM actions, resources and condition keys (`glacier`)

## Signature / Usage

Use `glacier:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `glacier` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonglacier/latest/dev/security_iam_id-based-policy-examples.html (lines 81-92 of its Markdown twin https://docs.aws.amazon.com/amazonglacier/latest/dev/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
         {
               "Version":"2012-10-17",
               "Statement": [
                  {
                     "Action": [
                     "glacier:ListVaults"     
                     ],
                     "Effect": "Allow",
                     "Resource": "*"
                  }
               ]
            }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `glacier:AbortMultipartUpload` | Grants permission to abort a multipart upload identified by the upload ID | Write | vault\* | not listed |
| `glacier:AbortVaultLock` | Grants permission to abort the vault locking process if the vault lock is not in the Locked state | Permissions management, Write | vault\* | not listed |
| `glacier:AddTagsToVault` | Grants permission to add the specified tags to a vault | Tagging, Write | vault\* | not listed |
| `glacier:CompleteMultipartUpload` | Grants permission to complete a multipart upload process | Write | vault\* | not listed |
| `glacier:CompleteVaultLock` | Grants permission to complete the vault locking process | Permissions management, Write | vault\* | not listed |
| `glacier:CreateVault` | Grants permission to create a new vault with the specified name | Write | vault\* | not listed |
| `glacier:DeleteArchive` | Grants permission to delete an archive from a vault | Write | vault\* | `glacier:ArchiveAgeInDays` |
| `glacier:DeleteVault` | Grants permission to delete a vault | Write | vault\* | not listed |
| `glacier:DeleteVaultAccessPolicy` | Grants permission to delete the access policy associated with the specified vault | Permissions management, Write | vault\* | not listed |
| `glacier:DeleteVaultNotifications` | Grants permission to delete the notification configuration set for a vault | Write | vault\* | not listed |
| `glacier:DescribeJob` | Grants permission to get information about a job previously initiated | Read | vault\* | not listed |
| `glacier:DescribeVault` | Grants permission to get information about a vault | Read | vault\* | not listed |
| `glacier:GetDataRetrievalPolicy` | Grants permission to get the data retrieval policy | Read | not listed | not listed |
| `glacier:GetJobOutput` | Grants permission to download the output of the job specified | Read | vault\* | not listed |
| `glacier:GetVaultAccessPolicy` | Grants permission to retrieve the access-policy subresource set on the vault | Read | vault\* | not listed |
| `glacier:GetVaultLock` | Grants permission to retrieve attributes from the lock-policy subresource set on the specified vault | Read | vault\* | not listed |
| `glacier:GetVaultNotifications` | Grants permission to retrieve the notification-configuration subresource set on the vault | Read | vault\* | not listed |
| `glacier:InitiateJob` | Grants permission to initiate a job of the specified type | Write | vault\* | `glacier:ArchiveAgeInDays` |
| `glacier:InitiateMultipartUpload` | Grants permission to initiate a multipart upload | Write | vault\* | not listed |
| `glacier:InitiateVaultLock` | Grants permission to initiate the vault locking process | Permissions management, Write | vault\* | not listed |
| `glacier:ListJobs` | Grants permission to list jobs for a vault that are in-progress and jobs that have recently finished | List | vault\* | not listed |
| `glacier:ListMultipartUploads` | Grants permission to list in-progress multipart uploads for the specified vault | List | vault\* | not listed |
| `glacier:ListParts` | Grants permission to list the parts of an archive that have been uploaded in a specific multipart upload | List | vault\* | not listed |
| `glacier:ListProvisionedCapacity` | Grants permission to list the provisioned capacity for the specified AWS account | List | not listed | not listed |
| `glacier:ListTagsForVault` | Grants permission to list all the tags attached to a vault | List | vault\* | not listed |
| `glacier:ListVaults` | Grants permission to list all vaults | List | not listed | not listed |
| `glacier:PurchaseProvisionedCapacity` | Grants permission to purchases a provisioned capacity unit for an AWS account | Write | not listed | not listed |
| `glacier:RemoveTagsFromVault` | Grants permission to remove one or more tags from the set of tags attached to a vault | Tagging, Write | vault\* | not listed |
| `glacier:SetDataRetrievalPolicy` | Grants permission to set and then enacts a data retrieval policy in the region specified in the PUT request | Permissions management, Write | not listed | not listed |
| `glacier:SetVaultAccessPolicy` | Grants permission to configure an access policy for a vault; will overwrite an existing policy | Permissions management, Write | vault\* | not listed |
| `glacier:SetVaultNotifications` | Grants permission to configure vault notifications | Write | vault\* | not listed |
| `glacier:UploadArchive` | Grants permission to upload an archive to a vault | Write | vault\* | not listed |
| `glacier:UploadMultipartPart` | Grants permission to upload a part of an archive | Write | vault\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `vault` | `arn:${Partition}:glacier:${Region}:${Account}:vaults/${VaultName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `glacier:ArchiveAgeInDays` | Filters access by how long an archive has been stored in the vault, in days | String |
| `glacier:ResourceTag/` | Filters access by a customer-defined tag | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AbortMultipartUpload` | not listed | `glacier:AbortMultipartUpload` |
| `AbortVaultLock` | not listed | `glacier:AbortVaultLock` |
| `AddTagsToVault` | not listed | `glacier:AddTagsToVault` |
| `CompleteMultipartUpload` | not listed | `glacier:CompleteMultipartUpload` |
| `CompleteVaultLock` | not listed | `glacier:CompleteVaultLock` |
| `CreateVault` | not listed | `glacier:CreateVault` |
| `DeleteArchive` | not listed | `glacier:DeleteArchive` |
| `DeleteVault` | not listed | `glacier:DeleteVault` |
| `DeleteVaultAccessPolicy` | not listed | `glacier:DeleteVaultAccessPolicy` |
| `DeleteVaultNotifications` | not listed | `glacier:DeleteVaultNotifications` |
| `DescribeJob` | not listed | `glacier:DescribeJob` |
| `DescribeVault` | not listed | `glacier:DescribeVault` |
| `GetDataRetrievalPolicy` | not listed | `glacier:GetDataRetrievalPolicy` |
| `GetJobOutput` | not listed | `glacier:GetJobOutput` |
| `GetVaultAccessPolicy` | not listed | `glacier:GetVaultAccessPolicy` |
| `GetVaultLock` | not listed | `glacier:GetVaultLock` |
| `GetVaultNotifications` | not listed | `glacier:GetVaultNotifications` |
| `InitiateJob` | not listed | `glacier:GetJobOutput`, `glacier:InitiateJob` |
| `InitiateMultipartUpload` | not listed | `glacier:InitiateMultipartUpload` |
| `InitiateVaultLock` | not listed | `glacier:InitiateVaultLock` |
| `ListJobs` | not listed | `glacier:ListJobs` |
| `ListMultipartUploads` | not listed | `glacier:ListMultipartUploads` |
| `ListParts` | not listed | `glacier:ListParts` |
| `ListProvisionedCapacity` | not listed | `glacier:ListProvisionedCapacity` |
| `ListTagsForVault` | not listed | `glacier:ListTagsForVault` |
| `ListVaults` | not listed | `glacier:ListVaults` |
| `PurchaseProvisionedCapacity` | not listed | `glacier:PurchaseProvisionedCapacity` |
| `RemoveTagsFromVault` | not listed | `glacier:RemoveTagsFromVault` |
| `SetDataRetrievalPolicy` | not listed | `glacier:SetDataRetrievalPolicy` |
| `SetVaultAccessPolicy` | not listed | `glacier:SetVaultAccessPolicy` |
| `SetVaultNotifications` | not listed | `glacier:SetVaultNotifications` |
| `UploadArchive` | not listed | `glacier:UploadArchive` |
| `UploadMultipartPart` | not listed | `glacier:UploadMultipartPart` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glacier.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonglacier/latest/dev/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/amazonglacier/latest/dev/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
