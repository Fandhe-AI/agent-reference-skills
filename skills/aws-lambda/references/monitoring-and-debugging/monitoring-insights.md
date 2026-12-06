---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-insights.html
---

# Monitor Event Function performance with Amazon CloudWatch Lambda Insights

## Signature / Usage

Amazon CloudWatch Lambda Insights collects and aggregates Lambda Event Function runtime performance metrics and logs for your serverless applications. This page describes how to enable and use Lambda Insights to diagnose issues with your Lambda Event Functions.

### How Lambda Insights monitors serverless applications

CloudWatch Lambda Insights is a monitoring and troubleshooting solution for serverless applications running on AWS Lambda. The solution collects, aggregates, and summarizes system-level metrics including CPU time, memory, disk and network usage. It also collects, aggregates, and summarizes diagnostic information such as cold starts and Lambda worker shutdowns to help you isolate issues with your Lambda Event Functions and resolve them quickly.

Lambda Insights uses a new CloudWatch Lambda Insights [extension](https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html), which is provided as a [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html). When you enable this extension on a Lambda Event Function for a supported runtime, it collects system-level metrics and emits a single performance log event for every invocation of that Lambda Event Function. CloudWatch uses embedded metric formatting to extract metrics from the log events. For more information, see [Using AWS Lambda extensions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html).

The Lambda Insights layer extends the `CreateLogStream` and `PutLogEvents` for the `/aws/lambda-insights/` log group.

### Pricing

When you enable Lambda Insights for your Lambda Event Function, Lambda Insights reports 8 metrics per Event Function and every Event Function invocation sends about 1KB of log data to CloudWatch. You only pay for the metrics and logs reported for your Event Function by Lambda Insights. There are no minimum fees or mandatory service usage policies. You do not pay for Lambda Insights if the Event Function is not invoked. For a pricing example, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/). 

### Supported runtimes

You can use Lambda Insights with any of the runtimes that support [Lambda extensions](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.html).

### Enabling Lambda Insights in the Lambda console

