---
source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-troubleshooting.html
---

# Troubleshooting tenant isolation for Lambda Event Functions

## Signature / Usage

This page addresses common issues that occur when using tenant isolation for AWS Lambda.

### InvalidParameterValueException

**Error :** Tenant ID configuration not specified or passed to a function when tenant isolation is not enabled.

#### Common causes

This error occurs when invoking a tenant-isolated function without a tenant ID, or invoking a non-tenant-isolated function with a tenant ID.

#### Resolution

Add a tenant ID if the function has tenant isolation enabled, or remove the tenant ID if the function doesn't have tenant isolation enabled.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html

```bash
aws lambda invoke \
    --function-name {{image-analysis}} \
    --tenant-id {{blue}} \
    response.json
```

### TooManyRequestsException

**Error:** Rate exceeded

#### Common causes

In addition to rate limiting based on [maximum concurrent executions](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#compute-and-storage) and [function scaling rate](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html), Lambda limits the maximum number of tenant-aware execution environments (active or idle) that can exist at a time to 2,500 for every 1,000 concurrent executions of your function. 

#### Resolution

To fix this issue, you can either lower the rate at which invocation requests with unique tenant identifiers are made, [implement retries with backoff and jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/), or [request a function concurrency limit increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-troubleshooting.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-troubleshooting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that invokes a tenant-isolated function with `--tenant-id` is shown here, because the resolution of `InvalidParameterValueException` is to add a tenant ID to the invocation of a tenant-isolated function.

## Related

- [README](./README.md)
- [Invoking Lambda Event Functions with tenant isolation](./tenant-isolation-invoke.md)
- [Enabling tenant isolation for Lambda Event Functions](./tenant-isolation-configure.md)
