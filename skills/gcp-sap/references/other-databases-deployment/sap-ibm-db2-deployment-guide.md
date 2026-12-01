---
source: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide
---

# Deploy a VM for IBM Db2 for Linux, Unix, and Windows (manual)

This guide deploys the Google Cloud resources for an IBM Db2 for Linux, Unix, and Windows system that supports SAP applications by creating the VM, disks and OS configuration by hand. To automate the deployment of an IBM Db2 instance on Linux with Terraform, use the Terraform-based guide ("Automated VM deployment for IBM Db2 on Linux"). Planning is covered in the IBM Db2 for SAP planning guide.

## Signature / Usage

### Prerequisites and VM creation

If the SAP workload must comply with data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder. A Google Cloud project with billing enabled is required. Create a new network, a Cloud NAT if needed, and firewall rules (see Options / Props), then create the VM in the console: choose a supported image, name the VM (13 characters maximum, SAP note 611361), select the zone, machine type (see the planning guide) and, under Management, keep **Preemptibility** Off, **Automatic restart** On and **On host maintenance** set to **Migrate VM instance**; on the **Disks** tab clear **Delete boot disk when instance is deleted**; add blank persistent disks for database data, logs and stored procedures; on the **SSH Keys** tab select **Block project-wide SSH keys**.

Network (gcloud tab of the source). Create a network in custom subnetwork mode (`--subnet-mode custom` avoids the default auto mode, which creates a subnet in each Compute Engine region):

```bash
gcloud compute networks create NETWORK_NAME --subnet-mode custom
```

Create a subnetwork with the region and IP range (`RANGE` in CIDR format, for example `10.1.0.0/24`; use non-overlapping ranges if you add more subnetworks):

```bash
gcloud compute networks subnets create SUBNETWORK_NAME \
    --network NETWORK_NAME --region REGION --range RANGE
```

Cloud NAT: if the instances have no public IP addresses, use Cloud NAT (or a separate NAT gateway instance) so they can reach the internet. When you configure Cloud NAT, specify at least 160 as the minimum number of ports per compute instance (**Minimum ports per VM** under **Advanced configurations** in the console). Certain operating system updates run concurrent processes that might exceed the Cloud NAT default for the number of ports, which can result in activation or download errors.

### Connect to a Linux VM

```bash
gcloud compute ssh VM_NAME
```

### Format and mount disks on Linux without LVM

The source first creates all the mount directories (`/db2`, `/db2/DBSID` and its `log_dir`, `db2dump`, `sapdata`, `saptmp` subdirectories); this page creates each one inside the mount block below, after its parent is mounted.

Identify the disks (the disk ID usually includes the disk name with a `google-` or `scsi-0Google_` prefix; the example uses `google-`):

```bash
ls /dev/disk/by-id/
```

```text
google-example-instance
google-example-instance-db2
google-example-instance-db2-dbsid
google-example-instance-db2-dump
google-example-instance-db2-log-dir
google-example-instance-db2-sapdata
google-example-instance-db2-saptmp
```

Format the disks with a single `ext3` file system and no partition table:

```bash
sudo mkfs.ext3 -F /dev/disk/by-id/google-example-instance-db2
sudo mkfs.ext3 -F /dev/disk/by-id/google-example-instance-db2-dbsid
sudo mkfs.ext3 -F /dev/disk/by-id/google-example-instance-db2-dump
sudo mkfs.ext3 -F /dev/disk/by-id/google-example-instance-db2-sapdata
sudo mkfs.ext3 -F /dev/disk/by-id/google-example-instance-db2-saptmp
sudo mkfs.ext3 -F /dev/disk/by-id/google-example-instance-db2-log-dir
```

Mount each disk:

Adapted (not in the official docs): the source creates every directory before any mount, so a directory created under a parent that is mounted later is hidden by that mount; here each directory is created with `sudo mkdir -p` only after its parent file system is mounted. The mount commands are the source's.

