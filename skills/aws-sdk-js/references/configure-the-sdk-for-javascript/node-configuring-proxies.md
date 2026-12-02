---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-configuring-proxies.html
---

# Configure proxies for Node.js

## Signature / Usage

If you can't directly connect to the internet, the SDK for JavaScript supports use of HTTP or HTTPS proxies through a third-party HTTP agent.

To find a third-party HTTP agent, search for "HTTP proxy" at [npm](https://www.npmjs.com/).

To install a third-party HTTP agent proxy, enter the following at the command prompt, where {{PROXY}} is the name of the `npm` package.

```sh
npm install {{PROXY}} --save
```

To use a proxy in your application, use the `httpAgent` and ` httpsAgent` property, as shown in the following example for a DynamoDB client.

```javascript
import { DynamoDBClient } from '@aws-sdk/client-dynamodb';
import { NodeHttpHandler } from "@smithy/node-http-handler";
import { HttpsProxyAgent } from "hpagent";
const agent = new HttpsProxyAgent({ proxy: "http://internal.proxy.com" });
const dynamodbClient = new DynamoDBClient({
    requestHandler: new NodeHttpHandler({
        httpAgent: agent,
        httpsAgent: agent
    }),
});
```

> [!NOTE]
> `httpAgent` is not the same as `httpsAgent`, and since most calls from the client will be to `https`, both should be set.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-configuring-proxies.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-configuring-proxies.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)

## Related

- [configure-the-sdk-for-javascript](./README.md)
- [Reuse connections with keep-alive in Node.js](./node-reusing-connections.md)
- [Register certificate bundles in Node.js](./node-registering-certs.md)
