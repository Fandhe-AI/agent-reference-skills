# apigee-hybrid-cassandra

| Name | Description | Path |
|---|---|---|
| Configure the Cassandra StorageClass | Create an SSD StorageClass and make it the default for Cassandra | [cassandra-config.md](./cassandra-config.md) |
| Configure Cassandra for production | Required and recommended storage, CPU, memory, heap and HA settings | [cassandra-production.md](./cassandra-production.md) |
| Scale Cassandra | Horizontal, vertical and scale-down procedures | [cassandra-scaling.md](./cassandra-scaling.md) |
| Cassandra authentication and TLS | Cassandra users, default passwords, Kubernetes Secret credentials | [cassandra-tls.md](./cassandra-tls.md) |
| Cassandra backup and restore overview | What is backed up, where, and the backup methods | [cassandra-backup-overview.md](./cassandra-backup-overview.md) |
| Cassandra CSI backup and restore | Backup and restore using CSI volume snapshots | [cassandra-csi-backup-restore.md](./cassandra-csi-backup-restore.md) |
| Schedule Cassandra backups in Cloud Storage | Non-CSI scheduled backups to a Cloud Storage bucket | [schedule-cassandra-backup-gcs.md](./schedule-cassandra-backup-gcs.md) |
| Restore overview | When to restore, prerequisites and checks | [restore-cassandra-backup.md](./restore-cassandra-backup.md) |
| Restore in a single region | Single-region restore from a backup | [restore-cassandra-single-region.md](./restore-cassandra-single-region.md) |
| Monitor Cassandra backups | Check the backup cron job, jobs, pods and logs | [monitor-cassandra-backups.md](./monitor-cassandra-backups.md) |
| External Cassandra datastore | Runtime cluster connecting to Cassandra in another cluster (1.17.1+) | [cassandra-external.md](./cassandra-external.md) |
