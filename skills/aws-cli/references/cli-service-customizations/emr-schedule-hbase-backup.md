---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/schedule-hbase-backup.html
---

# schedule-hbase-backup

## Signature / Usage

### Description

Adds a step to schedule automated HBase backup. This command is only available when using Amazon EMR versionsearlier than 4.0.

### Synopsis

```
  schedule-hbase-backup
--cluster-id <value>
--type <value>
--dir <value>
--interval <value>
--unit <value>
[--start-time <value>]
[--consistent]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

`--cluster-id` (string) [required]

> A unique string that identifies a cluster. The `create-cluster` command returns this identifier. You can use the `list-clusters` command to get cluster IDs.

`--type` (string) [required]

> Backup type. You can specify ‘incremental’ or ‘full’.

`--dir` (string) [required]

> The Amazon S3 location of the Hbase backup. Example: `s3://mybucket/mybackup` , where `mybucket` is the specified Amazon S3 bucket and mybackup is the specified backup location. The path argument must begin with s3://, which refers to an Amazon S3 bucket.

`--interval` (string) [required]

> The time between backups.

`--unit` (string) [required]

> The time unit for backup’s time-interval. You can specify one of the following values: ‘minutes’, ‘hours’, or ‘days’.

`--start-time` (string)

> The time of the first backup in ISO format.

> e.g. 2014-04-21T05:26:10Z. Default is now.

`--consistent` (boolean)

> Performs a consistent backup. Pauses all write operations to the HBase cluster during the backup process.

### Examples

**Example 1: To schedule a full HBase backup**

The following `schedule-hbase-backup` example schedules a full, consistent HBase backup to Amazon S3 every 10 hours. This command can only be used with HBase on AMI version 2.x and 3.x. The command adds an HBase backup step to the cluster and returns the ID of the step.

```bash
aws emr schedule-hbase-backup \
    --cluster-id j-XXXXXXYY \
    --type full \
    --dir s3://amzn-s3-demo-bucket/backup \
    --interval 10 \
    --unit hours \
    --start-time 2014-04-21T05:26:10Z \
    --consistent
```

Output:

```json
{
    "StepIds": [
        "s-1A2B3C4D5E6F7"
    ]
}
```

**Example 2: To schedule an incremental HBase backup**

The following `schedule-hbase-backup` example schedules an incremental, consistent HBase backup to Amazon S3 every 30 minutes. This command can only be used with HBase on AMI version 2.x and 3.x. The command adds an HBase backup step to the cluster and returns the ID of the step.

```bash
aws emr schedule-hbase-backup \
    --cluster-id j-XXXXXXYY \
    --type incremental \
    --dir s3://amzn-s3-demo-bucket/backup \
    --interval 30 \
    --unit minutes \
    --start-time 2014-04-21T05:26:10Z \
    --consistent
```

Output:

```json
{
    "StepIds": [
        "s-2B3C4D5E6F7G8"
    ]
}
```

For more information, see [HBase application specifics for earlier AMI versions of Amazon EMR](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-3x-hbase.html) in the *Amazon EMR Release Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/schedule-hbase-backup.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/schedule-hbase-backup.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
