---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-async-await.html
---

# Use async/await

## Signature / Usage

Rather than using promises, you should consider using async/await. Async functions are simpler and take less boilerplate than using promises. Await can only be used in an async function to asynchronously wait for a value.

The following example uses async/await to list all of your Amazon DynamoDB tables in ` us-west-2`.

> [!NOTE]
> For this example to run:  
> Install the AWS SDK for JavaScript DynamoDB client by entering `npm install @aws-sdk/client-dynamodb` in the command line of your project.
> Ensure you have configured your AWS credentials correctly. For more information, see [Set credentials](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-credentials.html).

```javascript
import {
  DynamoDBClient,
  ListTablesCommand
} from "@aws-sdk/client-dynamodb";
(async function () {
  const dbClient = new DynamoDBClient({ region: "us-west-2" });
  const command = new ListTablesCommand({});

  try {
    const results = await dbClient.send(command);
    console.log(results.TableNames.join('\n'));
  } catch (err) {
    console.error(err)
  }
})();
```

> [!NOTE]
> Not all browsers support async/await. See [Async functions](https://caniuse.com/#feat=async-functions) for a list of browsers with async/await support.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-async-await.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-async-await.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)

## Related

- [call-services-asynchronously](./README.md)
- [Call services asynchronously](./calling-services-asynchronously.md)
- [Use promises](./using-promises.md)
