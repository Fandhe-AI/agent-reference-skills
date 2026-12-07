---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-best-practices.html
---

# Best practices for Lambda Managed Instances

## Signature / Usage

### Capacity provider configuration

**Separate capacity providers by trust level.** Create different capacity providers for workloads with different security requirements. All Lambda Event Functions assigned to the same capacity provider must be mutually trusted, because capacity providers serve as the security boundary.

**Use descriptive names.** Name capacity providers to clearly indicate their intended use and trust level (for example, `production-trusted`, `dev-sandbox`). This helps teams understand the purpose and security posture of each capacity provider.

**Use multiple Availability Zones.** Specify subnets across multiple Availability Zones when creating capacity providers. Lambda launches three instances by default for AZ resiliency, ensuring high availability for your functions.

### Instance type selection

**Let Lambda choose instance types.** By default, Lambda chooses the best instance types for your workload. We recommend letting Lambda Managed Instances choose instance types for you, as restricting the number of possible instance types might result in lower availability.

**Specify instance types for specific requirements.** If you have specific hardware requirements, set allowed instance types to a list of compatible instances. For example:
- For applications requiring high network bandwidth, select several n instance types
- For testing or development environments with cost constraints, choose smaller instance types like m7a.large

### Function configuration

**Choose appropriate memory and vCPU settings.** Select memory and vCPU configurations that support multi-concurrent executions of your function. The minimum supported function size is 2GB and 1 vCPU.
- For Python applications, choose a higher ratio of memory to vCPUs (such as 4 to 1 or 8 to 1) because of the way Python handles multi-concurrency
- For CPU-intensive operations or functions that perform little IO, choose more than one vCPU
- For IO-heavy applications like web services or batch jobs, multi-concurrency provides the most benefit

**Configure maximum concurrency appropriately.** Lambda chooses sensible defaults for maximum concurrency that balance resource consumption and throughput. Adjust this setting based on your function's resource usage:
- Increase maximum concurrency (up to 64 per vCPU) if your function invocations use very little CPU
- Decrease maximum concurrency if your application consumes a large amount of memory and very little CPU

Note that execution environments with very low concurrency might experience throttles and difficulty scaling.

### Long-running functions

Functions on AWS Lambda Managed Instances can run for up to 90 minutes (5,400 seconds) per invocation for asynchronous invocations and for event source mapping invocations, except Amazon MQ and Amazon DocumentDB event source mappings, which remain limited to 15 minutes. Synchronous invocations are limited to 30 minutes, and the function initialization phase remains limited to 15 minutes. For more information about setting the timeout, see [Configure Lambda function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html). Because your function can run longer, review the following considerations for components that are ephemeral in nature, such as network connections and credentials.

**Accommodate idle connection timeouts.** Ensure that idle connection timeouts on downstream services such as Amazon RDS, Amazon ElastiCache, and external APIs accommodate the full function duration. If your function routes traffic through a NAT gateway, send keep-alive packets to prevent idle connections from being dropped after the NAT gateway's 350-second idle timeout.

**Respect DNS TTL values.** Respect DNS TTL values when you resolve external hostnames. The AWS SDKs handle this automatically, but custom HTTP clients might cache DNS resolutions beyond their TTL.

**Refresh temporary credentials.** If your function acquires temporary credentials or tokens, verify that they remain valid for the full execution duration, or refresh them in the background.

**Design for idempotency.** Lambda does not guarantee exactly-once processing. As functions run longer, the window for retries and duplicate deliveries increases. Use Powertools for AWS Lambda to implement idempotency for operations such as payments or database writes, so that they produce the same result even if they run more than once. If you use Lambda durable functions, steps have at-least-once execution semantics: the durable execution SDK skips completed steps during replay, but steps that fail before checkpointing can run again. You can use execution names as idempotency keys.

**Tune event source mappings for longer processing.** For Amazon SQS, set the queue's visibility timeout to at least six times the function timeout, so that Lambda has enough time to retry a batch if the function is throttled. Lambda validates this when you create the event source mapping, but does not prevent later changes to the queue or function that create a mismatch. For Amazon Kinesis Data Streams and Amazon DynamoDB Streams, configure the maximum batching window and parallelization factor to account for longer processing times per batch, and enable partial batch failure reporting so that only failed records are retried instead of the entire batch.

