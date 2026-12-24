---
source:
  - https://securitycenter.googleapis.com/$discovery/rest?version=v1
  - https://securitycenter.googleapis.com/$discovery/rest?version=v1beta2
  - https://securitycenter.googleapis.com/$discovery/rest?version=v1beta1
---

# Security Command Center API REST API (securitycenter) (part 1/2)

## Signature / Usage

Base URL: `https://securitycenter.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `securitycenter.folders.assets.group`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/assets:group`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GroupAssetsRequest`; Response: `GroupAssetsResponse`

### `securitycenter.folders.assets.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/assets`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListAssetsResponse`

### `securitycenter.folders.assets.updateSecurityMarks`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityMarks`; Response: `SecurityMarks`

### `securitycenter.folders.bigQueryExports.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/bigQueryExports`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1BigQueryExport`; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.folders.bigQueryExports.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.folders.bigQueryExports.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.folders.bigQueryExports.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/bigQueryExports`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListBigQueryExportsResponse`

### `securitycenter.folders.bigQueryExports.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1BigQueryExport`; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.folders.containerThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.folders.eventThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionSettings`

### `securitycenter.folders.eventThreatDetectionSettings.customModules.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionCustomModule`; Response: `EventThreatDetectionCustomModule`

### `securitycenter.folders.eventThreatDetectionSettings.customModules.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.folders.eventThreatDetectionSettings.customModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionCustomModule`

### `securitycenter.folders.eventThreatDetectionSettings.customModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEventThreatDetectionCustomModulesResponse`

### `securitycenter.folders.eventThreatDetectionSettings.customModules.listDescendant`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules:listDescendant`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListDescendantEventThreatDetectionCustomModulesResponse`

### `securitycenter.folders.eventThreatDetectionSettings.customModules.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionCustomModule`; Response: `EventThreatDetectionCustomModule`

### `securitycenter.folders.eventThreatDetectionSettings.effectiveCustomModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EffectiveEventThreatDetectionCustomModule`

### `securitycenter.folders.eventThreatDetectionSettings.effectiveCustomModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/effectiveCustomModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEffectiveEventThreatDetectionCustomModulesResponse`

### `securitycenter.folders.eventThreatDetectionSettings.validateCustomModule`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}:validateCustomModule`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ValidateEventThreatDetectionCustomModuleRequest`; Response: `ValidateEventThreatDetectionCustomModuleResponse`

### `securitycenter.folders.findings.bulkMute`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings:bulkMute`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `BulkMuteFindingsRequest`; Response: `Operation`

### `securitycenter.folders.getContainerThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.folders.getEventThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionSettings`

### `securitycenter.folders.getRapidVulnerabilityDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.folders.getSecurityCenterSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityCenterSettings`

### `securitycenter.folders.getSecurityHealthAnalyticsSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.folders.getVirtualMachineThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.folders.getWebSecurityScannerSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `WebSecurityScannerSettings`

### `securitycenter.folders.locations.muteConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.folders.locations.muteConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.folders.locations.muteConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.folders.muteConfigs.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/muteConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.folders.muteConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.folders.muteConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.folders.muteConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/muteConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListMuteConfigsResponse`

### `securitycenter.folders.muteConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.folders.notificationConfigs.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/notificationConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `NotificationConfig`; Response: `NotificationConfig`

### `securitycenter.folders.notificationConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.folders.notificationConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `NotificationConfig`

### `securitycenter.folders.notificationConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/notificationConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListNotificationConfigsResponse`

### `securitycenter.folders.notificationConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `NotificationConfig`; Response: `NotificationConfig`

### `securitycenter.folders.rapidVulnerabilityDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.folders.securityHealthAnalyticsSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.listDescendant`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules:listDescendant`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListDescendantSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.simulate`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules:simulate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SimulateSecurityHealthAnalyticsCustomModuleRequest`; Response: `SimulateSecurityHealthAnalyticsCustomModuleResponse`

### `securitycenter.folders.securityHealthAnalyticsSettings.effectiveCustomModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1EffectiveSecurityHealthAnalyticsCustomModule`

