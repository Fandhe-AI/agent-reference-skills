---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-metrics.html
---

# CloudWatch metrics for Lambda Managed Instances

## Signature / Usage

You can monitor Lambda Managed Instances using CloudWatch metrics. Lambda automatically publishes metrics to CloudWatch to help you monitor resource utilization, track costs, and optimize performance.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html

```bash
aws lambda put-function-scaling-config \
  --function-name {{my-lmi-function}} \
  --qualifier '$LATEST.PUBLISHED' \
  --function-scaling-config MinExecutionEnvironments={{5}},MaxExecutionEnvironments={{20}} \
  --region {{us-east-1}}
```

### Available metrics

Lambda Managed Instances provides metrics at two levels: capacity provider level and execution environment level.

#### Capacity provider level metrics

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

#### Execution environment level metrics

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

### Throttle reason metrics

Lambda Managed Instances emits granular throttle reason metrics that identify the resource constraint that caused a throttle. For each throttle, Lambda emits exactly one of the following sub-metrics with a value of 1, while the remaining three are emitted with a value of 0:
- **ConcurrencyThrottles** – The execution environment reached its maximum concurrency limit. This can be addressed by either raising [ExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) or by [scaling execution environments more aggressively](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-target-resource-utilization).
- **CPUThrottles** – The execution environment exhausted its allocated CPU resources. This can be addressed by increasing your function's [vCPU allocation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-function-memory-vcpus) or by reducing [ExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) to lower per-environment load.
- **MemoryThrottles** – The execution environment exhausted its allocated memory. This can be addressed by increasing your function's [memory allocation](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) or by reducing [ExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) to lower per-environment load.
- **DiskThrottles** – The execution environment exhausted its allocated disk space. This can be addressed by increasing your function's [ephemeral storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html) or by reducing [ExecutionEnvironmentMaxConcurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html#lambda-managed-instances-maximum-concurrency) to lower per-environment load.

Lambda always emits the standard `Throttles` metric alongside these sub-metrics. Use these metrics to understand why your function is scaling and whether to adjust your maximum concurrency, function memory, vCPU allocation, or disk configuration. For the full list of Lambda metrics, see [Types of metrics for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html).

### Metric frequency and retention

Lambda Managed Instances metrics are published at 1-minute intervals and retained for 15 months.

### Viewing metrics in CloudWatch

**To view Lambda Managed Instances metrics in the CloudWatch console**

1. Open the CloudWatch console at [console.aws.amazon.com/cloudwatch/](https://console.aws.amazon.com/cloudwatch/).

1. In the navigation pane, choose **Metrics**.

1. In the **All metrics** tab, choose **AWS/Lambda**.

1. Choose the metric dimension you want to view:
   - For capacity provider level metrics, filter by **CapacityProviderName** and **InstanceType**
   - For execution environment level metrics, filter by **CapacityProviderName**, **FunctionName**, and **Resource**

1. Select the metrics you want to monitor.

### Using metrics to optimize performance

Monitor CPU and memory utilization to understand if your functions are properly sized. High utilization might indicate the need for larger instance types or increased function memory allocation. Track concurrency metrics to understand scaling behavior and identify potential throttling.

Monitor capacity metrics to verify sufficient resources are available for your workloads. The **vCPUAvailable** and **MemoryAvailable** metrics help you understand remaining capacity on your instances.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-metrics.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-metrics.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that sets the minimum and maximum number of execution environments is shown here. This is one of the scaling adjustments that the throttle reason metrics on this page point to (for example `ConcurrencyThrottles`); it does not read or list metrics. Replace `{{my-lmi-function}}`, `{{5}}`, `{{20}}`, and `{{us-east-1}}` with your own values.

## Related

- [README](./README.md)
- [Capacity provider system logs for Lambda Managed Instances](./lambda-managed-instances-monitoring-system-logs.md)
- [Scaling Lambda Managed Instances](./lambda-managed-instances-scaling.md)
- [Capacity providers](./lambda-managed-instances-capacity-providers.md)
- [Monitoring GPU-accelerated Event Functions](./lambda-managed-instances-gpu-monitoring.md)
- [Best practices for Lambda Managed Instances](./lambda-managed-instances-best-practices.md)
- [Troubleshooting Lambda Managed Instances](./lambda-managed-instances-troubleshooting.md)