### Scaling configuration

**Set appropriate target resource utilization.** By default, Lambda maintains enough headroom for your traffic to double within 5 minutes without throttles. Adjust this based on your workload characteristics:
- For very steady workloads or applications not sensitive to throttles, set the target to a high level to achieve higher utilization and lower costs
- For workloads with potential traffic bursts, set resource targets to a low level to maintain additional headroom

**Plan for traffic growth.** If your traffic more than doubles within 5 minutes, you might see throttles as Lambda scales up instances and execution environments. Design your application to handle potential throttling during rapid scale-up periods.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.html

```bash
aws lambda update-capacity-provider \
  --capacity-provider-name my-capacity-provider \
  --capacity-provider-scaling-config ScalingMode=Auto
```

### Security

**Apply least privilege for PassCapacityProvider permissions.** Grant `lambda:PassCapacityProvider` permissions only for necessary capacity providers. Use resource-level permissions to restrict which capacity providers users can assign to functions.

**Monitor capacity provider usage.** Use AWS CloudTrail to monitor capacity provider assignments and access patterns. This helps identify unauthorized access attempts and ensures compliance with security policies.

**Separate untrusted workloads.** Do not rely on containers for security isolation between untrusted workloads. Use different capacity providers to separate workloads that are not mutually trusted.

### Cost optimization

**Use EC2 pricing options.** Take advantage of EC2 Savings Plans and Reserved Instances to reduce costs. These pricing options apply to the underlying EC2 compute (the 15% management fee is not discounted).

**Optimize for steady-state workloads.** Lambda Managed Instances are best suited for steady-state functions with predictable high-volume traffic. For bursty traffic patterns, Lambda (default) might be more cost-effective.

**Monitor resource utilization.** Track CloudWatch metrics to understand CPU and memory utilization. Adjust function memory allocation and instance type selection based on actual usage patterns to optimize costs.

### Monitoring and observability

**Monitor capacity provider metrics.** Track capacity provider level metrics including CPUUtilization, MemoryUtilization, vCPUAvailable, and MemoryAvailable to verify sufficient resources are available for your workloads.

**Monitor execution environment metrics.** Track execution environment level metrics including ExecutionEnvironmentConcurrency and ExecutionEnvironmentConcurrencyLimit to understand scaling behavior and identify potential throttling.

**Set up CloudWatch alarms.** Create CloudWatch alarms for key metrics to proactively identify issues:
- High CPU or memory utilization
- Low available capacity
- Approaching concurrency limits

### Language-specific considerations

**Follow language-specific best practices.** Each programming language handles multi-concurrency differently. Review the language-specific guides for detailed recommendations:
- **Java:** Use thread-safe collections, `AtomicInteger`, and `ThreadLocal` for request-specific state
- **Node.js:** Use InvokeStore for all request-specific state and avoid global variables
- **Python:** Use unique file names in `/tmp` with request IDs and consider process-based memory isolation
- **Rust:** Use `run_concurrent` instead of `run`, with the `concurrency-tokio` feature enabled. The handler must be `Clone` \+ `Send`.

**Test for thread safety and concurrency issues.** Before deploying to production, thoroughly test your functions for thread safety issues, race conditions, and proper state isolation under concurrent load.

### CloudWatch metrics for Lambda Managed Instances

You can monitor Lambda Managed Instances using CloudWatch metrics. Lambda automatically publishes metrics to CloudWatch to help you monitor resource utilization, track costs, and optimize performance.

#### Available metrics

Lambda Managed Instances provides metrics at two levels: capacity provider level and execution environment level.

##### Capacity provider level metrics

Capacity provider level metrics provide visibility into overall resource utilization across your instances. These metrics use the following dimensions:
- **CapacityProviderName** - The name of your capacity provider
- **InstanceType** - The EC2 instance type

The following resource utilization metrics are available:
- **CPUUtilization** - The percentage of CPU utilization across instances in the capacity provider
- **MemoryUtilization** - The percentage of memory utilization across instances in the capacity provider