```bash
 sudo mkdir -p /db2
 sudo mount -o discard,defaults /dev/disk/by-id/google-example-instance-db2 /db2
 sudo mkdir -p /db2/DBSID
 sudo mount -o discard,defaults /dev/disk/by-id/google-example-instance-db2-dbsid /db2/DBSID
 sudo mkdir -p /db2/DBSID/log_dir /db2/DBSID/db2dump /db2/DBSID/sapdata /db2/DBSID/saptmp
 sudo mount -o discard,defaults /dev/disk/by-id/google-example-instance-db2-dump /db2/DBSID/db2dump
 sudo mount -o discard,defaults /dev/disk/by-id/google-example-instance-db2-sapdata /db2/DBSID/sapdata
 sudo mount -o discard,defaults /dev/disk/by-id/google-example-instance-db2-saptmp /db2/DBSID/saptmp
 sudo mount -o discard,defaults /dev/disk/by-id/google-example-instance-db2-log-dir /db2/DBSID/log_dir
```

The source next grants write access on the mounted directories to all users ("For this example, grant write access to the device for all users", `sudo chmod a+w` on `/db2`, `/db2/DBSID` and its four subdirectories). That block is left out here, because it lets every local user create, delete or replace files in the database directories; give write access only to the Db2 instance owner and its group, as the SAP installation for Db2 requires.

Optionally add the disks to `/etc/fstab` so they mount again on restart; include the `nofail` option so the instance can continue to boot even if the disk is not present.

Adapted (not in the official docs): the source writes the literal `[NOFAIL]` placeholder in these six lines; they use `nofail`, as the source's text and its LVM block do.

```bash
 echo UUID=`sudo blkid -s UUID -o value /dev/disk/by-id/google-example-instance-db2` /db2 ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/disk/by-id/google-example-instance-db2-dbsid` /db2/DBSID ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/disk/by-id/google-example-instance-db2-log-dir` /db2/DBSID/log_dir ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/disk/by-id/google-example-instance-db2-dump` /db2/DBSID/db2dump ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/disk/by-id/google-example-instance-db2-sapdata` /db2/DBSID/sapdata ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/disk/by-id/google-example-instance-db2-saptmp` /db2/DBSID/saptmp ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
```

Verify the entries:

```bash
cat /etc/fstab
```

### Format and mount drives on Linux with LVM

Use one disk (the example disk is 100 GB; it must be large enough for all volumes). Run `pvscan` to scan all disks for physical volumes (the source names the command but shows no command block for it; the `mkdir -p` block it shows there is merged into the mount block below). Caution: `/dev/sdb` is the source's example device name; run `lsblk` first and use the new empty disk (no partitions, no mount point), because `pvcreate` and `vgcreate` initialize the device for LVM. Initialize the disk, create the volume group and logical volumes:

```bash
pvcreate /dev/sdb
```

```bash
vgcreate vg_db2 /dev/sdb
```

```bash
lvcreate -L 8G -n db2 vg_db2
lvcreate -L 8G -n db2dbsid vg_db2
lvcreate -L 8G -n db2logdir vg_db2
lvcreate -L 8G -n db2dump vg_db2
lvcreate -L 8G -n db2saptmp vg_db2
lvcreate -L 50G -n db2sapdata vg_db2
```

Format the volumes with a single `ext3` file system and no partition table:

```bash
mkfs -t ext3 /dev/vg_db2/db2
mkfs -t ext3 /dev/vg_db2/db2dbsid
mkfs -t ext3 /dev/vg_db2/db2logdir
mkfs -t ext3 /dev/vg_db2/db2dump
mkfs -t ext3 /dev/vg_db2/db2saptmp
mkfs -t ext3 /dev/vg_db2/db2sapdata
```

Create a mount point and mount the file systems:

Adapted (not in the official docs): the source's mount block never mounts `/dev/vg_db2/db2` on `/db2`, creates `/db2/DBSID/log_dir` and the other subdirectories without `sudo`, and shows a `mkdir -p` block that creates them all before any mount (so they would be hidden by the later mounts). Here `/db2` is created and mounted first, and each directory is created with `sudo` after its parent is mounted; the other mount commands are the source's.

```bash
 sudo mkdir -p /db2
 sudo mount -o discard,defaults /dev/vg_db2/db2 /db2
 sudo mkdir -p /db2/DBSID
 sudo mount -o discard,defaults /dev/vg_db2/db2dbsid /db2/DBSID
 sudo mkdir /db2/DBSID/log_dir
 sudo mount -o discard,defaults /dev/vg_db2/db2logdir /db2/DBSID/log_dir
 sudo mkdir /db2/DBSID/db2dump
 sudo mount -o discard,defaults /dev/vg_db2/db2dump /db2/DBSID/db2dump
 sudo mkdir /db2/DBSID/saptmp
 sudo mount -o discard,defaults /dev/vg_db2/db2saptmp /db2/DBSID/saptmp
 sudo mkdir /db2/DBSID/sapdata
 sudo mount -o discard,defaults /dev/vg_db2/db2sapdata /db2/DBSID/sapdata
