---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-writing.html
---

# Writing rows with PutRows

## Signature / Usage

You can write rows by using the AWS CLI, the AWS SDKs, or the S3 Tables API. The following procedures write rows to a table with the AWS CLI and with the AWS SDK for Python (Boto3). To use these examples, replace the placeholders with your own information.

The example uses a table with the columns `event_id string`, `event_type string`, `user_id string`, `event_time timestamptz`, and `amount double`.

### To write rows by using the AWS CLI

1. Save the following as `rows.ndjson`. Send one JSON object per row, separated by newlines. Don't wrap the rows in a JSON array.

   ```
   {"event_id": "e-001", "event_type": "page_view", "user_id": "u-123", "event_time": "2026-11-02T10:00:00Z", "amount": 0.0}
   {"event_id": "e-002", "event_type": "purchase", "user_id": "u-456", "event_time": "2026-11-02T10:00:01Z", "amount": 42.5}
   ```

1. Then write the rows.

   Adapted (not in the official docs): `$TABLE_ARN` is quoted as `"${TABLE_ARN}"` (AGENTS.md: shell examples quote expanded values).

   ```
   aws s3tables put-rows \
     --region {{us-east-1}} \
     --table-arn "${TABLE_ARN}" \
     --payload-format JSON \
     --payload fileb://rows.ndjson
   ```

   A successful response returns the number of rows accepted.

   ```json
   {
     "acceptedRows": 2
   }
   ```

1. Check the table's channel. The default channel is created by the first PutRows request.

   Adapted (not in the official docs): `$TABLE_ARN` is quoted as `"${TABLE_ARN}"` (AGENTS.md: shell examples quote expanded values).

   ```
   aws s3tables get-channel \
     --region {{us-east-1}} \
     --table-arn "${TABLE_ARN}"
   ```

   ```json
   {
     "state": "active",
     "approximateNumberOfBufferedRows": 0
   }
   ```

   The buffered row count is approximate and can read `0` before your rows are committed. To confirm the commit, query the table.

1. Query the table with any engine that reads S3 Tables. For example, in Amazon Athena with the S3 Tables catalog integration:

   ```sql
   SELECT * FROM "s3tablescatalog/{{amzn-s3-demo-table-bucket}}"."{{example_namespace}}"."{{example_events}}";
   ```

The query returns the rows that you wrote.

### To write rows by using the AWS SDK for Python (Boto3)

The following example writes the same two rows with the AWS SDK for Python (Boto3), and then checks the table's channel. To use this example, replace the placeholders with your own information.

```python
import json

import boto3

TABLE_ARN = "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}/table/{{table-id}}"

client = boto3.client("s3tables", region_name="{{us-east-1}}")

rows = [
    {"event_id": "e-001", "event_type": "page_view", "user_id": "u-123", "event_time": "2026-11-02T10:00:00Z", "amount": 0.0},
    {"event_id": "e-002", "event_type": "purchase", "user_id": "u-456", "event_time": "2026-11-02T10:00:01Z", "amount": 42.5},
]

# Send one JSON object per row, separated by newlines (NDJSON).
payload = "\n".join(json.dumps(row, separators=(",", ":")) for row in rows).encode("utf-8")

response = client.put_rows(
    tableARN=TABLE_ARN,
    payloadFormat="JSON",
    payload=payload,
)
print(f"Accepted rows: {response['acceptedRows']}")

channel = client.get_channel(tableARN=TABLE_ARN)
print(f"Channel state: {channel['state']}")
```

The SDK computes the payload checksum, signs the request, and retries 429, 500, and 503 errors automatically. To confirm that the rows are committed, query the table as shown in the previous procedure.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-writing.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-writing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source passes `--table-arn $TABLE_ARN` unquoted; the example quotes it as `"${TABLE_ARN}"`, as the repository rules require for expanded shell values.

## Related

- [directly-ingest-data-into-s3-tables](./README.md)
- [Working with Apache Iceberg V3](./working-with-apache-iceberg-v3.md)
- [Replicating S3 tables](./s3-tables-replication-tables.md)
- [How S3 Tables replication works](./s3-tables-replication-how-replication-works.md)
- [Setting up S3 Tables replication](./s3-tables-replication-setting-up.md)
- [Managing S3 Tables replication](./s3-tables-replication-managing.md)
- [Disassociating a replica table from replication](./s3-tables-replication-disassociate.md)
- [Directly ingest data into S3 Tables using PutRows](./s3-tables-putrows.md)
- [How PutRows works](./s3-tables-putrows-how-it-works.md)
- [Setting up PutRows](./s3-tables-putrows-setting-up.md)
- [Payload formats](./s3-tables-putrows-payload-formats.md)
- [Writing rows in JSON](./s3-tables-putrows-json.md)
- [Writing rows in Avro](./s3-tables-putrows-avro.md)
- [Best practices, monitoring, and troubleshooting PutRows](./s3-tables-putrows-monitoring.md)
- [S3 Tables AWS Regions, endpoints, and service quotas](./s3-tables-regions-quotas.md)
- [Making requests to S3 Tables over IPv6](./s3-tables-ipv6.md)
