---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/schedule-cassandra-backup-gcs
---

# Schedule Cassandra backups in Cloud Storage (Apigee hybrid v1.17)

Schedule non-CSI Apigee hybrid v1.17 Cassandra backups that are stored in a Cloud Storage bucket, using a service account with the `roles/storage.objectAdmin` role and the `cassandra.backup` overrides.

## Signature / Usage

### Create the service account

Run in the `$APIGEE_HELM_CHARTS_HOME/apigee-operator/etc/` directory:

Adapted (not in the official docs): `--env non-prod` replaced by `--non-prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags.

```bash
./tools/create-service-account --non-prod --dir ./
```

This creates a single service account named `apigee-non-prod` and places the key file in `./`. For all individual service accounts of a production environment:

Adapted (not in the official docs): `--env prod` replaced by `--prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags.

```bash
./tools/create-service-account --prod --dir ./
```

Then move each service account key into its corresponding chart directory (see the table below). With `--non-prod`, copy the single `apigee-non-prod` key into `apigee-datastore/`, `apigee-operator/`, `apigee-telemetry/`, `apigee-org/` and `apigee-env/`; for the backup, `backup:serviceAccountPath` is relative to `apigee-datastore/`.

### Enable backup in overrides.yaml

Create a Cloud Storage bucket with a retention policy first, then add the `cassandra.backup` properties without removing existing ones.

```text
cassandra:
    ...

    backup:
      enabled: true
      serviceAccountPath: SA_JSON_FILE_PATH
      dbStorageBucket: CLOUD_STORAGE_BUCKET_NAME
      schedule: BACKUP_SCHEDULE_CODE
      cloudProvider: "GCP"  # For remote server backup set this to HYBRID (all caps)

    ...
```

Example (only the `cassandra.backup` block; keep the rest of your existing overrides unchanged):

Adapted (not in the official docs): the source's example also sets `cassandra.storage` and `cassandra.auth` (with sample passwords) and `nodeSelector`; those lines are removed, because this step adds `backup` to an existing installation.

```text
  ...

  cassandra:
    ...
    backup:
      enabled: true
      serviceAccountPath: "my-cassandra-backup-sa.json"
      dbStorageBucket: "myname-cassandra-backup"
      schedule: "45 23 * * 6"
      cloudProvider: "GCP"

    ...
```

### Apply and verify

Run the `helm` commands from `$APIGEE_HELM_CHARTS_HOME`, the directory that holds the chart directories (the `create-service-account` step above runs in `apigee-operator/etc/`):

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

```bash
kubectl get cronjob -n APIGEE_NAMESPACE
```

```text
  NAME                      SCHEDULE     SUSPEND   ACTIVE   LAST SCHEDULE   AGE
  apigee-cassandra-backup   33 * * * *   False     0        <none>          94s
```

### Launch a manual backup

```bash
kubectl create job -n APIGEE_NAMESPACE --from=cronjob/apigee-cassandra-backup BACKUP_POD_NAME
```

## Options / Props

### Service account to chart

| Service account | Apigee Helm chart |
|---|---|
| `apigee-cassandra` | `apigee-datastore` |
| `apigee-guardrails` | `apigee-operator` |
| `apigee-logger` | `apigee-telemetry` |
| `apigee-mart` | `apigee-org` |
| `apigee-metrics` | `apigee-telemetry` |
| `apigee-mint-task-scheduler` (Monetization for Apigee hybrid only) | `apigee-org` |
| `apigee-runtime` | `apigee-env` |
| `apigee-synchronizer` | `apigee-env` |
| `apigee-udca` (not confirmed for v1.17, see Notes) | `apigee-org` |
| `apigee-watcher` | `apigee-org` |
| `apigee-non-prod` (Non-prod) | `apigee-datastore`, `apigee-operator`, `apigee-telemetry`, `apigee-org`, `apigee-env` |

### Backup properties

