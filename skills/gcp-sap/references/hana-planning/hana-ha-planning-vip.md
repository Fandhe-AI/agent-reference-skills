---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide
---

# SAP HANA HA planning: virtual IP implementation, service account permissions and Active/Active

How a virtual (floating) IP address (VIP) is implemented for SAP HANA HA clusters on Google Cloud, the service-account permissions that cluster resources need, the Terraform-automated HA deployment options, and the Active/Active (Read Enabled) option.

## Signature / Usage

### VIP implementation methods

HA clusters use a VIP to move workload between nodes on failover or scheduled maintenance; clients are unaware of the change. Gratuitous ARP requests cannot be used on Google Cloud, so use one of:

- Internal passthrough Network Load Balancer failover support (recommended).
- Google Cloud static routes.
- Deprecated: Google Cloud alias IP addresses. Use an internal passthrough Network Load Balancer or static routes instead.

### Internal passthrough Network Load Balancer VIP

Recommended because: Compute Engine load balancing has a 99.99% availability SLA; it supports multi-zone HA clusters with predictable cross-zone failover times; failover is usually triggered within seconds of the failure (overall failover time depends on all components); it simplifies cluster configuration and reduces dependencies; unlike a route-based VIP you can use IP ranges from your own VPC network; and traffic can be easily rerouted to a secondary system for planned maintenance.

For the health check, specify a target host port in the private range 49152-65535 to avoid clashing with other services, and configure that port on the host VM with a helper service such as the socat utility or HAProxy. For database clusters whose secondary stays online, the health check and helper service direct traffic to the system currently serving as primary; the helper service and port redirection can also trigger a failover for planned maintenance.

The automated deployment methods configure the load balancer forwarding rule so that it prevents access to the VIP from outside the cluster's Google Cloud region. To access the cluster from other regions, update the forwarding rule after deployment by specifying `allowGlobalAccess: true` in the forwarding rule definition; this does not disrupt SAP HANA or the HA cluster (`https://docs.cloud.google.com/load-balancing/docs/internal/setting-up-internal#ilb-global-access`).

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/update (gcloud 593.0.0 help); the official page names `allowGlobalAccess: true` but shows no command:

```bash
gcloud compute forwarding-rules update example-fr \
    --allow-global-access --region=us-central1
```

