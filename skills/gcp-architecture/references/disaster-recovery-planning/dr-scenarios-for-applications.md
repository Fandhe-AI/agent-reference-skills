---
source: https://docs.cloud.google.com/architecture/dr-scenarios-for-applications
---

# Disaster recovery scenarios for applications

Fourth part of the DR series. Frames application DR scenarios as cold, warm and hot patterns, with end-to-end example architectures for production on premises (recovery on Google Cloud) and production on Google Cloud, including setup steps, failover and return-to-production sequences.

## Signature / Usage

### Typical workloads and the pattern they suggest

- Batch processing workloads: tends not to be mission critical and can deal with interruptions, so you typically do not incur the cost of an HA architecture. Can use cost-effective Spot VMs and preemptible VM instances (Compute Engine might preemptively stop or delete them). Implement regular checkpoints so a job resumes from the point of failure when new VMs launch. With Managed Service for Apache Spark, launching preemptible worker nodes is managed by a managed instance group. Considered a warm pattern (a short pause waiting for replacement VMs).
- Ecommerce sites: parts of the application can have larger RTO values. The purchasing pipeline needs HA (hot pattern, high uptime, minimal RTO); the email that sends order notifications can tolerate a few hours' delay (warm and cold patterns). The scenario shows varying RTO values within the same application.
- Video streaming: many components must be highly available (search to streaming) with low latency; "an HA architecture is a must-have, and small RTO values are needed", a hot pattern throughout the architecture.

### DR and HA architectures for production on-premises (DR on Google Cloud)

#### Cold pattern: recovery to Google Cloud

- Minimal resources in the DR project, just enough to enable recovery. On failure, a mirror of the production environment is started in Google Cloud and clients use the DR environment. Example: Cloud Interconnect with a self-managed (non-Google Cloud) VPN solution; data copied to Cloud Storage as part of production.
- Building blocks: Cloud DNS, Cloud Interconnect, self-managed VPN solution, Cloud Storage, Compute Engine, Cloud Load Balancing, Deployment Manager.
- Setup: (1) create a VPC network; (2) configure connectivity between on-premises and Google Cloud; (3) create a Cloud Storage bucket as the backup target; (4) create a service account; (5) create an IAM policy restricting access to the bucket and objects, including the service account and the operator or administrator user or group; (6) use service account impersonation (or a new dedicated user); (7) test upload and download; (8) create a data-transfer script; (9) schedule it (Linux `crontab`, Windows Task Scheduler); (10) create custom images for each production server with the same configuration as its on-premises equivalent; for the database server, create a startup script that copies the latest backup from Cloud Storage and invokes the restore; (11) configure Cloud DNS to point to internet-facing web services; (12) create a Deployment Manager template that creates application servers in the Google Cloud network from the custom images and sets up the required firewall rules.
- Keep custom images at the same application version as on premises: incorporate image upgrades into the standard upgrade cycle and ensure the template uses the latest custom image.
- Recovery sequence: (1) use the Deployment Manager template to create a deployment; (2) apply the most recent database backup from Cloud Storage; (3) apply the most recent transaction logs; (4) test by simulating user scenarios on the recovered environment; (5) when tests succeed, configure Cloud DNS to point to the web server on Google Cloud (for example an anycast IP behind a Google Cloud load balancer with multiple web servers).
- Return sequence: (1) back up the database on Google Cloud; (2) copy the backup to production; (3) apply it to the production database; (4) prevent connections to the application in Google Cloud (for example the global load balancer) - the application is unavailable until the production restore finishes; (5) copy and apply remaining transaction logs; (6) configure Cloud DNS to point to the on-premises web service; (7) ensure the process copying data to Cloud Storage operates as expected; (8) delete the deployment.

#### Warm standby: recovery to Google Cloud

