---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.06-delete-table.html
---

# 06-delete-table.js

## Signature / Usage

The `06-delete-table.js` program deletes `TryDaxTable`. Run this program after you have finished testing.

```javascript
const AmazonDaxClient = require("amazon-dax-client");
var AWS = require("aws-sdk");

var region = "us-west-2";

AWS.config.update({
  region: region,
});

var dynamodb = new AWS.DynamoDB(); //low-level client

var tableName = "TryDaxTable";

var params = {
  TableName: tableName,
};

dynamodb.deleteTable(params, function (err, data) {
  if (err) {
    console.error(
      "Unable to delete table. Error JSON:",
      JSON.stringify(err, null, 2)
    );
  } else {
    console.log(
      "Deleted table. Table description JSON:",
      JSON.stringify(data, null, 2)
    );
  }
});
```

## Notes

- End of support: AWS SDK for JavaScript v2 and Node.js 12 (used by this sample) have reached end of support; do not use these versions for new work.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.06-delete-table.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.06-delete-table.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: `06-delete-table.js` deletes the table `TryDaxTable`. Run it only against the sample table that you created for this tutorial.
- These programs use `amazon-dax-client` with the AWS SDK for JavaScript v2 (`aws-sdk`), as in the source code; see "Node.js and DAX" for how to run them.

## Related

- [dax-client-run-application-nodejs-05-scan-test](./dax-client-run-application-nodejs-05-scan-test.md)
- [appendix](./README.md)
