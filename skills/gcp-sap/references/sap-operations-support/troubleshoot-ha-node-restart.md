---
source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha
---

# Troubleshoot HA: failed node does not rejoin after failover

In high-availability configurations for SAP on Google Cloud, the root cause of issues might lie in the clustering software, the SAP software, the Google Cloud infrastructure, or a combination. This page covers a Linux cluster that uses the `fence_gce` fence agent, where a fenced Compute Engine instance fails to rejoin the cluster after a failover and you might need to delay the start of Corosync when fenced instances restart. A video on analyzing Pacemaker logs in Cloud Logging is linked from the source (https://www.youtube.com/watch?v=DSEOVM0XKpA).

## Signature / Usage

### Issue

During a failover, the `fence_gce` agent fences the failed instance, which reboots and rejoins the cluster before Pacemaker registers the fence action as complete. Because Pacemaker does not register the fence action as complete, the rebooted instance shuts down its Pacemaker and Corosync services and leaves the cluster.

### Diagnosis

1. As root on either cluster node, verify that the cluster uses the `fence_gce` agent.

   RHEL:

   ```bash
   pcs config
   ```

   SLES:

   ```bash
   crm config show
   ```

   The fence agent definition includes `fence_gce`.

   In the source's example output, each fence agent resource is of type `fence_gce` (RHEL: `class=stonith type=fence_gce` under `Stonith Devices`; SLES: `primitive fence-example-ha-vm1 stonith:fence_gce`).
2. Check the system log for these messages:

   ```text
   DATESTAMP> node2 stonith-ng[1106]:  notice: Operation reboot of node2 by node1 for stonith_admin.1366@node1.c3382af8: OK
   DATESTAMP> node2 stonith-ng[1106]:   error: stonith_construct_reply: Triggered assert at commands.c:2343 : request != NULL
   DATESTAMP> node2 stonith-ng[1106]: warning: Can't create a sane reply
   DATESTAMP> node2 crmd[1110]:    crit: We were allegedly just fenced by node1 for node1!
   DATESTAMP> node2 pacemakerd[1055]: warning: Shutting cluster down because crmd[1110] had fatal failure
   ```

### Solution

1. Configure the operating systems on both cluster nodes to delay the start of Corosync, so the fence action has time to register as complete with Pacemaker on the new primary, and set the Pacemaker reboot timeout to account for the delay (procedure below).
2. If that does not resolve the race condition, additionally increase the GRUB menu selection timeout: for RHEL see https://access.redhat.com/solutions/548253 (How to change the grub timeout period in Red Hat Enterprise Linux?); for SLES see the SUSE administration guide (https://documentation.suse.com/sles/15-SP7/html/SLES-all/cha-grub2.html).

### Configure the OS to delay the start of Corosync

1. On either cluster node as root, put the cluster in maintenance mode.

   RHEL:

   ```bash
   pcs property set maintenance-mode=true
   ```

   SLES:

   ```bash
   crm configure property maintenance-mode="true"
   ```
2. On each cluster node as root, set a start delay for Corosync. Create a `systemd` drop-in file:

   ```bash
   systemctl edit corosync.service
   ```

   Add these lines to the file, save, and exit the editor:

   ```text
   [Service]
   ExecStartPre=/bin/sleep 60
   ```

   Reload the systemd manager configuration:

   ```bash
   systemctl daemon-reload
   ```
3. On either cluster node as root, check the Pacemaker reboot timeout value on both fence agents (replace `FENCE_AGENT_NAME` with the name of the fence agent):

   ```bash
   crm_resource --resource FENCE_AGENT_NAME --get-parameter=pcmk_reboot_timeout
   ```

   If the parameter is not found or is smaller than 300, set it on both fence agents:

   ```bash
   crm_resource --resource FENCE_AGENT_NAME --set-parameter=pcmk_reboot_timeout --parameter-value=300
   ```

   Confirm the new value:

   ```bash
   crm_resource --resource FENCE_AGENT_NAME --get-parameter=pcmk_reboot_timeout
   ```
4. On either cluster node as root, take the cluster out of maintenance mode.

   RHEL:

   ```bash
   pcs property set maintenance-mode=false
   ```

   SLES:

   ```bash
   crm configure property maintenance-mode="false"
   ```

## Options / Props

### Sizing `pcmk_reboot_timeout`

| Item | Value |
| --- | --- |
| Rule | `pcmk_reboot_timeout` should be greater than the sum of the Corosync `token` timeout, the Corosync consensus timeout (by default `token` \* 1.2), and the time a reboot operation takes, including any delay attribute |
| Google Cloud value | 300 seconds is sufficient for most clusters |
| Corosync start delay | `ExecStartPre=/bin/sleep 60` in the `corosync.service` drop-in |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- These steps run as root and change Pacemaker and systemd settings of a production SAP HA cluster (maintenance mode, Corosync start delay, fence timeouts); test them in a non-production cluster first.
- Left out: the two example outputs of the fence agent definition (RHEL `pcs config` and SLES `crm config show`); only their `fence_gce` type is mentioned.

## Related

- [troubleshoot-ha-node-affinity.md](./troubleshoot-ha-node-affinity.md)
- [troubleshoot-ha-fence-agent.md](./troubleshoot-ha-fence-agent.md)
- [troubleshoot-ha-resource-agent-stopped.md](./troubleshoot-ha-resource-agent-stopped.md)
- [troubleshoot-ha-ilb-local-routes.md](./troubleshoot-ha-ilb-local-routes.md)
