---
source: https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html
---

# Configuring provisioned concurrency for an Event Function

## Signature / Usage

In Lambda, [concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html) is the number of in-flight requests that your Event Function is currently handling. There are two types of concurrency controls available:
- Reserved concurrency – This sets both the maximum and minimum number of concurrent instances allocated to your Event Function. When an Event Function has reserved concurrency, no other Event Function can use that concurrency. Reserved concurrency is useful for ensuring that your most critical functions always have enough concurrency to handle incoming requests. Additionally, reserved concurrency can be used for limiting concurrency to prevent overwhelming downstream resources, like database connections. Reserved concurrency acts as both a lower and upper bound - it reserves the specified capacity exclusively for your function while also preventing it from scaling beyond that limit. Configuring reserved concurrency for a function incurs no additional charges.
- Provisioned concurrency – This is the number of pre-initialized execution environments allocated to your Event Function. These execution environments are ready to respond immediately to incoming function requests. Provisioned concurrency is useful for reducing cold start latencies for functions and designed to make functions available with double-digit millisecond response times. Generally, interactive workloads benefit the most from the feature. Those are applications with users initiating requests, such as web and mobile applications, and are the most sensitive to latency. Asynchronous workloads, such as data processing pipelines, are often less latency sensitive and so do not usually need provisioned concurrency. Configuring provisioned concurrency incurs additional charges to your AWS account.

