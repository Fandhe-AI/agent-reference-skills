---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Troubleshoot, get support and perform post-deployment tasks

What to do after the SAP HANA scale-up HA cluster is deployed on SLES or RHEL: connect to SAP HANA when the VMs have no external IP, change the temporary passwords, back up the new database, tune the TCP parameter for a VirtIO network interface, and where to go for troubleshooting and support.

## Signature / Usage

Change the temporary passwords of the SAP HANA system administrator and the database superuser (SAP's instructions: Reset the SYSTEM User Password of the System Database, https://help.sap.com/viewer/6b94445c94ae495c83a19646e7c3fd56/LATEST/en-US/6b13cdd1982f4aa6b90b443663d17d7e.html):

```bash
sudo passwd SID_LCadm
```

Before using your SAP HANA instance, configure and back up the new SAP HANA database. If SAP HANA is deployed on a VirtIO network interface, make sure the TCP parameter `/proc/sys/net/ipv4/tcp_limit_output_bytes` is set to `1048576`; this improves overall network throughput on the VirtIO interface without affecting network latency.

## Options / Props

| Topic | Guidance |
| --- | --- |
| Connect without external IP | Only through the bastion instance using SSH, or through the Windows server with SAP HANA Studio (connect with a remote desktop client, then install SAP HANA Studio manually) |
| Infrastructure issues | Contact Customer Care (contact information on the Support Overview page of the console); if the problem is in your SAP systems you are referred to SAP Support |
| SAP product issues | Log the request with SAP support; SAP can transfer it to the Google Cloud component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE` |
| Support requirements | Minimum support plan requirements apply; see Getting support for SAP on Google Cloud and SAP Note 2456406 |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page.
- Troubleshooting: Troubleshooting high-availability configurations for SAP, https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha.
- Diagnostic information to gather before contacting Cloud Customer Care: SLES https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-sles, RHEL https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-rhel. Getting support for SAP on Google Cloud: https://docs.cloud.google.com/sap/docs/getting-support.
- [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required). The note's contents are not collected here.
- Backup and recovery: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide#backup_and_recovery; SAP HANA Installation and Update Guide: http://help.sap.com/hana/SAP_HANA_Server_Installation_Guide_en.pdf.
- What's next (both OSs): the SAP HANA disaster recovery planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-dr-planning-guide), monitoring SAP HANA with Google Cloud's Agent for SAP (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana), and automated continuous validation of the HA workload with the evaluation service of Workload Manager (https://docs.cloud.google.com/workload-manager/docs/about-evaluations; Workload Manager evaluations are covered by `gcp-devops`).
- SLES for SAP 15 SP4 or SP5 only: to upgrade to the SUSE `SAPHanaSR-angi` resource agent in the HA cluster, see Upgrade `SAPHanaSR` to `SAPHanaSR-angi` in a scale-up HA cluster on SLES, https://docs.cloud.google.com/sap/docs/upgrade-suse-scale-up-to-angi.
- The source shows `sudo passwd SID_LCadm` as an example password command; the passwords themselves are never part of the guide.

## Related

- [hana-scaleup-ha-overview.md](./hana-scaleup-ha-overview.md)
- [hana-scaleup-ha-failover-test.md](./hana-scaleup-ha-failover-test.md)