### `securitycenter.folders.securityHealthAnalyticsSettings.effectiveCustomModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/effectiveCustomModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEffectiveSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.folders.sources.findings.externalSystems.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1ExternalSystem`; Response: `GoogleCloudSecuritycenterV1ExternalSystem`

### `securitycenter.folders.sources.findings.group`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings:group`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GroupFindingsRequest`; Response: `GroupFindingsResponse`

### `securitycenter.folders.sources.findings.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/findings`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListFindingsResponse`

### `securitycenter.folders.sources.findings.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `Finding`; Response: `Finding`

### `securitycenter.folders.sources.findings.setMute`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+name}:setMute`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetMuteRequest`; Response: `Finding`

### `securitycenter.folders.sources.findings.setState`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+name}:setState`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetFindingStateRequest`; Response: `Finding`

### `securitycenter.folders.sources.findings.updateSecurityMarks`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityMarks`; Response: `SecurityMarks`

### `securitycenter.folders.sources.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/sources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListSourcesResponse`

### `securitycenter.folders.updateContainerThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ContainerThreatDetectionSettings`; Response: `ContainerThreatDetectionSettings`

### `securitycenter.folders.updateEventThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionSettings`; Response: `EventThreatDetectionSettings`

### `securitycenter.folders.updateRapidVulnerabilityDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `RapidVulnerabilityDetectionSettings`; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.folders.updateSecurityHealthAnalyticsSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityHealthAnalyticsSettings`; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.folders.updateVirtualMachineThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `VirtualMachineThreatDetectionSettings`; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.folders.updateWebSecurityScannerSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `WebSecurityScannerSettings`; Response: `WebSecurityScannerSettings`

### `securitycenter.folders.virtualMachineThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.folders.webSecurityScannerSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `WebSecurityScannerSettings`

