---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html
---

# Improving startup performance with Lambda SnapStart

## Signature / Usage

Lambda SnapStart can provide as low as sub-second startup performance, typically with no changes to your Event Function code. SnapStart makes it easier to build highly responsive and scalable applications without provisioning resources or implementing complex performance optimizations.

The largest contributor to startup latency (often referred to as cold start time) is the time that Lambda spends initializing the function, which includes loading the function's code, starting the runtime, and initializing the function code. With SnapStart, Lambda initializes your Event Function when you publish a function version. Lambda takes a [Firecracker MicroVM](https://aws.amazon.com/blogs/opensource/firecracker-open-source-secure-fast-microvm-serverless/) snapshot of the memory and disk state of the initialized [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html), encrypts the snapshot, and intelligently caches it to optimize retrieval latency.

To ensure resiliency, Lambda maintains several copies of each snapshot. Lambda automatically patches snapshots and their copies with the latest runtime and security updates. For information about how runtime updates apply to SnapStart function versions, see [Supported features and limitations](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html#snapstart-runtimes). When you invoke the Event Function version for the first time, and as the invocations scale up, Lambda resumes new execution environments from the cached snapshot instead of initializing them from scratch, improving startup latency.

> [!IMPORTANT]
> If your applications depend on uniqueness of state, you must evaluate your function code and verify that it is resilient to snapshot operations. For more information, see [Handling uniqueness with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html).

If you encounter issues, see [Troubleshooting SnapStart errors for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-troubleshooting.html).

### When to use SnapStart

Lambda SnapStart is designed to address the latency variability introduced by one-time initialization code, such as loading module dependencies or frameworks. These operations can sometimes take several seconds to complete during the initial invocation. Use SnapStart to reduce this latency from several seconds to as low as sub-second, in optimal scenarios. SnapStart works best when used with function invocations at scale. Functions that are invoked infrequently might not experience the same performance improvements.

SnapStart is particularly beneficial for two main types of applications:
- **Latency-sensitive APIs and user flows:** Functions that are part of critical API endpoints or user-facing flows can benefit from SnapStart's reduced latency and improved response times.
- **Latency-sensitive data processing workflows:** Time-bound data processing workflows that use Lambda Event Functions can achieve better throughput by reducing outlier function initialization latency.

[Provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html) keeps Event Functions initialized and ready to respond in double-digit milliseconds. Use provisioned concurrency if your application has strict cold start latency requirements that can't be adequately addressed by SnapStart.

### Supported features and limitations

SnapStart supports the following [Lambda managed runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) and the corresponding AWS Lambda base images across ZIP and container image deployment format:
- Java 11 and later
- Python 3.12 and later
- .NET 8 and later. If you're using the [Lambda Annotations framework for .NET](https://docs.aws.amazon.com/lambda/latest/dg/csharp-handler.html#csharp-handler-annotations), upgrade to [Amazon.Lambda.Annotations](https://www.nuget.org/packages/Amazon.Lambda.Annotations) version 1.6.0 or later to ensure compatibility with SnapStart.

For container images built on AWS Lambda base images or custom base images, refer to [Implementing SnapStart hooks for container images](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks-custom.html) and validate your function code for handling SnapStart [uniqueness requirements](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html).

Other managed runtimes (such as `nodejs24.x` and `ruby4.0`) and [OS-only runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-provided) are not supported. SnapStart does not support [provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html), [Amazon Elastic File System (Amazon EFS)](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html), [Amazon S3 Files](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-files.html), or ephemeral storage greater than 512 MB.

> [!NOTE]
> You can use SnapStart only on [published function versions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html#configuration-versions-config) and [aliases](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html) that point to versions. You can't use SnapStart on a function's unpublished version ($LATEST).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html

```
aws lambda update-function-configuration \
  --function-name my-function \
  --snap-start ApplyOn=PublishedVersions
```

> [!NOTE]
> When you publish a function version with SnapStart turned on, the version takes its [runtime update mode](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-controls) from `$LATEST` at that time, and in **Manual** mode, its runtime version. You can't change these settings on the published version. To change them, change `$LATEST`, publish a new function version from `$LATEST`, and then shift traffic to the new version. To publish a new function version, you must change the function's code or configuration (such as an environment variable). A runtime-only change, such as changing the runtime update mode or runtime version, isn't enough. For more information, see [Two-phase runtime version rollout](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-two-phase) and [Roll back a runtime version using Manual runtime update mode](https://docs.aws.amazon.com/lambda/latest/dg/runtime-management-configure-settings.html#runtime-management-rollback-manual).

### Supported Regions

Lambda SnapStart is available in all [commercial Regions](https://docs.aws.amazon.com/glossary/latest/reference/glos-chap.html#region) except Asia Pacific (New Zealand) and Asia Pacific (Taipei).

### Compatibility considerations

With SnapStart, Lambda uses a single snapshot as the initial state for multiple execution environments. If your function uses any of the following during the [initialization phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-ib), then you might need to make some changes before using SnapStart:

**Uniqueness**  
If your initialization code generates unique content that is included in the snapshot, then the content might not be unique when it is reused across execution environments. To maintain uniqueness when using SnapStart, you must generate unique content after initialization. This includes unique IDs, unique secrets, and entropy that's used to generate pseudorandomness. To learn how to restore uniqueness, see [Handling uniqueness with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html).

**Network connections**  
The state of connections that your Event Function establishes during the initialization phase isn't guaranteed when Lambda resumes your function from a snapshot. Validate the state of your network connections and re-establish them as necessary. In most cases, network connections that an AWS SDK establishes automatically resume. For other connections, review the [best practices](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-best-practices.html). 

**Temporary data**  
Some functions download or initialize ephemeral data, such as temporary credentials or cached timestamps, during the initialization phase. Refresh ephemeral data in the function handler before using it, even when not using SnapStart.

### SnapStart pricing

> [!NOTE]
> For Java managed runtimes, there's no additional cost for SnapStart. You're charged based on the number of requests for your functions, the time that it takes your code to run, and the memory configured for your function.

The cost of using SnapStart includes the following:
- **Caching:** For every function version that you publish with SnapStart enabled, you pay for the cost of caching and maintaining the snapshot. The price depends on the amount of [memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) that you allocate to your function. You're charged for a minimum of 3 hours.

  You continue to be charged as long as your function remains [active](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html#snapstart-active). Use the [ListVersionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_ListVersionsByFunction.html) API action to identify function versions, and then use [DeleteFunction](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteFunction.html) to delete unused versions. To automatically delete unused function versions, see the [Lambda Version Cleanup](https://serverlessland.com/workflows/step-functions-lambda-version-cleanup) pattern on Serverless Land.
- **Restoration:** Each time a function instance is restored from a snapshot, you pay a restoration charge. The price depends on the amount of memory you allocate to your function.

As with all Lambda Event Functions, duration charges apply to code that runs in the function handler. For SnapStart functions, duration charges also apply to initialization code that's declared outside of the handler, the time it takes for the runtime to load, and any code that runs in a [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html). Duration is calculated from the time that your code begins running until it returns or otherwise ends, rounded up to the nearest 1 ms. Lambda maintains cached copies of your snapshot for resiliency and automatically applies software updates, such as runtime upgrades and security patches to them. Charges apply each time that Lambda re-runs your initialization code to apply software updates.

For more information about the cost of using SnapStart, see [AWS Lambda Pricing](https://aws.amazon.com/lambda/pricing/#SnapStart_Pricing).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that activates SnapStart on published versions is shown here, because the page states that SnapStart works only on published function versions and aliases that point to versions.
- Scope: this page covers AWS Lambda SnapStart only; for startup-time features of other platforms, see the `cloudflare-workers`, `vercel` or `gcp-run` skill.

## Related

- [README](./README.md)
- [Activating and managing Lambda SnapStart](./snapstart-activate.md)
- [Handling uniqueness with Lambda SnapStart](./snapstart-uniqueness.md)
