---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/servicesecurityinsights
---

# Service Security Insights IAM roles and permissions

## Signature / Usage

Predefined roles of `servicesecurityinsights` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `servicesecurityinsights.*` namespace).

### Roles

#### Security Insights Viewer (`roles/servicesecurityinsights.securityInsightsViewer`)

- Launch stage: Beta
- Read-only access to Security Insights resources
- Permissions (8): `servicesecurityinsights.clusterSecurityInfo.get`, `servicesecurityinsights.clusterSecurityInfo.list`, `servicesecurityinsights.policies.get`, `servicesecurityinsights.projectStates.get`, `servicesecurityinsights.securityInfo.list`, `servicesecurityinsights.securityViews.get`, `servicesecurityinsights.workloadPolicies.list`, `servicesecurityinsights.workloadSecurityInfo.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/servicesecurityinsights.securityInsightsViewer
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `servicesecurityinsights.clusterSecurityInfo.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.clusterSecurityInfo.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.policies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.projectStates.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.securityInfo.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.securityViews.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.workloadPolicies.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |
| `servicesecurityinsights.workloadSecurityInfo.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.supportUser`, `roles/servicesecurityinsights.securityInsightsViewer` |

## Notes

- Roles and permissions of the `servicesecurityinsights` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/servicesecurityinsights (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
