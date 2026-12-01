---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment
---

# SAP HANA scale-out HA cluster on SLES with Terraform: verify the deployment

Verifying the HA cluster involves checking Logging, the VM and SAP HANA installation, the cluster configuration, the load balancer and instance group health, and the SAP HANA system in SAP HANA Studio (or SAP HANA Cockpit), then performing a failover test.

## Signature / Usage

### Check the logs

In Cloud Logging, open Logs Explorer and filter with Resource set to Global. If the Global option is missing, enter this query:

```text
resource.type="global"
"Deployment"
```

- If `"--- Finished"` is displayed, deployment processing is complete.
- If you see a quota error, increase the quotas that do not meet the SAP HANA requirements, delete the deployment from the working directory, and rerun the deployment (enter `yes` when prompted):

```bash
terraform destroy
```

### Check the VM and the SAP HANA installation

Connect to each VM by SSH and switch to root:

```bash
sudo su -
```

Confirm the output includes the `/hana` directories such as `/hana/data` (the source shows example output):

```bash
df -h
```

Check the status of the new cluster. The primary and secondary SAP HANA VMs and the majority maker instance are started, and `example-ha-vm1` is the active primary:

```bash
crm status
```

Example output for SLES for SAP 15 SP6 or SP7. The resource names in the sample contain the instance number `22` (`..._HA1_HDB22`), while the deployment example on the previous page sets `sap_hana_instance_number = 00`; on your system the names carry your own `sap_hana_instance_number`:

```text
example-ha-vm1:~ # crm status
Cluster Summary:
* Stack: corosync
* Current DC: example-ha-vm1 (version 2.1.2+20211124.ada5c3b36-150400.4.9.2-2.1.2+20211124.ada5c3b36) - partition with quorum
* Last updated: Mon Oct  7 22:57:59 2024
* Last change:  Mon Oct  7 22:57:03 2024 by root via crm_attribute on example-ha-vm1
* 7 nodes configured
* 30 resources configured

Node list:
* Online: [ example-ha-vm1 example-ha-vm1w1 example-ha-vm1w2 example-ha-vm2 example-ha-vm2w1 example-ha-vmw2 example-ha-mj ]

Full list of resources:
* STONITH-example-ha-vm1   (stonith:fence_gce):  Started example-ha-vm1w2
* STONITH-example-ha-vm1w1 (stonith:fence_gce):  Started example-ha-vm1
* STONITH-example-ha-vm1w2 (stonith:fence_gce):  Started example-ha-vm2
* STONITH-example-ha-mj      (stonith:fence_gce):  Started example-ha-vm1w2
* STONITH-example-ha-vm2   (stonith:fence_gce):  Started example-ha-vm2w1
* STONITH-example-ha-vm2w1 (stonith:fence_gce):  Started example-ha-vm2w2
* STONITH-example-ha-vm2w2 (stonith:fence_gce):  Started example-ha-mj
* Clone Set: cln_SAPHanaTopology_HA1_HDB22 [rsc_SAPHanaTopology_HA1_HDB22]
 * Started: [ example-ha-vm1 example-ha-vm1w1 example-ha-vm1w2 example-ha-vm2 example-ha-vm2w1 example-ha-vm2w2 ]
 * Stopped: [ example-ha-mj ]
* Resource Group: g-primary
 * rsc_vip_int-primary        (ocf::heartbeat:IPaddr2):       Started example-ha-vm1
 * rsc_healthcheck-primary    (ocf::heartbeat:anything):      Started example-ha-vm1
* Clone Set: mst_SAPHana_HA1_HDB22 [rsc_SAPHana_HA1_HDB22] (promotable)
 * Masters: [ example-ha-vm1 ]
 * Slaves: [ example-ha-vm1w1 example-ha-vm1w2 example-ha-vm2 example-ha-vm2w1 example-ha-vm2w2 ]
 * Stopped: [ example-ha-mj ]
* Clone Set: cln_SAPHanaFileSystem_HA1_HDB22 [rsc_SAPHanaFileSystem_HA1_HDB22]
 * Started: [ example-ha-vm1 example-ha-vm1w1 example-ha-vm1w2 example-ha-vm2 example-ha-vm-2w1 example-ha-vm-2w2 ]
 * Stopped: [ example-ha-mj ]
```

