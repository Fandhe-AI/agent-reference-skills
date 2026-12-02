---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started-nodejs.html
---

# Get started with Node.js

## Signature / Usage

This guide shows you how to initialize an NPM package, add a service client to your package, and use the JavaScript SDK to call a service action.

### The scenario

**Create a new NPM package with one main file that does the following:**

- Creates an Amazon Simple Storage Service bucket
- Puts an object in the Amazon S3 bucket
- Reads the object in the Amazon S3 bucket
- Confirms if the user wants to delete resources

### Prerequisites

Before you can run the example, you must do the following:

- Configure your SDK authentication. For more information, see [SDK authentication with AWS](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-your-credentials.html).
- Install [Node.js](https://nodejs.org/en/download). AWS recommends using the Active LTS version of Node.js for development.

### Step 1: Set up the package structure and installing client packages

To set up the package structure and install the client packages:

1. Create a new folder `nodegetstarted` to contain the package.

1. From the command line, navigate to the new folder.

1. Run the following command to create a default `package.json` file:

   ```sh
   npm init -y
   ```

1. Run the following command to install the Amazon S3 client package:

   ```sh
   npm i @aws-sdk/client-s3
   ```

1. Add `"type": "module"` to the `package.json` file. This tells Node.js to use modern ESM syntax. The final `package.json` should look similar to the following:

   ```javascript
   {
     "name": "example-javascriptv3-get-started-node",
     "version": "1.0.0",
     "description": "This guide shows you how to initialize an NPM package, add a service client to your package, and use the JavaScript SDK to call a service action.",
     "main": "index.js",
     "scripts": {
   "test": "vitest run **/*.unit.test.js"
     },
     "author": "Your Name",
     "license": "Apache-2.0",
     "dependencies": {
    "@aws-sdk/client-s3": "^3.420.0"
     },
     "type": "module"
   }
   ```

### Step 2: Add necessary imports and SDK code

Add the following code to a file named `index.js` in the `nodegetstarted` folder.

```javascript
// This is used for getting user input.
import { createInterface } from "node:readline/promises";

import {
  S3Client,
  PutObjectCommand,
  CreateBucketCommand,
  DeleteObjectCommand,
  DeleteBucketCommand,
  paginateListObjectsV2,
  GetObjectCommand,
} from "@aws-sdk/client-s3";

export async function main() {
  // A region and credentials can be declared explicitly. For example
  // `new S3Client({ region: 'us-east-1', credentials: {...} })` would
  //initialize the client with those settings. However, the SDK will
  // use your local configuration and credentials if those properties
  // are not defined here.
  const s3Client = new S3Client({});

  // Create an Amazon S3 bucket. The epoch timestamp is appended
  // to the name to make it unique.
  const bucketName = `test-bucket-${Date.now()}`;
  await s3Client.send(
    new CreateBucketCommand({
      Bucket: bucketName,
    }),
  );

  // Put an object into an Amazon S3 bucket.
  await s3Client.send(
    new PutObjectCommand({
      Bucket: bucketName,
      Key: "my-first-object.txt",
      Body: "Hello JavaScript SDK!",
    }),
  );

  // Read the object.
  const { Body } = await s3Client.send(
    new GetObjectCommand({
      Bucket: bucketName,
      Key: "my-first-object.txt",
    }),
  );

  console.log(await Body.transformToString());

  // Confirm resource deletion.
  const prompt = createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  const result = await prompt.question("Empty and delete bucket? (y/n) ");
  prompt.close();

  if (result === "y") {
    // Create an async iterator over lists of objects in a bucket.
    const paginator = paginateListObjectsV2(
      { client: s3Client },
      { Bucket: bucketName },
    );
    for await (const page of paginator) {
      const objects = page.Contents;
      if (objects) {
        // For every object in each page, delete it.
        for (const object of objects) {
          await s3Client.send(
            new DeleteObjectCommand({ Bucket: bucketName, Key: object.Key }),
          );
        }
      }
    }

    // Once all the objects are gone, the bucket can be deleted.
    await s3Client.send(new DeleteBucketCommand({ Bucket: bucketName }));
  }
}

// Call a function if this file was run directly. This allows the file
// to be runnable without running on import.
import { fileURLToPath } from "node:url";
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  main();
}
```

The example code can be found [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/nodegetstarted/index.js).

### Step 3: Run the example

> [!NOTE]
> Remember to sign in\! If you are using IAM Identity Center to authenticate, remember to sign in using the AWS CLI `aws sso login` command.

1. Run `node index.js`.

1. Choose whether to empty and delete the bucket.

1. If you don't delete the bucket, be sure to manually empty and delete it later.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started-nodejs.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started-nodejs.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- The example creates, uploads to, and deletes an Amazon S3 bucket and its objects (`DeleteObjectCommand`, `DeleteBucketCommand`, with a confirmation prompt). Run it only in an account where that is acceptable.
- Boundary: the Amazon S3 here is AWS. Cloudflare R2, Google Cloud Storage and Supabase Storage are covered by the `cloudflare-storage`, `gcp-storage` and `supabase` skills.

## Related

- [get-started](./README.md)
- [SDK authentication with AWS](./getting-your-credentials.md)
- [Get started in the browser](./getting-started-browser.md)
- [Set credentials in Node.js](../configure-the-sdk-for-javascript/setting-credentials-node.md)
