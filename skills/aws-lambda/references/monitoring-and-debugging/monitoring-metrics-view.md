---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-view.html
---

# Viewing metrics for Lambda Event Functions

## Signature / Usage

Use the CloudWatch console to view metrics for your Lambda Event Functions. In the console, you can filter and sort function metrics by function name, alias, version, or event source mapping UUID.

**To view metrics on the CloudWatch console**

1. Open the [Metrics page](https://console.aws.amazon.com/cloudwatch/home?region=us-east-1#metricsV2:graph=~();namespace=~'AWS*2fLambda) (`AWS/Lambda` namespace) of the CloudWatch console.

1. On the **Browse** tab, under **Metrics**, choose any of the following dimensions:
   - **By Function Name** (`FunctionName`) – View aggregate metrics for all versions and aliases of an Event Function.
   - **By Resource** (`Resource`) – View metrics for a version or alias of an Event Function.
   - **By Executed Version** (`ExecutedVersion`) – View metrics for a combination of alias and version. Use the `ExecutedVersion` dimension to compare error rates for two versions of an Event Function that are both targets of a [weighted alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html).
   - **By Event Source Mapping UUID** (`EventSourceMappingUUID`) – View metrics for an event source mapping.
   - **Across All Functions** (none) – View aggregate metrics for all Event Functions in the current AWS Region.

1. Choose a metric. The metric should automatically appear in the visual graph, as well as under the **Graphed metrics** tab.

By default, graphs use the `Sum` statistic for all metrics. To choose a different statistic and customize the graph, use the options on the **Graphed metrics** tab.

> [!NOTE]
> The timestamp on a metric reflects when the Event Function was invoked. Depending on the duration of the invocation, this can be several minutes before the metric is emitted. For example, if your Event Function has a 10-minute timeout, then look more than 10 minutes in the past for accurate metrics.

For more information about CloudWatch, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html

```
aws lambda update-event-source-mapping \
    --uuid a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --metrics-config Metrics=EventCount
```

### Using CloudWatch metrics with Lambda

When your AWS Lambda Event Function finishes processing an event, Lambda automatically sends metrics about the invocation to Amazon CloudWatch. You don't need to grant any additional permissions to your execution role to receive Event Function metrics, and there's no additional charge for these metrics.

There are many types of metrics associated with Lambda Event Functions. These include invocation metrics, performance metrics, concurrency metrics, asynchronous invocation metrics, and event source mapping metrics. For more information, see [Types of metrics for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html).

In the CloudWatch console, you can [view these metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-view.html) and build graphs and dashboards with them. You can also set alarms to respond to changes in utilization, performance, or error rates. Lambda sends metric data to CloudWatch in 1-minute intervals.

For more immediate insight into your Lambda Event Function, you can create [high-resolution custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html). Charges apply for custom metrics and CloudWatch alarms. For more information, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-view.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Using CloudWatch metrics with Lambda" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that enables event source mapping metrics is shown here, because the page lists the event source mapping UUID dimension (`EventSourceMappingUUID`) of the Lambda metrics.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-metrics-types](./monitoring-metrics-types.md)
- [monitoring-cloudwatchlogs-view](./monitoring-cloudwatchlogs-view.md)
- [monitoring-logs](./monitoring-logs.md)
