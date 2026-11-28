---
source: https://docs.cloud.google.com/livestream/docs/how-to/monitoring
---

# Monitor Live Stream API with Cloud Monitoring

View the metrics that Live Stream API reports to Cloud Monitoring in Metrics Explorer, and convert the input stream bitrate metric to another unit with PromQL. The list of Live Stream API metrics is in Google Cloud metrics (https://docs.cloud.google.com/monitoring/api/metrics_gcp).

## Signature / Usage

### View metrics in Metrics Explorer

1. In the Google Cloud console go to **Metrics explorer** (https://console.cloud.google.com/monitoring/metrics-explorer).
2. Select your Google Cloud project (for App Hub configurations, the App Hub host project or the app-enabled folder's management project).
3. In **Metric**, expand **Select a metric**, enter `Live Stream API Channel` in the filter bar, select **Live Stream API Channel** under **Active resources**, pick a metric with **Active metric categories** / **Active metrics**, and click **Apply**.
4. Add filters with the **Filter** element; for example, enter `channel_id = my-channel` in the **Filters** field to plot a specific channel.

### Convert the input stream bitrate unit

`channel/received_bytes_count` monitors the input stream bitrate; its unit is bytes per second by default, consistent with other Google Cloud metrics. In the **Configuration** tab set **Resource Type** to **Live Stream API Channel** and **Metric** to **Received bytes count**, select the **PromQL** tab, and add the calculation to the end of the query. This example converts to megabits per second; click **RUN QUERY** to replot.

```text
rate({
    "__name__"="livestream.googleapis.com/channel/received_bytes_count",
    "monitored_resource"="livestream.googleapis.com/Channel",
}[${__interval}]) * 8 / 1000000
```

## Notes

- The source adds `* 8 / 1000000` to the end of the query as the example of converting the value to megabits per second.
- For PromQL, see Use the code editor for PromQL: https://docs.cloud.google.com/monitoring/promql/promql-in-monitoring. For chart configuration, see https://docs.cloud.google.com/monitoring/charts/metrics-selector.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/monitoring (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [audit-logging.md](./audit-logging.md)
