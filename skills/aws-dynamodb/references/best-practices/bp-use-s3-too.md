---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-use-s3-too.html
---

# Best practices for storing large items and attributes in DynamoDB

## Signature / Usage

Amazon DynamoDB limits the size of each item that you store in a table to 400 KB (see [Item size](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html#limits-items-size)). If your application needs to store more data in an item than the DynamoDB size limit permits, you can try compressing one or more large attributes or breaking the item into multiple items (efficiently indexed by sort keys). You can also store the item as an object in Amazon Simple Storage Service (Amazon S3) and store the Amazon S3 object identifier in your DynamoDB item.

As a best practice, you should utilize the [`ReturnConsumedCapacity`](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/services/dynamodbv2/model/ReturnConsumedCapacity.html) parameter when writing items to monitor and alert on items sizes that approach the 400 KB maximum item size. Exceeding the maximum item size will result in failed write attempts. DynamoDB will return a [ValidationException error](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.Errors.html). Monitoring and alerting on item sizes will enable you to mitigate the items size issues before they impact your application.

### Compressing large attribute values

Compressing large attribute values can let them fit within item limits in DynamoDB and reduce your storage costs. Compression algorithms such as GZIP or LZO produce binary output that you can then store in a `Binary` attribute type within the item.

As an example, consider a table that stores messages written by forum users. Such messages often contain long strings of text, which are candidates for compression. While compression can reduce item sizes, the downside is that the compressed attribute values are not useful for filtering.

For sample code that demonstrates how to compress such messages in DynamoDB, see the following:
- [Example: Handling binary type attributes using the AWS SDK for Java document API](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/JavaDocumentAPIBinaryTypeExample.html)
- [Example: Handling binary type attributes using the AWS SDK for .NET low-level API](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LowLevelDotNetBinaryTypeExample.html)

### Vertical partitioning

An alternative solution to dealing with large items is to break them down into smaller chunks of data and associating all relevant items by the partition key value. You can then use a sort key string to identify the associated information stored alongside it. By doing this, and having multiple items grouped by the same partition key value, you are creating an [*item collection*](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItemCollections.html).

For more information on this approach, see:
- [Use vertical partitioning to scale data efficiently in Amazon DynamoDB](https://aws.amazon.com/blogs/database/use-vertical-partitioning-to-scale-data-efficiently-in-amazon-dynamodb/)
- [Implement vertical partitioning in Amazon DynamoDB using AWS Glue](https://aws.amazon.com/blogs/database/implement-vertical-partitioning-in-amazon-dynamodb-using-aws-glue/)

### Storing large attribute values in Amazon S3

As mentioned previously, you can also use Amazon S3 to store large attribute values that cannot fit in a DynamoDB item. You can store them as an object in Amazon S3 and then store the object identifier in your DynamoDB item.

You can also use the object metadata support in Amazon S3 to provide a link back to the parent item in DynamoDB. Store the primary key value of the item as Amazon S3 metadata of the object in Amazon S3. Doing this often helps with maintenance of the Amazon S3 objects.

For example, consider the `ProductCatalog` table. Items in this table store information about item price, description, book authors, and dimensions for other products. If you wanted to store an image of each product that was too large to fit in an item, you could store the images in Amazon S3 instead of in DynamoDB.

When implementing this strategy, keep the following in mind:
- DynamoDB doesn't support transactions that cross Amazon S3 and DynamoDB. Therefore, your application must deal with any failures, which could include cleaning up orphaned Amazon S3 objects.
- Amazon S3 limits the length of object identifiers. So you must organize your data in a way that doesn't generate excessively long object identifiers or violate other Amazon S3 constraints.

For more information about how to use Amazon S3, see the [Amazon Simple Storage Service User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html

```
aws dynamodb put-item \
    --table-name Music \
    --item \
        '{"Artist": {"S": "No One You Know"}, "SongTitle": {"S": "Call Me Today"}, "AlbumTitle": {"S": "Somewhat Famous"}}' \
    --return-consumed-capacity TOTAL

aws dynamodb put-item \
    --table-name Music \
    --item '{
        "Artist": {"S": "Acme Band"},
        "SongTitle": {"S": "Happy Day"},
        "AlbumTitle": {"S": "Songs About Life"} }' \
    --return-consumed-capacity TOTAL
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-use-s3-too.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-use-s3-too.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- S3 itself is covered by the aws-s3 skill; this page covers only how DynamoDB items refer to large objects stored there.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html (retrieved 2026-12-02): the page recommends the `ReturnConsumedCapacity` parameter when writing items to monitor item sizes, and the donor snippet writes items with `put-item` and `--return-consumed-capacity TOTAL`.

## Related

- [bp-indexes-gsi-sharding](./bp-indexes-gsi-sharding.md)
- [bp-time-series](./bp-time-series.md)
- [best-practices](./README.md)
