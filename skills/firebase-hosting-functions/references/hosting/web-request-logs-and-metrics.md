---
source: https://firebase.google.com/docs/hosting/web-request-logs-and-metrics
---

# Web request logs and metrics

Link the project to Cloud Logging to view, search, and filter the CDN web request logs of each Hosting site.

## Signature / Usage

1. In the Firebase console, click **Link** on the [Cloud Logging integration card](https://console.firebase.google.com/project/_/settings/integrations/cloudlogging). Linking or unlinking requires project Owner or Editor, or Firebase Develop Admin.
2. Select the sites that export logs. The workflow shows an estimated data volume based on the past 30 days.
3. Logs for new requests usually appear within 30 minutes.

Logs exist for requests to a deployed site:

Snippet taken from https://firebase.google.com/docs/hosting/quickstart
```bash
firebase deploy --only hosting
```

In the Logs Explorer, start with resource type (`resource.type`) `firebase_domain` (Firebase Hosting Site Domain) and log name (`logName`) `webrequests` (Firebase Hosting). See [Building log queries](https://cloud.google.com/logging/docs/view/building-queries).

Besides per-request logs, Hosting has the per-site metrics `log_bytes` (data usage) and `response_count` (responses, with HTTP status). You can also create log-based metrics, charts, and alerting policies in Cloud Monitoring, or export logs to BigQuery.

## Options / Props

| Field | Object | Description |
| --- | --- | --- |
| `cacheHit` | `httpRequest` | Whether the Hosting CDN had the response in cache |
| `latency` | `httpRequest` | Request duration in seconds with `s` suffix, for example `1.256s` |
| `protocol` | `httpRequest` | For example `HTTP/1.1`, `HTTP/2`, `websocket` |
| `referer` | `httpRequest` | Previous page that linked to the request, if present |
| `remoteIp` | `httpRequest` | Originating client IP |
| `requestMethod` | `httpRequest` | `GET`, `POST`, `PUT`, and so on |
| `requestSize` | `httpRequest` | Request size in bytes |
| `requestUrl` | `httpRequest` | Full URL of the request |
| `responseSize` | `httpRequest` | HTTP response size in bytes |
| `serverIp` | `httpRequest` | Not populated |
| `status` | `httpRequest` | HTTP response status |
| `userAgent` | `httpRequest` | User-Agent header |
| `acceptEncoding` | `jsonPayload` | Content encodings the client supports |
| `billable` | `jsonPayload` | Whether the project was billed for the request |
| `customDomain` | `jsonPayload` | Whether the request used a custom domain |
| `hostname` | `jsonPayload` | Hostname of the request |
| `remoteIpCountry` | `jsonPayload` | Originating country |
| `remoteIpCity` | `jsonPayload` | Originating city |

## Notes

- Logs contain client IPs, cities, and full request URLs. Restrict access to them, and do not put secrets or personal data in URLs.
- Cloud Logging has a no-cost allowance per project; usage above it needs the Blaze plan. Limit volume by exporting only selected sites or with [exclusion filters](https://docs.cloud.google.com/logging/docs/routing/overview#exclusions), and set up alerts.
- Logs are deleted after 30 days unless you set [custom retention](https://docs.cloud.google.com/logging/docs/buckets#custom-retention).
- Log entries can be delayed or, rarely, dropped, so they may not match the usage shown in billing.
- To stop exporting, [unlink Firebase Hosting](https://firebase.google.com/docs/projects/cloud-logging-export#unlink) from Cloud Logging.
- Source: https://firebase.google.com/docs/hosting/web-request-logs-and-metrics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Usage levels, quotas, and pricing](./usage-quotas-pricing.md)
- [Manage cache behavior](./manage-cache.md)
- [Firebase Hosting use cases](./use-cases.md)
