---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/recaptchaenterprise
---

# Google Cloud Fraud Defense IAM roles and permissions

## Signature / Usage

Predefined roles of `recaptchaenterprise` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `recaptchaenterprise.*` namespace). Roles can also include permissions of other services (for example `monitoring.timeSeries.list` in `roles/recaptchaenterprise.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### reCAPTCHA Enterprise Admin (`roles/recaptchaenterprise.admin`)

- Access to view and modify reCAPTCHA Enterprise keys
- Permissions (27): `monitoring.timeSeries.list`, `recaptchaenterprise.assessments.annotate`, `recaptchaenterprise.assessments.create`, `recaptchaenterprise.firewallpolicies.create`, `recaptchaenterprise.firewallpolicies.delete`, `recaptchaenterprise.firewallpolicies.get`, `recaptchaenterprise.firewallpolicies.list`, `recaptchaenterprise.firewallpolicies.update`, `recaptchaenterprise.keys.create`, `recaptchaenterprise.keys.createTagBinding`, `recaptchaenterprise.keys.delete`, `recaptchaenterprise.keys.deleteTagBinding`, `recaptchaenterprise.keys.get`, `recaptchaenterprise.keys.list`, `recaptchaenterprise.keys.listEffectiveTags`, `recaptchaenterprise.keys.listTagBindings`, `recaptchaenterprise.keys.retrievelegacysecretkey`, `recaptchaenterprise.keys.update`, `recaptchaenterprise.metrics.get`, `recaptchaenterprise.policies.get`, `recaptchaenterprise.policies.update`, `recaptchaenterprise.projectmetadata.get`, `recaptchaenterprise.projectmetadata.update`, `recaptchaenterprise.relatedaccountgroupmemberships.list`, `recaptchaenterprise.relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### reCAPTCHA Enterprise Editor (`roles/recaptchaenterprise.editor`)

- Editor role for reCAPTCHA Enterprise
- Permissions (25): `monitoring.timeSeries.list`, `recaptchaenterprise.assessments.annotate`, `recaptchaenterprise.assessments.create`, `recaptchaenterprise.firewallpolicies.create`, `recaptchaenterprise.firewallpolicies.delete`, `recaptchaenterprise.firewallpolicies.get`, `recaptchaenterprise.firewallpolicies.list`, `recaptchaenterprise.firewallpolicies.update`, `recaptchaenterprise.keys.create`, `recaptchaenterprise.keys.delete`, `recaptchaenterprise.keys.get`, `recaptchaenterprise.keys.list`, `recaptchaenterprise.keys.listEffectiveTags`, `recaptchaenterprise.keys.listTagBindings`, `recaptchaenterprise.keys.retrievelegacysecretkey`, `recaptchaenterprise.keys.update`, `recaptchaenterprise.metrics.get`, `recaptchaenterprise.policies.get`, `recaptchaenterprise.policies.update`, `recaptchaenterprise.projectmetadata.get`, `recaptchaenterprise.projectmetadata.update`, `recaptchaenterprise.relatedaccountgroupmemberships.list`, `recaptchaenterprise.relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### reCAPTCHA Enterprise Viewer (`roles/recaptchaenterprise.viewer`)

- Access to view reCAPTCHA Enterprise keys and metrics
- Permissions (14): `monitoring.timeSeries.list`, `recaptchaenterprise.firewallpolicies.get`, `recaptchaenterprise.firewallpolicies.list`, `recaptchaenterprise.keys.get`, `recaptchaenterprise.keys.list`, `recaptchaenterprise.keys.listEffectiveTags`, `recaptchaenterprise.keys.listTagBindings`, `recaptchaenterprise.metrics.get`, `recaptchaenterprise.policies.get`, `recaptchaenterprise.projectmetadata.get`, `recaptchaenterprise.relatedaccountgroupmemberships.list`, `recaptchaenterprise.relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### reCAPTCHA Enterprise Agent (`roles/recaptchaenterprise.agent`)

- Access to create and annotate reCAPTCHA Enterprise assessments
- Permissions (7): `recaptchaenterprise.assessments.annotate`, `recaptchaenterprise.assessments.create`, `recaptchaenterprise.firewallpolicies.list`, `recaptchaenterprise.relatedaccountgroupmemberships.list`, `recaptchaenterprise.relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/recaptchaenterprise.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `recaptchaenterprise.assessments.annotate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.agent` (+1 service agent role) |
| `recaptchaenterprise.assessments.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.agent` (+2 service agent roles) |
| `recaptchaenterprise.firewallpolicies.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` |
| `recaptchaenterprise.firewallpolicies.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` |
| `recaptchaenterprise.firewallpolicies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.supportUser` |
| `recaptchaenterprise.firewallpolicies.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/recaptchaenterprise.agent` |
| `recaptchaenterprise.firewallpolicies.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` |
| `recaptchaenterprise.keys.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` (+2 service agent roles) |
| `recaptchaenterprise.keys.createTagBinding` | `roles/admin`, `roles/owner`, `roles/recaptchaenterprise.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `recaptchaenterprise.keys.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` (+1 service agent role) |
| `recaptchaenterprise.keys.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/recaptchaenterprise.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `recaptchaenterprise.keys.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.supportUser` (+2 service agent roles) |
| `recaptchaenterprise.keys.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `recaptchaenterprise.keys.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `recaptchaenterprise.keys.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `recaptchaenterprise.keys.retrievelegacysecretkey` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` |
| `recaptchaenterprise.keys.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` (+1 service agent role) |
| `recaptchaenterprise.metrics.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.supportUser` |
| `recaptchaenterprise.policies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.supportUser` |
| `recaptchaenterprise.policies.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` |
| `recaptchaenterprise.projectmetadata.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.supportUser` |
| `recaptchaenterprise.projectmetadata.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor` |
| `recaptchaenterprise.relatedaccountgroupmemberships.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/recaptchaenterprise.agent` |
| `recaptchaenterprise.relatedaccountgroups.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/recaptchaenterprise.admin`, `roles/recaptchaenterprise.editor`, `roles/recaptchaenterprise.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/recaptchaenterprise.agent` |

## Notes

- Roles and permissions of the `recaptchaenterprise` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/recaptchaenterprise (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
