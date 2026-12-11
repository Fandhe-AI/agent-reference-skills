---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudsecuritycompliance
---

# Cloud Security Compliance IAM roles and permissions (part 2/2)

## Signature / Usage

For each permission of `cloudsecuritycompliance`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [cloudsecuritycompliance-1.md](./cloudsecuritycompliance-1.md). The permissions table covers only the permissions the official page lists for this service (the `cloudsecuritycompliance.*` namespace). Roles can also include permissions of other services (for example `auditmanager.auditReports.generate` in `roles/cloudsecuritycompliance.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/cloudsecuritycompliance.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudsecuritycompliance.admin
```

## Options / Props

### Permissions and the roles that contain them (continued)

| Permission | Roles |
|---|---|
| `cloudsecuritycompliance.frameworks.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/assuredworkloads.admin`, `roles/assuredworkloads.editor`, `roles/cloudsecuritycompliance.admin`, `roles/securitycenter.admin` |
| `cloudsecuritycompliance.locations.enrollResource` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecuritycompliance.admin`, `roles/securitycenter.admin` |
| `cloudsecuritycompliance.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudsecuritycompliance.admin`, `roles/cloudsecuritycompliance.viewer`, `roles/designcenter.admin`, `roles/designcenter.editor`, `roles/designcenter.viewer`, `roles/securitycenter.admin`, `roles/apphub.appManagementViewer`, `roles/cloudhub.operator`, `roles/designcenter.applicationAdmin`, `roles/designcenter.applicationEditor`, `roles/designcenter.applicationViewer`, `roles/designcenter.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecuritycompliance.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudsecuritycompliance.admin`, `roles/cloudsecuritycompliance.viewer`, `roles/designcenter.admin`, `roles/designcenter.editor`, `roles/designcenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/apphub.appManagementViewer`, `roles/cloudhub.operator`, `roles/designcenter.applicationAdmin`, `roles/designcenter.applicationEditor`, `roles/designcenter.applicationViewer`, `roles/designcenter.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecuritycompliance.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecuritycompliance.admin`, `roles/securitycenter.admin` |
| `cloudsecuritycompliance.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecuritycompliance.admin`, `roles/securitycenter.admin` |
| `cloudsecuritycompliance.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudsecuritycompliance.admin`, `roles/cloudsecuritycompliance.viewer`, `roles/designcenter.admin`, `roles/designcenter.editor`, `roles/designcenter.viewer`, `roles/securitycenter.admin`, `roles/apphub.appManagementViewer`, `roles/cloudhub.operator`, `roles/designcenter.applicationAdmin`, `roles/designcenter.applicationEditor`, `roles/designcenter.applicationViewer`, `roles/designcenter.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` (+1 service agent role) |
| `cloudsecuritycompliance.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudsecuritycompliance.admin`, `roles/cloudsecuritycompliance.viewer`, `roles/designcenter.admin`, `roles/designcenter.editor`, `roles/designcenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/apphub.appManagementViewer`, `roles/cloudhub.operator`, `roles/designcenter.applicationAdmin`, `roles/designcenter.applicationEditor`, `roles/designcenter.applicationViewer`, `roles/designcenter.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecuritycompliance.resourceEnrollmentStatuses.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudsecuritycompliance.admin`, `roles/cloudsecuritycompliance.viewer`, `roles/designcenter.admin`, `roles/designcenter.editor`, `roles/designcenter.viewer`, `roles/securitycenter.admin`, `roles/apphub.appManagementViewer`, `roles/cloudhub.operator`, `roles/designcenter.applicationAdmin`, `roles/designcenter.applicationEditor`, `roles/designcenter.applicationViewer`, `roles/designcenter.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecuritycompliance.resourceEnrollmentStatuses.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudsecuritycompliance.admin`, `roles/cloudsecuritycompliance.viewer`, `roles/designcenter.admin`, `roles/designcenter.editor`, `roles/designcenter.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/apphub.appManagementViewer`, `roles/cloudhub.operator`, `roles/designcenter.applicationAdmin`, `roles/designcenter.applicationEditor`, `roles/designcenter.applicationViewer`, `roles/designcenter.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |

## Notes

- Roles and permissions of the `cloudsecuritycompliance` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudsecuritycompliance (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