### `securitycenter.organizations.assets.group`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/assets:group`
-
- Deprecated in v1 only: `deprecated: true` in the v1 Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GroupAssetsRequest`; Response: [`GroupAssetsResponse` (v1)](../../rest-schemas/securitycenter/securitycenter-2.md#groupassetsresponse), [`GroupAssetsResponse` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-2.md#groupassetsresponse-v1beta1)

### `securitycenter.organizations.assets.list`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/assets`
-
- Deprecated in v1 only: `deprecated: true` in the v1 Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: [`ListAssetsResponse`](../../rest-schemas/securitycenter/securitycenter-3.md#listassetsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `securitycenter.organizations.assets.runDiscovery`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/assets:runDiscovery`
-
- Deprecated in v1 only: `deprecated: true` in the v1 Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `RunAssetDiscoveryRequest`; Response: `Operation`

### `securitycenter.organizations.assets.updateSecurityMarks`

- Versions: v1, v1beta1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`SecurityMarks` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#securitymarks), [`GoogleCloudSecuritycenterV1beta1SecurityMarks` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1securitymarks); Response: [`SecurityMarks` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#securitymarks), [`GoogleCloudSecuritycenterV1beta1SecurityMarks` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1securitymarks)
- Request body fields that not every version has (Discovery documents): `canonicalName` (v1 only). Send only the fields of the version you call.

### `securitycenter.organizations.attackPaths.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/attackPaths`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListAttackPathsResponse`

### `securitycenter.organizations.bigQueryExports.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/bigQueryExports`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1BigQueryExport`; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.organizations.bigQueryExports.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.bigQueryExports.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.organizations.bigQueryExports.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/bigQueryExports`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListBigQueryExportsResponse`

### `securitycenter.organizations.bigQueryExports.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1BigQueryExport`; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.organizations.containerThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.organizations.eventThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionSettings`

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionCustomModule`; Response: `EventThreatDetectionCustomModule`

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionCustomModule`

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEventThreatDetectionCustomModulesResponse`

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.listDescendant`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules:listDescendant`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListDescendantEventThreatDetectionCustomModulesResponse`

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionCustomModule`; Response: `EventThreatDetectionCustomModule`

### `securitycenter.organizations.eventThreatDetectionSettings.effectiveCustomModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EffectiveEventThreatDetectionCustomModule`

### `securitycenter.organizations.eventThreatDetectionSettings.effectiveCustomModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/effectiveCustomModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEffectiveEventThreatDetectionCustomModulesResponse`

### `securitycenter.organizations.eventThreatDetectionSettings.validateCustomModule`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}:validateCustomModule`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ValidateEventThreatDetectionCustomModuleRequest`; Response: `ValidateEventThreatDetectionCustomModuleResponse`

### `securitycenter.organizations.findings.bulkMute`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings:bulkMute`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `BulkMuteFindingsRequest`; Response: `Operation`

### `securitycenter.organizations.getContainerThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.organizations.getEventThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionSettings`

### `securitycenter.organizations.getOrganizationSettings`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: [`OrganizationSettings`](../../rest-schemas/securitycenter/securitycenter-3.md#organizationsettings) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `securitycenter.organizations.getRapidVulnerabilityDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.organizations.getSecurityCenterSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityCenterSettings`

### `securitycenter.organizations.getSecurityHealthAnalyticsSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.organizations.getSubscription`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Subscription`

### `securitycenter.organizations.getVirtualMachineThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.organizations.getWebSecurityScannerSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `WebSecurityScannerSettings`

### `securitycenter.organizations.locations.muteConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.locations.muteConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.organizations.locations.muteConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.organizations.muteConfigs.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/muteConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.organizations.muteConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.muteConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.organizations.muteConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/muteConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListMuteConfigsResponse`

### `securitycenter.organizations.muteConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.organizations.notificationConfigs.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/notificationConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `NotificationConfig`; Response: `NotificationConfig`

### `securitycenter.organizations.notificationConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.notificationConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `NotificationConfig`

### `securitycenter.organizations.notificationConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/notificationConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListNotificationConfigsResponse`

### `securitycenter.organizations.notificationConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `NotificationConfig`; Response: `NotificationConfig`

### `securitycenter.organizations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+name}:cancel`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: — (v1), [`CancelOperationRequest` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#canceloperationrequest); Response: `Empty`

### `securitycenter.organizations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.operations.get`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Operation`

### `securitycenter.organizations.operations.list`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListOperationsResponse`

### `securitycenter.organizations.rapidVulnerabilityDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.organizations.resourceValueConfigs.batchCreate`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/resourceValueConfigs:batchCreate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `BatchCreateResourceValueConfigsRequest`; Response: `BatchCreateResourceValueConfigsResponse`

### `securitycenter.organizations.resourceValueConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.resourceValueConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1ResourceValueConfig`

### `securitycenter.organizations.resourceValueConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/resourceValueConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListResourceValueConfigsResponse`

### `securitycenter.organizations.resourceValueConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1ResourceValueConfig`; Response: `GoogleCloudSecuritycenterV1ResourceValueConfig`

### `securitycenter.organizations.securityHealthAnalyticsSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListSecurityHealthAnalyticsCustomModulesResponse`

### Example request

Generated from the Discovery entry of `securitycenter.folders.bigQueryExports.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/bigQueryExports/BIG_QUERY_EXPORT HTTP/1.1
Host: securitycenter.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `securitycenter.folders.assets.group` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `securitycenter.folders.assets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `compareDuration` | query | string (google-duration) | no | — |
| `fieldMask` | query | string (google-fieldmask) | no | — |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAssetsResponse`); pass its value as `pageToken`. |
| `readTime` | query | string (google-datetime) | no | — |

### `securitycenter.folders.assets.updateSecurityMarks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/assets/{assetsId}/securityMarks`. |
| `startTime` | query | string (google-datetime) | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.bigQueryExports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `bigQueryExportId` | query | string | no | — |

### `securitycenter.folders.bigQueryExports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/bigQueryExports/{bigQueryExportsId}`. |

### `securitycenter.folders.bigQueryExports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/bigQueryExports/{bigQueryExportsId}`. |

### `securitycenter.folders.bigQueryExports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListBigQueryExportsResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.bigQueryExports.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/bigQueryExports/{bigQueryExportsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.containerThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/containerThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.folders.eventThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.folders.eventThreatDetectionSettings.customModules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |

### `securitycenter.folders.eventThreatDetectionSettings.customModules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |

### `securitycenter.folders.eventThreatDetectionSettings.customModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |

### `securitycenter.folders.eventThreatDetectionSettings.customModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.eventThreatDetectionSettings.customModules.listDescendant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListDescendantEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.eventThreatDetectionSettings.customModules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.eventThreatDetectionSettings.effectiveCustomModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings/effectiveCustomModules/{effectiveCustomModulesId}`. |

### `securitycenter.folders.eventThreatDetectionSettings.effectiveCustomModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEffectiveEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.eventThreatDetectionSettings.validateCustomModule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |

### `securitycenter.folders.findings.bulkMute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `securitycenter.folders.getContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/containerThreatDetectionSettings`. |

### `securitycenter.folders.getEventThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |

### `securitycenter.folders.getRapidVulnerabilityDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/rapidVulnerabilityDetectionSettings`. |

### `securitycenter.folders.getSecurityCenterSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityCenterSettings`. |

### `securitycenter.folders.getSecurityHealthAnalyticsSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |

### `securitycenter.folders.getVirtualMachineThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/virtualMachineThreatDetectionSettings`. |

### `securitycenter.folders.getWebSecurityScannerSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/webSecurityScannerSettings`. |

### `securitycenter.folders.locations.muteConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.folders.locations.muteConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.folders.locations.muteConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.muteConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `muteConfigId` | query | string | no | — |

### `securitycenter.folders.muteConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.folders.muteConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.folders.muteConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListMuteConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.muteConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/muteConfigs/{muteConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.notificationConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `configId` | query | string | no | — |

### `securitycenter.folders.notificationConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/notificationConfigs/{notificationConfigsId}`. |

### `securitycenter.folders.notificationConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/notificationConfigs/{notificationConfigsId}`. |

### `securitycenter.folders.notificationConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListNotificationConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.notificationConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/notificationConfigs/{notificationConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.rapidVulnerabilityDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/rapidVulnerabilityDetectionSettings`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.listDescendant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListDescendantSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.securityHealthAnalyticsSettings.customModules.simulate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.effectiveCustomModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings/effectiveCustomModules/{effectiveCustomModulesId}`. |

### `securitycenter.folders.securityHealthAnalyticsSettings.effectiveCustomModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEffectiveSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.sources.findings.externalSystems.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}/findings/{findingsId}/externalSystems/{externalSystemsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.sources.findings.group` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}`. |

### `securitycenter.folders.sources.findings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}`. |
| `compareDuration` | query | string (google-duration) | no | — Deprecated (`deprecated: true` in the Discovery document). |
| `fieldMask` | query | string (google-fieldmask) | no | — |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListFindingsResponse`); pass its value as `pageToken`. |
| `readTime` | query | string (google-datetime) | no | — Deprecated (`deprecated: true` in the Discovery document). |

### `securitycenter.folders.sources.findings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}/findings/{findingsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.sources.findings.setMute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}/findings/{findingsId}`. |

### `securitycenter.folders.sources.findings.setState` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}/findings/{findingsId}`. |

### `securitycenter.folders.sources.findings.updateSecurityMarks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/sources/{sourcesId}/findings/{findingsId}/securityMarks`. |
| `startTime` | query | string (google-datetime) | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.sources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListSourcesResponse`); pass its value as `pageToken`. |

### `securitycenter.folders.updateContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/containerThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.updateEventThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/eventThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.updateRapidVulnerabilityDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/rapidVulnerabilityDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.updateSecurityHealthAnalyticsSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/securityHealthAnalyticsSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.updateVirtualMachineThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/virtualMachineThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.updateWebSecurityScannerSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/webSecurityScannerSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.folders.virtualMachineThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/virtualMachineThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.folders.webSecurityScannerSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `folders/{foldersId}/webSecurityScannerSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.organizations.assets.group` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `securitycenter.organizations.assets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `compareDuration` | query | string (google-duration) | no | — |
| `fieldMask` | query | string (google-fieldmask) | no | — |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAssetsResponse`); pass its value as `pageToken`. |
| `readTime` | query | string (google-datetime) | no | — |

