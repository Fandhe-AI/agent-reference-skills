---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions.html
---

# Configuring AWS Lambda Event Functions

## Signature / Usage

Learn how to configure the core capabilities and options for your Lambda Event Function using the Lambda API or console.

**[.zip file archives](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html)**
Create a Lambda function deployment package when you want to include dependencies, custom runtime layers, or any files beyond your function code. The deployment package is a .zip file archive containing your function code and dependencies.

**[Container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html)**
Use container images to package your function code and dependencies when you need more control over the build process, or if your function requires custom runtime configurations. You can build, test, and deploy Lambda functions as container images using tools like Docker CLI.

**[Self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html)**
Configure your functions and layers to use your own S3 bucket for code storage. Lambda references your code directly from your S3 bucket, eliminating Lambda-managed storage limits and reducing time to first invoke.

**[Memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html)**
Learn how and when to increase function memory.

**[Ephemeral storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html)**
Learn how and when to increase your function's temporary storage capacity.

**[Timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html)**
Learn how and when to increase your function's timeout value.

**[Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html)**
You can make your function code portable and keep secrets out of your code by storing them in your function's configuration by using environment variables.

**[Outbound networking](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html)**
 You can use your Lambda function with AWS resources in an Amazon VPC. Connecting your function to a VPC gives you access to resources in a private subnet such as relational databases and caches.

**[Inbound networking](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-endpoints.html)**
You can use an interface VPC endpoint to invoke your Lambda functions without crossing the public internet.

**[File system](https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html)**
 You can use your Lambda function to mount a Amazon EFS to a local directory. A file system allows your function code to access and modify shared resources safely and at high concurrency.

**[Aliases](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html)**
You can configure your clients to invoke a specific Lambda function version by using an alias, instead of updating the client.

**[Versions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html)**
By publishing a version of your function, you can store your code and configuration as a separate resource that cannot be changed.

**[Tags](https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html)**
Use tags to enable attribute-based access control (ABAC), to organize your Lambda functions, and to filter and generate reports on your functions using the AWS Cost Explorer or AWS Billing and Cost Management services.

**[Response streaming](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html)**
You can configure your Lambda function URLs to stream response payloads back to clients. Response streaming can benefit latency sensitive applications by improving time to first byte (TTFB) performance. This is because you can send partial responses back to the client as they become available. Additionally, you can use response streaming to build functions that return larger payloads.

**[Metadata endpoint](https://docs.aws.amazon.com/lambda/latest/dg/configuration-metadata-endpoint.html)**
Use the Lambda metadata endpoint to discover which Availability Zone your function is running in, enabling you to optimize latency by routing to same-AZ resources and to implement AZ-aware resilience patterns.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html

```
aws lambda update-function-configuration \
  --function-name {{my-function}} \
  --memory-size {{1024}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html (retrieved 2026-12-02): it is the overview of the configurable settings of a function (.zip file archives, container images, memory, ephemeral storage, timeout, environment variables, networking, file systems, aliases, versions, tags, response streaming), and the borrowed AWS CLI command changes one of these settings (the memory of a function).
<!-- markdownlint-disable MD037 MD039 -->
- Corrected from the official docs: the source says "**[.zip file archives](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html) **"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "**[Container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) **"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "**[Self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html) **"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "**[Ephemeral storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html) **"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "**[Timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html) **"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "** [ Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html)**"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "**[Outbound networking](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html) **"; the spaces just inside the emphasis markers were removed (MD037).
- Corrected from the official docs: the source says "** [Inbound networking](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-endpoints.html)**"; the spaces just inside the emphasis markers were removed (MD037).
<!-- markdownlint-enable MD037 MD039 -->
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [configuring-event-functions](./README.md)
- [configuration-function-zip](./configuration-function-zip.md)
- [images-create](./images-create.md)
- [configuration-memory](./configuration-memory.md)
