---
source: https://docs.cloud.google.com/network-intelligence-center/docs/cloud-network-insights/overview
---

# Cloud Network Insights overview

Cloud Network Insights, offered in partnership with AppNeta by Broadcom, gives visibility into network health and application performance across multicloud and hybrid environments by using active synthetic probing from Monitoring Points. The control plane is hosted on Google Cloud and managed by AppNeta.

## Signature / Usage

Network Management API groups for monitoring providers and Monitoring Points:

```bash
gcloud network-management network-monitoring-providers list \
    --location=global
```

```bash
gcloud network-management network-monitoring-providers \
    monitoring-points list \
    --network-monitoring-provider=my-provider-id --location=global
```

Download a new installation bundle to recreate an offline Monitoring Point:

```bash
gcloud network-management network-monitoring-providers \
monitoring-points download-recreate-install-script \
  --project="PROJECT_ID" \
  --network-monitoring-provider="PROVIDER_NAME" \
  --location="global" \
  --monitoring-point="MONITORING_POINT_ID" \
  --hostname="HOST_NAME" \
  --output-file="OUTPUT_FILE"
```

## Options / Props

### Actions and interfaces

| Action | Interface |
|---|---|
| Deploy Monitoring Points (download Docker, Helm, OVA bundles; see Active or Offline status) | Google Cloud console |
| View Monitoring Points (fleet, software versions, upgrades needed) | Google Cloud console |
| Create monitoring policies (source, target, profiles) | AppNeta |
| View high-level metrics (latency, loss, jitter) in Cloud Monitoring dashboards | Google Cloud console |
| Deep dive troubleshooting (hop-by-hop TruPath, web transaction timeline) | AppNeta |
| Create alarm rules (thresholds that send events and logs to Google Cloud) | AppNeta |
| Configure alert policies and notifications (email, Slack, PagerDuty, Pub/Sub) with log-based alerting | Google Cloud console |

### Installation bundles for other clouds

| Platform | Templates | `--cloud-deployment-type` values |
|---|---|---|
| AWS | AWS CloudFormation or Terraform; also an AWS CloudFormation quick-create link | `cloud-formation` (default), `terraform` |
| Microsoft Azure | Bicep or Terraform | `bicep` (default), `terraform` |

### Recreate an offline Monitoring Point

| Item | Behavior |
|---|---|
| Supported types | Google Cloud, Microsoft Azure, AWS, containers (Docker, Podman, or Kubernetes with Helm). The type can't be changed. |
| Preserved | The Monitoring Point's unique ID in AppNeta and its historical data |
| Not preserved | VPC, subnet, proxy and CA certificate settings; re-enter them when you deploy the recreated bundle |
| First step | Delete the original offline VM, container or instance. Deleting the Monitoring Point in AppNeta instead loses all historical data. |
| Not available | The AWS quick-create option; Monitoring Points created through Google Cloud Marketplace can be recreated only with Terraform configuration files |
| Role | Cloud Network Insights Editor (`roles/networkmanagement.CloudNetworkInsightsEditor`) on the project that has Cloud Network Insights enabled. To deploy Compute Engine Monitoring Points with Terraform, also Compute Admin (`roles/compute.admin`) on the project you deploy to. |

### Path types

| Path type | Mode | Behavior |
|---|---|---|
| Network paths (Layer 3 and 4 hop-by-hop; RTT, packet loss, jitter, path changes) | Single-ended | Probes an external target without a Monitoring Point using ICMP, TCP, UDP or Echo |
| Network paths | Dual-ended | Probes another Monitoring Point or a Global Monitoring Target; one-way latency, jitter, asymmetric routing detection |
| Web paths (Layer 7) | Browser | Real browser engine (Selenium) loads full pages |
| Web paths | HTTP | Synthetic HTTP or HTTPS requests to a URL or API endpoint |

### Telemetry

| Telemetry | Destination | Examples |
|---|---|---|
| Metrics | Cloud Monitoring | Network Health (min/avg/max RTT, packet loss %, jitter); Web Experience (total transaction time, DNS lookup time, TTFB, HTTP status codes) |
| Logs | Cloud Logging | `networkmanagement.googleapis.com/insights_alarm` (performance deviates from baselines); `networkmanagement.googleapis.com/insights_event` (structural changes such as a Monitoring Point going offline and online, or a path change) |

## Notes

- Monitoring Points are lightweight agents deployed as containers or virtual appliances in cloud or on-premises networks; they communicate securely over the internet with the control plane.
- Setup order: deploy Monitoring Points, configure monitoring policies, set up alarms and logging, set up alerts and notifications, analyze metrics.
- Alarms come from alarm rules in AppNeta that define thresholds and how many violations in a period trigger an event; predefined alert policy templates exist, such as `Critical Network Alarm`.
- Launch stage: the source page does not state a launch stage, deprecation or retirement date for Cloud Network Insights, so none is given here; check the source page before relying on it for new deployments.
- The gcloud command for recreating downloads AWS CloudFormation and Bicep bundles for AWS and Azure, not Terraform; for Terraform, or Private Service Connect for Google Cloud, use "Download locally" or "Run a command on the host" in the Google Cloud console.
- Terraform for AWS and Azure was added on 2026-12-10 and recreating offline Monitoring Points on 2026-12-18 (Network Intelligence Center release notes, https://docs.cloud.google.com/network-intelligence-center/docs/release-notes, retrieved 2026-12-24).
- Before you recreate a Monitoring Point, you delete the original offline VM, container or instance yourself; check the Monitoring Point ID before you delete anything.
- Generic Cloud Monitoring / Logging belongs to the `gcp-observability` skill.
- Snippets taken from https://docs.cloud.google.com/sdk/gcloud/reference/network-management/network-monitoring-providers/list and https://docs.cloud.google.com/sdk/gcloud/reference/network-management/network-monitoring-providers/monitoring-points/list (gcloud 593.0.0 help); the overview page has no code. The recreate command is taken from https://docs.cloud.google.com/network-intelligence-center/docs/cloud-network-insights/recreate-monitoring-points (retrieved 2026-12-24; code samples Apache 2.0).
- Source: https://docs.cloud.google.com/network-intelligence-center/docs/cloud-network-insights/deploy-aws-monitoring-points and https://docs.cloud.google.com/network-intelligence-center/docs/cloud-network-insights/deploy-azure-monitoring-points (deployment types; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/network-intelligence-center/docs/cloud-network-insights/overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-intelligence-center-overview.md](./network-intelligence-center-overview.md)
- [performance-dashboard-overview.md](./performance-dashboard-overview.md)
