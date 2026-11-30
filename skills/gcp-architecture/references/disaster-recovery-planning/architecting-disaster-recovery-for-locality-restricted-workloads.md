---
source: https://docs.cloud.google.com/architecture/architecting-disaster-recovery-for-locality-restricted-workloads
---

# Architecting disaster recovery for locality-restricted workloads

How to architect DR when location-specific requirements apply (typically regulated industries): locality terminology, questions to define requirements, and Google Cloud products and mitigations (organization policies, encryption, storage, managed databases, Compute Engine, hybrid options, VPC Service Controls).

## Signature / Usage

### Requirements this page addresses

One or more of the following apply:

- Data at rest must be restricted to a specified location.
- Data must be processed in the location where it resides.
- Workloads are accessible only from predefined locations.
- Data must be encrypted by using keys that the customer manages.
- If using cloud services, each cloud service must provide a minimum of two locations that are redundant to each other (example: Cloud Computing Compliance Criteria Catalogue (C5)).

### Terminology

- Regions (for example London `europe-west2`, Oregon `us-west1`); some products group multiple regions into a multi-region location used like a region. Regions are divided into zones where resources such as VMs, Kubernetes clusters or Cloud SQL databases are deployed.
- Multi-regional resources are redundant and distributed in and across regions, resilient to the failure of a single region. Regional resources are redundantly deployed across zones in a region, resilient to a zone failure. Zonal resources operate in a single zone; if the zone is unavailable they are unavailable until service is restored. "Consider a zone as a single-failure domain" and architect to mitigate a single zone becoming unavailable. Some resources and products that are multi-regional by default can also be restricted to a region.

### Planning for DR for locality-restricted workloads

- The approach to designing your application depends on the type of workload and the locality requirements you must meet. Also consider why you must meet those requirements, because what you decide directly influences your DR architecture. Start by reading the Google Cloud disaster recovery planning guide.

### Define your locality requirements

- Where is the data at rest? It dictates which services you can use and the HA and DR methods to reach your RTO/RPO values; use the Cloud locations page to determine which products are in scope.
- Can you use encryption techniques to mitigate the requirement? If you can mitigate by using Cloud External Key Manager and Cloud Key Management Service, you can use multi-regional and dual-regional services and standard HA/DR techniques from the data scenarios page.
- Can data be processed outside of where it rests? Products such as Google Distributed Cloud can create a hybrid environment, or use product-specific controls such as load-balancing Compute Engine instances across multiple zones in a region. Use the Organization policy Resource Location constraint to restrict where resources can be deployed. If processing may occur elsewhere, design the "processing" parts with the building blocks and application scenarios guidance. Configure a VPC Service Controls perimeter to control who can access the data and restrict which resources can process it.
- Can you use more than one region? If so, many techniques in the DR series apply; check multi-region and region constraints per product.
- Do you need to restrict who can access your application? Identity-Aware Proxy (IAP) verifies identity and then determines whether that user may access an application; the Organization policy domain-restricted sharing constraint defines allowed Cloud Identity or Google Workspace IDs in IAM policies. Also use product-specific locality controls (for example create Cloud Storage buckets in specified regions).

### Identify the services that you can use

- Identify which services can be used given locality and regional granularity requirements, and which products can be restricted to what region and with what controls.

### Identify the regional granularity for your application and data

- Questions: Can you use multi-regional services (highly available, resilient architectures)? Does access have location restrictions (Google Cloud Armor for IP and geo-based constraints; VPC Service Controls for context-based perimeter security)? Is data at rest restricted to a specific region (ensure managed services can be configured accordingly, for example BigQuery locality restrictions dictate where datasets are stored and backed up)? What regions must you restrict to (some products have no regional restrictions; validate via Cloud locations and product pages and any mitigating features)?

### Meeting locality restrictions using Google Cloud products

- Features and mitigating techniques for using Google Cloud products as part of your DR strategy for locality-restricted workloads; read together with the Disaster recovery building blocks page.

### Organization policies

- Organization Policy Service gives centralized control across the resource hierarchy. Constraints to consider:
  - Domain-restricted sharing: by default all user identities can be added to IAM policies; the `allowed_values` list must specify one or more Cloud Identity or Google Workspace customer identities; if active, only identities in the allowed list can be added.
  - Location-restricted resources: the set of locations where location-based resources can be created. Policies can allow or deny multi-regions such as Asia and Europe, regions such as `us-east1` or `europe-west1`, or individual zones such as `europe-west1-b`.

### Encryption

- If requirements concern who can access data, encryption may be applicable. By using external key management systems to manage keys that you supply outside of Google Cloud, you might be able to deploy a multi-region architecture to meet locality requirements; without the keys the data cannot be decrypted.
- Cloud External Key Manager (Cloud EKM): encrypt data in BigQuery and Compute Engine with keys stored and managed in a third-party key management system outside Google's infrastructure.
- Customer-supplied encryption keys (CSEK): with Cloud Storage and Compute Engine; Google uses your key to protect Google-generated keys. Google does not permanently store your key; you provide it for each operation and it is purged from Google's servers after the operation.
- When managing your own key infrastructure, consider latency and reliability, and implement HA and recovery processes for the external key manager. You must also understand your RTO requirements. The keys are integral to writing the data, so RPO isn't the critical concern because no data can be safely written without the keys. The real concern is RTO because without your keys you cannot unencrypt or safely write data.

