---
source: https://docs.cloud.google.com/sap/docs/oracle-deployment-single-node
---

# Deploy Oracle Database on Oracle Linux for SAP NetWeaver (single node)

This guide provisions the resources required to run an Oracle Database with Oracle Linux for use with SAP NetWeaver based applications on Google Cloud: VPC network, Cloud NAT, an Oracle Linux image, a Compute Engine instance with extra disks, OS preparation, optional Oracle ASM, Google Cloud's Agent for SAP, and the database installation. Planning is covered in the Oracle planning guide.

## Signature / Usage

### Before you begin

1. Read the Plan Oracle Database implementation for SAP NetWeaver guide.
2. If the SAP workload must comply with data residency, access control, support personnel or regulatory requirements, create the required Assured Workloads folder (see the compliance and sovereign controls guide).
3. Make sure that you have access to the Oracle Database installation media.

### Create a VPC network (gcloud)

Create a new network and do not use the default VPC network, so that the only firewall rules in effect are those you create.

```bash
gcloud compute networks create NETWORK_NAME --subnet-mode custom
```

```bash
gcloud compute networks subnets create SUBNETWORK_NAME \
    --network NETWORK_NAME --region REGION --range RANGE
```

### Prepare the Oracle Linux image from Oracle

Use this only if you do not use an Oracle Linux image provided by Compute Engine (those already contain the packages needed). Download an SAP-certified Oracle Linux image from Oracle, import it (QCOW2: "Import virtual disk images"; OVA: "Import machine images"), then create a small VM named `vm-ol-gvnic` from the imported image, connect with SSH and install the `gve` driver (these commands need root privileges; run them in a root shell, for example `sudo -i`):

```bash
yum install kernel-uek-modules-extra.x86_64
echo gve > /etc/modules-load.d/gve.conf
```

Stop the instance, then keep the boot disk when the VM is deleted:

Adapted (not in the official docs): `--zone=ZONE` is added because the source command has no zone, so gcloud would use the configured default zone or prompt for one; `ZONE` is the zone of `vm-ol-gvnic`.

```bash
gcloud compute instances set-disk-auto-delete vm-ol-gvnic \
 --no-auto-delete \
 --disk=vm-ol-gvnic \
 --zone=ZONE
```

Create a temporary image, then a gVNIC-enabled boot disk image:

```bash
gcloud compute images create ol-uek-temp \
 --source-disk=vm-ol-gvnic \
 --source-disk-zone=ZONE \
 --storage-location=LOCATION
```

```bash
gcloud compute images create ol-uek-production \
 --source-image=ol-uek-temp \
 --source-image-project=PROJECT_ID \
 --guest-os-features="GVNIC" \
 --storage-location=LOCATION
```

Delete everything except the gVNIC-enabled image:

```bash
gcloud compute images delete ol-uek-temp
gcloud compute instances delete vm-ol-gvnic --zone=ZONE
gcloud compute disks delete DISK_NAME --zone=ZONE
```

### Format and mount disk drives

1. Connect to your compute instance by using SSH.
2. Make sure that the Hyperdisk or Persistent Disk volumes attached to the instance are large enough to provide performant storage.
3. Format and mount drives with logical volumes for all required drives by using LVM (drive grouping: "Deployment architecture" in the planning guide).

### Prepare the OS

Oracle recommends disabling Transparent HugePages. Check the setting:

```bash
cat /sys/kernel/mm/transparent_hugepage/enabled
```

If enabled, disable it and restart the instance. These commands edit `/etc/default/grub` and write `/boot/grub2/grub.cfg`, so run them as root.

Adapted (not in the official docs): `grep` and `sed` are anchored to `^GRUB_CMDLINE_LINUX=` so that a `GRUB_CMDLINE_LINUX_DEFAULT` line is not matched and rewritten, and the edit is skipped when the parameter is already present so that running the block twice does not append it twice.

```bash
if ! grep -q '^GRUB_CMDLINE_LINUX=.*transparent_hugepage=never' /etc/default/grub; then
  ORIGINAL=$(grep '^GRUB_CMDLINE_LINUX=' /etc/default/grub)
  INSERT=" transparent_hugepage=never"
  TARGET=$(printf '%s\n' "$ORIGINAL" | sed -e "s/\"$/$INSERT&/")
  sed -i "s%^GRUB_CMDLINE_LINUX=.*$%$TARGET%" /etc/default/grub
fi
grub2-mkconfig -o /boot/grub2/grub.cfg
```

Install the Oracle Database preinstallation RPM:

```bash
yum install oracle-database-preinstall-19c
```

On Oracle Linux 9, run in addition:

```bash
yum in libxcrypt-compat
```

### Set up Oracle ASM (optional)

