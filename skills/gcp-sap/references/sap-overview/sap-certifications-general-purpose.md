---
source: https://docs.cloud.google.com/sap/docs/sap-certifications
---

# SAP-certified Compute Engine machine types: general-purpose

Compute Engine general-purpose machine types (C3, C3D, C4, C4D, N1, N2, N2D and T2D series) that SAP has certified, with the certified SAP solutions, CPU platforms and supported disk types. For custom machine types the vCPU and memory columns show the certified range.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/describe (gcloud 593.0.0 help):

```bash
gcloud compute machine-types describe MACHINE-TYPE \
    --zone=us-central1-f
```

## Options / Props

| Machine type | Family | Series | vCPUs | Memory (GB) | CPU platforms | Certified SAP solutions | Supported disk types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `c3-standard-4` | General-purpose | C3 | 4 | 16 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-standard-8` | General-purpose | C3 | 8 | 32 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-standard-22` | General-purpose | C3 | 22 | 88 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-standard-44` | General-purpose | C3 | 44 | 176 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-standard-88` | General-purpose | C3 | 88 | 352 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3-standard-176` | General-purpose | C3 | 176 | 704 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3-standard-192-metal` | General-purpose | C3 | 192 | 768 | Intel Sapphire Rapids | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c3-highmem-4` | General-purpose | C3 | 4 | 32 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-highmem-8` | General-purpose | C3 | 8 | 64 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-highmem-22` | General-purpose | C3 | 22 | 176 | Intel Sapphire Rapids | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-highmem-44` | General-purpose | C3 | 44 | 352 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3-highmem-88` | General-purpose | C3 | 88 | 704 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3-highmem-176` | General-purpose | C3 | 176 | 1408 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3-highmem-192-metal` | General-purpose | C3 | 192 | 1536 | Intel Sapphire Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-highmem-2` | General-purpose | C4 | 2 | 15 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-highmem-4` | General-purpose | C4 | 4 | 31 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-highmem-8` | General-purpose | C4 | 8 | 62 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-highmem-16` | General-purpose | C4 | 16 | 124 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-highmem-32` | General-purpose | C4 | 32 | 248 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `c4-highmem-48` | General-purpose | C4 | 48 | 372 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced |
| `c4-highmem-96` | General-purpose | C4 | 96 | 744 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-highmem-144` | General-purpose | C4 | 144 | 1116 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-highmem-192` | General-purpose | C4 | 192 | 1488 | Intel Emerald Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-highmem-288` | General-purpose | C4 | 288 | 2232 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-highmem-288-metal` | General-purpose | C4 | 288 | 2232 | Intel Granite Rapids | SAP HANA, SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-standard-2` | General-purpose | C4 | 2 | 7 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-standard-4` | General-purpose | C4 | 4 | 15 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-standard-8` | General-purpose | C4 | 8 | 30 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-standard-16` | General-purpose | C4 | 16 | 60 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-standard-32` | General-purpose | C4 | 32 | 120 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-standard-48` | General-purpose | C4 | 48 | 180 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced |
| `c4-standard-96` | General-purpose | C4 | 96 | 360 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-standard-144` | General-purpose | C4 | 144 | 540 | Intel Granite Rapids | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-standard-192` | General-purpose | C4 | 192 | 720 | Intel Emerald Rapids | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-standard-288` | General-purpose | C4 | 288 | 1080 | Intel Granite Rapids | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4-standard-288-metal` | General-purpose | C4 | 288 | 1080 | Intel Granite Rapids | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-highmem-2` | General-purpose | C4D | 2 | 15 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-highmem-4` | General-purpose | C4D | 4 | 31 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-highmem-8` | General-purpose | C4D | 8 | 63 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-highmem-16` | General-purpose | C4D | 16 | 126 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-highmem-32` | General-purpose | C4D | 32 | 252 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-highmem-48` | General-purpose | C4D | 48 | 378 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-highmem-64` | General-purpose | C4D | 64 | 504 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-highmem-96` | General-purpose | C4D | 96 | 756 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-highmem-192` | General-purpose | C4D | 192 | 1512 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-highmem-384` | General-purpose | C4D | 384 | 3024 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-highmem-384-metal` | General-purpose | C4D | 384 | 3072 | AMD EPYC Turin | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk |
| `c4d-standard-2` | General-purpose | C4D | 2 | 7 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-standard-4` | General-purpose | C4D | 4 | 15 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-standard-8` | General-purpose | C4D | 8 | 31 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-standard-16` | General-purpose | C4D | 16 | 62 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-standard-32` | General-purpose | C4D | 32 | 124 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-standard-48` | General-purpose | C4D | 48 | 186 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced |
| `c4d-standard-64` | General-purpose | C4D | 64 | 248 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-standard-96` | General-purpose | C4D | 96 | 372 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-standard-192` | General-purpose | C4D | 192 | 744 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-standard-384` | General-purpose | C4D | 384 | 1488 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c4d-standard-384-metal` | General-purpose | C4D | 384 | 1536 | AMD EPYC Turin | SAP NetWeaver | Hyperdisk Balanced, Hyperdisk Extreme |
| `c3d-highmem-4` | General-purpose | C3D | 4 | 32 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-highmem-8` | General-purpose | C3D | 8 | 64 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-highmem-16` | General-purpose | C3D | 16 | 128 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-highmem-30` | General-purpose | C3D | 30 | 240 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-highmem-60` | General-purpose | C3D | 60 | 480 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3d-highmem-90` | General-purpose | C3D | 90 | 720 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3d-highmem-180` | General-purpose | C3D | 180 | 1440 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3d-standard-4` | General-purpose | C3D | 4 | 16 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-standard-8` | General-purpose | C3D | 8 | 32 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-standard-16` | General-purpose | C3D | 16 | 64 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-standard-30` | General-purpose | C3D | 30 | 120 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced |
| `c3d-standard-60` | General-purpose | C3D | 60 | 240 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3d-standard-90` | General-purpose | C3D | 90 | 360 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `c3d-standard-180` | General-purpose | C3D | 180 | 720 | AMD EPYC Genoa | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Hyperdisk Balanced, Hyperdisk Extreme |
| `n2d-highmem-2` | General-purpose | N2D | 2 | 16 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-4` | General-purpose | N2D | 4 | 32 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-8` | General-purpose | N2D | 8 | 64 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-16` | General-purpose | N2D | 16 | 128 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-32` | General-purpose | N2D | 32 | 256 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-48` | General-purpose | N2D | 48 | 384 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-64` | General-purpose | N2D | 64 | 512 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-80` | General-purpose | N2D | 80 | 640 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-96` | General-purpose | N2D | 96 | 768 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-highmem-custom` | General-purpose | N2D | 2–32 | 16–256 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-2` | General-purpose | N2D | 2 | 8 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-4` | General-purpose | N2D | 4 | 16 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-8` | General-purpose | N2D | 8 | 32 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-16` | General-purpose | N2D | 16 | 64 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-32` | General-purpose | N2D | 32 | 128 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-48` | General-purpose | N2D | 48 | 192 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-64` | General-purpose | N2D | 64 | 256 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-80` | General-purpose | N2D | 80 | 320 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-96` | General-purpose | N2D | 96 | 384 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-128` | General-purpose | N2D | 128 | 512 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-224` | General-purpose | N2D | 224 | 896 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2d-standard-custom` | General-purpose | N2D | 2–32 | 8–128 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-2` | General-purpose | T2D | 2 | 8 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-4` | General-purpose | T2D | 4 | 16 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-8` | General-purpose | T2D | 8 | 32 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-16` | General-purpose | T2D | 16 | 64 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-32` | General-purpose | T2D | 32 | 128 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-48` | General-purpose | T2D | 48 | 192 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `t2d-standard-60` | General-purpose | T2D | 60 | 240 | AMD EPYC Milan | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-2` | General-purpose | N1 | 2 | 13 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-4` | General-purpose | N1 | 4 | 26 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-8` | General-purpose | N1 | 8 | 52 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-16` | General-purpose | N1 | 16 | 104 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-32` | General-purpose | N1 | 32 | 208 | Intel Broadwell | SAP HANA, SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-64` | General-purpose | N1 | 64 | 416 | Intel Broadwell | SAP HANA, SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-96` | General-purpose | N1 | 96 | 624 | Intel Skylake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-highmem-custom` | General-purpose | N1 | 1–96 | 6.5–624 | Intel Skylake, Intel Broadwell | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-standard-8` | General-purpose | N1 | 8 | 30 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-standard-16` | General-purpose | N1 | 16 | 60 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-standard-32` | General-purpose | N1 | 32 | 120 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-standard-64` | General-purpose | N1 | 64 | 240 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-standard-96` | General-purpose | N1 | 96 | 360 | Intel Skylake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n1-standard-custom` | General-purpose | N1 | 1–96 | 3.75–360 | Intel Skylake, Intel Broadwell | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-2` | General-purpose | N2 | 2 | 16 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-4` | General-purpose | N2 | 4 | 32 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-8` | General-purpose | N2 | 8 | 64 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-16` | General-purpose | N2 | 16 | 128 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-32` | General-purpose | N2 | 32 | 256 | Intel Ice Lake, Intel Cascade Lake | SAP HANA, SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-48` | General-purpose | N2 | 48 | 384 | Intel Ice Lake, Intel Cascade Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-64` | General-purpose | N2 | 64 | 512 | Intel Ice Lake, Intel Cascade Lake | SAP HANA, SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-highmem-80` | General-purpose | N2 | 80 | 640 | Intel Ice Lake, Intel Cascade Lake | SAP HANA, SAP NetWeaver, SAP Business One with SAP HANA | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-highmem-96` | General-purpose | N2 | 96 | 768 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-highmem-128` | General-purpose | N2 | 128 | 864 | Intel Ice Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-highmem-custom` | General-purpose | N2 | 2–80 | 16–640 | Intel Cascade Lake | SAP HANA, SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-standard-2` | General-purpose | N2 | 2 | 8 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-4` | General-purpose | N2 | 4 | 16 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-8` | General-purpose | N2 | 8 | 32 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-16` | General-purpose | N2 | 16 | 64 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-32` | General-purpose | N2 | 32 | 128 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-48` | General-purpose | N2 | 48 | 192 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-64` | General-purpose | N2 | 64 | 256 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk |
| `n2-standard-80` | General-purpose | N2 | 80 | 320 | Intel Ice Lake, Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-standard-96` | General-purpose | N2 | 96 | 384 | Intel Ice Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-standard-128` | General-purpose | N2 | 128 | 512 | Intel Ice Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |
| `n2-standard-custom` | General-purpose | N2 | 2–80 | 8–320 | Intel Cascade Lake | SAP NetWeaver | SSD Persistent Disk, Balanced Persistent Disk, Standard Persistent Disk, Hyperdisk Extreme |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-certifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). The source page shows this information only in an embedded interactive table; this page was generated from the JSON file that the table loads, https://docs.cloud.google.com/sap/docs/static/sap-certification-widget/sap_certification_data.json (retrieved 2026-12-01). Disk type and SAP solution names follow the labels in the table's own HTML (`pdssd` = SSD Persistent Disk, `pdb` = Balanced Persistent Disk, `pds` = Standard Persistent Disk, `hdb` = Hyperdisk Balanced, `hdx` = Hyperdisk Extreme, `gcnv` = Google Cloud NetApp Volumes (Premium or Extreme service level)).
- The certification data changes when SAP certifies new machine types; check the source page and [SAP Note 2456432](https://launchpad.support.sap.com/#/notes/2456432) before sizing a production system.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/describe (gcloud 593.0.0 help); it shows the vCPUs and memory of one machine type in one zone. Machine type availability differs by region and zone: https://docs.cloud.google.com/compute/docs/regions-zones#available.
- Custom machine type condition: `n2d-highmem-custom` (SAP NetWeaver): vCPUs: 2, or any even number up to 32 that is divisible by 4.
- Custom machine type condition: `n2d-highmem-custom` (SAP NetWeaver): Memory: 8.0 GB per vCPU.
- Custom machine type condition: `n2d-highmem-custom` (SAP NetWeaver): Because the capacity (SAPS) of a custom compute instance isn't predetermined, SAP can't guarantee that a configured custom compute instance is suitable to run SAP Business Suite workloads without first reviewing the configuration. For more information, see SAP note 2456432.
- Custom machine type condition: `n2d-standard-custom` (SAP NetWeaver): vCPUs: 2, or any even number up to 32 that is divisible by 4.
- Custom machine type condition: `n2d-standard-custom` (SAP NetWeaver): Memory: 4.0 GB per vCPU.
- Custom machine type condition: `n2d-standard-custom` (SAP NetWeaver): Because the capacity (SAPS) of a custom compute instance isn't predetermined, SAP can't guarantee that a configured custom compute instance is suitable to run SAP Business Suite workloads without first reviewing the configuration. For more information, see SAP note 2456432.
- Custom machine type condition: `n1-highmem-custom` (SAP NetWeaver): vCPUs: 1 or any even number up to 96.
- Custom machine type condition: `n1-highmem-custom` (SAP NetWeaver): Memory: 6.5 GB or more per vCPU.
- Custom machine type condition: `n1-highmem-custom` (SAP NetWeaver): Because the capacity (SAPS) of a custom compute instance isn't predetermined, SAP can't guarantee that a configured custom compute instance is suitable to run SAP Business Suite workloads without first reviewing the configuration. For more information, see SAP note 2456432.
- Custom machine type condition: `n1-highmem-custom` (SAP HANA): vCPUs 32–64, memory (GB) 208–416, CPU platforms Intel Broadwell
- Custom machine type condition: `n1-standard-custom` (SAP NetWeaver): vCPUs: 1 or any even number up to 96.
- Custom machine type condition: `n1-standard-custom` (SAP NetWeaver): Memory: 3.75 GB or more per vCPU.
- Custom machine type condition: `n1-standard-custom` (SAP NetWeaver): Because the capacity (SAPS) of a custom compute instance isn't predetermined, SAP can't guarantee that a configured custom compute instance is suitable to run SAP Business Suite workloads without first reviewing the configuration. For more information, see SAP note 2456432.
- Custom machine type condition: `n2-highmem-custom` (SAP NetWeaver): vCPUs: Any even number up to 32. From 32 to 80, the number of vCPUs must be divisible by 4.
- Custom machine type condition: `n2-highmem-custom` (SAP NetWeaver): Memory: 8.0 GB or more per vCPU.
- Custom machine type condition: `n2-highmem-custom` (SAP NetWeaver): Because the capacity (SAPS) of a custom compute instance isn't predetermined, SAP can't guarantee that a configured custom compute instance is suitable to run SAP Business Suite workloads without first reviewing the configuration. For more information, see SAP note 2456432.
- Custom machine type condition: `n2-highmem-custom` (SAP HANA): vCPUs 32–80, memory (GB) 256–640, CPU platforms Intel Ice Lake, Intel Cascade Lake
- Custom machine type condition: `n2-standard-custom` (SAP NetWeaver): vCPUs: Any even number up to 32. From 32 to 80, the number of vCPUs must be divisible by 4.
- Custom machine type condition: `n2-standard-custom` (SAP NetWeaver): Memory: 4.0 GB or more per vCPU.
- Custom machine type condition: `n2-standard-custom` (SAP NetWeaver): Because the capacity (SAPS) of a custom compute instance isn't predetermined, SAP can't guarantee that a configured custom compute instance is suitable to run SAP Business Suite workloads without first reviewing the configuration. For more information, see SAP note 2456432.
- Machine families and machine type documentation are covered by the gcp-compute skill.

## Related

- [sap-certifications.md](./sap-certifications.md)
- [sap-certifications-compute-memory.md](./sap-certifications-compute-memory.md)
- [sap-certifications-hana.md](./sap-certifications-hana.md)
