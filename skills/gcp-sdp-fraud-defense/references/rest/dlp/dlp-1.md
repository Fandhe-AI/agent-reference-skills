---
source: https://dlp.googleapis.com/$discovery/rest?version=v2
---

# Sensitive Data Protection (DLP) REST API (dlp) (part 1/2)

## Signature / Usage

Base URL: `https://dlp.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dlp.infoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/infoTypes`
- Returns a list of the sensitive information types that the DLP API supports. See https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInfoTypesResponse`

### `dlp.locations.infoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/infoTypes`
- Returns a list of the sensitive information types that the DLP API supports. See https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInfoTypesResponse`

### `dlp.organizations.deidentifyTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Creates a DeidentifyTemplate for reusing frequently used configuration for de-identifying content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.organizations.deidentifyTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.deidentifyTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.organizations.deidentifyTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Lists DeidentifyTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`

### `dlp.organizations.deidentifyTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.organizations.inspectTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Creates an InspectTemplate for reusing frequently used configuration for inspecting content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.organizations.inspectTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.inspectTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.organizations.inspectTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Lists InspectTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInspectTemplatesResponse`

### `dlp.organizations.inspectTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.organizations.locations.columnDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a column data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ColumnDataProfile`

### `dlp.organizations.locations.columnDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/columnDataProfiles`
- Lists column data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListColumnDataProfilesResponse`

### `dlp.organizations.locations.connections.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/connections`
- Create a Connection to an external data source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateConnectionRequest`; Response: `GooglePrivacyDlpV2Connection`

### `dlp.organizations.locations.connections.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.connections.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Get a Connection by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2Connection`

### `dlp.organizations.locations.connections.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/connections`
- Lists Connections in a parent. Use SearchConnections to see all connections within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListConnectionsResponse`

### `dlp.organizations.locations.connections.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Update a Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateConnectionRequest`; Response: `GooglePrivacyDlpV2Connection`

### `dlp.organizations.locations.connections.search`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/connections:search`
- Searches for Connections in a parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2SearchConnectionsResponse`

### `dlp.organizations.locations.deidentifyTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Creates a DeidentifyTemplate for reusing frequently used configuration for de-identifying content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.organizations.locations.deidentifyTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.deidentifyTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.organizations.locations.deidentifyTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Lists DeidentifyTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`

### `dlp.organizations.locations.deidentifyTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.organizations.locations.discoveryConfigs.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/discoveryConfigs`
- Creates a config for discovery to scan and profile storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDiscoveryConfigRequest`; Response: `GooglePrivacyDlpV2DiscoveryConfig`

### `dlp.organizations.locations.discoveryConfigs.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.discoveryConfigs.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DiscoveryConfig`

### `dlp.organizations.locations.discoveryConfigs.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/discoveryConfigs`
- Lists discovery configurations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDiscoveryConfigsResponse`

### `dlp.organizations.locations.discoveryConfigs.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateDiscoveryConfigRequest`; Response: `GooglePrivacyDlpV2DiscoveryConfig`

### `dlp.organizations.locations.dlpJobs.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/dlpJobs`
- Lists DlpJobs that match the specified filter in the request. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDlpJobsResponse`

### `dlp.organizations.locations.fileStoreDataProfiles.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a FileStoreDataProfile. Will not prevent the profile from being regenerated if the resource is still included in a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.fileStoreDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a file store data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2FileStoreDataProfile`

### `dlp.organizations.locations.fileStoreDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/fileStoreDataProfiles`
- Lists file store data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListFileStoreDataProfilesResponse`

### `dlp.organizations.locations.infoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/infoTypes`
- Returns a list of the sensitive information types that the DLP API supports. See https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInfoTypesResponse`

### `dlp.organizations.locations.inspectTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Creates an InspectTemplate for reusing frequently used configuration for inspecting content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.organizations.locations.inspectTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.inspectTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.organizations.locations.inspectTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Lists InspectTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInspectTemplatesResponse`

### `dlp.organizations.locations.inspectTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.organizations.locations.jobTriggers.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/jobTriggers`
- Creates a job trigger to run DLP actions such as scanning storage for sensitive information on a set schedule. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateJobTriggerRequest`; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.organizations.locations.jobTriggers.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.jobTriggers.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.organizations.locations.jobTriggers.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/jobTriggers`
- Lists job triggers. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListJobTriggersResponse`

### `dlp.organizations.locations.jobTriggers.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateJobTriggerRequest`; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.organizations.locations.projectDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a project data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ProjectDataProfile`

### `dlp.organizations.locations.projectDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/projectDataProfiles`
- Lists project data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListProjectDataProfilesResponse`

### `dlp.organizations.locations.storedInfoTypes.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Creates a pre-built stored infoType to be used for inspection. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.organizations.locations.storedInfoTypes.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.storedInfoTypes.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.organizations.locations.storedInfoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Lists stored infoTypes. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListStoredInfoTypesResponse`

### `dlp.organizations.locations.storedInfoTypes.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the stored infoType by creating a new version. The existing version will continue to be used until the new version is ready. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.organizations.locations.tableDataProfiles.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a TableDataProfile. Will not prevent the profile from being regenerated if the table is still included in a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.locations.tableDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a table data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2TableDataProfile`

### `dlp.organizations.locations.tableDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/tableDataProfiles`
- Lists table data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListTableDataProfilesResponse`

### `dlp.organizations.storedInfoTypes.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Creates a pre-built stored infoType to be used for inspection. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.organizations.storedInfoTypes.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.organizations.storedInfoTypes.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a stored infoType. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.organizations.storedInfoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/storedInfoTypes`
- Lists stored infoTypes. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListStoredInfoTypesResponse`

### `dlp.organizations.storedInfoTypes.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the stored infoType by creating a new version. The existing version will continue to be used until the new version is ready. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateStoredInfoTypeRequest`; Response: `GooglePrivacyDlpV2StoredInfoType`

### `dlp.projects.content.deidentify`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/content:deidentify`
- De-identifies potentially sensitive info from a ContentItem. This method has limits on input size and output size. See https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data to learn more. When no InfoTypes or CustomInfoTypes are specified in this request, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2DeidentifyContentRequest`; Response: `GooglePrivacyDlpV2DeidentifyContentResponse`

### `dlp.projects.content.inspect`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/content:inspect`
- Finds potentially sensitive info in content. This method has limits on input size, processing time, and output size. When no InfoTypes or CustomInfoTypes are specified in this request, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated. For how to guides, see https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-images and https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text,
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2InspectContentRequest`; Response: `GooglePrivacyDlpV2InspectContentResponse`

### `dlp.projects.content.reidentify`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/content:reidentify`
- Re-identifies content that has been de-identified. See https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization#re-identification_in_free_text_code_example to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2ReidentifyContentRequest`; Response: `GooglePrivacyDlpV2ReidentifyContentResponse`

