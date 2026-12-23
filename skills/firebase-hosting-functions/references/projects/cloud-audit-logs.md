---
source: https://firebase.google.com/docs/projects/cloud-audit-logs
---

# Audit logs of Firebase Management

Cloud Audit Logs for changes and reads of projects and apps through the Firebase Management API.

## Signature / Usage

In the [Logs Explorer](https://console.cloud.google.com/logs/query), run this query:

```text
protoPayload.serviceName="firebase.googleapis.com"
```

For one method, for example the removal of web apps:

```text
protoPayload.methodName="google.firebase.service.v1beta1.WebAppService.RemoveWebApp"
```

## Options / Props

### Log types

| Permission type of the method | Audit log |
| --- | --- |
| `ADMIN_WRITE` | Admin Activity. Always on |
| `ADMIN_READ`, `DATA_READ`, `DATA_WRITE` | Data Access. [Off until you enable it](https://cloud.google.com/logging/docs/audit/configure-data-access) |

### Methods

The full name is `google.firebase.service.v1beta1.SERVICE.METHOD`. (LRO) marks a long-running operation.

| Service | `ADMIN_WRITE` | `ADMIN_READ` |
| --- | --- | --- |
| `FirebaseProjectService` | `AddFirebase` (LRO), `FinalizeDefaultLocation`, `UpdateFirebaseProject` | `GetAdminSdkConfig`, `GetFirebaseProject`, `ListAvailableLocations`, `SearchFirebaseApps` |
| `WebAppService` | `CreateWebApp` (LRO), `RemoveWebApp`, `UndeleteWebApp`, `UpdateWebApp` | `GetWebApp`, `GetWebAppConfig`, `ListWebApps` |
| `AndroidAppService` | `CreateAndroidApp` (LRO), `CreateShaCertificate`, `DeleteShaCertificate`, `RemoveAndroidApp`, `UndeleteAndroidApp`, `UpdateAndroidApp` | `GetAndroidApp`, `GetAndroidAppConfig`, `ListAndroidApps`, `ListShaCertificates` |
| `IosAppService` | `CreateIosApp` (LRO), `RemoveIosApp`, `UndeleteIosApp`, `UpdateIosApp` | `GetIosApp`, `GetIosAppConfig`, `ListIosApps` |

## Notes

- A long-running operation usually writes two entries: at the start and at the end.
- `google.firebase.service.v1alpha.ProvisioningService.ProvisionFirebaseApp` (LRO) is also `ADMIN_WRITE`.
- Data Access logs can be large and can cost money. Enable them only for the services that you need.
- The logs of other products have other service names. See [Cloud Functions](../functions/cloud-audit-logs.md) and [App Hosting](../app-hosting/cloud-audit-logs.md).
- Source: https://firebase.google.com/docs/projects/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Management REST API](./api-workflow_set-up-and-manage-project.md)
- [Export to Cloud Logging](./cloud-logging-export.md)
