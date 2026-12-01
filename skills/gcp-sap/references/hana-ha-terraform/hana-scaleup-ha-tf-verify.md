---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment
---

# SAP HANA scale-up HA cluster with Terraform: verify the deployment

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

Connect to each VM by SSH and change to root:

```bash
sudo su -
```

Run `df -h` and confirm the output includes the `/hana` directories such as `/hana/data` (the source shows RHEL and SLES example output). Check the cluster status with `pcs status` (RHEL) or `crm status` (SLES); both VMs are started. In the SLES example `example-ha-vm1` is the active primary; the RHEL example shows the cluster after a takeover, with `example-ha-vm2` as master (VIP and health check on `example-ha-vm2`) and earlier failed actions on `example-ha-vm1`, so do not read it as the expected initial state.

RHEL example output (`fence_gce`):

```text
[root@example-ha-vm1 ~]# pcs status
Cluster name: hacluster
Cluster Summary:
  * Stack: corosync
  * Current DC: example-ha-vm1 (version 2.0.3-5.el8_2.4-4b1f869f0f) - partition with quorum
  * Last updated: Wed Jul  7 23:05:11 2021
  * Last change:  Wed Jul  7 23:04:43 2021 by root via crm_attribute on example-ha-vm2
  * 2 nodes configured
  * 8 resource instances configured

Node List:
  * Online: [ example-ha-vm1 example-ha-vm2 ]

Full List of Resources:
  * STONITH-example-ha-vm1      (stonith:fence_gce):    Started example-ha-vm2
  * STONITH-example-ha-vm2      (stonith:fence_gce):    Started example-ha-vm1
  * Resource Group: g-primary:
    * rsc_healthcheck_HA1       (service:haproxy):      Started example-ha-vm2
    * rsc_vip_HA1_00    (ocf::heartbeat:IPaddr2):       Started example-ha-vm2
  * Clone Set: SAPHanaTopology_HA1_00-clone [SAPHanaTopology_HA1_00]:
    * Started: [ example-ha-vm1 example-ha-vm2 ]
  * Clone Set: SAPHana_HA1_00-clone [SAPHana_HA1_00] (promotable):
    * Masters: [ example-ha-vm2 ]
    * Slaves: [ example-ha-vm1 ]

Failed Resource Actions:
  * rsc_healthcheck_HA1_start_0 on example-ha-vm1 'error' (1): call=29, status='complete', exitreason='', last-rc-change='2021-07-07 21:07:35Z', queued=0ms, exec=2097ms
  * SAPHana_HA1_00_monitor_61000 on example-ha-vm1 'not running' (7): call=44, status='complete', exitreason='', last-rc-change='2021-07-07 21:09:49Z', queued=0ms, exec=0ms

Daemon Status:
  corosync: active/enabled
  pacemaker: active/enabled
  pcsd: active/enabled
```

SLES for SAP 15 SP6 or later example output (`fence_gce`):

```text
example-ha-vm1:~ # crm status
Cluster Summary:
  * Stack: corosync
  * Current DC: example-ha-vm1 (version 2.1.7+20231219.0f7f88312-150600.6.3.1-2.1.7+20231219.0f7f88312) - partition with quorum
  * Last updated: Mon Oct  7 22:57:59 2024
  * Last change:  Mon Oct  7 22:57:03 2024 by root via crm_attribute on example-ha-vm1
  * 2 nodes configured
  * 10 resource instances configured

Node List:
  * Online: [ example-ha-vm1 example-ha-vm2 ]

Full List of Resources:
  * STONITH-example-ha-vm1      (stonith:fence_gce):   Started example-ha-vm2
  * STONITH-example-ha-vm2      (stonith:fence_gce):   Started example-ha-vm1
  * Resource Group: g-primary:
    * rsc_vip_int-primary       (ocf::heartbeat:IPaddr2):        Started example-ha-vm1
    * rsc_vip_hc-primary        (ocf::heartbeat:anything):       Started example-ha-vm1
  * Clone Set: cln_SAPHanaTopology_HA1_HDB00 [rsc_SAPHanaTopology_HA1_HDB00]:
    * Started: [ example-ha-vm1 example-ha-vm2 ]
  * Clone Set: cln_SAPHanaFileSystem_HA1_HDB00 [rsc_SAPHanaFileSystem_HA1_HDB00]:
    * Started: [ example-ha-vm1 example-ha-vm2 ]
  * Clone Set: mst_SAPHana_HA1_HDB00 [rsc_SAPHana_HA1_HDB00] (promotable):
    * Masters: [ example-ha-vm1 ]
    * Slaves: [ example-ha-vm2 ]
```

