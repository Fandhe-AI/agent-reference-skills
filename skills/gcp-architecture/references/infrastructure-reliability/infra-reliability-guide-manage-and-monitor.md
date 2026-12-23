---
source: https://docs.cloud.google.com/architecture/infra-reliability-guide/manage-and-monitor
---

# Manage and monitor your Google Cloud infrastructure

Change-management guidelines to reduce reliability risk when modifying infrastructure in production (progressive deployment, control of global resources), and how to monitor the availability of Google Cloud infrastructure.

## Signature / Usage

### Deploy infrastructure changes progressively

- Deploy changes to production progressively as much as possible. Example for changing VM machine types: deploy to a few VMs in one zone and monitor the effects. If you observe issues, revert quickly to the previous stable state, diagnose and resolve, then restart the progressive deployment. After verifying the workload runs as expected, gradually deploy across all infrastructure.

### Control changes to global resources

- When modifying global resources such as VPC networks and global load balancers, take extra care to verify changes before deploying to production.
- Global resources are resilient to zone and region outages, so you might use single instances of certain global resources; such resources can become single points of failure. Example: inadvertently misconfiguring a forwarding rule of a global load balancer can stop the frontend receiving or processing user requests, making the application unavailable though the backend is intact.
- Exercise rigorous control over changes: for example classify any modification to global resources as a high-risk change that additional reviewers must verify and approve in the change-review process.

### Monitor availability of Google Cloud infrastructure

- Google Cloud Service Health (https://status.cloud.google.com/) shows the current status of services across all regions; the public incident history page lists incidents per service with duration, affected zones and regions, affected services and recommended workarounds.
- For project-specific visibility, including smaller-scoped incidents that don't appear on the public dashboard, view incidents relevant to your project with Personalized Service Health; Service Health can also return incident information through an API per project or per organization, and lets you configure alerts.
- Google provides regular status updates for each incident, including an estimated time for the next update; status updates are available programmatically through an RSS feed (see "Use Google Cloud Service Health as a fallback").

## Notes

- Source: https://docs.cloud.google.com/architecture/infra-reliability-guide/manage-and-monitor (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The source cautions that "Even when there's no infrastructure outage, your application might be unavailable due to errors in the application or configuration issues" (for example a software update crashing application servers, or an administrator inadvertently deleting load balancer forwarding rules).
- The source links two pages on change management and fallback: "How Google Cloud manages changes" (https://docs.cloud.google.com/docs/cloud-approach-to-change) and "Use Google Cloud Service Health as a fallback" (https://docs.cloud.google.com/service-health/docs/service-health-fallback).
- Service Health product-level setup belongs to gcp-observability; VPC and load balancer changes to gcp-networking and gcp-load-balancing.

## Related

- [infra-reliability-guide.md](./infra-reliability-guide.md)
- [infra-reliability-guide-design.md](./infra-reliability-guide-design.md)
