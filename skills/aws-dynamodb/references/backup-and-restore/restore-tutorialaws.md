---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Restore.TutorialAWS.html
---

# Restoring a backup of a DynamoDB table from AWS Backup

## Signature / Usage

This section describes how to restore a backup of a DynamoDB table from AWS Backup.

### Restoring a DynamoDB table from AWS Backup

To restore your DynamoDB tables from AWS Backup, follow these steps:

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/)

1. In the navigation pane on the left side of the console, choose **Tables.**

1. Choose the **Backups** tab.

1. Select the check box next to the previous backup that you want to restore from.

1. Choose **Restore**. You will be taken to the **Restore table from backup** screen.

1. Enter the name for the newly restored table, the encryption that this new table will have, the key you want the restore to be encryped with, and other options.

1. When you're finished, choose **Restore.**

### Restoring a DynamoDB table to another Region or account

To restore a DynamoDB table to another Region or account, you will first need to copy the backup to that new Region or account. In order to copy to another account, that account must first grant you permission. After you have copied your DynamoDB backup to the new Region or account, it can be restored with the process in the previous section.

### Deleting a backup of a DynamoDB table with AWS Backup

This section describes how to delete a backup of a DynamoDB table with AWS Backup.

A DynamoDB backup created through AWS Backup features is stored in an AWS Backup vault.

In order to delete this kind of backup, do the following:

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Backups**.

1. On the screen that follows, choose **Continue to AWS Backup**.

   The AWS Backup console opens. For more information about deleting backups in the AWS Backup console, see [Deleting backups](https://docs.aws.amazon.com/aws-backup/latest/devguide/deleting-backups.html) in the AWS Backup Developer Guide.

   For more information about AWS Backup see [Backup and recovery using AWS Backup](https://docs.aws.amazon.com/prescriptive-guidance/latest/backup-recovery/aws-backup.html) in the *AWS Prescriptive Guidance*.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
"dynamodb:StartAwsBackupJob", 
"dynamodb:RestoreTableFromAwsBackup"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Restore.TutorialAWS.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Restore.TutorialAWS.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Delete.TutorialAWS.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Delete.TutorialAWS.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Deleting a backup of a DynamoDB table with AWS Backup" (decision 2026-12-02).
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html (retrieved 2026-12-02): `dynamodb:RestoreTableFromAwsBackup`, which a restore from AWS Backup needs.
- Images and the "Topics" link lists of the source are not reproduced.

## Related

- [Creating backups of DynamoDB tables with AWS Backup](./createbackupaws.md)
- [Copying a backup of a DynamoDB table with AWS Backup](./crossregionaccountcopyaws.md)
- [Usage note differences between on-demand backups managed by AWS Backup and DynamoDB](./usagenotesaws.md)
- [backup-and-restore](./README.md)
