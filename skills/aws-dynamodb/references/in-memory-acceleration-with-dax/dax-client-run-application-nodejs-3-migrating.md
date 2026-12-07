---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3-migrating.html
---

# Migrating to DAX Node.js SDK V3

## Signature / Usage

This migration guide will help you transition your existing DAX Node.js applications. The new SDK requires Node.js 18 or higher and introduces several important changes in how you'll structure your DynamoDB Accelerator code. This guide will walk you through the key differences, including syntax changes, new import methods, and updated asynchronous programming patterns.

### V2 Node.js DAX usage

Adapted (not in the official docs): the `get` params pass the key as `Key: { pk: 1, sk: 1 }`.

```javascript
const AmazonDaxClient = require('amazon-dax-client');
const AWS = require('aws-sdk');

var region = "us-west-2";

AWS.config.update({
  region: region,
});

var client = new AWS.DynamoDB.DocumentClient();

if (process.argv.length > 2) {
  var dax = new AmazonDaxClient({
    endpoints: [process.argv[2]],
    region: region,
  });
  client = new AWS.DynamoDB.DocumentClient({ service: dax });
}

// Make Get Call using Dax
var params = {
    TableName: 'TryDaxTable',
    Key: { pk: 1, sk: 1 }
}
client.get(params, function (err, data) {
    if (err) {
        console.error(
            "Unable to read item. Error JSON:",
            JSON.stringify(err, null, 2)
          );
    } else {
        console.log(data);
    }
});
```

### V3 Node.js DAX usage

For Using DAX Node.js V3 Node version 18 or above is the preferred version. To move to Node 18, use the following:

Adapted (not in the official docs): the V3 example below omits the source's TypeScript type annotation on `client` and passes `endpoint` (a string, the V3 option) instead of `endpoints`.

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

- Corrected from the official docs: (1) the V2 `get` params in the source put `pk` / `sk` at the top level; `DocumentClient.get` requires `Key: { pk: 1, sk: 1 }`. (2) The V3 `DaxDocument` option is `endpoint` (string, see dax-client-config-js.md), not the V2 `endpoints` array; the V2 `AmazonDaxClient` example keeps `endpoints: [process.argv[2]]` as in the source. (3) The TypeScript annotation `let client: DynamoDBDocument | DaxDocument` is removed so the `javascript` fence is valid JavaScript (ES module; Node.js 18 or later).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3-migrating.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3-migrating.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-config-js](./dax-client-config-js.md)
- [dax-client-tutorial-trydax](./dax-client-tutorial-trydax.md)
