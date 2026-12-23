---
source: https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html
---

# Monitoring Lambda function URLs

## Signature / Usage

You can use AWS CloudTrail and Amazon CloudWatch to monitor your function URLs.

**Topics**
- [Monitoring function URLs with CloudTrail](https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html#urls-cloudtrail)
- [CloudWatch metrics for function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html#urls-cloudwatch)

### Monitoring function URLs with CloudTrail

For function URLs, Lambda automatically supports logging the following API operations as events in CloudTrail log files:
- [CreateFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunctionUrlConfig.html)
- [UpdateFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionUrlConfig.html)
- [DeleteFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteFunctionUrlConfig.html)
- [GetFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionUrlConfig.html)
- [ListFunctionUrlConfigs](https://docs.aws.amazon.com/lambda/latest/api/API_ListFunctionUrlConfigs.html)

Each log entry contains information about the caller identity, when the request was made, and other details. You can see all events within the last 90 days by viewing your CloudTrail **Event history**. To retain records past 90 days, you can create a trail.

By default, CloudTrail doesn't log `InvokeFunctionUrl` requests, which are considered data events. However, you can turn on data event logging in CloudTrail. For more information, see [Logging data events for trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) in the *AWS CloudTrail User Guide*.

### CloudWatch metrics for function URLs

Lambda sends aggregated metrics about function URL requests to CloudWatch. With these metrics, you can monitor your function URLs, build dashboards, and configure alarms in the CloudWatch console.

Function URLs support the following invocation metrics. We recommend viewing these metrics with the `Sum` statistic.
- `UrlRequestCount` – The number of requests made to this function URL.
- `Url4xxCount` – The number of requests that returned a 4XX HTTP status code. 4XX series codes indicate client-side errors, such as bad requests.
- `Url5xxCount` – The number of requests that returned a 5XX HTTP status code. 5XX series codes indicate server-side errors, such as function errors and timeouts.

Function URLs also support the following performance metric. We recommend viewing this metric with the `Average` or `Maximum` statistics.
- `UrlRequestLatency` – The time between when the function URL receives a request and when the function URL returns a response.

Each of these invocation and performance metrics supports the following dimensions:
- `FunctionName` – View aggregate metrics for function URLs assigned to a function's `$LATEST` unpublished version, or to any of the function's aliases. For example, `hello-world-function`.
- `Resource` – View metrics for a specific function URL. This is defined by a function name, along with either the function's `$LATEST` unpublished version or one of the function's aliases. For example, `hello-world-function:$LATEST`.
- `ExecutedVersion` – View metrics for a specific function URL based on the executed version. You can use this dimension primarily to track the function URL assigned to the `$LATEST` unpublished version.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html

```
https://<url-id>.lambda-url.<region>.on.aws
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Mechanical change (MD051): the in-page fragment links (`#urls-cloudtrail`, `#urls-cloudwatch`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html#<fragment>); the wording is unchanged.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html (retrieved 2026-12-02): the source page has no code; the monitored CloudTrail events and CloudWatch metrics belong to function URLs, and the borrowed snippet is the function URL endpoint format.

## Related

- [invoking-event-functions](./README.md)
- [urls-invocation](./urls-invocation.md)
- [furls-http-invoke-decision](./furls-http-invoke-decision.md)