The following capacity metrics are available:
- **vCPUAvailable** - The amount of vCPU available on instances for allocation (in count)
- **MemoryAvailable** - The amount of memory available on instances for allocation (in bytes)
- **vCPUAllocated** - The amount of vCPU allocated on instances for execution environments (in count)
- **MemoryAllocated** - The amount of memory allocated on instances for execution environments (in bytes)

##### Execution environment level metrics

Execution environment level metrics provide visibility into resource utilization and concurrency for individual functions. These metrics use the following dimensions:
- **CapacityProviderName** - The name of your capacity provider
- **FunctionName** - The name of your Lambda function
- **Resource** - By resource, view metrics for a specific version of a function.

> [!NOTE]
> For Lambda Managed Instances (LMI), the `Resource` dimension supports function versions only. The format is `<FunctionName>:<FunctionVersion>`.

**Available execution environment metrics:**
- **ExecutionEnvironmentConcurrency** - The maximum concurrency over a 1-minute sample period
- **ExecutionEnvironmentConcurrencyLimit** - The maximum concurrency limit per execution environment
- **ExecutionEnvironmentCPUUtilization** - The percentage of CPU utilization for the function's execution environments
- **ExecutionEnvironmentMemoryUtilization** - The percentage of memory utilization for the function's execution environments

#### Throttle reason metrics

Lambda Managed Instances emits granular throttle reason metrics that identify the resource constraint that caused a throttle. For each throttle, Lambda emits exactly one of the following sub-metrics with a value of 1, while the remaining three are emitted with a value of 0:
- **ConcurrencyThrottles** – The execution environment reached its maximum concurrency limit. This can be addressed by either raising [PerExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) or by [scaling execution environments more aggressively](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-target-resource-utilization).
- **CPUThrottles** – The execution environment exhausted its allocated CPU resources. This can be addressed by increasing your function's [vCPU allocation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-function-memory-vcpus) or by reducing [PerExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) to lower per-environment load.
- **MemoryThrottles** – The execution environment exhausted its allocated memory. This can be addressed by increasing your function's [memory allocation](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) or by reducing [PerExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) to lower per-environment load.
- **DiskThrottles** – The execution environment exhausted its allocated disk space. This can be addressed by increasing your function's [ephemeral storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html) or by reducing [PerExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) to lower per-environment load.

Lambda always emits the standard `Throttles` metric alongside these sub-metrics. Use these metrics to understand why your function is scaling and whether to adjust your maximum concurrency, function memory, vCPU allocation, or disk configuration. For the full list of Lambda metrics, see [Types of metrics for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html).

#### Metric frequency and retention

Lambda Managed Instances metrics are published at 1-minute intervals and retained for 15 months.

#### Viewing metrics in CloudWatch

**To view Lambda Managed Instances metrics in the CloudWatch console**

