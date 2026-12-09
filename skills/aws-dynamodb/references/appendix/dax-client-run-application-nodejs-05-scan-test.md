---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.05-scan-test.html
---

# 05-scan-test.js

## Signature / Usage

The `05-scan-test.js` program performs `Scan` operations on `TryDaxTable`.

```javascript
const AmazonDaxClient = require("amazon-dax-client");
var AWS = require("aws-sdk");

var region = "us-west-2";

AWS.config.update({
  region: region,
});

var ddbClient = new AWS.DynamoDB.DocumentClient();
var daxClient = null;

if (process.argv.length > 2) {
  var dax = new AmazonDaxClient({
    endpoints: [process.argv[2]],
    region: region,
  });
  daxClient = new AWS.DynamoDB.DocumentClient({ service: dax });
}

var client = daxClient != null ? daxClient : ddbClient;
var tableName = "TryDaxTable";

var iterations = 5;

var params = {
  TableName: tableName,
};
var startTime = new Date().getTime();
for (var i = 0; i < iterations; i++) {
  client.scan(params, function (err, data) {
    if (err) {
      console.error(
        "Unable to read item. Error JSON:",
        JSON.stringify(err, null, 2)
      );
    } else {
      // Scan succeeded
    }
  });
}

var endTime = new Date().getTime();
console.log(
  "\tTotal time: ",
  endTime - startTime,
  "ms - Avg time: ",
  (endTime - startTime) / iterations,
  "ms"
);
```

## Notes

- End of support: AWS SDK for JavaScript v2 and Node.js 12 (used by this sample) have reached end of support; do not use these versions for new work.
- Timing caveat: the timing code in samples 03-05 reads the end time before the asynchronous callbacks complete, so the printed elapsed times are not a valid DAX vs DynamoDB performance comparison.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.05-scan-test.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs.05-scan-test.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- These programs use `amazon-dax-client` with the AWS SDK for JavaScript v2 (`aws-sdk`), as in the source code; see "Node.js and DAX" for how to run them.
- Caution: the end time is taken right after the requests are dispatched, before the asynchronous callbacks complete, so the printed times measure request dispatch only and cannot be used to compare DAX with DynamoDB. Verbatim from the source.

## Related

- [dax-client-run-application-nodejs-04-query-test](./dax-client-run-application-nodejs-04-query-test.md)
- [dax-client-run-application-nodejs-06-delete-table](./dax-client-run-application-nodejs-06-delete-table.md)
- [appendix](./README.md)
