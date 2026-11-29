---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/speech
---

# Speech-to-Text IAM roles and permissions

## Signature / Usage

Predefined roles of `speech` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `speech.*` namespace). Roles can also include permissions of other services (for example `storage.buckets.get` in `roles/speech.serviceAgent`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud Speech Administrator (`roles/speech.admin`)

- Grants full access to all resources in Speech-to-text
- Permissions (29): `speech.adaptations.execute`, `speech.config.get`, `speech.config.update`, `speech.customClasses.create`, `speech.customClasses.delete`, `speech.customClasses.get`, `speech.customClasses.list`, `speech.customClasses.undelete`, `speech.customClasses.update`, `speech.locations.get`, `speech.locations.list`, `speech.operations.cancel`, `speech.operations.delete`, `speech.operations.get`, `speech.operations.list`, `speech.operations.wait`, `speech.phraseSets.create`, `speech.phraseSets.delete`, `speech.phraseSets.get`, `speech.phraseSets.list`, `speech.phraseSets.undelete`, `speech.phraseSets.update`, `speech.recognizers.create`, `speech.recognizers.delete`, `speech.recognizers.get`, `speech.recognizers.list`, `speech.recognizers.recognize`, `speech.recognizers.undelete`, `speech.recognizers.update`

#### Cloud Speech Editor (`roles/speech.editor`)

- Grants access to edit resources in Speech-to-text
- Permissions (27): `speech.adaptations.execute`, `speech.customClasses.create`, `speech.customClasses.delete`, `speech.customClasses.get`, `speech.customClasses.list`, `speech.customClasses.undelete`, `speech.customClasses.update`, `speech.locations.get`, `speech.locations.list`, `speech.operations.cancel`, `speech.operations.delete`, `speech.operations.get`, `speech.operations.list`, `speech.operations.wait`, `speech.phraseSets.create`, `speech.phraseSets.delete`, `speech.phraseSets.get`, `speech.phraseSets.list`, `speech.phraseSets.undelete`, `speech.phraseSets.update`, `speech.recognizers.create`, `speech.recognizers.delete`, `speech.recognizers.get`, `speech.recognizers.list`, `speech.recognizers.recognize`, `speech.recognizers.undelete`, `speech.recognizers.update`

#### Cloud Speech Client (`roles/speech.client`)

- Grants access to the recognition APIs.
- Permissions (13): `speech.adaptations.execute`, `speech.customClasses.get`, `speech.customClasses.list`, `speech.locations.get`, `speech.locations.list`, `speech.operations.get`, `speech.operations.list`, `speech.operations.wait`, `speech.phraseSets.get`, `speech.phraseSets.list`, `speech.recognizers.get`, `speech.recognizers.list`, `speech.recognizers.recognize`

#### Cloud Speech-to-Text Service Agent (`roles/speech.serviceAgent`)

- Gives Speech-to-Text service account access to Cloud Storage resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (6): `storage.buckets.get`, `storage.buckets.list`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/speech.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `speech.adaptations.execute` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` (+1 service agent role) |
| `speech.config.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/iam.supportUser` |
| `speech.config.update` | `roles/admin`, `roles/owner`, `roles/speech.admin` |
| `speech.customClasses.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.customClasses.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.customClasses.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` (+2 service agent roles) |
| `speech.customClasses.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/speech.client`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `speech.customClasses.undelete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.customClasses.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` |
| `speech.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/speech.client`, `roles/wiz.cloudInventoryViewer` |
| `speech.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` (+1 service agent role) |
| `speech.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/speech.client` |
| `speech.operations.wait` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` |
| `speech.phraseSets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.phraseSets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.phraseSets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` (+2 service agent roles) |
| `speech.phraseSets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/speech.client`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `speech.phraseSets.undelete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.phraseSets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.recognizers.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` (+1 service agent role) |
| `speech.recognizers.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.recognizers.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` (+2 service agent roles) |
| `speech.recognizers.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/speech.client`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `speech.recognizers.recognize` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/speech.admin`, `roles/speech.editor`, `roles/iam.supportUser`, `roles/speech.client` (+1 service agent role) |
| `speech.recognizers.undelete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` |
| `speech.recognizers.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/speech.admin`, `roles/speech.editor` (+1 service agent role) |

## Notes

- Roles and permissions of the `speech` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/speech (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