This topic details how to manage and configure provisioned concurrency. For a conceptual overview of these two types of concurrency controls, see [Reserved concurrency and provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#reserved-and-provisioned). For more information on configuring reserved concurrency, see [Configuring reserved concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html).

> [!NOTE]
> Lambda Event Functions linked to an Amazon MQ event source mapping have a default maximum concurrency. For Apache Active MQ, the maximum number of concurrent instances is 5. For Rabbit MQ, the maximum number of concurrent instances is 1. Setting reserved or provisioned concurrency for your Event Function doesn't change these limits. To request an increase in the default maximum concurrency when using Amazon MQ, contact Support.

**Topics**
- [Configuring provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#configuring-provisioned-concurrency)
- [Accurately estimating required provisioned concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#estimating-provisioned-concurrency)
- [Optimizing Event Function code when using provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#optimizing-latency)
- [Using environment variables to view and control provisioned concurrency behavior](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#pc-environment-variables)
- [Understanding logging and billing behavior with provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#pc-logging-behavior)
- [Using Application Auto Scaling to automate provisioned concurrency management](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#managing-provisioned-concurency)

### Configuring provisioned concurrency

You can configure provisioned concurrency settings for a Lambda Event Function using the Lambda console or the Lambda API.

**To allocate provisioned concurrency for an Event Function (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the Event Function you want to allocate provisioned concurrency for.

1. Choose **Configuration** and then choose **Concurrency**.

1. Under **Provisioned concurrency configurations**, choose **Add configuration**.

1. Choose the qualifier type, and alias or version.
> [!NOTE]
> You cannot use provisioned concurrency with the $LATEST version of any Event Function.
> If your Event Function has an event source, make sure that event source points to the correct Event Function alias or version. Otherwise, your Event Function won't use provisioned concurrency environments.

1. Enter a number under **Provisioned concurrency**.

1. Choose **Save**.

You can configure up to the **Unreserved account concurrency** in your account, minus 100. The remaining 100 units of concurrency are for Event Functions that aren't using reserved concurrency. For example, if your account has a concurrency limit of 1,000, and you haven't assigned any reserved or provisioned concurrency to any of your other Event Functions, you can configure a maximum of 900 provisioned concurrency units for a single Event Function.

![An error occurs if you try to allocate too much provisioned concurrency.](https://docs.aws.amazon.com/lambda/latest/dg/images/provisioned-concurrency-over-limit.png)

Configuring provisioned concurrency for an Event Function has an impact on the concurrency pool available to other Event Functions. For instance, if you configure 100 units of provisioned concurrency for `function-a`, other Event Functions in your account must share the remaining 900 units of concurrency. This is true even if `function-a` doesn't use all 100 units.

It's possible to allocate both reserved concurrency and provisioned concurrency for the same Event Function. In such cases, the provisioned concurrency cannot exceed the reserved concurrency.

This limitation extends to Event Function versions. The maximum provisioned concurrency you can assign to a specific Event Function version is the Event Function's reserved concurrency minus the provisioned concurrency on other Event Function versions.

To configure provisioned concurrency with the Lambda API, use the following API operations.
- [PutProvisionedConcurrencyConfig](https://docs.aws.amazon.com/lambda/latest/api/API_PutProvisionedConcurrencyConfig.html)
- [GetProvisionedConcurrencyConfig](https://docs.aws.amazon.com/lambda/latest/api/API_GetProvisionedConcurrencyConfig.html)
- [ListProvisionedConcurrencyConfigs](https://docs.aws.amazon.com/lambda/latest/api/API_ListProvisionedConcurrencyConfigs.html)
- [DeleteProvisionedConcurrencyConfig](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteProvisionedConcurrencyConfig.html)

For example, to configure provisioned concurrency with the AWS Command Line Interface (CLI), use the `put-provisioned-concurrency-config` command. The following command allocates 100 units of provisioned concurrency for the `BLUE` alias of an Event Function named `my-function`:

```
aws lambda put-provisioned-concurrency-config --function-name my-function \
  --qualifier BLUE \
  --provisioned-concurrent-executions 100
```

You should see output that looks like the following:

```
{
  "RequestedProvisionedConcurrentExecutions": 100,
  "AllocatedProvisionedConcurrentExecutions": 0,
  "Status": "IN_PROGRESS",
  "LastModified": "2023-01-21T11:30:00+0000"
}
```

### Accurately estimating required provisioned concurrency for an Event Function

You can view any active Event Function's concurrency metrics using [CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/working_with_metrics.html). Specifically, the `ConcurrentExecutions` metric shows you the number of concurrent invocations for Event Functions in your account.

![Graph showing concurrency for an Event Function over time.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-concurrent-executions-metrics.png)

The previous graph suggests that this Event Function serves an average of 5 to 10 concurrent requests at any given time, and peaks at 20 requests. Suppose that there are many other Event Functions in your account. **If this Event Function is critical to your application and you need a low-latency response on every invocation**, configure at least 20 units of provisioned concurrency.

Recall that you can also [calculate concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#calculating-concurrency) using the following formula:

```
Concurrency = (average requests per second) * (average request duration in seconds)
```

To estimate how much concurrency you need, multiply average requests per second with the average request duration in seconds. You can estimate average requests per second using the `Invocations` metric, and the average request duration in seconds using the `Duration` metric.

When configuring provisioned concurrency, Lambda suggests adding a 10% buffer on top of the amount of concurrency your Event Function typically needs. For example, if your Event Function usually peaks at 200 concurrent requests, set the provisioned concurrency to 220 (200 concurrent requests \+ 10% = 220 provisioned concurrency).

### Optimizing Event Function code when using provisioned concurrency

If you're using provisioned concurrency, consider restructuring your Event Function code to optimize for low latency. For Event Functions using provisioned concurrency, Lambda runs any initialization code, such as loading libraries and instantiating clients, during allocation time. Therefore, it's advisable to move as much initialization outside of the main Event Function handler to avoid impacting latency during actual Event Function invocations. In contrast, initializing libraries or instantiating clients within your main handler code means your Event Function must run this each time it's invoked (this occurs regardless of whether you're using provisioned concurrency).

For on-demand invocations, Lambda might need to rerun your initialization code every time your Event Function experiences a cold start. For such Event Functions, you might choose to defer initialization of a specific capability until your Event Function needs it. For example, consider the following control flow for a Lambda handler:

```
def handler(event, context):
    ...
    if ( some_condition ):
        // Initialize CLIENT_A to perform a task
    else:
        // Do nothing
```

In the previous example, instead of initializing `CLIENT_A` outside of the main handler, the developer initialized it within the `if` statement. By doing this, Lambda runs this code only if `some_condition` is met. If you initialize `CLIENT_A` outside the main handler, Lambda runs that code on every cold start. This can increase overall latency.

You can measure cold starts as Lambda scales up by adding X-Ray monitoring to your Event Function. An Event Function using provisioned concurrency does not exhibit cold start behavior for invocations served by a pre-initialized execution environment, since the environment is prepared ahead of invocation. Cold starts can still occur when an environment is reset or recycled, or when traffic exceeds the provisioned concurrency and Lambda uses on-demand environments. However, provisioned concurrency must be applied to a [specific version or alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) of an Event Function, not the $LATEST version. In cases where you continue to see cold start behavior, ensure that you are invoking the version of alias with provisioned concurrency configured.

### Using environment variables to view and control provisioned concurrency behavior

It's possible for your Event Function to use up all of its provisioned concurrency. Lambda uses on-demand instances to handle any excess traffic. To determine the type of initialization Lambda used for a specific environment, check the value of the `AWS_LAMBDA_INITIALIZATION_TYPE` environment variable.

For the two initialization types compared here, the possible values are `provisioned-concurrency` or `on-demand`; the variable can also be `snap-start` or `lambda-managed-instances` (see the Lambda environment variables reference). The value of `AWS_LAMBDA_INITIALIZATION_TYPE` is immutable and remains constant throughout the lifetime of the environment. To check the value of an environment variable in your Event Function code, see [Retrieving Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#retrieve-environment-variables).

If you're using the .NET 8 runtime, you can configure the `AWS_LAMBDA_DOTNET_PREJIT` environment variable to improve the latency for Event Functions, even if they don't use provisioned concurrency. The .NET runtime employs lazy compilation and initialization for each library that your code calls for the first time. As a result, the first invocation of a Lambda Event Function might take longer than subsequent ones. To mitigate this, you can choose one of three values for `AWS_LAMBDA_DOTNET_PREJIT`:
- `ProvisionedConcurrency`: Lambda performs ahead-of-time JIT compilation for all environments using provisioned concurrency. This is the default value.
- `Always`: Lambda performs ahead-of-time JIT compilation for every environment, even if the Event Function doesn't use provisioned concurrency.
- `Never`: Lambda disables ahead-of-time JIT compilation for all environments.

### Understanding logging and billing behavior with provisioned concurrency

For provisioned concurrency environments, your Event Function's initialization code runs during allocation, and periodically as Lambda recycles instances of your environment. Lambda bills you for initialization even if the environment instance never processes a request. Provisioned concurrency runs continually and incurs separate billing from initialization and invocation costs. For more details, see [AWS Lambda Pricing](https://aws.amazon.com/lambda/pricing/).

When you configure a Lambda Event Function with provisioned concurrency, Lambda pre-initializes that execution environment so that it's available ahead of invocation requests. Lambda logs the [Init Duration field](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-ib) of the Event Function in a [platform-initReport](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initReport) log event in JSON logging format every time the environment is initialized. To see this log event, configure your [JSON log level](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html) to at least `INFO`. You can also use the [Telemetry API](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api-reference.html) to consume platform events where the Init Duration field is reported.

### Using Application Auto Scaling to automate provisioned concurrency management

You can use Application Auto Scaling to manage provisioned concurrency on a schedule or based on utilization. If your Event Function receives predictable traffic patterns, use scheduled scaling. If you want your Event Function to maintain a specific utilization percentage, use a target tracking scaling policy.

> [!NOTE]
> If you use Application Auto Scaling to manage your Event Function's provisioned concurrency, ensure that you [configure an initial provisioned concurrency value](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#configuring-provisioned-concurrency) first. If your Event Function doesn't have an initial provisioned concurrency value, Application Auto Scaling might not handle Event Function scaling properly.

#### Scheduled scaling

With Application Auto Scaling, you can set your own scaling schedule according to predictable load changes. For more information and examples, see [Scheduled scaling for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html) in the Application Auto Scaling User Guide, and [Scheduling AWS Lambda Provisioned Concurrency for recurring peak usage](https://aws.amazon.com/blogs/compute/scheduling-aws-lambda-provisioned-concurrency-for-recurring-peak-usage/) on the AWS Compute Blog.

#### Target tracking

With target tracking, Application Auto Scaling creates and manages a set of CloudWatch alarms based on how you define your scaling policy. When these alarms activate, Application Auto Scaling automatically adjusts the amount of environments allocated using provisioned concurrency. Use target tracking for applications that don't have predictable traffic patterns.

To scale provisioned concurrency using target tracking, use the `RegisterScalableTarget` and `PutScalingPolicy` Application Auto Scaling API operations. For example, if you're using the AWS Command Line Interface (CLI), follow these steps:

1. Register an Event Function's alias as a scaling target. The following example registers the BLUE alias of an Event Function named `my-function`:

   ```
   aws application-autoscaling register-scalable-target --service-namespace lambda \
       --resource-id function:my-function:BLUE --min-capacity 1 --max-capacity 100 \
       --scalable-dimension lambda:function:ProvisionedConcurrency
   ```

1. Apply a scaling policy to the target. The following example configures Application Auto Scaling to adjust the provisioned concurrency configuration for an alias to keep utilization near 70 percent, but you can apply any value between 10% and 90%.

   ```
   aws application-autoscaling put-scaling-policy \
       --service-namespace lambda \
       --scalable-dimension lambda:function:ProvisionedConcurrency \
       --resource-id function:my-function:BLUE \
       --policy-name my-policy \
       --policy-type TargetTrackingScaling \
       --target-tracking-scaling-policy-configuration '{ "TargetValue": 0.7, "PredefinedMetricSpecification": { "PredefinedMetricType": "LambdaProvisionedConcurrencyUtilization" }}'
   ```

You should see output that looks like this:

```
{
    "PolicyARN": "arn:aws:autoscaling:us-east-2:123456789012:scalingPolicy:12266dbb-1524-xmpl-a64e-9a0a34b996fa:resource/lambda/function:my-function:BLUE:policyName/my-policy",
    "Alarms": [
        {
            "AlarmName": "TargetTracking-function:my-function:BLUE-AlarmHigh-aed0e274-xmpl-40fe-8cba-2e78f000c0a7",
            "AlarmARN": "arn:aws:cloudwatch:us-east-2:123456789012:alarm:TargetTracking-function:my-function:BLUE-AlarmHigh-aed0e274-xmpl-40fe-8cba-2e78f000c0a7"
        },
        {
            "AlarmName": "TargetTracking-function:my-function:BLUE-AlarmLow-7e1a928e-xmpl-4d2b-8c01-782321bc6f66",
            "AlarmARN": "arn:aws:cloudwatch:us-east-2:123456789012:alarm:TargetTracking-function:my-function:BLUE-AlarmLow-7e1a928e-xmpl-4d2b-8c01-782321bc6f66"
        }
    ]
}
```

Application Auto Scaling creates two alarms in CloudWatch. The first alarm triggers when the utilization of provisioned concurrency consistently exceeds 70%. When this happens, Application Auto Scaling allocates more provisioned concurrency to reduce utilization. The second alarm triggers when utilization is consistently less than 63% (90 percent of the 70% target). When this happens, Application Auto Scaling reduces the alias's provisioned concurrency.

> [!NOTE]
> Lambda emits the `ProvisionedConcurrencyUtilization` metric only when your Event Function is active and receiving requests. During periods of inactivity, no metrics are emitted, and your auto-scaling alarms enter the `INSUFFICIENT_DATA` state. As a result, Application Auto Scaling won't be able to adjust your Event Function's provisioned concurrency. This might lead to unexpected billing.

In the following example, an Event Function scales between a minimum and maximum amount of provisioned concurrency based on utilization.

![Autoscaling provisioned concurrency with Application Auto Scaling target tracking.](https://docs.aws.amazon.com/lambda/latest/dg/images/features-scaling-provisioned-auto.png)

**Legend**
- ![Orange line = Event Function instances.](https://docs.aws.amazon.com/lambda/latest/dg/images/features-scaling-provisioned.instances.png) Event Function instances
- ![Gray line = open requests.](https://docs.aws.amazon.com/lambda/latest/dg/images/features-scaling-provisioned.open.png) Open requests
- ![Diagonal orange stripes = provisioned concurrency.](https://docs.aws.amazon.com/lambda/latest/dg/images/features-scaling-provisioned.provisioned.png) Provisioned concurrency
- ![Vertical orange stripes = standard concurrency.](https://docs.aws.amazon.com/lambda/latest/dg/images/features-scaling-provisioned.standard.png) Standard concurrency

When the number of open requests increase, Application Auto Scaling increases provisioned concurrency in large steps until it reaches the configured maximum. After this, the Event Function can continue to scale on standard, unreserved concurrency if you haven't reached your account concurrency limit. When utilization drops and stays low, Application Auto Scaling decreases provisioned concurrency in smaller periodic steps.

Both of the Application Auto Scaling alarms use the average statistic by default. Functions that experience quick bursts of traffic might not trigger these alarms. For example, suppose your Lambda Event Function executes quickly (i.e. 20-100 ms) and your traffic comes in quick bursts. In this case, the number of requests exceeds the allocated provisioned concurrency during the burst.

However, Application Auto Scaling requires the burst load to sustain for at least 3 minutes to provision additional environments. Additionally, both CloudWatch alarms require 3 data points that hit the target average to activate the auto scaling policy. If your Event Function experiences quick bursts of traffic, using the **Maximum** statistic instead of the **Average** statistic can be more effective at scaling provisioned concurrency to minimize cold starts.

For more information on target tracking scaling policies, see [Target tracking scaling policies for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "`Invocation` metric"; the Lambda metrics reference (https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html, retrieved 2026-12-06) names the metric `Invocations`. `Invocations` counts invocations per period, so dividing its Sum by the number of seconds in the period gives the average requests per second.
- Mechanical change (MD051): the in-page fragment links (`#configuring-provisioned-concurrency`, `#estimating-provisioned-concurrency`, `#managing-provisioned-concurency`, `#optimizing-latency`, `#pc-environment-variables`, `#pc-logging-behavior`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#<fragment>); the wording is unchanged.
<!-- markdownlint-disable MD037 MD039 -->
- Corrected from the official docs: the source says "** If this Event Function is critical to your application and you need a low-latency response on every invocation**"; the space just inside the emphasis marker was removed (MD037).
<!-- markdownlint-enable MD037 MD039 -->
- Corrected from the official docs: the source writes the response fields as "Requested ProvisionedConcurrentExecutions" and "Allocated ProvisionedConcurrentExecutions" (with a space); the GetProvisionedConcurrencyConfig API reference (https://docs.aws.amazon.com/lambda/latest/api/API_GetProvisionedConcurrencyConfig.html, retrieved 2026-12-06) names them `RequestedProvisionedConcurrentExecutions` and `AllocatedProvisionedConcurrentExecutions`.

- Corrected from the official docs: the source says an Event Function using provisioned concurrency "does not exhibit cold start behavior" and that `AWS_LAMBDA_INITIALIZATION_TYPE` "has two possible values"; the first was qualified with the exceptions stated by the same page (excess traffic served on demand) and by the Lambda environment-reset behavior, and the second was extended with the full value list from https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html (retrieved 2026-12-06).

## Related

- [event-function-scaling](./README.md)
- [configuration-concurrency](./configuration-concurrency.md)
- [monitoring-concurrency](./monitoring-concurrency.md)
