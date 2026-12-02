---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/calling-services-asynchronously.html
---

# Call services asynchronously

## Signature / Usage

All requests made through the SDK are asynchronous. This is important to keep in mind when writing browser scripts. JavaScript running in a web browser typically has just a single execution thread. After making an asynchronous call to an AWS service, the browser script continues running and in the process can try to execute code that depends on that asynchronous result before it returns.

Making asynchronous calls to an AWS service includes managing those calls so your code doesn't try to use data before the data is available. The topics in this section explain the need to manage asynchronous calls and detail different techniques you can use to manage them.

Although you can use any of these techniques to manage asynchronous calls, we recommend that you use async/await for all new code.

async/await  
We recommend that you use this technique as it is the default behavior in V3.

promise  
Use this technique in browsers that do not support async/await.

callback  
Avoid using callbacks except in very simple cases. However, you might find it useful for migration scenarios.

### Manage asynchronous calls

For example, the home page of an e-commerce website lets returning customers sign in. Part of the benefit for customers who sign in is that, after signing in, the site then customizes itself to their particular preferences. To make this happen:

1. The customer must log in and be validated with their sign-in credentials.

1. The customer's preferences are requested from a customer database.

1. The database provides the customer's preferences that are used to customize the site before the page loads.

If these tasks execute synchronously, then each must finish before the next can start. The webpage would be unable to finish loading until the customer preferences return from the database. However, after the database query is sent to the server, receipt of the customer data can be delayed or even fail due to network bottlenecks, exceptionally high database traffic, or a poor mobile device connection.

To keep the website from freezing under those conditions, call the database asynchronously. After the database call executes, sending your asynchronous request, your code continues to execute as expected. If you don't properly manage the response of an asynchronous call, your code can attempt to use information it expects back from the database when that data isn't available yet.

Snippet taken from https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-async-await.html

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

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/calling-services-asynchronously.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/calling-services-asynchronously.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/making-asynchronous-calls.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/making-asynchronous-calls.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "Manage asynchronous calls" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-async-await.html (retrieved 2026-12-02): this page recommends async/await, and the snippet is the async/await example.

## Related

- [call-services-asynchronously](./README.md)
- [Use async/await](./using-async-await.md)
