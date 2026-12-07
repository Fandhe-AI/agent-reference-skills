---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.html
---

# Lambda Managed Instances

## Signature / Usage

With Lambda Managed Instances, you can run Lambda Event Functions on your current-generation Amazon EC2 instances, including the latest Graviton and GPU-accelerated instances, network-optimized instances, and other specialized compute options. You don't need to manage instance lifecycles, operating system and language runtime patching, routing, load balancing, or scaling policies. With Lambda Managed Instances, you benefit from EC2 pricing advantages, including EC2 Savings Plans and Reserved Instances. Lambda Managed Instances currently support only Lambda Event Functions.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.html

```bash
aws lambda create-capacity-provider \
  --capacity-provider-name my-capacity-provider \
  --vpc-config SubnetIds=subnet-12345,subnet-67890,subnet-11111,SecurityGroupIds=sg-12345 \
  --permissions-config CapacityProviderOperatorRoleArn=arn:aws:iam::123456789012:role/MyOperatorRole \
  --instance-requirements Architectures=x86_64 \
  --capacity-provider-scaling-config ScalingMode=Auto
```

For a list of supported instance types, go to the [AWS Lambda Pricing](https://aws.amazon.com/lambda/pricing/#:~:text=EPU%20pricing%20applies.-,Management%20Fees,-Pricing%20Example%3A%20High) page and select your AWS Region.

### Key capabilities

Lambda Managed Instances provides the following capabilities:
- **Choose suitable instances** - Select [appropriate instances](https://aws.amazon.com/lambda/pricing/#:~:text=EPU%20pricing%20applies.-,Management%20Fees,-Pricing%20Example%3A%20High) based on performance and cost requirements, including access to the latest CPUs and GPUs, configurable memory-CPU ratios, and high-bandwidth networking.
- **Automatic provisioning** - AWS automatically provisions suitable instances and spins up function execution environments.
- **Dynamic scaling** - Instances scale dynamically based on your function traffic patterns.
- **Fully managed experience** - AWS handles infrastructure management, scaling, patching, and routing, with the same extensive event-source integrations you're familiar with.

### When to use Lambda Managed Instances

Consider Lambda Managed Instances for the following use cases:
- **High volume-predictable workloads** - Ideal for steady-state workloads without unexpected traffic spikes. Lambda Managed Instances scale to handle traffic doubling within five minutes by default.
- **Performance-critical applications** - Access to the latest CPUs and GPUs, varying memory-CPU ratios, and high network throughput
- **Regulatory requirements** - Granular governance needs with control over VPC and instance placement
- **Variety of applications** - Event-driven applications, media/data processing, web applications, and legacy workloads migrating to serverless

### How it works

Lambda Managed Instances uses capacity providers as the foundation for running your functions:

1. **Create a capacity provider** - Define where your functions run by specifying VPC configuration and optionally, instance requirements, and scaling configuration

1. **Create your function** - Create Lambda functions as usual and attach them to a capacity provider

1. **Publish a function version** - Function versions become active on capacity provider instances once published

When you publish a function version with a capacity provider, Lambda launches Managed Instances in your account. It launches three instances by default for AZ resiliency and starts three execution environments before marking your function version ACTIVE. If you attach a function to an existing capacity provider that is already running other functions, Lambda might not spin up new instances if the available instances already have capacity to accommodate the new function's execution environments.

### Concurrency model

Lambda Managed Instances support multi-concurrent invocations, where one execution environment can handle multiple invocations at the same time. This differs from the Lambda (default) compute type, which provides a single concurrency model where one execution environment can run a maximum of one invoke at a time. Multi-concurrency yields better utilization of your underlying EC2 instances and is especially beneficial for IO-heavy applications like web services or batch jobs. This change in execution model means that thread safety, state management, and context isolation must be handled differently depending on the runtime.

### Tenancy and isolation

Lambda (default) compute type is multi-tenant, making use of Firecracker MicroVM technology to provide isolation between execution environments running on shared Lambda fleets. Lambda Managed Instances run in your account, providing the latest EC2 hardware and pricing options. Managed Instances use containers running on EC2 Nitro instances to provide isolation rather than Firecracker. Capacity providers serve as the security boundary for Lambda functions. Functions execute in containers within instances.

#### Understanding managed instances

Lambda Managed Instances functions run on [EC2 managed instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-managed-instances.html) in your account. These instances are fully managed by Lambda, which means you have restricted permissions on them compared to standard EC2 instances. You can identify Lambda Managed Instances in your account by:
- The presence of the `Operator` field in EC2 `DescribeInstances` output
- The `aws:lambda:capacity-provider` tag on the instance

You cannot perform standard EC2 operations directly on these instances, such as terminating them manually. To destroy managed instances, delete the associated capacity provider. Lambda then terminates the instances as part of the capacity provider deletion process.

Managed instances are hidden from your EC2 console views and API list operations by default. You can adjust the visibility using the [managed resource visibility setting](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-managed-instances.html#managed-resource-visibility-settings). Managed instances remain fully operational and billable in your AWS account.

### Pricing

Lambda Managed Instances uses EC2-based pricing with a 15% management fee on top of the EC2 instance cost. This pricing model supports EC2 Savings Plans, Reserved Instances and any other pricing discounts applied to your EC2 usage. Refer to pricing page for additional details: [https://aws.amazon.com/lambda/pricing/](https://aws.amazon.com/lambda/pricing/)

To compare the cost of running your functions on Lambda default, Lambda Managed Instances, and self-managed Amazon EC2, use the [Lambda Managed Instances pricing calculator](https://aws-samples.github.io/sample-aws-lambda-managed-instances/).

> [!IMPORTANT]
> EC2 pricing discounts only apply to the underlying EC2 compute, not to the management fee.

### How Lambda Managed Instances differs from the Lambda (default) compute type

Lambda Managed Instances changes how Lambda processes requests compared to Lambda (default).

**Key differences:**

|  | Lambda (default) | Lambda Managed Instances | 
| --- | --- | --- | 
| Concurrency model | Single concurrency model where one execution environment can support a maximum of one invocation at a time | Multi-concurrent invocations where one execution environment can handle multiple invocations simultaneously, increasing throughput especially for IO-heavy applications | 
| Tenancy and isolation | Multi-tenant, using Firecracker MicroVM technology to provide isolation between execution environments running on shared Lambda fleets | Run in your account, using EC2 Nitro to provide isolation. Capacity providers serve as the security boundary, with functions executing in containers within instances | 
| Pricing model | Per-request duration pricing | Instance-based pricing with EC2 pricing models, including On-Demand and Reserved Instances, and savings options such as Compute Savings Plans | 
| Scaling behavior | Scales when there is no free execution environment to handle an incoming invocation (cold start). Scales to zero without traffic | Scales asynchronously based on CPU resource utilization and multi-concurrency saturation. Without traffic, scales to the minimum number of execution environments you configure. | 
| Best suited for | Functions with bursty traffic that can handle some cold-start time, or applications without sustained load that benefit from scale to zero | High volume predictable traffic functions when you want the flexibility, pricing plans, and hardware options of EC2 | 

### Core concepts

Lambda Managed Instances introduces several core concepts that differ from traditional Lambda functions. Understanding these concepts is essential for effectively deploying and managing your Lambda Event Functions on EC2 infrastructure.

**Capacity providers** form the foundation of Lambda Managed Instances. A capacity provider defines the compute infrastructure where your functions execute, including VPC configuration, instance requirements, and scaling policies. Capacity providers also serve as the security boundary for your functions, meaning all functions assigned to the same capacity provider must be mutually trusted.

**Scaling behavior** differs significantly from traditional Lambda functions. Instead of scaling on-demand when invocations arrive, Managed Instances scale asynchronously based on CPU resource utilization. This approach eliminates cold starts but requires planning for traffic growth. If your traffic more than doubles within 5 minutes, you may experience throttles as Lambda scales up capacity to meet demand.

**Security and permissions** require careful consideration. You need operator role permissions to allow Lambda to manage EC2 resources in your capacity providers. Additionally, users need the `lambda:PassCapacityProvider` permission to assign functions to capacity providers, acting as a security gate to control which functions can run on specific infrastructure.

**Multi-concurrent execution** is a key characteristic of Managed Instances. Each execution environment can handle multiple invocations simultaneously, maximizing resource utilization for IO-heavy applications. This differs from traditional Lambda where each environment processes one request at a time. This execution model requires attention to thread safety, state management, and context isolation depending on your runtime.

For details about publishing function versions to your capacity provider, see [$LATEST.PUBLISHED version in Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-version-publishing.html).

The following sections provide detailed information about each core concept.

### Monitoring Lambda Managed Instances

Lambda provides two types of monitoring data for your capacity providers: metrics and system logs. Together, these give you visibility into resource utilization, instance lifecycle events, and operational issues.
- **Metrics** – Lambda automatically publishes CloudWatch metrics for your capacity providers to help you monitor resource utilization, track costs, and optimize performance. For more information, see [CloudWatch metrics for Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-metrics.html).
- **System logs** – Lambda automatically sends system logs to CloudWatch Logs that record instance lifecycle events and errors for your capacity provider. For more information, see [Capacity provider system logs for Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-system-logs.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that creates a capacity provider is shown here, because the page describes capacity providers as the compute foundation that Managed Instances functions run on.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-core-concepts.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-core-concepts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Core concepts" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Monitoring Lambda Managed Instances" (decision 2026-12-02).
- Distance: this page describes AWS Lambda only; for other serverless platforms see `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions).

## Related

- [README](./README.md)
- [Getting started with Lambda Managed Instances](./lambda-managed-instances-getting-started.md)
