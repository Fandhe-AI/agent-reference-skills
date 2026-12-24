---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dlp
---

# Sensitive Data Protection IAM roles and permissions (part 1/5)

## Signature / Usage

Predefined roles of `dlp` (role ID, description, included permissions). The index of permissions and the roles that contain them is on [dlp-5.md](./dlp-5.md). The permissions table covers only the permissions the official page lists for this service (the `dlp.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/dlp.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### DLP Administrator (`roles/dlp.admin`)

- Administers Sensitive Data Protection resources, including jobs and templates. Jobs read data using the Cloud Data Loss Prevention Service Agent. Principals with this role can read Cloud Storage, BigQuery, and Datastore resources accessible to the service agent without direct permissions.
- Permissions (72): `dlp.analyzeRiskTemplates.create`, `dlp.analyzeRiskTemplates.delete`, `dlp.analyzeRiskTemplates.get`, `dlp.analyzeRiskTemplates.list`, `dlp.analyzeRiskTemplates.update`, `dlp.charts.get`, `dlp.columnDataProfiles.get`, `dlp.columnDataProfiles.list`, `dlp.connections.create`, `dlp.connections.delete`, `dlp.connections.get`, `dlp.connections.list`, `dlp.connections.search`, `dlp.connections.update`, `dlp.contentPolicies.apply`, `dlp.contentPolicies.create`, `dlp.contentPolicies.delete`, `dlp.contentPolicies.get`, `dlp.contentPolicies.list`, `dlp.contentPolicies.update`, `dlp.deidentifyTemplates.create`, `dlp.deidentifyTemplates.delete`, `dlp.deidentifyTemplates.get`, `dlp.deidentifyTemplates.list`, `dlp.deidentifyTemplates.update`, `dlp.estimates.cancel`, `dlp.estimates.create`, `dlp.estimates.delete`, `dlp.estimates.get`, `dlp.estimates.list`, `dlp.fileStoreProfiles.delete`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`, `dlp.inspectFindings.list`, `dlp.inspectTemplates.create`, `dlp.inspectTemplates.delete`, `dlp.inspectTemplates.get`, `dlp.inspectTemplates.list`, `dlp.inspectTemplates.update`, `dlp.jobTriggers.create`, `dlp.jobTriggers.delete`, `dlp.jobTriggers.get`, `dlp.jobTriggers.hybridInspect`, `dlp.jobTriggers.list`, `dlp.jobTriggers.update`, `dlp.jobs.cancel`, `dlp.jobs.create`, `dlp.jobs.delete`, `dlp.jobs.get`, `dlp.jobs.hybridInspect`, `dlp.jobs.list`, `dlp.kms.encrypt`, `dlp.locations.get`, `dlp.locations.list`, `dlp.projectDataProfiles.get`, `dlp.projectDataProfiles.list`, `dlp.storedInfoTypes.create`, `dlp.storedInfoTypes.delete`, `dlp.storedInfoTypes.get`, `dlp.storedInfoTypes.list`, `dlp.storedInfoTypes.update`, `dlp.subscriptions.cancel`, `dlp.subscriptions.create`, `dlp.subscriptions.get`, `dlp.subscriptions.list`, `dlp.subscriptions.update`, `dlp.tableDataProfiles.delete`, `dlp.tableDataProfiles.get`, `dlp.tableDataProfiles.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.services.use`

#### DLP Editor (`roles/dlp.editor`)

- Edits Sensitive Data Protection resources, including jobs and triggers. Jobs read data using the Cloud Data Loss Prevention Service Agent. Principals with this role can read Cloud Storage, BigQuery, and Datastore resources accessible to the service agent without direct permissions.
- Permissions (70): `dlp.analyzeRiskTemplates.create`, `dlp.analyzeRiskTemplates.delete`, `dlp.analyzeRiskTemplates.get`, `dlp.analyzeRiskTemplates.list`, `dlp.analyzeRiskTemplates.update`, `dlp.charts.get`, `dlp.columnDataProfiles.get`, `dlp.columnDataProfiles.list`, `dlp.connections.create`, `dlp.connections.delete`, `dlp.connections.get`, `dlp.connections.list`, `dlp.connections.search`, `dlp.connections.update`, `dlp.contentPolicies.apply`, `dlp.contentPolicies.create`, `dlp.contentPolicies.delete`, `dlp.contentPolicies.get`, `dlp.contentPolicies.list`, `dlp.contentPolicies.update`, `dlp.deidentifyTemplates.create`, `dlp.deidentifyTemplates.delete`, `dlp.deidentifyTemplates.get`, `dlp.deidentifyTemplates.list`, `dlp.deidentifyTemplates.update`, `dlp.estimates.cancel`, `dlp.estimates.create`, `dlp.estimates.delete`, `dlp.estimates.get`, `dlp.estimates.list`, `dlp.fileStoreProfiles.delete`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`, `dlp.inspectFindings.list`, `dlp.inspectTemplates.create`, `dlp.inspectTemplates.delete`, `dlp.inspectTemplates.get`, `dlp.inspectTemplates.list`, `dlp.inspectTemplates.update`, `dlp.jobTriggers.create`, `dlp.jobTriggers.delete`, `dlp.jobTriggers.get`, `dlp.jobTriggers.hybridInspect`, `dlp.jobTriggers.list`, `dlp.jobTriggers.update`, `dlp.jobs.cancel`, `dlp.jobs.create`, `dlp.jobs.delete`, `dlp.jobs.get`, `dlp.jobs.hybridInspect`, `dlp.jobs.list`, `dlp.locations.get`, `dlp.locations.list`, `dlp.projectDataProfiles.get`, `dlp.projectDataProfiles.list`, `dlp.storedInfoTypes.create`, `dlp.storedInfoTypes.delete`, `dlp.storedInfoTypes.get`, `dlp.storedInfoTypes.list`, `dlp.storedInfoTypes.update`, `dlp.subscriptions.cancel`, `dlp.subscriptions.create`, `dlp.subscriptions.get`, `dlp.subscriptions.list`, `dlp.subscriptions.update`, `dlp.tableDataProfiles.delete`, `dlp.tableDataProfiles.get`, `dlp.tableDataProfiles.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### DLP User (`roles/dlp.user`)

- Inspect, Redact, and De-identify Content
- Permissions (5): `dlp.contentPolicies.apply`, `dlp.kms.encrypt`, `dlp.locations.get`, `dlp.locations.list`, `serviceusage.services.use`

#### DLP Viewer (`roles/dlp.viewer`)

- Viewer role for DLP
- Permissions (35): `dlp.analyzeRiskTemplates.get`, `dlp.analyzeRiskTemplates.list`, `dlp.charts.get`, `dlp.columnDataProfiles.get`, `dlp.columnDataProfiles.list`, `dlp.connections.get`, `dlp.connections.list`, `dlp.connections.search`, `dlp.contentPolicies.get`, `dlp.contentPolicies.list`, `dlp.deidentifyTemplates.get`, `dlp.deidentifyTemplates.list`, `dlp.estimates.get`, `dlp.estimates.list`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`, `dlp.inspectFindings.list`, `dlp.inspectTemplates.get`, `dlp.inspectTemplates.list`, `dlp.jobTriggers.get`, `dlp.jobTriggers.list`, `dlp.jobs.get`, `dlp.jobs.list`, `dlp.locations.get`, `dlp.locations.list`, `dlp.projectDataProfiles.get`, `dlp.projectDataProfiles.list`, `dlp.storedInfoTypes.get`, `dlp.storedInfoTypes.list`, `dlp.subscriptions.get`, `dlp.subscriptions.list`, `dlp.tableDataProfiles.get`, `dlp.tableDataProfiles.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### DLP Analyze Risk Templates Editor (`roles/dlp.analyzeRiskTemplatesEditor`)

- Edit DLP analyze risk templates.
- Permissions (5): `dlp.analyzeRiskTemplates.create`, `dlp.analyzeRiskTemplates.delete`, `dlp.analyzeRiskTemplates.get`, `dlp.analyzeRiskTemplates.list`, `dlp.analyzeRiskTemplates.update`

#### DLP Analyze Risk Templates Reader (`roles/dlp.analyzeRiskTemplatesReader`)

- Read DLP analyze risk templates.
- Permissions (2): `dlp.analyzeRiskTemplates.get`, `dlp.analyzeRiskTemplates.list`

#### DLP Column Data Profiles Reader (`roles/dlp.columnDataProfilesReader`)

- Read DLP column profiles.
- Permissions (2): `dlp.columnDataProfiles.get`, `dlp.columnDataProfiles.list`

#### DLP Connections Admin (`roles/dlp.connectionsAdmin`)

- Manage DLP Connections.
- Permissions (8): `dlp.connections.create`, `dlp.connections.delete`, `dlp.connections.get`, `dlp.connections.list`, `dlp.connections.search`, `dlp.connections.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### DLP Connections Viewer (`roles/dlp.connectionsReader`)

- View DLP Connections.
- Permissions (3): `dlp.connections.get`, `dlp.connections.list`, `dlp.connections.search`

#### DLP Content Policies Consumer (`roles/dlp.contentPoliciesConsumer`)

- Apply content policies.
- Permissions (2): `dlp.contentPolicies.apply`, `dlp.contentPolicies.get`

#### DLP Content Policies Editor (`roles/dlp.contentPoliciesEditor`)

- Edit DLP content policies.
- Permissions (6): `dlp.contentPolicies.apply`, `dlp.contentPolicies.create`, `dlp.contentPolicies.delete`, `dlp.contentPolicies.get`, `dlp.contentPolicies.list`, `dlp.contentPolicies.update`

#### DLP Content Policies Reader (`roles/dlp.contentPoliciesReader`)

- Read DLP content policies.
- Permissions (2): `dlp.contentPolicies.get`, `dlp.contentPolicies.list`

#### DLP Data Profiles Admin (`roles/dlp.dataProfilesAdmin`)

- Manage DLP profiles.
- Permissions (11): `dlp.charts.get`, `dlp.columnDataProfiles.get`, `dlp.columnDataProfiles.list`, `dlp.fileStoreProfiles.delete`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`, `dlp.projectDataProfiles.get`, `dlp.projectDataProfiles.list`, `dlp.tableDataProfiles.delete`, `dlp.tableDataProfiles.get`, `dlp.tableDataProfiles.list`

#### DLP Data Profiles Reader (`roles/dlp.dataProfilesReader`)

- Read DLP profiles.
- Permissions (9): `dlp.charts.get`, `dlp.columnDataProfiles.get`, `dlp.columnDataProfiles.list`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`, `dlp.projectDataProfiles.get`, `dlp.projectDataProfiles.list`, `dlp.tableDataProfiles.get`, `dlp.tableDataProfiles.list`

#### DLP De-identify Templates Editor (`roles/dlp.deidentifyTemplatesEditor`)

- Edit DLP de-identify templates.
- Permissions (5): `dlp.deidentifyTemplates.create`, `dlp.deidentifyTemplates.delete`, `dlp.deidentifyTemplates.get`, `dlp.deidentifyTemplates.list`, `dlp.deidentifyTemplates.update`

#### DLP De-identify Templates Reader (`roles/dlp.deidentifyTemplatesReader`)

- Read DLP de-identify templates.
- Permissions (2): `dlp.deidentifyTemplates.get`, `dlp.deidentifyTemplates.list`

#### DLP Cost Estimation (`roles/dlp.estimatesAdmin`)

- Manage DLP Cost Estimates.
- Permissions (5): `dlp.estimates.cancel`, `dlp.estimates.create`, `dlp.estimates.delete`, `dlp.estimates.get`, `dlp.estimates.list`

#### DLP File Store Data Profiles Admin (`roles/dlp.fileStoreProfilesAdmin`)

- Manage DLP file store profiles.
- Permissions (3): `dlp.fileStoreProfiles.delete`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`

#### DLP File Store Data Profiles Reader (`roles/dlp.fileStoreProfilesReader`)

- Read DLP file store profiles.
- Permissions (3): `dlp.charts.get`, `dlp.fileStoreProfiles.get`, `dlp.fileStoreProfiles.list`

#### DLP Inspect Findings Reader (`roles/dlp.inspectFindingsReader`)

- Read DLP stored findings.
- Permissions (1): `dlp.inspectFindings.list`

#### DLP Inspect Templates Editor (`roles/dlp.inspectTemplatesEditor`)

- Edit DLP inspect templates.
- Permissions (5): `dlp.inspectTemplates.create`, `dlp.inspectTemplates.delete`, `dlp.inspectTemplates.get`, `dlp.inspectTemplates.list`, `dlp.inspectTemplates.update`

#### DLP Inspect Templates Reader (`roles/dlp.inspectTemplatesReader`)

- Read DLP inspect templates.
- Permissions (2): `dlp.inspectTemplates.get`, `dlp.inspectTemplates.list`

#### DLP Job Triggers Editor (`roles/dlp.jobTriggersEditor`)

- Creates and edits Sensitive Data Protection job triggers. Triggered jobs read data using the Cloud Data Loss Prevention Service Agent. Principals with this role can read Cloud Storage, BigQuery, and Datastore resources accessible to the service agent without direct permissions.
- Permissions (6): `dlp.jobTriggers.create`, `dlp.jobTriggers.delete`, `dlp.jobTriggers.get`, `dlp.jobTriggers.hybridInspect`, `dlp.jobTriggers.list`, `dlp.jobTriggers.update`

#### DLP Job Triggers Reader (`roles/dlp.jobTriggersReader`)

- Read job triggers.
- Permissions (2): `dlp.jobTriggers.get`, `dlp.jobTriggers.list`

#### DLP Jobs Editor (`roles/dlp.jobsEditor`)

- Creates and edits Sensitive Data Protection jobs. Jobs read data using the Cloud Data Loss Prevention Service Agent. Principals with this role can read Cloud Storage, BigQuery, and Datastore resources accessible to the service agent without direct permissions.
- Permissions (7): `dlp.jobs.cancel`, `dlp.jobs.create`, `dlp.jobs.delete`, `dlp.jobs.get`, `dlp.jobs.hybridInspect`, `dlp.jobs.list`, `dlp.kms.encrypt`

#### DLP Jobs Reader (`roles/dlp.jobsReader`)

- Read jobs
- Permissions (2): `dlp.jobs.get`, `dlp.jobs.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dlp.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Notes

- Roles and permissions of the `dlp` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dlp (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
