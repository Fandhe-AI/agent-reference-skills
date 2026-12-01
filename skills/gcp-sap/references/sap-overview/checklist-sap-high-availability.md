---
source: https://docs.cloud.google.com/sap/docs/checklist-sap-high-availability
---

# Checklist for high availability of SAP on Google Cloud

Checklist for designing, migrating, implementing and maintaining high availability for SAP HANA and SAP NetWeaver landscapes on Google Cloud, plus general HA practices and automated validation. It contains general recommendations; keep track of choices that differ from it.

## Signature / Usage

### SAP HANA

- Planning guide: SAP HANA high-availability planning guide. Use OS-based software clustering for protection against unplanned outages such as hardware failure.
- For SAP HANA 2.0 SP04 or later, enable SAP HANA Fast Restart for quick restart after a process failure or software maintenance that does not need a VM reboot; strongly recommended for memory-optimized machine types such as M1, M2 or M3.
- Enable the SAP HANA HA/DR provider hook so SAP HANA can send notifications for certain events and improve failure detection.
- Without cluster automation such as Pacemaker, define and test recovery procedures and a playbook.
- With Pacemaker: in the `totem` section of `corosync.conf` use the parameter values Google Cloud recommends (new clusters need some default values changed; see "Corosync configuration parameter values" in the planning guide); for the fencing device resource set the timeout and monitoring intervals and a restart delay for Corosync as recommended; define a virtual IP address (VIP) with an internal passthrough Network Load Balancer, and reserve the VIP address if you do not use Google Cloud automation; follow the standard configuration guides for RHEL and SLES; create an equivalent non-production HA system for testing.

### SAP NetWeaver

- Supported SAP configurations for HA: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432).
- On SLES or RHEL, Pacemaker provides the HA resources. Same `corosync.conf` `totem` and fencing timeout recommendations; use an internal passthrough Network Load Balancer to manage the VIP (a highly available service with a floating VIP that directs traffic between cluster VMs); follow the standard guides for RHEL and SLES.
- Windows-based environments: use the Windows native failover cluster feature (SQL Server AlwaysOn Availability Groups, Windows Server Failover Clustering, [SAP Note 112266 - SAP and Microsoft Failover Cluster: Frequently asked questions and tips](https://launchpad.support.sap.com/#/notes/112266)).
- VMs hosting multiple SAP systems with different system IDs: configure HA for SAP central services and database with a Google Cloud supported HA method (NetWeaver HA planning guide, SAP HANA HA planning guide; IBM Db2 HA cluster deployment guide). Do not run multiple software solutions in the same HA cluster; deploy them on separate properly sized VMs. Do not use different clustering software on the same VM. Multiple SIDs on one HA VM cluster hamper troubleshooting and recovery, and a failure can affect several systems.
- Third-party failover solution for central services: document and test it. A standalone SAP central services instance without HA needs a documented, tested manual restore procedure; the source notes NetWeaver systems lacking HA often result in longer service restoration times and unpredictable outages.
- Create a non-production HA system equivalent to production for testing, failover and maintenance validation.

### General HA practices and validation

- Live migration: enable Compute Engine live migration instance policies, simulate a live migration maintenance event to assess its impact on workloads and the HA configuration.
- Enable the automatic restart instance policy; check cluster failover thresholds with "Testing your availability policies".
- Workload Manager automates continuous validation of HA configurations against best practices from SAP, Google Cloud and OS vendors.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event (gcloud 593.0.0 help):

```bash
gcloud compute instances simulate-maintenance-event \
    test-instance --zone=us-east1-d
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/checklist-sap-high-availability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event (gcloud 593.0.0 help); the source links this command's reference page. The source uses it to assess the impact of Live Migration on active workloads and the HA configuration; try it on a test instance first.
- The configuration guides the source links for Fast Restart, the HA/DR provider hook, corosync and fencing (`sap-hana-ha-config-rhel`, `sap-hana-ha-config-sles`, `netweaver-ha-config-rhel`, `netweaver-ha-config-sles`) are Deployment Manager based and not collected here: https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel, https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles, https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel, https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles. Deployment Manager is covered by the gcp-iac skill; Terraform-based guides: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf.
- Cluster changes (fencing, corosync, VIP) and failover tests run against production SAP systems; test them in a non-production cluster first.
- Load balancer and Compute Engine availability policies are covered by the gcp-load-balancing and gcp-compute skills; Workload Manager evaluations by gcp-devops.

## Related

- [checklist-sap-hana.md](./checklist-sap-hana.md)
- [checklist-sap-netweaver.md](./checklist-sap-netweaver.md)
- [resilience-for-sap.md](./resilience-for-sap.md)
