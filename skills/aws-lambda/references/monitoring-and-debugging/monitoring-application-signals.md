---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.html
---

# Monitor application performance with Amazon CloudWatch Application Signals

## Signature / Usage

Amazon CloudWatch Application Signals is an application performance monitoring (APM) solution that enables developers and operators to monitor the health and performance of their serverless applications built using Lambda. You can enable Application Signals in one-click from the Lambda console, and you don't need to add any instrumentation code or external dependencies to your Lambda Event Function. After you enable Application Signals, you can view all collected metrics and traces in the CloudWatch console. This page describes how to enable and view Application Signals telemetry data for your applications.

### How Application Signals integrates with Lambda

Application Signals automatically instruments your Lambda Event Functions using enhanced [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/) libraries, provided through a [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html). Application Signals reads data collected by the layer and generates dashboards with key performance metrics for your applications.

You can attach this layer in one-click by [enabling Application Signals](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.html#monitoring-application-signals-console) in the Lambda console. When you enable Application Signals from the console, Lambda does the following on your behalf:
- Updates your Event Function's execution role to include the `CloudWatchLambdaApplicationSignalsExecutionRolePolicy`. [This policy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/CloudWatchLambdaApplicationSignalsExecutionRolePolicy.html) provides write access to AWS X-Ray and CloudWatch log groups used for Application Signals.
- Adds a layer to your Event Function which automatically instruments the Event Function to capture telemetry data such as requests, availability, latency, errors, and faults. To ensure that Application Signals works properly, remove any existing X-Ray SDK instrumentation code from your Event Function. Custom X-Ray SDK instrumentation code can interfere with the layer-provided instrumentation.
- Adds the `AWS_LAMBDA_EXEC_WRAPPER` environment variable to your Event Function, and sets its value to `/opt/otel-instrument`. This environment variable modifies your Event Function's startup behavior to use the Application Signals layer, and is required for proper instrumentation. If this environment variable already exists, ensure that it's set to the required value.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html

```
aws lambda get-function-configuration \
  --function-name {{my-function}}
```

### Pricing

Using Application Signals for your Lambda Event Functions incurs costs. For pricing information, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/).

### Supported runtimes

The Application Signals integration with Lambda works with the following runtimes:
- .NET 8
- Java 11
- Java 17
- Java 21
- Python 3.10
- Python 3.11
- Python 3.12
- Python 3.13
- Node.js 18.x
- Node.js 20.x
- Node.js 22.x

### Enabling Application Signals in the Lambda console

You can enable Application Signals on any existing Lambda Event Function using a [supported runtime](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.html#monitoring-application-signals-runtimes). The following steps describe how to enable Application Signals in one-click in the Lambda console.

**To enable Application Signals in the Lambda console**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose your Event Function.

1. Choose the **Configuration** tab.

1. On the left menu, choose **Monitoring and operations tools**.

1. On the **Additional monitoring tools** pane, choose **Edit**.

1. Under **CloudWatch Application Signals and AWS X-Ray**, and under **Application Signals**, choose **Enable**.

1. Choose **Save**.

If this is your first time enabling Application Signals for your Event Function, you must also do a one-time service discovery setup for Application Signals in the CloudWatch console. After you complete this one-time service discovery setup, Application Signals automatically discovers any additional Lambda Event Functions that you enable Application Signals for, across all Regions.

> [!NOTE]
> After you invoke your updated Event Function, it can take up to 10 minutes for service data to start appearing in the Application Signals dashboard in the CloudWatch console.

### Using the Application Signals dashboard

After you enable Application Signals for your Event Function, you can visualize your application metrics in the CloudWatch console. You can quickly view the associated Application Signals dashboard from the Lambda console with the following steps:

**To view the Application Signals dashboard for your Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose your Event Function.

1. Choose the **Monitor** tab.

1. Choose the **View Application Signals** button. This takes you directly to the Application Signals overview for your service in the CloudWatch console.

For example, the following screenshot shows metrics for latency, number of requests, availability, fault rate, and error rate for an Event Function across a 10 minute time window.

To make the most out of your integration with Application Signals, you can create service-level objectives (SLOs) for your aplication. For example, you can create latency SLOs to ensure your application responds quickly to user requests, and availability SLOs to track uptime. SLOs can help you detect performance degradation or outages before they impact your users. For more information, see [Service level objectives (SLOs)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html) in the Amazon CloudWatch User Guide.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): the in-page fragment links (`#monitoring-application-signals-console`, `#monitoring-application-signals-runtimes`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.html#<fragment>); the wording is unchanged.
- Omitted: 1 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Omitted: the **Topics** list (links to the sections of this page).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that reads the current configuration of an Event Function is shown here. Run it before changing environment variables, because the `update-function-configuration` command replaces the entire `Variables` structure (configuration-envvars page); to keep `AWS_LAMBDA_EXEC_WRAPPER` and the other existing variables, include all existing values in the request.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [monitoring-and-debugging](./README.md)
- [services-xray](./services-xray.md)
- [monitoring-insights](./monitoring-insights.md)
- [lambda-monitoring](./lambda-monitoring.md)
