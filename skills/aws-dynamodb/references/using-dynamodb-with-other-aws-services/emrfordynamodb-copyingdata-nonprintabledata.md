---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.CopyingData.NonPrintableData.html
---

# Reading non-printable UTF-8 character data

## Signature / Usage

To read and write non-printable UTF-8 character data, you can use the `STORED AS SEQUENCEFILE` clause when you create a Hive table. A SequenceFile is a Hadoop binary file format. You need to use Hadoop to read this file. The following example shows how to export data from DynamoDB into Amazon S3. You can use this functionality to handle non-printable UTF-8 encoded characters.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
CREATE EXTERNAL TABLE {{s3_export}}({{a_col string, b_col bigint, c_col array<string>}})
STORED AS SEQUENCEFILE
LOCATION '{{s3://bucketname/path/subpath/}}';

INSERT OVERWRITE TABLE {{s3_export}} SELECT *
FROM {{hiveTableName}};
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.CopyingData.NonPrintableData.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.CopyingData.NonPrintableData.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the source code block with display line numbers at the start of each line has the numbers removed so the statements can be copied and run. The statements themselves are unchanged.
- `{{...}}` values are placeholders of the source page and are kept as written; replace them with your own values.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [emrfordynamodb-copyingdata-s3](./emrfordynamodb-copyingdata-s3.md)
- [emrfordynamodb-copyingdata-compression](./emrfordynamodb-copyingdata-compression.md)
