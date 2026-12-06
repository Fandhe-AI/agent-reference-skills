---
source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html
---

# Response streaming for Lambda Event Functions

## Signature / Usage

Lambda functions can natively stream response payloads back to clients through [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) or by using the [InvokeWithResponseStream](https://docs.aws.amazon.com/lambda/latest/api/API_InvokeWithResponseStream.html) API (through the AWS SDK or direct API calls). Your Lambda function can also stream response payloads through the [Amazon API Gateway proxy integration](https://docs.aws.amazon.com/apigateway/latest/developerguide/response-transfer-mode-lambda.html), which uses the [InvokeWithResponseStream](https://docs.aws.amazon.com/lambda/latest/api/API_InvokeWithResponseStream.html) API to invoke your function. Response streaming can benefit latency sensitive applications by improving time to first byte (TTFB) performance. This is because you can send partial responses back to the client as they become available. Additionally, response streaming functions can return payloads up to 200 MB, compared to the 6 MB maximum for buffered responses.

Streaming a response also means that your function doesn't need to fit the entire response in memory. For very large responses, this can reduce the amount of memory you need to configure for your function. To help choose between function URLs and API Gateway for your use case, see [Select a method to invoke your Lambda Event Function using an HTTP request](https://docs.aws.amazon.com/lambda/latest/dg/furls-http-invoke-decision.html).

> [!NOTE]
> Lambda response streaming is not yet available in all AWS Regions. For feature availability by Region, see Builder Center's [AWS Capabilities by Region](https://builder.aws.com/build/capabilities).

The speed at which Lambda streams your responses depends on the response size. The streaming rate for the first 6 MB of your function's response is uncapped. For responses larger than 6 MB, the remainder of the response is subject to a bandwidth cap. For more information on streaming bandwidth, see [Bandwidth limits for response streaming](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html#config-rs-bandwidth-cap).

Streaming responses incur cost and streamed responses are not interrupted or stopped when the invoking client connection is broken. Customers are billed for the full function duration, so customers should exercise caution when configuring long function timeouts.

Lambda supports response streaming on Node.js managed runtimes. For other languages, including Python, you can [use a custom runtime with a custom Runtime API integration](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html#runtimes-custom-response-streaming) to stream responses or use the [Lambda Web Adapter](https://github.com/awslabs/aws-lambda-web-adapter).

> [!NOTE]
> When testing your function through the Lambda console, you'll always see responses as buffered.

To learn how to write streaming functions, see [Writing response streaming-enabled Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/config-rs-write-functions.html). To invoke streaming functions through function URLs, see [Invoking a response streaming enabled function using Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/config-rs-invoke-furls.html). For a step-by-step walkthrough, see [Tutorial: Creating a response streaming Lambda function with a function URL](https://docs.aws.amazon.com/lambda/latest/dg/response-streaming-tutorial.html).

### Bandwidth limits for response streaming

The first 6 MB of your function's response payload has uncapped bandwidth. After this initial burst, Lambda streams your response at a maximum rate of 2 MBps. If your function responses never exceed 6 MB, then this bandwidth limit never applies.

> [!NOTE]
> Bandwidth limits only apply to your function's response payload, and not to network access by your function.

The rate of uncapped bandwidth varies depending on a number of factors, including your function's processing speed. You can normally expect a rate higher than 2 MBps for the first 6 MB of your function's response. If your function is streaming a response to a destination outside of AWS, the streaming rate also depends on the speed of the external internet connection.

### VPC compatibility with response streaming

When using Lambda functions in a VPC environment, there are important considerations for response streaming:
- Lambda function URLs do not support response streaming within a VPC environment.
- You can use response streaming within a VPC by invoking your Lambda function through the AWS SDK using the `InvokeWithResponseStream` API. This requires setting up the appropriate VPC endpoints for Lambda.
- For VPC environments, you'll need to create an interface VPC endpoint for Lambda to enable communication between your resources in the VPC and the Lambda service.

A typical architecture for response streaming in a VPC might include:

```
Client in VPC -> Interface VPC endpoint for Lambda -> Lambda function -> Response streaming back through the same path
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): the in-page fragment links (`#config-rs-bandwidth-cap`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html#<fragment>); the wording is unchanged.

## Related

- [configuring-event-functions](./README.md)
- [config-rs-write-functions](./config-rs-write-functions.md)
- [config-rs-invoke-furls](./config-rs-invoke-furls.md)