Change to the SAP admin user (replace `SID_LC` with the lowercase `sap_hana_sid` value from `sap_hana_ha.tf`) and confirm that the SAP HANA services such as `hdbnameserver` and `hdbindexserver` are running:

```bash
su - SID_LCadm
```

```bash
HDB info
```

If you are using RHEL for SAP 9.0 or later, make sure that the packages `chkconfig` and `compat-openssl11` are installed on your VM instance (SAP note 3108316, https://me.sap.com/notes/3108316).

### Check the cluster configuration

Compare the cluster settings with the examples created by the automation scripts. The commands are the same on every supported SLES version. On RHEL 8.1 and later the `SAPHana_HA1_00-clone` definition includes `Meta Attrs: promotable=true`; on RHEL 7.7 or earlier it does not, and the `corosync.conf` `transport:` value is `udpu` instead of `knet`.

RHEL, cluster resources:

```bash
pcs config show
```

SLES, cluster resources:

```bash
crm config show
```

Both SLES and RHEL, cluster configuration file:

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
| Load balancer list | A load balancer exists for the HA cluster. The warning "1 backend service is unhealthy" can be disregarded: in an HA cluster the load balancer only registers the active node as healthy. |
| Backend instance groups, Healthy column | One instance group shows "1/1" and the other "0/1"; after a failover "1/1" switches to the new active instance group. |

### SAP HANA Studio checks

| Check | Expected result |
|---|---|
| Host Name (Specify System panel) | The floating (VIP) IP address. |
| Database user authentication | The database superuser name and the password given in `sap_hana_system_password`. |
| Operational Status | "All services started" |
| System Replication Status | "All services are active and in sync" |
| REPLICATION_MODE (System Replication tab) | `SYNCMEM` (synchronous replication) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Omitted blocks: the `df -h` example outputs (RHEL, SLES), the SBD-fencing status outputs for RHEL and SLES (`stonith:fence_sbd`, `stonith:external/sbd`, `sbd: active/enabled` daemon status), the SLES for SAP 15 SP5 or earlier, 15 SP6 or SP7 and 16 or later status outputs other than the one shown, and the `pcs config show`, `crm config show` and `corosync.conf` example outputs for RHEL and each SLES generation. Console steps for Logging, the VM instances page and the load balancing page are not reproduced.
- Version differences in the shown outputs: SLES for SAP 15 SP6 or later add the `SAPHanaFileSystem` clone (10 resource instances configured instead of 8).
- The source's SAP HANA Studio steps apply equally to SAP HANA Cockpit. If the tool is in a different region than the SAP HANA system, modify the load balancer forwarding rule to allow global access (https://docs.cloud.google.com/load-balancing/docs/internal/setting-up-internal#ilb-global-access).
- RHEL for SAP 9.0 or later: make sure the packages `chkconfig` and `compat-openssl11` are installed on the VM. The source cites SAP note 3108316 (https://me.sap.com/notes/3108316); the contents of SAP Notes are not collected here.
- `terraform destroy` deletes all resources (VMs and persistent disks) of the deployment; the source says to run it only to clean up a failed installation.
- These commands run as root against a production SAP system's cluster; test them in a non-production cluster first.

## Related

- [hana-scaleup-ha-tf-overview.md](./hana-scaleup-ha-tf-overview.md)
- [hana-scaleup-ha-tf-deploy.md](./hana-scaleup-ha-tf-deploy.md)
- [hana-scaleup-ha-tf-failover-post.md](./hana-scaleup-ha-tf-failover-post.md)