1. Open the CloudWatch console at [console.aws.amazon.com/cloudwatch/](https://console.aws.amazon.com/cloudwatch/).

1. In the navigation pane, choose **Metrics**.

1. In the **All metrics** tab, choose **AWS/Lambda**.

1. Choose the metric dimension you want to view:
   - For capacity provider level metrics, filter by **CapacityProviderName** and **InstanceType**
   - For execution environment level metrics, filter by **CapacityProviderName**, **FunctionName**, and **Resource**

1. Select the metrics you want to monitor.

#### Using metrics to optimize performance

Monitor CPU and memory utilization to understand if your functions are properly sized. High utilization might indicate the need for larger instance types or increased function memory allocation. Track concurrency metrics to understand scaling behavior and identify potential throttling.

Monitor capacity metrics to verify sufficient resources are available for your workloads. The **vCPUAvailable** and **MemoryAvailable** metrics help you understand remaining capacity on your instances.

### Lambda Managed Instances quotas

This page describes the service quotas for AWS Lambda Managed Instances. These quotas are separate from AWS Lambda (default) quotas. Some quotas can be increased upon request.

In addition to the quotas listed on this page, Lambda Managed Instances are subject to [Amazon EC2 service quotas](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-resource-limits.html) applied to your account. Quotas that commonly affect Lambda Managed Instances customers include [EC2 instance type vCPU limits](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-quotas.html), [Amazon EBS volume limits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-resource-quotas.html), and [available IP addresses in your VPC subnets](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html).

#### Requesting a quota increase

For quotas that can be increased, you can request an increase through the Service Quotas console.

**To request a quota increase**

1. Open the Service Quotas console at [console.aws.amazon.com/servicequotas/](http://console.aws.amazon.com/servicequotas/).

1. In the navigation pane, choose **AWS services**.

1. Choose **AWS Lambda**.

1. Select the quota you want to increase.

1. Choose **Request quota increase**.

1. Enter the new quota value and provide a justification for the increase.

1. Choose **Request**.

## Options / Props

### Lambda Managed Instances quotas

#### Lambda API request quotas

These quotas control the rate at which you can make API calls to manage Lambda Managed Instances capacity providers. The read and write API rate limits apply to all capacity provider operations combined, including creating, updating, describing, and deleting capacity providers.

| Resource | Quota | 
| --- | --- | 
| The maximum combined rate (requests per second) for all capacity provider read APIs | 15 requests per second. Cannot be increased. | 
| The maximum combined rate (requests per second) for all capacity provider write APIs | 1 request per second. Cannot be increased. | 

#### Lambda Managed Instances resource quotas

These quotas define the limits for core Lambda Managed Instances resources within your AWS account. They govern the number of capacity providers you can create and the number of function versions that can be associated with each capacity provider.

| Resource | Quota | 
| --- | --- | 
| Capacity providers | 1,000. The maximum number of capacity providers created in an account. | 
| Function versions per capacity provider | 100. The maximum number of function versions per capacity provider. Cannot be increased. | 
| vCPUs per capacity provider | 15,000. The maximum number of vCPUs per capacity provider. | 

#### Event source mapping quotas

These quotas control the throughput and configuration limits for processing events from various AWS services on Lambda Managed Instances. The throughput limits ensure predictable performance while the mapping count limits help maintain service stability. Event source mappings on Lambda Managed Instances support Amazon SQS, DynamoDB Streams, Amazon Kinesis Data Streams, Amazon MSK, and self-managed Apache Kafka as event sources.

| Resource | Quota | 
| --- | --- | 
| Standard SQS event source mapping throughput on Lambda Managed Instances | 5 MB per second. Cannot be increased. | 
| Standard Kafka event source mapping throughput on Lambda Managed Instances | 1 MB per second. Cannot be increased. | 
| Standard Kafka event source mappings on Lambda Managed Instances | 100 event source mappings. Cannot be increased. | 
| Kinesis event source mapping throughput on Lambda Managed Instances | 25 MB per second. Can be increased. | 
| DynamoDB event source mapping throughput on Lambda Managed Instances | 10 MB per second. Can be increased. | 
| Invoke request throughput for asynchronous invocations on Lambda Managed Instances | 5 MB per second. Can be increased. | 

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-best-practices.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-best-practices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-metrics.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-metrics.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "CloudWatch metrics for Lambda Managed Instances" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-quotas.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-quotas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Lambda Managed Instances quotas" (decision 2026-12-02).
- Corrected from the official docs: the source says "ExecutionEnvironmentMaxConcurrency"; this is the link text of the four throttle reason metric links. The Python runtime page of the same guide (https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-python-runtime.html, retrieved 2026-12-07) states that the maximum number of concurrent requests per execution environment "is controlled by the `PerExecutionEnvironmentMaxConcurrency` setting in the function configuration", and the Lambda API model (https://github.com/aws/api-models-aws, commit 5f67801665323ce243c208079783ed895324e99a; checked 2026-12-07) names the `LambdaManagedInstancesCapacityProviderConfig` member `PerExecutionEnvironmentMaxConcurrency`, so the link text was changed; the link targets are unchanged.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that updates the scaling configuration of a capacity provider is shown here, because the sections "Capacity provider configuration" and "Scaling configuration" describe the same setting.

## Related

- [README](./README.md)
- [Capacity providers](./lambda-managed-instances-capacity-providers.md)
- [Scaling Lambda Managed Instances](./lambda-managed-instances-scaling.md)
- [Security and permissions](./lambda-managed-instances-security.md)
- [Networking for Lambda Managed Instances](./lambda-managed-instances-networking.md)
- [Troubleshooting Lambda Managed Instances](./lambda-managed-instances-troubleshooting.md)