You can enable Lambda Insights enhanced monitoring on new and existing Lambda Event Functions. When you enable Lambda Insights on an Event Function in the Lambda console for a supported runtime, Lambda adds the Lambda Insights [extension](https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html) as a layer to your Event Function, and verifies or attempts to attach the [CloudWatchLambdaInsightsExecutionRolePolicy](https://console.aws.amazon.com/iam/home#/policies/arn:aws:iam::aws:policy/CloudWatchLambdaInsightsExecutionRolePolicy$jsonEditor) policy to your Event Function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

**To enable Lambda Insights in the Lambda console**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose your Event Function.

1. Choose the **Configuration** tab.

1. On the left menu, choose **Monitoring and operations tools**.

1. On the **Additional monitoring tools** pane, choose **Edit**.

1. Under **CloudWatch Lambda Insights**, turn on **Enhanced monitoring**.

1. Choose **Save**.

### Enabling Lambda Insights programmatically

You can also enable Lambda Insights using the AWS Command Line Interface (AWS CLI), AWS Serverless Application Model (SAM) CLI, CloudFormation, or the AWS Cloud Development Kit (AWS CDK). When you enable Lambda Insights programmatically on an Event Function for a supported runtime, you attach the [CloudWatchLambdaInsightsExecutionRolePolicy](https://console.aws.amazon.com/iam/home#/policies/arn:aws:iam::aws:policy/CloudWatchLambdaInsightsExecutionRolePolicy$jsonEditor) policy to your Event Function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) yourself: with the AWS CLI, attach the managed IAM policy to the execution role; with AWS SAM, CloudFormation, or the AWS CDK, add the policy in the template or code.

For more information, see [Getting started with Lambda Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights-Getting-Started.html) in the *Amazon CloudWatch User Guide*.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-layers.html

```
aws lambda update-function-configuration --function-name {{my-function}} --cli-binary-format raw-in-base64-out --layers "{{arn:aws:lambda:us-east-1:123456789012:layer:my-layer:{{1}}}}"
```

### Using the Lambda Insights dashboard

The Lambda Insights dashboard has two views in the CloudWatch console: the multi-function overview and the single-function view. The multi-function overview aggregates the runtime metrics for the Lambda Event Functions in the current AWS account and Region. The single-function view shows the available runtime metrics for a single Lambda Event Function.

You can use the Lambda Insights dashboard multi-function overview in the CloudWatch console to identify over- and under-utilized Lambda Event Functions. You can use the Lambda Insights dashboard single-function view in the CloudWatch console to troubleshoot individual requests.

**To view the runtime metrics for all Event Functions**

1. Open the [Multi-function](https://console.aws.amazon.com/cloudwatch/home#lambda-insights:performance) page in the CloudWatch console.

1. Choose from the predefined time ranges, or choose a custom time range.

1. (Optional) Choose **Add to dashboard** to add the widgets to your CloudWatch dashboard.  

**To view the runtime metrics of a single Event Function**

1. Open the [Single-function](https://console.aws.amazon.com/cloudwatch/home#lambda-insights:functions) page in the CloudWatch console.

1. Choose from the predefined time ranges, or choose a custom time range.

1. (Optional) Choose **Add to dashboard** to add the widgets to your CloudWatch dashboard.  

For more information, see [Creating and working with widgets on CloudWatch dashboards](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/create-and-work-with-widgets.html).

### Example workflow to detect Event Function anomalies

You can use the multi-function overview on the Lambda Insights dashboard to identify and detect compute memory anomalies with your Event Function. For example, if the multi-function overview indicates that an Event Function is using a large amount of memory, you can view detailed memory utilization metrics in the **Memory Usage** pane. You can then go to the Metrics dashboard to enable anomaly detection or create an alarm.

**To enable anomaly detection for an Event Function**

1. Open the [Multi-function](https://console.aws.amazon.com/cloudwatch/home#lambda-insights:performance) page in the CloudWatch console.

1. Under **Function summary**, choose your Event Function's name.

   The single-function view opens with the Event Function runtime metrics.  

1. On the **Memory Usage** pane, choose the three vertical dots, and then choose **View in metrics** to open the **Metrics** dashboard.  

1. On the **Graphed metrics** tab, in the **Actions** column, choose the first icon to enable anomaly detection for the Event Function.  

For more information, see [Using CloudWatch Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html).

### Example workflow using queries to troubleshoot an Event Function

You can use the single-function view on the Lambda Insights dashboard to identify the root cause of a spike in Event Function duration. For example, if the multi-function overview indicates a large increase in Event Function duration, you can pause on or choose each Event Function in the **Duration** pane to determine which Event Function is causing the increase. You can then go to the single-function view and review the **Application logs** to determine the root cause.

**To run queries on an Event Function**

1. Open the [Multi-function](https://console.aws.amazon.com/cloudwatch/home#lambda-insights:performance) page in the CloudWatch console.

1. In the **Duration** pane, choose your function to filter the duration metrics.  

1. Open the [Single-function](https://console.aws.amazon.com/cloudwatch/home#lambda-insights:functions) page.

1. Choose the **Filter metrics by function name** dropdown list, and then choose your function.

1. To view the **Most recent 1000 application logs**, choose the **Application logs** tab.

1. Review the **Timestamp** and **Message** to identify the invocation request that you want to troubleshoot.  

1. To show the **Most recent 1000 invocations**, choose the **Invocations** tab.

1. Select the **Timestamp** or **Message** for the invocation request that you want to troubleshoot.  

1. Choose the **View logs** dropdown list, and then choose **View performance logs**.

   An autogenerated query for your Event Function opens in the **Logs Insights** dashboard.

1. Choose **Run query** to generate a **Logs** message for the invocation request.  

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-insights.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-insights.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: 9 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Omitted: the **Topics** list (links to the sections of this page) and the section "What's next?" (links only).
- Corrected from the official docs: the source says "When you enable Lambda Insights programmatically on an Event Function for a supported runtime, CloudWatch attaches the [CloudWatchLambdaInsightsExecutionRolePolicy](https://console.aws.amazon.com/iam/home#/policies/arn:aws:iam::aws:policy/CloudWatchLambdaInsightsExecutionRolePolicy$jsonEditor) policy to your Event Function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html)."; the Amazon CloudWatch User Guide, which owns Lambda Insights, shows that the policy is attached by you: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights-Getting-Started-cli.html (retrieved 2026-12-06) gives as Step 1 "Attach the **CloudWatchLambdaInsightsExecutionRolePolicy** managed IAM policy to the function's execution role by entering the following command." before the step that installs the Lambda extension layer, and the AWS SAM (https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights-Getting-Started-SAM-CLI.html: "For each function, add the **CloudWatchLambdaInsightsExecutionRolePolicy** IAM policy."), CloudFormation (https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights-Getting-Started-cloudformation.html: "Add the **CloudWatchLambdaInsightsExecutionRolePolicy** IAM policy to your function execution role.") and AWS CDK (https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights-Getting-Started-clouddevelopmentkit.html: `addManagedPolicy`) pages (retrieved 2026-12-06) add the policy in the template or code. The AWS CLI command shown above only adds a layer to the Event Function and attaches no IAM policy.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-layers.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that attaches a layer to an Event Function is shown here, because the page says that Lambda Insights is provided as a Lambda layer (the extension) that is added to the Event Function.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-application-signals](./monitoring-application-signals.md)
- [lambda-monitoring](./lambda-monitoring.md)
- [monitoring-cloudwatchlogs-view](./monitoring-cloudwatchlogs-view.md)
