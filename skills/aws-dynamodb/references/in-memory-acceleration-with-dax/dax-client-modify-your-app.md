---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.modify-your-app.html
---

# Modifying an existing application to use DAX

## Signature / Usage

If you already have a Java application that uses Amazon DynamoDB, you can modify it so that it can access your DynamoDB Accelerator (DAX) cluster. You don't have to rewrite the entire application because the DAX Java client is similar to the DynamoDB low-level client included in the AWS SDK for Java 2.x. See [Working with items in DynamoDB](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/examples-dynamodb-items.html) for details.

To modify your program, replace the DynamoDB client with a DAX client.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3-migrating.html

Adapted (not in the official docs): the TypeScript type annotation on `client` is removed so the `javascript` fence is valid JavaScript (ES module, Node.js 18 or later), and `endpoints: [...]` is `endpoint` (string), the V3 option.

```javascript
import { DaxDocument } from '@amazon-dax-sdk/lib-dax';
import { DynamoDBDocument } from '@aws-sdk/lib-dynamodb';
import { DynamoDBClient } from '@aws-sdk/client-dynamodb';

let client = DynamoDBDocument.from(
  new DynamoDBClient({ region: 'us-west-2' })
);

if (process.argv.length > 2) {
  client = new DaxDocument({
    endpoint: process.argv[2],
    region: 'us-west-2',
  });
}

const params = {
  TableName: 'TryDaxTable',
  Key: { pk: 1, sk: 1 },
};

try {
  const results = await client.get(params);
  console.log(results);
} catch (err) {
  console.error(err);
}
```

## Notes

- Adapted (not in the official docs): the snippet's type annotation `DynamoDBDocument | DaxDocument` is removed (it is TypeScript, not JavaScript, in a `javascript` fence) and `endpoints: [process.argv[2]]` is written `endpoint: process.argv[2]`, because the DAX JS SDK client defaults of the same guide (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX-client-config-JS.html, retrieved 2026-12-02) list `endpoint` (required, `string`).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.modify-your-app.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.modify-your-app.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the Note about AWS SDK for Java 2.x and 1.x, because it introduces only the omitted Java code. The borrowed snippet below is JavaScript, not Java.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3-migrating.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed JavaScript shows how an application replaces the DynamoDB client with a DAX client (`DaxDocument`).

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-run-application-python-06-delete-table](./dax-client-run-application-python-06-delete-table.md)
- [dax-cluster-management](./dax-cluster-management.md)
