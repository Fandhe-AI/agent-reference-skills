---
source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning
---

# SAP NetWeaver on Bare Metal Solution: high availability and disaster recovery

Requirements and recommendations for high-availability clusters and disaster recovery of SAP NetWeaver on Bare Metal Solution servers. For a high-availability cluster you use two identical servers in the same Bare Metal Solution regional extension and the Pacemaker cluster resource manager provided by your Linux operating system vendor. Both RHEL and SLES include the `fence_gce` fencing agent, which can reset Bare Metal Solution servers to avoid split brain scenarios.

## Signature / Usage

Configure clustering or a suitable HA solution for business critical workloads; for Linux the source recommends Pacemaker clustering for SAP NetWeaver HA configurations. Set up the cluster by following your OS vendor's instructions, with these requirements and recommendations:

- Floating virtual IP addresses: use the standard IPaddr2 cluster resource, which uses address resolution updates in combination with Bare Metal Solution networking.
- Fencing, two options: network-based fencing and, if supported by your OS, storage-based fencing (SBD).
- Shared file storage for volumes like `/sapmnt`: use the NFS file-sharing solution that you can order with the servers (https://docs.cloud.google.com/bare-metal/docs/bms-nfs) or a self-managed NFS cluster service configured with the Pacemaker cluster.

### Fencing with the `fence_gce` agent

Use it if your operating system does not support a software-based watchdog with SBD fencing; if your OS supports a software watchdog with SBD, use SBD instead. When it initiates a failover the agent calls the Bare Metal Solution API to reset the failed server, so you provide an IAM service account for the agent and store its key on the Bare Metal Solution server. You enable and configure the agent when you define the HA cluster resources; the agent in earlier RHEL or SLES versions might not support Bare Metal Solution (how to confirm: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment#configure_the_fencing_device). Example fencing device on SUSE, as shown in the deployment guide:

```bash
crm configure primitive STONITH-"server_name" stonith:fence_gce \
 op monitor interval="300s" timeout="60s" on-fail="restart" \
 op start interval="0" timeout="60s" onfail="restart" \
 params port="server_name" zone="Google_Cloud_zone" project="Google_Cloud_project_ID" \
   baremetalsolution="true" method="cycle" \
   serviceaccount="file_path/key_file.json"
```

### Fencing with SBD and shared block storage

For HA clusters for SAP HANA in Bare Metal Solution, Google Cloud recommends SBD with shared block storage for communication. When you place the order, tell your Google Cloud sales representative that you intend to configure an HA cluster with SBD fencing; when the servers are provisioned, three 50 GB volumes are added for the SBD message exchange, used exclusively by the SBD service. Follow the configuration guide from your OS vendor (SUSE HA guides: https://documentation.suse.com/sbp/all/); Google Cloud gives guidance only for identifying and validating the storage devices (https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment#sbd-fencing-validate-devices).

### Disaster recovery

A DR setup for an SAP system in Bare Metal Solution needs two server configurations, each in a different Bare Metal Solution regional extension. For system refreshes use a backup and restore method; snapshots are not supported. Select a Google Cloud region for the recovery site that includes a Bare Metal Solution regional extension, is as close to the primary site as possible, and is different from the primary site's region (availability: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning#netweaver_bms_availability).

## Options / Props

### Software watchdog requirement for SBD fencing

| Operating system | Software watchdog in cloud environments |
| --- | --- |
| Bare Metal Solution | Requires SBD fencing mechanisms to use a software-based watchdog; not all operating systems support one in cloud environments |
| RHEL | Does not support a software watchdog in cloud environments (https://access.redhat.com/articles/2800691, Support Policies for RHEL High Availability Clusters - `sbd` and `fence_sbd`) |
| SLES | Supports a software-based watchdog (`softdog`) with SBD fencing; for example for SLES 15 SP3 see https://documentation.suse.com/sle-ha/15-SP3/html/SLE-HA-all/cha-ha-storage-protect.html#sec-ha-storage-protect-sw-watchdog |

### IAM permission required by `fence_gce`

| Item | Value |
| --- | --- |
| Permission | `baremetalsolution.service.resetInstance` |
| Predefined roles that include it | `roles/baremetalsolution.editor`, `roles/baremetalsolution.admin` |
| Key storage | The service account key is stored on the Bare Metal Solution server |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment (the `fence_gce` fencing device on SUSE); the planning page has no code block of its own.
- The SBD recommendation sentence is written in the source for "HA clusters for SAP HANA in Bare Metal Solution" although this page covers SAP NetWeaver; the source gives no separate NetWeaver recommendation. The `fence_gce` SUSE example is the only code the source shows; for RHEL follow the OS vendor's instructions (RHEL does not support a software watchdog in cloud environments, per the table above).
- Network-based fencing: you must use the `fence_gce` agent provided with your Linux operating system, which issues a Google Cloud API request to reset failed servers. SBD (for example on SLES) requires additional shared storage for the SBD volumes, attached to both servers as a multi-path Fiber Channel device.
- `crm configure` and fencing settings change a production SAP HA cluster; test them in a non-production cluster first. The service account key file lets the agent reset servers: keep it in a secure location on the servers, as the deployment guide says.
- Bare Metal Solution API roles (`roles/baremetalsolution.*`) belong to the `gcp-compute` skill; the Bare Metal Solution API reference is in the product documentation (https://docs.cloud.google.com/bare-metal/docs).

## Related

- [netweaver-on-bms-planning.md](./netweaver-on-bms-planning.md)
- [netweaver-on-bms-deployment-ha.md](./netweaver-on-bms-deployment-ha.md)
