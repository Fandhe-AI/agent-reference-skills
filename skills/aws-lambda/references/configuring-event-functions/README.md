# configuring-event-functions

| Name | Description | Path |
| --- | --- | --- |
| Configuring AWS Lambda Event Functions | Learn how to configure the core capabilities and options for your Lambda Event Function using the Lambda API or console. | [lambda-functions.md](./lambda-functions.md) |
| Deploying Lambda Event Functions as .zip file archives | When you create a Lambda Event Function, you package your function code into a deployment package. | [configuration-function-zip.md](./configuration-function-zip.md) |
| Encrypting Lambda .zip deployment packages | Learn how to encrypt .zip deployment packages. | [encrypt-zip-package.md](./encrypt-zip-package.md) |
| Create a Lambda Event Function using a container image | Create a container image for a Lambda Event Function by using an AWS provided base image or an alternative base image. | [images-create.md](./images-create.md) |
| Self-managed S3 code storage | Configure Lambda Event Functions and layers to use your own S3 bucket for code storage. | [configuration-self-managed-storage.md](./configuration-self-managed-storage.md) |
| Configure Lambda Event Function memory | Configure memory for a Lambda Event Function. | [configuration-memory.md](./configuration-memory.md) |
| Configure ephemeral storage for Lambda Event Functions | Configure the ephemeral storage for your Lambda Event Function. | [configuration-ephemeral-storage.md](./configuration-ephemeral-storage.md) |
| Selecting and configuring an instruction set architecture for your Lambda function | Learn how to select and configure an ARM64 or x86 instruction set architecture for your Lambda function. | [foundation-arch.md](./foundation-arch.md) |
| Configure Lambda Event Function timeout | Configure the timeout setting for your Lambda Event Function. | [configuration-timeout.md](./configuration-timeout.md) |
| Working with Lambda environment variables | You can use environment variables to adjust your function's behavior without updating code. | [configuration-envvars.md](./configuration-envvars.md) |
| Securing Lambda environment variables | Learn how to use environment variables in Lambda. | [configuration-envvars-encryption.md](./configuration-envvars-encryption.md) |
| Giving Lambda Event Functions access to resources in an Amazon VPC | Learn how to configure a Lambda Event Function to access resources in an Amazon VPC. | [configuration-vpc.md](./configuration-vpc.md) |
| Giving Lambda Event Functions access to a resource in an Amazon VPC in another account | Learn how to configure a Lambda Event Function to access a resource in an Amazon VPC in another account. | [configuration-vpc-cross-account.md](./configuration-vpc-cross-account.md) |
| Enable internet access for VPC-connected Lambda Event Functions | Learn how to configure a Lambda Event Function to access the public internet from a private subnet. | [configuration-vpc-internet.md](./configuration-vpc-internet.md) |
| Connecting inbound interface VPC endpoints for Lambda | You can use an interface VPC endpoint to create a private connection between your VPC and Lambda without requiring access over the internet or through a NAT device, VPN connection, or Direct Connect connection. | [configuration-vpc-endpoints.md](./configuration-vpc-endpoints.md) |
| Configuring Amazon EFS file system access | Configure your Lambda Event Function to mount an Amazon EFS file system for shared, high-concurrency access to files. | [configuration-filesystem-efs.md](./configuration-filesystem-efs.md) |
| Configuring Amazon S3 Files access | Configure your Lambda Event Function to mount an Amazon S3 Files file system for high-performance access to Amazon S3 data. | [configuration-filesystem-s3files.md](./configuration-filesystem-s3files.md) |
| Create an alias for a Lambda Event Function | You can create aliases for your Lambda function. | [configuration-aliases.md](./configuration-aliases.md) |
| Using Lambda aliases in event sources and permissions policies | You can configure an event source mapping to use a Lambda function alias. | [using-aliases.md](./using-aliases.md) |
| Implement Lambda canary deployments using a weighted alias | You can configure an alias to send a specified percentage of traffic to multiple function versions. | [configuring-alias-routing.md](./configuring-alias-routing.md) |
| Manage Lambda Event Function versions | Manage the deployment of your Lambda Event Functions using versions. | [configuration-versions.md](./configuration-versions.md) |
| Using tags on Lambda Event Functions | Use tags to grant attribute-based access to your Lambda Event Functions or to organize them by owner, project, or department. | [configuration-tags.md](./configuration-tags.md) |
| Response streaming for Lambda Event Functions | Lambda functions can natively stream response payloads back to clients through [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) or by using the [InvokeWithResponseStream](https://docs.aws.amazon.com/lambda/latest/api/API_InvokeWithResponseStream.html) API (through the AWS SDK or direct API calls). | [configuration-response-streaming.md](./configuration-response-streaming.md) |
| Writing response streaming-enabled Lambda functions | Create a Lambda function that streams responses. | [config-rs-write-functions.md](./config-rs-write-functions.md) |
| Invoking a response streaming enabled function using Lambda function URLs | Use Lambda function URLs to invoke response streaming enabled functions. | [config-rs-invoke-furls.md](./config-rs-invoke-furls.md) |
| Using the Lambda metadata endpoint | Use the Lambda metadata endpoint to discover Availability Zone information for your functions. | [configuration-metadata-endpoint.md](./configuration-metadata-endpoint.md) |
