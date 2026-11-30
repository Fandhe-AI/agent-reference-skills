---
source: https://docs.cloud.google.com/architecture/dr-scenarios-building-blocks
---

# Disaster recovery building blocks

Second part of the DR series. Covers the Google Cloud and cross-platform products that serve as DR building blocks (compute and storage, networking, management and monitoring, cross-platform tooling) and common DR patterns built from them. Many of these services have HA features; HA does not entirely overlap with DR but many HA goals apply to a DR plan (for example mitigating small-scale failures such as a single VM failing).

## Signature / Usage

### Compute Engine

- Delete protection flag: prevents accidental deletion of VMs; particularly useful for stateful services such as databases.
- Instance templates: save VM configuration and create instances from it, so you can launch as many instances as needed, configured exactly as wanted, when standing up the DR target environment. Instance templates are globally replicated, so instances can be recreated anywhere in Google Cloud with the same configuration.
- Managed instance groups: work with Cloud Load Balancing to distribute traffic to groups of identically configured instances copied across zones; allow autoscaling and autohealing (the group can delete and recreate instances automatically).
- Reservations: reserve VM instances in a specific zone (custom or predefined machine types, with or without GPUs or local SSDs). To assure capacity for mission critical workloads, "you should create reservations in your DR target zones". Without reservations you might not get the on-demand capacity needed to meet your RTO. Useful in cold, warm, or hot DR scenarios: they keep recovery resources available for failover to meet lower RTO needs without fully configuring and deploying them in advance.
- Persistent disks and snapshots:
  - Persistent disks are durable network storage independent of instances; detach and move them to keep data after deleting instances.
  - Incremental snapshots of VMs can be copied across regions and used to recreate persistent disks after a disaster; snapshots also protect against data loss due to user error. Snapshots are incremental and take only minutes to create even if the disks are attached to running instances.
  - Persistent disks have built-in redundancy. They are zonal or regional; regional persistent disks replicate writes across two zones in a region. In a zonal outage, a backup VM instance can force-attach a regional persistent disk in the secondary zone.
- Transparent maintenance: by default, maintenance events are transparent to workloads; Live Migration migrates running instances to another host in the same zone.
- Virtual disk import tool: imports VMDK, VHD and RAW formats to create Compute Engine VMs with the same configuration as on-premises VMs; a good approach when you cannot configure Compute Engine images from the source binaries of software already installed on your images.
- Automated backups: automate backups of Compute Engine instances using tags, for example a Backup and DR Service backup plan template applied automatically to instances.

### Cloud Storage

- Object store ideal for backup files; storage classes suit specific use cases. In DR scenarios Nearline, Coldline and Archive are of particular interest: lower storage cost than Standard, but additional costs to retrieve data or metadata and minimum storage durations that are charged (including early retrieval before the minimum duration). Nearline is designed for backup scenarios where access is at most once a month, "ideal for allowing you to undertake regular DR stress tests while keeping costs low".
- Soft Delete preserves deleted and overwritten objects for a specified period; Object holds prevent deletion or updates to objects (protect against accidental or malicious deletion).
- Storage Transfer Service imports data from Amazon S3, Azure Blob Storage or on-premises sources. In DR it can back up data from other storage providers to a bucket, and move data from a dual-region or multi-region bucket to a regional bucket to lower backup storage costs.

### Filestore

- Fully managed NFS file servers for Compute Engine instances or GKE clusters. Basic and Zonal tiers are zonal resources and do not support replication across zones; Enterprise tier instances are regional. "we recommend that you use Enterprise tier instances" to increase resiliency.

### Google Kubernetes Engine

- Node auto repair: if a node fails consecutive health checks over an extended period (approximately 10 minutes), GKE initiates a repair.
- Liveness and readiness probes: a failed liveness probe can restart the pod.
- Multi-zone and regional clusters: distribute resources across multiple zones within a region.
- Multi-cluster Gateway: shared load balancing resources across GKE clusters in different regions.
- Backup for GKE: back up and restore workloads in GKE clusters.

### Cloud Load Balancing

