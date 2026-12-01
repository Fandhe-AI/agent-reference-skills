---
source: https://docs.cloud.google.com/sap/docs/netweaver-dr-on-gcp
---

# Disaster recovery planning guide for SAP NetWeaver on Google Cloud

Design elements, backup options, storage choices and example architectures (low, medium and high RTO) for a disaster recovery (DR) solution for SAP NetWeaver systems running on Google Cloud, on-premises, or on another cloud provider.

DR and high availability (HA) are two distinct elements of business continuity. A DR solution restores application processing after a wide-scale outage that disables both the primary system and any standby; its recovery system is typically not a hot standby, recovery usually needs manual intervention, the recovery site is in a different geographical location, and the recovery time objective (RTO) is typically measured in hours, if not days. This guide covers the SAP NetWeaver system (SAP ASCS/ERS) and application servers (SAP AAS); DR for database systems is not covered (refer to the database documentation and applicable SAP notes).

## Signature / Usage

### DR design approaches for systems not on Google Cloud

With a lift-and-shift approach the DR system's architecture and software on Google Cloud are the same as the primary's (confirm that the primary architecture is completely supported on Google Cloud). With a cloud-native approach you optimize the recovered system for the cloud. For either approach, all software must be properly licensed for use on Google Cloud.

### DR site location

- Consider the potential impact area of a disaster at the primary site, the location of users, and whether the Google Cloud resources and features your SAP system uses are available in the chosen region and zone.
- Choose a region far enough away that the DR site is unaffected; a distance of 100 miles or more is usually considered sufficient, but regulations or organizational guidelines might require a different minimum distance.
- If the primary system is on Google Cloud, use any region close to your users other than the primary's region.
- After selecting a region, you might need to increase resource quotas for the region to provide enough resources for the DR system prior to an event.

### Networking and security

- Create a VPC network, subnetwork and IP range for the DR site if they do not exist. If the primary is on Google Cloud, using the same VPC network for both sites is easier, but different networks or projects are possible.
- Connect an off-platform primary to the DR site with Cloud Interconnect or Cloud VPN; bandwidth must adequately support the regular transfer of data and backups.
- After recovery, reroute user traffic by updating the network aliases in DNS entries (Cloud DNS or another DNS solution); update VPC routes if your architecture uses them.
- Regional networking resources (such as Cloud NAT or a regional Cloud Load Balancing) need an instance in each region.
- Make sure the same ports are open at the DR site as at the primary site. If you have Active Directory on Windows Server, set it up before recovery and keep it in sync with the primary site's instance.
- Implement the same security controls and permissions at the DR site; the same compliance regulations apply.

### VMs and recovery boot disk

