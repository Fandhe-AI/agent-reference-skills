---
source: https://firebase.google.com/docs/database/cloud-audit-logs
---

# Cloud Audit Logs for Realtime Database

Realtime Database writes audit logs for instance management and for data access.

## Signature / Usage

Query in the Logs Explorer:

```text
protoPayload.serviceName="firebasedatabase.googleapis.com"
```

One method:

```text
protoPayload.methodName="google.firebase.database.v1.RealtimeDatabase.Write"
```

## Options / Props

Data access, prefix `google.firebase.database.v1.RealtimeDatabase.` (log type: Data Access):

| Method | Permission |
| --- | --- |
| `Connect`, `Disconnect` | `firebasedatabase.data.connect` (`DATA_READ`) |
| `Listen`, `Read` | `firebasedatabase.data.get` (`DATA_READ`) |
| `Unlisten`, `OnDisconnectCancel` | `firebasedatabase.data.cancel` (`DATA_READ`) |
| `Write`, `OnDisconnectPut`, `OnDisconnectUpdate`, `RunOnDisconnect` | `firebasedatabase.data.update` (`DATA_WRITE`) |
| `Update` | `firebasedatabase.data.get` and `firebasedatabase.data.update` (`DATA_WRITE`) |

Instance management, prefix `google.firebase.database.v1beta.RealtimeDatabaseService.`:

| Method | Log type | Permission |
| --- | --- | --- |
| `GetDatabaseInstance` | Data Access | `firebasedatabase.instances.get` (`ADMIN_READ`) |
| `ListDatabaseInstances` | Data Access | `firebasedatabase.instances.list` (`ADMIN_READ`) |
| `CreateDatabaseInstance` | Admin Activity | `firebasedatabase.instances.create` (`ADMIN_WRITE`) |
| `DeleteDatabaseInstance` | Admin Activity | `firebasedatabase.instances.delete` (`ADMIN_WRITE`) |
| `DisableDatabaseInstance` | Admin Activity | `firebasedatabase.instances.disable` (`ADMIN_WRITE`) |
| `ReenableDatabaseInstance` | Admin Activity | `firebasedatabase.instances.reenable` (`ADMIN_WRITE`) |
| `UndeleteDatabaseInstance` | Admin Activity | `firebasedatabase.instances.undelete` (`ADMIN_WRITE`) |

## Notes

- Data Access logs must be enabled in Cloud Logging, and Cloud Logging charges for the volume.
- `protoPayload.metadata` describes the query or write in `DATA_READ` and `DATA_WRITE` entries.
- No method in the list is a long-running or streaming operation.
- Source: https://cloud.google.com/logging/docs/audit/configure-data-access (enabling Data Access logs, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Monitor usage and performance](./usage-monitor-usage.md)
- [Audit logs of the Security Rules API](../rules/cloud-audit-logs.md)
