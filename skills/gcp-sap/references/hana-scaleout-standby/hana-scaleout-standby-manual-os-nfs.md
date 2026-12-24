---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles
---

# SAP HANA scale-out with standby hosts on SLES (manual): OS configuration, SSH, swap and NFS

On all compute instances of the scale-out system (SLES for SAP): tune the kernel and network settings, install the OS packages and Google Cloud's Agent for SAP, set up passwordless root SSH between all nodes, configure swap space, and mount the shared `/hana/shared` and `/hanabackup` NFS volumes with `autofs`. Run the steps for the master node and repeat them on every worker and standby node.

## Signature / Usage

### Tune the kernel and network settings

1. Connect to the master node by SSH (SSH button on the VM instances page). The commands on this page change system files and settings: those shown with `sudo` run as written, and those without it (`vi` on `/etc/default/grub` and `/etc/sysctl.conf`, `grub2-mkconfig`, `sysctl -p`, `saptune`, `systemctl`, the NFS mount steps) run as root, so switch with `sudo -i` before them.
2. Make sure `SELINUX` is disabled, and apply the change:

```bash
sudo sed -i 's/^SELINUX=.*/SELINUX=disabled/g' /etc/selinux/config
```

```bash
sudo setenforce 0
```

3. In `/etc/default/grub` verify that these boot parameter values are set:

```text
transparent_hugepage=never
intel_idle.max_cstate=1
processor.max_cstate=1
intel_iommu=off
```

```bash
grep -E "transparent_hugepage|intel_idle.max_cstate|processor.max_cstate|intel_iommu" /etc/default/grub
```

If the values differ, edit `/etc/default/grub` (`vi`), append the line below, regenerate the boot configuration and verify again with the `grep` command above:

Adapted (not in the official docs): the closing double quotation mark of the value is added; the source's line is missing it.

```text
GRUB_CMDLINE_LINUX_DEFAULT="transparent_hugepage=never intel_idle.max_cstate=1 processor.max_cstate=1 intel_iommu=off"
```

```bash
grub2-mkconfig -o /boot/grub2/grub.cfg
```

4. Tune the kernel and network parameters: edit `/etc/sysctl.conf` (`vi`) and append:

```text
net.ipv4.tcp_slow_start_after_idle=0
kernel.numa_balancing = 0
net.core.somaxconn = 4096
net.ipv4.tcp_tw_reuse = 1
net.ipv4.tcp_timestamps = 1
net.ipv4.tcp_syn_retries = 8
net.ipv4.tcp_wmem = 4096 16384 4194304
```

5. If the instance uses the VirtIO network interface card, optimize it. Check whether it uses VirtIO, and if so append the parameter below to `/etc/sysctl.conf`:

```bash
lsmod | grep -q virtio_net
```

```text
net.ipv4.tcp_limit_output_bytes = 1048576
```

6. Apply all updated parameter values immediately, without a reboot:

```bash
sysctl -p
```

7. Repeat steps 2 to 6 on all worker and standby nodes (the SELinux step is step 2 on this page; the source numbers the same range "steps 3-7").

### Install OS packages