### Storage

- Ensure data at rest is in the required region.
- Cloud Storage: create buckets that meet locality restrictions. Consider whether redundancy across regions is a requirement: objects in multi-regions and dual-regions are stored in at least two geographically separate areas regardless of storage class. Dual-regions use a pair of regions you choose; multi-regions use any combination of data centers in the multi-region, which might include data centers not explicitly listed as available regions. Synchronization between buckets is asynchronous. For high confidence that data was written to an alternative region to meet RTO and RPO, use two single-region buckets and either dual-write the object or write to one bucket and have Cloud Storage copy it to the second.
- Single-region mitigation when using Cloud Storage: if requirements restrict you to a single region you cannot build a geographically redundant architecture on Google Cloud alone. Consider: a multi-cloud or hybrid strategy (another cloud or on-premises solution in the same geographic area; store copies in Cloud Storage buckets on premises or use Cloud Storage as the backup target) - ensure distance requirements are met; for AWS use the Cloud Storage interoperability guide to configure access to Amazon S3; for other clouds and on premises consider open source such as minIO and Ceph as an on-premises object store; consider Managed Service for Apache Airflow with `gcloud storage` to transfer data from an on-premises object store to Cloud Storage; use the Transfer service for on-premises data. Or implement encryption techniques, if your locality requirements permit, then use multi-region or dual-region buckets.
- Filestore: managed file storage deployable in regions and zones according to locality requirements.

### Managed databases

Consider locality restrictions of each managed database service in addition to the data scenarios page methods:

- Bigtable: zonal locations in a region; production instances have a minimum of two clusters, in unique zones. Replication between clusters is automatically managed by Google, creating a separate, independent copy in each zone where the instance has a cluster, and lets incoming traffic fail over to another cluster in the same instance.
- BigQuery: dataset locations can be regional or multi-regional. To be resilient to a regional disaster, back up data to another geographic location. For multi-regions, "we recommend that you avoid backing up to regions within the scope of the multi-region" (selecting the EU multi-region excludes Zürich and London from the multi-region configuration). See the "Loss of region" scenario in the BigQuery reliability documentation.
- Firestore: multi-region location (multi-zone and multi-region replicated; select if locality permits to maximize availability and durability; withstands loss of entire regions without data loss) or regional location (multi-zone replicated).
- Cloud SQL: HA instance (regional instance) is located in a primary and secondary zone in the configured region, a primary and a standby; understand the typical failover time. If requirements permit, configure cross-region replicas: in a disaster the read replica in a different region can be promoted; because read replicas can be configured for HA in advance, no additional HA changes are needed after promotion; replicas can have their own cross-region replicas for immediate protection after promotion.
- Spanner: regional or multi-region. A regional configuration maintains three read-write replicas, each in a different zone, each holding a full copy; a single-zone failure leaves the database available. Multi-region: two read-write regions and one witness region with a witness replica; "validate that the locations of all the regions meet your locality restriction requirements".

### Compute Engine

- Resources are global, regional or zonal. VM instances and zonal persistent disks are zonal; static external IP addresses are regional. Regional resources can be used by any resource in the region; zonal resources only by resources in the same zone. Different zones in a region isolate resources from most physical infrastructure and infrastructure software-service failures; different regions provide an even higher degree of failure independence.

### Using on-premises or another cloud as a production site

- If the Google Cloud region prevents dual or multi-region combinations, consider your own data center or another cloud as the production or failover site (see the on-premises DR architectures in the applications scenarios page).
- Google Kubernetes Engine (GKE): with GKE, Google Distributed Cloud and GKE attached clusters you can run container workloads anywhere with a consistent operating model; run production GKE clusters on premises and fail over to GKE in Google Cloud. Cluster types: single-zone (single control plane in one zone); multi-zonal (single control plane replica in one zone, nodes in multiple zones); regional (control plane and nodes replicated across multiple zones in a single region, for example three zones for `us-east1`). Regional clusters are the most resilient to zonal outages.
- Google Cloud VMware Engine: run VMware workloads in the cloud so DR runs on the same virtualization solution as on premises; select the region that meets locality requirements.
- Networking: when DR moves data from on premises or another cloud to Google Cloud, address the networking strategy (see the data transfer pattern in the building blocks page).
- VPC Service Controls: ensure production security controls extend to the failover environment; define a security perimeter from on-premises networks to Google Cloud projects; context-aware access with granular policies based on attributes such as user identity and IP address.

## Options / Props

### Locality question to mitigation

