---
source: https://docs.cloud.google.com/architecture/migrate-across-regions/architect-workloads
---

# Migrate across regions: Architect your workloads

Helps design workloads to minimize the impact of a future expansion or migration across Google Cloud regions. Five areas: prepare your landing zone, your workloads, your computing resources, your data storage resources, and the decommissioning of the source environment. The guidance also applies if you didn't plan ahead, in which case more effort may be needed.

## Signature / Usage

### Prepare your landing zone

- Before migrating any workload you must have a landing zone (cloud foundation) in place. An existing landing zone might not support deploying workloads in a different region, so it must be extended to the target region. Some designs support another region without significant rework (for example identity and access management or resource management), but network or data may need planning. Re-evaluate against your workloads' major requirements to set up a generic foundation that can be specialized during the migration.

#### Enterprise considerations

- Moving workloads to another region can bring different industry/government standards, regulation and certification requirements. Workloads on regions physically in other countries must follow that country's laws and regulations; industry standards might have particular requirements for workloads running abroad (especially security).
- Google Cloud regions are built to run resources in a single country, so workloads are sometimes migrated into that country to adhere to regulations. For these "in-country" migrations, re-evaluate data running on-premises to check whether the new region allows migrating your data to Google Cloud.

#### Identity and access management

Identity decisions and access are usually based on the nature of resources rather than region. Considerations:

- Design of teams: a different team may be the best candidate to be responsible for certain resources after migration; adjust access accordingly.
- Naming conventions: resources with names referring to a region (for example Compute Engine VMs named `europe-west1-backend-1`) should be renamed to reflect the new region to avoid confusion or breaking pipelines that rely on a naming convention.

#### Connectivity and networking

Address network design before planning how to move workloads.

