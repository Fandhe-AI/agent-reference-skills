# durable-functions

| Name | Description | Path |
| --- | --- | --- |
| Lambda durable functions | With AWS Lambda durable functions, you can build resilient multi-step applications and AI workflows that can execute for up to one year while maintaining reliable progress despite interruptions. | [durable-functions.md](./durable-functions.md) |
| Basic concepts | Understand the fundamental concepts that enable long-running workflows: DurableContext, steps, and wait states with practical examples. | [durable-basic-concepts.md](./durable-basic-concepts.md) |
| Creating Lambda durable functions | To get started with Lambda durable functions, use the Lambda console to create a durable function. | [durable-getting-started.md](./durable-getting-started.md) |
| Deploy and invoke Lambda durable functions with the AWS CLI | Create, deploy, and invoke durable functions using AWS CLI commands. | [durable-getting-started-cli.md](./durable-getting-started-cli.md) |
| Deploy Lambda durable functions with Infrastructure as Code | Deploy durable functions using AWS CloudFormation, AWS CDK, AWS Serverless Application Model, or Terraform templates. | [durable-getting-started-iac.md](./durable-getting-started-iac.md) |
| Configure Lambda durable functions | Configure execution timeout, retention period, and customer managed key encryption for Lambda durable functions. | [durable-configuration.md](./durable-configuration.md) |
| Durable functions or Step Functions | Compare Lambda durable functions and Step Functions to choose the right approach for your workflow orchestration needs. | [durable-step-functions.md](./durable-step-functions.md) |
| Examples and use cases | Explore practical examples of durable functions including distributed transactions, long-running workflows, and complex orchestration patterns. | [durable-examples.md](./durable-examples.md) |
| Security and permissions for Lambda durable functions | Configure IAM permissions for durable functions and understand security features including state encryption and CloudTrail logging. | [durable-security.md](./durable-security.md) |
| Encrypting AWS Lambda durable execution data | Learn how Lambda encrypts durable execution data at rest, and how to use a customer managed key to control access. | [durable-encryption.md](./durable-encryption.md) |
| Durable execution SDK | The durable execution SDK is the foundation for building durable functions. | [durable-execution-sdk.md](./durable-execution-sdk.md) |
| Supported runtimes for durable functions | Understand which Lambda runtimes support durable functions and how to use durable functions with container images. | [durable-supported-runtimes.md](./durable-supported-runtimes.md) |
| Invoking Lambda durable functions | Durable Lambda functions support the same invocation methods as other Lambda functions. | [durable-invoking.md](./durable-invoking.md) |
| Event source mappings with durable functions | Configure event source mappings to automatically invoke durable functions from streams and queues, with important considerations for execution duration limits. | [durable-invoking-esm.md](./durable-invoking-esm.md) |
| Retries for Lambda durable functions | Configure retry strategies for durable functions to handle transient failures and build resilient applications with automatic recovery. | [durable-execution-sdk-retries.md](./durable-execution-sdk-retries.md) |
| Idempotency | Understand how durable functions handle idempotent execution starts through execution names and how to implement idempotency in your business logic. | [durable-execution-idempotency.md](./durable-execution-idempotency.md) |
| Managing durable executions | After a durable execution starts, you can change what happens to it without changing your function code. | [durable-managing-executions.md](./durable-managing-executions.md) |
| Durable execution jobs | Use durable execution jobs to act on many executions of a durable function with one request. | [durable-execution-jobs.md](./durable-execution-jobs.md) |
| Stopping executions in bulk | Use a stop job to stop many running or paused executions of a durable function with one request. | [durable-execution-jobs-stop.md](./durable-execution-jobs-stop.md) |
| Pausing and resuming durable executions | Pause a running durable execution to stop Lambda from continuing it, and resume it later from its last checkpoint. | [durable-pause-resume.md](./durable-pause-resume.md) |
| Deleting durable executions | Delete a finished durable execution to remove its history, checkpoint data, and payloads before the retention period expires. | [durable-delete.md](./durable-delete.md) |
| Testing Lambda durable functions | Lambda-specific guidance for testing durable functions, including the IAM permissions your test caller needs and how to debug failed executions. | [durable-testing.md](./durable-testing.md) |
| Monitoring durable functions | Monitor durable functions using CloudWatch metrics, CloudWatch Logs, and tracing to track execution progress, state transitions, and performance. | [durable-monitoring.md](./durable-monitoring.md) |
| Best practices for Lambda durable functions | Recommendations for deploying, invoking, and monitoring Lambda durable functions. | [durable-best-practices.md](./durable-best-practices.md) |
