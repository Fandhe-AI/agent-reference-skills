---
source: https://firebase.google.com/docs/app-hosting/cloud-audit-logs
---

# Cloud Audit Logs for App Hosting

Audit logs record who did what, where, and when for App Hosting resources.

## Signature / Usage

Service name: `firebaseapphosting.googleapis.com`. Resource type: `audited_resource`. Log names (URL-encode the part after `/logs/`):

Adapted (not in the official docs): only the project-level names are listed.
```text
projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Factivity
projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy
```

Folder and organization logs use `folders/FOLDER_ID/` and `organizations/ORGANIZATION_ID/`. Read them:

```bash
gcloud logging read "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com" --project=PROJECT_ID
```

```bash
gcloud logging read "logName : folders/FOLDER_ID/logs/cloudaudit.googleapis.com" --folder=FOLDER_ID
```

```bash
gcloud logging read "logName : organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com" --organization=ORGANIZATION_ID
```

In the Logs Explorer, choose the resource type and the log name `activity`, `data_access`, `system_event`, or `policy`. The [`entries.list`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/list) request body:

```json
{
  "resourceNames": [
    "projects/PROJECT_ID"
  ],
  "pageSize": 5,
  "filter": "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com"
}
```

## Options / Props

| Permission type | Methods (`google.firebase.apphosting.v1.AppHosting.*`, also under `v1beta`) |
| --- | --- |
| `ADMIN_READ` | `GetBackend`, `GetBuild`, `GetDomain`, `GetRollout`, `GetTraffic`, `ListBackends`, `ListBuilds`, `ListDomains`, `ListRollouts`; `v1beta` also `ListSupportedRuntimes` |
| `ADMIN_WRITE` | `CreateBackend`, `CreateBuild`, `CreateDomain`, `CreateRollout`, `DeleteBackend`, `DeleteBuild`, `DeleteDomain`, `UpdateBackend`, `UpdateDomain`, `UpdateTraffic` |

## Notes

- Admin Activity logs are always on. Data Access logs are off until you [enable them](https://docs.cloud.google.com/logging/docs/audit/configure-data-access).
- `roles/logging.viewer` reads Admin Activity, Policy Denied, and System Event logs, but not Data Access logs in `_Default`. `roles/logging.privateLogViewer` also reads those. Logs routed to user-defined buckets are readable by anyone who can read those buckets.
- Admin Activity and System Event logs are free; Data Access and Policy Denied logs are charged.
- You can [route](https://docs.cloud.google.com/logging/docs/routing/overview) logs to Cloud Storage, BigQuery, or Pub/Sub, or exclude Data Access logs to stay within allotments.
- The official heading writes the Private Logs Viewer role with a misplaced backtick; it is `roles/logging.privateLogViewer`.
- Adapted: the official list also has the folder and organization log names; only the project-level names are shown, and the others differ in the prefix.
- Source: https://firebase.google.com/docs/app-hosting/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [View logs and metrics](./logging.md)
- [Cloud Functions audit logging](../functions/cloud-audit-logs.md)
