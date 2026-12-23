---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/anthos
---

# Anthos IAM roles and permissions

## Signature / Usage

Predefined roles of `anthos` (role ID, description, included permissions). The official page lists no permissions of the `anthos` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### Anthos Service Agent (`roles/anthos.serviceAgent`)

- Gives the Anthos service agent access to Google Cloud resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (17): `gkehub.features.get`, `gkehub.locations.get`, `gkehub.locations.list`, `gkehub.memberships.get`, `gkehub.memberships.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/anthos.serviceAgent
```

## Notes

- Roles and permissions of the `anthos` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/anthos (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
