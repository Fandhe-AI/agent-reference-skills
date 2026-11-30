---
source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace-overview
---

# Debug tool overview

Debug is a tool for troubleshooting and monitoring API proxies running on Apigee. It shows the entire request/response flow of an API proxy, including all request/response parameters and the transformations applied to them at policy execution time. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). In previous versions of Apigee, the Debug tool was referred to as the Trace tool. The terms "debug data" and "debug session data" are used interchangeably.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`TOKEN` in the commands on this page is your OAuth 2.0 access token; set it with `TOKEN="$(gcloud auth print-access-token)"`, which stores the token without printing it.

### Collection and transmission

Apigee gateway nodes collect debug session data and cache it internally, before transmitting it to the control plane in the Cloud, from where it is shared to the debug session UI. If you use Debug masking, Apigee performs the masking in the gateway nodes, before transmitting the debug data to the control plane.

Create and manage debug sessions with the UI or API (see [debug-sessions.md](./debug-sessions.md)), or download sessions and analyze them offline (see [offline-debug.md](./offline-debug.md)).

### Example: create a debug session through the API

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/apis/PROXY/revisions/REV/debugsessions" \
      -X POST \
      -H "Authorization: Bearer $TOKEN"
```

## Options / Props

### Apigee Support access

| Item | Statement in the source |
|------|-------------------------|
| Who can trigger a debug session | Only customers |
| Support access | Apigee Support can access non-deleted past debug sessions during a support case; read-only permission to Debug data |
| Session lifetime | Saved debug sessions are valid for only 24 hours; download the session and attach it to the support case |

### Apigee hybrid debug architecture

| Step | What happens |
|------|--------------|
| 1 | You initiate a request to start a debug session, using the UI or API |
| 2 | The management plane issues a debug session creation request to the runtime plane using the pub/sub model |
| 3 | The Synchronizer, which subscribes to debug session notifications, propagates the request to the Message Processors |
| 4 | The MPs collect debug data and stream it to a data collection pod |
| 5 | fluent-bit writes the debug data to the pod's file system |
| 6 | The UDCA polls the pod's file system for new data files |
| 7 | When UDCA finds a new data file, it uploads it to the UAP service |
| 8 | You access the data via Apigee services such as the Apigee hybrid UI or the Apigee APIs |

### Apigee hybrid requirements

| Requirement | Detail |
|-------------|--------|
| Data residency | Apigee hybrid v1.13.1 and later: Debug is supported for newly created hybrid organizations with data residency enabled; older versions of Apigee hybrid do not support data residency |
| Service account | The `apigee-udca` service account must be configured (see "Specify configuration overrides" in the source) |
| Clocks | Clocks on all Synchronizer nodes should be in sync and in UTC |
| Data persistence | Debug data is persisted in the management plane for up to 24 hours |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Apigee hybrid v1.13.1: the new data pipeline is supported for newly created hybrid organizations with data residency enabled. For Hybrid 1.14 or later, the new data pipeline is the default for all Hybrid organizations regardless of whether data residency is enabled.
- Debug data is not available in real time, because of the asynchronous nature of multiple pollings; there is a slight delay.
- The source also shows a diagram of the hybrid debug architecture.
- Distance: Debug masking and data masking configuration belong to `gcp-apigee` (security); hybrid installation and the `apigee-udca` overrides belong to the hybrid categories of this skill.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace (the create debug session `curl` block).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [debug-sessions.md](./debug-sessions.md)
- [offline-debug.md](./offline-debug.md)
