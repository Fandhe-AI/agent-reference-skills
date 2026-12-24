---
source: https://firebase.google.com/docs/storage/monitor-storage
---

# Monitor usage and audit logs

Follow usage in the console, rule evaluations in Cloud Monitoring and administrative changes in Cloud Audit Logs.

## Signature / Usage

Audit logs in the Logs Explorer:

Snippet taken from https://firebase.google.com/docs/storage/cloud-audit-logs

```text
protoPayload.serviceName="firebasestorage.googleapis.com"
```

One method:

```text
protoPayload.methodName="google.firebase.storage.controlplane.v1beta.FirebaseStorageService.CreateDefaultBucket"
```

### Chart and alert

1. In Cloud Monitoring, open the workspace of the project.
2. For a chart, go to **Dashboards**, create a dashboard, click **Add Chart** and find the resource type **Cloud Storage for Firebase**.
3. For an alert, go to **Alerting**, create a policy with a condition on the metric and add a notification channel.

## Options / Props

| Place | Shows | Updated |
| --- | --- | --- |
| Console **Usage** tab | Bytes stored, object count | Within 24 hours |
| Console **Usage** tab | Bandwidth, download requests | Every few hours |
| Console **Rules** tab, Cloud Monitoring | Rule evaluations by result (`ALLOW`, `DENY`, `ERROR`) | Sampled every 60 seconds, up to 4 minutes delay |
| **Usage and billing** dashboard | Billed usage | — |

Audited methods, prefix `google.firebase.storage.controlplane.v1beta.FirebaseStorageService.` (the same methods exist in `v1alpha`):

| Method | Log type | Permission |
| --- | --- | --- |
| `AddFirebase` | Admin Activity | `firebasestorage.buckets.addFirebase` |
| `RemoveFirebase` | Admin Activity | `firebasestorage.buckets.removeFirebase` |
| `CreateDefaultBucket` | Admin Activity | `firebasestorage.defaultBucket.create` |
| `DeleteDefaultBucket` | Admin Activity | `firebasestorage.defaultBucket.delete` |
| `GetBucket` / `ListBuckets` | Data Access | `firebasestorage.buckets.get` / `firebasestorage.buckets.list` |
| `GetDefaultBucket` | Data Access | `firebasestorage.defaultBucket.get` |

## Notes

- The dashboard can differ slightly from the billing report, which is final.
- An alert on denied evaluations helps to notice an attack or a rule that is too strict.
- The audit logs above cover the management of buckets, not uploads and downloads of single files.
- If a VPC Service Controls perimeter blocks a request, the audit logs show the violation.
- A legacy `*.appspot.com` bucket also appears on the **App Engine Quotas** page.
- Source: https://firebase.google.com/docs/storage/cloud-audit-logs (audited methods, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/monitor-storage (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Google Cloud integration](./gcp-integration.md)
- [Security Rules](./security.md)
