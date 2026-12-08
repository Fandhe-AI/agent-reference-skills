---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.html
---

# Best practices for using secondary indexes in DynamoDB

## Signature / Usage

Secondary indexes are often essential to support the query patterns that your application requires. At the same time, overusing secondary indexes or using them inefficiently can add cost and reduce performance unnecessarily.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html

```json
{
    "TableName": "GameScores",
    "IndexName": "GameTitleIndex",
    "KeyConditionExpression": "GameTitle = :v_title",
    "ExpressionAttributeValues": {
        ":v_title": {"S": "Meteor Blasters"}
    },
    "ProjectionExpression": "UserId, TopScore",
    "ScanIndexForward": false
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html (retrieved 2026-12-02): the page is about using secondary indexes, and the donor snippet queries a global secondary index.

## Related

- [bp-sort-keys](./bp-sort-keys.md)
- [bp-indexes-general](./bp-indexes-general.md)
- [best-practices](./README.md)
