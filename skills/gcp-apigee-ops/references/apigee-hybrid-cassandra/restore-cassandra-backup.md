---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/restore-cassandra-backup
---

# Restore Cassandra from a backup: overview (Apigee hybrid v1.17)

Overview of restoring Apigee hybrid v1.17 Cassandra from a backup to rebuild infrastructure after a catastrophic failure: when to use it, what to expect, and the prerequisite checks before a single-region or multi-region restore.

## Signature / Usage

Check all prerequisites and investigate any failure before restoring.

### Verify Cassandra pods

```bash
kubectl get pods -n APIGEE_NAMESPACE -l app=apigee-cassandra
```

### Verify the Cassandra statefulset

```bash
kubectl get sts -n APIGEE_NAMESPACE -l app=apigee-cassandra
```

### Verify the ApigeeDatastore resource is running

```bash
kubectl get apigeeds -n APIGEE_NAMESPACE
```

### Verify PVCs and PVs are Bound

```bash
kubectl get pvc -n APIGEE_NAMESPACE -l app=apigee-cassandra
```

```bash
kubectl get pv -n APIGEE_NAMESPACE
```

### Verify the Apigee Controller

```bash
kubectl get pods -n APIGEE_NAMESPACE -l app=apigee-controller
```

## Options / Props

### Before you begin

| Consideration | Detail |
|---|---|
| Downtime | There is downtime for the duration of the restoration. |
| Data loss | Data between the last valid backup and the completion of the restoration is lost. |
| Restoration time | Depends on the size of the data and cluster. |
| Cherry-picking data | You cannot select specific data; the entire selected backup is restored. |

### Not recommended for

| Scenario |
|---|
| Cassandra node failures. |
| Accidental deletion of data such as `apps`, `developers` and `api_credentials`. |
| One or more regions going down in a multi-region hybrid deployment. |

## Notes

- Applies to Apigee hybrid v1.17.
- Destructive / irreversible: restoration takes data from the backup location into a new Cassandra cluster with the same number of nodes; no data is taken from the old cluster. Try it in a disposable project first.
- Cassandra deployments take care of redundancy and fault tolerance for a single region; in the recommended multi-region production setup, a failed region can usually be recovered from another live region using region decommissioning and expansion procedures instead of restoring from backup.
- The backup file must be created from the same hybrid version as the installation (for example a 1.5.x backup only restores a 1.5.x installation). With a version mismatch the restoration might not work and Apigee does not support issues that arise from it.
- Multi-region: check the overrides file of the region you restore to and make sure `cassandra:hostNetwork` is `false` before restoring.
- Hybrid 1.14.0 and newer supports enhanced per-environment proxy limits, but converting existing organizations is not supported; a backup of an organization created without the feature cannot be restored to an organization created with it enabled.
- The source also shows the sample output of each prerequisite command; omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/restore-cassandra-backup (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [restore-cassandra-single-region.md](./restore-cassandra-single-region.md)
- [cassandra-backup-overview.md](./cassandra-backup-overview.md)
- [cassandra-csi-backup-restore.md](./cassandra-csi-backup-restore.md)
