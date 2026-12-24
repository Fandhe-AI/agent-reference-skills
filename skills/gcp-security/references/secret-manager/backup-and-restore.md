---
source: https://docs.cloud.google.com/secret-manager/docs/secret-backup-and-restore-overview
---

# Secret backup and restore (Preview)

A secret backup is a point-in-time copy of a secret's metadata and all its versions, for both global and regional secrets. Restoring a backup creates a new secret; it does not overwrite an existing one. The feature is in Preview (Pre-GA Offerings Terms: "as is", might have limited support). The documented methods are the console and REST; the guides show no `gcloud` command.

## Signature / Usage

Backups are regional resources. All REST requests for backups and their long-running operations must use the regional endpoint `https://secretmanager.BACKUP_LOCATION.rep.googleapis.com`. Create, restore, update and delete return a long-running operation.

### Create a backup

Snippet taken from https://docs.cloud.google.com/secret-manager/docs/create-backups

Request body (`request.json`) for a global source secret:

```json
{
  "sourceSecret": "projects/PROJECT_ID/secrets/SECRET_ID"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://secretmanager.BACKUP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/BACKUP_LOCATION/backups?backupId=BACKUP_ID"
```

For a regional source secret, the request body is:

Snippet taken from https://docs.cloud.google.com/secret-manager/regional-secrets/create-regional-secret-backup

```json
{
  "sourceSecret": "projects/PROJECT_ID/locations/LOCATION/secrets/SECRET_ID"
}
```

The backup is `CREATING` while the operation runs, then `ACTIVE` (ready to restore or update).

### List backups

