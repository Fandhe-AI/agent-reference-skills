---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-table-restore.html
---

# Recovery by initiating a table restore

## Signature / Usage

With PITR, you can restore a table to any specific second in the PITR recovery window. The PITR recovery window begins when PITR is enabled and holds up to 35 days of history. You can also configure it for a shorter duration.

Consider the following when you initiate a full PITR table restore:
- The restore creates a new table. A table restore action does not operate in-place on top of the original table. For in-place options, see [Recovery by rolling back unwanted writes in-place](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-inplace-rollback.html).
- You can restore to a new table in the same Region or to a different Region. Restoring to a different Region incurs data transfer charges.
- You can restore the table with or without secondary indexes. Restoring without secondary indexes can be faster and more cost efficient.
- The restore can take several hours to complete. Restore time varies based on multiple factors and doesn't always correlate with table size.

After the PITR table restore, you can put the new table into service as a full replacement for the original. You can also compare it to the original table to find differences. For a simpler approach, see [Recovery by rolling back unwanted writes in-place](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-inplace-rollback.html).

Consider the following when you put a restored table into service:
- For infrastructure as code environments (AWS CloudFormation, AWS Cloud Development Kit (AWS CDK), Terraform), adopt the restored table into your IaC environment to bring it under management.
- Update client connections to refer to the new table by its new name.
- Re-add stream settings if they were on the original. The DynamoDB stream name includes the time of stream creation, so the new stream has a different name than the old stream. Update any references to the old stream name in IAM or in downstream consumer code.
- Re-enable PITR on the new table if it was on the original.
- Re-enable deletion protection on the new table if it was on the original.
- Re-add tags to the new table if tags were on the original.
- Re-add the resource-based policies on the new table if RBPs were on the original.
- Update any cross-account access IAM policies that reference the original table.
- Adjust the auto scaling settings on the new table.
- Set the TTL attribute on the new table if TTL was on the original.
- Adjust the table class on the new table if the original had a custom table class.
- Review the warm throughput settings on the new table and raise the read and write values if necessary.
- Add replicas for the new table to match the original table if it was a global table.
- Delete the original table after the restored table has been fully configured and put into service.

If restoring an MRSC global table, the newly restored table cannot be made into an MRSC table because only empty tables can be made into MRSC tables. One solution is to restore the table and then copy the data from the restored table into an empty MRSC table.

### Best practices for PITR recovery in DynamoDB

The following are the best practices for using point-in-time recovery (PITR) to return a table to a previous state.

Use these best practices if you notice mistaken writes to your table that you want to reverse. You can either restore the full table from a point in time, or roll back specific unwanted writes in-place.

### Recovery by rolling back unwanted writes in-place

To keep the original table in service, you can roll back unwanted writes directly rather than restoring a full table. You can roll back all the writes or only those writes that you identify as mistakes.

Before you begin, make sure that PITR is enabled on the table and that the time period of the unwanted writes falls within the PITR recovery window.

This approach uses the incremental export to Amazon Simple Storage Service (Amazon S3) feature. An incremental export writes the changed items to Amazon S3. The export includes each item's old and new images. The time period can be as short as 15 minutes or as long as 24 hours. The time period must be contained within the PITR recovery window.

**To roll back unwanted writes**

1. Perform an incremental export to Amazon S3. Specify the time period during which the erroneous writes were happening to the table. Select an export view of "new and old images". If the time period exceeds 24 hours, do multiple incremental export jobs that together cover the full time period exactly.

1. Drive a bulk job off the Amazon S3 data to reverse the changes listed in the export by writing the old item value back. Optionally apply a transformation to control exactly what gets undone and how (such as to correct minor mistakes on the items).

To drive this bulk job, you can use the open-source Bulk Executor for DynamoDB. For more information about the tool, see [Introducing open source Bulk Executor for Amazon DynamoDB](https://aws.amazon.com/blogs/database/introducing-open-source-bulk-executor-for-amazon-dynamodb/) on the AWS Database Blog. For a step-by-step example of rolling back unwanted writes with this approach, see [Recover from accidental DynamoDB changes using Bulk Executor](https://aws.amazon.com/blogs/database/recover-from-accidental-dynamodb-changes-using-bulk-executor/) on the AWS Database Blog. Bulk Executor is open source and does not include any official support.

This approach provides the following advantages:
- More cost effective, especially for large tables. Instead of restoring a full table to undo a small number of mistaken writes, you focus on just the mistakes.
- Faster, especially for large tables. Only a subset of table data must be processed.
- Live, in-place correction. The original table remains active during the correction. No need to adjust a new table's metadata, settings, and external references.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html

```
aws dynamodb restore-table-to-point-in-time \
    --source-table-name Music \
    --target-table-name MusicMinutesAgo \
    --use-latest-restorable-time
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-table-restore.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-table-restore.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Best practices for PITR recovery in DynamoDB" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-inplace-rollback.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-pitr-recovery-inplace-rollback.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Recovery by rolling back unwanted writes in-place" (decision 2026-12-02).
- Omitted: the "Topics" link list (the category README lists the pages) of the merged page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html (retrieved 2026-12-02): the page covers the recovery of a table with a point-in-time restore, and the donor snippet restores a table to the latest restorable time.
- Source inconsistency: the source says "only empty tables can be made into MRSC tables"; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html (retrieved 2026-12-24; `../working-with-global-tables/global-tables-mrsc.md` in this skill) says a single-Region table can be converted to MRSC "whether it is empty or contains data". The source sentence is kept as is.

## Related

- [bp-migrating-table-between-accounts-backup](./bp-migrating-table-between-accounts-backup.md)
- [best-practices](./README.md)
