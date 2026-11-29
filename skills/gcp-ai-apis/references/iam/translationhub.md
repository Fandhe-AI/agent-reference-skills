---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/translationhub
---

# Translation Hub IAM roles and permissions

## Signature / Usage

Predefined roles of `translationhub` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `translationhub.*` namespace). Roles can also include permissions of other services (for example `automl.models.get` in `roles/translationhub.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Translation Hub Admin (`roles/translationhub.admin`)

- Launch stage: Beta
- Admin of Translation Hub
- Permissions (18): `automl.models.get`, `automl.models.list`, `automl.models.predict`, `cloudtranslate.customModels.get`, `cloudtranslate.customModels.list`, `cloudtranslate.customModels.predict`, `cloudtranslate.glossaries.create`, `cloudtranslate.glossaries.delete`, `cloudtranslate.glossaries.get`, `cloudtranslate.glossaries.list`, `cloudtranslate.glossaries.predict`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `translationhub.portals.create`, `translationhub.portals.delete`, `translationhub.portals.get`, `translationhub.portals.list`, `translationhub.portals.update`

#### Translation Hub Viewer (`roles/translationhub.viewer`)

- Launch stage: Beta
- Viewer role for Translation Hub
- Permissions (4): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `translationhub.portals.get`, `translationhub.portals.list`

#### Translation Hub Portal User (`roles/translationhub.portalUser`)

- Launch stage: Beta
- Portal user of Translation Hub
- Permissions (13): `automl.models.get`, `automl.models.list`, `automl.models.predict`, `cloudtranslate.customModels.get`, `cloudtranslate.customModels.list`, `cloudtranslate.customModels.predict`, `cloudtranslate.glossaries.get`, `cloudtranslate.glossaries.list`, `cloudtranslate.glossaries.predict`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `translationhub.portals.get`, `translationhub.portals.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/translationhub.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `translationhub.portals.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/translationhub.admin` |
| `translationhub.portals.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/translationhub.admin` |
| `translationhub.portals.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/translationhub.admin`, `roles/translationhub.viewer`, `roles/iam.supportUser`, `roles/translationhub.portalUser` |
| `translationhub.portals.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/translationhub.admin`, `roles/translationhub.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/translationhub.portalUser` |
| `translationhub.portals.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/translationhub.admin` |

## Notes

- Roles and permissions of the `translationhub` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Deprecated product: the Translation Hub deprecations page says "Starting on June 30, 2025, Translation Hub is officially deprecated and will no longer be supported. You can continue using Translation Hub until September 20, 2026, when it will be shut down." (https://docs.cloud.google.com/translation-hub/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). The Cloud Translation copy of that notice (https://docs.cloud.google.com/translate/docs/deprecations/translation-hub) says "For continued service, you should migrate to Cloud Translation"; see the `cloudtranslate` roles in [cloudtranslate.md](./cloudtranslate.md).
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/translationhub (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
