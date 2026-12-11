---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CreateBackupAWS.html
---

# Creating backups of DynamoDB tables with AWS Backup

## Signature / Usage

This section describes how to turn on AWS Backup to create on-demand and scheduled backups from your DynamoDB tables.

### Turning on AWS Backup features

You must turn on AWS Backup to use it with DynamoDB.

To turn on AWS Backup, go through the following steps:

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Backups**.

1. In the Backup Settings window, choose **Turn on**.

1. A confirmation screen will appear. Choose **Turn on features**.

 AWS Backup features are now available for your DynamoDB tables.

If you choose to turn off AWS Backup features after they’ve been turned on, follow these steps:

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Backups**.

1. In the Backup Settings window, choose **Turn off**.

1. A confirmation screen will appear. Choose **Turn off features**.

 If you can’t turn the AWS Backup features on or off, your AWS admin might need to perform those actions.

### On-demand backups

To create an on-demand backup of a DynamoDB table, follow these steps:

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Backups**.

1. Choose **Create backup**.

1. From the dropdown menu that appears, choose **Create an on-demand backup**.

1. To create a backup managed by AWS Backup with warm storage and other basic features, choose **Default Settings.** To create a backup that can be transitioned to cold storage, or to create a backup with DynamoDB features instead of AWS Backup, choose **Customize settings**.

   If you want to create this backup with previous DynamoDB features instead, choose **Customize settings** and then choose **Backup with DynamoDB**.

1. When you have completed the settings, choose **Create backup.**

### Scheduled backups

To schedule a backup, follow these steps.

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Backups**.

1. From the dropdown menu that appears, choose **Schedule backups with AWS Backup**.

1. You will be taken to AWS Backup to create a backup plan.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
"dynamodb:StartAwsBackupJob", 
"dynamodb:RestoreTableFromAwsBackup"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CreateBackupAWS.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CreateBackupAWS.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsageNotesAWS.html (retrieved 2026-12-02): `dynamodb:StartAwsBackupJob`, which a backup with AWS Backup features needs.
- Images and the "Topics" link lists of the source are not reproduced.

## Related

- [Using AWS Backup with DynamoDB](./backuprestore-howitworksaws.md)
- [Copying a backup of a DynamoDB table with AWS Backup](./crossregionaccountcopyaws.md)
- [Restoring a backup of a DynamoDB table from AWS Backup](./restore-tutorialaws.md)
- [backup-and-restore](./README.md)