- Keeps RTO and RPO as small as possible without a fully HA configuration; the smaller the values, the higher the cost as you approach a fully redundant environment, so a warm pattern "is a good trade-off between budget and availability".
- Example: Cloud Interconnect with a self-managed VPN; a multitiered application runs on premises with a minimal recovery suite on Google Cloud: an operational database instance that runs at all times to receive transactions via asynchronous or semisynchronous replication, on the smallest machine type capable of running the database service (a long-running instance, so sustained use discounts apply). Snapshots are used because web pages and application binaries are updated frequently; updates are replicated to reference web and application server instances that do not accept production traffic and are used to create the snapshots.
- Building blocks: Cloud DNS, Cloud Interconnect, self-managed VPN solution, Compute Engine, Deployment Manager.
- Setup: (1) create a VPC network; (2) configure connectivity; (3) replicate on-premises servers to Google Cloud VM instances (one option is a partner solution); (4) create a custom image of the database server with the same configuration; (5) create snapshots of the web and application server instances; (6) start a database instance from the custom image on the smallest machine type that can accept replicated data; (7) attach persistent disks for databases and transaction logs; (8) configure replication per the database software; (9) set the persistent disks' auto delete flag to `no-auto-delete`; (10) schedule regular snapshots of the database instance's persistent disks; (11) create reservations to assure capacity for web and application servers; (12) test creating instances from snapshots and taking snapshots; (13) create web and application server instances from the snapshots; (14) create a script that copies updates to the web application and application server whenever the on-premises servers are updated and snapshots the updated servers; (15) configure Cloud DNS to point to the on-premises web service.
- Failover: typically use monitoring and alerting to invoke an automated failover. Recovery sequence: (1) resize the database server instance for production load; (2) create new web and application instances from the snapshots; (3) test by simulating user scenarios; (4) when tests succeed, configure Cloud DNS to point to the web service on Google Cloud.
- Return sequence: (1) back up the Google Cloud database; (2) copy the backup to production; (3) apply it; (4) prevent connections to the application in Google Cloud (for example by modifying firewall rules to block the web server) - unavailable until the production restore finishes; (5) copy and apply transaction logs; (6) test in production by simulating user scenarios; (7) configure Cloud DNS to point to the on-premises web service; (8) delete the web and application instances on Google Cloud, leaving the reference servers running; (9) resize the Google Cloud database server back to the minimum size that can accept replicated data; (10) reconfigure replication.

#### Hot HA across on-premises and Google Cloud

- If you have small RTO and RPO values, you "can achieve these only by running HA across your production environment and Google Cloud concurrently". Both environments serve production traffic; the key difference from warm is that resources in both run in production mode.
- Building blocks: Cloud Interconnect, Cloud VPN, Compute Engine, managed instance groups, Cloud Monitoring, Cloud Load Balancing.
- Setup: (1) create a VPC network; (2) configure connectivity; (3) create custom images matching each on-premises server; (4) configure database replication (many systems permit only a single writeable instance, so one replica may need to act as read-only); (5) create instance templates for application and web servers; (6) configure regional managed instance groups; (7) configure health checks using Cloud Monitoring; (8) configure load balancing using the regional MIGs; (9) schedule regular persistent disk snapshots; (10) configure a DNS service to distribute traffic between on premises and Google Cloud.
- You need a DNS service that supports weighted routing to the two production environments. Design for partial failures: reroute traffic to the equivalent service in the other environment (for example disable DNS routing to the on-premises web servers; automatic if the DNS service supports health checks). If the database allows a single writable instance, it often automatically promotes the read-only replica when the heartbeat is lost; understand this in case you must intervene.
- Keep the custom VM images at the same application version as on premises (upgrade cycle; ensure the Deployment Manager template uses the latest image).
- Failover: no failover process as in warm or cold. You might need to: manually configure DNS routing if the DNS service does not reroute on health check failure; promote the replica if the database does not do so automatically. When the second environment is back, resynchronize databases (no change of primary is needed since both support production), then adjust DNS to distribute traffic across both again.

### DR and HA architectures for production on Google Cloud

- Backup and DR Service is a centralized, cloud-native solution for backing up and recovering cloud and hybrid workloads; the source links pages for Compute Engine (incremental Persistent Disk backups at instance level), Google Cloud VMware Engine (VMDK backups at VM level) and Filestore and file systems (SMB, NFS).

#### Cold: recoverable application server

- For a single active server instance where only one instance should write to disk (on premises often an active / passive cluster), create a VM in a managed instance group that only runs one instance. Building blocks: Compute Engine, managed instance groups.
- Setup: (1) create a VPC network; (2) create a custom VM image with your application web service, configured to write processed data to an attached persistent disk; (3) snapshot the disk; (4) create an instance template referencing the image, with a startup script that creates a persistent disk from the latest snapshot and mounts it (the script must be able to get the latest snapshot); (5) create a managed instance group and health checks with a target size of one; (6) create a scheduled task for regular snapshots; (7) configure an external Application Load Balancer; (8) configure Cloud Monitoring alerts to notify when the service fails.
- Behavior: the MIG provides HA in depth: ways to react to failures at the application or VM level without manual intervention; a target size of one makes sure only one active instance runs and serves traffic. A failed VM is recreated automatically by the MIG; the external Application Load Balancer keeps the same IP address; template and image keep configuration identical. RPO is determined by the last snapshot (more frequent snapshots, smaller RPO). Persistent disks are zonal, so snapshots are required to re-create disks after a zonal failure; snapshots are also available across regions.
- Failover: if a VM fails the MIG recreates it in the same zone and the startup script creates a disk from the latest snapshot. A size-one MIG "doesn't recover if there's a zone failure": react to the Cloud Monitoring alert (or other monitoring) and manually create an instance group in another zone.
- Variation: regional persistent disks instead of zonal; no snapshot restore is needed in recovery, but it consumes twice as much storage (budget for it). The approach is dictated by budget and RTO and RPO values.

