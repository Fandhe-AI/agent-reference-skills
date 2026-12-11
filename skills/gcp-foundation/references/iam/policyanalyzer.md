---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/policyanalyzer
---

# Policy Analyzer IAM roles and permissions

## Signature / Usage

Predefined roles of `policyanalyzer` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `policyanalyzer.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/policyanalyzer.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Policyanalyzer Admin (`roles/policyanalyzer.admin`)

- Launch stage: Beta
- Admin role for policyanalyzer
- Permissions (5): `policyanalyzer.resourceAuthorizationActivities.query`, `policyanalyzer.serviceAccountKeyLastAuthenticationActivities.query`, `policyanalyzer.serviceAccountLastAuthenticationActivities.query`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Policyanalyzer Viewer (`roles/policyanalyzer.viewer`)

- Launch stage: Beta
- Viewer role for policyanalyzer
- Permissions (5): `policyanalyzer.resourceAuthorizationActivities.query`, `policyanalyzer.serviceAccountKeyLastAuthenticationActivities.query`, `policyanalyzer.serviceAccountLastAuthenticationActivities.query`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Activity Analysis Viewer (`roles/policyanalyzer.activityAnalysisViewer`)

- Launch stage: Beta
- Viewer user that can read all activity analysis.
- Permissions (3): `policyanalyzer.resourceAuthorizationActivities.query`, `policyanalyzer.serviceAccountKeyLastAuthenticationActivities.query`, `policyanalyzer.serviceAccountLastAuthenticationActivities.query`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/policyanalyzer.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `policyanalyzer.resourceAuthorizationActivities.query` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/policyanalyzer.admin`, `roles/policyanalyzer.viewer`, `roles/iam.denyAdmin`, `roles/iam.supportUser`, `roles/policyanalyzer.activityAnalysisViewer` |
| `policyanalyzer.serviceAccountKeyLastAuthenticationActivities.query` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/policyanalyzer.admin`, `roles/policyanalyzer.viewer`, `roles/iam.supportUser`, `roles/policyanalyzer.activityAnalysisViewer`, `roles/wiz.cloudInventoryViewer` |
| `policyanalyzer.serviceAccountLastAuthenticationActivities.query` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/policyanalyzer.admin`, `roles/policyanalyzer.viewer`, `roles/iam.supportUser`, `roles/policyanalyzer.activityAnalysisViewer`, `roles/wiz.cloudInventoryViewer` |

## Notes

- Roles and permissions of the `policyanalyzer` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/policyanalyzer (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
