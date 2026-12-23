---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/agentgateway
---

# Agent Gateway IAM roles and permissions

## Signature / Usage

Predefined roles of `agentgateway` (role ID, description, included permissions). The official page lists no permissions of the `agentgateway` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### Agent Gateway Service Agent (`roles/agentgateway.serviceAgent`)

- Grants Agent Gateway Service Agent permissions required to do DNS peering, to look up Agent Registry entities via AppHub Endpoint, and to call Prism.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (6): `agentregistry.aiApplications.get`, `agentregistry.bindings.fetchAvailable`, `apphubendpoint.locations.lookup`, `dns.networks.targetWithPeeringZone`, `serviceextensions.callouts.invoke`, `serviceusage.services.use`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/agentgateway.serviceAgent
```

## Notes

- Roles and permissions of the `agentgateway` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/agentgateway (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
