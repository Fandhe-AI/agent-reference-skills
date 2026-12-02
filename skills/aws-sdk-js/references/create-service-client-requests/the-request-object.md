---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-request-object.html
---

# Create service client requests

## Signature / Usage

Making requests to AWS service clients is straightforward. Version 3 (V3) of the SDK for JavaScript enables you to send requests.

> [!NOTE]
> You can also perform operations using version 2 (V2) commands when using the V3 of the SDK for JavaScript. For more information, see [Using v2 commands](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrating.html#using_v2_commands).

**To send a request:**

1. Initialize a client object with the desired configuration, such as a specific AWS Region.

1. (Optional) Create a request JSON object with the values for the request, such as the name of a specific Amazon S3 bucket. You can examine the parameters for the request by looking at the API Reference topic for the interface with the name associated with the client method. For example, if you use the {{AbcCommand}} client method, the request interface is {{AbcInput}}.

1. Initialize a service command, optionally, with the request object as input.

1. Call `send` on the client with the command object as input.

For example, to list your Amazon DynamoDB tables in `us-west-2`, you can do it with async/await.

```javascript
import {
  DynamoDBClient,
  ListTablesCommand
} from "@aws-sdk/client-dynamodb";

(async function () {
  const dbClient = new DynamoDBClient({ region: 'us-west-2' });
  const command = new ListTablesCommand({});

  try {
    const results = await dbClient.send(command);
    console.log(results.TableNames.join('\n'));
  } catch (err) {
    console.error(err);
  }
})();
```

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-request-object.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-request-object.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- `{{AbcCommand}}` and `{{AbcInput}}` are placeholders as written in the source page, not literal names.

## Related

- [create-service-client-requests](./README.md)
- [Handle service client responses](../handle-service-client-responses/the-response-object.md)
