---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/geminicodeassistmanagement
---

# Gemini Code Assist Management IAM roles and permissions

## Signature / Usage

Predefined roles of `geminicodeassistmanagement` (role ID, description, included permissions). The official page lists no permissions of the `geminicodeassistmanagement` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### Gemini Code Assist Management Service Agent (`roles/geminicodeassistmanagement.serviceAgent`)

- Gives Gemini Code Assist Management Service Agent access to Cloud Platform resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (6): `developerconnect.connections.get`, `developerconnect.connections.httpProxyRead`, `developerconnect.connections.httpProxyWrite`, `developerconnect.connections.use`, `developerconnect.gitRepositoryLinks.get`, `developerconnect.operations.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/geminicodeassistmanagement.serviceAgent
```

## Notes

- Roles and permissions of the `geminicodeassistmanagement` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/geminicodeassistmanagement (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
