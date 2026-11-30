---
source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/health-check
---

# Apigee health checks

Apigee supports two health check approaches, depending on how client traffic reaches Apigee. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

- **Active health check:** for architectures that route client traffic to Apigee through a Google Cloud load balancer backed by a managed instance group (MIG). The load balancer (or your client) probes a `/healthz/*` endpoint and the load balancer fails over between regions.
- **PSC health check:** for architectures that route client traffic through Private Service Connect (PSC). Apigee monitors the regional instances and updates the per-region health state automatically; no client- or load-balancer-initiated probes are required. Preview (see Notes).

## Signature / Usage

### Regional-level (Apigee instance) health check

Health check path `/healthz/ingress` with request header `User-Agent: GoogleHC`. `$HOST` is the host name defined in the Apigee environment group served by the load balancer.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The leading `$ ` prompt is removed and the response line is shown in a separate `text` fence, so the command can be pasted as is.

```bash
curl -H 'User-Agent: GoogleHC' "https://${HOST}/healthz/ingress"
```

```text
Apigee Ingress is healthy
```

### Environment-level health check

Prepend `/healthz/` to the basepath of any valid proxy deployed in the environment and add `User-Agent: GoogleHC`. For a deployed proxy with basepath `/catalog`:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The leading `$ ` prompt is removed and the response line is shown in a separate `text` fence, so the command can be pasted as is.

```bash
curl -H 'User-Agent: GoogleHC' "https://${HOST}/healthz/catalog"
```

```text
Server Ready
```

### Custom health check through an API proxy

Deploy a proxy to the environment (for example basepath `/healthcheck-prod` in the `prod` environment) with your own validation logic and call it as a regular API:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The leading `$ ` prompt is removed so the command can be pasted as is.

```bash
curl "https://${HOST}/healthcheck-prod"
```

### Verify PSC health state in Cloud Logging

In Logs Explorer for the project that hosts the Apigee organization, run this filter and look at the `healthState` field of each region's entries (`HEALTHY` means the instance in that region is reachable and serving traffic):

```text
resource.type="compute.googleapis.com/NetworkEndpointGroupV2"
```

## Options / Props

### Active health check levels

| Level | Path | Response when healthy | Counted in usage |
|-------|------|-----------------------|------------------|
| Regional / instance | `/healthz/ingress` | `HTTP/2 200`, `Apigee Ingress is healthy` | No |
| Environment | `/healthz/<proxy basepath>` | `HTTP/2 200`, `Server Ready` | No (the proxy is not executed; the basepath is used only for routing to the environment) |
| Custom proxy | Your proxy basepath | Whatever your proxy returns | Yes; no `User-Agent` header needed |

### PSC health check prerequisites

| Prerequisite |
|--------------|
| An Apigee Pay-as-you-go or Subscription organization |
| Two or more Apigee instances, each in a different Google Cloud region |
| Client traffic reaches Apigee through Private Service Connect (PSC) |
| Every environment, environment group, API proxy, shared flow and resource deployed identically across all instances that participate in failover |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: the source writes the three `curl` commands with a leading `$ ` prompt and the response on the next line; the prompt is removed and the responses (`Apigee Ingress is healthy`, `Server Ready`) are shown in separate `text` fences.
- Google Cloud load balancers set the correct `User-Agent` header for regional and environment checks; if your own client calls them, set it yourself. For Apigee hybrid, the health check feature is only available for version 1.4 and higher.
- PSC health check is Preview. The source banner says "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Source inconsistency: the Preview banner in the source is headed "Preview --- BigQuery Connector", although the page section is about PSC health check.
- PSC health check is opt-in and managed by Google: contact your Apigee account team or Apigee Support. Once enabled, automatic regional failover is active for all instances in your organization.
- Failover is immediate and automatic once enabled; there is no configurable delay or toggle. Test in a non-production Apigee environment first; the support team can help induce failure conditions in a controlled environment.
- Current limitation: PSC health check currently detects only complete regional infrastructure outages, not degraded error rates or latency.
- PSC health check does not consume your Apigee API call quota and is not counted against your overall Apigee usage.
- Distance: Cloud Logging belongs to `gcp-observability`; Private Service Connect and Cloud Load Balancing belong to `gcp-networking` and `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/health-check (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [debug-overview.md](./debug-overview.md)