### `dlp.projects.deidentifyTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Creates a DeidentifyTemplate for reusing frequently used configuration for de-identifying content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.projects.deidentifyTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.deidentifyTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.projects.deidentifyTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Lists DeidentifyTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`

### `dlp.projects.deidentifyTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.projects.dlpJobs.cancel`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running DlpJob. The server makes a best effort to cancel the DlpJob, but success is not guaranteed. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CancelDlpJobRequest`; Response: `GoogleProtobufEmpty`

### `dlp.projects.dlpJobs.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/dlpJobs`
- Creates a new job to inspect storage or calculate risk metrics. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more. When no InfoTypes or CustomInfoTypes are specified in inspect jobs, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDlpJobRequest`; Response: `GooglePrivacyDlpV2DlpJob`

### `dlp.projects.dlpJobs.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a long-running DlpJob. This method indicates that the client is no longer interested in the DlpJob result. The job will be canceled if possible. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.dlpJobs.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running DlpJob. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DlpJob`

### `dlp.projects.dlpJobs.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/dlpJobs`
- Lists DlpJobs that match the specified filter in the request. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDlpJobsResponse`

### `dlp.projects.image.redact`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/image:redact`
- Redacts potentially sensitive info from an image. This method has limits on input size, processing time, and output size. See https://docs.cloud.google.com/sensitive-data-protection/docs/redacting-sensitive-data-images to learn more. When no InfoTypes or CustomInfoTypes are specified in this request, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated. Only the first frame of each multiframe image is redacted. Metadata and other frames are omitted in the response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2RedactImageRequest`; Response: `GooglePrivacyDlpV2RedactImageResponse`

### `dlp.projects.inspectTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Creates an InspectTemplate for reusing frequently used configuration for inspecting content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.projects.inspectTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.inspectTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.projects.inspectTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Lists InspectTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInspectTemplatesResponse`

### `dlp.projects.inspectTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.projects.jobTriggers.activate`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:activate`
- Activate a job trigger. Causes the immediate execute of a trigger instead of waiting on the trigger event to occur.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2ActivateJobTriggerRequest`; Response: `GooglePrivacyDlpV2DlpJob`

### `dlp.projects.jobTriggers.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/jobTriggers`
- Creates a job trigger to run DLP actions such as scanning storage for sensitive information on a set schedule. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateJobTriggerRequest`; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.projects.jobTriggers.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.jobTriggers.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.projects.jobTriggers.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/jobTriggers`
- Lists job triggers. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListJobTriggersResponse`

### `dlp.projects.jobTriggers.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates a job trigger. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateJobTriggerRequest`; Response: `GooglePrivacyDlpV2JobTrigger`

### `dlp.projects.locations.columnDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a column data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ColumnDataProfile`

### `dlp.projects.locations.columnDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/columnDataProfiles`
- Lists column data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListColumnDataProfilesResponse`

### `dlp.projects.locations.connections.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/connections`
- Create a Connection to an external data source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateConnectionRequest`; Response: `GooglePrivacyDlpV2Connection`

### `dlp.projects.locations.connections.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.connections.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Get a Connection by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2Connection`

### `dlp.projects.locations.connections.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/connections`
- Lists Connections in a parent. Use SearchConnections to see all connections within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListConnectionsResponse`

### `dlp.projects.locations.connections.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Update a Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateConnectionRequest`; Response: `GooglePrivacyDlpV2Connection`

### `dlp.projects.locations.connections.search`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/connections:search`
- Searches for Connections in a parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2SearchConnectionsResponse`

### `dlp.projects.locations.content.deidentify`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/content:deidentify`
- De-identifies potentially sensitive info from a ContentItem. This method has limits on input size and output size. See https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data to learn more. When no InfoTypes or CustomInfoTypes are specified in this request, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2DeidentifyContentRequest`; Response: `GooglePrivacyDlpV2DeidentifyContentResponse`

### `dlp.projects.locations.content.inspect`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/content:inspect`
- Finds potentially sensitive info in content. This method has limits on input size, processing time, and output size. When no InfoTypes or CustomInfoTypes are specified in this request, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated. For how to guides, see https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-images and https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text,
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2InspectContentRequest`; Response: `GooglePrivacyDlpV2InspectContentResponse`

### `dlp.projects.locations.content.reidentify`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/content:reidentify`
- Re-identifies content that has been de-identified. See https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization#re-identification_in_free_text_code_example to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2ReidentifyContentRequest`; Response: `GooglePrivacyDlpV2ReidentifyContentResponse`

### `dlp.projects.locations.contentPolicies.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/contentPolicies`
- Create a ContentPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateContentPolicyRequest`; Response: `GooglePrivacyDlpV2ContentPolicy`

### `dlp.projects.locations.contentPolicies.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a ContentPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.contentPolicies.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Get a ContentPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ContentPolicy`

### `dlp.projects.locations.contentPolicies.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/contentPolicies`
- Lists ContentPolicies in a parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListContentPoliciesResponse`

### `dlp.projects.locations.contentPolicies.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Update a ContentPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateContentPolicyRequest`; Response: `GooglePrivacyDlpV2ContentPolicy`

### `dlp.projects.locations.deidentifyTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Creates a DeidentifyTemplate for reusing frequently used configuration for de-identifying content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.projects.locations.deidentifyTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.deidentifyTemplates.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.projects.locations.deidentifyTemplates.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/deidentifyTemplates`
- Lists DeidentifyTemplates. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`

### `dlp.projects.locations.deidentifyTemplates.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates the DeidentifyTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateDeidentifyTemplateRequest`; Response: `GooglePrivacyDlpV2DeidentifyTemplate`

### `dlp.projects.locations.discoveryConfigs.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/discoveryConfigs`
- Creates a config for discovery to scan and profile storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDiscoveryConfigRequest`; Response: `GooglePrivacyDlpV2DiscoveryConfig`

### `dlp.projects.locations.discoveryConfigs.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.discoveryConfigs.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DiscoveryConfig`

### `dlp.projects.locations.discoveryConfigs.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/discoveryConfigs`
- Lists discovery configurations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDiscoveryConfigsResponse`

### `dlp.projects.locations.discoveryConfigs.patch`

- Versions: v2
- `PATCH https://dlp.googleapis.com/v2/{+name}`
- Updates a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2UpdateDiscoveryConfigRequest`; Response: `GooglePrivacyDlpV2DiscoveryConfig`

### `dlp.projects.locations.dlpJobs.cancel`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running DlpJob. The server makes a best effort to cancel the DlpJob, but success is not guaranteed. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CancelDlpJobRequest`; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.dlpJobs.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/dlpJobs`
- Creates a new job to inspect storage or calculate risk metrics. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more. When no InfoTypes or CustomInfoTypes are specified in inspect jobs, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateDlpJobRequest`; Response: `GooglePrivacyDlpV2DlpJob`

