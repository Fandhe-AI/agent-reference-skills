---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/pointintimerecovery_restores.html
---

# Restore a table in DynamoDB

## Signature / Usage

You can restore a DynamoDB table from your PITR backup or your on-demand backups using the AWS Management Console, the AWS Command Line Interface (AWS CLI), or the DynamoDB API. The recovery process restores to a new DynamoDB table.

### Restoring a table using point-in-time recovery

You can restore your table to any point in time within the recovery window, between `EarliestRestorableDateTime` and `LatestRestorableDateTime`.

> [!IMPORTANT]
> If you disable point-in-time recovery and later enable it on a table, you reset the start time for which you can recover that table. As a result, you can only immediately restore that table using the `LatestRestorableDateTime`.

When you restore using point-in-time recovery, DynamoDB restores your table data to the state based on the selected date and time (day:hour:minute:second) to a new table. You restore a table without consuming any provisioned throughput on the table. You can do a full table restore using point-in-time recovery, or you can configure the destination table settings. You can change the following table settings on the restored table:

- Global secondary indexes (GSIs)
- Local secondary indexes (LSIs)
- Billing mode
- Provisioned read and write capacity
- Encryption settings

Adapted (not in the official docs): the source note states that the restored table gets the settings (capacity, indexes, encryption) from the restore point; the `RestoreTableToPointInTime` API definition says the current settings of the source table are used, so the note below is corrected.

> [!IMPORTANT]
> When you do a full table restore with point-in-time recovery, the restored table uses the source table's current settings at the time you run the restore, not the settings it had at the selected restore point. For example, if the table's provisioned throughput was lowered to 50 read capacity units and 50 write capacity units after the selected time, the restored table is created with 50 and 50, not with the values from that earlier time.

You can also restore your DynamoDB table data across AWS Regions such that the restored table is created in a different Region from where the source table resides. You can do cross-Region restores between AWS commercial Regions, AWS China Regions, and AWS GovCloud (US). You pay only for the data you transfer out of the source Region and for restoring to a new table in the destination Region.

> [!NOTE]
> Cross-Region restore isn't supported if the source or destination Region is Asia Pacific (Hong Kong) or Middle East (Bahrain).

Restores can be faster and more cost-efficient if you exclude some or all indexes from being created on the restored table. You must manually set the following on the restored table:

- Auto scaling policies
- AWS Identity and Access Management policies
- Amazon CloudWatch Events metrics and alarms
- CloudWatch Contributor Insights settings
- Tags
- Stream settings
- Time to Live (TTL) settings
- Deletion protection settings
- Point-in-time recovery settings

The time it takes you to restore a table varies based on multiple factors and isn't always correlated with the size of the table.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html

```
aws dynamodb restore-table-to-point-in-time \
    --source-table-name Music \
    --target-table-name MusicMinutesAgo \
    --use-latest-restorable-time
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/pointintimerecovery_restores.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/pointintimerecovery_restores.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html (retrieved 2026-12-02): the `aws dynamodb restore-table-to-point-in-time` command that restores a table using point-in-time recovery.
- Corrected from the official docs: the source's note about the restored table getting the throughput of the restore point does not match the `RestoreTableToPointInTime` API definition, which uses the source table's current capacity, indexes and encryption unless overridden (https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableToPointInTime.html, retrieved 2026-12-02).
- Cross-Region restore is not supported if the source or destination Region is Asia Pacific (Hong Kong) or Middle East (Bahrain).
- Corrected from the official docs: the source says "any point in time up till the `EarliestRestoreableDateTime`", which reads as restoring to times before the oldest restorable time and misspells the field. The API returns `EarliestRestorableDateTime` and `LatestRestorableDateTime`, and only times between them are valid (see pointintimerecovery-howitworks.md of this category and https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html, retrieved 2026-12-02).

## Related

- [Restoring a DynamoDB table to a point in time](./pointintimerecovery-tutorial.md)
- [Enable point-in-time recovery in DynamoDB](./pointintimerecovery-howitworks.md)
- [Restoring a DynamoDB table from a backup](./restore-tutorial.md)
- [backup-and-restore](./README.md)