Skip this section if you do not use Oracle Automatic Storage Management (ASM). As root, install the latest ASMlib library (see Oracle's "Updating ULN Subscriptions or Downloading Packages"), then configure it:

```bash
oracleasm configure -i -u oracle -g dba
systemctl enable --now oracleasm
```

For each disk that ASM manages: identify it, partition it, verify the partition and create the ASM disk with a label.

```bash
ls -l /dev/disk/by-id | grep DISK_NAME | awk -F \/ '{ print $3 }'
```

Caution: `parted ... mklabel gpt` writes a new partition table and destroys the existing one. Before running it, confirm (for example with `lsblk`) that `DISK_ID` is the new, empty disk that ASM is to manage.

```bash
parted -s -a optimal /dev/DISK_ID mklabel gpt mkpart primary 0% 100%
```

The next block appends `p1` to the disk ID, which matches NVMe-style names (for example `nvme0n2` gives `nvme0n2p1`). For SCSI-style disk IDs such as `sdb`, the first partition is `sdb1`, so adjust the suffix before you run it.

```bash
ASMDISKID=DISK_ID"p1"
ls -l /dev/$ASMDISKID
```

```bash
oracleasm createdisk LABEL /dev/$ASMDISKID
```

### Install Google Cloud's Agent for SAP (Oracle Linux)

To install version 3.16 (latest at retrieval) of the agent, run:

```bash
sudo tee /etc/yum.repos.d/google-cloud-sap-agent.repo << EOM
[google-cloud-sap-agent]
name=Google Cloud Agent for SAP
baseurl=https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-el$(cat /etc/redhat-release | cut -d . -f 1 | tr -d -c 0-9)-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=0
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOM
sudo yum install google-cloud-sap-agent
```

Verify that the agent is running:

```bash
systemctl status google-cloud-sap-agent
```

Healthy output contains `active (running)`:

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; enabled; vendor preset: disabled)
Active:  active (running)  since Fri 2022-12-02 07:21:42 UTC; 4 days ago
Main PID: 1337673 (google-cloud-sa)
Tasks: 9 (limit: 100427)
Memory: 22.4 M (max: 1.0G limit: 1.0G)
CGroup: /system.slice/google-cloud-sap-agent.service
       └─1337673 /usr/bin/google-cloud-sap-agent
```

If the agent is not running, restart it (see the Agent for SAP operations guide). To verify SAP Host Agent receives metrics, enter transaction `ST06` in the SAP system and check the overview pane.

### Install the Oracle Database

Install a supported Oracle Database on the instance. If you set up Oracle ASM, select Oracle ASM as the storage mechanism for the database files, redo log files, control files and temp files. Installation references are the SAP Notes listed under Notes.

## Options / Props

### Required agent roles (grant to the service account, not the user account)

| Role | Purpose |
| --- | --- |
| `roles/compute.viewer` (Compute Viewer) | Collect metrics from the Compute Engine instances that host the SAP workload |
| `roles/monitoring.viewer` (Monitoring Viewer) | Read the collected metrics from Cloud Monitoring |
| `roles/monitoring.metricWriter` (Monitoring Metric Writer) | Write the collected metrics to Cloud Monitoring (grants `monitoring.timeSeries.create`) |
| `roles/workloadmanager.insightWriter` (Workload Manager Insights Writer) | Write the collected metrics to the Workload Manager data warehouse |

### Required permissions

`compute.instances.get`, `compute.instances.list`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.timeSeries.create`, `workloadmanager.insights.write`.

### Minimum Cloud API access scopes (if you limit access)

| API | Access |
| --- | --- |
| Cloud Platform | Enabled |
| Compute Engine | Read Only |
| Stackdriver Monitoring API | Read Only |

### ST06 values for a correct setup

