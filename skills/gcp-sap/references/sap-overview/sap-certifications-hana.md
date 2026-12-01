---
source: https://docs.cloud.google.com/sap/docs/sap-certifications
---

# SAP HANA certification conditions by machine type

For each machine type certified for SAP HANA: the SAP HANA application type (OLAP / OLTP, scale-up / scale-out), the sizing method and the certified block storage.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/describe (gcloud 593.0.0 help):

```bash
gcloud compute machine-types describe MACHINE-TYPE \
    --zone=us-central1-f
```

## Options / Props

| Machine type | SAP HANA application type | Sizing method | Certified block storage | Notes |
| --- | --- | --- | --- | --- |
| `c3-standard-44` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-standard-44` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-44` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-44` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-88` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-88` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-176` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-176` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c3-highmem-192-metal` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c3-highmem-192-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c4-highmem-32` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-32` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-48` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-48` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-96` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-96` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-144` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c4-highmem-144` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c4-highmem-192` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-192` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `c4-highmem-288` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c4-highmem-288` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c4-highmem-288-metal` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `c4-highmem-288-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m1-megamem-96` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m1-megamem-96` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 16 nodes. |
| `m1-megamem-96` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m1-ultramem-40` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m1-ultramem-80` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m1-ultramem-160` | OLAP scale-up | Workload-based sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | Up to 2 TB RAM is supported with standard sizing.; Up to 4 TB RAM is supported with workload-based sizing. |
| `m1-ultramem-160` | OLAP scale-out | Workload-based sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | Certified up to 16 nodes.; Up to 2 TB RAM is supported with standard sizing per node |
| `m1-ultramem-160` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | Up to 4 TB RAM is supported. |
| `m2-megamem-416` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m2-megamem-416` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 16 nodes. |
| `m2-megamem-416` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | Certified up to 4 TB. |
| `m2-megamem-416` | OLTP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes.; Certification for OLTP scale-out includes SAP S/4HANA. For more information, see SAP Note 2408419. |
| `m2-ultramem-208` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m2-ultramem-416` | OLAP scale-up | Workload-based sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m2-ultramem-416` | OLAP scale-out | Workload-based sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 16 nodes. |
| `m2-ultramem-416` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | Up to 4 TB RAM is supported |
| `m2-ultramem-416` | OLTP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes.; Certification for OLTP scale-out includes SAP S/4HANA. For more information, see SAP Note 2408419. |
| `m2-hypermem-416` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m2-hypermem-416` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | Up to 4 TB RAM is supported. |
| `m2-hypermem-416` | OLTP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes.; Certification for OLTP scale-out includes SAP S/4HANA. For more information, see SAP Note 2408419. |
| `m3-ultramem-32` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-ultramem-64` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-ultramem-128` | OLAP scale-up | Workload-based sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-ultramem-128` | OLAP scale-out | Workload-based sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | Certified up to 8 nodes. |
| `m3-ultramem-128` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-megamem-64` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-megamem-64` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-megamem-128` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m3-megamem-128` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 16 nodes. |
| `m3-megamem-128` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `m4-megamem-28` | OLAP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-megamem-28` | OLTP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-megamem-56` | OLAP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-megamem-56` | OLTP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-megamem-112` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-megamem-112` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-megamem-224` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-megamem-224` | OLAP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `m4-megamem-224` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-ultramem-56` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced | — |
| `m4-ultramem-56` | OLTP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-ultramem-112` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-ultramem-112` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-ultramem-224` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-ultramem-224` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `m4-ultramem-224` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-hypermem-16` | OLAP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-hypermem-16` | OLTP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-hypermem-32` | OLAP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-hypermem-32` | OLTP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4-hypermem-64` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4-hypermem-64` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `m4-hypermem-64` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-28` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-28` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-56` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-56` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-112` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-112` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-224` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-megamem-224` | OLAP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `m4n-megamem-224` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-ultramem-56` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced | — |
| `m4n-ultramem-56` | OLTP scale-up | Standard sizing | Hyperdisk Balanced | — |
| `m4n-ultramem-112` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-ultramem-112` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-ultramem-224` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-ultramem-224` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `m4n-ultramem-224` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-hypermem-16` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-hypermem-16` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-hypermem-32` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-hypermem-32` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-hypermem-64` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `m4n-hypermem-64` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `m4n-hypermem-64` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-2064-48t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Available only for use with SAP workloads that SAP manages under the RISE with SAP program. |
| `x5-2064-48t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Available only for use with SAP workloads that SAP manages under the RISE with SAP program. |
| `x5-1376-32t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-1376-32t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-1376-24t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-1376-24t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-688-16t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-688-16t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-688-12t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x5-688-12t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-480-6t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-480-6t-metal` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `x4-480-6t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-480-8t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-480-8t-metal` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `x4-480-8t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-480-8t-metal` | OLTP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes. |
| `x4-960-12t-metal` | OLAP scale-up | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-960-12t-metal` | OLAP scale-out | Workload-based sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `x4-960-12t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-960-12t-metal` | OLTP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes. |
| `x4-960-16t-metal` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-960-16t-metal` | OLAP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `x4-960-16t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-960-16t-metal` | OLTP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes. |
| `x4-1440-24t-metal` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-1440-24t-metal` | OLAP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `x4-1440-24t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-1440-24t-metal` | OLTP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes. |
| `x4-1920-32t-metal` | OLAP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-1920-32t-metal` | OLAP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 8 nodes. |
| `x4-1920-32t-metal` | OLTP scale-up | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | — |
| `x4-1920-32t-metal` | OLTP scale-out | Standard sizing | Hyperdisk Balanced, Hyperdisk Extreme | Certified up to 4 nodes. |
| `n1-highmem-32` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n1-highmem-32` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk | Certified up to 16 nodes. |
| `n1-highmem-32` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n1-highmem-64` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n1-highmem-64` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk | Certified up to 16 nodes. |
| `n1-highmem-64` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n1-highmem-96` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n1-highmem-96` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk | Certified up to 16 nodes. |
| `n1-highmem-96` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n1-highmem-custom` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | vCPUs: Any number from 32 to 64 that is evenly divisible by 2.; Memory: 6.5 GB for each vCPU.; Certified CPU platform: Intel Broadwell. |
| `n1-highmem-custom` | OLAP scale-out | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk | Certified up to 16 nodes.; vCPUs: Any number from 32 to 64 that is evenly divisible by 2.; Memory: 6.5 GB for each vCPU.; Certified CPU platform: Intel Broadwell. |
| `n1-highmem-custom` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | vCPUs: Any number from 32 to 64 that is evenly divisible by 2.; Memory: 6.5 GB for each vCPU.; Certified CPU platform: Intel Broadwell. |
| `n2-highmem-32` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-32` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-48` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-48` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-64` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-64` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-80` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-80` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-96` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-96` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-128` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-128` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | — |
| `n2-highmem-custom` | OLAP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | vCPUs: Any number from 32 to 80 that is evenly divisible by 4.; Memory: Up to 8 GB per vCPU.; Hyperdisk Extreme is supported on 80-vCPU configurations. |
| `n2-highmem-custom` | OLTP scale-up | Standard sizing | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme, Google Cloud NetApp Volumes (Premium or Extreme service level) | vCPUs: Any number from 32 to 80 that is evenly divisible by 4.; Memory: Up to 8 GB per vCPU.; Hyperdisk Extreme is supported on 80-vCPU configurations. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-certifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). The source page shows this information only in an embedded interactive table; this page was generated from the JSON file that the table loads, https://docs.cloud.google.com/sap/docs/static/sap-certification-widget/sap_certification_data.json (retrieved 2026-12-01). Disk type and SAP solution names follow the labels in the table's own HTML (`pdssd` = SSD Persistent Disk, `pdb` = Balanced Persistent Disk, `pds` = Standard Persistent Disk, `hdb` = Hyperdisk Balanced, `hdx` = Hyperdisk Extreme, `gcnv` = Google Cloud NetApp Volumes (Premium or Extreme service level)).
- The certification data changes when SAP certifies new machine types; check the source page and [SAP Note 2456432](https://launchpad.support.sap.com/#/notes/2456432) before sizing a production system.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/describe (gcloud 593.0.0 help); it shows the vCPUs and memory of one machine type in one zone. Machine type availability differs by region and zone: https://docs.cloud.google.com/compute/docs/regions-zones#available.
- SAP HANA sizing and storage configuration are covered in the hana-planning category: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide.
- Machine families and machine type documentation are covered by the gcp-compute skill.

## Related

- [sap-certifications.md](./sap-certifications.md)
- [sap-certifications-general-purpose.md](./sap-certifications-general-purpose.md)
- [sap-certifications-compute-memory.md](./sap-certifications-compute-memory.md)