### `securitycenter.organizations.assets.runDiscovery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `securitycenter.organizations.assets.updateSecurityMarks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/assets/{assetsId}/securityMarks`. |
| `startTime` | query | string (google-datetime) | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.attackPaths.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAttackPathsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.bigQueryExports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `bigQueryExportId` | query | string | no | — |

### `securitycenter.organizations.bigQueryExports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/bigQueryExports/{bigQueryExportsId}`. |

### `securitycenter.organizations.bigQueryExports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/bigQueryExports/{bigQueryExportsId}`. |

### `securitycenter.organizations.bigQueryExports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListBigQueryExportsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.bigQueryExports.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/bigQueryExports/{bigQueryExportsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.containerThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/containerThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.organizations.eventThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.listDescendant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListDescendantEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.eventThreatDetectionSettings.customModules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.eventThreatDetectionSettings.effectiveCustomModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings/effectiveCustomModules/{effectiveCustomModulesId}`. |

### `securitycenter.organizations.eventThreatDetectionSettings.effectiveCustomModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEffectiveEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.eventThreatDetectionSettings.validateCustomModule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |

### `securitycenter.organizations.findings.bulkMute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `securitycenter.organizations.getContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/containerThreatDetectionSettings`. |

### `securitycenter.organizations.getEventThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |

