---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Create the SBD LUN and iSCSI targets (SBD-based fencing)

Needed only if you use SBD-based fencing (see the SAP HANA high-availability planning guide, https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide#sbd-based-fencing). With `fence_gce` based fencing, skip this page. Complete this page before initializing the cluster (hana-scaleup-ha-pacemaker-cluster.md / hana-scaleup-ha-pacemaker-cluster-rhel.md). It needs a third VM, the iSCSI target instance, which you create yourself (see hana-scaleup-ha-terraform-deployment.md). Every cluster node (and the additional iSCSI target instance) exposes a file-backed SBD device as an iSCSI target; the primary and secondary nodes act as iSCSI initiators of all three targets.

## Signature / Usage

1. On all nodes of the HA cluster enable and start the target service.

### SLES

```bash
systemctl enable targetcli
systemctl start targetcli
```

### RHEL

```bash
systemctl enable target
systemctl start target
```

2. On all nodes, create the SBD storage devices (each compute instance becomes an iSCSI target server). Same on SLES and RHEL:

```console
# mkdir -p /iscsi_target/
# targetcli backstores/fileio create SBD_NODE_NAME /iscsi_target/"HOSTNAME" 100M write_back=false
# targetcli iscsi/ create iqn.2006-04.HOSTNAME-sbdtarget.local:HOSTNAME-sbdtarget
# targetcli iscsi/iqn.2006-04.HOSTNAME-sbdtarget.local:HOSTNAME-sbdtarget/tpg1/luns/ create /backstores/fileio/"SBD_NODE_NAME"
# targetcli iscsi/iqn.2006-04.HOSTNAME-sbdtarget.local:HOSTNAME-sbdtarget/tpg1/acls/ create iqn.2006-04.PRIMARY_INSTANCE_NAME-sbdinitiator.local:PRIMARY_INSTANCE_NAME-sbdinitiator
# targetcli iscsi/iqn.2006-04.HOSTNAME-sbdtarget.local:HOSTNAME-sbdtarget/tpg1/acls/ create iqn.2006-04.SECONDARY_INSTANCE_NAME-sbdinitiator.local:SECONDARY_INSTANCE_NAME-sbdinitiator
# targetcli saveconfig
```

3. On the primary and secondary nodes, configure the instances as iSCSI initiators.

### SLES

```bash
systemctl enable iscsid
systemctl enable iscsi
systemctl enable sbd
sed -i "s/^InitiatorName=.*/InitiatorName=iqn.2006-04.HOSTNAME-sbdinitiator.local:HOSTNAME-sbdinitiator/" /etc/iscsi/initiatorname.iscsi
systemctl restart iscsid
systemctl restart iscsi
```

### RHEL

```bash
systemctl enable sbd
sudo systemctl enable --now iscsid iscsi
sed -i "s/^InitiatorName=.*/InitiatorName=iqn.2006-04.HOSTNAME-sbdinitiator.local:HOSTNAME-sbdinitiator/" /etc/iscsi/initiatorname.iscsi
systemctl restart iscsid iscsi
```

4. On the primary and secondary nodes, load and enable the `softdog` kernel module:

```bash
modprobe softdog
echo "softdog" | sudo tee /etc/modules-load.d/softdog.conf
```

Adapted (not in the official docs): on RHEL, firewalld is active and the cluster page allows only the `high-availability` service, which does not include iSCSI; on each RHEL node that exposes an iSCSI target, including the third iSCSI target instance, allow TCP port 3260 before the discovery step.

```bash
firewall-cmd --permanent --add-port=3260/tcp
firewall-cmd --reload
```

5. On the primary and secondary nodes, discover and sign in to the iSCSI targets exposed by all three nodes (so the SBD devices appear as local block devices), then enable automatic connection at boot:

```bash
sudo iscsiadm -m discovery --type=st --portal=PRIMARY_INSTANCE_NAME
sudo iscsiadm -m discovery --type=st --portal=SECONDARY_INSTANCE_NAME
sudo iscsiadm -m discovery --type=st --portal=ISCSI_TARGET_INSTANCE_NAME
```

```bash
sudo iscsiadm -m node -T iqn.2006-04.PRIMARY_INSTANCE_NAME-sbdtarget.local:PRIMARY_INSTANCE_NAME-sbdtarget --portal=PRIMARY_INSTANCE_NAME --login
sudo iscsiadm -m node -T iqn.2006-04.SECONDARY_INSTANCE_NAME-sbdtarget.local:SECONDARY_INSTANCE_NAME-sbdtarget --portal=SECONDARY_INSTANCE_NAME --login
sudo iscsiadm -m node -T iqn.2006-04.ISCSI_TARGET_INSTANCE_NAME-sbdtarget.local:ISCSI_TARGET_INSTANCE_NAME-sbdtarget --portal=ISCSI_TARGET_INSTANCE_NAME --login
```

```bash
sudo iscsiadm -m node -T iqn.2006-04.PRIMARY_INSTANCE_NAME-sbdtarget.local:PRIMARY_INSTANCE_NAME-sbdtarget -o update -n node.startup -v automatic
sudo iscsiadm -m node -T iqn.2006-04.SECONDARY_INSTANCE_NAME-sbdtarget.local:SECONDARY_INSTANCE_NAME-sbdtarget -o update -n node.startup -v automatic
sudo iscsiadm -m node -T iqn.2006-04.ISCSI_TARGET_INSTANCE_NAME-sbdtarget.local:ISCSI_TARGET_INSTANCE_NAME-sbdtarget -o update -n node.startup -v automatic
```

6. On the primary node, retrieve the device ID for each SBD node (replace `SBD_NODE_NAME` with the SBD identifier you assigned; an example ID is `/dev/disk/by-id/scsi-36001405a043b0d94eff4a5da93e2bd09`):

Adapted (not in the official docs): `$sbd_device_volume` and the `basename` result are quoted, and the device ID is looked up only when `lsscsi` returns exactly one device for `SBD_NODE_NAME`.

```bash
sbd_device_volume=$(lsscsi | grep " SBD_NODE_NAME" | awk '{print $NF}')
if [ "$(printf '%s\n' "${sbd_device_volume}" | grep -c .)" -eq 1 ]; then
  ls -l /dev/disk/by-id/scsi-3* | grep "$(basename "${sbd_device_volume}")" | awk '{print $9}'
else
  echo "Expected exactly one SBD device for SBD_NODE_NAME" >&2
fi
```

7. On the primary and secondary nodes, configure the SBD daemon. Same commands on SLES and RHEL:

```bash
# SBD_DEVICE_LIST="SBD_DEVICE_1_ID;SBD_DEVICE_2_ID;SBD_DEVICE_3_ID"
# sed -i "s|^#SBD_DEVICE=.*|SBD_DEVICE=\"${SBD_DEVICE_LIST}\"|" /etc/sysconfig/sbd
# sed -i "s|^SBD_WATCHDOG_DEV=.*|SBD_WATCHDOG_DEV=/dev/watchdog|" /etc/sysconfig/sbd
# sed -i "s|^SBD_DELAY_START=.*|SBD_DELAY_START=160|" /etc/sysconfig/sbd
```

From either node create the SBD header for all iSCSI devices (replace `SBD_DEVICE_ID` with the device ID noted before; on RHEL the source writes `"${device_id}"` in place of `"SBD_DEVICE_ID"`):

```text
SBD_TIMEOUT_SECS=60
SBD_MSGWAIT_SECS=120
sbd -d "SBD_DEVICE_ID" -1 "${SBD_TIMEOUT_SECS}" -4 "${SBD_MSGWAIT_SECS}" create
```

On the primary and secondary nodes accommodate `SBD_DELAY_START`:

```bash
mkdir -p /etc/systemd/system/sbd.service.d/
echo -e "[Service]\nTimeoutStartSec=180s" | sudo tee /etc/systemd/system/sbd.service.d/override.conf
```

RHEL only: on the primary and secondary nodes delay fencing through the Corosync unit:

```bash
mkdir -p /etc/systemd/system/corosync.service.d/
echo -e '[Service]\nExecStartPre=/bin/sleep 120\nTimeoutStartSec=140' | tee -a /etc/systemd/system/corosync.service.d/override.conf
```

## Options / Props

| Name | Value | Meaning |
| --- | --- | --- |
| Backstore size | `100M`, `write_back=false` | File-backed SBD device per node under `/iscsi_target/` |
| iSCSI port | `3260` | Portal `0.0.0.0:3260` in the source's `targetcli ls` example |
| `SBD_DELAY_START` | `160` | Set in `/etc/sysconfig/sbd` |
| `SBD_TIMEOUT_SECS` / `SBD_MSGWAIT_SECS` | `60` / `120` | Header timeouts used with `sbd -1` / `-4` |
| `TimeoutStartSec` (sbd.service) | `180s` | Accommodates `SBD_DELAY_START` |
| Example SBD settings | `SBD_PACEMAKER=yes`, `SBD_STARTMODE=always`, `SBD_WATCHDOG_DEV=/dev/watchdog`, `SBD_WATCHDOG_TIMEOUT=5`, `SBD_TIMEOUT_ACTION=flush,reboot`, `SBD_MOVE_TO_ROOT_CGROUP=auto`, `SBD_SYNC_RESOURCE_STARTUP=yes` | Shown in the source's `/etc/sysconfig/sbd` example output |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. The SBD examples assume a third instance (`ISCSI_TARGET_INSTANCE_NAME`) that you create yourself as a separate `google_compute_instance` in a third zone (see the SBD paragraph on hana-scaleup-ha-terraform-deployment.md); the two SAP HANA modules do not create it.
- Source inconsistency: on SLES the SBD header command is written with `SBD_DEVICE_ID`, on RHEL with `${device_id}`; the RHEL text does not define `device_id`, use the device ID noted in the previous step.
- The SBD device list placeholders `SBD_DEVICE_1_ID;SBD_DEVICE_2_ID;SBD_DEVICE_3_ID` are the three device IDs found in step 6.
- The `targetcli`, `iscsiadm`, `sbd ... create` and systemd override commands run as root against a production SAP system; `sbd create` writes SBD headers. Test in a non-production cluster first.
- The source also shows the `targetcli ls` and `/etc/sysconfig/sbd` example outputs; omitted.
- Adapted from the official docs: the RHEL `firewall-cmd --permanent --add-port=3260/tcp` and `--reload` step. It builds on the source step "On the primary and secondary nodes of your HA cluster, run the following commands to discover and sign in to the iSCSI targets exposed by all three nodes of your HA cluster" (`sudo iscsiadm -m discovery --type=st --portal=...`), which uses TCP port 3260, while the RHEL guide's step "In the RHEL images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic" runs only `firewall-cmd --permanent --add-service=high-availability`.
- Adapted from the official docs: the SBD device lookup quotes `$sbd_device_volume` and the `basename` command substitution, and stops with a message when `lsscsi` returns no device or several devices for the SBD node name.

## Related

- [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md)
- [hana-scaleup-ha-fencing.md](./hana-scaleup-ha-fencing.md)
- [hana-scaleup-ha-terraform-deployment.md](./hana-scaleup-ha-terraform-deployment.md)