#### Warm: static site failover

- If Compute Engine instances fail, mitigate by having a Cloud Storage-based static site on standby; appropriate when the web application is mostly static. Primary app on Compute Engine instances in managed instance groups serving as backend services for an HTTPS load balancer.
- Building blocks: Compute Engine, Cloud Storage, Cloud Load Balancing, Cloud DNS.
- Setup: (1) create a VPC network; (2) create a custom image with the web service; (3) create an instance template; (4) configure a managed instance group; (5) configure health checks using Monitoring; (6) configure load balancing with the MIGs; (7) create a Cloud Storage-based static site. In production Cloud DNS points at the primary application and the static site sits dormant.
- Failover: configure Cloud DNS to point to the static website. When the Compute Engine application is running again, point Cloud DNS back to the load balancer fronting the instances. Alternatively use Persistent Disk Asynchronous Replication (block storage replication with low RPO and RTO for cross-region active-passive DR, managed at the infrastructure level).

#### Hot: HA web application

- A well-architected HA deployment. Building blocks: Compute Engine, Cloud Load Balancing, Cloud SQL. No failover steps need to be initiated; they occur automatically.
- Architecture: regional managed instance group (instances distributed across three zones in the example) with global load balancing and Cloud SQL. HA in depth: regional MIGs react to failures at the application, instance or zone level without manual intervention. For application-level recovery, configure HTTP health checks on the MIG; if a health check determines a service has failed on an instance, the group re-creates that instance.

## Options / Props

### Patterns by environment

| Production | Pattern | Recovery site resources | Failover |
| --- | --- | --- | --- |
| On premises | Cold | Minimal; custom images, Deployment Manager template, Cloud Storage backups | Create deployment from template, restore database backup and logs, test, repoint Cloud DNS |
| On premises | Warm standby | Always-running smallest database instance with replication; snapshots of reference web and application servers; reservations | Resize database, create servers from snapshots, test, repoint Cloud DNS |
| On premises | Hot | Both environments serve production traffic (regional MIGs, load balancing, weighted DNS) | No failover process; DNS health checks reroute; promote read replica if not automatic |
| Google Cloud | Cold | Single-instance MIG, snapshots, external Application Load Balancer | Automatic in-zone recreation; manual action for zone failure |
| Google Cloud | Warm | Cloud Storage-based static site on standby | Repoint Cloud DNS to the static site |
| Google Cloud | Hot | Regional MIG + global load balancing + Cloud SQL | Automatic |

### Workload examples

| Workload | Pattern | Reason given |
| --- | --- | --- |
| Batch processing | Warm | Not mission critical; tolerates interruptions; checkpoints; Spot / preemptible VMs |
| Ecommerce purchasing pipeline | Hot | Needs HA and minimal RTO |
| Ecommerce order notification email | Warm and cold | Can tolerate a few hours' delay |
| Video streaming | Hot throughout | HA and low latency are must-haves |

## Notes

- Source inconsistency: the source says "Create reservations to assure capacity for your web server and application servers as needed"; the Compute Engine documentation (https://docs.cloud.google.com/compute/docs/instances/reservations-overview, retrieved 2026-11-30) states that a reservation is billed at the on-demand rate for as long as it exists, whether or not VMs use it. Budget for the standing cost of reservations in a warm standby and delete reservations that are no longer needed. Reservations are covered by gcp-compute.
- Source: https://docs.cloud.google.com/architecture/dr-scenarios-for-applications (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Deployment Manager: "Support for Google Cloud Deployment Manager was discontinued on April 1, 2026." and "After June 30, 2027, you won't be able to use the Deployment Manager service" (https://docs.cloud.google.com/deployment-manager/docs/deprecations, retrieved 2026-11-30); Infrastructure Manager and Terraform are covered by gcp-iac.
- The source names Deployment Manager as the template tool in its cold and warm on-premises examples; the page is copied as written.
- Managed Service for Apache Spark was formerly Dataproc.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Failing back (return-to-production) sequences include steps that make the application unavailable until production restore finishes; the source's warning is kept above.
- The source links to "Patterns for scalable and resilient apps": see the scalable-and-resilient-apps page in the infrastructure-reliability category (https://docs.cloud.google.com/architecture/scalable-and-resilient-apps).
- Product-level setup belongs to gcp-compute, gcp-load-balancing, gcp-networking (Cloud DNS, Interconnect, VPN), gcp-storage, gcp-databases-relational and gcp-observability.

## Related

- [dr-scenarios-planning-guide.md](./dr-scenarios-planning-guide.md)
- [dr-scenarios-building-blocks.md](./dr-scenarios-building-blocks.md)
- [dr-scenarios-for-data.md](./dr-scenarios-for-data.md)