```

Optionally add the volumes to `/etc/fstab` with `nofail`:

```bash
 echo UUID=`sudo blkid -s UUID -o value /dev/vg_db2/db2` /db2 ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/vg_db2/db2dbsid` /db2/DBSID ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/vg_db2/db2logdir` /db2/DBSID/log_dir ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/vg_db2/db2dump` /db2/DBSID/db2dump ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/vg_db2/db2saptmp` /db2/DBSID/saptmp ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
 echo UUID=`sudo blkid -s UUID -o value /dev/vg_db2/db2sapdata` /db2/DBSID/sapdata ext3 discard,defaults,nofail 0 2 | sudo tee -a /etc/fstab
```

```bash
cat /etc/fstab
```

If you detach a persistent disk or create a snapshot from the boot disk, edit `/etc/fstab` and remove the entry for that disk; even with `nofail`, keep `/etc/fstab` in sync with the attached devices and remove these entries before you create your boot disk snapshot.

### Prepare the OS and install the database

On Linux, consult the SAP notes on installation (see Notes) and make sure the system has the specified software components. On SLES 12 SP2, use `zypper update` to update OS packages; otherwise some Java-based software such as JDBC might core dump. On Windows, join the OS to a domain if planned, configure the High Performance power plan, and calculate and configure the Windows pagefile (SAP note 1518419).

Install IBM Db2: connect to the VM, download or copy the complete SAP media set for Db2 (from the SAP support portal), install the IBM Db2 database server (on Linux with the SAP Software Provisioning Manager), and install your Db2 license file obtained from SAP (SAP note 816773). Follow the installation guide specific to your SAP NetWeaver system. Post-deployment: update Db2 with the latest patches, install additional components, and configure and back up the new database.

### Install Google Cloud's Agent for SAP

Install the agent on every Compute Engine instance and Bare Metal Solution server that runs any SAP system (mandated by SAP for support and SLAs). See "Install the agent on a Compute Engine instance" in the Agent for SAP guide for installation, validation and verification.

## Options / Props

### Images certified by SAP for IBM Db2 on Google Cloud

| Image |
| --- |
| Red Hat Enterprise Linux 7.4 |
| SUSE Linux Enterprise Server 12 SP2 or later |
| Windows Server 2016 or later |

### Firewall rules to consider

| Access | Detail |
| --- | --- |
| SAP NetWeaver default ports | "TCP/IP Ports of All SAP Products" |
| Your computer / corporate network | Connections to the Compute Engine VM (ask your network admin for the IP address) |
| VM-to-VM traffic | 3-tier, scale-out or high-availability configurations; allow traffic that originates from the subnetwork |
| RDP (Windows) | Port `3389` |
| PowerShell remoting (Windows) | Port `5986` |
| SSH | Port `22` |

### File system and Windows disk settings

| Item | Value |
| --- | --- |
| Db2 V11.1 file system | `xfs` or `ext4` recommended (both support the fast preallocation file system feature) |
| Db2 V10.5 | Does not support `xfs` or `ext4` |
| Windows allocation unit size | Database disks `32` KB; pagefile `8` KB; other disks default `4` KB |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-ibm-db2-deployment-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the LVM step "Run `pvscan` to scan all disks for physical volumes" shows the `mkdir -p /db2 ...` block instead of a `pvscan` command, and the source's LVM mount block does not mount `/db2` itself and runs `mkdir /db2/DBSID/log_dir` etc. without `sudo`.
- Adapted from the official docs: in both mount blocks the source creates the directories before mounting (non-LVM: all six `mkdir` commands first; LVM: the `mkdir -p` block under `pvscan`). A subdirectory created on a parent directory that is mounted over later is hidden and the new empty file system does not contain it, so each directory is now created after its parent is mounted, with `sudo`, and the LVM block mounts `/dev/vg_db2/db2` on `/db2` first.
- Source inconsistency: the source's example commands format the disks with `ext3` (and the `/etc/fstab` lines use `ext3`), while its text and the table in Options / Props say that for Db2 V11.1 `xfs` or `ext4` is recommended and V10.5 supports neither. The `ext3` commands are kept verbatim; for V11.1 choose `xfs` or `ext4` for `mkfs` and the `/etc/fstab` file system type.
- Corrected from the official docs: the non-LVM `/etc/fstab` block writes the literal `[NOFAIL]`; it is changed to `nofail`, as the source's text says and its LVM block uses.
- Source inconsistency: the certified image list says "Red Hat Enterprise Linux 7.4", while the planning guide says "RHEL 7.4 or later" and the SAP notes here cover RHEL 8, 9 and 10.
- Adapted from the official docs: the source's `sudo chmod a+w` block ("For this example, grant write access to the device for all users") on `/db2`, `/db2/DBSID`, `db2dump`, `sapdata`, `saptmp` and `log_dir` is left out of the steps, because it makes the database directories writable by every local user. The source's `mkfs`, `mount`, `chmod`, `vgcreate`, `lvcreate` and `/etc/fstab` commands run as root on the VM and `mkfs` erases the disk; run them against the intended blank disks and test first in a non-production system.
- SAP notes: [611361 - Hostnames of SAP ABAP platform servers](https://me.sap.com/notes/611361); [2446441 - Linux on Google Cloud Platform (IaaS): Adaption of your SAP License](https://me.sap.com/notes/2446441); [1707361 - Inst. Systems Based on NW 7.1 and Higher: UNIX Db2 for LUW](https://launchpad.support.sap.com/#/notes/1707361); [405827 - Linux: Recommended file systems](https://launchpad.support.sap.com/#/notes/405827); [1984787 - SUSE LINUX Enterprise Server 12: Installation Notes](https://launchpad.support.sap.com/#/notes/1984787); [3562909 - Red Hat Enterprise Linux 10.x: Installation and Configuration](https://me.sap.com/notes/3562909); [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316); [2772999 - Red Hat Enterprise Linux 8.x: Installation and Configuration](https://me.sap.com/notes/2772999); [2002167 - Red Hat Enterprise Linux 7.x: Installation and Upgrade](https://me.sap.com/notes/2002167); [1518419: Page file and virtual memory required by the SAP system](https://launchpad.support.sap.com/#/notes/1518419); [816773 - DB6: Installing the Application-Specific Db2 License from SAP](https://me.sap.com/notes/816773); [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406).
- Agent for SAP: version 3.16 (latest) at retrieval is the successor of Google Cloud's monitoring agent for SAP NetWeaver version 2, monitoring agent for SAP HANA version 2 and the Cloud Storage Backint agent for SAP HANA, and includes the optional *Backint based backup and recovery for SAP HANA* feature. It is packaged with RHEL (all "for SAP" images) and SLES 15 SP4 for SAP and later. SAP Host Agent with `saposcol` is required on any host that runs an SAP system and is installed automatically with new SAP system instances on SAP kernel 7.20 or higher.
- Zone information: "SAP Netweaver on Google Cloud planning guide" (`plan_regions_and_zones`); the zone list in the console is randomized within each region. If you cannot connect through `ssh`, create a firewall rule that opens port `22` on the network in use; see "Known issues" for SSH from the browser.
- `gcloud compute ssh` and VM creation belong to `gcp-compute`; VPC, firewall rules and Cloud NAT to `gcp-networking`; Filestore and NetApp Volumes (NFS options in a hybrid LVM approach) to `gcp-storage`. The source also shows the Console steps for networking (the gcloud tab is kept above), firewall rules, VM creation, connecting, and the Windows Server Manager disk formatting, RDP and PowerShell (`Enter-PSSession` with `-SkipCACheck -SkipCNCheck`) steps; they are omitted.

## Related

- [sap-ibm-db2-deployment-guide-tf.md](./sap-ibm-db2-deployment-guide-tf.md)
- [oracle-deployment-single-node.md](./oracle-deployment-single-node.md)
- [sap-ase-deployment-linux-tf.md](./sap-ase-deployment-linux-tf.md)
