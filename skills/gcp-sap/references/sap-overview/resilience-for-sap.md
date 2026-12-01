---
source: https://docs.cloud.google.com/sap/docs/resilience-for-sap
---

# Resilience and reliability for SAP on Google Cloud

Design considerations for resilient and reliable SAP systems on Google Cloud: platform resilience, high availability (HA) and disaster recovery (DR), with example HA / DR configurations for a scale-up SAP S/4HANA deployment and recommendations for each.

## Signature / Usage

### Options

- Platform resilience: Google Cloud products have built-in redundancy to attain the published Service Level Agreements; deploying per Google Cloud guidelines and best practices increases the resilience of your SAP system.
- High availability: infrastructure and software configurations that support automated recovery with minimal disruption; protects against single-component failure or degradation by redundancy.
- Disaster recovery: moves services and applications to a physically isolated secondary location to mitigate less frequent but more impactful events (natural disasters, power grid loss, fires, human error). Provisions: data replication (software or storage level) and backups stored separately from primary data (snapshots or backups in Cloud Storage, in a region other than where the system is deployed).
- The options are complementary; your selection affects RTO and RPO, so evaluate cost against the effect on resilience and business continuity.

### High availability recommendations

- Use at least two different zones in the same region.
- Remove single points of failure; use regional services with built-in redundancy (for example Filestore Regional (formerly Enterprise) for shared files, Cloud Load Balancing load balancers).
- Use automation for failover, for example a Linux cluster manager such as Pacemaker.
- Use redundant network paths; for 99.99% availability of connections to Google Cloud regions configure multiple connections.
- Enable live migration and auto-restart policies: set the `onHostMaintenance` property with the `MIGRATE` (default) option; for instances that do not support live migration set `automaticRestart` to `true` (default). For instances without live migration or planned maintenance support, advanced maintenance controls are available (for sole-tenant nodes).
- Test failover before go-live (terminate one or more components). Workload Manager can evaluate your HA configuration.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event (gcloud 593.0.0 help):

```bash
gcloud compute instances simulate-maintenance-event \
    test-instance --zone=us-east1-d
```

### Disaster recovery recommendations

- Host the DR solution in a location other than the primary location, ideally a different region; if a second region is not an option because of data residency or sovereignty, contact Google Cloud Sales. Example HANA design: primary system with two nodes in different zones of one region, and a DR system in another region with asynchronous replication.
- Ensure adequate capacity in the DR location: decide whether DR runs at the same or a diminished capacity (for SAP HANA the DR location needs enough resources to run the workload productively); provision resources or buy reservations in advance, especially for larger types such as M2 or X4. DR infrastructure can serve non-production workloads until a DR event, at the cost of longer recovery time.
- Validate connectivity to the DR location and consider fall-back paths such as Cloud VPN.
- Identify disaster signals: Google Cloud service health, complete loss of instance availability in Cloud Monitoring, communication from Customer Care or your account representative, logical database corruption that HA cannot solve.
- Test the DR solution regularly; if operations allow, operate symmetrically and rotate between locations every 3 to 6 months.
- Use replication for the best recovery point: database-level (SAP HANA system replication, logical) or storage-level (PD Async Replication, block level); monitor replication, for example with SAP HANA Cockpit.
- Use data backups for point-in-time recovery: multi-region or dual-region buckets for Backint and disk snapshot backups, incremental or differential backups, monitoring, regular recovery tests (once every backup cycle, which usually spans 28 days), and safeguards such as storage retention settings and encryption keys. Backup and DR Service is mentioned for a complete data protection solution.

## Options / Props

### Example scenarios (scale-up SAP S/4HANA)

| HA or DR configuration | Dimension | Expectation |
| --- | --- | --- |
| HA configuration: `us-central1` primary region; X4 instances in two zones such as `us-central1-a` and `us-central1-b` | Availability | 99.99% or higher for the entire system; 99.9% or higher for each individual instance |
| DR with async SAP HANA system replication to a fully memory resident DR system: `us-central1` primary, `us-east4` DR running an X4 instance of the same size as primary, data pre-loaded, application servers provisioned or reserved (note 1) | Recovery time | A few hours, which might include DNS propagation time to client systems |
| Same configuration | Recovery point | Minutes, with respect to the last asynchronous replication |
| DR with backups and pre-provisioned infrastructure (note 1), Backint-based backup and recovery | Recovery time | Time to recover the database from the backup (note 2) |
| Same configuration | Recovery point | To the last point in time in the SAP HANA log backup or snapshot |
| DR with backups without pre-provisioned infrastructure (note 3), Backint-based backup and recovery | Recovery time | Several days to provision the infrastructure (note 4) and recover data from backup (note 3) |
| Same configuration | Recovery point | To the last point in time in the SAP HANA log backup or snapshot |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/resilience-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event (gcloud 593.0.0 help). It simulates a host maintenance event on a VM; the source recommends testing failure scenarios before go-live. Try it on a test instance first.
- Table notes (source): you can deploy a DR solution without pre-provisioning by reserving resources in advance; recovery time depends greatly on the backup solution and backup size (evaluate Backint or disk snapshot recovery speed); a DR solution without pre-provisioned or reserved resources can leave resources unavailable and lengthen recovery; machine types such as X4 are not available on demand and need to be ordered, so several weeks of lead time might be required without a prior capacity reservation.
- The source treats the table as supplementary to existing designs and DR plans derived from industry guidelines. The resource names above are the source's example regions.
- Compute Engine host maintenance, reservations and sole-tenant nodes are covered by the gcp-compute skill; Backup and DR Service by the gcp-storage skill; Workload Manager evaluations by the gcp-devops skill.
- What's next (source): SAP HANA high-availability planning guide, SAP HANA disaster recovery planning guide, high-availability planning guide for SAP NetWeaver, disaster recovery planning guide for SAP NetWeaver (`sap-hana-ha-planning-guide`, `sap-hana-dr-planning-guide`, `netweaver-ha-planning-guide`, `netweaver-dr-on-gcp` under https://docs.cloud.google.com/sap/docs/).

## Related

- [checklist-sap-high-availability.md](./checklist-sap-high-availability.md)
- [filers-for-sap.md](./filers-for-sap.md)
- [overview-of-sap-on-google-cloud.md](./overview-of-sap-on-google-cloud.md)