Switch to the SAP admin user (replace `SID_LC` with the lowercase `sap_hana_sid` value from `sap_hana_ha.tf`) and confirm that the SAP HANA services such as `hdbnameserver` and `hdbindexserver` are running:

```bash
su - SID_LCadm
```

```bash
HDB info
```

### Check the cluster configuration

Compare the cluster settings, as displayed by the cluster software and in the cluster configuration file, with the examples created by the automation scripts. Cluster resources:

```bash
crm config show
```

Cluster configuration file:

```bash
cat /etc/corosync/corosync.conf
```

### Clean up and retry a failed deployment

Resolve the errors, go to the directory containing the Terraform configuration file used for the deployment, and delete all resources of the deployment. When prompted to approve, enter `yes`, then retry the deployment:

```bash
terraform destroy
```

## Options / Props

### Load balancer and instance group health

| Check | Expected result |
|---|---|
| Load balancer list | A load balancer exists for the HA cluster. Disregard the warning `1 backend service is unhealthy`: in an HA cluster the load balancer only registers the active node as healthy. |
| Backend instance groups, Healthy column | One instance group shows **1 of 1** and the other **0 of 1**; after a failover **1 of 1** switches to the new active instance group. |

### SAP HANA Studio checks

| Check | Expected result |
|---|---|
| Host Name (Specify System panel) | The floating (VIP) IP address. |
| Database user authentication | The database superuser name and the password given in `sap_hana_system_password`. |
| Operational Status | `All services started` |
| System Replication Status | `All services are active and in sync` |
| REPLICATION_MODE (System Replication tab) | `SYNCMEM` (synchronous replication) |

### Differences between the source's cluster configuration examples by SLES version

| Item | SLES for SAP 15 SP5 or earlier | SLES for SAP 15 SP6 or SP7 / 16 or later |
|---|---|---|
| `crm status` resource counts | 7 nodes, 23 resource instances configured | 7 nodes, 30 resources configured |
| Resources in the example output | `rsc_vip_hc-primary`, `msl_SAPHana_*` | `rsc_healthcheck-primary`, `mst_SAPHana_*`, plus `cln_SAPHanaFileSystem_*` |
| `corosync.conf` `transport` | `udpu` | `udpu` for 15 SP6 or SP7; `knet` for 16 or later |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the `crm status` outputs for SLES for SAP 15 SP6 or SP7 and 16 or later show instance number `22` (`HDB22`) and some host names such as `example-ha-vmw2` and `example-ha-vm-2w1`, while the example configuration and the 15 SP5 outputs use instance number `00`; the page keeps the source text.
- Omitted blocks: the `df -h` example output, the SLES for SAP 15 SP5 or earlier and 16 or later `crm status` outputs, and the `crm config show` and `corosync.conf` example outputs for each SLES generation (the node list, seven `fence_gce` STONITH primitives, `SAPHanaController` / `SAPHanaTopology` primitives, `SAPHanaCon_not_on_mm` and `SAPHanaTop_not_on_mm` location constraints that keep the SAP HANA resources off the majority maker, and `stonith-timeout=300s`, `concurrent-fencing=true`). Console steps are not reproduced.
- The source's SAP HANA Studio steps apply equally to SAP HANA Cockpit. If the tool is in a different region than the SAP HANA system, modify the load balancer forwarding rule to allow global access (https://docs.cloud.google.com/load-balancing/docs/internal/setting-up-internal#ilb-global-access).
- `terraform destroy` deletes all resources of the deployment; the source says to run it only to clean up a failed installation.
- These commands run as root against a production SAP system's cluster; test them in a non-production cluster first.

## Related

- [hana-scaleout-ha-tf-overview.md](./hana-scaleout-ha-tf-overview.md)
- [hana-scaleout-ha-tf-deploy.md](./hana-scaleout-ha-tf-deploy.md)
- [hana-scaleout-ha-tf-failover-post.md](./hana-scaleout-ha-tf-failover-post.md)
- [hana-scaleup-ha-tf-verify.md](./hana-scaleup-ha-tf-verify.md)
