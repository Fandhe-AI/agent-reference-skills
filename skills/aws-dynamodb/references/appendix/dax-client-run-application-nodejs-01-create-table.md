---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.01-create-table.html
---

# 01-create-table.js

## Signature / Usage

The `01-create-table.js` program creates a table (`TryDaxTable`). The remaining Node.js programs in this section depend on this table.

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
  KeySchema: [
    { AttributeName: "pk", KeyType: "HASH" }, //Partition key
    { AttributeName: "sk", KeyType: "RANGE" }, //Sort key
  ],
  AttributeDefinitions: [
    { AttributeName: "pk", AttributeType: "N" },
    { AttributeName: "sk", AttributeType: "N" },
  ],
  ProvisionedThroughput: {
    ReadCapacityUnits: 10,
    WriteCapacityUnits: 10,
  },
};

dynamodb.createTable(params, function (err, data) {
  if (err) {
    console.error(
      "Unable to create table. Error JSON:",
      JSON.stringify(err, null, 2)
    );
  } else {
    console.log(
      "Created table. Table description JSON:",
      JSON.stringify(data, null, 2)
    );
  }
});
```

## Notes

- Adapted from the official docs: the program returns as soon as `CreateTable` responds, while the table is still `CREATING`. Wait until it is `ACTIVE` (for example `aws dynamodb wait table-exists --table-name TryDaxTable`) before you run `02-write-data.js`.
- End of support: AWS SDK for JavaScript v2 and Node.js 12 (used by this sample) have reached end of support; do not use these versions for new work.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.01-create-table.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.01-create-table.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- These programs use `amazon-dax-client` with the AWS SDK for JavaScript v2 (`aws-sdk`), as in the source code; see "Node.js and DAX" for how to run them.

## Related

- [dax-client-run-application-nodejs](./dax-client-run-application-nodejs.md)
- [dax-client-run-application-nodejs-02-write-data](./dax-client-run-application-nodejs-02-write-data.md)
- [appendix](./README.md)
