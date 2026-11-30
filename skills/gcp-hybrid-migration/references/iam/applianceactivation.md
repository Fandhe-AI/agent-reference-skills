---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/applianceactivation
---

# Appliance Activation Service IAM roles and permissions

## Signature / Usage

Predefined roles of `applianceactivation` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `applianceactivation.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/applianceactivation.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Appliance Admin (`roles/applianceactivation.admin`)

- Launch stage: Beta
- Admin role for Appliance
- Permissions (7): `applianceactivation.rttCommands.approve`, `applianceactivation.rttCommands.create`, `applianceactivation.rttCommands.get`, `applianceactivation.rttCommands.list`, `applianceactivation.rttCommands.sendResult`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Appliance Viewer (`roles/applianceactivation.viewer`)

- Launch stage: Beta
- Viewer role for Appliance
- Permissions (4): `applianceactivation.rttCommands.get`, `applianceactivation.rttCommands.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Appliance troubleshooting commands approver (`roles/applianceactivation.approver`)

- Launch stage: Beta
- Grants access to approve commands to run on appliances
- Permissions (4): `applianceactivation.rttCommands.approve`, `applianceactivation.rttCommands.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### On-appliance troubleshooting client (`roles/applianceactivation.client`)

- Launch stage: Beta
- Grants access to read commands for an appliance and send its result.
- Permissions (2): `applianceactivation.rttCommands.get`, `applianceactivation.rttCommands.sendResult`

#### Appliance troubleshooter (`roles/applianceactivation.troubleshooter`)

- Launch stage: Beta
- Grants access to send new commands to run on appliances and view the outputs
- Permissions (5): `applianceactivation.rttCommands.create`, `applianceactivation.rttCommands.get`, `applianceactivation.rttCommands.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/applianceactivation.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `applianceactivation.rttCommands.approve` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/applianceactivation.admin`, `roles/applianceactivation.approver` |
| `applianceactivation.rttCommands.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/applianceactivation.admin`, `roles/applianceactivation.troubleshooter` |
| `applianceactivation.rttCommands.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/applianceactivation.admin`, `roles/applianceactivation.viewer`, `roles/applianceactivation.approver`, `roles/applianceactivation.client`, `roles/applianceactivation.troubleshooter`, `roles/iam.supportUser` |
| `applianceactivation.rttCommands.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/applianceactivation.admin`, `roles/applianceactivation.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/applianceactivation.troubleshooter`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `applianceactivation.rttCommands.sendResult` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/applianceactivation.admin`, `roles/applianceactivation.client` |

## Notes

- Roles and permissions of the `applianceactivation` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/applianceactivation (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
