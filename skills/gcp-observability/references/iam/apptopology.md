---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology
---

# App Topology IAM roles and permissions

## Signature / Usage

Predefined roles of `apptopology` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `apptopology.*` namespace). Roles can also include permissions of other services (for example `cloudnotifications.activities.list` in `roles/apptopology.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### App Topology Admin (`roles/apptopology.admin`)

- Full access to App Topology resources.
- Permissions (49): `apptopology.applicationTopologies.generate`, `apptopology.devOpsDomainTopologies.generate`, `apptopology.discoveredResourcesTopologies.generate`, `apptopology.domains.get`, `apptopology.domains.list`, `apptopology.locations.get`, `apptopology.locations.list`, `apptopology.operations.get`, `apptopology.operations.list`, `apptopology.schemas.get`, `apptopology.securityDomainTopologies.generate`, `apptopology.sreDomainTopologies.generate`, `apptopology.topologyViews.get`, `apptopology.topologyViews.list`, `cloudnotifications.activities.list`, `monitoring.alertPolicies.get`, `monitoring.alertPolicies.list`, `monitoring.alertPolicies.listEffectiveTags`, `monitoring.alertPolicies.listTagBindings`, `monitoring.alerts.get`, `monitoring.alerts.list`, `monitoring.dashboards.get`, `monitoring.dashboards.list`, `monitoring.dashboards.listEffectiveTags`, `monitoring.dashboards.listTagBindings`, `monitoring.groups.get`, `monitoring.groups.list`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.notificationChannelDescriptors.get`, `monitoring.notificationChannelDescriptors.list`, `monitoring.notificationChannels.get`, `monitoring.notificationChannels.list`, `monitoring.services.get`, `monitoring.services.list`, `monitoring.slos.get`, `monitoring.slos.list`, `monitoring.snoozes.get`, `monitoring.snoozes.list`, `monitoring.timeSeries.list`, `monitoring.uptimeCheckConfigs.get`, `monitoring.uptimeCheckConfigs.list`, `opsconfigmonitoring.resourceMetadata.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `stackdriver.projects.get`, `stackdriver.resourceMetadata.list`

#### App Topology Viewer (`roles/apptopology.viewer`)

- Readonly access to App Topology resources.
- Permissions (49): `apptopology.applicationTopologies.generate`, `apptopology.devOpsDomainTopologies.generate`, `apptopology.discoveredResourcesTopologies.generate`, `apptopology.domains.get`, `apptopology.domains.list`, `apptopology.locations.get`, `apptopology.locations.list`, `apptopology.operations.get`, `apptopology.operations.list`, `apptopology.schemas.get`, `apptopology.securityDomainTopologies.generate`, `apptopology.sreDomainTopologies.generate`, `apptopology.topologyViews.get`, `apptopology.topologyViews.list`, `cloudnotifications.activities.list`, `monitoring.alertPolicies.get`, `monitoring.alertPolicies.list`, `monitoring.alertPolicies.listEffectiveTags`, `monitoring.alertPolicies.listTagBindings`, `monitoring.alerts.get`, `monitoring.alerts.list`, `monitoring.dashboards.get`, `monitoring.dashboards.list`, `monitoring.dashboards.listEffectiveTags`, `monitoring.dashboards.listTagBindings`, `monitoring.groups.get`, `monitoring.groups.list`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.notificationChannelDescriptors.get`, `monitoring.notificationChannelDescriptors.list`, `monitoring.notificationChannels.get`, `monitoring.notificationChannels.list`, `monitoring.services.get`, `monitoring.services.list`, `monitoring.slos.get`, `monitoring.slos.list`, `monitoring.snoozes.get`, `monitoring.snoozes.list`, `monitoring.timeSeries.list`, `monitoring.uptimeCheckConfigs.get`, `monitoring.uptimeCheckConfigs.list`, `opsconfigmonitoring.resourceMetadata.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `stackdriver.projects.get`, `stackdriver.resourceMetadata.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/apptopology.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `apptopology.applicationTopologies.generate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.devOpsDomainTopologies.generate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.discoveredResourcesTopologies.generate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.domains.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.domains.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.schemas.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.securityDomainTopologies.generate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.sreDomainTopologies.generate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.topologyViews.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| `apptopology.topologyViews.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apptopology.admin`, `roles/apptopology.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudhub.operator`, `roles/iam.devOps`, `roles/iam.securityAuditor`, `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `apptopology` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
