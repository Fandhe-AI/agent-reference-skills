---
source: https://docs.cloud.google.com/sap/docs/sap-web-dispatcher
---

# SAP Web Dispatcher high-availability deployment on Google Cloud

Overview of deploying a standalone SAP Web Dispatcher high-availability (HA) system on Google Cloud using Cloud Load Balancing. SAP Web Dispatcher balances the load of incoming HTTP/HTTPS requests for your SAP NetWeaver application servers, or ABAP or Java systems.

## Signature / Usage

### Deployment architecture

The recommended architecture for standalone SAP Web Dispatcher HA includes:

- An active-active setup of two or more SAP Web Dispatcher instances, each running in a separate Compute Engine instance group (at least two instances).
- A Google Cloud internal Application Load Balancer that distributes traffic to the SAP Web Dispatcher instances, from clients in the same VPC network and from clients such as on-premises systems connected through VPC Network Peering, Cloud VPN, or Cloud Interconnect.

The setup provides zero maintenance downtime. Health check rules on the load balancer route traffic to the available SAP Web Dispatcher instance, help perform maintenance such as rolling updates, and help determine whether the instances can reach the backend SAP system.

### High-level deployment steps

1. Prerequisites: a Google Cloud account and project. If the SAP workload must comply with data residency, access control, support personnel, or regulatory requirements, create the required Assured Workloads folder (see Compliance and sovereign controls for SAP on Google Cloud).
2. Create at least two unmanaged instance groups, each in a different zone.
3. In each unmanaged instance group, on a VM that uses an SAP-supported VM type and an SAP-supported OS image, install SAP Web Dispatcher (see the SAP Web Dispatcher documentation). Create ingress `allow` firewall rules so that traffic from your SAP Web Dispatcher instances can connect to your backend SAP system, and verify the configuration with SAP's Running the Configuration Check.
4. Create a regional internal Application Load Balancer (HTTP/HTTPS) with the configuration in the table below. Reserve a proxy-only subnet for the VPC network.

The following command creates an unmanaged instance group in a zone.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/unmanaged/create (gcloud 593.0.0 help)

```bash
gcloud compute instance-groups unmanaged create \
    example-instance-group --zone us-central1-a
```

## Options / Props

### Internal Application Load Balancer configuration (example settings from the guide)

| Setting | Value |
| --- | --- |
| Internet facing or internal only | Only between my VMs or serverless services |
| Region | The region where you deployed your SAP Web Dispatcher instances |
| Network | The required VPC network, with a reserved proxy-only subnet |
| Backend type | `Instance group` |
| Protocol | `HTTP` (default) |
| Named port | `http` (default) |
| Timeout | 30 seconds (default) |
| Backend (one per instance group) | Instance group created earlier; Port = the port where your SAP Web Dispatcher instance is running |
| Routing rules Mode | Simple host and path rule, with an entry for the backend service |
| Frontend configuration | IP address and port where the load balancer receives traffic; to receive traffic from other regions, set Global access to Enable |

### Health check (example settings from the guide)

| Setting | Value |
| --- | --- |
| Protocol | `TCP` |
| Port | The port where your SAP Web Dispatcher instance is running |
| Check interval | 5 seconds |
| Timeout | 5 seconds |
| Healthy threshold | 2 consecutive successful probes (the source writes "2 seconds") |
| Unhealthy threshold | 2 consecutive failed probes (the source writes "2 seconds") |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-web-dispatcher (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/unmanaged/create (gcloud 593.0.0 help; Snippet taken from there because the source page has no code block)
- For health checks to work, create ingress `allow` firewall rules so that traffic from Google Cloud probers can connect to your backend SAP system (see Probe IP ranges and firewall rules in the Cloud Load Balancing documentation).
- Firewall rules for the Web Dispatcher VMs (the source's step 3 covers only Web Dispatcher to the backend SAP system): allow ingress to the Web Dispatcher VMs on the Web Dispatcher port from the load balancer's proxy-only subnet (traffic from the load balancer) and from the health check probe range `35.191.0.0/16`. The `gcp-load-balancing` pages `lb-application/proxy-only-subnets.md` ("Backends must allow ingress from the proxy-only subnet") and `lb-backend-services/health-check-concepts.md` (probe range table: managed Envoy-based load balancers and instance groups use `35.191.0.0/16`) state this; they list `130.211.0.0/22` only for hybrid NEGs and global external load balancers, so it is not confirmed for a regional internal Application Load Balancer with instance group backends.
- Corrected from the official docs: the source's health check settings say "Healthy threshold: 2 seconds" and "Unhealthy threshold: 2 seconds". Thresholds are counts of consecutive probe successes or failures, not durations (`healthy-threshold` / `unhealthy-threshold` in `lb-backend-services/health-check-concepts.md`, default `2`); the check interval and timeout are the 5-second values.
- The source describes the load balancer steps in the Google Cloud console only; those click-paths are summarized in the tables above and the console forms are otherwise omitted.
- Cloud Load Balancing and proxy-only subnets are covered by the gcp-load-balancing skill; instance groups by gcp-compute.

## Related

- [netweaver-ha-planning-guide.md](./netweaver-ha-planning-guide.md)
- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
