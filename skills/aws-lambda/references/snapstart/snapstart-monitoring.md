---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-monitoring.html
---

# Monitoring for Lambda SnapStart

## Signature / Usage

You can monitor your Lambda SnapStart functions using Amazon CloudWatch, AWS X-Ray, and the [Accessing real-time telemetry data for extensions using the Telemetry API](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html).

> [!NOTE]
> The `AWS_LAMBDA_LOG_GROUP_NAME` and `AWS_LAMBDA_LOG_STREAM_NAME` [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-runtime) are not available in Lambda SnapStart functions.

### Understanding logging and billing behavior with SnapStart

There are a few differences with the [CloudWatch log stream](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.html) format for SnapStart functions:
- **Initialization logs** – When a new execution environment is created, the `REPORT` doesn't include the `Init Duration` field. That's because Lambda initializes SnapStart functions when you create a version instead of during function invocation. For SnapStart functions, the `Init Duration` field is in the `INIT_REPORT` record. This record shows duration details for the [Init phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-ib), including the duration of any `beforeCheckpoint` [runtime hooks](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html).
- **Invocation logs** – When a new execution environment is created, the `REPORT` includes the `Restore Duration` and `Billed Restore Duration` fields:
  - `Restore Duration`: The time it takes for Lambda to restore a snapshot, load the runtime, and run any after-restore [runtime hooks](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html). The process of restoring snapshots can include time spent on activities outside the MicroVM. This time is reported in `Restore Duration`.
  - `Billed Restore Duration`: The time it takes for Lambda to load the runtime and run any after-restore [runtime hooks](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html).

> [!NOTE]
> As with all Lambda Event Functions, duration charges apply to code that runs in the function handler. For SnapStart functions, duration charges also apply to initialization code that's declared outside of the handler, the time it takes for the runtime to load, and any code that runs in a [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html).

The cold start duration is the sum of `Restore Duration` \+ `Duration`.

The following example is a Lambda Insights query that returns the latency percentiles for SnapStart functions. For more information about Lambda Insights queries, see [Example workflow using queries to troubleshoot an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-insights.html#monitoring-insights-queries).

Adapted (not in the official docs): `group by` replaced with `by` and `sort by` with `sort`, per Logs Insights query syntax.

```
filter @type = "REPORT"
  | parse @log /\d+:\/aws\/lambda\/(?<function>.*)/
  | parse @message /Restore Duration: (?<restoreDuration>.*?) ms/
  | stats
count(*) as invocations,
pct(@duration+coalesce(@initDuration,0)+coalesce(restoreDuration,0), 50) as p50,
pct(@duration+coalesce(@initDuration,0)+coalesce(restoreDuration,0), 90) as p90,
pct(@duration+coalesce(@initDuration,0)+coalesce(restoreDuration,0), 99) as p99,
pct(@duration+coalesce(@initDuration,0)+coalesce(restoreDuration,0), 99.9) as p99.9
by function, (ispresent(@initDuration) or ispresent(restoreDuration)) as coldstart
  | sort coldstart desc
```

### X-Ray active tracing for SnapStart

You can use [X-Ray](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html) to trace requests to Lambda SnapStart functions. There are a few differences with the X-Ray subsegments for SnapStart functions:
- There is no `Initialization` subsegment for SnapStart functions.
- The `Restore` subsegment shows the time it takes for Lambda to restore a snapshot, load the runtime, and run any after-restore [runtime hooks](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html). The process of restoring snapshots can include time spent on activities outside the MicroVM. This time is reported in the `Restore` subsegment. You aren't charged for the time spent outside the microVM to restore a snapshot.

### Telemetry API events for SnapStart

Lambda sends the following SnapStart events to the [Telemetry API](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html):
- [`platform.restoreStart`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreStart) – Shows the time when the [`Restore` phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-restore) started.
- [`platform.restoreRuntimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreRuntimeDone) – Shows whether the `Restore` phase was successful. Lambda sends this message when the runtime sends a `restore/next` runtime API request. There are three possible statuses: success, failure, and timeout.
- [`platform.restoreReport`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreReport) – Shows how long the `Restore` phase lasted and how many milliseconds you were billed for during this phase.

### Amazon API Gateway and function URL metrics

If you create a web API [using API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html), then you can use the [IntegrationLatency](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-metrics-and-dimensions.html) metric to measure end-to-end latency (the time between when API Gateway relays a request to the backend and when it receives a response from the backend).

If you're using a [Lambda function URL](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html), then you can use the [UrlRequestLatency](https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html) metric to measure end-to-end latency (the time between when the function URL receives a request and when the function URL returns a response).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-monitoring.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "[ runtime hooks]"; the space just inside the link text was removed (MD039).
- Corrected from the official docs: the source query uses `group by ...` and `sort by coldstart desc`, which are not CloudWatch Logs Insights QL syntax; changed to `stats ... by function, ... as coldstart` and `sort coldstart desc` (see https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax-Stats.html).

## Related

- [README](./README.md)
- [Troubleshooting SnapStart errors for Lambda Event Functions](./snapstart-troubleshooting.md)
- [Maximize Lambda SnapStart performance](./snapstart-best-practices.md)
