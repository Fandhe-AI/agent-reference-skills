---
source: https://docs.cloud.google.com/livestream/docs/how-to/audit-logging
---

# Audit logging for Live Stream API

Cloud Audit Logs for Live Stream API track administrative and data-access operations on your resources to help you monitor access and configuration changes. You can query them in Logs Explorer and see which Live Stream API methods generate audit logs.

## Signature / Usage

### Query all Live Stream API audit logs

In the Google Cloud console go to Logs Explorer (https://console.cloud.google.com/logs/query), paste the following into the **Query** field and click **Run query**:

```text
protoPayload.serviceName="livestream.googleapis.com"
```

### Query one method

The source gives a filter for each method of the form `protoPayload.methodName="google.cloud.video.livestream.v1.LivestreamService.StartChannel"` (shown for `StartChannel`; the `google.longrunning.Operations.*` methods use their full names).

## Options / Props

### Methods

Method names are prefixed `google.cloud.video.livestream.v1.LivestreamService.` unless shown as `google.longrunning.Operations.`.

| Method | Audit log type | Permission | LRO |
|---|---|---|---|
| `CreateAsset` | Admin activity | `livestream.assets.create - ADMIN_WRITE` | yes |
| `CreateChannel` | Admin activity | `livestream.channels.create - ADMIN_WRITE` | yes |
| `CreateClip` | Admin activity | `livestream.clips.create - ADMIN_WRITE` | yes |
| `CreateDvrSession` | Admin activity | `livestream.dvrSessions.create - ADMIN_WRITE` | yes |
| `CreateEvent` | Admin activity | `livestream.events.create - ADMIN_WRITE` | no |
| `CreateInput` | Admin activity | `livestream.inputs.create - ADMIN_WRITE` | yes |
| `DeleteAsset` | Admin activity | `livestream.assets.delete - ADMIN_WRITE` | yes |
| `DeleteChannel` | Admin activity | `livestream.channels.delete - ADMIN_WRITE` | yes |
| `DeleteClip` | Admin activity | `livestream.clips.delete - ADMIN_WRITE` | yes |
| `DeleteDvrSession` | Admin activity | `livestream.dvrSessions.delete - ADMIN_WRITE` | yes |
| `DeleteEvent` | Admin activity | `livestream.events.delete - ADMIN_WRITE` | no |
| `DeleteInput` | Admin activity | `livestream.inputs.delete - ADMIN_WRITE` | yes |
| `GetAsset` | Data access | `livestream.assets.get - ADMIN_READ` | no |
| `GetChannel` | Data access | `livestream.channels.get - ADMIN_READ` | no |
| `GetClip` | Data access | `livestream.clips.get - ADMIN_READ` | no |
| `GetDvrSession` | Data access | `livestream.dvrSessions.get - ADMIN_READ` | no |
| `GetEvent` | Data access | `livestream.events.get - ADMIN_READ` | no |
| `GetInput` | Data access | `livestream.inputs.get - ADMIN_READ` | no |
| `GetPool` | Data access | `livestream.pools.get - ADMIN_READ` | no |
| `ListAssets` | Data access | `livestream.assets.list - ADMIN_READ` | no |
| `ListChannels` | Data access | `livestream.channels.list - ADMIN_READ` | no |
| `ListClips` | Data access | `livestream.clips.list - ADMIN_READ` | no |
| `ListDvrSessions` | Data access | `livestream.dvrSessions.list - ADMIN_READ` | no |
| `ListEvents` | Data access | `livestream.events.list - ADMIN_READ` | no |
| `ListInputs` | Data access | `livestream.inputs.list - ADMIN_READ` | no |
| `PreviewInput` | Data access | `livestream.inputs.preview - DATA_READ` | no |
| `StartChannel` | Admin activity | `livestream.channels.start - ADMIN_WRITE` | yes |
| `StartDistribution` | Admin activity | `livestream.channels.startdistribution - ADMIN_WRITE` | yes |
| `StopChannel` | Admin activity | `livestream.channels.stop - ADMIN_WRITE` | yes |
| `StopDistribution` | Admin activity | `livestream.channels.stopdistribution - ADMIN_WRITE` | yes |
| `UpdateChannel` | Admin activity | `livestream.channels.update - ADMIN_WRITE` | yes |
| `UpdateDvrSession` | Admin activity | `livestream.dvrSessions.update - ADMIN_WRITE` | yes |
| `UpdateInput` | Admin activity | `livestream.inputs.update - ADMIN_WRITE` | yes |
| `UpdatePool` | Admin activity | `livestream.pools.update - ADMIN_WRITE` | yes |
| `google.longrunning.Operations.CancelOperation` | Admin activity | `livestream.operations.cancel - ADMIN_WRITE` | no |
| `google.longrunning.Operations.DeleteOperation` | Admin activity | `livestream.operations.delete - ADMIN_WRITE` | no |
| `google.longrunning.Operations.GetOperation` | Data access | `livestream.operations.get - ADMIN_READ` | no |
| `google.longrunning.Operations.ListOperations` | Data access | `livestream.operations.list - ADMIN_READ` | no |

### Methods that don't produce audit logs

| Method |
|---|
| `google.cloud.location.Locations.GetLocation` |
| `google.cloud.location.Locations.ListLocations` |
| `google.longrunning.Operations.WaitOperation` |

## Notes

- Each IAM permission has a `type` property: `ADMIN_READ`, `ADMIN_WRITE`, `DATA_READ`, or `DATA_WRITE`. Methods requiring `DATA_READ`, `DATA_WRITE` or `ADMIN_READ` generate Data Access audit logs; methods requiring `ADMIN_WRITE` generate Admin Activity audit logs. LRO methods usually generate two audit log entries: one when the operation starts and another when it ends.
- A method might not produce audit logs because it is a high volume method involving significant log generation and storage costs, it has low auditing value, or another audit or platform log already provides method coverage.
- The source links Enable Data Access audit logs (https://docs.cloud.google.com/logging/docs/audit/configure-data-access), Types of audit logs (https://docs.cloud.google.com/logging/docs/audit#types), Audit log entry structure, Storing and routing audit logs, and the Cloud Logging pricing summary.
- For how permissions are evaluated per method, see the Identity and Access Management documentation for Live Stream API.
- The source page lists a per-method section with the same Method / Audit log type / Permission / LRO / Filter fields; they are consolidated into the Methods table (all 38 sections, checked against the source), and the source's "Methods by permission type" table groups the same methods by `ADMIN_READ`, `ADMIN_WRITE` and `DATA_READ`.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/audit-logging (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring.md](./monitoring.md)
