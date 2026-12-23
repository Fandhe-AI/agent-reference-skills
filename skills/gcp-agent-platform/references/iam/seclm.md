---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/seclm
---

# SecLM IAM roles and permissions

## Signature / Usage

Predefined roles of `seclm` (role ID, description, included permissions). The official page lists no permissions of the `seclm` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### SecLM Service Agent (`roles/seclm.serviceAgent`)

- Service agent used by SecLM to access resources used by SecLM Workbenches.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (9): `aiplatform.endpoints.predict`, `aiplatform.locations.get`, `aiplatform.ragCorpora.get`, `aiplatform.ragCorpora.list`, `aiplatform.ragCorpora.query`, `discoveryengine.dataStores.completeQuery`, `discoveryengine.dataStores.get`, `discoveryengine.dataStores.list`, `discoveryengine.servingConfigs.search`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/seclm.serviceAgent
```

## Notes

- Roles and permissions of the `seclm` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/seclm (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