- On-premises connectivity can be region specific. Cloud Interconnect connects through a VLAN attachment to specific regions; change the region of the VLAN attachment before dismissing that region to avoid region-to-region traffic.
- With Partner Interconnect, migrating the region can help you choose a different physical location to connect VLAN attachments.
- With Cloud VPN, if you change subnet addresses you must reconfigure your routers.
- VPCs are global resources but subnets are always bound to a region, so you can't use the same subnet after migration. Subnets can't have overlapping IPs; to maintain the same addresses, create a new VPC. This is simplified with Cloud DNS (for example DNS peering to route traffic for migrated workloads before dismissing the old region).
- See "Migrate to Google Cloud: Plan and build your foundation" (https://docs.cloud.google.com/architecture/migration-to-google-cloud-building-your-foundation).

### Prepare your workloads for a migration across regions

Recommended approach:

- Prefer network designs that are easily replicable and loosely coupled from the specific network topology (for example Cloud DNS lets you decouple internal subnet IPs from VMs).
- Set up products that support multi-region or global configurations; they usually simplify moving to another region.
- Consider managed services with managed cross region replicas for data.

Some Google Cloud services are designed for multi-region or global deployment. You don't need to migrate these services, although you might need to adjust some configurations.

### Prepare your computing resources

#### Compute Engine

- Check compute resources: the availability of the CPU platform in the target region can be a first limitation. If you change machine series, check that the VM's operating system is supported for the series. Also check that all required compute services are available in the destination region (some new regions may not have services such as Cloud Run or Cloud GPU).
- Configure load balancing and scaling: load balancing between instances and autoscaling of MIGs increase reliability and flexibility and avoid the burden of self-managed solutions.
- Use zonal DNS names: to mitigate the risk of cross-regional outages, use zonal DNS names to uniquely identify VMs (Google Cloud uses them by default). To facilitate a future migration, consider zonal DNS names as configuration parameters you can change.
- Use the same managed instance groups (MIGs) template: regional MIGs provision VMs across multiple zones in a region; the template used in the old region can deploy MIGs in the new region.

#### GKE

- Cloud Service Mesh: a managed Istio implementation; it can create a mesh between two clusters, so you can create the GKE cluster in the new region, add it to the mesh, deploy workloads there and route traffic gradually, with rollback by editing mesh routing.
- Config Sync: a GitOps service to deploy configurations from a single source; replicate the existing cluster's configuration to the new region's cluster and customize region-specific resources.
- Backup for GKE: periodically back up cluster persistent data and restore to the same or a new cluster.

#### Cloud Run

Cloud Run services are regional resources, replicated across multiple zones in their region. When deploying a service you choose a region, which you can use to deploy the workload in a different region.

#### VMware Engine

Create your private cloud in the new region and then use VMware tools to move the instances. Consider DNS and load balancing as for Compute Engine; VMware Engine uses Cloud DNS, and the migration plan can support testing of multi-region load balancing and DNS configurations.

### Prepare your data storage resources

- Data already on Google Cloud simplifies migration. Copying database data to a different region and restoring it elsewhere is a common Disaster Recovery (DR) pattern, so some patterns rely on DR mechanisms such as backup and recovery. The page assumes storage solutions are regional instances co-located with compute resources.
- Cloud Storage: Storage Transfer Service automates transfer of files to Cloud Storage; it can replicate data to another region for backup and for region to region migration.
- Cloud SQL: cross-region replication lets you create a read replica in the second region and promote it to the main replica once you migrate workloads. Alternatively use Database Migration Service; a Cloud SQL instance is a supported source, with the limitation that you can migrate to a different region but not to a different project.
- Filestore: backup and restore lets you create a backup of a file share and restore it in another region.
- Bigtable: supports replication (check the Bigtable location list for the destination region), backup and restore (restore in another instance in the new region), and exporting tables (for example to Cloud Storage) for import into the instance in the region.
- Firestore: locations might be bound to App Engine in your project; if you already have an App Engine app with a location of `us-central` or `europe-west`, your Firestore database is considered multi-regional. For a regional location, the managed export and import service (via a Cloud Storage bucket) can move instances between regions; the other option is Firestore backup and restore, which is "less expensive and more straightforward than import and export".

### Prepare for decommissioning the source environment

- New environment tests: besides unit and integration tests, treat the new environment as a new version and migrate traffic with patterns such as A/B testing; or replicate incoming traffic to both environments to check functions are preserved.
- Downtime planning: for a blue-green style switch, consider planned downtime so the transition can be better monitored and unpredictable client-side errors avoided.
- Rollback: depending on the traffic migration strategy, implement a rollback for errors or misconfiguration; you need monitoring in place to detect the new environment's status.
- Shut down services in the first region only after extended tests in the new region and go-live without error. Keep backups of the first region for a limited time until sure there are no issues.
- Consider promoting the old region to a disaster recovery site (if no solution exists); this needs additional design. See the Disaster recovery planning guide (https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide).

## Options / Props

| Product | Cross-region migration mechanism named |
|---|---|
| Compute Engine | Same MIG template in new region; zonal DNS names; load balancing and autoscaling |
| GKE | Cloud Service Mesh across clusters; Config Sync; Backup for GKE |
| Cloud Run | Deploy the service to a different region |
| VMware Engine | New private cloud in the new region, then VMware tools |
| Cloud Storage | Storage Transfer Service |
| Cloud SQL | Cross-region replica and promote; Database Migration Service (other region, same project only) |
| Filestore | Backup and restore to another region |
| Bigtable | Replication; backup and restore; table export and import |
| Firestore | Managed export and import; backup and restore (less expensive, more straightforward) |

## Notes

- Source inconsistency: the source says you can "create a read replica in the second region and then promote it to the main replica once you migrate workloads"; the Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/intro-to-cloud-sql-disaster-recovery, retrieved 2026-11-30) states that replication is asynchronous and that promoting a replica that lags can lose data, and that a switchover, which brings the replica to zero lag before promotion and loses no data, is a feature of the Enterprise Plus edition. Do not promote the replica while it lags; stop writes and confirm zero replication lag first, or use switchover where it is available. Cloud SQL is covered by gcp-databases-relational.
- Source inconsistency: the source says the Firestore backup and restore feature "is less expensive and more straightforward than import and export" as an option to move instances between regions; the Firestore documentation (https://docs.cloud.google.com/firestore/native/docs/backups, retrieved 2026-11-30) states that a backup resides in the same location as the source database and that backups are restored into a new database. Do not assume a backup is available in the destination region; confirm the location of the restored database before using this option for a region move, and use export and import where it is not suitable. Firestore is covered by gcp-databases-nosql.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Product-level how-to belongs to the product skills (`gcp-networking`, `gcp-compute`, `gcp-gke`, `gcp-run`, `gcp-storage`, `gcp-databases-relational`, `gcp-databases-nosql`); Database Migration Service belongs to `gcp-databases-relational`, and VMware Engine is planned for `gcp-vmware-engine` (planned).
- Source: https://docs.cloud.google.com/architecture/migrate-across-regions/architect-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrate-across-regions.md](./migrate-across-regions.md)
