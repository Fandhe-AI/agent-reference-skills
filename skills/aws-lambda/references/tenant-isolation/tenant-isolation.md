---
source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation.html
---

# Tenant isolation

## Signature / Usage

Use tenant isolation mode when you need isolated request processing for individual end-users or tenants invoking a Lambda Event Function, previously known as a Lambda function. This capability simplifies building multi-tenant applications that process tenant-specific code or data, such as SaaS platforms for workflow automation or code execution, by removing the need to manage tenant-specific function resources and request routing logic.

Multi-tenant applications have strict isolation requirements when running code or processing data for individual tenants or end-users. With tenant isolation mode, Lambda uses a customer-specified tenant identifier to route requests to underlying function execution environments, ensuring that a function's execution environments are only used to serve invocations from the specified end-user or tenant. Lambda's function execution environments use [Firecracker virtualization](https://firecracker-microvm.github.io/) to provide workload isolation.

When an Event Function using tenant isolation mode receives an invoke with a tenant identifier, Lambda first attempts to locate an available execution environment associated with that tenant identifier. If no execution environments exist, Lambda creates and assigns a new execution environment to that tenant. As function invocations with the specified tenant identifier scale up, Lambda locates or creates new execution environments as necessary.

To learn how to use tenant isolation, see [Enabling tenant isolation for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-configure.html). For information about accessing tenant context in your code, see [Accessing tenant identifier in Lambda Event Function code](https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-context.html). To monitor tenant-isolated functions, see [Monitoring Lambda Event Functions with tenant isolation](https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-monitor.html). For help resolving issues, see [Troubleshooting tenant isolation for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-troubleshooting.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html

```bash
aws lambda invoke \
    --function-name {{image-analysis}} \
    --tenant-id {{blue}} \
    response.json
```

### When to use tenant isolation mode

Use tenant isolation mode when you need to serve multiple end-users or tenants using a single Lambda Event Function, while ensuring that the execution environments used to process invocations for individual tenants remain isolated from one another. This strict isolation of execution environments is required for multi-tenant applications that:
- **Execute end-user supplied code**: Maintaining separate execution environments for individual tenants can limit the impact of executing user-supplied code that might be incorrect or malicious.
- **Process tenant-specific data**: Maintaining separate execution environments for individual tenants can prevent exposure of sensitive tenant-specific data to other tenants.

Multiple invocation requests from the same tenant can re-use the same function execution environment, reducing cold-starts and improving response times for latency sensitive applications.

### Supported features and limitations

Tenant isolation mode is not supported with Event Functions that use [function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html), [provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html), or [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html), or with Event Functions that run on [Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.html). You can send requests to a tenant-isolated function using [synchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html), [asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html), or by using [Amazon API Gateway as an event-trigger](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html).

### Supported AWS Regions

Tenant isolation mode is supported in all [commercial Regions](https://docs.aws.amazon.com/general/latest/gr/glos-chap.html#region) except Asia Pacific (New Zealand).

### Considerations

When using tenant isolation with your Lambda Event Functions, keep the following in mind:
- **Immutable configuration**: Tenant isolation is an immutable function property. It can only be enabled when creating a function.
- **Required tenant-id parameter**: Event Functions using tenant isolation mode must be invoked with a `tenant-id` parameter. Omitting this parameter causes function invocations to fail.
- **Execution role applies to all tenants**: Invocations from all tenants use the permissions defined in your Lambda Event Function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).
- **Concurrency**: There are no changes to your Event Function's [concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html) or [scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html) when using tenant isolation. Lambda imposes a limit of 2,500 tenant-isolated execution environments (active or idle) for every 1,000 [concurrent executions](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#compute-and-storage) configured for your Lambda Event Function.

### Pricing

You are charged when Lambda creates a new tenant-isolated execution environment. The price depends on the amount of [memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) that you allocate to your Event Function and the [CPU architecture](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html) that you use. For more information, see [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing).

### Isolation mode

The following table outlines differences between Lambda Event Functions with and without tenant isolation.

| Feature | With tenant isolation | Without tenant isolation | 
| --- | --- | --- | 
| Isolation type | Tenant-level isolation | Function-level isolation | 
| Environment reuse | Execution environments are never reused across different tenants | Execution environments might be reused across invocations of the same function | 
| Data isolation | Data from other tenants is not accessible | Data from previous invocations of the same function version might be accessible | 
| Cold starts | More cold starts due to tenant-specific environments | Fewer cold starts due to environment reuse | 
| Pricing | Additional charge besides the standard Lambda pricing | Standard Lambda pricing | 

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that invokes a tenant-isolated function with `--tenant-id` is shown here, because the page states that functions using tenant isolation mode must be invoked with a `tenant-id` parameter.
- Scope: this page covers AWS Lambda tenant isolation only; for multi-tenant isolation on other platforms, see the `cloudflare-workers`, `vercel` or `gcp-run` skill.

## Related

- [README](./README.md)
- [Enabling tenant isolation for Lambda Event Functions](./tenant-isolation-configure.md)
- [Invoking Lambda Event Functions with tenant isolation](./tenant-isolation-invoke.md)
