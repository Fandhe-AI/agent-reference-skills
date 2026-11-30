---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/restore-cassandra-single-region
---

# Restore Cassandra in a single region (Apigee hybrid v1.17)

Restore Apigee hybrid v1.17 Cassandra from a Cloud Storage backup (or CSI snapshots) in a single-region deployment. With multiple Apigee organizations, the restore covers all of them; a specific organization cannot be restored.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

### Update the restore details in overrides-restore.yaml

Copy your `overrides.yaml` to `overrides-restore.yaml` and add the restore details there; the backup step below edits and applies the same file.

```text
namespace: YOUR_RESTORE_NAMESPACE # Use the same namespace as in your original cluster.
cassandra:
  hostNetwork: false
  ...
  restore:
    enabled: true
    serviceAccountPath: "SA_JSON_FILE_PATH"
    dbStorageBucket: "CLOUD_STORAGE_BUCKET_NAME"
    cloudProvider: "GCP"  # required verbatim "GCP" (all caps)
    snapshotTimestamp: "TIMESTAMP"
  ...
  backup:
    enabled: false
  ...
```

### Prepare a clean cluster and install

If you do not have a clean cluster, follow the "Decommission a hybrid region" Helm instructions (you can leave Cert Manager installed). Then verify no pods remain:

```bash
kubectl get pods -n APIGEE_NAMESPACE
```

For CSI backups, confirm the snapshots are visible:

```bash
kubectl get volumesnapshot -n APIGEE_NAMESPACE
```

Install all hybrid components one by one as in "Step 11: Install Apigee hybrid using Helm". The `apigee-cassandra-restore` pod is created when you install `datastore`, but only goes into `running` state after you install the `apigee-org` component.

### Verify the restore

```bash
kubectl get apigeeds -n APIGEE_NAMESPACE
```

```bash
kubectl get pods -n APIGEE_NAMESPACE
```

### Configure backup after a successful restore

Remove the `restore` configuration from `overrides-restore.yaml`, add the `backup` configuration, and apply:

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides-restore.yaml
```

## Options / Props

| Property | Description |
|---|---|
| `namespace` | Namespace for restore; use the same namespace as in the original cluster. |
| `cassandra:hostNetwork` | Required; always `false`. |
| `restore:enabled` | Disabled by default; set to `true`. |
| `restore:serviceAccountPath` | Path to the key file of the service account you created for the backup, relative to the `apigee-datastore` chart directory (for example `myproject-apigee-cassandra.json`; see Notes). |
| `restore:dbStorageBucket` | Name of the Cloud Storage bucket that stores the backup archives. |
| `restore:cloudProvider` | `GCP` is required. |
| `restore:snapshotTimestamp` | Timestamp of the backup snapshot to restore; read it from the file names in the bucket, for example `backup_20210203213003_apigee-cassandra-default-0.tgz` gives `20210203213003`. |
| `backup:enabled` | Set to `false` if previously `true`; backup must not be enabled when restoring. |

## Notes

- Source inconsistency: this page describes `restore:serviceAccountPath` as "The path on your filesystem to the service account you created for the backup", while the backup scheduling page says for `backup:serviceAccountPath` that "The path must be relative to the apigee-datastore chart directory. For example, `serviceAccountPath: myproject-apigee-cassandra.json`." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/schedule-cassandra-backup-gcs, retrieved 2026-11-30), and the overrides page gives chart-relative paths for all service account files. This page uses the chart-relative form.
- The source puts the restore details in `overrides.yaml` but later removes them from, and applies, `overrides-restore.yaml`; this page uses `overrides-restore.yaml` in both steps.
- Applies to Apigee hybrid v1.17, single region.
- Destructive / irreversible: to reach a clean state you decommission the existing hybrid region and the Cassandra cluster is rebuilt from the backup; data after the last backup is lost. Try the procedure in a disposable project first.
- To preserve an existing setup for troubleshooting and root cause analysis (RCA), delete all `org` and `env` components except the Apigee controller, keep that cluster (it holds the existing Cassandra datastore), create a new Kubernetes cluster and restore Cassandra there.
- With multiple organizations, collect the overrides files of each organization and add the restore configuration to any one of them only.
- Starting in hybrid 1.13 the bucket name does not need the `gs://` prefix; per the source, "Support for this prefix has been deprecated and will be removed in future releases."
- For CSI backups use the example restore config on the CSI backup and restore page.
- Security: the service account key referenced by `serviceAccountPath` contains a private key; protect it.
- Warning from the source: known issue 391861216 affects Apigee hybrid and Cassandra after a restore using a remote server or Cloud Storage (https://docs.cloud.google.com/apigee/docs/release/known-issues#391861216).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/restore-cassandra-single-region (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [restore-cassandra-backup.md](./restore-cassandra-backup.md)
- [cassandra-csi-backup-restore.md](./cassandra-csi-backup-restore.md)
- [schedule-cassandra-backup-gcs.md](./schedule-cassandra-backup-gcs.md)
