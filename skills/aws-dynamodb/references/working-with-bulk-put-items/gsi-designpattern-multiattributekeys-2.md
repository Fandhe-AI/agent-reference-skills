---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.DesignPattern.MultiAttributeKeys.html
---

# Multi-attribute keys pattern (part 2 of 2)

## Signature / Usage

### Complete example

#### Code example

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.DesignPattern.MultiAttributeKeys.html

```javascript
import { 
    DynamoDBClient, 
    CreateTableCommand, 
    DeleteTableCommand, 
    waitUntilTableExists 
} from "@aws-sdk/client-dynamodb";
import { 
    DynamoDBDocumentClient, 
    PutCommand, 
    QueryCommand 
} from "@aws-sdk/lib-dynamodb";

const client = new DynamoDBClient({ region: 'us-west-2' });
const docClient = DynamoDBDocumentClient.from(client);
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.DesignPattern.MultiAttributeKeys.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.DesignPattern.MultiAttributeKeys.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the "Minimal code scaffold" code example, which was the whole source content of this part. It calls `PutCommand` right after `CreateTableCommand` without waiting for the table to become `ACTIVE`; the Complete example in part 1 of this page (gsi-designpattern-multiattributekeys-1.md) calls `waitUntilTableExists` after `CreateTableCommand`.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.DesignPattern.MultiAttributeKeys.html (retrieved 2026-12-02): the opening lines (imports and client setup) of the Complete example in part 1 of this page, kept so that this part still has a code example; this part has no other source content.

## Related

- [working-with-bulk-put-items](./README.md)
- [bulkputitems-howitworks](./bulkputitems-howitworks.md)
- [bulkputitems-tiers](./bulkputitems-tiers.md)
- [bulkputitems-format](./bulkputitems-format.md)
- [bulkputitems-requesting](./bulkputitems-requesting.md)
- [bulkputitems-output](./bulkputitems-output.md)
- [bulkputitems-considerations](./bulkputitems-considerations.md)
- [bulkputitems-bestpractices](./bulkputitems-bestpractices.md)
- [secondaryindexes](./secondaryindexes.md)
- [gsi](./gsi.md)
- [gsi-designpattern-multiattributekeys-1](./gsi-designpattern-multiattributekeys-1.md)
- [gsi-onlineops](./gsi-onlineops.md)
- [gsi-onlineops-violationdetection](./gsi-onlineops-violationdetection.md)
- [lsi](./lsi.md)
