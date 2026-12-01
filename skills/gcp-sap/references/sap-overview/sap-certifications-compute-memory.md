---
source: https://docs.cloud.google.com/sap/docs/sap-certifications
---

# SAP-certified Compute Engine machine types: compute- and memory-optimized

Compute Engine compute-optimized (C2, C2D) and memory-optimized (M1, M2, M3, M4, M4N, X4, X5) machine types that SAP has certified, with the certified SAP solutions, CPU platforms and supported disk types.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/describe (gcloud 593.0.0 help):

```bash
gcloud compute machine-types describe MACHINE-TYPE \
    --zone=us-central1-f
```

## Options / Props

| Machine type | Family | Series | vCPUs | Memory (GB) | CPU platforms | Certified SAP solutions | Supported disk types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `m1-megamem-96` | Memory-optimized | M1 | 96 | 1433 | Intel Skylake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m1-ultramem-40` | Memory-optimized | M1 | 40 | 961 | Intel Broadwell | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `m1-ultramem-80` | Memory-optimized | M1 | 80 | 1922 | Intel Broadwell | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m1-ultramem-160` | Memory-optimized | M1 | 160 | 3844 | Intel Broadwell | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m2-megamem-416` | Memory-optimized | M2 | 416 | 5888 | Intel Cascade Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m2-ultramem-208` | Memory-optimized | M2 | 208 | 5888 | Intel Cascade Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m2-ultramem-416` | Memory-optimized | M2 | 416 | 11776 | Intel Cascade Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m2-hypermem-416` | Memory-optimized | M2 | 416 | 8832 | Intel Cascade Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m3-ultramem-32` | Memory-optimized | M3 | 32 | 976 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `m3-ultramem-64` | Memory-optimized | M3 | 64 | 1952 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m3-ultramem-128` | Memory-optimized | M3 | 128 | 3904 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m3-megamem-64` | Memory-optimized | M3 | 64 | 976 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m3-megamem-128` | Memory-optimized | M3 | 128 | 1952 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `m4-megamem-28` | Memory-optimized | M4 | 28 | 372 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `m4-megamem-56` | Memory-optimized | M4 | 56 | 744 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `m4-megamem-112` | Memory-optimized | M4 | 112 | 1488 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4-megamem-224` | Memory-optimized | M4 | 224 | 2976 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4-ultramem-56` | Memory-optimized | M4 | 56 | 1488 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `m4-ultramem-112` | Memory-optimized | M4 | 112 | 2976 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4-ultramem-224` | Memory-optimized | M4 | 224 | 5952 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4-hypermem-16` | Memory-optimized | M4 | 16 | 248 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `m4-hypermem-32` | Memory-optimized | M4 | 32 | 496 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `m4-hypermem-64` | Memory-optimized | M4 | 64 | 992 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-megamem-28` | Memory-optimized | M4N | 28 | 372 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-megamem-56` | Memory-optimized | M4N | 56 | 744 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-megamem-112` | Memory-optimized | M4N | 112 | 1488 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-megamem-224` | Memory-optimized | M4N | 224 | 2976 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-ultramem-56` | Memory-optimized | M4N | 56 | 1488 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `m4n-ultramem-112` | Memory-optimized | M4N | 112 | 2976 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-ultramem-224` | Memory-optimized | M4N | 224 | 5952 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-hypermem-16` | Memory-optimized | M4N | 16 | 248 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-hypermem-32` | Memory-optimized | M4N | 32 | 496 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `m4n-hypermem-64` | Memory-optimized | M4N | 64 | 992 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x5-2064-48t-metal` | Memory-optimized | X5 | 2064 | 49152 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x5-1376-32t-metal` | Memory-optimized | X5 | 1376 | 32768 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x5-1376-24t-metal` | Memory-optimized | X5 | 1376 | 24576 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x5-688-16t-metal` | Memory-optimized | X5 | 688 | 16384 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x5-688-12t-metal` | Memory-optimized | X5 | 688 | 12288 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x4-480-6t-metal` | Memory-optimized | X4 | 480 | 6144 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x4-480-8t-metal` | Memory-optimized | X4 | 480 | 8192 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x4-960-12t-metal` | Memory-optimized | X4 | 960 | 12288 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x4-960-16t-metal` | Memory-optimized | X4 | 960 | 16384 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x4-1440-24t-metal` | Memory-optimized | X4 | 1440 | 24576 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `x4-1920-32t-metal` | Memory-optimized | X4 | 1920 | 32768 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c2-standard-4` | Compute-optimized | C2 | 4 | 16 | Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2-standard-8` | Compute-optimized | C2 | 8 | 32 | Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2-standard-16` | Compute-optimized | C2 | 16 | 64 | Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2-standard-30` | Compute-optimized | C2 | 30 | 120 | Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2-standard-60` | Compute-optimized | C2 | 60 | 240 | Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-2` | Compute-optimized | C2D | 2 | 16 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-4` | Compute-optimized | C2D | 4 | 32 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-8` | Compute-optimized | C2D | 8 | 64 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-16` | Compute-optimized | C2D | 16 | 128 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-32` | Compute-optimized | C2D | 32 | 256 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-56` | Compute-optimized | C2D | 56 | 448 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-highmem-112` | Compute-optimized | C2D | 112 | 896 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-2` | Compute-optimized | C2D | 2 | 8 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-4` | Compute-optimized | C2D | 4 | 16 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-8` | Compute-optimized | C2D | 8 | 32 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-16` | Compute-optimized | C2D | 16 | 64 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-32` | Compute-optimized | C2D | 32 | 128 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-56` | Compute-optimized | C2D | 56 | 224 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `c2d-standard-112` | Compute-optimized | C2D | 112 | 448 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-certifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). The source page shows this information only in an embedded interactive table; this page was generated from the JSON file that the table loads, https://docs.cloud.google.com/sap/docs/static/sap-certification-widget/sap_certification_data.json (retrieved 2026-12-01). Disk type and SAP solution names follow the labels in the table's own HTML (`pdssd` = SSD Persistent Disk, `pdb` = Balanced Persistent Disk, `pds` = Standard Persistent Disk, `hdb` = Hyperdisk Balanced, `hdx` = Hyperdisk Extreme, `gcnv` = Google Cloud NetApp Volumes (Premium or Extreme service level)).
- The certification data changes when SAP certifies new machine types; check the source page and [SAP Note 2456432](https://launchpad.support.sap.com/#/notes/2456432) before sizing a production system.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/describe (gcloud 593.0.0 help); it shows the vCPUs and memory of one machine type in one zone. Machine type availability differs by region and zone: https://docs.cloud.google.com/compute/docs/regions-zones#available.
- Machine families and machine type documentation are covered by the gcp-compute skill.

## Related

- [sap-certifications.md](./sap-certifications.md)
- [sap-certifications-general-purpose.md](./sap-certifications-general-purpose.md)
- [sap-certifications-hana.md](./sap-certifications-hana.md)
