---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.HowItWorks.html
---

# Working with bulk put items

## Signature / Usage

Bulk put items loads data from Amazon Simple Storage Service (Amazon S3) into an existing Amazon DynamoDB table. The writes run on a separate path and consume none of the table's read or write capacity, so your application traffic sees no impact from these bulk put items. Items become available for reading as they're written. [Import from Amazon S3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.HowItWorks.html) creates a new table from data in Amazon S3, while bulk put items writes into a table that already exists.

### How a bulk put items operation works

To start a bulk put items operation, you provide the following:
- The Amazon S3 location of your input files
- The target DynamoDB table
- An Amazon S3 location for the output report
- (Optional) A performance tier, either `STANDARD` (default) or `ACCELERATED`

DynamoDB reads your S3 objects, writes each item to the table, handles retries and exception cases, and outputs a report to your output Amazon S3 location. The report lists items that were not written and the reason for their failure. Each operation is subject to limits on the number of input objects, the size of each object, and the total input size. For the values, see [Quotas for bulk put items](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-bulk-put-items).

Depending on your requirements, you can choose between two performance tiers. If you do not specify one, the operation uses Standard. For more information, see [Performance tiers](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Tiers.html).

You can specify a condition expression on each item in the input file. The condition must evaluate to true for the item to be written. Otherwise, the item is skipped. For example, you can use `attribute_not_exists({{pk}})` for insert-only semantics, or a version-attribute guard for conditional overwrites. Condition expressions use the same syntax, operators, and functions as `PutItem`. For the supported operators and functions, see [Condition and filter expressions, operators, and functions in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html). Skipped items are reported in your output when you request them. For more information, see [Per-item condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Format.html#BulkPutItems.Format.Conditions). For details on the input file format, see [Amazon S3 input formats for bulk put items](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Format.html).

When no condition expression is specified on a record, the item is written unconditionally, overwriting any existing item with the same key.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Requesting.html

```
aws dynamodb start-bulk-put-items \
    --table-name MusicCollection \
    --input-s3-configuration '{
        "S3Bucket": "amzn-s3-demo-bucket",
        "S3KeyPrefix": "daily/",
        "InputFormat": "DYNAMODB_JSON",
        "InputCompressionType": "NONE"
    }' \
    --output-s3-configuration '{
        "OutputType": ["ERROR"],
        "S3Bucket": "amzn-s3-demo-bucket1",
        "S3KeyPrefix": "bulk-put-items-output/"
    }' \
    --performance-tier STANDARD
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.HowItWorks.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.HowItWorks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Requesting.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it is an AWS CLI StartBulkPutItems call, the operation this page's topic belongs to.

## Related

- [working-with-bulk-put-items](./README.md)
- [bulkputitems-tiers](./bulkputitems-tiers.md)
- [bulkputitems-format](./bulkputitems-format.md)
- [bulkputitems-requesting](./bulkputitems-requesting.md)
- [bulkputitems-output](./bulkputitems-output.md)
- [bulkputitems-considerations](./bulkputitems-considerations.md)
- [bulkputitems-bestpractices](./bulkputitems-bestpractices.md)
- [secondaryindexes](./secondaryindexes.md)
- [gsi](./gsi.md)
- [gsi-designpattern-multiattributekeys-1](./gsi-designpattern-multiattributekeys-1.md)
- [gsi-designpattern-multiattributekeys-2](./gsi-designpattern-multiattributekeys-2.md)
- [gsi-onlineops](./gsi-onlineops.md)
- [gsi-onlineops-violationdetection](./gsi-onlineops-violationdetection.md)
- [lsi](./lsi.md)
