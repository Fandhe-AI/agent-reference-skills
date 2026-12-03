---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-dynamodb-doc-client.html
---

# DynamoDB document client

## Signature / Usage

### Basic usage of DynamoDB document client in v3
- In v2, you can use the [`AWS.DynamoDB.DocumentClient`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/DynamoDB/DocumentClient.html) class to call DynamoDB APIs with native JavaScript types like Array, Number, and Object. It thus simplifies working with items in Amazon DynamoDB by abstracting away the notion of attribute values.
- In v3, the equivalent [`@aws-sdk/lib-dynamodb`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/modules/_aws_sdk_lib_dynamodb.html) client is available. It's similar to normal service clients from v3 SDK, with the difference that it takes a basic DynamoDB client in its constructor.

Example:

```javascript
import { DynamoDBClient } from "@aws-sdk/client-dynamodb"; // ES6 import
// const { DynamoDBClient } = require("@aws-sdk/client-dynamodb"); // CommonJS import
import { DynamoDBDocumentClient, PutCommand } from "@aws-sdk/lib-dynamodb"; // ES6 import
// const { DynamoDBDocumentClient, PutCommand } = require("@aws-sdk/lib-dynamodb"); // CommonJS import

// Bare-bones DynamoDB Client
const client = new DynamoDBClient({});

// Bare-bones document client
const ddbDocClient = DynamoDBDocumentClient.from(client); // client is DynamoDB client

await ddbDocClient.send(
  new PutCommand({
    TableName,
    Item: {
      id: "1",
      content: "content from DynamoDBDocumentClient",
    },
  })
);
```

### `Undefined` values in when marshalling
- In v2, `undefined` values in objects were automatically omitted during the marshalling process to DynamoDB.
- In v3, the default marshalling behavior in `@aws-sdk/lib-dynamodb` has changed: objects with `undefined` values are no longer omitted. To align with v2's functionality, developers must explicitly set the `removeUndefinedValues` to `true` in the `marshallOptions` of the DynamoDB Document Client.

Example:

Adapted (not in the official docs): commas are added after `content: undefined` and after the `Item` object (the source has a missing comma and a stray semicolon), so that the example is valid JavaScript.

```javascript
import { DynamoDBClient } from "@aws-sdk/client-dynamodb";
import { DynamoDBDocumentClient, PutCommand } from "@aws-sdk/lib-dynamodb";

const client = new DynamoDBClient({});

// The DynamoDBDocumentClient is configured to handle undefined values properly
const ddbDocClient = DynamoDBDocumentClient.from(client, {
  marshallOptions: {
    removeUndefinedValues: true
  }
});

await ddbDocClient.send(
  new PutCommand({
    TableName,
    Item: {
      id: "123",
      content: undefined, // This value will be automatically omitted.
      array: [1, undefined], // The undefined value will be automatically omitted.
      map: { key: undefined }, // The "key" will be automatically omitted.
      set: new Set([1, undefined]), // The undefined value will be automatically omitted.
    },
  })
);
```

More examples and configurations are available in the [package README](https://github.com/aws/aws-sdk-js-v3/blob/main/lib/lib-dynamodb/README.md).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-dynamodb-doc-client.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-dynamodb-doc-client.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Adapted from the official docs: in the `removeUndefinedValues` example, a comma is added after `content: undefined` and the `Item` object is closed with `}` followed by a comma instead of `};`. `TableName` is the source's placeholder variable.
- Boundary: the Amazon DynamoDB here is AWS. Upstash Redis and Google Cloud's NoSQL databases are covered by the `upstash` and `gcp-databases-nosql` skills. The DynamoDB API itself is covered by the `aws-dynamodb` skill.

## Related

- [migrate-to-v3](./README.md)
- [Client constructors](./migrate-client-constructors.md)
- [Credential providers](./migrate-credential-providers.md)
- [Amazon S3 considerations](./migrate-s3.md)
- [Waiters and signers](./migrate-waiters-signers.md)
- [Notes on specific service clients](./migrate-service-client-notes.md)