| Question | Options named in the source |
| --- | --- |
| Where is data at rest? | Cloud locations page to determine products in scope |
| Can encryption mitigate? | Cloud External Key Manager and Cloud Key Management Service; then multi-regional and dual-regional services |
| Can data be processed elsewhere? | Google Distributed Cloud; multi-zone load balancing; Resource Location constraint; VPC Service Controls perimeter |
| Can you use more than one region? | DR series techniques; check product multi-region and region constraints |
| Restrict who accesses the application? | IAP; domain-restricted sharing constraint; product-specific locality controls |
| Does access to your application have location restrictions? | Google Cloud Armor (IP and geo-based constraints); VPC Service Controls (context-based perimeter security) |

### Managed database locality

| Product | Locality configuration |
| --- | --- |
| Bigtable | Zonal; production instances have a minimum of two clusters, which must be in unique zones; automatic replication |
| BigQuery | Regional or multi-regional dataset; back up outside the multi-region's scope |
| Firestore | Multi-region (survives region loss without data loss) or regional (multi-zone) |
| Cloud SQL | HA regional instance (primary + standby in two zones); cross-region replicas |
| Spanner | Regional: three read-write replicas in different zones; multi-region: two read-write regions + one witness region |

### GKE cluster types

| Type | Control plane | Nodes |
| --- | --- | --- |
| Single-zone | Single control plane in one zone | Same zone |
| Multi-zonal | Single replica in a single zone | Multiple zones |
| Regional | Replicated across multiple zones in a region | Multiple zones; most resilient to zonal outages |

## Notes

- Source: https://docs.cloud.google.com/architecture/architecting-disaster-recovery-for-locality-restricted-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source mentions the whitepaper "Data residency, operational transparency, and privacy for European customers on Google Cloud" (PDF): https://services.google.com/fh/files/misc/googlecloud_european_commitments_whitepaper.pdf
- Source inconsistency: the source says "Production instances have a minimum of two clusters, which must be in unique zones in the region"; the Bigtable documentation (https://docs.cloud.google.com/bigtable/docs/instances-clusters-nodes, retrieved 2026-11-30) states that a single-cluster instance is allowed and does not replicate, and that replication starts automatically when a second cluster is added. For disaster recovery, do not assume every instance is replicated; configure two or more clusters in different zones explicitly. Bigtable is covered by gcp-databases-nosql.
- Source inconsistency: the source says "you might be able to deploy a multi-region architecture" when keys are managed externally; the Cloud EKM documentation (https://docs.cloud.google.com/kms/docs/ekm, retrieved 2026-11-30) states that Cloud EKM over a VPC is not available in multi-regional locations, that Cloud EKM over the internet is available in most Cloud KMS locations, and that some locations (including `global` and `nam-eur-asia1`) have no Cloud EKM. Check the key location against the Cloud EKM availability before choosing a multi-region design. Cloud EKM is covered by gcp-security.
- Source inconsistency: the source says "RPO isn't the critical concern"; the Cloud EKM documentation (https://docs.cloud.google.com/kms/docs/ekm, retrieved 2026-11-30) states that both the Cloud EKM key version and the external key are needed for every encrypt and decrypt, that data cannot be recovered if access to either is lost, and that a database can be deleted automatically when its key stays unavailable for an extended period. Do not treat key loss as only an availability (RTO) problem; plan for data loss as well. Cloud EKM is covered by gcp-security.
- Customer-supplied encryption keys: the Cloud KMS documentation (https://docs.cloud.google.com/kms/docs/key-management-service, retrieved 2026-11-30) states that CSEK for Compute Engine is deprecated.
- Source inconsistency: the source says "to restrict where resources can be deployed"; the organization policy documentation (https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations, retrieved 2026-11-30) states that the resource locations constraint applies only to newly created resources, does not affect global resources, is not enforced on sub-resource creation for some services such as Cloud Storage and Dataproc, and is not a data residency commitment. Do not assume the constraint relocates existing resources or guarantees where data is processed. Organization policies are covered by gcp-foundation.
- Source inconsistency: the source says "two read-write regions and one witness region"; the Spanner documentation (https://docs.cloud.google.com/spanner/docs/instance-configurations, retrieved 2026-11-30) states that dual-region configurations use three replicas per region (two read-write plus one witness) with no separate witness region, and that `asia2` has a third read-write region instead of a witness region. Check the exact configuration before assuming the two-plus-witness layout. Spanner is covered by gcp-databases-relational.
- Source inconsistency: the source says the read replica in a different region "can be promoted"; the Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/intro-to-cloud-sql-disaster-recovery, retrieved 2026-11-30) states that replication is asynchronous, so the RPO of a cross-region failover is likely non-zero. Do not assume promotion is lossless. Cloud SQL is covered by gcp-databases-relational.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level setup belongs to gcp-foundation (organization policies, IAM), gcp-security (Cloud KMS / EKM, VPC Service Controls, IAP, Cloud Armor), gcp-storage, gcp-databases-relational, gcp-databases-nosql, gcp-bigquery and gcp-gke.

## Related

- [dr-scenarios-planning-guide.md](./dr-scenarios-planning-guide.md)
- [dr-scenarios-for-data.md](./dr-scenarios-for-data.md)
- [dr-scenarios-for-applications.md](./dr-scenarios-for-applications.md)
- [dr-scenarios-building-blocks.md](./dr-scenarios-building-blocks.md)
