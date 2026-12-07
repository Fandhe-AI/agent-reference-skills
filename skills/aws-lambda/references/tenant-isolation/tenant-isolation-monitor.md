---
source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-monitor.html
---

# Monitoring Lambda Event Functions with tenant isolation

## Signature / Usage

You can monitor your tenant-isolated Lambda functions using Amazon CloudWatch, AWS X-Ray, and by accessing real-time telemetry data for extensions [using the Telemetry API](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html).

### Understanding logging for tenant isolated mode

For functions using tenant isolation, Lambda automatically includes the tenant identifier in [function logs](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-logs.html) when you have [JSON logging enabled](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html), making it easier to monitor and debug tenant-specific issues. Lambda creates a separate [CloudWatch log stream](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) for each execution environment. You can use CloudWatch Logs Insights to find log streams that belong to a particular tenant by filtering by tenant identifier:

You can also use this parameter to retrieve tenant-specific logs across all log streams:

```
fields @message
| filter tenantId=='BlueTenant' or record.tenantId=='BlueTenant'
| limit 1000
```

The `tenantId` property is included for platforms events (like `platform.start` and `platform.report`) and custom logs you print in your function code, as shown below:

```json
{
    "time": "2025-10-13T19:48:06.990Z",
    "type": "platform.start",
    "record": {
        "requestId": "a0f40320-b43c-44b3-91bf-d5b5240a1bed",
        "functionArn": "arn:aws:lambda:us-east-1:xxxxxx:function:multitenant-function-1",
        "version": "$LATEST",
        {{"tenantId": "BlueTenant"}}"
    }
}
{
    "timestamp": "2025-10-13T19:48:06.992Z",
    "level": "INFO",
    "requestId": "a0f40320-b43c-44b3-91bf-d5b5240a1bed",
    {{"tenantId": "BlueTenant"}}",
    "message": "custom log line1"
}
{
    "timestamp": "2025-10-13T19:48:07.022Z",
    "level": "WARN",
    "requestId": "a0f40320-b43c-44b3-91bf-d5b5240a1bed",
    {{"tenantId": "BlueTenant"}}",
    "message": "custom log line2"
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-monitor.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-monitor.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the first CloudWatch Logs Insights query (the one after "by filtering by tenant identifier:"). It runs `sort @timestamp desc` after `stats count() as logCount by @logStream`, whose output has only `logCount` and `@logStream`, and it could not be fixed without writing a query that is not in the source.
- Caution: the JSON log example is kept as in the source. Its `tenantId` lines are written as `{{"tenantId": "BlueTenant"}}"` (emphasis markers and a trailing quote), so the block is not valid JSON; in the logs the property is `"tenantId": "BlueTenant"`, as the page's filters `tenantId=='BlueTenant'` and `record.tenantId=='BlueTenant'` show.

## Related

- [README](./README.md)
- [Accessing tenant identifier in Lambda Event Function code](./tenant-isolation-context.md)
- [Troubleshooting tenant isolation for Lambda Event Functions](./tenant-isolation-troubleshooting.md)
