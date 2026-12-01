---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide
---

# SAP HANA high-availability planning: options, OS-native clusters and cluster settings

Overview of the options for a high-availability (HA) SAP HANA system on Google Cloud: Google Cloud and SAP HA features, Pacemaker-based OS clusters (resource agents, fencing, SBD), storage and replication, and the recommended Corosync, resource timeout and fencing settings. The guide covers HA for SAP HANA only (HA for SAP NetWeaver is a separate planning guide) and does not replace SAP documentation.

## Signature / Usage

### OS-native HA clusters

Linux OS clustering gives application and guest awareness and automates recovery. The HA principles of non-cloud environments apply, but fencing and virtual IPs are implemented differently. You can use Red Hat or SUSE HA distributions. Manual configuration guides: HA scale-up on RHEL (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel`); on SLES scale-up (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles`) and scale-out (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-sles`). Automated options are listed in `hana-architectures-automation.md`.

Cluster resource agents: Red Hat and SUSE provide resource agents for Google Cloud with their Pacemaker implementations. They manage fencing, VIPs implemented with routes or alias IPs, and storage actions. Google Cloud periodically provides companion resource agents for HA clusters for SAP for updates not yet in the base OS agents; when needed, the deployment procedures include a step for downloading them.

### Fencing agents

Fencing on Compute Engine takes the form of STONITH, which gives each member of a two-node cluster the ability to restart the other node. Google Cloud provides:

- (Recommended) the `fence_gce` agent, packaged with the SAP-certified Red Hat and SUSE distributions.
- (Legacy) the `gcpstonith` agent, for Linux distributions that do not include `fence_gce`.

For Pacemaker-managed Linux scale-up HA clusters you can also use STONITH Block Device (SBD) fencing: a node-level mechanism using a shared block storage device and a watchdog timer to trigger a node's self-termination. Google Cloud recommends three disk-based SBD devices, the most reliable SBD option. SBD deployment for scale-up HA is described in "Terraform: SAP HANA scale-up high-availability cluster configuration guide" (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment`).

The fencing agents reboot VMs by making a reset call to the Compute Engine API, authenticating with the VM's service account. That service account must have a role with the permissions listed below; the predefined Compute Instance Admin role contains all of them. To limit the reboot permission to the target node, configure resource-based access (`https://docs.cloud.google.com/iam/docs/configuring-resource-based-access`).

### Storage and replication

An HA configuration uses synchronous SAP HANA System Replication to keep the primary and secondary databases in sync; the standard OS resource agents manage replication during failover (starting, stopping, switching active and standby roles). For shared file storage, NFS- or SMB-based filers can be used: Filestore (Regional tier, formerly Enterprise, for multi-zone; Basic tier for single-zone), the Premium or Extreme service level of Google Cloud NetApp Volumes, or a third-party solution. Compute Engine regional persistent disks (synchronously replicated across zones) are not supported for database storage in SAP HA systems, but can be used with NFS file servers.

### Resource `interval` and `timeout` settings

When you define a cluster resource you set `interval` and `timeout` values (seconds) for operations (`op`). The values suggested in the Google Cloud guides account for Compute Engine live migration maintenance events. Evaluate them when you test the cluster, particularly with live migration testing, because live migration duration varies with machine type and utilization.

```text
primitive rsc_SAPHanaTopology_HA1_HDB00 ocf:suse:SAPHanaTopology \
 operations \$id="rsc_sap2_HA1_HDB00-operations" \
 op monitor interval="10" timeout="600" \
 op start interval="0" timeout="600" \
 op stop interval="0" timeout="300" \
 params SID="HA1" InstanceNumber="00"

clone cln_SAPHanaTopology_HA1_HDB00 rsc_SAPHanaTopology_HA1_HDB00 \
 meta is-managed="true" clone-node-max="1" target-role="Started" interleave="true"
```

### Testing your HA cluster

After the cluster and SAP HANA systems are deployed in your test environment, simulate failure scenarios: shut down the VM; create a kernel panic; shut down the application; interrupt the network between the instances. Also simulate a Compute Engine live migration event on the primary host to confirm that it does not trigger a failover, for example with `gcloud compute instances simulate-maintenance-event` (`https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event`).

### Logging and monitoring

Resource agents can propagate logs to Google Cloud Observability (bash implementations use `gcloud logging`). Install the Cloud Logging agent to capture default system logs, including Pacemaker and clustering services, and use Cloud Monitoring uptime checks to monitor service endpoint availability.

## Options / Props

### Features that provide high availability

