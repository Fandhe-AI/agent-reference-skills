---
source: https://docs.cloud.google.com/migration-center/docs/discovery-client-offline-export
---

# Discovery Client Offline Export and Import, and Migration Center Roles

Export asset data from a disconnected environment with the discovery client or the `mcdc` CLI and import it into Migration Center, when direct network connectivity between the discovery client and Migration Center is not possible. This page also holds the Migration Center IAM roles and permissions (merged from the roles-and-permissions page).

## Signature / Usage

### Export with the `mcdc` CLI

Both the `mcdc` CLI and the discovery client use the same export format. The command creates a zip file in the working directory.

```bash
./mcdc export mc-frames-zip
```

### Export with the discovery client (installed mode)

In the discovery client go to **Exports**, click **New exports**, enter a name, select **Export full MCDC data**, click **Export data**, track progress in the **Completion** column, then click **Go to export** and copy the directory path of the generated file. To cancel an in-progress export, delete the report in the **Exports** tab.

### Content of the output file

The zip contains at least `metadata.json` (API version and export timestamp) and `data.<n>.json` (asset data; several files for large exports). Each JSON file contains an array of `AssetFrame` objects (https://docs.cloud.google.com/migration-center/docs/reference/rest/v1alpha1/projects.locations.sources.errorFrames#AssetFrame).

```text
[
  {
     object(AssetFrame)
  }
]
```

### Import into Migration Center

Copy the zip to a machine with access to Migration Center, go to **Data import**, click **Add data > Import files**, enter a job name, select the **MCDC (ZIP)** file format, select the zip, click **Upload files**, then **Import data** and **Confirm** when validation completes. The status updates to **Completed**; view imported assets on the **Assets** page.

### Create the Migration Center Additional Role

Create the custom role in **IAM & Admin > Roles** with title "Migration Center Additional Role" and description "Additional roles needed for Migration Center scenarios", then add the four permissions listed below.

## Options / Props

### Export limitations

| Limit | Value |
|---|---|
| Concurrent exports | Only a single export at a time |
| Existing exports | Limited to 3 |
| Crash | Running reports don't resume or restart; they are marked as failed and must be deleted manually |

### Roles

| Role | Description |
|---|---|
| Migration Center Admin ^Beta^ (`roles/migrationcenter.admin`) | Full access to Migration Center all resources: `migrationcenter.*` (assets, assetsExportJobs, discoveryClients, errorFrames, groups, importDataFiles, importJobs, locations, operations, preferenceSets, relations, reportConfigs, reports, settings, sources: create / delete / get / list / update and the resource-specific ones such as `migrationcenter.assets.reportFrames`, `migrationcenter.assetsExportJobs.run`, `migrationcenter.discoveryClients.sendHeartbeat`, `migrationcenter.operations.cancel`), `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.*`, `serviceusage.quotas.get` |
| Migration Center Viewer ^Beta^ (`roles/migrationcenter.viewer`) | Read-only access to Migration Center all resources: the `get` and `list` permissions of the same resources (no create / update / delete), including `migrationcenter.settings.get`, `migrationcenter.errorFrames.*`, `migrationcenter.relations.*`, `migrationcenter.locations.*`, plus `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.annotations.get`, `rma.collectors.get`, `rma.collectors.list`, `rma.locations.*`, `rma.operations.get`, `rma.operations.list`, `serviceusage.quotas.get` |
| Migration Center Discovery Client ^Beta^ (`roles/migrationcenter.discoveryClient`) | `migrationcenter.assets.reportFrames`, `migrationcenter.discoveryClients.get`, `migrationcenter.discoveryClients.sendHeartbeat` |
| Migration Center Discovery Client Registrator ^Beta^ (`roles/migrationcenter.discoveryClientRegistrator`) | `migrationcenter.discoveryClients.create`, `migrationcenter.discoveryClients.delete`, `migrationcenter.discoveryClients.update`, `migrationcenter.operations.get`, `migrationcenter.sources.create`, `migrationcenter.sources.delete`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| Migration Center Service Agent (`roles/migrationcenter.serviceAgent`) | `storage.objects.get`, `vmmigration.migratingVms.create`; only for service agents |
| Rapid Migration Assessment Admin (`roles/rma.admin`) | `rma.*` (`rma.annotations.create`, `rma.annotations.get`, `rma.collectors.create`, `rma.collectors.delete`, `rma.collectors.get`, `rma.collectors.list`, `rma.collectors.update`, `rma.locations.get`, `rma.locations.list`, `rma.operations.cancel`, `rma.operations.delete`, `rma.operations.get`, `rma.operations.list`), `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| Rapid Migration Assessment Viewer (`roles/rma.viewer`) | Read-only access to Rapid Migration Assessment resources: `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.annotations.get`, `rma.collectors.get`, `rma.collectors.list`, `rma.locations.*`, `rma.operations.get`, `rma.operations.list` |
| Rapid Migration Assessment Runner (`roles/rma.runner`) | Update and read access: the Viewer permissions plus `rma.collectors.update` |
| RMA Service Agent (`roles/rapidmigrationassessment.serviceAgent`) | Gives the RMA service account access to Migration Center resources: `autoscaling.sites.writeMetrics`, `cloudasset.assets.exportResource`, `cloudasset.feeds.create`, `logging.logEntries.create`, `migrationcenter.assets.list`, `migrationcenter.assets.reportFrames`, `migrationcenter.importJobs.get`, `migrationcenter.importJobs.list`, `migrationcenter.sources.*`, `monitoring.metricDescriptors.create`, `monitoring.metricDescriptors.list`, `monitoring.timeSeries.create`, `resourcemanager.projects.get`; only for service agents |

### Roles to grant per action

| Action | Roles on the project |
|---|---|
| Activate Migration Center (one-time: activates APIs and selects a region) | Migration Center Admin (`migrationcenter.admin`), Migration Center Additional Role |
| Manage resources (generate a cost estimate, create a discovery client, remove assets) | Migration Center Admin (`migrationcenter.admin`), Migration Center Additional Role, Viewer (`viewer`), Service Account Key Admin (`iam.serviceAccountKeyAdmin`) |
| View resources | Migration Center Viewer (`migrationcenter.viewer`), Viewer (`viewer`), Rapid Migration Assessment Viewer (`rma.viewer`; Rapid Migration Assessment API shut down on June 30, 2025) |

The `rma.*` roles and permissions in these tables belong to the Rapid Migration Assessment API, which was shut down on June 30, 2025 (see Notes); the source still lists them, and whether they are still needed or can still be granted is not confirmed here.

### Migration Center Additional Role (custom role) permissions

| Permission |
|---|
| `iam.serviceAccountKeys.list` |
| `iam.serviceAccounts.list` |
| `resourcemanager.projects.update` |
| `serviceusage.services.enable` |

### Required permissions

| Action | Permissions |
|---|---|
| Activate | `migrationcenter.*`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.*`, `resourcemanager.projects.update`, `serviceusage.services.list`, `serviceusage.services.enable`, `iam.serviceAccountKeys.list`, `iam.serviceAccounts.list`, `resourcemanager.projects.update` |
| Manage | `migrationcenter.*`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.*`, `serviceusage.services.list`, `iam.serviceAccounts.list`, `iam.serviceAccountKeys.list` |
| View | `migrationcenter.assets.get`, `migrationcenter.assets.list`, `migrationcenter.groups.get`, `migrationcenter.groups.list`, `migrationcenter.importJobs.get`, `migrationcenter.importJobs.list`, `migrationcenter.locations.*`, `migrationcenter.operations.get`, `migrationcenter.operations.list`, `migrationcenter.sources.get`, `migrationcenter.sources.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.services.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `rma.annotations.get`, `rma.collectors.get`, `rma.collectors.list`, `rma.locations.*`, `rma.operations.get`, `rma.operations.list` |

## Notes

- The report can take several hours depending on the number of exported assets.
- If you create the Google Cloud project, you already have all the permissions required to activate Migration Center and manage resources. As a best practice, assign the roles with the least privileges required.
- Permissive: the source recommends `migrationcenter.admin` (full access to all Migration Center resources, `migrationcenter.*` and `rma.*`), the basic `viewer` role (read access across the project) and `iam.serviceAccountKeyAdmin` (create and manage service account keys) for managing resources; grant them only to administrators.
- Service agent roles should only be granted to service agents; the source warns: "Do not grant service agent roles to any principals except service agents."
- The source lists some permissions twice (`resourcemanager.projects.update` in the activate list, `resourcemanager.projects.get` and `resourcemanager.projects.list` in the view list); kept as written. The role table in the source puts `serviceusage.quotas.get` on Admin and Viewer.
- Deprecated: "The Migration Center discovery client v5 and the Rapid Migration Assessment API were shut down on June 30, 2025, and are no longer available." (https://docs.cloud.google.com/migration-center/docs/release-notes.md.txt, retrieved 2026-11-30). The source still lists `rma.*` roles; verify before relying on them.
- The `AssetFrame` link points at the `v1alpha1` REST reference (`projects.locations.sources.errorFrames`); the machine-generated `migrationcenter` REST and IAM pages are separate in this skill.
- Roles for Google Cloud IAM in general are in `gcp-foundation`.
- Source: https://docs.cloud.google.com/migration-center/docs/discovery-client-offline-export (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/roles-and-permissions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [run-offline-assessment.md](./run-offline-assessment.md)
- [network-dependencies-report.md](./network-dependencies-report.md)
