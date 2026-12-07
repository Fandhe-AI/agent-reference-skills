---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance-status.html
---

# S3 Tables maintenance job status

## Signature / Usage

S3 Tables maintenance jobs run periodically for your S3 tables or table buckets. You can query the status of these jobs with the `GetTableMaintenanceJobStatus` API.

**To get the status of your maintenance jobs by using the AWS CLI**
The following example will get the statuses of maintenance jobs using the `GetTableMaintenanceJobStatus` API.

Adapted (not in the official docs): the ARN `arn:aws:s3tables:arn:aws::111122223333:bucket/...` is written `arn:aws:s3tables:{{us-east-1}}:111122223333:bucket/...`.

```bash
aws s3tables get-table-maintenance-job-status \
   --table-bucket-arn="arn:aws:s3tables:{{us-east-1}}:111122223333:bucket/{{amzn-s3-demo-bucket1}}" \
   --namespace="{{mynamespace}}" \
   --name="{{testtable}}"
```
For more information, see [get-table-maintenance-job-status](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3tables/get-table-maintenance-job-status.html) in the *AWS CLI Command Reference*.

S3 Tables maintenance jobs can transition between four possible statuses:
- `Successful`
- `Failed`
- `Disabled`
- `Not_Yet_Run`

Jobs with a failed status will include a failure message. The following list describes possible failure messages.
- Encountered Iceberg validation exception when trying to read table. Ensure that your table is readable, adheres to the Iceberg specification, and contains only S3 paths that begin with your S3 Table alias.
- Iceberg Snapshot management does not currently support user defined tags or references.
- Iceberg table maintenance configuration is incompatible with 'history.expire.max-snapshot-age-ms' and 'history.expire.min-snapshots-to-keep' table properties.
- Iceberg snapshot management and unreferenced file removal is not supported when the 'gc.enabled' table property is false. Ensure that this property is unset or explicitly set to true.
- Failed to commit because of out of date metadata. Maintenance will be retried at the next available opportunity.
- Insufficient access to perform table maintenance. Ensure that the key used to encrypt the table is active, exists, and has a resource policy granting access to the S3 service principal `maintenance.s3tables.amazonaws.com`.

> [!NOTE]
> For more information on AWS KMS permissions for S3 Tables, see [Permission requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html).

- Internal error

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance-status.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance-status.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the table bucket ARN of the example as `arn:aws:s3tables:arn:aws::111122223333:bucket/...`, which repeats the prefix and leaves the Region out; the Service Authorization Reference for Amazon S3 Tables (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, as recorded in `references/iam-actions/s3tables.md`, retrieved 2026-12-01) gives the table bucket ARN as `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}`, so the example uses that form with the source's `{{us-east-1}}` style Region placeholder.

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance](./s3-tables-maintenance-overview.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Maintenance for tables](./s3-tables-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Considerations and limitations for maintenance jobs](./s3-tables-considerations.md)
- [Cost optimization for tables with Intelligent-Tiering](./tables-intelligent-tiering.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Creating a namespace](./s3-tables-namespace-create.md)
- [Delete a namespace](./s3-tables-namespace-delete.md)