Snippet taken from https://docs.cloud.google.com/secret-manager/docs/list-backups

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://secretmanager.BACKUP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/BACKUP_LOCATION/backups"
```

The list returns every backup in `BACKUP_LOCATION` in the project, including backups of deleted secrets. To list one secret's backups, add `?filter=sourceSecret="projects/PROJECT_ID/secrets/SECRET_ID"` (regional: `projects/PROJECT_ID/locations/LOCATION/secrets/SECRET_ID`). To get one backup, send `GET` to `.../backups/BACKUP_ID`.

### Restore a backup to a new secret

The backup must be `ACTIVE`, and the destination secret ID must not already exist in the destination project and location.

Snippet taken from https://docs.cloud.google.com/secret-manager/docs/restore-backups

Request body (`request.json`) to restore as a global secret:

```json
{
  "destinationSecretParent": "projects/DESTINATION_PROJECT_ID",
  "destinationSecretId": "DESTINATION_SECRET_ID"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://secretmanager.BACKUP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/BACKUP_LOCATION/backups/BACKUP_ID:restore"
```

To restore as a regional secret, the request body is:

Snippet taken from https://docs.cloud.google.com/secret-manager/regional-secrets/restore-regional-secrets

```json
{
  "destinationSecretParent": "projects/DESTINATION_PROJECT_ID/locations/DESTINATION_LOCATION",
  "destinationSecretId": "DESTINATION_SECRET_ID"
}
```

To encrypt the restored secret with CMEK, set `kmsKeyName` in the restore request. The key must be in `global` for a global secret, or in the destination secret's region for a regional secret. While the restore runs, read and write operations on the new secret fail with `FAILED_PRECONDITION`.

### Update backup labels

This replaces all existing labels on the backup: include every label to keep; a label left out is removed. The backup must be `ACTIVE`.

Snippet taken from https://docs.cloud.google.com/secret-manager/docs/update-secret-backups

```json
{
  "labels": {
    "KEY": "VALUE"
  }
}
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://secretmanager.BACKUP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/BACKUP_LOCATION/backups/BACKUP_ID?updateMask=labels"
```

### Delete a backup

Deleting a backup permanently removes it and all its data. It does not affect the source secret or secrets already restored from it.

Snippet taken from https://docs.cloud.google.com/secret-manager/docs/delete-secret-backup

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://secretmanager.BACKUP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/BACKUP_LOCATION/backups/BACKUP_ID"
```

## Options / Props

### Required roles

| Task | Predefined role in the guide | Permissions |
|---|---|---|
| Create a backup | `roles/secretmanager.admin` | `secretmanager.backups.create`, `secretmanager.secrets.backup` |
| Restore a backup | `roles/secretmanager.admin` | `secretmanager.backups.restore`, `secretmanager.secrets.restore` |
| List backups | `roles/secretmanager.viewer`, `roles/secretmanager.editor` or `roles/secretmanager.admin` | `secretmanager.backups.list`, `secretmanager.backups.get` |
| Update a backup | `roles/secretmanager.editor` or `roles/secretmanager.admin` | `secretmanager.backups.update` |
| Delete a backup | `roles/secretmanager.editor` or `roles/secretmanager.admin` | `secretmanager.backups.delete` |

### What a restore keeps

| Preserved | Not preserved |
|---|---|
| Labels, annotations, version aliases, delayed destruction setting (`versionDestroyTtl`) | Expiration (`expireTime`, `ttl`), rotation schedules, Pub/Sub notification topics, IAM policies |
| Version numbers and states (`ENABLED`, `DISABLED`, `DESTROYED`) | Source replication policy (global secrets) and CMEK settings |
| Payloads of `ENABLED` and `DISABLED` versions | Payloads of versions destroyed before the backup was created |

Configure IAM, rotation, expiration and Pub/Sub topics on the restored secret again.

### Locations and limits

| Item | Value |
|---|---|
| Supported regions | `asia-northeast2`, `asia-south2`, `europe-west1`, `europe-west3`, `northamerica-northeast2`, `us-east5`, `us-west2` |
| Source secrets | Global secrets, and regional secrets stored in a supported region |
| Backup location | A supported region, also for global secrets; not `global` or a multi-region |
| Restore target | A new global secret (automatic replication only) or a new regional secret in a supported region; same or different project |
| Secret types | Only secrets not associated with a secret type can be backed up |
| Expiry | Backups expire after 180 days by default and are then deleted |
| Backup encryption | Google-owned and Google-managed key; CMEK is not supported for backups |

## Notes

- Preview feature. Release note dated December 02, 2026 (https://docs.cloud.google.com/secret-manager/docs/release-notes).
- Restore never overwrites: "You can't overwrite an existing secret."
- Deleting a secret is permanent. A backup is a separate project-level resource and survives it. A backup in the same region as the source secret does not protect against an outage in that region.
- A backup in another region (including any backup of a global secret) copies secret data into that region; check data residency (DRZ) requirements first.
- A restored secret includes the payloads of versions that you destroyed after creating the backup. If you destroy a version or delete a secret because its value leaked, the value still exists in earlier backups until they are deleted or expire, so delete those backups too and rotate the credential at its issuer (the last two points are advice, not from the source).
- If the source secret uses CMEK, the key version must be enabled when the backup is created. The backup can be restored even if that key is later unavailable.
- Source inconsistency: the overview pages call the in-progress state of the new secret `STATE_RESTORING`; the restore pages call it `RESTORING`.
- The `curl` commands assume a `gcloud auth login` session; the access token is sent in the header, so do not paste command traces into shared logs.
- Source: https://docs.cloud.google.com/secret-manager/docs/secret-backup-and-restore-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/regional-secrets/secret-backup-and-restore-overview-rs (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/docs/create-backups (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/docs/list-backups (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/docs/restore-backups (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/docs/update-secret-backups (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/docs/delete-secret-backup (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/regional-secrets/create-regional-secret-backup (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/regional-secrets/list-backups-rs (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/regional-secrets/restore-regional-secrets (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/regional-secrets/update-regional-secret-backup (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secret-manager/regional-secrets/delete-regional-secret-backup (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [overview-rs.md](./overview-rs.md)
- [best-practices.md](./best-practices.md)
- [locations.md](./locations.md)
