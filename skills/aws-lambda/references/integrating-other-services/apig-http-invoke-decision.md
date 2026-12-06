---
source: https://docs.aws.amazon.com/lambda/latest/dg/apig-http-invoke-decision.html
---

# Select a method to invoke your Lambda Event Function using an HTTP request

## Signature / Usage

Many common use cases for Lambda involve invoking your Event Function using an HTTP request. For example, you might want a web application to invoke your function through a browser request. Lambda Event Functions can also be used to create full REST APIs, handle user interactions from mobile apps, process data from external services via HTTP calls, or create custom webhooks.

The following sections explain what your choices are for invoking Lambda through HTTP and provide information to help you make the right decision for your particular use case.

### What are your choices when selecting an HTTP invoke method?

Lambda offers two main methods to invoke a function using an HTTP request - [function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) and [API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html). The key differences between these two options are as follows:
- **Lambda function URLs** provide a simple, direct HTTP endpoint for a Lambda Event Function. They are optimized for simplicity and cost-effectiveness and provide the fastest path to expose a Lambda Event Function via HTTP.
- **API Gateway** is a more advanced service for building fully-featured APIs. API Gateway is optimized for building and managing productions APIs at scale and provides comprehensive tools for security, monitoring, and traffic management.

### Recommendations if you already know your requirements

If you're already clear on your requirements, here are our basic recommendations:

We recommend **[function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html)** for simple applications or prototyping where you only need basic authentication methods and request/response handling and where you want to keep costs and complexity to a minimum.

