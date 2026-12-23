---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/firebasetelemetry
---

# Firebase Telemetry IAM roles and permissions

## Signature / Usage

Predefined roles of `firebasetelemetry` (role ID, description, included permissions). The official page lists no permissions of the `firebasetelemetry` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### Firebase Telemetry Service Agent (`roles/firebasetelemetry.serviceAgent`)

- Access to Cloud Storage, Cloud Monitoring, and Cloud Logging for Firebase Telemetry.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (21): `cloudtrace.traces.patch`, `logging.buckets.create`, `logging.buckets.get`, `logging.buckets.list`, `logging.buckets.update`, `logging.logEntries.create`, `logging.logEntries.route`, `logging.sinks.create`, `logging.sinks.delete`, `logging.sinks.get`, `logging.sinks.list`, `logging.sinks.update`, `monitoring.metricDescriptors.create`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`, `storage.buckets.get`, `storage.objects.get`, `telemetry.traces.write`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/firebasetelemetry.serviceAgent
```

## Notes

- Roles and permissions of the `firebasetelemetry` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `firebasetelemetry` belongs to the scope of the `gcp-observability` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/firebasetelemetry (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
