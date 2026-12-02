---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/welcome.html
---

# What's the AWS SDK for JavaScript?

## Signature / Usage

Welcome to the AWS SDK for JavaScript Developer Guide. This guide provides general information about setting up and configuring the AWS SDK for JavaScript. It also walks you through examples and tutorial of running various AWS services using the AWS SDK for JavaScript.

The [AWS SDK for JavaScript v3 API Reference Guide](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/) provides a JavaScript API for AWS services. You can use the JavaScript API to build libraries or applications for [Node.js](https://nodejs.org/en/) or the browser.

### Get started with the SDK

If you’re ready to get hands-on with the SDK, follow the examples at [Get started with the AWS SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started.html).

To set up your development environment, see [Set up the SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up.html).

If you’re currently using version 2.x of SDK for JavaScript, see [Migrate to v3](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrating.html) for specific guidance.

If you’re looking for code examples for AWS services, see [SDK for JavaScript (v3) code examples](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/javascript_code_examples.html).

### Maintenance and support for SDK major versions

For information about maintenance and support for SDK major versions and their underlying dependencies, see the following in the [AWS SDKs and Tools Reference Guide](https://docs.aws.amazon.com/sdkref/latest/guide/overview.html):

- [AWS SDKs and tools maintenance policy](https://docs.aws.amazon.com/sdkref/latest/guide/maint-policy.html)
- [AWS SDKs and tools version support matrix](https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html)

### Using the SDK with Node.js

Node.js is a cross-platform runtime for running server-side JavaScript applications. You can set up Node.js on an Amazon Elastic Compute Cloud (Amazon EC2) instance to run on a server. You can also use Node.js to write on-demand AWS Lambda functions.

Using the SDK for Node.js differs from the way in which you use it for JavaScript in a web browser. The difference comes from the way in which you load the SDK and in how you obtain the credentials needed to access specific web services. When use of particular APIs differs between Node.js and the browser, we call out those differences.

### Using the SDK with AWS Amplify

For browser-based web, mobile, and hybrid apps, you can also use the [AWS Amplify library on GitHub](https://github.com/aws/aws-amplify). It extends the SDK for JavaScript, providing a declarative interface.

> [!NOTE]
> Frameworks such as Amplify might not offer the same browser support as the SDK for JavaScript. See the framework's documentation for details.

### Using the SDK with web browsers

All major web browsers support execution of JavaScript. JavaScript code that is running in a web browser is often called *client-side JavaScript*.

For a list of browsers that are supported by the AWS SDK for JavaScript, see [Supported web browsers](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up.html#browsers-supported).

Using the SDK for JavaScript in a web browser differs from the way in which you use it for Node.js. The difference comes from the way in which you load the SDK and in how you obtain the credentials needed to access specific web services. When use of particular APIs differs between Node.js and the browser, we call out those differences.

#### Using browsers in V3

V3 enables you to bundle and include in the browser only the SDK for JavaScript files you require, reducing overhead.

To use V3 of the SDK for JavaScript in your HTML pages, you must bundle the required client modules and all required JavaScript functions into a single JavaScript file using Webpack, and add it in a script tag in the `<head>` of your HTML pages. For example:

```html
<script src="./main.js"></script>
```

> [!NOTE]
> For more information about Webpack, see [Bundle applications with webpack](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html).

To use V2 of the SDK for JavaScript, you add a script tag that points to the latest version of the V2 SDK instead. For more information, see the [sample](https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/getting-started-browser.html#getting-started-browser-write-sample) in the AWS SDK for JavaScript Developer Guide v2.

#### Common use cases

Using the SDK for JavaScript in browser scripts makes it possible to realize a number of compelling use cases. Here are several ideas for things you can build in a browser application by using the SDK for JavaScript to access various web services.

- Build a custom console to AWS services in which you access and combine features across Regions and services to best meet your organizational or project needs.
- Use Amazon Cognito Identity to enable authenticated user access to your browser applications and websites, including use of third-party authentication from Facebook and others.
- Use Amazon Kinesis to process click streams or other marketing data in real time.
- Use Amazon DynamoDB for serverless data persistence, such as individual user preferences for website visitors or application users.
- Use AWS Lambda to encapsulate proprietary logic that you can invoke from browser scripts without downloading and revealing your intellectual property to users.

#### About the examples

You can browse the SDK for JavaScript examples in the [AWS Code Example Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/master/javascriptv3/example_code).

#### Resources

In addition to this guide, the following online resources are available for SDK for JavaScript developers:

- [AWS SDK for JavaScript V3 API Reference Guide](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/)
- [AWS SDKs and Tools Reference Guide](https://docs.aws.amazon.com/sdkref/latest/guide/): Contains settings, features, and other foundational concepts common among AWS SDKs.
- [JavaScript Developer Blog](https://aws.amazon.com/blogs/developer/category/programing-language/javascript/)
- [AWS re:Post](https://repost.aws/en/search/content?globalSearch=aws-sdk-js)
- [JavaScript examples in the AWS Code Library](https://docs.aws.amazon.com/code-library/latest/ug/javascript_3_code_examples.html)
- [AWS Code Example Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/master/javascriptv3/example_code)
- [Gitter channel](https://gitter.im/aws/aws-sdk-js)
- [Stack Overflow](https://stackoverflow.com/search?tab=newest&q=aws-sdk-js)
- [Stack Overflow questions taggedAWS -sdk-js](https://stackoverflow.com/questions/tagged/aws-sdk-js?sort=newest)
- GitHub
  - [SDK Source](https://github.com/aws/aws-sdk-js-v3/)
  - [Documentation Source](https://github.com/awsdocs/aws-sdk-for-javascript-v3)

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/welcome.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/welcome.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Boundary: this page is the guide for the AWS SDK for JavaScript v3 (`@aws-sdk/client-*`). The Amazon Bedrock provider of the Vercel AI SDK is covered by the `vercel-ai-sdk` skill, not here.

## Related

- [overview](./README.md)
- [Set up the SDK for JavaScript](./setting-up.md)