Speed deployment and avoid configuration errors with the Terraform configurations Google Cloud provides, instance templates, and custom images. Instance templates still need some reconfiguration for the DR site, so recovering from a recovery boot disk (a custom image of the primary host's boot disk, or an imported boot disk image / virtual disk for systems not on Google Cloud) might be easier. Depending on RTO you can pre-deploy instances (and stop them to save costs) or deploy at recovery time. You can consolidate a distributed system on fewer VMs at the recovery site, weighing cost savings against the complexity of different configurations at each site.

### Backup options and PD Async Replication

- Compute Engine custom images (boot disk of the primary system).
- Compute Engine persistent disk snapshots, optionally on a schedule. Snapshots provide only block-level consistency; to ensure file-level consistency you might need to suspend write activity on the target file systems during snapshots.
- Replication, for business-critical applications with very low tolerance for data loss. Multi-region buckets and multi-region snapshots are replicated for you between the selected regions. For block-level storage replication, PD Async Replication provides low RPO and low RTO asynchronous replication for cross-region active-passive DR.
- Jetstream (a third-party Google Cloud Marketplace offering) automates replication of SAP application servers with PD Async Replication using Consistency Groups. It is a virtual appliance deployed on a VM in customer projects that runs in service projects with elevated control over specified customer projects and VMs. Use it for stateless application server workloads such as ABAP; for databases including SAP HANA, the guide recommends database-native replication such as HANA System Replication (HSR).

A snapshot schedule with a daily snapshot at 13:00Z and a one day retention policy:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/resource-policies/create/snapshot-schedule (gcloud 593.0.0 help)

```bash
gcloud compute resource-policies create snapshot-schedule \
    my-resource-policy --region=REGION --start-time=13:00 \
    --daily-schedule --max-retention-days=1
```

Start replication from the primary disk `my-disk-1` in zone `us-east1-a` to the secondary disk `my-disk-2` in zone `us-west1-a`:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/start-async-replication (gcloud 593.0.0 help)

```bash
gcloud compute disks start-async-replication my-disk-1 \
    --zone=us-east1-a --secondary-disk=my-disk-2 \
    --secondary-disk-zone=us-west1-a
```

### Storage

- Cloud Storage bucket for backup files other than snapshots: choose a default storage class by SLA, usage and cost (coldline is often a good option for DR). If the primary is on Google Cloud, choose a multi-region location that includes both sites' regions; if not, a single-region location in the DR site's region saves costs.
- Snapshots can be stored in one Cloud Storage multi-regional location (such as `asia`) or one regional location (such as `asia-south1`); the location must be accessible from the DR site. Multi-regional gives higher availability and might reduce network costs; regional gives more control over the physical location.
- Custom images in the custom images list are global resources, available in any region.

### Testing the DR plan

Test regularly: backups and schedules, data transfer from off-platform sites, recovery from stored backups, security controls and system access, and network routing. While testing, the primary systems keep running; isolate the test system from the primary system and its users to prevent conflicts or split-brain scenarios.

### Designing for RPO and RTO

- RPO is controlled by backup frequency (the maximum time between the last backup and a disaster; a 24-hour backup cycle can lose almost 24 hours of updates) and backup retention (how far back the recovery point can move; protects against logical errors). Snapshot schedules can be hourly, daily or weekly. Retention policies can automatically delete snapshots and Cloud Storage backup files after a specified time (Bucket Lock for buckets).
- RTO is controlled by the readiness of infrastructure, software, file systems and data at the DR site. A hot standby gives a very low RTO at a higher cost. A stopped VM does not incur charges, but attached resources such as external static IPs or persistent disks might. If you do not pre-deploy, check the DR region's resource quotas periodically.

## Options / Props

### Example DR architectures

| Example | DR site state | Backup / replication options | Recovery actions |
| --- | --- | --- | --- |
| Low RTO (most costly) | VMs deployed and active; SAP application servers and database server active but application service stopped | OS images and persistent disk snapshots in Compute Engine; data replication between sites (PD Async Replication); optional Cloud Storage data backups | Final file sync or recovery from a persistent disk snapshot if required; switch the primary database to the DR site; start the application at the DR site |
| Medium RTO | Database server active to support replication; application server VMs not active | OS images and persistent disk snapshots in Compute Engine; data replication (PD Async Replication); optional Cloud Storage backups | Deploy VMs for SAP NetWeaver and application servers from snapshots or images if necessary; synchronize file systems; resize the database VM if necessary (it can be smaller at the DR site); switch the database to the DR site; start the application service |
| High RTO (lowest cost) | Servers pre-deployed and stopped, or deployed during recovery | OS images and persistent disk snapshots in Compute Engine; data backups in Cloud Storage; tune backup frequency and retention | Deploy VMs for SAP NetWeaver, application servers and database from multi-regional snapshots or images if necessary; synchronize file systems; recover the database from backup files in a multi-regional Cloud Storage bucket or elsewhere; switch the database to the DR site; start the application service |

### Backup frequency and retention

| Variable | Controls | Cost to consider |
| --- | --- | --- |
| Backup frequency | Maximum time between the last backup and a disaster | Data transfer; storage |
| Backup retention | How far back the recovery point can move | Storage (snapshots store only incremental block-level changes after the first complete snapshot) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-dr-on-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/resource-policies/create/snapshot-schedule and https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/start-async-replication (gcloud 593.0.0 help; Snippets taken from there because the source page has no code block)
- The gcloud examples are illustrative; the guide itself does not prescribe these commands or values. Try replication and snapshot schedules on disposable disks first, because they create billable resources.
- Jetstream is a third-party offering; the guide gives no further configuration steps.
- Related guides the source links: High-availability planning guide for SAP NetWeaver (https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide), SAP HANA high-availability planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide), SAP HANA disaster recovery planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-dr-planning-guide), and the Disaster recovery planning guide (https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide, covered by the gcp-architecture skill).
- Compute Engine snapshots, custom images and PD Async Replication are covered by the gcp-compute skill; Cloud Storage by gcp-storage; Cloud DNS, Cloud NAT, Cloud VPN and Cloud Interconnect by gcp-networking.

## Related

- [netweaver-ha-planning-guide.md](./netweaver-ha-planning-guide.md)
- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
- [netweaver-planning-databases-storage.md](./netweaver-planning-databases-storage.md)