1. Prepare the OS with the software components specified in these SAP Notes: 2578899 - SUSE Linux Enterprise Server 15: Installation Note (https://launchpad.support.sap.com/#/notes/2578899) and 1984787 - SUSE LINUX Enterprise Server 12: Installation notes (https://launchpad.support.sap.com/#/notes/1984787).
2. Activate the SAP tuning profile: apply the standard SAP HANA solution profile and enable the background daemon that keeps these parameters across reboots:

```bash
saptune solution apply HANA
saptune service takeover
systemctl enable saptune
```

3. Install Google Cloud's Agent for SAP (required for SAP support of SAP systems on Google Cloud). Either install it individually on each instance with a package manager ("Install and configure Google Cloud's Agent for SAP on a Compute Engine instance", https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm) or install and manage it on a fleet with VM Extension Manager ("Install and manage Agent for SAP on a fleet of VMs", https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet).

### Set up passwordless SSH access for all nodes

A scale-out system with host auto-failover needs seamless, passwordless communication between all nodes as the `root` user. Add the SSH public keys to the instance metadata of all deployed instances; the metadata format is `USERNAME: PUBLIC-KEY-VALUE` ("Add SSH keys to VMs that use metadata-based SSH keys").

#### Use automation

Create `nodes.txt` with one line per deployed instance: zone name, whitespace, instance name (for example `us-central1-f hana-scaleout-w-failover`, then the same zone with `...w1` to `...w4`).

Collect the public keys of all instances into `public-ssh-keys.txt`:

Adapted (not in the official docs): the source pipes `echo 'root:'` and the key through `tr -ds '\n' " "`, which also removes the newline after each key, so all keys end up on one line; `printf 'root:%s\n'` writes one `root:ssh-rsa ... root@HOST` line per host. The loop also reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted.

```bash
while read -r -u10 ZONE HOST ;  do echo "Collecting public-key from ${HOST}"; printf 'root:%s\n' "$(gcloud compute ssh --quiet --zone "${ZONE}" "${HOST}" --tunnel-through-iap -- sudo cat /root/.ssh/id_rsa.pub)" >> public-ssh-keys.txt; done 10< nodes.txt
```

Assign the keys as metadata entries to all instances:

Adapted (not in the official docs): the loop reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted.

```bash
while read -r -u10 ZONE HOST ;  do echo "Adding public keys to ${HOST}"; gcloud compute instances add-metadata --metadata-from-file ssh-keys=public-ssh-keys.txt --zone "${ZONE}" "${HOST}"; done 10< nodes.txt
```

#### Follow manual steps

1. For each compute instance that is part of your SAP HANA scale-out system, collect the public key for the `root` user:

```bash
gcloud compute ssh INSTANCE_NAME \
    --zone ZONE_ID \
    --quiet -- sudo cat /root/.ssh/id_rsa.pub
```

2. Prepend each key with the string `root:` and write it as a new line into `public-ssh-keys.txt` (the source's example key line ends with a stray `<`: `root@INSTANCE_NAME<`).
3. After collecting all SSH public keys, upload the keys as metadata to all instances (run it for each instance):

```bash
gcloud compute instances add-metadata INSTANCE_NAME \
    --metadata-from-file ssh-keys=public-ssh-keys.txt \
    --zone ZONE_ID
```

### Configure swap space

Configure a swap file or a dedicated swap partition on all nodes of the scale-out system. For swap recommendations for SAP HANA the source cites SAP Note 1999997 - FAQ: SAP HANA memory (https://me.sap.com/notes/1999997).

### Set up NFS storage

An SAP HANA scale-out system needs an NFS solution such as Filestore to share `/hana/shared` and `/hanabackup` between all nodes. Verify that the NFS solution is set up and that its volumes are empty: existing files can conflict with the deployment, particularly if they reference the SID you assigned, because the deployment cannot determine whether files can be overwritten. `/hana/data` and `/hana/log` are mounted by the storage manager for SAP HANA, which you configure on the storage manager page of this category. On the master node, install and configure `autofs` so the NFS volumes are mounted when the directories are first accessed:

```bash
zypper in -y autofs
```

```bash
echo "/- /etc/auto.hana" | sudo tee -a /etc/auto.master
```

Define the production-optimized mount options:

```bash
NFS_OPTS="-rsize=1048576,vers=3,mountvers=3,wsize=1048576,hard,intr,timeo=18,retrans=200"
```

Create and populate the sub-map file:

```bash
echo "/hana/shared ${NFS_OPTS} HANA_SHARED_NFS_IP:/HANA_SHARED_NFS_EXPORT_PATH" | sudo tee -a /etc/auto.hana
echo "/hanabackup ${NFS_OPTS} HANA_BACKUP_NFS_IP:/HANA_BACKUP_NFS_EXPORT_PATH" | sudo tee -a /etc/auto.hana
```

Replace `HANA_SHARED_NFS_IP` and `HANA_BACKUP_NFS_IP` with the IP addresses of the NFS solutions, `HANA_SHARED_NFS_EXPORT_PATH` with the file share that hosts `/hana/shared`, and `HANA_BACKUP_NFS_EXPORT_PATH` with the file share that hosts the `/hana/backup` directory (as the source writes it). Refresh the mount engine, then enable and start `autofs`:

```bash
sudo systemctl daemon-reload
```

```bash
sudo systemctl enable --now autofs
```

Access each directory to trigger the mount and verify (replace `FILE_SHARE_NAME` with the file share name in your NFS solution):

```bash
cd /hana/shared
cd /hanabackup
```

```bash
df -Th | grep FILE_SHARE_NAME
```

The output lists the NFS export mounted on `/hana/shared` and on `/hanabackup` (type `nfs`).

Configure `autofs` the same way on all instances that run the worker and standby nodes (repeat the steps from installing `autofs` through accessing each directory to trigger the mount).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's boot parameter block shows `GRUB_CMDLINE_LINUX_DEFAULT="transparent_hugepage=never intel_idle.max_cstate=1 processor.max_cstate=1 intel_iommu=off` without the closing quotation mark, and its nested code fences around the `vi`, `grub2-mkconfig` and `grep` commands contain stray fence lines; the commands are reproduced without the stray lines.
- `SELINUX=disabled` with `setenforce 0` turns SELinux enforcement off on every node; the source requires it.
- Passwordless SSH as `root` between all nodes means a compromise of one node reaches all of them; the keys are placed in project / instance metadata. Per the gcloud help for `gcloud compute instances add-metadata`, only the metadata keys you provide are changed, so `--metadata-from-file ssh-keys=...` sets the `ssh-keys` value from your file; check any existing `ssh-keys` entries before running it.
- The `autofs` mount options (`hard`, `intr`, NFS `vers=3`) are the source's production-optimized values.
- Commands run as root or with `sudo` against SAP hosts (`sed` on `/etc/selinux/config`, `grub2-mkconfig`, `sysctl -p`, `saptune`); test in a non-production system first.
- Compute Engine metadata and IAP tunneling belong to the gcp-compute and gcp-security skills; Filestore belongs to gcp-storage; SAP Note content needs an S-user login and is not described here.
- Adapted from the official docs: the key collection loop writes each key with `printf 'root:%s\n'` instead of piping `echo 'root:'` and the key through `tr -ds '\n' " "`, which joins the keys of all hosts into one line.
- Adapted from the official docs: the `nodes.txt` loops read `ZONE` and `HOST` with `read -r`, quote them, and no longer rely on word splitting of one variable.

## Related

- [hana-scaleout-standby-manual-infrastructure.md](./hana-scaleout-standby-manual-infrastructure.md)
- [hana-scaleout-standby-manual-lvm-disks.md](./hana-scaleout-standby-manual-lvm-disks.md)
- [hana-scaleout-standby-manual-storage-manager.md](./hana-scaleout-standby-manual-storage-manager.md)
- [hana-scaleout-standby-manual-hana-install.md](./hana-scaleout-standby-manual-hana-install.md)