Deployment guides with a load balancer VIP: Terraform (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment`), RHEL (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel`), SLES (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles`).

### Static route VIP

Also protects against zone failures, but requires a VIP outside the IP ranges of your existing VPC subnets, so ensure it does not conflict with external IP addresses in your extended network. It can add complexity with Shared VPC configurations. Consult your network administrator for a suitable IP address.

### Alias IP VIP (deprecated)

Alias IP VIP implementations are deprecated for multi-zone HA deployments because, if a zone fails, the reallocation of the alias IP to a node in a different zone can be delayed or time out. Use an internal passthrough Network Load Balancer with failover support instead. Existing multi-zone clusters using alias IPs can migrate to a load balancer without changing the VIP address, because both use IP ranges from your VPC network. Alias IPs have other SAP uses, for example logical host names and IP assignments for flexible deployments such as those managed by SAP Landscape Management. See "Best Practices for Floating IP Addresses" (`https://docs.cloud.google.com/solutions/best-practices-floating-ip-addresses`).

### Service accounts and HA clusters

The cluster software's actions in Google Cloud are secured by the service account of each host VM. For high-security environments you can limit permissions (least privilege) with a custom role, and further restrict them to specific instances with IAM conditions in role bindings. Include permissions for other services your systems use (for example Cloud Storage). The minimum depends on the resources and actions involved; the lists in Options / Props are a starting point.

### Automated HA deployment

The Terraform automated HA deployment gives a performance-optimized Linux HA cluster with automatic failover and restart; a reservation of the specified VIP; failover support by internal TCP/UDP load balancing for routing from the VIP to the cluster nodes; a firewall rule that lets Compute Engine health checks monitor the VMs; the Pacemaker cluster resource manager; a Google Cloud fencing mechanism; a VM with the required persistent disks per SAP HANA instance; optionally a sole-tenant node; and SAP HANA instances configured for synchronous replication and memory preload. Guides: scale-up (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment`), scale-out (`https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment`).

### Active/Active (Read Enabled)

From SAP HANA 2.0 SPS1 SAP provides the Active/Active (Read Enabled) setup for system replication: the SQL ports on the secondary are open for read access. It requires the operation mode `logreplay_readaccess`, and primary and secondary must run the same SAP HANA version, so read-only access to the secondary is not possible during a rolling upgrade until both run the same version. Clients can connect directly to the secondary, or indirectly by executing an SQL statement with a hint on the primary that reroutes the query. For the direct option in a Pacemaker cluster on Google Cloud, an additional VIP targets the VM serving as secondary and follows the secondary system. Configuration instructions: SUSE (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles#configure_hana_activeactive_read_enabled`) and Red Hat (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel#configure_hana_activeactive_read_enabled`). See SAP Note 1999880 (`https://launchpad.support.sap.com/#/notes/1999880`).

## Options / Props

### Permissions by cluster resource (starting point)

| Cluster resource | Permissions |
| --- | --- |
| Fencing | `compute.instances.list`, `compute.instances.get`, `compute.instances.reset`, `compute.instances.stop`, `compute.instances.start`, `logging.logEntries.create`, `compute.zones.list` |
| VIP by alias IP | `compute.instances.list`, `compute.instances.get`, `compute.zones.list`, `logging.logEntries.create`, `compute.instances.updateNetworkInterface`, `compute.zoneOperations.get`, `logging.logEntries.create` |
| VIP by static routes | `compute.instances.list`, `compute.instances.get`, `compute.zones.list`, `logging.logEntries.create`, `compute.routes.get`, `compute.routes.create`, `compute.routes.delete`, `compute.routes.list`, `compute.networks.updatePolicy`, `compute.networks.get`, `compute.globalOperations.get`, `logging.logEntries.create` |
| VIP by internal load balancer | No specific permissions required: the load balancer operates on health check statuses and does not require the cluster to interact with or change Google Cloud resources. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/update (gcloud 593.0.0 help).
- Deprecated: "Alias IP VIP implementations are deprecated for multi-zone HA deployments because, if a zone fails, the reallocation of the alias IP to a node in a different zone can be delayed or time out." (https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide, retrieved 2026-11-30)
- Excluded pages (one-time migration of an alias IP VIP to an internal load balancer): `https://docs.cloud.google.com/sap/docs/sap-hana-ha-vip-migration-sles` and `https://docs.cloud.google.com/sap/docs/sap-hana-ha-vip-migration-rhel`.
- Updating the forwarding rule changes the access scope of a load balancer used by a production cluster; the source states this does not disrupt SAP HANA or the cluster, but test it in a non-production cluster first.
- Cloud Load Balancing forwarding rules, static routes and compute IAM roles belong to `gcp-load-balancing`, `gcp-networking` and `gcp-compute`; IAM custom roles and conditions belong to `gcp-foundation`.
- The source also shows a diagram of an Active/Active (read enabled) scale-up system; it is omitted.
- Corrected from the official docs: the source's static-route permission list includes `compute.routes.update`, which is not an IAM permission (the Compute Engine IAM roles list `compute.routes.create`, `compute.routes.delete`, `compute.routes.get` and `compute.routes.list`; see the `gcp-compute` IAM reference); routes are changed by deleting and re-creating them, so the permission is left out.

## Related

- [hana-ha-planning-cluster.md](./hana-ha-planning-cluster.md)
- [hana-host-auto-failover.md](./hana-host-auto-failover.md)
- [hana-dr-planning.md](./hana-dr-planning.md)