| Feature | Description |
| --- | --- |
| Compute Engine live migration | Automatically migrates the instance away from infrastructure maintenance with no user intervention; a recovered instance is identical (instance ID, private IP, metadata, storage). In multi-host systems the `/hana/shared` NFS volume can be inaccessible for up to a few seconds during the master host's live migration. By default instances live migrate; Google recommends not changing this. |
| Compute Engine automatic restart | Restarts the instance if it terminates for maintenance or crashes from a hardware issue. On by default; Google recommends not changing this. |
| SAP HANA Service Auto-Restart | SAP watchdog that restarts a disabled SAP HANA service, which reloads data into memory. |
| SAP HANA Backups | Copies of database data to reconstruct the database to a point in time. |
| SAP HANA Storage Replication | Not supported on Google Cloud; consider Compute Engine persistent disk snapshots instead. |
| SAP HANA Host Auto-Failover | Local fault recovery in a scale-out system with one or more standby hosts. |
| SAP HANA System Replication | Configure one or more systems to take over for the primary in HA or DR scenarios. |
| SAP HANA Fast Restart option (Recommended) | Reduces restart time when SAP HANA terminates but the OS remains running; see the HA deployment guides for enabling it. |
| SAP HANA HA/DR provider hooks (Recommended) | SAP HANA notifies the Pacemaker cluster of certain events to improve failure detection; requires `SAP HANA 2.0 SPS 03` or later. |

### Required IAM permissions for fencing agents

| Permission |
| --- |
| `compute.instances.get` |
| `compute.instances.list` |
| `compute.instances.reset` |
| `compute.instances.start` |
| `compute.instances.stop` |
| `compute.zoneOperations.get` |
| `logging.logEntries.create` |
| `compute.zoneOperations.list` |

### Corosync `totem` parameters in `corosync.conf` (recommended starting values)

Consider these a starting point for tuning; confirm that failure detection sensitivity suits your systems. The automation scripts set the recommended values.

| Parameter | Recommended value | Impact of changing the value |
| --- | --- | --- |
| `join` | 60 (ms) | Increases how long the node waits for `join` messages in the membership protocol. |
| `max_messages` | 20 | Increases the maximum number of messages that might be sent by the node after receiving the token. |
| `token` | 20000 (ms) | Increases how long the node waits for a `totem` token before declaring token loss; more tolerant of momentary events such as live migration, but slower failure detection. Also determines the default of `consensus`. |
| `consensus` | N/A | Omit it. When not specified Corosync sets it to 1.2 times `token` (24000 with `token` 20000). If you set it explicitly, make sure it is `24000` or `1.2*token`, whichever is greater. |
| `token_retransmits_before_loss_const` | 10 | Increases the number of token retransmits before the node concludes the recipient failed. |
| `transport` | SLES: `udpu`; RHEL 8 or later: `knet`; RHEL 7: `udpu` | The transport mechanism used by corosync. |

### Effect of `timeout` per resource operation

| Resource operation | Timeout action |
| --- | --- |
| `monitor` | If exceeded, the status typically reports failed and the resource is considered failed; the cluster attempts recovery, which can include a failover. A failed monitor operation is not retried. |
| `start` | If the resource fails to start before the timeout, the cluster attempts to restart it, as dictated by the resource's on-fail action. |
| `stop` | If the resource does not respond to a stop operation before the timeout, a fencing event is triggered. |

### Fencing resource settings

| Parameter | Recommended value | Details |
| --- | --- | --- |
| `pcmk_reboot_timeout` | 300 (seconds) | Timeout for reboot actions. Must be greater than the sum of the Corosync `token` timeout, the Corosync `consensus` timeout and the time a reboot takes to complete, including any delay attribute. |
| `pcmk_monitor_retries` | 4 | Maximum number of times to retry the `monitor` command within the timeout period. |
| `pcmk_delay_max` | 30 (seconds) | Random delay for fencing actions so nodes do not fence each other at the same time. Enable it on only one of the fencing resources in a two-node HANA scale-up HA cluster; in a scale-out HA cluster enable it on all nodes that are part of a site (primary or secondary). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corosync parameter guidance for the guides: RHEL "Edit the corosync.conf default settings" (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel#edit_the_corosyncconf_default_settings`), SLES "Create the Corosync configuration files" (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles#create_the_corosync_configuration_files`). The defaults of these parameters differ between Linux distributions; see your distribution's documentation.
- The source writes the crm example with `\$id=` (escaped dollar sign) and in a fence without a language tag; it is copied verbatim and shown as `text`.
- The source labels `fence_gce` "(Recommended)" and `gcpstonith` "(Legacy)": "which you can use with Linux distributions that don't include the `fence_gce` agent."
- Cluster commands, fencing and STONITH, failover tests (VM shutdown, kernel panic, network interruption) act on a production SAP system: test them in a non-production cluster first.
- Compute Engine live migration, `gcloud compute instances simulate-maintenance-event` and IAM roles for compute (for example Compute Instance Admin) belong to the `gcp-compute` skill; Cloud Logging and Monitoring belong to `gcp-observability`.
- HA for SAP NetWeaver is covered by the NetWeaver planning guide: `https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide`.
- Adapted from the official docs: the source's `totem` table also lists `secauth` with the value `off`, which disables authentication and encryption of all `totem` messages; that row is not reproduced as a setting here. Keep cluster message authentication as your OS vendor's documentation describes.

## Related

- [hana-ha-planning-vip.md](./hana-ha-planning-vip.md)
- [hana-host-auto-failover.md](./hana-host-auto-failover.md)
- [hana-dr-planning.md](./hana-dr-planning.md)
- [hana-architectures-automation.md](./hana-architectures-automation.md)
