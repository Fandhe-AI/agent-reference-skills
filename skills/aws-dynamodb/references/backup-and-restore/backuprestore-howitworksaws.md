---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_HowItWorksAWS.html
---

# Using AWS Backup with DynamoDB

## Signature / Usage

Amazon DynamoDB can help you meet regulatory compliance and business continuity requirements through enhanced backup features in AWS Backup. AWS Backup is a fully managed data protection service that makes it easy to centralize and automate backups across AWS services, in the cloud, and on premises. Using this service, you can configure backup policies and monitor activity for your AWS resources in one place. To use AWS Backup, you must affirmatively [opt-in](https://docs.aws.amazon.com/aws-backup/latest/devguide/service-opt-in.html). Opt-in choices apply to the specific account and AWS Region, so you might have to opt in to multiple Regions using the same account. For more information, see the [AWS Backup Developer Guide](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html).

AWS Backup natively integrates with Amazon DynamoDB. You can use AWS Backup to schedule, copy, tag, and manage the lifecycle of your DynamoDB backups automatically, and to store them as incremental backups. You can continue to view and restore these backups from the DynamoDB console. You can use the DynamoDB console, API, and AWS Command Line Interface (AWS CLI) to enable automatic backups for your DynamoDB tables.

**Note**
Any backups made through DynamoDB will remain unchanged. You will still be able to create backups through the current DynamoDB workflow.

Enhanced backup features available through AWS Backup include:

**Scheduled backups** - You can set up regularly scheduled backups of your DynamoDB tables using backup plans.

**Incremental backups** - After an initial full backup, each backup stores only the data that changed since the previous backup. Copies to other Regions and accounts are also incremental. For more information about incremental backups, see [Backing up and restoring DynamoDB tables with AWS Backup: How it works](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GettingStartedBackupsAWS.html).

**Cross-account and cross-Region copying** - You can automatically copy your backups to another backup vault in a different AWS Region or account, which allows you to support your data protection requirements.

**Cold storage tiering** - You can configure your backups to implement life cycle rules to delete or transition backups to colder storage. This can help you optimize your backup costs.

**Tags** - You can automatically tag your backups for billing and cost allocation purposes.

**Encryption** – DynamoDB on-demand backups managed through AWS Backup are now stored in the AWS Backup vault. This allows you to encrypt and secure your backups by using an AWS KMS key that is independent from your DynamoDB table encryption key.

**Audit backups** – You can use AWS Backup Audit Manager to audit the compliance of your AWS Backup policies and to find backup activity and resources that are not yet compliant with the controls that you defined. You can also use it to automatically generate an audit trail of daily and on-demand reports for your backup governance purposes.

**Secure backups using the WORM model** – You can use AWS Backup Vault Lock to enable a write-once-read-many (WORM) setting for your backups. With AWS Backup Vault Lock, you can add an additional layer of defense that protects backups from inadvertent or malicious delete operations, changes to backup recovery periods, and updates to lifecycle settings. To learn more, see [AWS Backup Vault Lock](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html).

These enhanced backup features are available in all AWS Regions. To learn more about these features, see the [AWS Backup Developer Guide](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
"dynamodb:StartAwsBackupJob", 
"dynamodb:RestoreTableFromAwsBackup"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_HowItWorksAWS.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_HowItWorksAWS.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html (retrieved 2026-12-02): the IAM permissions that DynamoDB needs for backups and restores managed by AWS Backup.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "**Secure backups using the WORM model **"; the space just inside the closing emphasis marker was removed (MD037).
- Images and the "Topics" link lists of the source are not reproduced.

## Related

- [Backing up and restoring DynamoDB tables with AWS Backup: How it works](./gettingstartedbackupsaws.md)
- [Creating backups of DynamoDB tables with AWS Backup](./createbackupaws.md)
- [Copying a backup of a DynamoDB table with AWS Backup](./crossregionaccountcopyaws.md)
- [Restoring a backup of a DynamoDB table from AWS Backup](./restore-tutorialaws.md)
- [Usage note differences between on-demand backups managed by AWS Backup and DynamoDB](./usagenotesaws.md)
- [backup-and-restore](./README.md)
