---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/bigqueryconnection
---

# BigQuery Connection API IAM roles and permissions

## Signature / Usage

Predefined roles of `bigqueryconnection` (role ID, description, included permissions). The official page lists no permissions of the `bigqueryconnection` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### BigQuery Connection Service Agent (`roles/bigqueryconnection.serviceAgent`)

- Gives BigQuery Connection Service access to Cloud SQL instances in user projects.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (10): `cloudsql.instances.connect`, `cloudsql.instances.get`, `logging.logEntries.create`, `logging.logEntries.route`, `monitoring.metricDescriptors.create`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/bigqueryconnection.serviceAgent
```

## Notes

- Roles and permissions of the `bigqueryconnection` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/bigqueryconnection (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
