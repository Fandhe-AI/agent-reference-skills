---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/monitor-cassandra-backups
---

# Monitor Cassandra backups (Apigee hybrid v1.17)

Monitor Apigee hybrid v1.17 Cassandra backups, in Cloud Storage or on a remote server, by viewing the `apigee-cassandra-backup` cron job with `kubectl`.

## Signature / Usage

### Check the cron job

```bash
kubectl get  cronjobs -n APIGEE_NAMESPACE
```

```text
NAME                      SCHEDULE     SUSPEND   ACTIVE   LAST SCHEDULE   AGE
apigee-cassandra-backup   11 * * * *   False     0        9m27s           32m
```

### Check the backup job and pods

```bash
kubectl get jobs -n APIGEE_NAMESPACE |grep apigee-cassandra-backup
```

```text
apigee-cassandra-backup-1637176260                1/1           79s        9m3s
```

```bash
kubectl get pods -n APIGEE_NAMESPACE | grep backup
```

```text
apigee-cassandra-backup-1637176260-vj5cg          0/1     Completed   0          7m49s
```

### Check the backup logs

Pass one backup pod name from the `kubectl get pods` output above as `BACKUP_POD_NAME`:

Adapted (not in the official docs): the source passes `$(kubectl get pods -n APIGEE_NAMESPACE |grep apigee-cassandra-backup |awk '{print $1}')`, which expands to several pod names when more than one backup pod exists; one pod name is passed instead.

```bash
kubectl logs -n APIGEE_NAMESPACE BACKUP_POD_NAME
```

A successful backup produces output similar to:

```text
starting apigee-cassandra-default-0 in apigee
snapshot pid 25 started for pod apigee-cassandra-default-0 in namespace apigee
starting apigee-cassandra-default-1 in apigee
snapshot pid 36 started for pod apigee-cassandra-default-1 in namespace apigee
starting apigee-cassandra-default-2 in apigee
snapshot pid 48 started for pod apigee-cassandra-default-2 in namespace apigee
 25 36 48
waiting on process 25
INFO: removing old cassandra snapshots
INFO: removing old cassandra snapshots
INFO: removing old cassandra snapshots
Requested clearing snapshot(s) for [all keyspaces]
Requested clearing snapshot(s) for [all keyspaces]
Requested clearing snapshot(s) for [all keyspaces]

.
.
.
Operation completed over 1 objects.
INFO: backup created tarball and transferred the file to gs://<bucket name>
INFO: removing cassandra snapshot
Requested clearing snapshot(s) for [all keyspaces]
INFO: completed upload for 20211117191141
finished backup
```

### View the logs of one backup pod

```bash
kubectl logs -f POD_NAME -n APIGEE_NAMESPACE
```

For example:

```bash
kubectl logs -f apigee-cassandra-backup-1.6451.680-pff6s -n apigee
```

## Notes

- Applies to Apigee hybrid v1.17; the approach is the same for backups in Cloud Storage and on a remote server.
- The backup job creates a `schema.cql` file, uploads it to your storage bucket, echoes the node to back up and uploads the data at the same time, and waits until all data is uploaded.
- Corrected from the official docs: the source's log command passes `$(kubectl get pods -n APIGEE_NAMESPACE |grep apigee-cassandra-backup |awk '{print $1}')` to `kubectl logs`, which expands to several pod names when more than one backup pod is listed; a single `BACKUP_POD_NAME` is passed instead.
- The source also shows a long sample log of a backup pod (snapshot and tarball file listings); it is omitted here.
- Distance line: alerting on job failures with Cloud Monitoring is in `gcp-observability`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/monitor-cassandra-backups (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [schedule-cassandra-backup-gcs.md](./schedule-cassandra-backup-gcs.md)
- [cassandra-backup-overview.md](./cassandra-backup-overview.md)
