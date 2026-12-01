---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Set up fencing, the Corosync restart delay and cluster defaults

Define a `fence_gce` fencing device for each host VM (primary, secondary and majority maker), delay the restart of Corosync after a VM is fenced so the sequence of events is correct, and (RHEL) set the cluster defaults. Run these after the cluster is created on the Pacemaker cluster page. SLES uses `crm configure`; RHEL uses `pcs`. Host names must equal the VM instance names. Order differs by OS: on SLES the source sets up the fencing devices first and then delays the Corosync restart; on RHEL it delays the Corosync restart first, then creates the fencing devices (sections below follow the RHEL order; SLES: do "SLES: fencing device resources" before "Delay the restart of Corosync").

## Signature / Usage

### Delay the restart of Corosync (SLES and RHEL)

On all hosts as root, create a `systemd` drop-in file with `systemctl edit corosync.service`, add the following lines, save, reload with `systemctl daemon-reload` and confirm the `Drop-In` line with `service corosync status`:

```bash
[Service]
ExecStartPre=/bin/sleep 60
```

Automated for all hosts in `nodes.txt`:

Adapted (not in the official docs): the source reads each `nodes.txt` line (`ZONE HOST`) into one variable `HOST` and relies on word splitting of the unquoted `--zone $HOST`; the loop reads `ZONE` and `HOST` separately with `read -r` and quotes them.

```bash
while read -r -u10 ZONE HOST;  do gcloud compute ssh --tunnel-through-iap --quiet --zone "${ZONE}" "${HOST}"   --  "sudo mkdir -p /etc/systemd/system/corosync.service.d/; sudo echo -e '[Service]\nExecStartPre=/bin/sleep 60' | sudo tee -a /etc/systemd/system/corosync.service.d/override.conf; sudo systemctl daemon-reload"; done 10< nodes.txt
```

### SLES: fencing device resources

On the primary host as root, run the first command for each node of the primary cluster, the second for each node of the secondary cluster and the third for the majority maker, then set the location of each fencing device (repeat for all hosts, including the majority maker):

```console
# crm configure primitive STONITH-"PRIMARY_HOST_NAME" stonith:fence_gce \
    op monitor interval="300s" timeout="120s" \
    op start interval="0" timeout="60s" \
    params port="PRIMARY_HOST_NAME" zone="PRIMARY_ZONE" project="PROJECT_ID" \
    pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30
```

```console
# crm configure primitive STONITH-"SECONDARY_HOST_NAME" stonith:fence_gce \
    op monitor interval="300s" timeout="120s" \
    op start interval="0" timeout="60s" \
    params port="SECONDARY_HOST_NAME" zone="SECONDARY_ZONE" project="PROJECT_ID" \
    pcmk_reboot_timeout=300 pcmk_monitor_retries=4
```

```console
# crm configure primitive STONITH-"MAJORITY_MAKER_HOSTNAME" stonith:fence_gce \
    op monitor interval="300s" timeout="120s" \
    op start interval="0" timeout="60s" \
    params port="MAJORITY_MAKER_HOSTNAME" zone="MAJORITY_MAKER_ZONE" project="PROJECT_ID" \
    pcmk_reboot_timeout=300 pcmk_monitor_retries=4
```

```console
# crm configure location LOC_STONITH_"PRIMARY_HOST_NAME" \
    STONITH-"PRIMARY_HOST_NAME" -inf: "PRIMARY_HOST_NAME"
```

### RHEL: fencing devices

RHEL images from Google Cloud include the `fence_gce` fencing agent (list its options with `fence_gce -h`). On the primary host as root create a fencing device and its location constraint for every host including the majority maker (repeat with the right `host-name` and `host-zone`):

```bash
pcs stonith create STONITH-host-name fence_gce \
port=host-name \
zone=host-zone \
project=project-id \
pcmk_host_list=host-name pcmk_reboot_timeout=300 pcmk_monitor_retries=4 \
op monitor interval="300s" timeout="120s" \
op start interval="0" timeout="60s"
```