| Property | Description |
|---|---|
| `backup:enabled` | Backup is disabled by default. Set to `true`. |
| `backup:serviceAccountPath` | Path to the service account JSON file downloaded by `create-service-account`; must be relative to the `apigee-datastore` chart directory, for example `serviceAccountPath: myproject-apigee-cassandra.json`. |
| `backup:dbStorageBucket` | Name of an existing Cloud Storage bucket for backup archives. |
| `backup:cloudProvider` | `GCP` for a Cloud Storage backup; `HYBRID` for a remote server backup. |
| `backup:schedule` | Backup start time in standard crontab syntax. Default: `0 2 * * *`. |

## Notes

- Applies to Apigee hybrid v1.17 (non-CSI backup).
- Applying the backup configuration to an existing cluster restarts the Cassandra pods one after another (rolling restart) from last to first. Avoid scheduling a backup shortly after applying the configuration: if the backup starts before the nodes restart, the first backup fails and subsequent backups pass.
- Apigee recommends a bucket data retention policy of 15 days.
- Starting in hybrid version 1.13 the bucket name does not need the `gs://` prefix; per the source, "Support for this prefix has been deprecated and will be removed in future releases."
- Adapted from the official docs: the source's "Example" overrides also contain a `storage` block (`gcepd`, `regional-pd`), an `auth` block with sample passwords and a `nodeSelector`. They are left out: the cassandra-csi-backup-restore page says not to add a `cassandra.storage` section later to enable backups if the initial installation had none (it can cause an upgrade failure), and the cassandra-tls page says the default passwords can only be set at initial setup.
- Security: the service account key JSON contains a private key and the service account has `roles/storage.objectAdmin`. Protect the file.
- Corrected from the official docs: the source wrote `./tools/create-service-account --env non-prod --dir ./` and `./tools/create-service-account --env prod --dir ./`; the `create-service-account` reference has no `--env` flag (its flags are `--dir`, `--prod`, `--non-prod`, `--name`, `--skip-key-download`, `--help`, `--project-id`).
- The `apigee-non-prod` account is not limited to `roles/storage.objectAdmin`: the hybrid service accounts page says `--non-prod` "creates a single service account named `apigee-non-prod` with all IAM roles for all hybrid components, suitable for demo and test environments, but not for production environments" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about), so its key file carries all those roles. The `create-service-account` reference says that `--prod apigee-cassandra` creates only the `apigee-cassandra` account, whose role is `roles/storage.objectAdmin` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account).
- If you see `Error: UPGRADE FAILED: "datastore" has no deployed releases`, replace `upgrade` with `install`.
- Backups to a remote server use `cloudProvider: "HYBRID"`; see the overview page.
- Distance line: Cloud Storage buckets, retention policies and IAM roles are in `gcp-storage` and `gcp-foundation`.
- Corrected from the official docs: the source's service account to chart table has no `apigee-guardrails`, `apigee-mint-task-scheduler` or `apigee-non-prod` row. The service account creation page writes the Production keys with `--prod apigee-guardrails --dir $APIGEE_HELM_CHARTS_HOME/apigee-operator` and `--prod apigee-mint-task-scheduler --dir $APIGEE_HELM_CHARTS_HOME/apigee-org` (Monetization for Apigee hybrid), creates no `apigee-udca` account, and copies the Non-prod key into `apigee-operator/`, `apigee-telemetry/`, `apigee-org/` and `apigee-env/` besides `apigee-datastore` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-service-accounts, retrieved 2026-11-30); the `create-service-account` page lists no `apigee-udca` account either (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account, retrieved 2026-11-30). The missing rows are added; the source's `apigee-udca` row is kept but marked not confirmed, because none of those v1.17 pages creates that account.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/schedule-cassandra-backup-gcs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-backup-overview.md](./cassandra-backup-overview.md)
- [monitor-cassandra-backups.md](./monitor-cassandra-backups.md)
- [restore-cassandra-single-region.md](./restore-cassandra-single-region.md)
