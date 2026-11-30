---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/data-collection-overview
---

# Apigee hybrid data collection and data location (v1.17)

Applies to Apigee hybrid v1.17. The hybrid services generate three primary types of data (logging, metrics, analytics/deployment status), which hybrid collects and surfaces in different ways. Trace (debug), analytics and deployment status data is sent from the runtime components directly to the management plane through a Google Cloud Pub/Sub-based data pipeline. The Message Processor (MP) services stream debug (when initiated), analytics and deployment status data to the Apigee control plane; the UAP (Unified Analytics Platform) service in the management plane processes analytics and deployment status data and exposes it in the hybrid UI and the Apigee APIs.

## Signature / Usage

The source has no code for these pages. The deployments API data can be read from the command line:

```bash
gcloud apigee deployments list --organization=my-org \
  --api=my-proxy --environment=test
```

## Options / Props

### Three types of data

| | Logging | Metrics | Analytics / Deployment Status |
|---|---------|---------|-------------------------------|
| Purpose | Debugging and troubleshooting | Health monitoring and alerts | Analytics and API proxy deployment status |
| Bounded/Unbounded | Either (unbounded when debug is on; bounded when debug is off) | Bounded | Unbounded (may generate data on each request) |
| Relative Speed | ASAP (logging and metrics) | ASAP (logging and metrics) | Slow |
| Storage Location | Your Google Cloud Project (logging and metrics) | Your Google Cloud Project (logging and metrics) | Your Apigee account on the management plane |
| Access | Cloud Operations or other tool of your choice (logging and metrics) | Cloud Operations or other tool of your choice (logging and metrics) | Apigee UI or APIs |
| Collection Method | Stream (logging and metrics) | Stream (logging and metrics) | Batch |
| Expected Reliability | Lossy (logging and metrics) | Lossy (logging and metrics) | Non-lossy |

### Data sent to the management plane

| Type of data | Description | Update frequency | APIs |
|--------------|-------------|------------------|------|
| Analytics | API usage data including transactions per second, cache usage, errors, latencies, request/response sizes and traffic counts | Up to 30 second delay | Analytics admin API (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.environments.analytics.admin) |
| Deployment Status | The current deployment status of the API proxy | Immediately | Deployments API (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.deployments) |
| Debug | Debug session data for API proxies: request/response parameters and the transformations applied at policy execution time. Because of its size, debug data is collected only when you initiate a debug session. | Immediately | Debug session API (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.environments.apis.revisions.debugsessions) and Debug session data API (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.environments.apis.revisions.debugsessions.data) |

### Where data is stored

| Location | Data |
|----------|------|
| Runtime plane (runtime Cassandra, accessed from or by the management plane through MART) | Key management system (KMS): API products, developers, developer apps, OAuth tokens (access tokens, refresh tokens, authorization codes) and API keys. Key value map (KVM): any data created or managed with KVM policies. Quota: definitions, buckets and counters. Environment cache: all cached data. |
| Management plane | API proxies, TargetServers, truststores and keystores; created in the management plane (for example in the hybrid UI or with the Apigee APIs) and replicated into the runtime plane by the Synchronizer. |
| Sent from runtime plane to management plane (asynchronously) | Analytics, deployment status events, debug data |
| Sent to Stackdriver for your Google Cloud project | Log data, metrics |
| Stored only in the management plane | Audit logs, RBAC, users |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/deployments/list (gcloud 593.0.0 help)
- The Pub/Sub-based data pipeline is enabled by default. Make sure your service accounts are configured with control plane access (Step 8: Enable control plane access, https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-enable-control-plane-access).
- The source's overview table merges "Relative Speed", "Storage Location", "Access", "Collection Method" and "Expected Reliability" cells across Logging and Metrics; the rows above repeat the shared value for both columns.
- If your installation uses data residency you can specify the region in which management plane data is stored (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/using-data-residency-with-apigee-hybrid).
- Debug and analytics are viewed in the hybrid UI like Edge data, with more filter support for debug; Apigee Edge is documented separately.
- Merged pages: `data-collection-overview`, `other-data-collection` (trace, analytics and deployment status), `where-data`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/data-collection-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/other-data-collection (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/where-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [logging.md](./logging.md)
- [metrics-enable.md](./metrics-enable.md)
