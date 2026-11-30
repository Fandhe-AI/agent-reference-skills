---
source: https://docs.cloud.google.com/architecture/framework/reliability/perform-testing-for-recovery-from-data-loss
---

# Perform testing for recovery from data loss

This principle in the reliability pillar provides recommendations to design and run tests for recovery from data loss. It is relevant to the learning focus area of reliability.

## Signature / Usage

### Principle overview

- To ensure the system can recover when data is lost or corrupted (for example by a software bug or a natural disaster), run tests for those scenarios: restore data from backups and bring all services back up using the freshly restored data.
- The source recommends three criteria to judge success or failure of a recovery test: data integrity, recovery time objective (RTO), and recovery point objective (RPO).
- The goal is to periodically verify that the organization can continue to meet business continuity requirements. Besides measuring RTO and RPO, a data restoration test must include testing of the entire application stack and all critical infrastructure services with the restored data, to confirm the entire deployed application works correctly in the test environment.

### Verify backup consistency and test restoration processes

- Verify that backups contain consistent and usable snapshots that you can restore to immediately bring applications back into service. Set up automated consistency checks to run after each backup.
- Test backups by restoring them in a non-production environment. Regularly simulate data recovery scenarios to ensure backups restore efficiently and restored data meets application requirements.
- Document the restoration steps and train teams to execute them during a failure.

### Schedule regular and frequent backups

- Regularly scheduled backups minimize data loss and meet RPO targets; this is essential. Establish a backup frequency that aligns with the RPO: "if your RPO is 15 minutes, schedule backups to run at least every 15 minutes". Optimize the backup intervals to reduce the risk of data loss.
- Use Google Cloud tools like Cloud Storage, Cloud SQL automated backups, or Spanner backups to schedule and manage backups.
- For critical applications, use near-continuous backup solutions like point-in-time recovery (PITR) for Cloud SQL or incremental backups for large datasets.

### Define and monitor RPO

- Set a clear RPO based on business needs and monitor adherence. If backup intervals exceed the defined RPO, use Cloud Monitoring to set up alerts.

### Monitor backup health

- Use Backup and DR Service or similar tools to track backup health and confirm backups are stored in secure and reliable locations. Replicate backups across multiple regions for added resilience.

### Plan for scenarios beyond backup

- Combine backups with disaster recovery strategies like active-active failover setups or cross-region replication for improved recovery time in extreme cases.

## Notes

- Related docs named by the source: Basics of DR planning https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide#basics_of_dr_planning ; Disaster recovery planning guide https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide ; Cloud SQL PITR https://docs.cloud.google.com/sql/docs/postgres/backup-recovery/pitr ; Backup and DR Service https://docs.cloud.google.com/backup-disaster-recovery/docs/concepts/backup-dr
- Product how-to belongs to `gcp-storage` (Cloud Storage, Backup and DR) and `gcp-databases-relational` (Cloud SQL, Spanner).
- Source: https://docs.cloud.google.com/architecture/framework/reliability/perform-testing-for-recovery-from-data-loss (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "if your RPO is 15 minutes, schedule backups to run at least every 15 minutes" and lists "Cloud SQL automated backups" among the tools to schedule backups; the Cloud SQL backup options documentation (https://docs.cloud.google.com/sql/docs/postgres/backup-recovery/backup-options, retrieved 2026-11-30) states that the standard automated backup schedule is daily and that enhanced backups (Backup and DR Service) can be scheduled hourly, daily, weekly, monthly or yearly, so neither runs every 15 minutes. An implementer must not expect Cloud SQL automated backups to meet a 15-minute RPO and must use point-in-time recovery (https://docs.cloud.google.com/sql/docs/postgres/backup-recovery/pitr) for a shorter RPO. Cloud SQL is covered by gcp-databases-relational.

## Related

- [reliability.md](./reliability.md)
- [perform-testing-for-recovery-from-failures.md](./perform-testing-for-recovery-from-failures.md)
- [set-targets.md](./set-targets.md)
