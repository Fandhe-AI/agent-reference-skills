---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Delete.Tutorial.html
---

# Deleting a DynamoDB table backup

## Signature / Usage

This section describes how to use the AWS Management Console or the AWS Command Line Interface (AWS CLI) to delete an Amazon DynamoDB table backup.

> [!NOTE]
> If you want to use the AWS CLI, you have to configure it first. For more information, see [Using the AWS CLI](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html#Tools.CLI).

### Deleting a table backup (console)

The following procedure shows how to use the console to delete the `MusicBackup` that is created in the [Backing up a DynamoDB table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Backup.Tutorial.html) tutorial.

**To delete a backup**

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Backups**.

1. In the list of backups, choose `MusicBackup`.

1. Choose **Delete**. Confirm that you want to delete the backup by typing **delete** and choosing **Delete**.

### Deleting a table backup (AWS CLI)

The following example deletes a backup for an existing table `Music` table using the AWS CLI.

```
aws dynamodb delete-backup \
--backup-arn arn:aws:dynamodb:us-east-1:123456789012:table/Music/backup/01489602797149-73d8d5bc
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Delete.Tutorial.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Delete.Tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `aws dynamodb delete-backup` command and the console **Delete** action delete the backup that they name; run them only against the backup of this walkthrough and keep the `--backup-arn` argument as written.
- The console screenshot and the "Topics" list of the source are not reproduced. The account ID `123456789012` and the backup ARN are the placeholders of the source.

## Related

- [Backing up a DynamoDB table](./backup-tutorial.md)
- [Restoring a DynamoDB table from a backup](./restore-tutorial.md)
- [backup-and-restore](./README.md)
