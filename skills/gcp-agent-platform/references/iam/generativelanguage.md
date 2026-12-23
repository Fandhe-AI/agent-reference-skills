---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/generativelanguage
---

# Gemini API IAM roles and permissions

## Signature / Usage

Predefined roles of `generativelanguage` (role ID, description, included permissions). The official page lists no permissions of the `generativelanguage` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### Generative Language Service Agent (`roles/generativelanguage.serviceAgent`)

- Grants Generative Language Service Agent permissions required to read data from GCS buckets.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (2): `storage.buckets.get`, `storage.objects.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/generativelanguage.serviceAgent
```

## Notes

- Roles and permissions of the `generativelanguage` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `generativelanguage` belongs to the scope of the `gcp-agent-platform` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/generativelanguage (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
