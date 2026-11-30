---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migration-strategy
---

# Image import vs machine image import: choosing a migration strategy (5.0)

Migrate to Virtual Machines (documentation version 5.0) offers two methods to migrate VM images to Google Cloud: image import (individual disks, OS or data volumes) and machine image import (the entire VM state: multiple disks, configuration metadata, networking, startup scripts). Choose by workload complexity and granularity.

## Signature / Usage

### Machine image import from the CLI

Adapted (not in the official docs): the help example passes `--image-name`, which `machine-image-imports create` does not have (the flag is `--machine-image-name`); the wrapped `--target-project` value is joined on one line and the `$` prompt is removed.

```bash
gcloud migration vms machine-image-imports create \
    my-machine-image-import \
    --source-file=gs://my-images-bucket/ub-14.04.5.ova \
    --machine-image-name=my-ubuntu-machine-image --location=us-central1 \
    --target-project=projects/my-project/locations/global/targetProjects/my-target-project --project=my-project
```

For image import (virtual disk images such as VMDK or VHD) the matching command is `gcloud migration vms image-imports create` (see supported-os-versions for an example).

## Options / Props

### Comparison

| Feature | Image Import | Machine Image Import |
|---|---|---|
| Focus | Individual disks (OS or data volumes) | Entire VM configuration (multiple disks and metadata) |
| Configuration | Granular (disk-level) | Holistic (entire VM configuration) |
| Complexity | Recommended for less intricate dependencies | Recommended for intricate dependencies or specific hardware requirements |
| Supported formats | VMDK (recommended), VHD/VHDX, QCOW/QCOW2, QED, VDI, VPC, raw compressed files (.tar.gz file containing .raw file) | OVF (descriptor file + disk files), OVA (single-file package) |
| Support for the Generalize feature | Available (removes unique instance data from Windows images) | Available (removes unique instance data from Windows images) |
| Disk support | Single disk representation | Can hold multiple disks |
| Recovery | Less comprehensive (focuses on disks) | Quick recovery (entire VM is saved, no manual configuration needed) |
| Versioning | Can be managed with image families | Can be managed with seamless image versioning management |
| Automation | Supports integration into DevOps workflows or IaaS | Supports integration into DevOps workflows or IaaS |

### Ideal use cases

| Image Import | Machine Image Import |
|---|---|
| Creating golden images for consistent environments | Deploying a consistent environment such as golden images |
| Migrating database data disks | Migrating complex web applications (a single VM with a complex disk setup, or a group of VMs) |
| Offline migration of specific workloads | Preparing for disaster recovery |
| Replicating consistent environments | Migrating complex applications with dependencies and networking |
| Migrating applications with specific OS needs | Migrating offline with minimal downtime |
| Bringing data to Google Cloud with precise data state preservation | Replicating for testing and disaster recovery |

### Advantages

| Image Import | Machine Image Import |
|---|---|
| Efficiency: fast and reliable for large volumes of data | Easy versioning |
| Accuracy: preserves the exact file system structure of the source | Support for multiple disks |
| Consistency: clones of systems for redundancy or scaling | Quick recovery without manual configuration after import |
| | Cost-effective (compressed, affordable Compute Engine storage) |
| | Consistency across projects |
| | Secure and flexible: encrypted transfers, custom OS support, hybrid cloud compatibility |
| | Automation ready (DevOps, IaaS tools such as Terraform) |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0.
- Decision factors from the source: intricate dependencies or specific hardware requirements, choose machine image import; need only specific data or OS components, choose image import.
- Machine image import is described as a low-scale disaster recovery or archiving tool for "up to two application configurations".
- Guides: image import https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/image_import and machine image import https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/machine-image-import.
- Corrected from the official docs: the gcloud 593.0.0 help example for `machine-image-imports create` contains `--image-name=my-ubuntu-machine-image`; the synopsis lists only `--machine-image-name`. Adapted from the official docs: the example's wrapped value `--target-project=projects/my-project/locations/global/\` followed by `targetProjects/my-target-project` is joined on one line.
- The command creates an Image Import resource with a nested Image Import Job resource and requires the VM Migration API; try it in a disposable project first (billing).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/machine-image-imports/create (gcloud 593.0.0 help)
- Distance: `gcp-compute` holds Compute Engine image import and custom images; `gcp-storage` holds Cloud Storage.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migration-strategy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [supported-os-versions.md](./supported-os-versions.md)
- [import-export.md](./import-export.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