### `dlp.projects.locations.dlpJobs.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes a long-running DlpJob. This method indicates that the client is no longer interested in the DlpJob result. The job will be canceled if possible. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.dlpJobs.finish`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:finish`
- Finish a running hybrid DlpJob. Triggers the finalization steps and running of any enabled actions that have not yet run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2FinishDlpJobRequest`; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.dlpJobs.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running DlpJob. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2DlpJob`

### `dlp.projects.locations.dlpJobs.hybridInspect`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+name}:hybridInspect`
- Inspect hybrid content and store findings to a job. To review the findings, inspect the job. Inspection will occur asynchronously.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2HybridInspectDlpJobRequest`; Response: `GooglePrivacyDlpV2HybridInspectResponse`

### `dlp.projects.locations.dlpJobs.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/dlpJobs`
- Lists DlpJobs that match the specified filter in the request. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage and https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListDlpJobsResponse`

### `dlp.projects.locations.fileStoreDataProfiles.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Delete a FileStoreDataProfile. Will not prevent the profile from being regenerated if the resource is still included in a discovery configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `dlp.projects.locations.fileStoreDataProfiles.get`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+name}`
- Gets a file store data profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2FileStoreDataProfile`

### `dlp.projects.locations.fileStoreDataProfiles.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/fileStoreDataProfiles`
- Lists file store data profiles for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListFileStoreDataProfilesResponse`

### `dlp.projects.locations.image.redact`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/image:redact`
- Redacts potentially sensitive info from an image. This method has limits on input size, processing time, and output size. See https://docs.cloud.google.com/sensitive-data-protection/docs/redacting-sensitive-data-images to learn more. When no InfoTypes or CustomInfoTypes are specified in this request, the system will automatically choose what detectors to run. By default this may be all types, but may change over time as detectors are updated. Only the first frame of each multiframe image is redacted. Metadata and other frames are omitted in the response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2RedactImageRequest`; Response: `GooglePrivacyDlpV2RedactImageResponse`

### `dlp.projects.locations.infoTypes.list`

- Versions: v2
- `GET https://dlp.googleapis.com/v2/{+parent}/infoTypes`
- Returns a list of the sensitive information types that the DLP API supports. See https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GooglePrivacyDlpV2ListInfoTypesResponse`

### `dlp.projects.locations.inspectTemplates.create`

- Versions: v2
- `POST https://dlp.googleapis.com/v2/{+parent}/inspectTemplates`
- Creates an InspectTemplate for reusing frequently used configuration for inspecting content, images, and storage. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GooglePrivacyDlpV2CreateInspectTemplateRequest`; Response: `GooglePrivacyDlpV2InspectTemplate`

### `dlp.projects.locations.inspectTemplates.delete`

- Versions: v2
- `DELETE https://dlp.googleapis.com/v2/{+name}`
- Deletes an InspectTemplate. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates to learn more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### Example request

Generated from the Discovery entry of `dlp.infoTypes.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/infoTypes HTTP/1.1
Host: dlp.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dlp.infoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | filter to only return infoTypes supported by certain parts of the API. Defaults to supported_by=INSPECT. |
| `languageCode` | query | string | no | BCP-47 language code for localized infoType friendly names. If omitted, or if localized strings are not available, en-US strings will be returned. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `parent` | query | string | no | The parent resource name. The format of this value is as follows: `locations/{location_id}` |

### `dlp.locations.infoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name. The format of this value is as follows: `locations/{location_id}` Format for this method (from its `flatPath`): `locations/{locationsId}`. |
| `filter` | query | string | no | filter to only return infoTypes supported by certain parts of the API. Defaults to supported_by=INSPECT. |
| `languageCode` | query | string | no | BCP-47 language code for localized infoType friendly names. If omitted, or if localized strings are not available, en-US strings will be returned. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |

### `dlp.organizations.deidentifyTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}` (from its `flatPath`); for `organizations/{organizationsId}/locations/{locationsId}`, use `dlp.organizations.locations.deidentifyTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.organizations.deidentifyTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the organization and deidentify template to be deleted, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. |

### `dlp.organizations.deidentifyTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the organization and deidentify template to be read, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. |

### `dlp.organizations.deidentifyTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}` (from its `flatPath`); for `organizations/{organizationsId}/locations/{locationsId}`, use `dlp.organizations.locations.deidentifyTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListDeidentifyTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.deidentifyTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of organization and deidentify template to be updated, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. |

### `dlp.organizations.inspectTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}` (from its `flatPath`); for `organizations/{organizationsId}/locations/{locationsId}`, use `dlp.organizations.locations.inspectTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.organizations.inspectTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the organization and inspectTemplate to be deleted, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/inspectTemplates/{inspectTemplatesId}`. |

### `dlp.organizations.inspectTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the organization and inspectTemplate to be read, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/inspectTemplates/{inspectTemplatesId}`. |

### `dlp.organizations.inspectTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}` (from its `flatPath`); for `organizations/{organizationsId}/locations/{locationsId}`, use `dlp.organizations.locations.inspectTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListInspectTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListInspectTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.inspectTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of organization and inspectTemplate to be updated, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/inspectTemplates/{inspectTemplatesId}`. |

### `dlp.organizations.locations.columnDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name, for example `organizations/12345/locations/us/columnDataProfiles/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/columnDataProfiles/{columnDataProfilesId}`. |