- Provides HA by distributing traffic across multiple instances; health checks keep traffic away from failing instances.
- Single anycast IP address fronting applications with instances in different regions; users are directed to the closest set of instances. Internal load balancing uses a private IP address reachable only from VM instances internal to your VPC.

### Cloud Service Mesh

- Google-managed service mesh with in-depth telemetry; supports services on a range of infrastructures. Advanced traffic management includes circuit breaking (enforce limits on requests to a service; when limits are reached requests are prevented from reaching the service so it does not degrade further) and fault injection (introduce delays or abort a fraction of requests to test the service's ability to survive them).

### Cloud DNS

- Programmatic management of DNS entries as part of an automated recovery process; serves zones from Anycast name servers in redundant locations worldwide. If you manage DNS on premises, VMs in Google Cloud can resolve those addresses via Cloud DNS forwarding.
- DNS policies configure responses, for example routing policies that enable failover to a backup configuration for HA or route requests by geographic location.

### Cloud Interconnect

- Moves information from other sources to Google Cloud (see data transfer pattern below).

### Management and monitoring

- Cloud Status Dashboard: current availability of Google Cloud services; RSS feed updated on service news.
- Cloud Monitoring: collects metrics, events and metadata from Google Cloud, AWS, hosted uptime probes, application instrumentation and other components. Alerting can notify third-party tools such as Slack or Pagerduty. Uptime checks for publicly available endpoints and endpoints within your VPCs (URLs, Compute Engine instances, Cloud Run revisions, third-party resources such as Amazon EC2 instances).
- Google Cloud Managed Service for Prometheus: Google-managed, multi-cloud, cross-project solution for Prometheus metrics; global monitoring and alerting without manually operating Prometheus at scale.

### Cross-platform DR building blocks

- Infrastructure as code: declarative templating to automate provisioning across platforms (Terraform, Infrastructure Manager).
- Configuration management tools: for large or complex DR infrastructure, "we recommend platform-agnostic software management tools such as Chef and Ansible" so reproducible configurations apply wherever the compute workload is.
- Orchestrator tools: containers package services consistently across platforms. Kubernetes orchestrates container workloads across platforms (Google Cloud, AWS and Microsoft Azure all provide managed Kubernetes). To distribute traffic to clusters on different clouds, use a DNS service that supports weighted records and health checking. Ensure the image registry is accessible in a disaster; Artifact Registry is a good platform-independent option.
- Data transfer: design, implement and test cross-platform DR using realistic mockups of the data transfer scenario.
- Backup and DR Service: backup and DR solution for cloud workloads; supports several Google Cloud products and third-party databases and data storage systems.

### Patterns for DR

- Transferring data to and from Google Cloud (when Google Cloud is the recovery site for on-premises or other cloud workloads), consider: how you connect to Google Cloud; bandwidth between you and the interconnect provider; bandwidth provided by the provider directly to Google Cloud; what other data will be transferred over that link.
- Balancing image configuration and deployment speed: a tradeoff between the amount of image preconfiguration, cost of maintaining the image, and deployment speed. A minimally configured image takes longer to launch (downloads and installs dependencies); a highly configured image launches faster but must be updated more frequently. Time to launch a fully operational instance correlates directly with RTO.
- Maintaining machine image consistency across hybrid environments: for a fully configured image consider Packer (identical machine images for multiple platforms; configuration file can be kept in version control); or configuration management tools (Chef, Puppet, Ansible, Saltstack) for finer granularity (base, minimally-configured or fully-configured images); or manually convert and import existing images (Amazon AMIs, Virtualbox images, RAW disk images) to Compute Engine.
- Implementing tiered storage: most recent backup on faster storage, older backups migrated to lower cost, slower storage (typically Standard to Nearline and Coldline). Implement with Object Lifecycle Management, for example automatically change the storage class of objects older than a certain age to Coldline.

## Options / Props

### Compute and storage

| Product | Feature |
| --- | --- |
| Compute Engine | - Scalable compute resources - Predefined and custom machine types - Fast boot times - Snapshots - Instance templates - Managed instance groups - Reservations - Persistent disks - Transparent maintenance - Live migration |
| Cloud Storage | - Highly durable object store - Redundancy across regions - Storage classes - Object lifecycle management - Data transfer from other sources - Encryption at rest by default - Soft deletion |
| Google Kubernetes Engine (GKE) | - Managed environment for deploying and scaling containerized applications - Node auto-repair - Liveness and readiness probes - Persistent volumes - Multi-zone and regional clusters - Multi-cluster networking |

### Networking and data transfer

| Product | Feature |
| --- | --- |
| Cloud Load Balancing | - Health checks - Global load balancing - Regional load balancing - Multi-region failover - Multi-protocol load balancing - External and internal load balancing |
| Cloud Service Mesh | - Google-managed service mesh control plane - Advanced request routing and rich traffic-control policies |
| Cloud DNS | - Programmatic DNS management - Access control - Anycast to serve zones - DNS policies |
| Cloud Interconnect | - Cloud VPN (IPsec VPN) - Direct peering |

### Management and monitoring

| Product | Feature |
| --- | --- |
| Cloud Status Dashboard | - Status of Google Cloud services |
| Google Cloud Observability | - Uptime monitoring - Alerts - Logging - Error reporting |
| Google Cloud Managed Service for Prometheus | - Google-managed Prometheus solution |

## Notes

- Source inconsistency: the source says "Instance templates are globally replicated, so you can recreate the instance anywhere in Google Cloud with the same configuration"; the Compute Engine instance templates documentation (https://docs.cloud.google.com/compute/docs/instance-templates, retrieved 2026-11-30) states that a regional instance template is usable only in its region, that zonal resources referenced by a template restrict it to that zone, and that a regional resource in a global template restricts it to that region. For DR, prepare templates that can be used in the recovery region (a global template, or a regional template created in that region) and that do not reference zonal or regional resources of the failed location. Compute Engine is covered by gcp-compute.
- Source: https://docs.cloud.google.com/architecture/dr-scenarios-building-blocks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source lists "Cloud VPN (IPsec VPN)" and "Direct peering" as features of Cloud Interconnect; the Cloud Interconnect documentation (https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview, retrieved 2026-11-30) states that Cloud VPN and Direct Peering are separate connectivity options, and that Cloud Interconnect does not encrypt traffic by default (MACsec on supported circuits or HA VPN over Cloud Interconnect add encryption). Do not assume Interconnect provides IPsec or that VPN and peering are part of it; choose and configure each option and its encryption explicitly. Cloud Interconnect and Cloud VPN are covered by gcp-networking.
- Source inconsistency: the source says "Filestore Enterprise tier instances are regional resources" and "we recommend that you use Enterprise tier instances"; the Filestore documentation (https://docs.cloud.google.com/filestore/docs/service-tiers, retrieved 2026-11-30) states that the current tiers are Zonal, Regional, and Multishares for GKE (Enterprise), with Basic HDD and Basic SSD as legacy zonal tiers, and that the Regional tier has regional availability. Check the current tier names before choosing a tier from this recommendation. Filestore is covered by gcp-storage.
- Source inconsistency: the source says "you should create reservations in your DR target zones"; the Compute Engine documentation (https://docs.cloud.google.com/compute/docs/instances/reservations-overview, retrieved 2026-11-30) states that a reservation is billed at the on-demand rate for as long as it exists, whether or not VMs use it. Budget for the standing cost of DR reservations and delete reservations that are no longer needed. Reservations are covered by gcp-compute.
- The source points to a product reference appendix for how product design influences DR strategy: https://docs.cloud.google.com/architecture/disaster-recovery#appendix_product_reference
- Product-level setup belongs to gcp-compute, gcp-storage (Cloud Storage, Backup and DR, Filestore), gcp-gke, gcp-load-balancing, gcp-networking (Cloud DNS, Cloud Interconnect), gcp-observability and gcp-iac. Cloud Service Mesh is covered by gcp-gke.

## Related

- [dr-scenarios-planning-guide.md](./dr-scenarios-planning-guide.md)
- [dr-scenarios-for-data.md](./dr-scenarios-for-data.md)
- [dr-scenarios-for-applications.md](./dr-scenarios-for-applications.md)
