---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-storage.html
---

# AWS Backup storage IAM actions, resources and condition keys (`backup-storage`)

## Signature / Usage

Use `backup-storage:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `backup-storage` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/aws-backup/latest/devguide/create-a-vault.html (lines 25-57 of its Markdown twin https://docs.aws.amazon.com/aws-backup/latest/devguide/create-a-vault.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 5 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowKMSOperations",
      "Effect": "Allow",
      "Action": [
        "kms:CreateGrant",
        "kms:DescribeKey",
        "kms:RetireGrant",
        "kms:Decrypt",
        "kms:GenerateDataKey"
      ],
      "Resource": "arn:aws:kms:us-east-1:444455556666:key/1234abcd-12ab-34cd-56ef-1234567890ab"
    },
    {
      "Sid": "AllowCreateBackupVault",
      "Effect": "Allow",
      "Action": [
        "backup:CreateBackupVault"
      ],
      "Resource": "arn:aws:backup:us-east-1:444455556666:backup-vault:*"
    },
    {
      "Sid": "AllowMountCapsule",
      "Effect": "Allow",
      "Action": [
        "backup-storage:MountCapsule"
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
| `backup-storage:CommitBackupJob` | Grants permission to commit backup job | Write | not listed | not listed |
| `backup-storage:DeleteChunk` | Grants permission to delete a chunk from a backup job | Write | not listed | not listed |
| `backup-storage:DeleteObject` | Grants permission to delete an object from a backup job | Write | not listed | not listed |
| `backup-storage:DeleteObjects` | Grants permission to delete objects | Write | not listed | not listed |
| `backup-storage:DescribeBackupJob` | Grants permission to describe backup job | Write | not listed | not listed |
| `backup-storage:GetBaseBackup` | Grants permission to get base backup | Write | not listed | not listed |
| `backup-storage:GetChunk` | Grants permission to get data from a recovery point for a restore job | Write | not listed | not listed |
| `backup-storage:GetChunks` | Grants permission to get multiple chunks of data from a recovery point for a restore job | Write | not listed | not listed |
| `backup-storage:GetIncrementalBaseBackup` | Grants permission to get incremental base backup | Write | not listed | not listed |
| `backup-storage:GetObjectMetadata` | Grants permission to get metadata from a recovery point for a restore job | Write | not listed | not listed |
| `backup-storage:ListChunks` | Grants permission to list data from a recovery point for a restore job | Write | not listed | not listed |
| `backup-storage:ListInProcessChunks` | Grants permission to list the chunks uploaded so far for an in-progress backup job | Write | not listed | not listed |
| `backup-storage:ListInProcessObjects` | Grants permission to list the objects uploaded so far for an in-progress backup job | Write | not listed | not listed |
| `backup-storage:ListObjects` | Grants permission to list data from a recovery point for a restore job | Write | not listed | not listed |
| `backup-storage:MountCapsule` | Associates a KMS key to a backup vault | Write | not listed | not listed |
| `backup-storage:NotifyObjectComplete` | Grants permission to mark an uploaded data as completed for a backup job | Write | not listed | not listed |
| `backup-storage:PutChunk` | Grants permission to upload data to an AWS Backup-managed recovery point for a backup job | Write | not listed | not listed |
| `backup-storage:PutChunks` | Grants permission to upload multiple chunks of data to an AWS Backup-managed recovery point for a backup job | Write | not listed | not listed |
| `backup-storage:PutObject` | Grants permission to put object | Write | not listed | not listed |
| `backup-storage:StartObject` | Grants permission to upload data to an AWS Backup-managed recovery point for a backup job | Write | not listed | not listed |
| `backup-storage:UpdateObjectComplete` | Grants permission to update object complete | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-storage.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/aws-backup/latest/devguide/create-a-vault.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/aws-backup/latest/devguide/create-a-vault.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 25-57 the Markdown twin wraps 5 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
