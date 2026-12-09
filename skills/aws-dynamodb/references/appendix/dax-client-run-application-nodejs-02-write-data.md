---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.02-write-data.html
---

# 02-write-data.js

## Signature / Usage

The `02-write-data.js` program writes test data to `TryDaxTable`.

```javascript
const AmazonDaxClient = require("amazon-dax-client");
var AWS = require("aws-sdk");

var region = "us-west-2";

AWS.config.update({
  region: region,
});

var ddbClient = new AWS.DynamoDB.DocumentClient();

var tableName = "TryDaxTable";

var someData = "X".repeat(1000);
var pkmax = 10;
var skmax = 10;

for (var ipk = 1; ipk <= pkmax; ipk++) {
  for (var isk = 1; isk <= skmax; isk++) {
    var params = {
      TableName: tableName,
      Item: {
        pk: ipk,
        sk: isk,
        someData: someData,
      },
    };

    //
    //put item

    ddbClient.put(params, function (err, data) {
      if (err) {
        console.error("Unable to write data: ", JSON.stringify(err, null, 2));
      } else {
        console.log("PutItem succeeded");
      }
    });
  }
}
```

## Notes

- Adapted from the official docs: run this program only after the table created by `01-create-table.js` is `ACTIVE` (`aws dynamodb wait table-exists --table-name TryDaxTable`); writes to a `CREATING` table fail.
- End of support: AWS SDK for JavaScript v2 and Node.js 12 (used by this sample) have reached end of support; do not use these versions for new work.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.02-write-data.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.02-write-data.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- These programs use `amazon-dax-client` with the AWS SDK for JavaScript v2 (`aws-sdk`), as in the source code; see "Node.js and DAX" for how to run them.

## Related

- [dax-client-run-application-nodejs-01-create-table](./dax-client-run-application-nodejs-01-create-table.md)
- [dax-client-run-application-nodejs-03-getitem-test](./dax-client-run-application-nodejs-03-getitem-test.md)
- [appendix](./README.md)
