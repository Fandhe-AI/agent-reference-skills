---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.html
---

# Node.js and DAX

## Signature / Usage

The DAX SDK for Node.js v3.x is compatible with [AWS SDK for Node.js v3.x](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/introduction/). The DAX SDK for Node.js v3.x supports the use of [aggregated](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/introduction/#high-level-concepts) clients. Note that DAX doesn't support the creation of bare-bones clients. For more information about unsupported features, see [Features not in parity with AWS SDK V3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.html#DAX.client.run-application-nodejs-3-not-in-parity).

Follow these steps to run the Node.js sample application on your Amazon EC2 instance.

**To run the Node.js sample for DAX**

1. Set up Node.js on your Amazon EC2 instance, as follows:

   1. Install node version manager (`nvm`).

      Adapted (not in the official docs): the official `curl ... | bash` one-liner is split into download, inspect and run steps, and `. "$HOME/.nvm/nvm.sh"` is added so that `nvm` is loaded into the current shell (the install script runs in a child shell; alternatively, log in again).

      ```sh
      curl -fsSL -o install.sh https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh
      less install.sh
      bash install.sh
      . "$HOME/.nvm/nvm.sh"
      ```

   1. Use nvm to install Node.js.

      ```
      nvm install 18
      ```

   1. Use nvm to use Node 18

      ```
      nvm use 18
      ```

   1. Test that Node.js is installed and running correctly.

      ```
      node -e "console.log('Running Node.js ' + process.version)"
      ```

      This should display the following message.

      `Running Node.js v18.x.x`

1. Install the DaxDocument Node.js client using the node package manager (`npm`).

   ```
   npm install @amazon-dax-sdk/lib-dax
   ```

### TryDax sample code

To evaluate the performance benefits of DynamoDB Accelerator (DAX), follow these steps to run a sample test that compares read operation times between standard DynamoDB and a DAX cluster.

1. After you've set up your workspace and installed the `lib-dax` as a dependency, copy [TryDax.js](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.tutorial-TryDax.html) into your project.

1. TryDax.js uses `import` statements (ES modules). In a new project directory, run `npm pkg set type=module` so that Node.js treats `.js` files as ES modules (or rename the file to `TryDax.mjs` and use `node TryDax.mjs` in the commands below).

1. Run the program against your DAX cluster. To determine the endpoint for your DAX cluster, choose one of the following:
   - **Using the DynamoDB console** — Choose your DAX cluster. The cluster endpoint is shown on the console, as in the following example.

     ```
     dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
     ```
   - **Using the AWS CLI** — Enter the following command.

     ```
     aws dax describe-clusters --query "Clusters[*].ClusterDiscoveryEndpoint"
     ```

     The cluster endpoint is shown in the output, as in the following example.

     ```json
     {
         "Address": "my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com",
         "Port": 8111,
         "URL": "dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com"
     }
     ```

1. Now run the program by specifying the cluster endpoint as a command line parameter.

   ```
   node TryDax.js dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com
   ```

   You should see output similar to the following:

   ```
   Attempting to create table; please wait...
   Successfully created table. Table status: ACTIVE
   Writing data to the table...
   Writing 20 items for partition key:  1
   Writing 20 items for partition key:  2
   Writing 20 items for partition key:  3
   ...
   Running GetItem Test
           Total time: 153555.10 µs - Avg time: 383.89 µs
           Total time: 44679.96 µs - Avg time: 111.70 µs
           Total time: 36885.86 µs - Avg time: 92.21 µs
           Total time: 32467.25 µs - Avg time: 81.17 µs
           Total time: 32202.60 µs - Avg time: 80.51 µs
   Running Query Test
           Total time: 14869.25 µs - Avg time: 2973.85 µs
           Total time: 3036.31 µs - Avg time: 607.26 µs
           Total time: 2468.92 µs - Avg time: 493.78 µs
           Total time: 2062.53 µs - Avg time: 412.51 µs
           Total time: 2178.22 µs - Avg time: 435.64 µs
   Running Scan Test
           Total time: 2395.88 µs - Avg time: 479.18 µs
           Total time: 2207.16 µs - Avg time: 441.43 µs
           Total time: 2443.14 µs - Avg time: 488.63 µs
           Total time: 2038.24 µs - Avg time: 407.65 µs
           Total time: 1972.17 µs - Avg time: 394.43 µs
   Running Pagination Test
   Scan Pagination
   [
     { pk: 1, sk: 1, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 2, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 3, someData: 'XXXXXXXXXX' }
   ]
   [
     { pk: 1, sk: 4, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 5, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 6, someData: 'XXXXXXXXXX' }
   ]
   ...
   Query Pagination
   [
     { pk: 1, sk: 1, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 2, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 3, someData: 'XXXXXXXXXX' }
   ]
   [
     { pk: 1, sk: 4, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 5, someData: 'XXXXXXXXXX' },
     { pk: 1, sk: 6, someData: 'XXXXXXXXXX' }
   ]
   ...
   Attempting to delete table; please wait...
   Successfully deleted table.
   ```

   Take note of the timing information. The number of microseconds required for the `GetItem`,`Query`,`Scan` tests.

1. In this case, you ran the programs against the DAX cluster. Now, you'll run the program again, this time against DynamoDB.

1. Now run the program again, but this time, without the cluster endpoint URL as a command line parameter.

   ```
   node TryDax.js
   ```

   Look at the output and take note of the timing information. The elapsed times for `GetItem`, `Query`, and `Scan` should be significantly lower with DAX as compared to DynamoDB.

### Features not in parity with AWS SDK V3
- [Bare-bones](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/introduction/#high-level-concepts) clients – Dax Node.js V3 doesn’t support bare-bones clients.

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

- Adapted (not in the official docs): the step that sets `"type": "module"` in `package.json` (or uses a `.mjs` file) is added, because TryDax.js starts with `import` and fails as CommonJS on Node.js 18.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-nodejs-3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): links to anchors of the source page that are not headings here (`#DAX...`) are written with the absolute URL of the source page; the anchors are unchanged.
- Adapted (not in the official docs): the official `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash` is split into download, inspect (`less`) and run steps, followed by `. "$HOME/.nvm/nvm.sh"` to load `nvm` into the current shell. The v0.40.1 URL is unchanged; verify the authenticity and integrity of the script before you run it.
- Corrected from the official docs: the middleware example of "Features not in parity with AWS SDK V3" has `=>>` in the source (`(next, context) =>> async (args) => {`), which is a syntax error and is written `=>` here. The two `DaxDocument` examples use `endpoint: 'your-dax-endpoint'` (a string) instead of the source `endpoints: [...]`, because the V3 client option is `endpoint` (see dax-client-config-js.md).

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-configure-ec2-instance](./dax-client-configure-ec2-instance.md)
- [dax-client-config-js](./dax-client-config-js.md)
