---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster: validate and test

Tests the cluster for configuration errors, confirms ASCS and ERS switch servers correctly during failovers, confirms lock entries are retained (ENSA1 and ENSA2), and simulates a Compute Engine maintenance event to make sure live migration does not trigger a failover. Also points to Workload Manager evaluation, troubleshooting, diagnostic information and support.

## Signature / Usage

### Check the cluster configuration

1. As root on either server, check which nodes your resources are running on (`crm status` on SLES, `pcs status` on RHEL; in the source's example the ASCS resources run on `nw-ha-vm-1` and the ERS resources on `nw-ha-vm-2` on SLES, and the reverse on RHEL):

   ```console
   # pcs status
   ```

2. Switch to the `SID_LCadm` user:

   ```console
   # su - SID_LCadm
   ```

3. Check the cluster configuration. For `INSTANCE_NUMBER`, specify the instance number of the ASCS or ERS instance that is active on the server where you enter the command:

   ```console
   > sapcontrol -nr INSTANCE_NUMBER -function HAGetFailoverConfig
   ```

   `HAActive` should be `TRUE`. The source's example output shows `HAProductVersion: SUSE Linux Enterprise Server for SAP Applications 15 SP2` with `HASAPInterfaceVersion` `sap_suse_cluster_connector 3.1.2` on SLES, and `HAProductVersion: Pacemaker` with `HASAPInterfaceVersion: sap_cluster_connector` on RHEL.

4. As `SID_LCadm`, check for errors in the configuration (the output lists `SUCCESS` lines per check):

   ```console
   > sapcontrol -nr INSTANCE_NUMBER -function HACheckConfig
   ```

5. On the server where ASCS is active, as `SID_LCadm`, simulate a failover:

```console
> sapcontrol -nr ASCS_INSTANCE_NUMBER -function HAFailoverToNode ""
```

6. As root, if you follow the failover with `crm_mon`, you should see ASCS move to the other server, ERS stop on that server, and then ERS move to the server that ASCS used to run on.

### Simulate a failover

Test the cluster by simulating a failure on the primary host. Use a test system, or run the test on your production system before you release it for use. The command simulates a kernel panic and forces a hard, immediate restart.

1. Back up your system.
2. As root on the host with the active SCS instance, trigger a crash on the primary node:

   ```console
   # echo c > /proc/sysrq-trigger
   ```

3. Reconnect to either host by SSH and change to the root user.
4. Run `crm status` (SLES) or `pcs status` (RHEL) to confirm that the primary host is now active on the VM that used to contain the secondary host. Automatic restart is enabled in the cluster, so the stopped host restarts and assumes the role of secondary host.

### Confirm lock entries are retained

Generate lock entries, simulate a failover, and confirm the lock entries are retained after ASCS is activated again. Use the procedure for your Enqueue Server version.

ENSA1:

1. As `SID_LCadm`, on the server where ERS is active, generate lock entries with `enqt`:

   ```console
   > enqt pf=/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME 11 NUMBER_OF_LOCKS
   ```

2. As `SID_LCadm`, on the server where ASCS is active, verify the lock entries are registered (with 10 locks the output is `locks_now: 10`):

   ```console
   > sapcontrol -nr ASCS_INSTANCE_NUMBER -function EnqGetStatistic | grep locks_now
   ```

3. As `SID_LCadm`, on the server where ERS is active, start the monitoring function, `OpCode=20`, of `enqt`:

   ```console
   > enqt pf=/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME 20 1 1 9999
   ```

   For example:

   ```console
   > enqt pf=/sapmnt/PR1/profile/PR1_ERS10_pr1-ers-vip 20 1 1 9999
   ```

4. Where ASCS is active, reboot the server. By the time Pacemaker stops ERS to move it to the other server, the monitoring server shows output like `Number of selected entries: 10`.
5. When the `enqt` monitor stops, exit the monitor with `Ctrl + c`.
6. Optionally, as root on either server, monitor the cluster failover:

   ```console
   # crm_mon
   ```

7. As `SID_LCadm`, after you confirm the locks were retained, release the locks:

   ```console
   > enqt pf=/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME 12 NUMBER_OF_LOCKS
   ```

8. As `SID_LCadm`, on the server where ASCS is active, verify the lock entries are removed:

   ```console
   > sapcontrol -nr ASCS_INSTANCE_NUMBER -function EnqGetStatistic | grep locks_now
   ```

ENSA2:

1. As `SID_LCadm`, on the server where ASCS is active, generate lock entries with `enq_admin` (the source's text names the program `enq_adm`):

   ```console
   > enq_admin --set_locks=NUMBER_OF_LOCKS:X:DIAG::TAB:%u pf=/PATH_TO_PROFILE/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME
   ```

2. As `SID_LCadm`, on the server where ASCS is active, verify the lock entries are registered (with 10 locks the output is `locks_now: 10`):

   ```console
   > sapcontrol -nr ASCS_INSTANCE_NUMBER -function EnqGetStatistic | grep locks_now
   ```

3. Where ERS is active, confirm the lock entries were replicated (the number of locks should equal that on ASCS):

   ```console
   > sapcontrol -nr ERS_INSTANCE_NUMBER -function EnqGetStatistic | grep locks_now
   ```

4. Where ASCS is active, reboot the server.
5. Optionally, as root on either server, monitor the failover with `crm_mon`.
6. As `SID_LCadm`, on the server where ASCS was restarted, verify the lock entries were retained (same `EnqGetStatistic` command as step 2).
7. As `SID_LCadm`, on the server where ERS is active, after you confirm the locks were retained, release the locks:

   ```console
   > enq_admin --release_locks=NUMBER_OF_LOCKS:X:DIAG::TAB:%u pf=/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME
   ```

8. As `SID_LCadm`, on the server where ASCS is active, verify the lock entries are removed (expected output `locks_now: 0`; same `EnqGetStatistic` command as step 2).

### Simulate a Compute Engine maintenance event

Simulate a maintenance event to make sure live migration does not trigger a failover. The timeout and interval values used in these instructions account for the duration of live migrations; shorter values increase the risk that live migration triggers a failover.

1. On the primary node, trigger a simulated maintenance event:

   Adapted (not in the official docs): `--zone=ZONE` is added, where `ZONE` is the zone of `PRIMARY_VM_NAME`; the source command has no zone, so gcloud could prompt for one or use a different default zone.

   ```console
   # gcloud compute instances simulate-maintenance-event PRIMARY_VM_NAME --zone=ZONE
   ```

2. Confirm that the primary node does not change (`crm status` on SLES, `pcs status` on RHEL):

   ```console
   # crm status
   ```

### After testing

- Evaluate your SAP NetWeaver workload: Workload Manager automatically scans and evaluates SAP NetWeaver high-availability workloads against best practices from SAP, Google Cloud and OS vendors (best practices: https://docs.cloud.google.com/workload-manager/docs/reference/best-practices; creating an evaluation: https://docs.cloud.google.com/workload-manager/docs/create-evaluation).
- Troubleshooting: see Troubleshooting high-availability configurations for SAP (https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha).
- Diagnostic information for Cloud Customer Care: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-sles (SLES) or https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-rhel (RHEL).
- Before using the system, back it up (SAP NetWeaver operations guide, capturing system state: https://docs.cloud.google.com/sap/docs/netweaver-operations-guide#capturing_system_state).

## Notes

- Adapted from the official docs: the source's `gcloud compute instances simulate-maintenance-event PRIMARY_VM_NAME` has no `--zone`; if the zone is not set through `--zone=ZONE` or the `compute/zone` property, gcloud may prompt for it (gcloud 593.0.0 help lists `[--zone=ZONE]`), so `--zone=ZONE` is added. The source's example outputs are not affected. The identity that `gcloud` uses on the node (for example the VM's service account) needs the permission `compute.instances.simulateMaintenanceEvent`; the source does not mention it. In `gcp-compute` (`references/iam/compute-3.md`) the predefined role Compute Instance Admin (v1, `roles/compute.instanceAdmin.v1`) contains it.
- `echo c > /proc/sysrq-trigger` crashes the node, `reboot` and `HAFailoverToNode` move production resources, and `simulate-maintenance-event` is a Compute Engine maintenance simulation. These run against a production SAP system if one exists; test them in a non-production cluster first.
- The source's RHEL block for the crash command uses the prompt `$ echo c > /proc/sysrq-trigger` and its maintenance-event check uses `$ pcs status`; the SLES form (`# ` prompts) is shown.
- Support: for Google Cloud infrastructure or service issues contact Customer Care; for SAP product issues log a request with SAP support, which may transfer the ticket to the Google Cloud component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`. Minimum support plan requirements: Getting support for SAP on Google Cloud (https://docs.cloud.google.com/sap/docs/getting-support) and SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites (https://launchpad.support.sap.com/#/notes/2456406), which requires an SAP user account.
- Workload Manager is covered by the `gcp-devops` skill.
- Further reading: SLES guide lists SUSE Best Practices (https://documentation.suse.com/sbp/all/); RHEL guide lists Red Hat articles 3479821 (https://access.redhat.com/articles/3479821) and 2881341 (https://access.redhat.com/articles/2881341); both list the High-availability planning guide for SAP NetWeaver on Google Cloud (https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide) and the SAP NetWeaver Operations Guide (https://docs.cloud.google.com/sap/docs/netweaver-operations-guide#the-monitoring-agent-for-sap-netweaver).
- The `# `, `> ` and `$ ` prefixes are the source's shell prompts (`> ` for the `SID_LCadm` user). The source's example `crm status` / `pcs status` outputs and the `HACheckConfig` output are omitted.
- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-ha-config-tf-cluster-constraints.md](./netweaver-ha-config-tf-cluster-constraints.md)
- [netweaver-ha-config-tf-verify.md](./netweaver-ha-config-tf-verify.md)
