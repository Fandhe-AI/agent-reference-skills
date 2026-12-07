# web-functions

| Name | Description | Path |
| --- | --- | --- |
| Core concepts | Understanding the following core concepts helps you deploy and manage web applications effectively. | [web-functions-how-it-works.md](./web-functions-how-it-works.md) |
| Managing Web Function revisions | Learn how to create, list, configure, and delete revisions for Lambda Web Functions. | [web-functions-revisions.md](./web-functions-revisions.md) |
| Lambda Web Function endpoints | Learn how to create and manage Lambda Web Function endpoints, including endpoint types, domain names, authentication, and replication. | [web-functions-endpoints.md](./web-functions-endpoints.md) |
| Creating a Lambda Web Function | Learn how to create a Lambda Web Function and endpoint using the console and AWS CLI. | [web-functions-create.md](./web-functions-create.md) |
| Deploying Web Function code from Amazon S3 | Learn how to deploy Web Function code from a .zip deployment package stored in an Amazon S3 bucket. | [web-functions-code-s3.md](./web-functions-code-s3.md) |
| Deployment patterns | Learn how to deploy new revisions of your Lambda Web Function and manage traffic routing with auto-deployment modes, revision weights, and rollback strategies. | [web-functions-deployment.md](./web-functions-deployment.md) |
| Multi-Region deployment | Learn how Lambda replicates multi-Region Web Function endpoints across AWS Regions and routes traffic between Regions. | [web-functions-endpoint-replication.md](./web-functions-endpoint-replication.md) |
| HTTP requests and responses | Understand the HTTP versions, methods, headers, and limits that apply to Lambda Web Function endpoints. | [web-functions-http.md](./web-functions-http.md) |
| Configuring networking for AWS Lambda Web Functions | Configure inbound and outbound connectivity for Lambda Web Functions, including VPC access through egress network connectors. | [web-functions-networking.md](./web-functions-networking.md) |
| Scaling behavior for Lambda Web Functions | Learn how Lambda scales Web Function execution environments, manages concurrency, and throttles requests to protect your application. | [web-functions-scaling.md](./web-functions-scaling.md) |
| Execution environment lifecycle | Learn how Lambda Web Function execution environments are created, serve traffic, and are removed during the lifecycle of your application. | [web-functions-env-lifecycle.md](./web-functions-env-lifecycle.md) |
| Lambda Web Function runtimes | Lambda Web Functions use managed language runtimes. | [web-functions-runtimes.md](./web-functions-runtimes.md) |
| Building Lambda Web Functions with Node.js | Build Lambda Web Functions with Node.js. | [web-functions-nodejs.md](./web-functions-nodejs.md) |
| Building Lambda Web Functions with Python | Use existing Python web framework applications as Lambda Web Functions without adding a Lambda-specific handler. | [web-functions-python.md](./web-functions-python.md) |
| Configuring Lambda Web Functions | Learn how to configure the deployment package, instruction set architecture, timeout, environment variables, and tags for Lambda Web Functions. | [web-functions-configuration.md](./web-functions-configuration.md) |
| Lambda Web Function permissions | Learn how to configure the execution role and resource-based policies for Lambda Web Functions. | [web-functions-permissions.md](./web-functions-permissions.md) |
| Lambda Web Function endpoint access control | Learn how to control access to Lambda Web Function endpoints. | [web-functions-endpoint-access-control.md](./web-functions-endpoint-access-control.md) |
| Encryption at rest for Web Functions | Learn how Lambda encrypts Web Function code and environment variables at rest, and how to use a customer managed key for additional control. | [web-functions-encryption.md](./web-functions-encryption.md) |
| Monitoring Lambda Web Functions | AWS Lambda Web Functions publish metrics and logs to Amazon CloudWatch. | [web-functions-monitoring.md](./web-functions-monitoring.md) |
| Using CloudWatch metrics with Lambda Web Functions | Learn which Amazon CloudWatch metrics AWS Lambda publishes for Web Functions, how each metric is emitted, and how to alarm on them. | [web-functions-monitoring-metrics.md](./web-functions-monitoring-metrics.md) |
| Web Function logs in Amazon CloudWatch Logs | AWS Lambda captures everything your application writes to standard output and standard error and sends it to Amazon CloudWatch Logs, along with system logs that Lambda itself generates. | [web-functions-logging.md](./web-functions-logging.md) |
| System log event schema for Lambda Web Functions | Learn about the fields in each system log event that Lambda writes to a Web Function's log group. | [web-functions-logging-system-log-schema.md](./web-functions-logging-system-log-schema.md) |
| Publishing custom metrics with the embedded metric format | Learn how to publish your own application metrics from a Web Function by writing the Amazon CloudWatch embedded metric format to your logs. | [web-functions-emf.md](./web-functions-emf.md) |
| Logging Web Function API calls using AWS CloudTrail | Learn how Lambda Web Function invocations are logged as AWS CloudTrail data events. | [web-functions-logging-cloudtrail.md](./web-functions-logging-cloudtrail.md) |
| Web Function sample applications | Use sample Node.js HTTP applications for APIs, static sites, streaming responses, and multi-Region verification with Lambda Web Functions. | [web-functions-samples.md](./web-functions-samples.md) |
| Best practices for Lambda Web Functions | Build secure, reliable, observable, and cost-aware applications with AWS Lambda Web Functions. | [web-functions-best-practices.md](./web-functions-best-practices.md) |
| Testing Lambda Web Functions | Test Web Function application code, deployment packages, endpoint policies, scaling behavior, deployments, and multi-Region operation. | [web-functions-testing.md](./web-functions-testing.md) |
| Troubleshooting Lambda Web Functions | Diagnose deployment, request, logging, storage, encryption, multi-Region, and networking issues with Lambda Web Functions. | [web-functions-troubleshooting.md](./web-functions-troubleshooting.md) |
