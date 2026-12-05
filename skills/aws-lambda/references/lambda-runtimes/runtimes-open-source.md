---
source: https://docs.aws.amazon.com/lambda/latest/dg/runtimes-open-source.html
---

# Open-source repositories

## Signature / Usage

AWS Lambda provides a variety of open-source tools, libraries, and components to help you build, customize, and optimize your serverless applications. These resources include runtime interface clients, event libraries, container base images, development tools, and sample projects that are maintained by AWS and available on GitHub. By using these open-source repositories, you can extend Lambda capabilities, build your own runtimes, process events from various AWS services, and gain deeper insights into your function's performance. This page provides an overview of the key open-source projects that support Lambda development.

### Runtime Interface Clients

Lambda Runtime Interface Clients (RICs) are open-source libraries that implement the [Runtime API](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-api.html) and manage the interaction between your function code and the Lambda service. These clients handle receiving invocation events, passing context information, and reporting errors.

The runtime interface clients used by Lambda-managed runtimes and container base images are published as open source. When you build your own runtime, either as a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html) or by bringing your own language (BYOL), you can use these open-source libraries to simplify your implementation. The following open-source GitHub repositories contain the source code for the Lambda RICs:
- [Node.js Runtime Interface Client](https://github.com/aws/aws-lambda-nodejs-runtime-interface-client)
- [Python Runtime Interface Client](https://github.com/aws/aws-lambda-python-runtime-interface-client)
- [Java Runtime Interface Client](https://github.com/aws/aws-lambda-java-libs/tree/main/aws-lambda-java-runtime-interface-client)
- [Ruby Runtime Interface Client](https://github.com/aws/aws-lambda-ruby-runtime-interface-client)
- [.NET Runtime Interface Client](https://github.com/aws/aws-lambda-dotnet)
- [Rust Runtime Interface Client](https://github.com/aws/aws-lambda-rust-runtime)
- [Go Runtime Interface Client](https://github.com/aws/aws-lambda-go)
- [Swift Runtime Interface Client](https://github.com/awslabs/swift-aws-lambda-runtime) (experimental)
- [C\+\+ Runtime Interface Client](https://github.com/awslabs/aws-lambda-cpp) (experimental)

For more information about using these clients to build your own runtime, see [Building runtime images from scratch](https://docs.aws.amazon.com/lambda/latest/dg/cmr-images-from-scratch.html) and [Supporting a new programming language for AWS Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html).

### Event libraries

Lambda event libraries provide type definitions and helper utilities for processing events from various AWS services. These libraries help you parse and handle event data in a type-safe manner, making it easier to work with events from services like Amazon S3, Amazon DynamoDB, and Amazon API Gateway.

For compiled languages, AWS provides the following event libraries:
- [Java Event Library](https://github.com/aws/aws-lambda-java-libs/tree/main/aws-lambda-java-events)
- [.NET Event Libraries](https://github.com/aws/aws-lambda-dotnet/tree/master/Libraries/src)
- [Go Event Library](https://github.com/aws/aws-lambda-go/tree/main/events)
- [Rust Event Library](https://github.com/aws/aws-lambda-rust-runtime/tree/main/lambda-events)

For interpreted languages like Node.js, Python, and Ruby, events can be parsed directly as JSON objects without requiring a separate library. However, developers using Node.js and Python can use Powertools for AWS Lambda, which provides built-in schemas for AWS events that offer type hinting, data validation, and functionality similar to what compiled language libraries provide.
- [Powertools for TypeScript](https://docs.aws.amazon.com/powertools/typescript/latest/features/parser/#built-in-schemas)
- [Powertools for Python](https://docs.aws.amazon.com/powertools/python/latest/utilities/parser/#built-in-models)

### Container base images

AWS provides open-source container base images that you can use as a starting point for building container images for your Lambda Event Functions. These base images include the runtime interface client and other components needed to run your functions in the Lambda execution environment.

For more information about the available base images and how to use them, see the [AWS Lambda Base Images](https://github.com/aws/aws-lambda-base-images) repository and [Create a Lambda Event Function using a container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html).

You can also use these base images to build a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html). For more information, see [Building a runtime image from a Lambda base image](https://docs.aws.amazon.com/lambda/latest/dg/cmr-base-images.html).

### Development tools

AWS provides additional open-source development tools to help you build and optimize your Lambda Event Functions:

#### Powertools for AWS Lambda

Powertools for AWS Lambda simplifies serverless development with essential utilities to prevent duplicate processing, batch processing for multi-record handling, and a Kafka consumer library. These features help you minimize code complexity and operational overhead.

You can also use built-in event schema validation, structured logging and tracing, and parameter store integration which are designed to accelerate the creation of production-ready Lambda functions while following AWS well-architected best practices.

GitHub repositories:
- [Python](https://github.com/aws-powertools/powertools-lambda-python)
- [TypeScript](https://github.com/aws-powertools/powertools-lambda-typescript)
- [Java](https://github.com/aws-powertools/powertools-lambda-java)
- [.NET](https://github.com/aws-powertools/powertools-lambda-dotnet)

#### .NET development tools

The [AWS Lambda .NET](https://github.com/aws/aws-lambda-dotnet) repository provides .NET libraries and tools for Lambda development, including key projects such as for AWS Lambda tools for the .NET CLI and .NET Core server for hosting .NET Core applications.

### Sample projects

Explore a comprehensive collection of sample Lambda projects and applications at [Serverless Land repositories](https://serverlessland.com/repos). These samples demonstrate various Lambda use cases, integration patterns, and best practices to help you get started with your serverless applications.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-image.html

```
pip install awslambdaric
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/runtimes-open-source.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/runtimes-open-source.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the section "Java development tools" (three links to Java tools and libraries), because Java is not one of the languages that aws-* guide pages keep (JavaScript / TypeScript, Python, Rust and AWS CLI / shell).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-image.html (retrieved 2026-12-02): the source page has no code, so the command that installs the Python runtime interface client is shown here, because the page lists the open-source runtime interface clients (including the Python one) that this command installs.

## Related

- [lambda-runtimes](./README.md)
- [lambda-runtimes](./lambda-runtimes.md)
- [runtimes-update](./runtimes-update.md)
- [runtime-management-configure-settings](./runtime-management-configure-settings.md)
- [runtime-support-policy](./runtime-support-policy.md)
- [runtimes-modify](./runtimes-modify.md)
