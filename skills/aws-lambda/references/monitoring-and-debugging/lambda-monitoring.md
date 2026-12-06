---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html
---

# Monitoring, debugging, and troubleshooting Lambda Event Functions

## Signature / Usage

AWS Lambda integrates with other AWS services to help you monitor and troubleshoot your Lambda Event Functions. Lambda automatically monitors Event Functions on your behalf and reports metrics through Amazon CloudWatch. To help you monitor your code when it runs, Lambda automatically tracks the number of requests, the invocation duration per request, and the number of requests that result in an error. 

You can use other AWS services to troubleshoot your Lambda Event Functions. This section describes how to use these AWS services to monitor, trace, debug, and troubleshoot your Lambda Event Functions and applications. For details about Event Function logging and errors in each runtime, see individual runtime sections. Topics include [application monitoring](https://docs.aws.amazon.com/lambda/latest/dg/applications-console-monitoring.html), [Application Signals](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-application-signals.html), and [logging Lambda API calls with CloudTrail](https://docs.aws.amazon.com/lambda/latest/dg/logging-using-cloudtrail.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html

```
aws lambda update-function-configuration \
  --function-name myFunction \
  --logging-config LogFormat=JSON
```

### Pricing

CloudWatch has a perpetual free tier. Beyond the free tier threshold, CloudWatch charges for metrics, dashboards, alarms, logs, and insights. For more information, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/#Vended_Logs).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the **Topics** list (links only).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that sets the log format of an existing Event Function is shown here, because the page introduces Lambda monitoring and logging (Event Function logs are configured with this `--logging-config` option).
- Distance: this page describes AWS Lambda only; for other serverless platforms see `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions), and for Google Cloud logging and monitoring see `gcp-observability`.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-metrics-view](./monitoring-metrics-view.md)
- [monitoring-logs](./monitoring-logs.md)
- [logging-using-cloudtrail](./logging-using-cloudtrail.md)
- [services-xray](./services-xray.md)
- [monitoring-insights](./monitoring-insights.md)
- [debugging](./debugging.md)