```bash
pcs constraint location STONITH-host-name avoids host-name
```

Automated for all hosts in `nodes.txt`:

Adapted (not in the official docs): the loop reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted. The loop skips a line whose zone or host name is not a valid Compute Engine name before the values are put into the remote command.

```bash
while read -r -u10 ZONE HOST; do [[ "${ZONE}" =~ ^[a-z0-9-]+$ && "${HOST}" =~ ^[a-z]([-a-z0-9]*[a-z0-9])?$ ]] || continue; gcloud compute ssh "${HOST}" --tunnel-through-iap --quiet --zone "${ZONE}" -- "sudo pcs stonith create STONITH-${HOST} fence_gce project=project-id port=${HOST} zone=${ZONE} pcmk_host_list=${HOST} pcmk_reboot_timeout=300 pcmk_monitor_retries=4 op monitor interval=300s timeout=120s op start interval=0 timeout=60s && sudo pcs constraint location STONITH-${HOST} avoids ${HOST}"; done 10< nodes.txt
```

### RHEL: cluster defaults

As root from any host (set once, applies to the cluster), set the resource defaults, the resource operation timeout and the cluster properties. Check with `pcs resource defaults`, `pcs resource op defaults` and `pcs property list`.

#### RHEL 8.0 and later

```console
# pcs resource defaults update resource-stickiness=1000
# pcs resource defaults update migration-threshold=5000
```

```console
# pcs resource op defaults update timeout=600s
```

#### RHEL 7.6 and later

```console
# pcs resource defaults resource-stickiness=1000
# pcs resource defaults migration-threshold=5000
```

```console
# pcs resource op defaults timeout=600s
```

#### Both RHEL versions

```console
# pcs property set stonith-enabled="true"
# pcs property set stonith-timeout="300s"
```

## Options / Props

| Property | Value | Meaning |
|---|---|---|
| `resource-stickiness` | `1000` (SLES and RHEL) | How likely a service is to stay running where it is; `1000` means very sticky. |
| `migration-threshold` | `5000` (RHEL); `50` (SLES, set on the Pacemaker cluster page) | Failures before a service fails over to another host; high enough to prevent failover for shorter-lived error situations. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- These commands run as root against a production SAP system: fencing makes Pacemaker reboot VMs, and `systemctl` overrides change cluster startup timing. Test in a non-production cluster first. The delay is needed so the correct sequence of events takes place after a fencing action; the Pacemaker timeout for reboots must account for it.
- In the SLES fencing commands, `pcmk_delay_max=30` appears only in the command for the primary cluster nodes, not in the secondary or majority maker commands (copied as written).
- If you changed host names so they no longer equal the VM instance names, the RHEL fencing steps don't apply as written; see https://access.redhat.com/articles/3479821.
- The source also shows the example output of `service corosync status`; not repeated here. The SLES guide documents fencing under "Set up fencing"; the RHEL guide documents the defaults under "Set the cluster defaults".
- OS differences:

| Item | SLES | RHEL |
|---|---|---|
| Fence device | `stonith:fence_gce` via `crm configure primitive` | `fence_gce` via `pcs stonith create` |
| Resource defaults | `crm configure rsc_defaults migration-threshold="50"` and `resource-stickiness="1000"` (Pacemaker cluster page) | `migration-threshold=5000`, `resource-stickiness=1000` |

- Boundary: IAM permissions and service accounts for `fence_gce` by `gcp-foundation`; gcloud `compute` ssh by `gcp-compute`.
- Adapted from the official docs: the `nodes.txt` loops read `ZONE` and `HOST` with `read -r`, quote them, and no longer rely on word splitting of one variable.

## Related

- [hana-scaleout-ha-pacemaker-cluster.md](./hana-scaleout-ha-pacemaker-cluster.md)
- [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md)
- [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md)
