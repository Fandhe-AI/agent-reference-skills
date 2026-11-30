---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-csi-backup-restore
---

# Cassandra CSI backup and restore (Apigee hybrid v1.17)

Back up and restore Apigee hybrid v1.17 Cassandra data with Kubernetes CSI (Container Storage Interface) snapshots taken by the storage system's CSI driver. No Cloud Storage bucket or remote server is needed. CSI backup is recommended for hybrid instances hosted in Google Cloud, AWS or Azure.

## Signature / Usage

### Create the service account (if hybrid backup was not set up before)

Run in `$APIGEE_HELM_CHARTS_HOME/apigee-operator/etc/` (Helm charts) or `HYBRID_BASE_DIRECTORY/hybrid-files/` (`apigeectl`):

Adapted (not in the official docs): `--env non-prod` replaced by `--non-prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags.

```bash
./tools/create-service-account --non-prod --dir ./service-accounts
```

For all individual service accounts of a production environment:

Adapted (not in the official docs): `--env prod` replaced by `--prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags.

```bash
./tools/create-service-account --prod --dir ./service-accounts
```

### Check that the storage class supports CSI snapshots

```bash
kubectl get sc
```

### Example backup config

```yaml
cassandra:
  hostNetwork: false
  replicaCount: 3
  storage:
    storageclass: standard-rwo
    capacity: 100Gi
  image:
    pullPolicy: Always

  backup:
    enabled: true
    image:
      pullPolicy: Always
    cloudProvider: "CSI"
    schedule: "0 * * 11 *"
```

### Launch a manual backup and verify

```bash
kubectl create job -n APIGEE_NAMESPACE --from=cronjob/apigee-cassandra-backup BACKUP_POD_NAME
```

```bash
kubectl get volumesnapshot -n APIGEE_NAMESPACE
```

### Example restore config

Follow the non-CSI single-region restore steps but use these values in the `restore` block:

```yaml
cassandra:
  hostNetwork: false
  replicaCount: 3
  storage:
    storageclass: standard-rwo
    capacity: 100Gi
  image:
    pullPolicy: Always

  restore:
    enabled: true
    snapshotTimestamp: "20220908222130"
    cloudProvider: "CSI"
    image:
      pullPolicy: Always
```

Find the `snapshotTimestamp` in the snapshot names listed by `kubectl get volumesnapshot -n APIGEE_NAMESPACE`:

```text
pvc-us-west2-b-20220803004907-47beff0e306d8861
```

In this example the timestamp is `20220803004907`.

### Migrate from non-CSI backup to CSI backup

After generating a final non-CSI backup and changing the overrides to the CSI backup config, apply from `$APIGEE_HELM_CHARTS_HOME`, the directory that holds the chart directories (the `create-service-account` step above runs in `apigee-operator/etc/`):

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

```bash
kubectl get cronjob -n APIGEE_NAMESPACE
```

## Options / Props

### Limitations

| Limitation | Detail |
|---|---|
| CSI driver | The CSI driver of the configured storage class must support CSI snapshots. |
| Platforms | Only Google Cloud, AWS and Azure; only cloud platforms (on-prem not supported). |
| OpenShift | OpenShift Container Platform is not supported due to volume snapshot limitations. |
| Compatibility | CSI backup data and non-CSI backup data are incompatible in both directions. |
| Responsibility | CSI driver installation and functionality (vendor); cluster resources for provisioning snapshots and removal of old snapshot data (you). |

### Backup / restore parameters

| Parameter | Description |
|---|---|
| `backup.enabled` | `true` enables scheduled backups. |
| `backup.image.pullPolicy` | Set to `Always`. |
| `backup.schedule` | A cron expression schedule. |
| `cassandra.storage.storageclass` | A CSI snapshot-enabled storage class name (required). `standard-rwo` in the examples is a GKE storage class; on AWS or Azure use a snapshot-enabled class of your cluster. |
| `cassandra.storage.capacity` | The capacity of the disk (required). |
| `cloudProvider` | Set to `CSI` in both `backup` and `restore`. |
| `restore.enabled` | `true` enables restore of the backup referenced by `snapshotTimestamp`. |
| `restore.snapshotTimestamp` | Timestamp of a previous CSI backup. |

## Notes

- Applies to Apigee hybrid v1.17; CSI backups can be restored only by CSI restore.
- Warning from the source: be careful which version or release of the datastore components you delete. List releases with `helm -n APIGEE_NAMESPACE ls`; delete a specific release with `helm -n APIGEE_NAMESPACE delete RELEASE-NAME`. Try destructive steps in a disposable project first.
- Destructive: terminating the Cassandra cluster is a normal part of the CSI restoration process. The restore creates new PVCs containing the backup data and re-creates the Cassandra cluster from them.
- To check CSI snapshot support, look at the Provisioner column (CSI provisioners usually have `.csi.` in the name, such as `pd.csi.storage.gke.io`) and find it in the Kubernetes CSI driver list; "SNAPSHOT" in the "Other Features" column means snapshots are supported.
- If the initial installation had no `cassandra.storage` section in the overrides file, do not add it later to enable backups: it can cause an upgrade failure because it may be read as an attempt to modify the storage class of the existing Cassandra statefulset, which is not supported.
- The number of snapshots generated should equal the number of Cassandra pods. The `schedule` in the source example, `"0 * * 11 *"`, is an example value only.
- If you see `Error: UPGRADE FAILED: "datastore" has no deployed releases`, replace `upgrade` with `install`.
- Hybrid 1.14.0 and newer supports enhanced per-environment proxy limits, but converting existing organizations is not supported. A backup of an organization created without the feature cannot be restored to an organization created with it enabled.
- Source inconsistency: the source says "CSI backup does not need a Google Cloud Storage bucket or a remote server", yet its setup step first creates a service account with the `roles/storage.objectAdmin` role "to write backup data to Cloud Storage". The key file contains a private key; protect it.
- Corrected from the official docs: the source wrote `./tools/create-service-account --env non-prod --dir ./service-accounts` and `./tools/create-service-account --env prod --dir ./service-accounts`; the `create-service-account` reference has no `--env` flag (its flags are `--dir`, `--prod`, `--non-prod`, `--name`, `--skip-key-download`, `--help`, `--project-id`).
- The `apigee-non-prod` account is not limited to `roles/storage.objectAdmin`: the hybrid service accounts page says `--non-prod` "creates a single service account named `apigee-non-prod` with all IAM roles for all hybrid components, suitable for demo and test environments, but not for production environments" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about), so its key file carries all those roles. The `create-service-account` reference says that `--prod apigee-cassandra` creates only the `apigee-cassandra` account, whose role is `roles/storage.objectAdmin` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account).
- Deprecated: `apigeectl` is deprecated as of April 17, 2024, with a shutdown date of April 17, 2025 (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30); Helm is the successor. The `HYBRID_BASE_DIRECTORY/hybrid-files/` path for `apigeectl` is copied as the source writes it.
- Distance line: CSI drivers and snapshots are Kubernetes features; GKE is in `gcp-gke`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-csi-backup-restore (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-backup-overview.md](./cassandra-backup-overview.md)
- [restore-cassandra-single-region.md](./restore-cassandra-single-region.md)
- [schedule-cassandra-backup-gcs.md](./schedule-cassandra-backup-gcs.md)
