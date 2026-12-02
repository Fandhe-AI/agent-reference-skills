---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-registering-certs.html
---

# Register certificate bundles in Node.js

## Signature / Usage

The default trust stores for Node.js include the certificates needed to access AWS services. In some cases, it might be preferable to include only a specific set of certificates.

In this example, a specific certificate on disk is used to create an ` https.Agent` that rejects connections unless the designated certificate is provided. The newly created `https.Agent` is then used by the DynamoDB client.

```javascript
import { DynamoDBClient } from "@aws-sdk/client-dynamodb";
import { NodeHttpHandler } from "@smithy/node-http-handler";
import { Agent } from "https";
import { readFileSync } from "fs";
const certs = [readFileSync("/path/to/cert.pem")];
const agent = new Agent({
  rejectUnauthorized: true,
  ca: certs
});
const dynamodbClient = new DynamoDBClient({
  requestHandler: new NodeHttpHandler({
    httpAgent: agent,
    httpsAgent: agent
  })
});
```

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-registering-certs.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-registering-certs.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)

## Related

- [configure-the-sdk-for-javascript](./README.md)
- [Configure proxies for Node.js](./node-configuring-proxies.md)
- [Cross-origin resource sharing (CORS)](./cors.md)
