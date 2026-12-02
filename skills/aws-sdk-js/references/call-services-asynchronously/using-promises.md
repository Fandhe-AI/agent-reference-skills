---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-promises.html
---

# Use JavaScript promises

## Signature / Usage

Use the service client's AWS SDK for JavaScript v3 method ( `ListTablesCommand` )to make the service call and manage asynchronous flow instead of using callbacks. The following example shows how to get the names of your Amazon DynamoDB tables in `us-west-2`.

Adapted (not in the official docs): the official example called the non-existent `dbClient.listtables(...)`; it is replaced with `dbClient.send(new ListTablesCommand({}))`.

```javascript
import {
  DynamoDBClient,
  ListTablesCommand
} from "@aws-sdk/client-dynamodb";
const dbClient = new DynamoDBClient({ region: 'us-west-2' });

dbClient.send(new ListTablesCommand({}))
  .then(response => {
    console.log(response.TableNames.join('\n'));
  })
  .catch((error) => {
    console.error(error);
  });
```

### Coordinate multiple promises

In some situations, your code must make multiple asynchronous calls that require action only when they have all returned successfully. If you manage those individual asynchronous method calls with promises, you can create an additional promise that uses the `all` method.

This method fulfills this umbrella promise if and when the array of promises that you pass into the method are fulfilled. The callback function is passed an array of the values of the promises passed to the `all` method.

In the following example, an AWS Lambda function must make three asynchronous calls to Amazon DynamoDB but can only complete after the promises for each call are fulfilled.

Adapted (not in the official docs): the official example concatenated the method reference instead of calling `toString()`; the calls are added.

```javascript
const values = await Promise.all([firstPromise, secondPromise, thirdPromise]);

console.log("Value 0 is " + values[0].toString());
console.log("Value 1 is " + values[1].toString());
console.log("Value 2 is " + values[2].toString());

return values;
```

### Browser and Node.js support for promises

Support for native JavaScript promises (ECMAScript 2015) depends on the JavaScript engine and version in which your code executes. To help determine the support for JavaScript promises in each environment where your code needs to run, see the [ECMAScript compatibility table](https://compat-table.github.io/compat-table/es6/) on GitHub.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-promises.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-promises.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Corrected from the official docs: the first example called the non-existent `dbClient.listtables(...)`; it is `dbClient.send(new ListTablesCommand({}))`. The `Promise.all` example now calls `toString()` instead of concatenating the method reference.

## Related

- [call-services-asynchronously](./README.md)
- [Use async/await](./using-async-await.md)
- [Use a callback function](./using-a-callback-function.md)