| Field | Value |
| --- | --- |
| Cloud Provider | `Google Cloud Platform` |
| Enhanced Monitoring Access | `TRUE` |
| Enhanced Monitoring Details | `ACTIVE` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/oracle-deployment-single-node (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Instances typically need internet access to download the agent and, with SAP-certified Linux images, to register the license and reach OS vendor repositories. A NAT gateway with VM network tags supports this without external IPs. When you configure Cloud NAT, specify at least 160 as the minimum number of ports per compute instance (**Minimum ports per VM** under **Advanced configurations**); certain OS updates run concurrent processes that can exceed the default and cause activation or download errors.
- If instances have no external IP, enable Private Google Access on the subnet so the agent can reach Google APIs. Compute Engine recommends allowing all access scopes to all Cloud APIs and controlling access only with the instance service account's IAM permissions.
- Instance name: limit to 13 characters, the maximum supported by SAP (SAP note [611361 - Hostnames of SAP ABAP platform servers](https://me.sap.com/notes/611361)).
- The agent is packaged with these Google-provided OS images: RHEL, all "for SAP" images; SLES, SLES 15 SP4 for SAP and later versions.
- Transparent HugePages SAP notes: [1770532 - HugePages on Linux for Oracle Database](https://me.sap.com/notes/1770532), [1672954 - Oracle 11g, 12c, 18c and 19c: Usage of hugepages on Linux](https://me.sap.com/notes/1672954).
- Database installation SAP notes: [2660017 - Oracle Database Software Installation on Unix](https://me.sap.com/notes/2660017), [3296921 - Installing Oracle Database 19c on Oracle Linux 9 and Red Hat Enterprise Linux 9](https://me.sap.com/notes/3296921), [2799920 - Patches for 19c: Database](https://me.sap.com/notes/2799920), [2470718 - Oracle Database Parameter 12.2 / 18c / 19c](https://me.sap.com/notes/2470718), [2378252 - Oracle Database Initialization Parameters for SAP NetWeaver Systems](https://me.sap.com/notes/2378252), [1915299 - Troubleshooting Oracle Software Installation ( 12.1 / 12.2 / 18c / 19c )](https://me.sap.com/notes/1915299). SAP support for Oracle: [2799900 - Central Technical Note for Oracle Database 19c](https://me.sap.com/notes/2799900).
- Support: for Google Cloud infrastructure issues contact Cloud Customer Care; for SAP product issues log a request with SAP, which transfers infrastructure issues to the `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE` component. To receive support from Oracle and SAP for an Oracle Linux based Oracle Database, purchase Oracle Linux Premier Support. Minimum support plan requirements: [Getting support for SAP on Google Cloud](https://docs.cloud.google.com/sap/docs/getting-support) and [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).
- Several commands run as root or delete images, VMs and disks (`yum`, `sed -i` on `/etc/default/grub`, `gcloud compute ... delete`); try them in a disposable project or non-production system first.
- The `gcloud compute ...` commands are owned by the `gcp-compute` skill; VPC and Cloud NAT by `gcp-networking`; IAM roles `roles/compute.viewer` by `gcp-compute`, `roles/monitoring.viewer` by `gcp-observability`. Image import is described in the Migrate to Virtual Machines docs (`gcp-hybrid-migration`).
- The source also shows the Console steps for the VPC network and for creating the instance (Oracle Linux image from Compute Engine or from Oracle); they are omitted here.
- Shell variables such as `$ORIGINAL` / `$TARGET` come from the source. The agent installation and ST06 check are the same as in the other database deployment guides in this category.
- Corrected from the official docs: the source lists only Compute Viewer, Monitoring Viewer and Workload Manager Insights Writer, but then requires the permission `monitoring.timeSeries.create`; none of those three roles grants it. The Monitoring Metric Writer role (`roles/monitoring.metricWriter`) is added, as the Agent for SAP pages of this skill list it (`netweaver-deployment-manual-agent-for-sap.md`). Monitoring roles belong to `gcp-observability`.
- Adapted from the official docs: the Transparent HugePages block now matches only `GRUB_CMDLINE_LINUX=` (the source's `grep GRUB_CMDLINE_LINUX` also matches `GRUB_CMDLINE_LINUX_DEFAULT`, and the `sed` rewrites every matching line with the same text) and skips the edit if `transparent_hugepage=never` is already set; `set-disk-auto-delete` gets `--zone=ZONE`. The source gives no root/`sudo` wording for the `yum` / `echo ... > /etc/modules-load.d` and grub commands (the ASM section says "as the root user"); they need root.
- The source's `ASMDISKID=DISK_ID"p1"` assumes an NVMe-style partition suffix; the source does not mention SCSI-style `sdX` naming (`sdb1`), which is stated here as a general Linux naming convention, not as source text.
- Corrected from the official docs: the source lists the permission `workloadmanager.insights.writer`; the IAM permission is `workloadmanager.insights.write` (gcp-devops IAM reference for Workload Manager, Insights Writer role), which the list above uses.
- The source's `yum in libxcrypt-compat` is kept verbatim: `in` is an alias of `install` in DNF 4 (https://raw.githubusercontent.com/rpm-software-management/dnf/4.14.0/dnf/cli/commands/install.py: `aliases = ('install', 'localinstall', 'in')`), and the DNF 4 package installs `yum` as a link to `dnf-3` (https://raw.githubusercontent.com/rpm-software-management/dnf/4.14.0/dnf.spec: `ln -sr  %{buildroot}%{_bindir}/dnf-3 %{buildroot}%{_bindir}/yum`); it is equivalent to `yum install libxcrypt-compat`.

## Related

- [sap-ase-deployment-linux-tf.md](./sap-ase-deployment-linux-tf.md)
- [sap-ibm-db2-deployment-guide-tf.md](./sap-ibm-db2-deployment-guide-tf.md)
- [sap-ibm-db2-deployment-guide.md](./sap-ibm-db2-deployment-guide.md)