**[API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html)** is a better choice for production applications at scale or for cases where you need more advanced features like [OpenAPI Description](https://www.openapis.org/) support, a choice of authentication options, custom domain names, or rich request/response handling including throttling, caching, and request/response transformation.

### What to consider when selecting a method to invoke your Lambda Event Function

When selecting between function URLs and API Gateway, you need to consider the following factors:
- Your authentication needs, such as whether you require OAuth or Amazon Cognito to authenticate users
- Your scaling requirements and the complexity of the API you want to implement
- Whether you need advanced features such as request validation and request/response formatting
- Your monitoring requirements
- Your cost goals

By understanding these factors, you can select the option that best balances your security, complexity, and cost requirements.

The following information summarizes the main differences between the two options.

#### Authentication
- **Function URLs** provide basic authentication options through AWS Identity and Access Management (IAM). You can configure your endpoints to be either public (no authentication) or to require IAM authentication. With IAM authentication, you can use standard AWS credentials or IAM roles to control access. While straightforward to set up, this approach provides limited options compared with other authenticaton methods.
- **API Gateway** provides access to a more comprehensive range of authentication options. As well as IAM authentication, you can use [Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) (custom authentication logic), [Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html) user pools, and OAuth2.0 flows. This flexibility allows you to implement complex authentication schemes, including third-party authentication providers, token-based authentication, and multi-factor authentication.

#### Request/response handling
- **Function URLs** provide basic HTTP request and response handling. They support standard HTTP methods and include built-in cross-origin resource sharing (CORS) support. While they can handle JSON payloads and query parameters naturally, they don't offer request transformation or validation capabilities. Response handling is similarly straightforward – the client receives the response from your Lambda Event Function exactly as Lambda returns it.
- **API Gateway** provides sophisticated request and response handling capabilities. You can define request validators, transform requests and responses using mapping templates, set up request/response headers, and implement response caching. API Gateway also supports binary payloads and custom domain names and can modify responses before they reach the client. You can set up models for request/response validation and transformation using JSON Schema.

#### Scaling
- **Function URLs** scale directly with your Lambda Event Function's concurrency limits and handle traffic spikes by scaling your function up to its maximum configured concurrency limit. Once that limit is reached, Lambda responds to additional requests with HTTP 429 responses. There's no built-in queuing mechanism, so handling scaling is entirely dependent on your Lambda Event Function's configuration. By default, Lambda Event Functions have a limit of 1,000 concurrent executions per AWS Region.
- **API Gateway** provides additional scaling capabilities on top of Lambda's own scaling. It includes throttling controls, allowing you to manage traffic spikes more gracefully; requests that exceed the throttling limits are rejected with HTTP 429 responses. If you need to buffer requests, configure a queue such as Amazon SQS separately. API Gateway can handle up to 10,000 requests per second per region by default, with a burst capacity of 5,000 requests per second. It also provides tools to throttle requests at different levels (API, stage, or method) to protect your backend.

#### Monitoring
- **Function URLs** offer basic monitoring through Amazon CloudWatch metrics, including request count, latency, and error rates. You get access to standard Lambda metrics and logs, which show the raw requests coming into your function. While this provides essential operational visibility, the metrics are focused mainly on function execution.
- **API Gateway** provides comprehensive monitoring capabilities including detailed metrics, logging, and tracing options. You can monitor API calls, latency, error rates, and cache hit/miss rates through CloudWatch. API Gateway also integrates with AWS X-Ray for distributed tracing and provides customizable logging formats.

#### Cost
- **Function URLs** follow the standard Lambda pricing model – you only pay for function invocations and compute time. There are no additional charges for the URL endpoint itself. This makes it a cost-effective choice for simple APIs or low-traffic applications if you don't need the additional features of API Gateway.
- **API Gateway** offers a [free tier](https://aws.amazon.com/api-gateway/pricing/#Free_Tier) that includes one million API calls received for REST APIs and one million API calls received for HTTP APIs. After this, API Gateway charges for API calls, data transfer, and caching (if enabled). Refer to the API Gateway [pricing page](https://aws.amazon.com/api-gateway/pricing/) to understand the costs for your own use case.

#### Other features
- **Function URLs** are designed for simplicity and direct Lambda integration. They provide HTTPS endpoints only, offer built-in CORS support, and provide dual-stack (IPv4 and IPv6) endpoints. While they lack advanced features, they excel in scenarios where you need a quick, straightforward way to expose Lambda Event Functions via HTTP.
- **API Gateway** includes numerous additional features such as API versioning, stage management, API keys for usage plans, API documentation through Swagger/OpenAPI, WebSocket APIs, private APIs within a VPC, and WAF integration for additional security. It also supports canary deployments, mock integrations for testing, and integration with other AWS services beyond Lambda.

### Select a method to invoke your Lambda Event Function

Now that you've read about the criteria for selecting between Lambda function URLs and API Gateway and the key differences between them, you can select the option that best meets your needs and use the following resources to help you get started using it.

#### Function URLs

**Get started with function URLs with the following resources**
- Follow the tutorial [Creating a Lambda Event Function with a function URL](https://docs.aws.amazon.com/lambda/latest/dg/urls-webhook-tutorial.html)
- Learn more about function URLs in the [Creating and managing Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) chapter of this guide
- Try the in-console guided tutorial **Create a simple web app** by doing the following:

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Open the help panel by choosing the icon in the top right corner of the screen.
![Diagram showing the Lambda console toolbar and the help panel icon in the top right hand corner](https://docs.aws.amazon.com/lambda/latest/dg/images/console_help_screenshot.png)

1. Select **Tutorials**.

1. In **Create a simple web app**, choose **Start tutorial**.

#### API Gateway

**Get started with Lambda and API Gateway with the following resources**
- Follow the tutorial [Using Lambda with API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway-tutorial.html) to create a REST API integrated with a backend Lambda Event Function.
- Learn more about the different kinds of API offered by API Gateway in the following sections of the *Amazon API Gateway Developer Guide*:
  - [API Gateway REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-rest-api.html)
  - [API Gateway HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api.html)
  - [API Gateway WebSocket APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api.html)
- Try one or more of the examples in the [Tutorials and workshops](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-tutorials.html) section of the *Amazon API Gateway Developer Guide*.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html

```
aws lambda add-permission \
  --function-name my-function \
  --statement-id apigateway-get --action lambda:InvokeFunction \
  --principal apigateway.amazonaws.com \
  --source-arn "arn:aws:execute-api:us-east-2:123456789012:mnh1xmpli7/default/GET/"
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/apig-http-invoke-decision.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/apig-http-invoke-decision.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html (retrieved 2026-12-02): the source page has no code; the page compares function URLs with API Gateway for HTTP invocation, and the borrowed `add-permission` command grants API Gateway permission to invoke a function, which is the step that connects API Gateway to a Lambda Event Function.
- Corrected from the official docs: the source says "support both HTTP and HTTPS endpoints"; function URLs are HTTPS endpoints only (the URL format is `https://<url-id>.lambda-url.<region>.on.aws`; see https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html, retrieved 2026-12-02).
- Corrected from the official docs: the source says "built-in request queuing and throttling controls, allowing you to manage traffic spikes more gracefully."; API Gateway has no built-in request queue. Requests over the throttling limits receive 429 Too Many Requests (https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html, retrieved 2026-12-02). Use a separately configured queue such as Amazon SQS to buffer requests.
- Distance: this page describes AWS Lambda only; for other serverless platforms see `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions).

## Related

- [integrating-other-services](./README.md)
- [services-apigateway](./services-apigateway.md)
- [services-apigateway-errors](./services-apigateway-errors.md)
