---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-code-samples.html
---

# SDK for JavaScript code examples

## Signature / Usage

The topics in this section contain examples of how to use the AWS SDK for JavaScript with the APIs of various services to carry out common tasks.

Find the source code for these examples and others in the [AWS Code Examples Repository on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples). To propose a new code example for the AWS documentation team to consider producing, create a request. The team is looking to produce code examples that cover broader scenarios and use cases, versus simple code snippets that cover only individual API calls. For instructions, see the *Authoring code* section in the [contributing guidelines on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/CONTRIBUTING.md).

> [!IMPORTANT]
> These examples use ECMAScript6 import/export syntax.
> This require Node.js version 14.17 or higher. To download and install the latest version of Node.js, see [Node.js downloads.](https://nodejs.org/en/download) .
> If you prefer to use CommonJS syntax, see [JavaScript ES6/CommonJS syntax](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-example-javascript-syntax.html) for conversion guidelines.

Snippet taken from https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-example-javascript-syntax.html

```javascript
import { CreateBucketCommand } from "@aws-sdk/client-s3";
import { s3 } from "./libs/s3Client.js";
```

### AWS Lambda examples

AWS Lambda is a serverless compute service that lets you run code without provisioning or managing servers, creating workload-aware cluster scaling logic, maintaining event integrations, or managing runtimes.

Adapted (not in the official docs): the source names `LambdaService`, which does not exist in SDK v3; the client is `LambdaClient` (or the aggregated `Lambda`) from `@aws-sdk/client-lambda`.

The JavaScript API for AWS Lambda is exposed through the [LambdaClient](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/Package/-aws-sdk-client-lambda/) client class.

- [Invoking Lambda with API Gateway](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/api-gateway-invoking-lambda-example.html)
- [Creating scheduled events to execute AWS Lambda functions](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/scheduled-events-invoking-lambda-example.html)

### Amazon Lex examples

Amazon Lex is an AWS service for building conversational interfaces into applications using voice and text.

The JavaScript API for Amazon Lex is exposed through the [Lex Runtime Service](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/Package/-aws-sdk-client-lex-runtime-service/) client class.

- [Building an Amazon Lex chatbot](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html)

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-code-samples.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-code-samples.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lambda-examples.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lambda-examples.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "AWS Lambda examples" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-examples.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-examples.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "Amazon Lex examples" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-example-javascript-syntax.html (retrieved 2026-12-02): this page has no code of its own; the Important callout sends readers to that page for the ES6 to CommonJS conversion, and the snippet is the ES6 `import` pair it converts.
- Adapted from the official docs: the source names the `LambdaService` client class, which does not exist in SDK v3; the text now says `LambdaClient`.
- Merged: the Lambda and Lex index pages are `###` sections below; the example pages they list are [Invoking Lambda with API Gateway](./api-gateway-invoking-lambda-example.md), [Creating scheduled events to execute AWS Lambda functions](./scheduled-events-invoking-lambda-example.md) and [Building an Amazon Lex chatbot](./lex-bot-example.md).
- Source inconsistency: the Important callout says "Node.js version 14.17 or higher", while `sdk-example-javascript-syntax.html` and the example pages in this category say "Node.js version 13.x or higher" (retrieved 2026-12-02). Both are kept as written.

## Related

- [code-examples-subset-with-guidance](./README.md)
- [JavaScript ES6/CommonJS syntax](./sdk-example-javascript-syntax.md)
- [Invoking Lambda with API Gateway](./api-gateway-invoking-lambda-example.md)
- [Creating scheduled events to execute AWS Lambda functions](./scheduled-events-invoking-lambda-example.md)
- [Building an Amazon Lex chatbot](./lex-bot-example.md)