### `dlp.organizations.locations.columnDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/project-id/locations/asia` (route of `dlp.projects.locations.columnDataProfiles.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `table_data_profile_name`: The name of the related table data profile - `project_id`: The Google Cloud project ID (REQUIRED) - `dataset_id`: The BigQuery dataset ID (REQUIRED) - `table_id`: The BigQuery table ID (REQUIRED) - `field_id`: The ID of the BigQuery field - `info_type`: The infotype detected in the resource - `sensitivity_level`: HIGH\|MEDIUM\|LOW - `data_risk_level`: How much risk is associated with this data - `status_code`: An RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` for project_id, dataset_id, and table_id. Other filters also support `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* project_id = 12345 AND status_code = 1 \* project_id = 12345 AND sensitivity_level = HIGH \* project_id = 12345 AND info_type = STREET_ADDRESS \* profile_last_generated < "2025-01-01T00:00:00.000Z" The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id asc` \* `table_id` \* `sensitivity_level desc` Supported fields are: - `project_id`: The Google Cloud project ID. - `dataset_id`: The ID of a BigQuery dataset. - `table_id`: The ID of a BigQuery table. - `sensitivity_level`: How sensitive the data in a column is, at most. - `data_risk_level`: How much risk is associated with this data. - `profile_last_generated`: When the profile was last updated in epoch seconds. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListColumnDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.connections.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. The format of this value varies depending on the scope of the request (project or organization): + Projects scope: `projects/{project_id}/locations/{location_id}` + Organizations scope: `organizations/{org_id}/locations/{location_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project_id}/locations/{location_id}` (route of `dlp.projects.locations.connections.create`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.connections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Connection to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/connections/{connectionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.organizations.locations.connections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/connections/{connectionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.organizations.locations.connections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example, `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/project-id/locations/asia` (route of `dlp.projects.locations.connections.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Supported field/value: `state` - MISSING\|AVAILABLE\|ERROR The syntax is based on https://google.aip.dev/160. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results per page, max 1000. |
| `pageToken` | query | string | no | Optional. Page token from a previous page to return the next set of results. If set, all other request fields must match the original request. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListConnectionsResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.connections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/connections/{connectionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.organizations.locations.connections.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project with a wildcard location, for example, `organizations/433245324/locations/-` or `projects/project-id/locations/-`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/project-id/locations/-` (route of `dlp.projects.locations.connections.search`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Supported field/value: - `state` - MISSING\|AVAILABLE\|ERROR The syntax is based on https://google.aip.dev/160. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results per page, max 1000. |
| `pageToken` | query | string | no | Optional. Page token from a previous page to return the next set of results. If set, all other request fields must match the original request. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2SearchConnectionsResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.deidentifyTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}/locations/{locationsId}` (from its `flatPath`); for `organizations/{organizationsId}`, use `dlp.organizations.deidentifyTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.organizations.locations.deidentifyTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of the organization and deidentify template to be deleted, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.delete`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.deidentifyTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of the organization and deidentify template to be read, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.get`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.deidentifyTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}/locations/{locationsId}` (from its `flatPath`); for `organizations/{organizationsId}`, use `dlp.organizations.deidentifyTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListDeidentifyTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.deidentifyTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of organization and deidentify template to be updated, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.patch`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.discoveryConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. The format of this value varies depending on the scope of the request (project or organization): + Projects scope: `projects/{project_id}/locations/{location_id}` + Organizations scope: `organizations/{org_id}/locations/{location_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3 Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project_id}/locations/{location_id}` (route of `dlp.projects.locations.discoveryConfigs.create`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.discoveryConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the config, for example `projects/dlp-test-project/discoveryConfigs/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/discoveryConfigs/{discoveryConfigsId}`. |

### `dlp.organizations.locations.discoveryConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the configuration, for example `projects/dlp-test-project/discoveryConfigs/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/discoveryConfigs/{discoveryConfigsId}`. |

### `dlp.organizations.locations.discoveryConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "Parent resource name. The format of this value is as follows: `projects/{project_id}/locations/{location_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3"; in it, `projects/{project_id}/locations/{location_id}` (route of `dlp.projects.locations.discoveryConfigs.list`) names another route, not this method (see Notes). |
| `orderBy` | query | string | no | Comma-separated list of config fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `last_run_time`: corresponds to the last time the DiscoveryConfig ran. - `name`: corresponds to the DiscoveryConfig's name. - `status`: corresponds to DiscoveryConfig's status. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by a server. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to ListDiscoveryConfigs. `order_by` field must not change for subsequent calls. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDiscoveryConfigsResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.discoveryConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the configuration, for example `projects/dlp-test-project/discoveryConfigs/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/discoveryConfigs/{discoveryConfigsId}`. |

### `dlp.organizations.locations.dlpJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "Parent resource name. The format of this value varies depending on whether you have specified a processing location (https://docs.cloud.google.com/sensitive-data-protection/docs/specifying-location): + Projects scope, location specified: `projects/{project_id}/locations/{location_id}` + Projects scope, no location specified (defaults to global): `projects/{project_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3"; in it, `projects/{project_id}/locations/{location_id}` (route of `dlp.projects.locations.dlpJobs.list`), `projects/{project_id}` (route of `dlp.projects.dlpJobs.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields/values for inspect jobs: - `state` - PENDING\|RUNNING\|CANCELED\|FINISHED\|FAILED - `inspected_storage` - DATASTORE\|CLOUD_STORAGE\|BIGQUERY - `trigger_name` - The name of the trigger that created the job. - 'end_time` - Corresponds to the time the job finished. - 'start_time` - Corresponds to the time the job finished. \* Supported fields for risk analysis jobs: - `state` - RUNNING\|CANCELED\|FINISHED\|FAILED - 'end_time` - Corresponds to the time the job finished. - 'start_time` - Corresponds to the time the job finished. \* The operator must be `=` or `!=`. The syntax is based on https://google.aip.dev/160. Examples: \* inspected_storage = cloud_storage AND state = done \* inspected_storage = cloud_storage OR inspected_storage = bigquery \* inspected_storage = cloud_storage AND (state = done OR state = canceled) \* end_time > \\"2017-12-12T00:00:00+00:00\\" The length of this field should be no more than 500 characters. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, end_time asc, create_time desc` Supported fields are: - `create_time`: corresponds to the time the job was created. - `end_time`: corresponds to the time the job ended. - `name`: corresponds to the job's name. - `state`: corresponds to `state` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDlpJobsResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | no | The type of job. Defaults to `DlpJobType.INSPECT` Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `dlp.organizations.locations.fileStoreDataProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the file store data profile. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/fileStoreDataProfiles/{fileStoreDataProfilesId}`. |

### `dlp.organizations.locations.fileStoreDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name, for example `organizations/12345/locations/us/fileStoreDataProfiles/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/fileStoreDataProfiles/{fileStoreDataProfilesId}`. |

### `dlp.organizations.locations.fileStoreDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/project-id/locations/asia` (route of `dlp.projects.locations.fileStoreDataProfiles.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `project_id`: The Google Cloud project ID - `account_id`: The AWS account ID - `file_store_path`: The path like "gs://bucket" - `data_source_type`: The profile's data source type, like "google/storage/bucket" - `data_storage_location`: The location where the file store's data is stored, like "us-central1" - `sensitivity_level`: HIGH\|MODERATE\|LOW - `data_risk_level`: HIGH\|MODERATE\|LOW - `resource_visibility`: PUBLIC\|RESTRICTED - `status_code`: an RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` or `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* `project_id = 12345 AND status_code = 1` \* `project_id = 12345 AND sensitivity_level = HIGH` \* `project_id = 12345 AND resource_visibility = PUBLIC` \* `file_store_path = "gs://mybucket"` \* `profile_last_generated < "2025-01-01T00:00:00.000Z"` The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Optional. Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id asc` \* `name` \* `sensitivity_level desc` Supported fields are: - `project_id`: The Google Cloud project ID. - `sensitivity_level`: How sensitive the data in a table is, at most. - `data_risk_level`: How much risk is associated with this data. - `profile_last_generated`: When the profile was last updated in epoch seconds. - `last_modified`: The last time the resource was modified. - `resource_visibility`: Visibility restriction for this resource. - `name`: The name of the profile. - `create_time`: The time the file store was first created. |
| `pageSize` | query | integer (int32) | no | Optional. Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Optional. Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListFileStoreDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.infoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name. The format of this value is as follows: `locations/{location_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | filter to only return infoTypes supported by certain parts of the API. Defaults to supported_by=INSPECT. |
| `languageCode` | query | string | no | BCP-47 language code for localized infoType friendly names. If omitted, or if localized strings are not available, en-US strings will be returned. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |

### `dlp.organizations.locations.inspectTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}/locations/{locationsId}` (from its `flatPath`); for `organizations/{organizationsId}`, use `dlp.organizations.inspectTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.organizations.locations.inspectTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of the organization and inspectTemplate to be deleted, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.delete`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.inspectTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of the organization and inspectTemplate to be read, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.get`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.inspectTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}/locations/{locationsId}` (from its `flatPath`); for `organizations/{organizationsId}`, use `dlp.organizations.inspectTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListInspectTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListInspectTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.inspectTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of organization and inspectTemplate to be updated, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.patch`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.jobTriggers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "Parent resource name. The format of this value varies depending on whether you have specified a processing location (https://docs.cloud.google.com/sensitive-data-protection/docs/specifying-location): + Projects scope, location specified: `projects/{project_id}/locations/{location_id}` + Projects scope, no location specified (defaults to global): `projects/{project_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3"; in it, `projects/{project_id}/locations/{location_id}` (route of `dlp.projects.locations.jobTriggers.create`), `projects/{project_id}` (route of `dlp.projects.jobTriggers.create`) name other routes, not this method (see Notes). |

### `dlp.organizations.locations.jobTriggers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.delete`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.jobTriggers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.get`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.jobTriggers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "Parent resource name. The format of this value varies depending on whether you have specified a processing location (https://docs.cloud.google.com/sensitive-data-protection/docs/specifying-location): + Projects scope, location specified: `projects/{project_id}/locations/{location_id}` + Projects scope, no location specified (defaults to global): `projects/{project_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3"; in it, `projects/{project_id}/locations/{location_id}` (route of `dlp.projects.locations.jobTriggers.list`), `projects/{project_id}` (route of `dlp.projects.jobTriggers.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields/values for inspect triggers: - `status` - HEALTHY\|PAUSED\|CANCELLED - `inspected_storage` - DATASTORE\|CLOUD_STORAGE\|BIGQUERY - 'last_run_time` - RFC 3339 formatted timestamp, surrounded by quotation marks. Nanoseconds are ignored. - 'error_count' - Number of errors that have occurred while running. * The operator must be `=` or `!=\` for status and inspected_storage. The syntax is based on https://google.aip.dev/160. Examples: \* inspected_storage = cloud_storage AND status = HEALTHY \* inspected_storage = cloud_storage OR inspected_storage = bigquery \* inspected_storage = cloud_storage AND (state = PAUSED OR state = HEALTHY) \* last_run_time > \\"2017-12-12T00:00:00+00:00\\" The length of this field should be no more than 500 characters. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of triggeredJob fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the JobTrigger was created. - `update_time`: corresponds to the time the JobTrigger was last updated. - `last_run_time`: corresponds to the last time the JobTrigger ran. - `name`: corresponds to the JobTrigger's name. - `display_name`: corresponds to the JobTrigger's display name. - `status`: corresponds to JobTrigger's status. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by a server. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to ListJobTriggers. `order_by` field must not change for subsequent calls. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListJobTriggersResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | no | The type of jobs. Will use `DlpJobType.INSPECT` if not set. Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `dlp.organizations.locations.jobTriggers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/jobTriggers/{jobTriggersId}`. The Discovery description reads "Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`."; in it, `projects/dlp-test-project/jobTriggers/53234423` (route of `dlp.projects.jobTriggers.patch`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.projectDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name, for example `organizations/12345/locations/us/projectDataProfiles/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/projectDataProfiles/{projectDataProfilesId}`. |

### `dlp.organizations.locations.projectDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. organizations/{org_id}/locations/{loc_id} Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `project_id`: the Google Cloud project ID - `sensitivity_level`: HIGH\|MODERATE\|LOW - `data_risk_level`: HIGH\|MODERATE\|LOW - `status_code`: an RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` or `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* `project_id = 12345 AND status_code = 1` \* `project_id = 12345 AND sensitivity_level = HIGH` \* `profile_last_generated < "2025-01-01T00:00:00.000Z"` The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id` \* `sensitivity_level desc` Supported fields: - `project_id`: Google Cloud project ID - `sensitivity_level`: How sensitive the data in a project is, at most - `data_risk_level`: How much risk is associated with this data - `profile_last_generated`: Date and time (in epoch seconds) the profile was last generated |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListProjectDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.storedInfoTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}/locations/{locationsId}` (from its `flatPath`); for `organizations/{organizationsId}`, use `dlp.organizations.storedInfoTypes.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.organizations.locations.storedInfoTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of the organization and storedInfoType to be deleted, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.delete`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.storedInfoTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of the organization and storedInfoType to be read, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.get`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.storedInfoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}/locations/{locationsId}` (from its `flatPath`); for `organizations/{organizationsId}`, use `dlp.organizations.storedInfoTypes.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, display_name, create_time desc` Supported fields are: - `create_time`: corresponds to the time the most recent version of the resource was created. - `state`: corresponds to the state of the resource. - `name`: corresponds to resource name. - `display_name`: corresponds to info type's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListStoredInfoTypes`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListStoredInfoTypesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.locations.storedInfoTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/storedInfoTypes/{storedInfoTypesId}`. The Discovery description reads "Resource name of organization and storedInfoType to be updated, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342."; in it, `organizations/433245324/storedInfoTypes/432452342` (route of `dlp.organizations.storedInfoTypes.patch`) names another route, not this method (see Notes). |

### `dlp.organizations.locations.tableDataProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the table data profile. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/tableDataProfiles/{tableDataProfilesId}`. |

### `dlp.organizations.locations.tableDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name, for example `organizations/12345/locations/us/tableDataProfiles/53234423`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/tableDataProfiles/{tableDataProfilesId}`. |

### `dlp.organizations.locations.tableDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/project-id/locations/asia` (route of `dlp.projects.locations.tableDataProfiles.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `project_id`: The Google Cloud project ID - `dataset_id`: The BigQuery dataset ID - `table_id`: The ID of the BigQuery table - `sensitivity_level`: HIGH\|MODERATE\|LOW - `data_risk_level`: HIGH\|MODERATE\|LOW - `resource_visibility`: PUBLIC\|RESTRICTED - `status_code`: an RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` or `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* `project_id = 12345 AND status_code = 1` \* `project_id = 12345 AND sensitivity_level = HIGH` \* `project_id = 12345 AND resource_visibility = PUBLIC` \* `profile_last_generated < "2025-01-01T00:00:00.000Z"` The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id asc` \* `table_id` \* `sensitivity_level desc` Supported fields are: - `project_id`: The Google Cloud project ID. - `dataset_id`: The ID of a BigQuery dataset. - `table_id`: The ID of a BigQuery table. - `sensitivity_level`: How sensitive the data in a table is, at most. - `data_risk_level`: How much risk is associated with this data. - `profile_last_generated`: When the profile was last updated in epoch seconds. - `last_modified`: The last time the resource was modified. - `resource_visibility`: Visibility restriction for this resource. - `row_count`: Number of rows in this resource. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListTableDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.storedInfoTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}` (from its `flatPath`); for `organizations/{organizationsId}/locations/{locationsId}`, use `dlp.organizations.locations.storedInfoTypes.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.organizations.storedInfoTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the organization and storedInfoType to be deleted, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/storedInfoTypes/{storedInfoTypesId}`. |

### `dlp.organizations.storedInfoTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the organization and storedInfoType to be read, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/storedInfoTypes/{storedInfoTypesId}`. |

### `dlp.organizations.storedInfoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `organizations/{organizationsId}` (from its `flatPath`); for `organizations/{organizationsId}/locations/{locationsId}`, use `dlp.organizations.locations.storedInfoTypes.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, display_name, create_time desc` Supported fields are: - `create_time`: corresponds to the time the most recent version of the resource was created. - `state`: corresponds to the state of the resource. - `name`: corresponds to resource name. - `display_name`: corresponds to info type's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListStoredInfoTypes`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListStoredInfoTypesResponse`); pass its value as `pageToken`. |

### `dlp.organizations.storedInfoTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of organization and storedInfoType to be updated, for example `organizations/433245324/storedInfoTypes/432452342` or projects/project-id/storedInfoTypes/432452342. Format for this method (from its `flatPath`): `organizations/{organizationsId}/storedInfoTypes/{storedInfoTypesId}`. |

### `dlp.projects.content.deidentify` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.content.deidentify`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.content.inspect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.content.inspect`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.content.reidentify` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.content.reidentify`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.deidentifyTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.deidentifyTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.deidentifyTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of the organization and deidentify template to be deleted, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.delete`) names another route, not this method (see Notes). |

### `dlp.projects.deidentifyTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of the organization and deidentify template to be read, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.get`) names another route, not this method (see Notes). |

### `dlp.projects.deidentifyTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.deidentifyTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListDeidentifyTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.projects.deidentifyTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of organization and deidentify template to be updated, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.patch`) names another route, not this method (see Notes). |

### `dlp.projects.dlpJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.dlpJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.dlpJobs.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.dlpJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.dlpJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource. Format for this method (from its `flatPath`): `projects/{projectsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.dlpJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.dlpJobs.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields/values for inspect jobs: - `state` - PENDING\|RUNNING\|CANCELED\|FINISHED\|FAILED - `inspected_storage` - DATASTORE\|CLOUD_STORAGE\|BIGQUERY - `trigger_name` - The name of the trigger that created the job. - 'end_time` - Corresponds to the time the job finished. - 'start_time` - Corresponds to the time the job finished. \* Supported fields for risk analysis jobs: - `state` - RUNNING\|CANCELED\|FINISHED\|FAILED - 'end_time` - Corresponds to the time the job finished. - 'start_time` - Corresponds to the time the job finished. \* The operator must be `=` or `!=`. The syntax is based on https://google.aip.dev/160. Examples: \* inspected_storage = cloud_storage AND state = done \* inspected_storage = cloud_storage OR inspected_storage = bigquery \* inspected_storage = cloud_storage AND (state = done OR state = canceled) \* end_time > \\"2017-12-12T00:00:00+00:00\\" The length of this field should be no more than 500 characters. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, end_time asc, create_time desc` Supported fields are: - `create_time`: corresponds to the time the job was created. - `end_time`: corresponds to the time the job ended. - `name`: corresponds to the job's name. - `state`: corresponds to `state` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDlpJobsResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | no | The type of job. Defaults to `DlpJobType.INSPECT` Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `dlp.projects.image.redact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.image.redact`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.inspectTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.inspectTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.inspectTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of the organization and inspectTemplate to be deleted, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.delete`) names another route, not this method (see Notes). |

### `dlp.projects.inspectTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of the organization and inspectTemplate to be read, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.get`) names another route, not this method (see Notes). |

### `dlp.projects.inspectTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.inspectTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListInspectTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListInspectTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.projects.inspectTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of organization and inspectTemplate to be updated, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.patch`) names another route, not this method (see Notes). |

### `dlp.projects.jobTriggers.activate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the trigger to activate, for example `projects/dlp-test-project/jobTriggers/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/jobTriggers/{jobTriggersId}`. |

### `dlp.projects.jobTriggers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.jobTriggers.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.jobTriggers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/jobTriggers/{jobTriggersId}`. |

### `dlp.projects.jobTriggers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/jobTriggers/{jobTriggersId}`. |

### `dlp.projects.jobTriggers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `dlp.projects.locations.jobTriggers.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields/values for inspect triggers: - `status` - HEALTHY\|PAUSED\|CANCELLED - `inspected_storage` - DATASTORE\|CLOUD_STORAGE\|BIGQUERY - 'last_run_time` - RFC 3339 formatted timestamp, surrounded by quotation marks. Nanoseconds are ignored. - 'error_count' - Number of errors that have occurred while running. * The operator must be `=` or `!=\` for status and inspected_storage. The syntax is based on https://google.aip.dev/160. Examples: \* inspected_storage = cloud_storage AND status = HEALTHY \* inspected_storage = cloud_storage OR inspected_storage = bigquery \* inspected_storage = cloud_storage AND (state = PAUSED OR state = HEALTHY) \* last_run_time > \\"2017-12-12T00:00:00+00:00\\" The length of this field should be no more than 500 characters. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of triggeredJob fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the JobTrigger was created. - `update_time`: corresponds to the time the JobTrigger was last updated. - `last_run_time`: corresponds to the last time the JobTrigger ran. - `name`: corresponds to the JobTrigger's name. - `display_name`: corresponds to the JobTrigger's display name. - `status`: corresponds to JobTrigger's status. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by a server. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to ListJobTriggers. `order_by` field must not change for subsequent calls. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListJobTriggersResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | no | The type of jobs. Will use `DlpJobType.INSPECT` if not set. Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `dlp.projects.jobTriggers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the triggeredJob, for example `projects/dlp-test-project/jobTriggers/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/jobTriggers/{jobTriggersId}`. |

### `dlp.projects.locations.columnDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/columnDataProfiles/{columnDataProfilesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.projects.locations.columnDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/433245324/locations/europe` (route of `dlp.organizations.locations.columnDataProfiles.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `table_data_profile_name`: The name of the related table data profile - `project_id`: The Google Cloud project ID (REQUIRED) - `dataset_id`: The BigQuery dataset ID (REQUIRED) - `table_id`: The BigQuery table ID (REQUIRED) - `field_id`: The ID of the BigQuery field - `info_type`: The infotype detected in the resource - `sensitivity_level`: HIGH\|MEDIUM\|LOW - `data_risk_level`: How much risk is associated with this data - `status_code`: An RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` for project_id, dataset_id, and table_id. Other filters also support `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* project_id = 12345 AND status_code = 1 \* project_id = 12345 AND sensitivity_level = HIGH \* project_id = 12345 AND info_type = STREET_ADDRESS \* profile_last_generated < "2025-01-01T00:00:00.000Z" The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id asc` \* `table_id` \* `sensitivity_level desc` Supported fields are: - `project_id`: The Google Cloud project ID. - `dataset_id`: The ID of a BigQuery dataset. - `table_id`: The ID of a BigQuery table. - `sensitivity_level`: How sensitive the data in a column is, at most. - `data_risk_level`: How much risk is associated with this data. - `profile_last_generated`: When the profile was last updated in epoch seconds. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListColumnDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.connections.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. The format of this value varies depending on the scope of the request (project or organization): + Projects scope: `projects/{project_id}/locations/{location_id}` + Organizations scope: `organizations/{org_id}/locations/{location_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{org_id}/locations/{location_id}` (route of `dlp.organizations.locations.connections.create`) names another route, not this method (see Notes). |

### `dlp.projects.locations.connections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Connection to be deleted, in the format: `projects/{project}/locations/{location}/connections/{connection}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |

### `dlp.projects.locations.connections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name in the format: `projects/{project}/locations/{location}/connections/{connection}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |

### `dlp.projects.locations.connections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example, `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/433245324/locations/europe` (route of `dlp.organizations.locations.connections.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Supported field/value: `state` - MISSING\|AVAILABLE\|ERROR The syntax is based on https://google.aip.dev/160. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results per page, max 1000. |
| `pageToken` | query | string | no | Optional. Page token from a previous page to return the next set of results. If set, all other request fields must match the original request. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListConnectionsResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.connections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name in the format: `projects/{project}/locations/{location}/connections/{connection}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |

### `dlp.projects.locations.connections.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project with a wildcard location, for example, `organizations/433245324/locations/-` or `projects/project-id/locations/-`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/433245324/locations/-` (route of `dlp.organizations.locations.connections.search`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Supported field/value: - `state` - MISSING\|AVAILABLE\|ERROR The syntax is based on https://google.aip.dev/160. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results per page, max 1000. |
| `pageToken` | query | string | no | Optional. Page token from a previous page to return the next set of results. If set, all other request fields must match the original request. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2SearchConnectionsResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.content.deidentify` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.content.deidentify`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.content.inspect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.content.inspect`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.content.reidentify` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.content.reidentify`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.contentPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. The format of this value varies depending on the scope of the request (project): + Projects scope: `projects/{project_id}/locations/{location_id}` |

### `dlp.projects.locations.contentPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the ContentPolicy to be deleted, in the format: `projects/{project}/locations/{location}/contentPolicies/{content_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/contentPolicies/{contentPoliciesId}`. |

### `dlp.projects.locations.contentPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name in the format: `projects/{project}/locations/{location}/contentPolicies/{content_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/contentPolicies/{contentPoliciesId}`. |

### `dlp.projects.locations.contentPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the project, for example, `projects/project-id/locations/asia`. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results per page, max 1000. |
| `pageToken` | query | string | no | Optional. Page token from a previous page to return the next set of results. If set, all other request fields must match the original request. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListContentPoliciesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.contentPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name in the format: `projects/{project}/locations/{location}/contentPolicies/{content_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/contentPolicies/{contentPoliciesId}`. |

### `dlp.projects.locations.deidentifyTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.deidentifyTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.deidentifyTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of the organization and deidentify template to be deleted, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.delete`) names another route, not this method (see Notes). |

### `dlp.projects.locations.deidentifyTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of the organization and deidentify template to be read, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.get`) names another route, not this method (see Notes). |

### `dlp.projects.locations.deidentifyTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.deidentifyTemplates.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `create_time`: corresponds to the time the template was created. - `update_time`: corresponds to the time the template was last updated. - `name`: corresponds to the template's name. - `display_name`: corresponds to the template's display name. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by the server. If zero server returns a page of max size 100. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to `ListDeidentifyTemplates`. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.deidentifyTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deidentifyTemplates/{deidentifyTemplatesId}`. The Discovery description reads "Resource name of organization and deidentify template to be updated, for example `organizations/433245324/deidentifyTemplates/432452342` or projects/project-id/deidentifyTemplates/432452342."; in it, `organizations/433245324/deidentifyTemplates/432452342` (route of `dlp.organizations.deidentifyTemplates.patch`) names another route, not this method (see Notes). |

### `dlp.projects.locations.discoveryConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. The format of this value varies depending on the scope of the request (project or organization): + Projects scope: `projects/{project_id}/locations/{location_id}` + Organizations scope: `organizations/{org_id}/locations/{location_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3 Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{org_id}/locations/{location_id}` (route of `dlp.organizations.locations.discoveryConfigs.create`) names another route, not this method (see Notes). |

### `dlp.projects.locations.discoveryConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the config, for example `projects/dlp-test-project/discoveryConfigs/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryConfigs/{discoveryConfigsId}`. |

### `dlp.projects.locations.discoveryConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the configuration, for example `projects/dlp-test-project/discoveryConfigs/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryConfigs/{discoveryConfigsId}`. |

### `dlp.projects.locations.discoveryConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. The format of this value is as follows: `projects/{project_id}/locations/{location_id}` The following example `parent` string specifies a parent project with the identifier `example-project`, and specifies the `europe-west3` location for processing data: parent=projects/example-project/locations/europe-west3 Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `orderBy` | query | string | no | Comma-separated list of config fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc,update_time, create_time desc` Supported fields are: - `last_run_time`: corresponds to the last time the DiscoveryConfig ran. - `name`: corresponds to the DiscoveryConfig's name. - `status`: corresponds to DiscoveryConfig's status. |
| `pageSize` | query | integer (int32) | no | Size of the page. This value can be limited by a server. |
| `pageToken` | query | string | no | Page token to continue retrieval. Comes from the previous call to ListDiscoveryConfigs. `order_by` field must not change for subsequent calls. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDiscoveryConfigsResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.discoveryConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the project and the configuration, for example `projects/dlp-test-project/discoveryConfigs/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryConfigs/{discoveryConfigsId}`. |

### `dlp.projects.locations.dlpJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.locations.dlpJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.dlpJobs.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.dlpJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.locations.dlpJobs.finish` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource to be finished. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.locations.dlpJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DlpJob resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.locations.dlpJobs.hybridInspect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the job to execute a hybrid inspect on, for example `projects/dlp-test-project/dlpJob/53234423`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dlpJobs/{dlpJobsId}`. |

### `dlp.projects.locations.dlpJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.dlpJobs.list`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `filter` | query | string | no | Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields/values for inspect jobs: - `state` - PENDING\|RUNNING\|CANCELED\|FINISHED\|FAILED - `inspected_storage` - DATASTORE\|CLOUD_STORAGE\|BIGQUERY - `trigger_name` - The name of the trigger that created the job. - 'end_time` - Corresponds to the time the job finished. - 'start_time` - Corresponds to the time the job finished. \* Supported fields for risk analysis jobs: - `state` - RUNNING\|CANCELED\|FINISHED\|FAILED - 'end_time` - Corresponds to the time the job finished. - 'start_time` - Corresponds to the time the job finished. \* The operator must be `=` or `!=`. The syntax is based on https://google.aip.dev/160. Examples: \* inspected_storage = cloud_storage AND state = done \* inspected_storage = cloud_storage OR inspected_storage = bigquery \* inspected_storage = cloud_storage AND (state = done OR state = canceled) \* end_time > \\"2017-12-12T00:00:00+00:00\\" The length of this field should be no more than 500 characters. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |
| `orderBy` | query | string | no | Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Example: `name asc, end_time asc, create_time desc` Supported fields are: - `create_time`: corresponds to the time the job was created. - `end_time`: corresponds to the time the job ended. - `name`: corresponds to the job's name. - `state`: corresponds to `state` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListDlpJobsResponse`); pass its value as `pageToken`. |
| `type` | query | string enum | no | The type of job. Defaults to `DlpJobType.INSPECT` Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `dlp.projects.locations.fileStoreDataProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the file store data profile. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/fileStoreDataProfiles/{fileStoreDataProfilesId}`. |

### `dlp.projects.locations.fileStoreDataProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/fileStoreDataProfiles/{fileStoreDataProfilesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `dlp.projects.locations.fileStoreDataProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name of the organization or project, for example `organizations/433245324/locations/europe` or `projects/project-id/locations/asia`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/433245324/locations/europe` (route of `dlp.organizations.locations.fileStoreDataProfiles.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Allows filtering. Supported syntax: \* Filter expressions are made up of one or more restrictions. \* Restrictions can be combined by `AND` or `OR` logical operators. A sequence of restrictions implicitly uses `AND`. \* A restriction has the form of `{field} {operator} {value}`. \* Supported fields: - `project_id`: The Google Cloud project ID - `account_id`: The AWS account ID - `file_store_path`: The path like "gs://bucket" - `data_source_type`: The profile's data source type, like "google/storage/bucket" - `data_storage_location`: The location where the file store's data is stored, like "us-central1" - `sensitivity_level`: HIGH\|MODERATE\|LOW - `data_risk_level`: HIGH\|MODERATE\|LOW - `resource_visibility`: PUBLIC\|RESTRICTED - `status_code`: an RPC status code as defined in https://github.com/googleapis/googleapis/blob/master/google/rpc/code.proto - `profile_last_generated`: Date and time the profile was last generated \* The operator must be `=` or `!=`. The `profile_last_generated` filter also supports `<` and `>`. The syntax is based on https://google.aip.dev/160. Examples: \* `project_id = 12345 AND status_code = 1` \* `project_id = 12345 AND sensitivity_level = HIGH` \* `project_id = 12345 AND resource_visibility = PUBLIC` \* `file_store_path = "gs://mybucket"` \* `profile_last_generated < "2025-01-01T00:00:00.000Z"` The length of this field should be no more than 500 characters. |
| `orderBy` | query | string | no | Optional. Comma-separated list of fields to order by, followed by `asc` or `desc` postfix. This list is case insensitive. The default sorting order is ascending. Redundant space characters are insignificant. Only one order field at a time is allowed. Examples: \* `project_id asc` \* `name` \* `sensitivity_level desc` Supported fields are: - `project_id`: The Google Cloud project ID. - `sensitivity_level`: How sensitive the data in a table is, at most. - `data_risk_level`: How much risk is associated with this data. - `profile_last_generated`: When the profile was last updated in epoch seconds. - `last_modified`: The last time the resource was modified. - `resource_visibility`: Visibility restriction for this resource. - `name`: The name of the profile. - `create_time`: The time the file store was first created. |
| `pageSize` | query | integer (int32) | no | Optional. Size of the page. This value can be limited by the server. If zero, server returns a page of max size 100. |
| `pageToken` | query | string | no | Optional. Page token to continue retrieval. In the REST JSON response the field is `nextPageToken` (`GooglePrivacyDlpV2ListFileStoreDataProfilesResponse`); pass its value as `pageToken`. |

### `dlp.projects.locations.image.redact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.image.redact`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.infoTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource name. The format of this value is as follows: `locations/{location_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | filter to only return infoTypes supported by certain parts of the API. Defaults to supported_by=INSPECT. |
| `languageCode` | query | string | no | BCP-47 language code for localized infoType friendly names. If omitted, or if localized strings are not available, en-US strings will be returned. |
| `locationId` | query | string | no | Deprecated. This field has no effect. |

### `dlp.projects.locations.inspectTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `dlp.projects.inspectTemplates.create`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `dlp.projects.locations.inspectTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/inspectTemplates/{inspectTemplatesId}`. The Discovery description reads "Resource name of the organization and inspectTemplate to be deleted, for example `organizations/433245324/inspectTemplates/432452342` or projects/project-id/inspectTemplates/432452342."; in it, `organizations/433245324/inspectTemplates/432452342` (route of `dlp.organizations.inspectTemplates.delete`) names another route, not this method (see Notes). |

## Notes

- Generated from the Discovery document(s) v2 of `dlp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dlp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dlp.v2.json). Resources on this page: infoTypes, locations, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dlp/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `name` in `dlp.organizations.locations.connections.delete` gives the resource name format `projects/{project}/locations/{location}/connections/{connection}`, but the path pattern of `name` is `^organizations/[^/]+/locations/[^/]+/connections/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `dlp.organizations.locations.connections.get` gives the resource name format `projects/{project}/locations/{location}/connections/{connection}`, but the path pattern of `name` is `^organizations/[^/]+/locations/[^/]+/connections/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `dlp.organizations.locations.connections.patch` gives the resource name format `projects/{project}/locations/{location}/connections/{connection}`, but the path pattern of `name` is `^organizations/[^/]+/locations/[^/]+/connections/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`dlp` v2, revision 20261031) also lists 48 endpoints of the form `https://dlp.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://dlp.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dlp.africa-south1.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the methods marked "Shortened from the Discovery description, which lists the forms of both routes" share their URL template with another route, and their path-variable descriptions list the resource-name forms of both routes (for example "Must be in the format projects/{project_id}/locations/{location_id} or projects/{project_id}." or "If you are using the regionless method ... If you are using the regionalized method ..."); the table removes those sentences and gives only the form of the route in the method's `flatPath`, with the method to use for the other form.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Corrected from the official docs (the Discovery text above is verbatim): the `name` description of `dlp.projects.locations.dlpJobs.hybridInspect` gives the example `projects/dlp-test-project/dlpJob/53234423` (singular `dlpJob`, no `locations`; the proto comment of `HybridInspectDlpJobRequest.name` in google/privacy/dlp/v2/dlp.proto at googleapis commit `97f6460` has the same text); the Discovery path pattern is `^projects/[^/]+/locations/[^/]+/dlpJobs/[^/]+$`, so the name has the form `projects/{project}/locations/{location}/dlpJobs/{dlp_job}`.
- Source: https://dlp.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
