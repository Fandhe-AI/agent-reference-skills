---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Set up fencing and cluster defaults

Define a fencing (STONITH) resource for each compute instance of the HA cluster, using either the `fence_gce` fence agent provided by Google Cloud or SBD-based fencing, constrain each fencing device away from its own host VM, set general cluster properties, and delay the restart of Corosync after a node is fenced so that the correct sequence of events occurs. Pacemaker's reboot timeout is adjusted for that delay. On RHEL the resource and operation defaults are a separate section (after the HA/DR hooks); on SLES they are part of "Configure the cluster".

## Signature / Usage

### fence_gce based fencing

#### SLES

On the primary site compute instance as root (the cluster is not yet in maintenance mode here):

```console
# crm configure primitive STONITH-"primary-host-name" stonith:fence_gce \
op monitor interval="300s" timeout="120s" \
op start interval="0" timeout="60s" \
params port="primary-host-name" zone="primary-zone" project="project_id" \
pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30
```

```console
# crm configure primitive STONITH-"secondary-host-name" stonith:fence_gce \
op monitor interval="300s" timeout="120s" \
op start interval="0" timeout="60s" \
params port="secondary-host-name" zone="secondary-zone" project="project_id" \
pcmk_reboot_timeout=300 pcmk_monitor_retries=4
```

Constrain each fencing device to the other host VM:

```console
# crm configure location LOC_STONITH_"primary-host-name" \
STONITH-"primary-host-name" -inf: "primary-host-name"
# crm configure location LOC_STONITH_"secondary-host-name" \
STONITH-"secondary-host-name" -inf: "secondary-host-name"
```

#### RHEL

