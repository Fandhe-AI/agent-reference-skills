---
source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide
---

# SAP HANA operations: starting, stopping, snapshots, cloning and the gcloud CLI

Administrative tasks for an SAP HANA system deployed on Google Cloud with the Terraform scale-up deployment guide: starting and stopping instances, modifying a VM, creating snapshots, cloning a system, and installing or updating the gcloud CLI. The guide does not replace standard SAP documentation.

## Signature / Usage

### Starting and stopping instances

You can stop one or multiple SAP HANA hosts at any time; stopping an instance shuts it down, and if the shutdown does not complete within the shutdown period the instance is forced to halt. To avoid data loss or corrupted file systems, do one or both of: stop SAP HANA on the instance before stopping the instance; extend the shutdown period by enabling graceful shutdown on the instance. See "Stop or restart a Compute Engine instance" (`https://docs.cloud.google.com/compute/docs/instances/stop-start-instance`).

### Modifying a VM

You can change attributes of a VM, including the VM type, after deployment. Some changes might require restoring the SAP system from backups; others only require a VM restart. See "Modifying VM configurations for SAP systems" (`https://docs.cloud.google.com/sap/docs/modifying_vm_configurations`).

### Creating a snapshot of SAP HANA

A snapshot generates a point-in-time backup of a persistent disk; Compute Engine stores multiple copies of each snapshot redundantly across locations with automatic checksums. You must either stop SAP HANA or stop writes to the file system to obtain a consistent snapshot; pay attention to the preparation steps for a consistent snapshot, such as flushing disk buffers (`https://docs.cloud.google.com/compute/docs/disks/create-snapshots#creating_snapshots`).

### Cloning your SAP HANA system

Single-host system: create a snapshot of your data and backup disks; create new disks using the snapshots; in the console, open the instance to clone and click **Clone**; attach the disks created from the snapshots. A cloned instance has a different hostname, so for continued operation you must run a rename operation to change the SAP HANA hostname. Pointing the new instance's private IP at the old hostname in `/etc/hosts` is possible but not recommended and should be avoided.

Multi-host system: provision a new SAP HANA system with the same configuration as the system to clone; perform a data backup of the original system; restore that backup into the new system. You cannot clone a multi-host system by creating an image.

### Installing and updating the gcloud CLI

An up-to-date Google Cloud CLI is required, for example to transfer files to and from Cloud Storage. If you followed the SAP HANA deployment guide it is installed automatically; if you brought your own OS as a custom image or use an older public image, you might need to install or update it. Check whether it is installed and whether updates are available:

```bash
gcloud version
```

If the command is not recognized, install the CLI (`https://docs.cloud.google.com/sdk/docs/install`).

If you previously deployed a VM with a SLES public image, the image might include version 140 or earlier of the gcloud CLI integrated into SLES by SUSE; that version is deprecated and cannot be updated. To replace it, log into the VM by using `ssh`, switch to the super user:

```bash
sudo su
```

Adapted (not in the official docs): the official `bash <(curl -s ...)` runs the downloaded installer without inspection; downloaded to a file, inspected, then run (the other commands are unchanged).

```bash
curl -fsSL -o install_google_cloud_sdk.bash https://dl.google.com/dl/cloudsdk/channels/rapid/install_google_cloud_sdk.bash
less install_google_cloud_sdk.bash
bash install_google_cloud_sdk.bash --disable-prompts --install-dir=/usr/local
update-alternatives --install /usr/bin/gsutil gsutil /usr/local/google-cloud-sdk/bin/gsutil 1 --force
update-alternatives --install /usr/bin/gcloud gcloud /usr/local/google-cloud-sdk/bin/gcloud 1 --force
gcloud --quiet compute instances list
```

## Options / Props

### Snapshot use cases

| Use case | Details |
| --- | --- |
| Provide an easy, software-independent, and cost-effective data backup solution. | Back up your data, log, backup and shared disks with snapshots; schedule a daily backup for point-in-time backups of the entire dataset. After the first snapshot only incremental block changes are stored, which saves costs. |
| Migrate to a different storage type. | Persistent disk types differ in cost and performance (for example a standard type for the backup volume and an SSD-based type for `/hana/log` and `/hana/data`). Take a snapshot of the volume, create a new volume from it and select a different storage type. |
| Migrate SAP HANA to another region or zone. | Snapshots can be used globally within Google Cloud to create disks in another zone or region. Create a snapshot of your disks, including the root disk, and then create the VMs in the desired zone or region with disks created from those snapshots. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `bash <(curl -s https://dl.google.com/dl/cloudsdk/channels/rapid/install_google_cloud_sdk.bash) --disable-prompts --install-dir=/usr/local`; it is split into download (`curl -fsSL -o`), inspect (`less`) and run (`bash install_google_cloud_sdk.bash ...`) to avoid running an uninspected script as root.
- These steps run as root on a production SAP system and `update-alternatives ... --force` replaces the `gcloud` and `gsutil` links: try them in a non-production VM first. Stopping instances or modifying a VM affects a running production system.
- The source also shows Console steps for cloning an instance; they are omitted.
- Compute Engine instance stop, restart, snapshots and graceful shutdown belong to the `gcp-compute` skill; the gcloud CLI belongs to the `gcp-cli` skill.
- Related pages: the HA/DR provider hook section of the guide holds only SUSE / RHEL tab selectors and no content.

## Related

- [hana-operations-disk-settings.md](./hana-operations-disk-settings.md)
- [hana-operations-network-security.md](./hana-operations-network-security.md)
- [hana-operations-backup-recovery.md](./hana-operations-backup-recovery.md)
