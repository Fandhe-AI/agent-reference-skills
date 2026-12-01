---
source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha
---

# Troubleshoot HA: resource agent is stopped

A resource agent in a Linux Pacemaker HA cluster for SAP HANA or SAP NetWeaver has failed to start and remains in the `Stopped` status.

## Signature / Usage

### Issue

The cluster status reports an error for a resource agent, for example:

```text
Failed Resource Actions:
   rsc_SAPHana_DV0_HDB00_start_0 on ha-node-02 'error' (1): call=91, status='complete', last-rc-change='Wed Oct 18 18:00:31 2023', queued=0ms, exec=19010ms
```

### Diagnosis

If a running resource agent fails, Pacemaker attempts to stop and start it again. If the start fails, Pacemaker sets the resource failcount to `INFINITY` and tries another node. If the agent fails to start on any node it remains in the `Stopped` status. Check the status as root on either cluster node (for example after `sudo -i`; the commands on this page are shown without `sudo`).

RHEL:

```bash
pcs status
```

SLES:

```bash
crm status
```

For SAP HANA, the source's example output (`Full List of Resources`) shows the clone set `msl_SAPHana_DV0_HDB00 [rsc_SAPHana_DV0_HDB00] (promotable)` with `Masters: [ hana-a ]` and `Stopped: [ hana-b ]`, that is, the resource agent in the `Stopped` status on the node `hana-b`.

### Solution

1. Start the resource agent manually by resetting the failcount. Replace `RESOURCE_AGENT_NAME` with the name of the resource agent, for example `rsc_SAPHana_DV0_HDB00`.

   RHEL:

   ```bash
   pcs resource cleanup RESOURCE_AGENT_NAME
   ```

   SLES:

   ```bash
   crm resource cleanup RESOURCE_AGENT_NAME
   ```
2. Make sure the resource agent reaches the status `Started`:

   ```bash
   crm_mon
   ```

   If it still fails to start, gather the relevant diagnostic information (https://docs.cloud.google.com/sap/docs/getting-support-gather-diagnostic-info) and contact support.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Cloud Monitoring policy **Pacemaker: Resource failed to start** (agent metric `workload.googleapis.com/sap/cluster/failcounts`) points to this section.
- Left out: the full `Full List of Resources` status example (summarized above).
- `cleanup` resets the failcount and lets Pacemaker start the resource on a production SAP HA cluster; test the procedure in a non-production cluster first.

## Related

- [alerting-policies.md](./alerting-policies.md)
- [getting-support.md](./getting-support.md)
- [troubleshoot-ha-fence-agent.md](./troubleshoot-ha-fence-agent.md)
