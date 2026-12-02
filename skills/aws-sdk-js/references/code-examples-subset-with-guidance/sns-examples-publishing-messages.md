---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sns-examples-publishing-messages.html
---

# Publishing Messages in Amazon SNS

## Signature / Usage

**This Node.js code example shows:**

- How to publish messages to an Amazon SNS topic.

### The Scenario

In this example, you use a series of Node.js modules to publish messages from Amazon SNS to topic endpoints, emails, or phone numbers. The Node.js modules use the SDK for JavaScript to send messages using this method of the `SNS` client class:

- [`PublishCommand`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/Package/-aws-sdk-client-sns/Class/PublishCommand/)

### Prerequisite Tasks

To set up and run this example, you must first complete these tasks:

- Set up the project environment to run these Node TypeScript examples, and install the required AWS SDK for JavaScript and third-party modules. Follow the instructions on[GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/sns/README.md).
- Create a shared configurations file with your user credentials. For more information about providing a shared credentials file, see [Shared config and credentials files](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html) in the *AWS SDKs and Tools Reference Guide*.

> [!IMPORTANT]
> These examples demonstrate how to import/export client service objects and command using ECMAScript6 (ES6).
> This requires Node.js version 13.x or higher. To download and install the latest version of Node.js, see [Node.js downloads.](https://nodejs.org/en/download).
> If you prefer to use CommonJS syntax, see [JavaScript ES6/CommonJS syntax](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-example-javascript-syntax.html).

### Publishing a Message to an SNS Topic

In this example, use a Node.js module to publish a message to an Amazon SNS topic.

Create a `libs` directory, and create a Node.js module with the file name `snsClient.js`. Copy and paste the code below into it, which creates the Amazon SNS client object. Replace {{REGION}} with your AWS Region.

```javascript
import { SNSClient } from "@aws-sdk/client-sns";

// The AWS Region can be provided here using the `region` property. If you leave it blank
// the SDK will default to the region set in your AWS config.
export const snsClient = new SNSClient({});
```

This example code can be found [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/sns/libs/snsClient.js).

 Create a Node.js module with the file name `publish-topic.js`. Configure the SDK as previously shown.

Create an object containing the parameters for publishing a message, including the message text and the Amazon Resource Name (ARN) of the Amazon SNStopic. For details on available SMS attributes, see [SetSMSAttributes](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/SNS.html#setSMSAttributes-property).

Pass the parameters to the `PublishCommand` method of the `SNS` client class. create an asynchronous function invoking an Amazon SNS client service object, passing the parameters object.

> [!NOTE]
> Replace {{MESSAGE\_TEXT}} with the message text, and {{TOPIC\_ARN}} with the ARN of the SNS topic.

Adapted (not in the official docs): in the examples on this page, the client import is `./libs/snsClient.js` (the `libs` directory is created next to the example module, as described above; the source imports `../libs/snsClient.js`), and a call to the exported function is added at the end of each example so that the `node` command performs the operation.

```javascript
import { PublishCommand } from "@aws-sdk/client-sns";
import { snsClient } from "./libs/snsClient.js";

/**
 * @param {string} message - The message to send as a string. With the `json` `MessageStructure`,
 *                           pass a JSON string (for example `JSON.stringify({ default: "..." })`).
 * @param {string} topicArn - The ARN of the topic to which you would like to publish.
 */
export const publish = async (
  message = "Hello from SNS!",
  topicArn = "TOPIC_ARN",
) => {
  const response = await snsClient.send(
    new PublishCommand({
      Message: message,
      TopicArn: topicArn,
    }),
  );
  console.log(response);
  // {
  //   '$metadata': {
  //     httpStatusCode: 200,
  //     requestId: 'e7f77526-e295-5325-9ee4-281a43ad1f05',
  //     extendedRequestId: undefined,
  //     cfId: undefined,
  //     attempts: 1,
  //     totalRetryDelay: 0
  //   },
  //   MessageId: 'xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx'
  // }
  return response;
};

publish();
```

To run the example, enter the following at the command prompt.

```javascript
node publish-topic.js
```

This example code can be found [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/sns/actions/publish-topic.js).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sns-examples-publishing-messages.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sns-examples-publishing-messages.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD039): spaces inside link text such as `[ GitHub]` were removed; the wording is unchanged.
- Adapted from the official docs: the client import path is `./libs/snsClient.js` instead of `../libs/snsClient.js` (matches the described `libs` placement), and a call to the defined function is added at the end of each example so that running it with `node` actually calls AWS (the source only defines and exports the function).
- Adapted from the official docs: the JSDoc of `publish` says `message` can be a plain string or an object; `PublishCommand` `Message` is a string, so objects must be serialized with `JSON.stringify` (and `MessageStructure: "json"`).

## Related

- [code-examples-subset-with-guidance](./README.md)
- [SDK for JavaScript code examples](./sdk-code-samples.md)
- [Managing Topics in Amazon SNS](./sns-examples-managing-topics.md)
- [Managing Subscriptions in Amazon SNS](./sns-examples-subscribing-unsubscribing-topics.md)
- [Sending SMS Messages with Amazon SNS](./sns-examples-sending-sms.md)