RHEL images provided by Google Cloud include a `fence_gce` agent. The following steps require that the hostnames and VM instance names are the same (otherwise see [Installing and Configuring a Red Hat Enterprise Linux 7.6 (and later) High-Availability Cluster on Google Compute Cloud](https://access.redhat.com/articles/3479821)). Create a fencing device for each host as root:

```console
# pcs stonith create primary-fence-name fence_gce \
  port=primary-host-name \
  zone=primary-host-zone \
  project=project-id \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30 \
  op monitor interval="300s" timeout="120s" \
  op start interval="0" timeout="60s"
```

```console
# pcs stonith create secondary-fence-name fence_gce \
  port=secondary-host-name \
  zone=secondary-host-zone \
  project=project-id \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 \
  op monitor interval="300s" timeout="120s" \
  op start interval="0" timeout="60s"
```

```console
# pcs constraint location primary-fence-name avoids primary-host-name
# pcs constraint location secondary-fence-name avoids secondary-host-name
```

Test the secondary fencing device (shut down the secondary VM, then restart it), then repeat from the secondary host with the primary host's values, and check `pcs status`:

```console
# fence_gce -o off -n secondary-host-name --zone=secondary-host-zone
```

```console
# fence_gce -o on -n secondary-host-name --zone=secondary-host-zone
```

```console
# pcs status
```

### SBD based fencing

#### SLES

```console
# crm configure primitive STONITH-PRIMARY_INSTANCE_NAME stonith:external/sbd \
  op monitor interval="300s" timeout="120s" \
  op start interval="0" timeout="60s" \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30
```

```console
# crm configure primitive STONITH-SECONDARY_INSTANCE_NAME stonith:external/sbd \
  op monitor interval="300s" timeout="120s" \
  op start interval="0" timeout="60s" \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4
```

Constrain each fencing device to the other host VM, with the device names created above:

Adapted (not in the official docs): the source reuses the `fence_gce` location commands, whose device names (`STONITH-"primary-host-name"`) do not match the SBD devices created above.

```console
# crm configure location LOC_STONITH_PRIMARY_INSTANCE_NAME \
STONITH-PRIMARY_INSTANCE_NAME -inf: "primary-host-name"
# crm configure location LOC_STONITH_SECONDARY_INSTANCE_NAME \
STONITH-SECONDARY_INSTANCE_NAME -inf: "secondary-host-name"
```

#### RHEL

```console
# pcs stonith create STONITH-"PRIMARY_INSTANCE_NAME" fence_sbd \
  devices="SBD_DEVICE_LIST_COMMA_SEPARATE" \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30 \
  op monitor interval=300 timeout=120 \
  op start interval=0 timeout=60s
```

```console
# pcs stonith create STONITH-"SECONDARY_INSTANCE_NAME" fence_sbd \
  devices="SBD_DEVICE_LIST_COMMA_SEPARATE" \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 \
  op monitor interval=300 timeout=120 \
  op start interval=0 timeout="60s"
```

Adapted (not in the official docs): the location constraints use the SBD fencing devices created above (`STONITH-"PRIMARY_INSTANCE_NAME"`, `STONITH-"SECONDARY_INSTANCE_NAME"`); the source reuses the `fence_gce` placeholders `primary-fence-name` / `secondary-fence-name`.

```console
# pcs constraint location STONITH-"PRIMARY_INSTANCE_NAME" avoids primary-host-name
# pcs constraint location STONITH-"SECONDARY_INSTANCE_NAME" avoids secondary-host-name
```

### Cluster properties and defaults

#### SLES

Connect to the primary compute instance as root, put the cluster in maintenance mode and set the general properties:

```console
# crm configure property maintenance-mode="true"
```

```console
# crm configure property stonith-timeout="300s"
# crm configure property stonith-enabled="true"
# crm configure rsc_defaults resource-stickiness="1000"
# crm configure rsc_defaults migration-threshold="5000"
# crm configure op_defaults timeout="600"
```

#### RHEL

Set up migration thresholds and stickiness (once, on either host as root; applies to the cluster). Start the cluster, `fence_gce` based fencing:

```console
# pcs cluster start --all #start the cluster
```

SBD based fencing:

```bash
# pcs cluster start --all --request-timeout 165
#start the cluster
```

```console
# pcs resource defaults resource-stickiness=1000
# pcs resource defaults migration-threshold=5000
```

```console
# pcs resource op defaults timeout=600s
```

```console
# pcs property set stonith-enabled="true"
# pcs property set stonith-timeout="300s"
```

### Delay the restart of Corosync after fencing

Create a `systemd` drop-in file on both nodes (SLES: on the primary, then repeat on the secondary; RHEL: on both hosts as root), add the lines below, save, reload systemd and confirm the drop-in with `service corosync status`. RHEL with SBD-based fencing: skip this step; the SBD page already sets `ExecStartPre=/bin/sleep 120` and `TimeoutStartSec=140` for the same unit, and a second `ExecStartPre` would add 60 seconds and exceed the 140-second start timeout:

```bash
systemctl edit corosync.service
```

```text
[Service]
ExecStartPre=/bin/sleep 60
```

```bash
systemctl daemon-reload
```

```bash
service corosync status
```

## Options / Props

| Setting | Value | Notes |
| --- | --- | --- |
| `pcmk_reboot_timeout` | `300` | Fence device parameter, all variants |
| `pcmk_monitor_retries` | `4` | Fence device parameter, all variants |
| `pcmk_delay_max` | `30` | Only on the primary host's fence device |
| `op monitor` | `interval="300s" timeout="120s"` | `fence_gce` and SBD fence devices |
| `op start` | `interval="0" timeout="60s"` | Fence devices |
| `stonith-timeout` / `stonith-enabled` | `300s` / `true` | Cluster properties |
| `resource-stickiness` / `migration-threshold` | `1000` / `5000` | A value of `1000` means the service is very sticky; `5000` is high enough to prevent failover for shorter-lived error situations |
| Operation timeout default | `600` (SLES `op_defaults timeout="600"`, RHEL `timeout=600s`) | Resource operation timeout default |
| Corosync start delay | `ExecStartPre=/bin/sleep 60` | Drop-in `[Service]` section; with SBD on RHEL a longer delay is set in the SBD page |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- RHEL resource defaults: the scale-out RHEL guide (https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-12-24) uses `pcs resource defaults update ...` and `pcs resource op defaults update ...` for RHEL 8.0 and later, and the form without `update` for RHEL 7.6 and later; the scale-up guide used here gives only the form without `update`.
- Merged SLES / RHEL page. Fencing, `crm configure`, `pcs`, `fence_gce -o off` (powers a VM off), cluster properties and cluster start commands change a running production SAP cluster; test them in a non-production cluster first.
- RHEL with SBD-based fencing: the SBD page writes `ExecStartPre=/bin/sleep 120` and `TimeoutStartSec=140` into `/etc/systemd/system/corosync.service.d/override.conf` with `tee -a`, and this section's `systemctl edit corosync.service` then writes `ExecStartPre=/bin/sleep 60` into a drop-in for the same unit (the source's `service corosync status` output lists `override.conf`). Both `ExecStartPre` lines would run in sequence (180 seconds, over `TimeoutStartSec=140`); the source does not reconcile them, so this page tells RHEL SBD setups to skip the 60-second drop-in and keep the SBD page's values.
- The RHEL fence test `fence_gce -o off -n secondary-host-name` shuts down the secondary VM: you lose connectivity to it until you restart it with `-o on`.
- You can check the RHEL defaults with `pcs resource defaults`, `pcs resource op defaults` and `pcs property list`.
- Corrected from the official docs: the RHEL SBD section's `pcs` constraint lines use the `fence_gce` placeholders `primary-fence-name` / `secondary-fence-name`, while the devices are created as `STONITH-"PRIMARY_INSTANCE_NAME"` / `STONITH-"SECONDARY_INSTANCE_NAME"`; the constraints above use the created names. Likewise the SLES SBD section says to reuse the `fence_gce` `crm configure location` commands, whose device names do not match `STONITH-PRIMARY_INSTANCE_NAME` / `STONITH-SECONDARY_INSTANCE_NAME`; the SLES SBD constraints above use the created names.
- The source also shows example `pcs status` output for the fencing devices; omitted. SBD fencing also needs the SBD LUN and iSCSI setup in the SBD page.

## Related

- [hana-scaleup-ha-sbd.md](./hana-scaleup-ha-sbd.md)
- [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md)
- [hana-scaleup-ha-cluster-resources.md](./hana-scaleup-ha-cluster-resources.md)
