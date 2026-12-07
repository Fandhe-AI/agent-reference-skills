---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.html
---

# Node.js and DAX

## Signature / Usage

The DAX SDK for Node.js v3.x is compatible with [AWS SDK for Node.js v3.x](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/introduction/). The DAX SDK for Node.js v3.x supports the use of [aggregated](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/introduction/#high-level-concepts) clients. Note that DAX doesn't support the creation of bare-bones clients. For more information about unsupported features, see [Features not in parity with AWS SDK V3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.html#DAX.client.run-application-nodejs-3-not-in-parity).

Follow these steps to run the Node.js sample application on your Amazon EC2 instance.

**To run the Node.js sample for DAX**

1. Install the DaxDocument Node.js client using the node package manager (`npm`).

   ```
   npm install @amazon-dax-sdk/lib-dax
   ```

### Features not in parity with AWS SDK V3
- [Bare-bones](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/introduction/#high-level-concepts) clients – Dax Node.js V3 doesn’t support bare-bones clients.

  Adapted (not in the official docs): `endpoints: [...]` is `endpoint` (string), the V3 option.

  ```javascript
  const dynamoDBClient = new DynamoDBClient({ region: 'us-west-2' });
  const regularParams = {
      TableName: 'TryDaxTable',
      Key: {
          pk: 1,
          sk: 1
      }
  };
  // The DynamoDB client supports the send operation.
  const dynamoResult = await dynamoDBClient.send(new GetCommand(regularParams));

  // However, the DaxDocument client does not support the send operation.
  const daxClient = new DaxDocument({
      endpoint: 'your-dax-endpoint',
      region: 'us-west-2',
  });

  const params = {
      TableName: 'TryDaxTable',
      Key: {
          pk: 1,
          sk: 1
      }
  };

  // This will throw an error - send operation is not supported for DAX. Please refer to documentation.
  const result = await daxClient.send(new GetCommand(params));
  console.log(result);
  ```
- [Middleware Stack](https://aws.amazon.com/blogs/developer/middleware-stack-modular-aws-sdk-js/) – Dax Node.js V3 doesn’t support using Middleware functions.

  Adapted (not in the official docs): `=>>` is corrected to `=>`, and `endpoints: [...]` to `endpoint` (string).

  ```javascript
  const dynamoDBClient = new DynamoDBClient({ region: 'us-west-2' });
  // The DynamoDB client supports the middlewareStack.
  dynamoDBClient.middlewareStack.add(
    (next, context) => async (args) => {
      console.log("Before operation:", args);
      const result = await next(args);
      console.log("After operation:", result);
      return result;
    },
    {
      step: "initialize", // or "build", "finalizeRequest", "deserialize"
      name: "loggingMiddleware",
    }
  );

  // However, the DaxDocument client does not support the middlewareStack.
  const daxClient = new DaxDocument({
      endpoint: 'your-dax-endpoint',
      region: 'us-west-2',
  });

  // This will throw an error - custom middleware and middlewareStacks are not supported for DAX. Please refer to documentation.
  daxClient.middlewareStack.add(
    (next, context) => async (args) => {
      console.log("Before operation:", args);
      const result = await next(args);
      console.log("After operation:", result);
      return result;
    },
    {
      step: "initialize", // or "build", "finalizeRequest", "deserialize"
      name: "loggingMiddleware",
    }
  );
  ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): links to anchors of the source page that are not headings here (`#DAX...`) are written with the absolute URL of the source page; the anchors are unchanged.
- Omitted: step 1 "Set up Node.js on your Amazon EC2 instance" (installing `nvm` with `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash`, then `nvm install 18`, `nvm use 18` and the version check), because the source pipes a remote script into `bash`, and `nvm` is not loaded into the current shell after the install script, so the following `nvm` commands fail as written; making the step work needs a step that the source does not have. The AWS SDK for JavaScript Developer Guide describes setting up Node.js on an Amazon EC2 instance (https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up-node-on-ec2-instance.html).
- Omitted: the "TryDax sample code" procedure (copy TryDax.js, find the cluster endpoint, run `node TryDax.js` with and without the endpoint, and its sample output), because TryDax.js (dax-client-tutorial-trydax.md) uses `import` statements and the procedure has no step that makes Node.js 18 load it as an ES module, so `node TryDax.js` fails as written.
- Adapted (not in the official docs): the middleware example of "Features not in parity with AWS SDK V3" has `=>>` in the source (`(next, context) =>> async (args) => {`), which is a syntax error; the other arrow functions of the same example use `=>`, which is used here. The two `DaxDocument` examples use `endpoint: 'your-dax-endpoint'` (a string) instead of the source `endpoints: [...]`, because the DAX JS SDK client defaults of the same guide (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX-client-config-JS.html, retrieved 2026-12-02) list `endpoint` (required, `string`).

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-configure-ec2-instance](./dax-client-configure-ec2-instance.md)
- [dax-client-config-js](./dax-client-config-js.md)
