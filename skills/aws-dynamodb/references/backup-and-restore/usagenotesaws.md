---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html
---

# Usage note differences between on-demand backups managed by AWS Backup and DynamoDB

## Signature / Usage

This section describes the technical differences between on-demand backups managed by AWS Backup and DynamoDB.

AWS Backup has some different workflows and behaviors than DynamoDB. These include:

**Encryption** - Backups created with the AWS Backup plan are stored in an encrypted vault with a key that is managed by the AWS Backup service. The vault has access control policies for additional security.

**Backup ARN** - The backup files created by AWS Backup will now have an AWS Backup ARN, which could impact the user permission model. Backup resource names (ARNs) will change from `arn:aws:dynamodb` to `arn:aws:backup`.

**Deleting backups** - Backups that are created with AWS Backup can only be deleted from the AWS Backup vault. You will not be able to delete AWS Backup files from the DynamoDB console.

**Billing** - Backups of DynamoDB tables with AWS Backup features are billed from AWS Backup.

**IAM roles** - If you're managing access through IAM roles, you will also need to configure a new IAM role with these new permissions:

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
"dynamodb:StartAwsBackupJob", 
"dynamodb:RestoreTableFromAwsBackup"
```

`dynamodb:StartAwsBackupJob` is needed for a successful backup with AWS Backup features, and `dynamodb:RestoreTableFromAwsBackup` is needed to restore from a backup made with AWS Backup features.

To see these permissions in a complete IAM policy, see Example 8 in [Using IAM](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_IAM.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Images and the "Topics" link lists of the source are not reproduced.
- Omitted: the source's sentence that backups made with AWS Backup, "Unlike DynamoDB backups", are "not instantaneous", because the CreateBackup API reference (https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateBackup.html, retrieved 2026-12-08) states that DynamoDB on-demand backups are created asynchronously and "become available for restore within minutes".

## Related

- [Using AWS Backup with DynamoDB](./backuprestore-howitworksaws.md)
- [Using IAM with DynamoDB backup and restore](./backuprestore-iam.md)
- [Creating backups of DynamoDB tables with AWS Backup](./createbackupaws.md)
- [backup-and-restore](./README.md)
