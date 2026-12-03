---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-service-client-notes.html
---

# Notes on specific service clients

## Signature / Usage

### AWS Lambda

Lambda invocations response type differs in v2 and v3.

```javascript
// v2
import { Lambda } from "@aws-sdk/client-lambda";
import AWS from "aws-sdk";

const lambda = new AWS.Lambda({ {{REGION}} });
const invoke = await lambda.invoke({
  FunctionName: "echo",
  Payload: JSON.stringify({ message: "hello" }),
}).promise();

// in v2, Lambda::invoke::Payload is automatically converted to string via a
// specific code customization.
const payloadIsString = typeof invoke.Payload === "string";
console.log("Invoke response payload type is string:", payloadIsString);

const payloadObject = JSON.parse(invoke.Payload);
console.log("Invoke response object", payloadObject);
```

```javascript
// v3
const lambda = new Lambda({ {{REGION}} });
const invoke = await lambda.invoke({
  FunctionName: "echo",
  Payload: JSON.stringify({ message: "hello" }),
});

// in v3, Lambda::invoke::Payload is not automatically converted to a string.
// This is to reduce the number of customizations that create inconsistent behaviors.
const payloadIsByteArray = invoke.Payload instanceof Uint8Array;
console.log("Invoke response payload type is Uint8Array:", payloadIsByteArray);

// To maintain the old functionality, only one additional method call is needed:
// v3 adds a method to the Uint8Array called transformToString.
const payloadObject = JSON.parse(invoke.Payload.transformToString());
console.log("Invoke response object", payloadObject);
```

### Amazon SQS

#### MD5 Checksum

To skip computation of MD5 checksums of message bodies, set `md5` to *false* on the configuration object. Otherwise, the SDK by default will calculate the checksum for sending messages, as well as validating the checksum for retrieved messages.

```javascript
// Example: Skip MD5 checksum in Amazon SQS
import { SQS } from "@aws-sdk/client-sqs";

new SQS({
  md5: false // note: only available in v3.547.0 and higher
});
```

When using a custom `QueueUrl` in Amazon SQS operations that have this as an input parameter, in v2 it was possible to supply a custom `QueueUrl` which would override the Amazon SQS Client's default endpoint.

#### Multi-region messages

You should use one client per region in v3. The AWS region is meant to be initialized at the client level and not changed between requests.

```typescript
import { SQS } from "@aws-sdk/client-sqs";

const sqsClients = {
  "us-east-1": new SQS({ region: "us-east-1" }),
  "us-west-2": new SQS({ region: "us-west-2" }),
};

const queues = [
  { region: "us-east-1", url: "https://sqs.us-east-1.amazonaws.com/{AWS_ACCOUNT}/MyQueue" },
  { region: "us-west-2", url: "https://sqs.us-west-2.amazonaws.com/{AWS_ACCOUNT}/MyOtherQueue" },
];

for (const { region, url } of queues) {
  const params = {
    MessageBody: "Hello",
    QueueUrl: url,
  };
  await sqsClients[region].sendMessage(params);
}
```

#### Custom endpoint

In v3, when using a custom endpoint, i.e. one that differs from the default public Amazon SQS endpoints, you should always set the endpoint on the Amazon SQS Client as well as the ` QueueUrl` field.

Adapted (not in the official docs): `sendMessage` takes `MessageBody`; the source used `Message`, which is not an SQS input member.

```typescript
import { SQS } from "@aws-sdk/client-sqs";

const sqs = new SQS({
  // client endpoint should be specified in v3 when not the default public SQS endpoint for your region.
  // This is required for versions <= v3.506.0
  // This is optional but recommended for versions >= v3.507.0 (a warning will be emitted)
  endpoint: "https://my-custom-endpoint:8000/",
});

await sqs.sendMessage({
  QueueUrl: "https://my-custom-endpoint:8000/1234567/MyQueue",
  MessageBody: "hello",
});
```

If you are not using a custom endpoint, then you do not need to set `endpoint` on the client.

Adapted (not in the official docs): `MessageBody` replaces the source's `Message` (see above).

```typescript
import { SQS } from "@aws-sdk/client-sqs";

const sqs = new SQS({
  region: "us-west-2",
});

await sqs.sendMessage({
  QueueUrl: "https://sqs.us-west-2.amazonaws.com/1234567/MyQueue",
  MessageBody: "hello",
});
```

## Options / Props

### Supplemental documentation

The following table includes links to supplemental documentation that will help you use and understand the AWS SDK for JavaScript (v3).

| Name | Notes |
| --- | --- |
| [SDK Clients](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/CLIENTS.md) | Information about initializing an SDK client and common configurable constructor parameters. |
| [Upgrading Notes (2.x to 3.x)](https://github.com/aws/aws-sdk-js-v3/blob/main/UPGRADING.md) | Information regarding upgrading from AWS SDK for JavaScript (v2). |
| [Using the AWS SDK for JavaScript (v3) on AWS Lambda Node.js runtimes](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/AWS_LAMBDA.md) | Best practices for working within AWS Lambda using the AWS SDK for JavaScript (v3). |
| [Performance](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/performance/README.md) | Information on how the AWS SDK team has optimized performance of the SDK and includes tips for configuring the SDK to run efficiently. |
| [TypeScript](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/TYPESCRIPT.md) | TypeScript tips and FAQs related to the AWS SDK for JavaScript (v3). |
| [Error Handling](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/ERROR_HANDLING.md) | Tips for dealing with errors related to the AWS SDK for JavaScript (v3). |
| [Effective Practices](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/EFFECTIVE_PRACTICES.md) | General recommendations for using the AWS SDK for JavaScript (v3). |

## Notes

- Adapted from the official docs: the two SQS `sendMessage` examples under "Custom endpoint" passed `Message`; the SQS `SendMessage` input has `MessageBody`, so they now use `MessageBody`.
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-service-client-notes.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-service-client-notes.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-supp-docs.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-supp-docs.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "Supplemental documentation" (decision 2026-12-02).
- Merged: the table of supplemental documentation (links to the `aws-sdk-js-v3` repository on GitHub) is the "Supplemental documentation" section under Options / Props.

## Related

- [migrate-to-v3](./README.md)
- [Client constructors](./migrate-client-constructors.md)
- [Credential providers](./migrate-credential-providers.md)
- [Amazon S3 considerations](./migrate-s3.md)
- [DynamoDB document client](./migrate-dynamodb-doc-client.md)
- [Waiters and signers](./migrate-waiters-signers.md)
