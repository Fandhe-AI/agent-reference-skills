---
source: https://docs.cloud.google.com/sap/docs/known-issues
---

# Known issues for SAP on Google Cloud

Issues that have come to the attention of the SAP specialists on the Cloud Customer Care team, with causes and resolutions. Issues of the underlying Google Cloud products (Compute Engine instances, Hyperdisk or Persistent Disk volumes, OS images) are on the Compute Engine known issues page (https://docs.cloud.google.com/compute/docs/troubleshooting/known-issues).

## Signature / Usage

### Changes to the default fencing method can cause fencing timeout in RHEL 8.4

With RHEL 8.4 and `fence-agents-gce` versions `4.2.1-65` to `4.2.1-69`, the default fencing method `cycle` is not defined, so it falls back to `onoff`. The fence agent then makes a `stop` and a `start` API call instead of a single `reset` API call, which takes longer and can lead to a fencing timeout. Resolution, one of (run the commands as root, for example after `sudo -i`; the source shows them without `sudo`):

- Change the default fencing method to `cycle`:

  Adapted (not in the official docs): the placeholder `<STONITH_device_name>` is written in upper case so that the shell does not read the angle brackets as redirection.

  ```bash
  pcs resource update STONITH_DEVICE_NAME method=cycle
  ```
- Make sure you use `fence-agents-gce` version `4.2.1-70` or later. Check the version, then update the fence agent:

  ```bash
  yum info fence-agents-gce
  ```

  ```bash
  yum --releasever=8.6 update fence-agents-gce
  ```

### SAP HANA scale-out deployment fails due to a Python error

Installing SAP HANA 2.0 SPS 5 Revision 56 or later for a scale-out system with host auto-failover fails with a Python error in the storage manager for SAP HANA. The SAP HANA trace log files show: `failed with python error: _sap_hana_forbid() got an unexpected keyword argument 'stdout'`. Resolution: use version 2.2 or later of the storage manager for SAP HANA (version 2.2 adds support for SAP HANA 2.0 SPS 5 Revision 56 and later; see https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide#host_auto_failover).

### HA cluster failover issue due to a Corosync communication delay

For an SAP HANA HA cluster, a temporary delay in the transmission of Corosync messages between the cluster nodes can incorrectly trigger a failover. It occurs on both SUSE and Red Hat HA distributions, is not specific to Google Cloud, and is described because it has impacted SAP on Google Cloud users. Resolution: apply the vendor's Corosync maintenance update (versions in the tables below).

### gVNIC reset on RHEL causes failover in HA configuration

With the gVNIC network driver and RHEL versions earlier than 8.7, a gVNIC reset can make the VM lose network connectivity for a couple of seconds, causing undesired failovers in an HA cluster. A kernel call stack appears in the OS messages log, for example `NETDEV WATCHDOG: eth0 (gvnic): transmit queue 0 timed out` and `gvnic 0000:00:03.0: Performing reset`. Cause: RHEL versions earlier than 8.7 contain an earlier build of the gVNIC driver without the required enhancements and stability patches. Resolution: use an SAP-certified RHEL version later than 8.7 with the gVNIC driver. This matters particularly for third generation machines such as M3, which do not support the VirtIO driver and need gVNIC.

### Reduced replication performance for SAP HANA on X4 (TCP congestion control)

SAP HANA on Compute Engine X4 instances shows reduced performance during system replication because of sub-optimal TCP congestion control settings; the configuration must include the BBR algorithm to use the full bandwidth of X4 instances. Resolution:

1. Connect to the X4 instance by SSH.
2. View the TCP congestion control settings:

   ```bash
   sysctl -a | grep tcp.*congestion
   ```

   The output is similar to `net.ipv4.tcp_congestion_control = cubic` (allowed and available: `reno cubic`).
3. Include BBR by updating Google Cloud's Agent for SAP to version 3.16 (latest) and running the `configureinstance` command.

   RHEL:

   Adapted (not in the official docs): the update command from the agent's operations guide ("Install an update") is added after the update check, so `configureinstance -apply` runs with the updated agent; the source's `--nogpgcheck` / `--no-gpg-checks` flags are left out so the package signature is checked.

   ```bash
   sudo yum check-update google-cloud-sap-agent
   sudo yum update google-cloud-sap-agent
   sudo /usr/bin/google_cloud_sap_agent configureinstance -apply
   ```

   SLES:

   Adapted (not in the official docs): the update command from the agent's operations guide ("Install an update") is added after the update check, so `configureinstance -apply` runs with the updated agent; the source's `--nogpgcheck` / `--no-gpg-checks` flags are left out so the package signature is checked.

   ```bash
   sudo zypper list-updates -r google-cloud-sap-agent
   sudo zypper update google-cloud-sap-agent
   sudo /usr/bin/google_cloud_sap_agent configureinstance -apply
   ```
4. Verify that the settings include BBR (the output lists `bbr`):

   ```bash
   sysctl -a | grep tcp.*congestion
   ```

## Options / Props

### Corosync versions that fix the communication delay: SUSE

The source provides this table for convenience; the authoritative information is the SUSE knowledge base article https://www.suse.com/support/kb/doc/?id=000020407.

| SUSE version | Corosync version |
| --- | --- |
| SLES 12 - all SP releases | `corosync-2.3.6-9.19.1` |
| SLES 15 | `corosync-2.4.5-5.13.1` |
| SLES 15 SP1 | `corosync-2.4.5-9.16.1` |
| SLES 15 SP2 | `corosync-2.4.5-10.14.6.1` |
| SLES 15 SP3 | `corosync-2.4.5-12.3.1` |
| SLES 15 SP4 | `corosync-2.4.5-12.7.1` |

### Corosync versions that fix the communication delay: Red Hat

The authoritative information is the Red Hat knowledge base article https://access.redhat.com/solutions/6310541.

| Red Hat version | Corosync version |
| --- | --- |
| RHEL 7 | `corosync-2.4.5-7.el7_9.2` |
| RHEL 8 | `corosync-3.1.5-2.el8` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/known-issues (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `pcs resource update <STONITH_device_name> method=cycle`; the angle brackets were replaced with an upper-case placeholder.
- The `pcs`, `yum`, `zypper`, and `configureinstance -apply` commands change a production SAP system or cluster (fencing configuration, package updates, OS network settings); test them in a non-production cluster first.
- The source's `yum --releasever=8.6 update fence-agents-gce` command is copied as written; the source does not say that release 8.6 supplies `fence-agents-gce` `4.2.1-70`, so check the version with `yum info fence-agents-gce` after the update.
- Adapted from the official docs: step 3 of the X4 resolution says to include BBR "by updating Google Cloud's Agent for SAP to version 3.16 (latest)", but its RHEL and SLES blocks run `yum check-update` and `zypper list-updates -r`, which only check for an update. The page adds the update commands from the "Install an update" section of the agent's operations guide (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations, retrieved 2026-12-02: `sudo yum --nogpgcheck update google-cloud-sap-agent`, `sudo zypper --no-gpg-checks update google-cloud-sap-agent`) before `configureinstance -apply`, without the signature-check bypass flags, as on the `agent-for-sap-operations` pages of this skill.
- Source inconsistency: the gVNIC issue says "earlier than 8.7" (cause) and "later than 8.7" (resolution); RHEL 8.7 itself is not covered by either statement.
- Left out: the output of the BBR verification step (`net.ipv4.tcp_congestion_control = bbr`, allowed and available `reno cubic bbr`) and the long gVNIC kernel call-stack example.
- Compute Engine machine types (M3, X4), gVNIC, and OS images belong to the `gcp-compute` skill.

## Related

- [troubleshoot-ha-fence-agent.md](./troubleshoot-ha-fence-agent.md)
- [host-errors.md](./host-errors.md)
