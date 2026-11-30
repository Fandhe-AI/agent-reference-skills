---
source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-compute
---

# Compute best practices

Compute best practices for VMware Engine: region selection, multi-region designs, zone resilience with stretched clusters, segregating environments across private clouds, core count, spare nodes and vSAN failures to tolerate.

## Signature / Usage

The twin has no code. The command below, from the gcloud help, creates a cluster with a node type and count, the settings these recommendations apply to.

```bash
gcloud vmware private-clouds clusters create my-cluster \
    --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud \
    --node-type-config=type=standard-72,count=3
```

### Select the best region

- Choose a location close to your users; the console has a real-time performance dashboard for latency between regions and between internet users and a region.
- Optimize connectivity to on-premises facilities with the closest region; for multicloud, consider proximity to other cloud vendors' regions.
- Select a region that supports compliance needs such as PCI or GDPR.
- Costs and pricing vary per region, and some SKUs are available only in some regions.

### Multi-region design

Deploy multiple private clouds across regions for disaster recovery with Site Recovery Manager (SRM) or Zerto, for applications needing global availability or low latency to their users, and for region-specific capacity planning.

### Zone resilience

In regions with zone redundancy, deploy private clouds as a stretched cluster: nodes in two independent zones, with an equal number of nodes in each zone. This provides availability through zone resilience and VMware vSphere High Availability. VMs might run on both sides, so use affinity rules to group workload VMs and pin them to a site.

### Segregate environments across private clouds

A private cloud is an independent VMware Cloud Foundation stack managed by a vCenter Server. Use a dedicated vCenter Server for a specific workload type such as VDI, when the limits of a private cloud are inadequate, for licensing and software management, cost transparency, monitoring, regulatory compliance, and multi-tenancy at all layers. Use only the required number of private clouds to avoid proliferating management endpoints.

### Core count, spare nodes and failures to tolerate

- Reducing the effective CPU cores exposed to the ESXi hypervisor can be desirable or required under some software license agreements. Reducing the core count of the first cluster is not recommended because it hosts key components such as vCenter and NSX Manager.
- Reducing the effective cores does not change the cost of running the cluster, specifically for Oracle workloads.
- Size clusters with at least one spare node for resilience; spare nodes are billed as part of the existing private cloud. Add more spare nodes for maintenance windows if higher reliability is required.
- For VMware vSAN, use the Failures to tolerate (FTT) attribute in vSAN storage policies; the higher the FTT value, the more capacity hosts are required.

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/clusters/create (gcloud 593.0.0 help)
- Creating clusters adds billed nodes; try it in a disposable project first.
- The custom core count is set with `custom-core-count` in `--node-type-config`; valid values come from `availableCustomCoreCounts` in `gcloud vmware node-types describe` (gcloud 593.0.0 help).
- The source also links to release notes for the zone-redundant regions, private cloud limits, custom core count limitations and support and licensing.
- Disaster recovery with SRM or Zerto in VMware Engine is covered elsewhere in this skill (security, DR and blueprints category).
- Source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-compute (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices-networking.md](./best-practices-networking.md)
- [best-practices-migration.md](./best-practices-migration.md)
- [best-practices-costs.md](./best-practices-costs.md)
