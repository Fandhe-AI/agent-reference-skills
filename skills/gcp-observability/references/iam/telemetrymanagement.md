---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/telemetrymanagement
---

# Telemetry Management IAM roles and permissions

## Signature / Usage

Predefined roles of `telemetrymanagement` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `telemetrymanagement.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/telemetrymanagement.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Telemetry Management Admin (`roles/telemetrymanagement.admin`)

- Launch stage: Beta
- Full access to Telemetry Management resources.
- Permissions (14): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `telemetrymanagement.locations.get`, `telemetrymanagement.locations.list`, `telemetrymanagement.operations.delete`, `telemetrymanagement.operations.get`, `telemetrymanagement.operations.list`, `telemetrymanagement.pipelines.get`, `telemetrymanagement.pipelines.list`, `telemetrymanagement.routes.create`, `telemetrymanagement.routes.delete`, `telemetrymanagement.routes.get`, `telemetrymanagement.routes.list`, `telemetrymanagement.routes.update`

#### Telemetry Management Viewer (`roles/telemetrymanagement.viewer`)

- Launch stage: Beta
- Readonly access to Telemetry Management resources.
- Permissions (10): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `telemetrymanagement.locations.get`, `telemetrymanagement.locations.list`, `telemetrymanagement.operations.get`, `telemetrymanagement.operations.list`, `telemetrymanagement.pipelines.get`, `telemetrymanagement.pipelines.list`, `telemetrymanagement.routes.get`, `telemetrymanagement.routes.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/telemetrymanagement.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `telemetrymanagement.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.supportUser` |
| `telemetrymanagement.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `telemetrymanagement.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/telemetrymanagement.admin` |
| `telemetrymanagement.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.supportUser` |
| `telemetrymanagement.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `telemetrymanagement.pipelines.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.supportUser` |
| `telemetrymanagement.pipelines.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `telemetrymanagement.routes.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/telemetrymanagement.admin` |
| `telemetrymanagement.routes.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/telemetrymanagement.admin` |
| `telemetrymanagement.routes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.supportUser` |
| `telemetrymanagement.routes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/telemetrymanagement.admin`, `roles/telemetrymanagement.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `telemetrymanagement.routes.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/telemetrymanagement.admin` |

## Notes

- Roles and permissions of the `telemetrymanagement` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `telemetrymanagement` belongs to the scope of the `gcp-observability` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/telemetrymanagement (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
