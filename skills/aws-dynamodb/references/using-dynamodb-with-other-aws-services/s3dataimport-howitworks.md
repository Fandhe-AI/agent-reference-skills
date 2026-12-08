---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.HowItWorks.html
---

# DynamoDB data import from Amazon S3: how it works

## Signature / Usage

To import data into DynamoDB, your data must be in an Amazon S3 bucket in CSV, DynamoDB JSON, or Amazon Ion format. Data can be compressed in ZSTD or GZIP format, or can be directly imported in uncompressed form. Source data can either be a single Amazon S3 object or multiple Amazon S3 objects that use the same prefix.

Your data will be imported into a new DynamoDB table, which will be created when you initiate the import request. You can create this table with global secondary indexes (local secondary indexes are not supported), then query and update your data across all primary and secondary indexes as soon as the import is complete. You can also add a global table replica after the import is complete.

> [!NOTE]
> During the Amazon S3 import process, DynamoDB creates a new target table that will be imported into. Import into existing tables is not currently supported by this feature.

Import from Amazon S3 does not consume write capacity on the new table, so you do not need to provision any extra capacity for importing data into DynamoDB. Data import pricing is based on the uncompressed size of the source data in Amazon S3, that is processed as a result of the import. Items that are processed but fail to load into the table due to formatting or other inconsistencies in the source data are also billed as part of the import process. See [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing) for details.

You can import data from an Amazon S3 bucket owned by a different account if you have the correct permissions to read from that specific bucket. The new table might also be in a different Region from the source Amazon S3 bucket. For more information, see [Amazon Simple Storage Service setup and permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access.html).

Import times are directly related to your data’s characteristics in Amazon S3. This includes data size, data format, compression scheme, uniformity of data distribution, number of Amazon S3 objects, and other related variables. In particular, data sets with uniformly distributed keys will be faster to import than skewed data sets. For example, if your secondary index's key is using the month of the year for partitioning, and all your data is from the month of December, then importing this data might take significantly longer.

The attributes associated with keys are expected to be unique on the base table. If any keys are not unique, the import will overwrite the associated items until only the last overwrite remains. For example, if the primary key is the month and multiple items are set to the month of September, each new item will overwrite the previously written items and only one item with the primary key of "month" set to September will remain. In such cases, the number of items processed in the import table description will not match the number of items in the target table.

AWS CloudTrail logs all console and API actions for table import. For more information, see [Logging DynamoDB operations by using AWS CloudTrail](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html).

The following video is an introduction to importing directly from Amazon S3 into DynamoDB.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.html

Adapted (not in the official docs): removed the backslash line continuation inside the single-quoted `--table-creation-parameters` JSON, which would leave a literal `\` in the JSON string and make it invalid.

```
aws dynamodb import-table --s3-bucket-source S3Bucket=bucket,S3KeyPrefix=prefix \
            --input-format CSV --table-creation-parameters '{"TableName":"target-table","KeySchema":
            [{"AttributeName":"hk","KeyType":"HASH"}],"AttributeDefinitions":[{"AttributeName":"hk","AttributeType":"S"}],"BillingMode":"PAY_PER_REQUEST"}' \
            --input-format-options '{"Csv": {"HeaderList": ["hk", "title", "artist", "year_of_release"], "Delimiter": ";"}}'
```

## Notes

- Adapted from the official docs: the backslash line continuation inside the single-quoted `--table-creation-parameters` JSON is removed because it would put a literal backslash in the JSON and break it.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.HowItWorks.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.HowItWorks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.html (retrieved 2026-12-02): the source page has no code; the `import-table` request shown there is the request that this page describes.
- Omitted: the introduction video link and the "Topics" link list of the source page (the category README and the Related list cover the pages).
- Import creates a new table; import into an existing table is not supported (stated in the source).
- Distance line: Amazon S3 itself is covered by the `aws-s3` skill.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [s3dataimport-requesting](./s3dataimport-requesting.md)
- [s3dataimport-format](./s3dataimport-format.md)
- [s3dataimport-validation](./s3dataimport-validation.md)
- [s3dataimport-bestpractices](./s3dataimport-bestpractices.md)
