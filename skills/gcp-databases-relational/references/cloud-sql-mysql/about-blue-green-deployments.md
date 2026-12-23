---
source: https://docs.cloud.google.com/sql/docs/mysql/about-blue-green-deployments
---

# Blue-green deployments

Blue-green deployments (GA, Cloud SQL for MySQL only) stage a major version upgrade or a hardware / configuration change on a temporary green copy that is kept in sync with the production (blue) instance by logical replication, then switch over with a short connection drop.

## Signature / Usage

Snippets taken from https://docs.cloud.google.com/sql/docs/mysql/create-blue-green-deployment.

Create a deployment for a major version upgrade (`TARGET_DATABASE_VERSION` is `MYSQL_8_4`):

```bash
gcloud sql blue-green-deployments create DEPLOYMENT_NAME \
  --source-instance=SOURCE_INSTANCE_ID \
  --target-database-version=TARGET_DATABASE_VERSION \
  --region=REGION \
  --async
```

Stage hardware or configuration changes at the current version:

```bash
gcloud sql blue-green-deployments create DEPLOYMENT_NAME \
  --source-instance=SOURCE_INSTANCE_ID \
  --region=REGION \
  --async
```

Check the state:

```bash
gcloud sql blue-green-deployments describe DEPLOYMENT_NAME \
  --region=REGION
```

**Warning:** after a switchover, deleting the deployment with the `--delete-old-source` flag permanently deletes the former blue instance. Without the flag both instances are kept (and billed).

## Options / Props

### States

| State | Meaning |
|-------|---------|
| `PROVISIONING` | The green instance is being created (major upgrades run the pre-check API first) |
| `SWITCHOVER_READY` | Replication is healthy; ready for switchover |
| `SWITCHOVER_NOT_READY` | Replication broken or not complete, a paired node has an error, a blue read replica runs an earlier version than green (or can't be verified), or green has read replicas |
| `SWITCHOVER_IN_PROGRESS` | Endpoints are being swapped |
| `SWITCHOVER_COMPLETED` | Green is the production instance; blue is a standalone read/write instance |
| `DELETING` | Deployment being deleted |
| `STATE_UNSPECIFIED` | Unknown |

### Read replicas and read pools

| Topic | Behavior |
|-------|----------|
| What is copied | Only the primary gets a green copy; read replicas (including cross-region, cascading and read pools) stay on blue until switchover |
| At switchover | Replicas attach to the promoted instance; names, IP addresses, DNS and connection names don't change |
| Version requirement | Every replica must run the same or a later major and minor version than green before switchover; upgrade child cascading replicas before their parent. An upgraded replica can't be rolled back |
| Read pools | Can't be upgraded in place. For a version upgrade, delete and recreate the pool, or convert it to a read replica, upgrade, switch over and convert back |
| Broken blue replica | If replication from blue to a read replica stops or breaks, switchover isn't blocked: Cloud SQL checks only replication between the blue and green primary instances. Check replica health yourself before switchover |
| Green replicas | Creating a read replica of the green instance blocks switchover and pre-switchover deletion |
| Console | Can't create a deployment for a primary with read replicas (use gcloud, Terraform or the API) |

### Limitations

- MySQL 5.7 and later (Enterprise or Enterprise Plus) for hardware / configuration changes (the creation page lists only 5.7, 8.0 and 8.4; see Notes); major upgrades only from 8.0 to 8.4. 8.0.18 isn't supported. The target version can't be changed after creation.
- Requires binary logging and automated backups, the latest maintenance version, the new network architecture, and a `RUNNING` primary instance as the source (not a read replica) with no ongoing operations or conflicting maintenance windows.
- Not supported: legacy high availability (failover replica), Private Service Connect outbound configurations, and IAM group authentication (can cause switchover failures).
- The green instance isn't a failover target during an unplanned outage.
- Query insights history isn't copied to the green or new production instance.

## Notes

- Switchover temporarily blocks new writes and terminates active connections, cancelling uncommitted transactions. Downtime is typically sub-second on Enterprise Plus and under 60 seconds on Enterprise. It fails if replication lag is too high; `describe` doesn't report lag, so check the `replica_lag` metric.
- IAM roles for creating and staging a deployment: Cloud SQL Editor (`roles/cloudsql.editor`) and Cloud SQL Admin (`roles/cloudsql.admin`), or a custom role with the permissions listed on the creation page.
- Source inconsistency: the overview page says hardware and configuration changes are supported "on MySQL 5.7 and later", while the creation page says the instance must run "version 5.7, 8.0, or 8.4". Cloud SQL also offers MySQL 9.7, so confirm support for it before you rely on this feature.
- Deleting before switchover removes only the green instance and the deployment; blue is unaffected.
- No extra charge for the feature, but both primary instances are billed while they exist.
- Terraform: creating a deployment outside Terraform and then running `terraform apply` without a matching `blue_green_deployment` block deletes the deployment and its green instance.
- The `gcloud sql blue-green-deployments create` help in `../gcloud/sql/sql-blue-green-deployments.md` has an example with `--target-database-version=POSTGRES_15`, while this guide says the feature supports Cloud SQL for MySQL only.
- Source: https://docs.cloud.google.com/sql/docs/mysql/about-blue-green-deployments (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sql/docs/mysql/create-blue-green-deployment (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the gcloud commands, IAM roles and instance prerequisites)
- Source: https://docs.cloud.google.com/sql/docs/release-notes (retrieved 2026-12-24; CC BY 4.0; GA on November 17 and read replica support on December 18, 2026)

## Related

- [replication.md](./replication.md)
- [upgrade-minor-db-version.md](./upgrade-minor-db-version.md)
