---
source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/analytics-services-overview
---

# Apigee API Analytics overview and dashboards

Apigee API Analytics offers deep-dive operational monitoring for specific Apigee gateway instances, with granular proxy-level data within a single environment, including target metrics and developer analysis. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It also covers the analytics dashboards.

## Signature / Usage

### Analytics API call

Download analytics data with the Apigee API, for example the sum of requests (message count) per API proxy, grouped by hour.

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/stats/apiproxy?select=sum(message_count)&timeRange=6/24/2022%2000:00~6/25/2022%2023:59&timeUnit=hour" \
  -H "Authorization: Bearer $TOKEN"
```

The `timeRange` parameter requires a URL-encoded space (`%20`) or a `+` before `HH:MM`:

```text
?timeRange=MM/DD/YYYY%20HH:MM~MM/DD/YYYY%20HH:MM
```

### Dashboards

In the Google Cloud console go to **Apigee > Analytics > API metrics**. Tabs: API Proxy Performance, Error Code Analysis, Latency Analysis, Cache Performance, Target Performance. Common features: select environment or host name, set time range, click-and-drag zoom, export the chart data as one CSV file, hover for detail. If a query exceeds the dashboard data limit, partial results and a warning are shown (Public Cloud only); export the data instead.

### Complete analytics for developers and apps

Create API products, register app developers, register apps and API keys, and add VerifyAPIKey, OAuthV2 or VerifyJWT policies to proxies so Apigee can attribute calls.

## Options / Props

### Availability by organization type

| Organization | Access to Apigee API Analytics |
|---|---|
| Subscription | Included in subscription entitlements; enabled for each environment |
| Pay-as-you-go | Paid add-on, enabled per environment (Intermediate or Comprehensive); not available in the classic Apigee UI |
| Apigee hybrid v1.13.1 | Supported for newly created organizations with data residency enabled |
| Apigee hybrid 1.14 or later | New data pipeline is the default regardless of data residency |

### Data timing and retention

| Item | Value |
|---|---|
| Data delay interval | Up to 10 minutes after a call (dashboards: up to 10 minutes) |
| Retention | 14 months |
| Add-on disabled (Pay-as-you-go) | Data deleted after 30 days; re-enable within 30 days to regain access, none restored after |
| Dashboard history (Cloud) | Data older than six months not accessible by default; contact Google Cloud Customer Care |

### Analytics region storage

| Analytics region | Storage |
|---|---|
| Not in the US or EU | Stored and processed in the analytics region |
| US or EU | US or EU multi-region, respectively |
| One-click install | `us-west1`, cannot be changed |

## Notes

- The product includes GeoLite Data created by MaxMind. API insights in Apigee API hub give a unified, cross-gateway view; time-series plots may be time-shifted compared with API analytics.
- Custom analytics data is collected with the DataCapture policy. Collected data includes response time, request latency, request size, target errors, API product name, developer email or AppGroup Id, app name and transaction revenue.
- Retention limits have not been enforced on certain Apigee versions, but Apigee reserves the right to enforce them. Export data before the 14 months pass; see [export-data.md](./export-data.md).
- Apigee hybrid: configure the `apigee-udca` service account and keep all Synchronizer node clocks in sync and in UTC.
- Data residency (DRZ) compliant for data at rest; Data Studio integration is not supported with data residency; not FedRAMP certified at this time.
- The prose of the source describes the example call as covering a 24-hour period, but the `timeRange` in the example runs from 6/24/2022 00:00 to 6/25/2022 23:59. Source inconsistency; the code is kept verbatim.
- The source also shows the Console steps and the Drupal developer portal App Performance page.
- Distance: API products, developer apps and policies are covered elsewhere in `gcp-apigee`; Cloud Monitoring is `gcp-observability`.
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "The official EOL dates for Apigee hybrid versions 1.13 and older have been reached." This covers the hybrid v1.13.1 row above.
- Deprecated: the Apigee release notes (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-11-30) say "The Apigee Classic UI shutdown is complete. The shutdown was finalized on November 2, 2025, completing the migration of Apigee to the Google Cloud console." This covers the "classic Apigee UI" named in the table above.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/analytics-services-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/using-analytics-dashboards (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-custom-reports.md](./create-custom-reports.md)
- [export-data.md](./export-data.md)