### `securitycenter.organizations.getOrganizationSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/organizationSettings`. |

### `securitycenter.organizations.getRapidVulnerabilityDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/rapidVulnerabilityDetectionSettings`. |

### `securitycenter.organizations.getSecurityCenterSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityCenterSettings`. |

### `securitycenter.organizations.getSecurityHealthAnalyticsSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |

### `securitycenter.organizations.getSubscription` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/subscription`. |

### `securitycenter.organizations.getVirtualMachineThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/virtualMachineThreatDetectionSettings`. |

### `securitycenter.organizations.getWebSecurityScannerSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/webSecurityScannerSettings`. |

### `securitycenter.organizations.locations.muteConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.organizations.locations.muteConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.organizations.locations.muteConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.muteConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `muteConfigId` | query | string | no | — |

### `securitycenter.organizations.muteConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.organizations.muteConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.organizations.muteConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListMuteConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.muteConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/muteConfigs/{muteConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.notificationConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `configId` | query | string | no | — |

### `securitycenter.organizations.notificationConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/notificationConfigs/{notificationConfigsId}`. |

### `securitycenter.organizations.notificationConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/notificationConfigs/{notificationConfigsId}`. |

### `securitycenter.organizations.notificationConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListNotificationConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.notificationConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/notificationConfigs/{notificationConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/operations/{operationsId}`. |

### `securitycenter.organizations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/operations/{operationsId}`. |

### `securitycenter.organizations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/operations/{operationsId}`. |

### `securitycenter.organizations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/operations`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | — |

### `securitycenter.organizations.rapidVulnerabilityDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/rapidVulnerabilityDetectionSettings`. |

### `securitycenter.organizations.resourceValueConfigs.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `securitycenter.organizations.resourceValueConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/resourceValueConfigs/{resourceValueConfigsId}`. |

### `securitycenter.organizations.resourceValueConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/resourceValueConfigs/{resourceValueConfigsId}`. |

### `securitycenter.organizations.resourceValueConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListResourceValueConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.resourceValueConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/resourceValueConfigs/{resourceValueConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.securityHealthAnalyticsSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta2, v1beta1 of `securitycenter` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/securitycenter.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261110) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/securitycenter.v1.json, v1beta2 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/securitycenter.v1beta2.json, v1beta1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/securitycenter.v1beta1.json). Resources on this page: folders, organizations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/securitycenter/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `securitycenter.folders.assets.group`, `securitycenter.folders.assets.list`, `securitycenter.organizations.assets.group`, `securitycenter.organizations.assets.list`, `securitycenter.organizations.assets.runDiscovery`. The three `organizations.assets` methods are marked only in v1, not in v1beta1. Avoid them in new code.
- Regional endpoints: the Discovery documents (`securitycenter` v1 revision 20261110, v1beta2 revision 20261202, v1beta1 revision 20261202) each list 3 endpoints of the form `https://securitycenter.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `eu`, `me-central2`, `us`. The method URLs above use the global host `https://securitycenter.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://securitycenter.me-central2.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 23 methods (`securitycenter.folders.assets.list` … `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://securitycenter.googleapis.com/$discovery/rest?version=v1, https://securitycenter.googleapis.com/$discovery/rest?version=v1beta2, https://securitycenter.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
