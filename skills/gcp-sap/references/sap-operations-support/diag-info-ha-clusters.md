---
source: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-sles
---

# Diagnostic information for SAP HA clusters (SLES and RHEL)

The diagnostic information that helps Cloud Customer Care troubleshoot SUSE Linux Enterprise Server (SLES) and Red Hat Enterprise Linux (RHEL) high-availability (HA) clusters that run SAP solutions on Google Cloud. Sharing these details when you create a support case helps isolate the root cause and reduces resolution time.

## Signature / Usage

Include in the support case, for both SLES and RHEL:

- A complete and detailed description of the problem or error: the current application or system state, and the date and time when the error occurred. For a performance issue with your SAP workload, also gather the performance diagnostics.
- If you use Google Cloud's Agent for SAP, generate and share its support bundle (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/getting-support-diag-info#support_bundle).
- If you do not use the agent, collect the cluster information from every cluster node as follows (run `supportconfig`, `hb_report`, `sosreport` and `crm_report` as root, for example after `sudo -i`; the source shows them without `sudo`). For the `crm_report` / `hb_report` window, specify a start time (*from time*) about 1 hour before the issue occurred and an end time (*to time*) at least an hour after it was resolved.

### SLES

System report with the SUSE `supportconfig` utility, from each node in the HA cluster (TAR archive):

```bash
supportconfig -l
```

TAR archive of log files and node configurations with the `hb_report` utility, giving the from and to times with `-f` and `-t`:

```bash
hb_report -f "yyyy/mm/dd hh:mm" -t "yyyy/mm/dd hh:mm"
```

### RHEL

If you have the Red Hat `sos` package or can install it, use `sosreport` on all cluster nodes. Install the package:

```bash
sudo yum install -y sos
```

Run the tool on all cluster nodes:

```bash
sosreport
```

If you do not have the `sos` package, run `crm_report` on all nodes (from time and to time on `-f` and `-t`) and provide the Corosync logs:

```bash
crm_report -f "yyyy/mm/dd hh:mm" -t "yyyy/mm/dd hh:mm"
```

## Notes

| Item | SLES | RHEL |
| --- | --- | --- |
| Cluster information tools | `supportconfig -l` (system report) and `hb_report` (logs and node configuration) | `sosreport` (from the Red Hat `sos` package), or `crm_report` plus the Corosync logs when `sos` is not available |
| Extra log file | none stated | For RHEL 7, additionally provide `/var/log/cluster/corosync.log` from each cluster node |
| Vendor reference | https://www.suse.com/support/kb/doc/?id=000019142 (Indepth HANA Cluster Debug Data Collection (PACEMAKER, SAP)) | https://access.redhat.com/solutions/3592 (What is an sos report and how to create one in Red Hat Enterprise Linux?) |

- Source: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-sles (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-rhel (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Merged page: the SLES and RHEL source pages are combined; shared text appears once and the commands keep their operating system.

## Related

- [getting-support.md](./getting-support.md)
- [diag-info-performance.md](./diag-info-performance.md)
- [troubleshoot-ha-node-restart.md](./troubleshoot-ha-node-restart.md)
