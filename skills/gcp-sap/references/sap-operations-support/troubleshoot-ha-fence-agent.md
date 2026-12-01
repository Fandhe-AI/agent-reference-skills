---
source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha
---

# Troubleshoot HA: fence agent operational error and deprecated gcpstonith

Two fence agent problems in Linux Pacemaker HA clusters for SAP HANA or SAP NetWeaver: a fence agent that reports an operational error in the cluster status, and the deprecated `gcpstonith` agent on SUSE Linux that must be replaced by `fence_gce`.

## Signature / Usage

### Fence agent experienced an operational error

Issue: the cluster status reports an error for the fence agent, for example:

```text
Failed Resource Actions:
   STONITH-ha-node-01_monitor_300000 on ha-node-02 'unknown error' (1): call=153, status=Timed Out, exitreason='',  last-rc-change='Mon Dec 21 23:40:47 2023', queued=0ms, exec=60003ms
```

Diagnosis: the fence agent regularly accesses the Compute Engine API server to check the status of the fence target instance. A temporary delay in the API response or a network interruption can make the monitoring operation fail or time out. As root on either cluster node (for example after `sudo -i`; the `pcs`, `crm`, `crm_resource` and `zypper` commands on this page are shown without `sudo`), check the fence agent status (it might be `stopped`; even then Pacemaker still calls the fence agents with a stop directive in a fencing event).

RHEL:

```bash
pcs status
```

SLES:

```bash
crm status
```

Solution, if the status is `stopped`, one of:

- Reset the failcount and restart the fence agent manually (replace `FENCE_AGENT_NAME`).

  RHEL:

  ```bash
  pcs resource cleanup FENCE_AGENT_NAME
  ```

  SLES:

  ```bash
  crm resource cleanup FENCE_AGENT_NAME
  ```
- Remove the error automatically by configuring `failure-timeout`, which resets the failcount after the specified duration and clears operational errors; it needs no cluster restart or maintenance mode. `DURATION` is the time after the last operational failure after which the failcount is reset and the fence agent is restarted:

  ```bash
  crm_resource --meta --resource FENCE_AGENT_NAME --set-parameter failure-timeout --parameter-value DURATION
  ```

### Fence agent `gcpstonith` is deprecated

The fence agent `gcpstonith` is active in your configuration. This agent is deprecated and Customer Care has communicated that you must switch to `fence_gce` instead.

Issue: in a Pacemaker HA cluster for SAP HANA on SUSE Linux the agent `gcpstonith` is used:

```text
 # crm status | grep gcpstonith
   * STONITH-hana-vm1   (stonith:external/gcpstonith):   Started hana-vm2
   * STONITH-hana-vm2   (stonith:external/gcpstonith):   Started hana-vm1
```

Diagnosis: the fence agent must be updated to the OS bundled `fence_gce`. The `gcpstonith` script was delivered on legacy systems and was only delivered as part of SUSE Linux HANA deployments; `fence_gce` is part of the `fence-agents` SUSE Linux package.

Solution, migrate from `gcpstonith` on SUSE Linux (as root, for example after `sudo -i`):

1. Install the additional packages for your OS (SLES 15: `python3-oauth2client` and `python3-google-api-python-client`; SLES 12: `python-google-api-python-client`, `python-oauth2client`, and `python-oauth2client-gce`).

   SLES 15:

   ```bash
   zypper in -y python3-oauth2client python3-google-api-python-client
   ```

   SLES 12:

   ```bash
   zypper in -y python-google-api-python-client python-oauth2client python-oauth2client-gce
   ```
2. Update the `fence-agents` package:

   ```bash
   zypper update -y fence-agents
   ```
3. Place the cluster in maintenance mode:

   ```bash
   crm configure property maintenance-mode=true
   ```
4. Delete all the fencing devices from the cluster. While deleting the last one you might be prompted to acknowledge that no `STONITH` resources are defined.

   ```bash
   crm configure delete FENCING_RESOURCE_PRIMARY
   ```

   ```bash
   crm configure delete FENCING_RESOURCE_SECONDARY
   ```
5. Recreate the fencing device for the primary instance:

   ```bash
   crm configure primitive FENCING_RESOURCE_PRIMARY stonith:fence_gce \
    op monitor interval="300s" timeout="120s" \
    op start interval="0" timeout="60s" \
    params port="PRIMARY_INSTANCE_NAME" zone="PRIMARY_ZONE" \
    project="PROJECT_ID" \
    pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30
   ```
6. Recreate the fencing device for the secondary instance:

   ```bash
   crm configure primitive FENCING_RESOURCE_SECONDARY stonith:fence_gce \
    op monitor interval="300s" timeout="120s" \
    op start interval="0" timeout="60s" \
    params port="SECONDARY_INSTANCE_NAME" zone="SECONDARY_ZONE" \
    project="PROJECT_ID" \
    pcmk_reboot_timeout=300 pcmk_monitor_retries=4
   ```
7. Set the location constraints:

   ```bash
   crm configure location FENCING_LOCATION_NAME_PRIMARY \
    FENCING_RESOURCE_PRIMARY -inf: "PRIMARY_INSTANCE_NAME"

   crm configure location FENCING_LOCATION_NAME_SECONDARY \
    FENCING_RESOURCE_SECONDARY -inf: "SECONDARY_INSTANCE_NAME"
   ```
8. Take the cluster out of maintenance mode:

   ```bash
   crm configure property maintenance-mode=false
   ```
9. Check the configuration:

   ```bash
   crm config show related:FENCING_RESOURCE_PRIMARY
   ```
10. Check the cluster status (`crm status | grep fence_gce`); the source's example output lists `STONITH-hana-vm1` and `STONITH-hana-vm2` as `(stonith:fence_gce)`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated: "The fence agent `gcpstonith` is active in your configuration. This agent is deprecated and Customer Care has communicated that you must switch to `fence_gce` instead." (https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha, retrieved 2026-11-30)
- The `crm` migration steps delete and recreate fencing devices, which are the cluster's split-brain protection: they run against a production SAP system and should be tested in a non-production cluster first; the cluster stays in maintenance mode until step 8.
- The two fence device primitives differ in `pcmk_delay_max=30`, which the source sets on the primary only; the source's values are kept.
- Left out: the final `crm status | grep fence_gce` example output (summarized in step 10).

## Related

- [troubleshoot-ha-resource-agent-stopped.md](./troubleshoot-ha-resource-agent-stopped.md)
- [troubleshoot-ha-node-restart.md](./troubleshoot-ha-node-restart.md)
- [known-issues.md](./known-issues.md)
