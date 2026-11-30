---
source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/create-custom-reports
---

# Create and manage custom reports

Custom reports drill down into specific API metrics using any metrics, dimensions and filters built into Apigee. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Reports are either real-time (synchronous) or report jobs (asynchronous).

## Signature / Usage

Open **Apigee > Analytics > Custom reports** in the Google Cloud console (tabs: **Reports** and **Report Jobs**), click **+ Create**, and choose **Custom Report** or **Custom Report Job**. Report jobs can also be run with the asynchronous custom reports API.

The same metric, aggregation and time-grouping idea is available through the stats API:

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/stats/apiproxy?select=sum(message_count)&timeRange=6/24/2022%2000:00~6/25/2022%2023:59&timeUnit=hour" \
  -H "Authorization: Bearer $TOKEN"
```

## Options / Props

### Real-time reports versus report jobs

| Item | Real-time report | Report job |
|---|---|---|
| Result | Displayed within a couple of minutes; may time out on large data | Retrieved later |
| Maximum time range | 92 days (longer ranges run as a report job) | 365 days |
| Result limits | | 32 MB on query results; results deleted after 7 days; cannot view while running or above the 2MB maximum view size |
| Chart type | Column (x-axis = dimension groups) or Line (x-axis = time) | Not set |
| Status values | n/a | running, completed, expired |

### Building blocks

| Concept | Details |
|---|---|
| Metric | Data to measure, for example transactions per second, response time, policy errors; custom DataCapture metrics also selectable |
| Aggregation function | `avg`, `min`, `max`, `sum`; not all metrics support all functions |
| Dimension | How to group metrics, for example API product, API proxy, AppGroup; the report page displays one dimension at a time |
| Filter | Limit data with operators such as `eq`, `ne`, `gt`, `lt` |

## Notes

- Apigee Subscription: included in subscription entitlements. Pay-as-you-go: enable the Apigee API Analytics add-on (Intermediate or Comprehensive environments). Free and trial accounts cannot create custom report jobs.
- For report date ranges precise to the second, use the Custom Reports API, which accepts seconds.
- Report job results can be viewed for jobs submitted in the last 7 days.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/analytics/analytics-services-overview (Analytics API); it requests one metric with an aggregation function (`sum(message_count)`), grouped by a dimension (`apiproxy`) and a time unit, the same building blocks a custom report selects.
- The source also shows the Console steps for creating, running, editing and deleting reports.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/create-custom-reports (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [analytics-services-overview.md](./analytics-services-overview.md)
- [export-data.md](./export-data.md)
