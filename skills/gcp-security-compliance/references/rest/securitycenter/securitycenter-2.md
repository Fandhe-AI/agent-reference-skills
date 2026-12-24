---
source:
  - https://securitycenter.googleapis.com/$discovery/rest?version=v1
  - https://securitycenter.googleapis.com/$discovery/rest?version=v1beta2
  - https://securitycenter.googleapis.com/$discovery/rest?version=v1beta1
---

# Security Command Center API REST API (securitycenter) (part 2/2)

## Signature / Usage

Base URL: `https://securitycenter.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.listDescendant`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules:listDescendant`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListDescendantSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.simulate`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules:simulate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SimulateSecurityHealthAnalyticsCustomModuleRequest`; Response: `SimulateSecurityHealthAnalyticsCustomModuleResponse`

### `securitycenter.organizations.securityHealthAnalyticsSettings.effectiveCustomModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1EffectiveSecurityHealthAnalyticsCustomModule`

### `securitycenter.organizations.securityHealthAnalyticsSettings.effectiveCustomModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/effectiveCustomModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEffectiveSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.organizations.simulations.attackExposureResults.attackPaths.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/attackPaths`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListAttackPathsResponse`

### `securitycenter.organizations.simulations.attackExposureResults.valuedResources.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/valuedResources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListValuedResourcesResponse`

### `securitycenter.organizations.simulations.attackPaths.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/attackPaths`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListAttackPathsResponse`

### `securitycenter.organizations.simulations.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Simulation`

### `securitycenter.organizations.simulations.valuedResources.attackPaths.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/attackPaths`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListAttackPathsResponse`

### `securitycenter.organizations.simulations.valuedResources.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ValuedResource`

### `securitycenter.organizations.simulations.valuedResources.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/valuedResources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListValuedResourcesResponse`

### `securitycenter.organizations.sources.create`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/sources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`Source` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#source), [`Source` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#source-v1beta1); Response: [`Source` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#source), [`Source` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#source-v1beta1)
- Request body fields that not every version has (Discovery documents): `canonicalName` (v1 only). Send only the fields of the version you call.

### `securitycenter.organizations.sources.findings.create`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`Finding` (v1)](../../rest-schemas/securitycenter/securitycenter-1.md#finding), [`GoogleCloudSecuritycenterV1beta1Finding` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1finding); Response: [`Finding` (v1)](../../rest-schemas/securitycenter/securitycenter-1.md#finding), [`GoogleCloudSecuritycenterV1beta1Finding` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1finding)
- Request body fields that not every version has (Discovery documents): `access`, `affectedResources`, `agent`, `agentAnomaly`, `agentDataAccessEvents`, `agentSessions`, `aiModel`, `application`, `artifactGuardPolicies`, `attackExposure`, `backupDisasterRecovery`, `canonicalName` and 46 more (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `contacts`, `externalSystems`, `muteInfo`, `muteUpdateTime`, `parentDisplayName` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `securitycenter.organizations.sources.findings.externalSystems.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1ExternalSystem`; Response: `GoogleCloudSecuritycenterV1ExternalSystem`

### `securitycenter.organizations.sources.findings.group`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings:group`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`GroupFindingsRequest` (v1)](../../rest-schemas/securitycenter/securitycenter-2.md#groupfindingsrequest), [`GroupFindingsRequest` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-2.md#groupfindingsrequest-v1beta1); Response: [`GroupFindingsResponse` (v1)](../../rest-schemas/securitycenter/securitycenter-2.md#groupfindingsresponse), [`GroupFindingsResponse` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#groupfindingsresponse-v1beta1)
- Request body fields that not every version has (Discovery documents): `compareDuration` (v1 only). Send only the fields of the version you call.

### `securitycenter.organizations.sources.findings.list`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/findings`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: [`ListFindingsResponse` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#listfindingsresponse), [`ListFindingsResponse` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#listfindingsresponse-v1beta1)

### `securitycenter.organizations.sources.findings.patch`

- Versions: v1, v1beta1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`Finding` (v1)](../../rest-schemas/securitycenter/securitycenter-1.md#finding), [`GoogleCloudSecuritycenterV1beta1Finding` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1finding); Response: [`Finding` (v1)](../../rest-schemas/securitycenter/securitycenter-1.md#finding), [`GoogleCloudSecuritycenterV1beta1Finding` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1finding)
- Request body fields that not every version has (Discovery documents): `access`, `affectedResources`, `agent`, `agentAnomaly`, `agentDataAccessEvents`, `agentSessions`, `aiModel`, `application`, `artifactGuardPolicies`, `attackExposure`, `backupDisasterRecovery`, `canonicalName` and 46 more (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `contacts`, `externalSystems`, `muteInfo`, `muteUpdateTime`, `parentDisplayName` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `securitycenter.organizations.sources.findings.setMute`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+name}:setMute`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetMuteRequest`; Response: `Finding`

### `securitycenter.organizations.sources.findings.setState`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+name}:setState`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetFindingStateRequest`; Response: [`Finding` (v1)](../../rest-schemas/securitycenter/securitycenter-1.md#finding), [`GoogleCloudSecuritycenterV1beta1Finding` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1finding)

### `securitycenter.organizations.sources.findings.updateSecurityMarks`

- Versions: v1, v1beta1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`SecurityMarks` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#securitymarks), [`GoogleCloudSecuritycenterV1beta1SecurityMarks` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1securitymarks); Response: [`SecurityMarks` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#securitymarks), [`GoogleCloudSecuritycenterV1beta1SecurityMarks` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-1.md#googlecloudsecuritycenterv1beta1securitymarks)
- Request body fields that not every version has (Discovery documents): `canonicalName` (v1 only). Send only the fields of the version you call.

### `securitycenter.organizations.sources.get`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: [`Source` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#source), [`Source` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#source-v1beta1)

### `securitycenter.organizations.sources.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+resource}:getIamPolicy`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `securitycenter.organizations.sources.list`

- Versions: v1, v1beta1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/sources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: [`ListSourcesResponse`](../../rest-schemas/securitycenter/securitycenter-3.md#listsourcesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `securitycenter.organizations.sources.patch`

- Versions: v1, v1beta1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`Source` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#source), [`Source` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#source-v1beta1); Response: [`Source` (v1)](../../rest-schemas/securitycenter/securitycenter-3.md#source), [`Source` (v1beta1)](../../rest-schemas/securitycenter/securitycenter-3.md#source-v1beta1)
- Request body fields that not every version has (Discovery documents): `canonicalName` (v1 only). Send only the fields of the version you call.

### `securitycenter.organizations.sources.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+resource}:setIamPolicy`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `securitycenter.organizations.sources.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://securitycenter.googleapis.com/v1/{+resource}:testIamPermissions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `securitycenter.organizations.updateContainerThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ContainerThreatDetectionSettings`; Response: `ContainerThreatDetectionSettings`

### `securitycenter.organizations.updateEventThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionSettings`; Response: `EventThreatDetectionSettings`

### `securitycenter.organizations.updateOrganizationSettings`

- Versions: v1, v1beta1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: [`OrganizationSettings`](../../rest-schemas/securitycenter/securitycenter-3.md#organizationsettings) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`OrganizationSettings`](../../rest-schemas/securitycenter/securitycenter-3.md#organizationsettings) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `securitycenter.organizations.updateRapidVulnerabilityDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `RapidVulnerabilityDetectionSettings`; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.organizations.updateSecurityHealthAnalyticsSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityHealthAnalyticsSettings`; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.organizations.updateVirtualMachineThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `VirtualMachineThreatDetectionSettings`; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.organizations.updateWebSecurityScannerSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `WebSecurityScannerSettings`; Response: `WebSecurityScannerSettings`

### `securitycenter.organizations.valuedResources.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/valuedResources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListValuedResourcesResponse`

### `securitycenter.organizations.virtualMachineThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.organizations.webSecurityScannerSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `WebSecurityScannerSettings`

### `securitycenter.projects.assets.group`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/assets:group`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GroupAssetsRequest`; Response: `GroupAssetsResponse`

### `securitycenter.projects.assets.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/assets`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListAssetsResponse`

### `securitycenter.projects.assets.updateSecurityMarks`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityMarks`; Response: `SecurityMarks`

### `securitycenter.projects.bigQueryExports.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/bigQueryExports`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1BigQueryExport`; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.projects.bigQueryExports.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.projects.bigQueryExports.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.projects.bigQueryExports.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/bigQueryExports`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListBigQueryExportsResponse`

### `securitycenter.projects.bigQueryExports.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1BigQueryExport`; Response: `GoogleCloudSecuritycenterV1BigQueryExport`

### `securitycenter.projects.containerThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.projects.eventThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionSettings`

### `securitycenter.projects.eventThreatDetectionSettings.customModules.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionCustomModule`; Response: `EventThreatDetectionCustomModule`

### `securitycenter.projects.eventThreatDetectionSettings.customModules.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.projects.eventThreatDetectionSettings.customModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionCustomModule`

### `securitycenter.projects.eventThreatDetectionSettings.customModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEventThreatDetectionCustomModulesResponse`

### `securitycenter.projects.eventThreatDetectionSettings.customModules.listDescendant`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules:listDescendant`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListDescendantEventThreatDetectionCustomModulesResponse`

### `securitycenter.projects.eventThreatDetectionSettings.customModules.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionCustomModule`; Response: `EventThreatDetectionCustomModule`

### `securitycenter.projects.eventThreatDetectionSettings.effectiveCustomModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EffectiveEventThreatDetectionCustomModule`

### `securitycenter.projects.eventThreatDetectionSettings.effectiveCustomModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/effectiveCustomModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEffectiveEventThreatDetectionCustomModulesResponse`

### `securitycenter.projects.eventThreatDetectionSettings.validateCustomModule`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}:validateCustomModule`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ValidateEventThreatDetectionCustomModuleRequest`; Response: `ValidateEventThreatDetectionCustomModuleResponse`

### `securitycenter.projects.findings.bulkMute`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings:bulkMute`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `BulkMuteFindingsRequest`; Response: `Operation`

### `securitycenter.projects.getContainerThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.projects.getEventThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `EventThreatDetectionSettings`

### `securitycenter.projects.getRapidVulnerabilityDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.projects.getSecurityCenterSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityCenterSettings`

### `securitycenter.projects.getSecurityHealthAnalyticsSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.projects.getVirtualMachineThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.projects.getWebSecurityScannerSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `WebSecurityScannerSettings`

### `securitycenter.projects.locations.clusters.containerThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.projects.locations.clusters.getContainerThreatDetectionSettings`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ContainerThreatDetectionSettings`

### `securitycenter.projects.locations.clusters.updateContainerThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ContainerThreatDetectionSettings`; Response: `ContainerThreatDetectionSettings`

### `securitycenter.projects.locations.muteConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.projects.locations.muteConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.projects.locations.muteConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.projects.muteConfigs.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/muteConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.projects.muteConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.projects.muteConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.projects.muteConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/muteConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListMuteConfigsResponse`

### `securitycenter.projects.muteConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1MuteConfig`; Response: `GoogleCloudSecuritycenterV1MuteConfig`

### `securitycenter.projects.notificationConfigs.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/notificationConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `NotificationConfig`; Response: `NotificationConfig`

### `securitycenter.projects.notificationConfigs.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.projects.notificationConfigs.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `NotificationConfig`

### `securitycenter.projects.notificationConfigs.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/notificationConfigs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListNotificationConfigsResponse`

### `securitycenter.projects.notificationConfigs.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `NotificationConfig`; Response: `NotificationConfig`

### `securitycenter.projects.rapidVulnerabilityDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.projects.securityHealthAnalyticsSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.create`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.delete`

- Versions: v1
- `DELETE https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `Empty`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.listDescendant`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/customModules:listDescendant`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListDescendantSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`; Response: `GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule`

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.simulate`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/customModules:simulate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SimulateSecurityHealthAnalyticsCustomModuleRequest`; Response: `SimulateSecurityHealthAnalyticsCustomModuleResponse`

### `securitycenter.projects.securityHealthAnalyticsSettings.effectiveCustomModules.get`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `GoogleCloudSecuritycenterV1EffectiveSecurityHealthAnalyticsCustomModule`

### `securitycenter.projects.securityHealthAnalyticsSettings.effectiveCustomModules.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/effectiveCustomModules`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListEffectiveSecurityHealthAnalyticsCustomModulesResponse`

### `securitycenter.projects.sources.findings.externalSystems.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GoogleCloudSecuritycenterV1ExternalSystem`; Response: `GoogleCloudSecuritycenterV1ExternalSystem`

### `securitycenter.projects.sources.findings.group`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+parent}/findings:group`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `GroupFindingsRequest`; Response: `GroupFindingsResponse`

### `securitycenter.projects.sources.findings.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/findings`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListFindingsResponse`

### `securitycenter.projects.sources.findings.patch`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `Finding`; Response: `Finding`

### `securitycenter.projects.sources.findings.setMute`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+name}:setMute`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetMuteRequest`; Response: `Finding`

### `securitycenter.projects.sources.findings.setState`

- Versions: v1
- `POST https://securitycenter.googleapis.com/v1/{+name}:setState`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SetFindingStateRequest`; Response: `Finding`

### `securitycenter.projects.sources.findings.updateSecurityMarks`

- Versions: v1
- `PATCH https://securitycenter.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityMarks`; Response: `SecurityMarks`

### `securitycenter.projects.sources.list`

- Versions: v1
- `GET https://securitycenter.googleapis.com/v1/{+parent}/sources`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `ListSourcesResponse`

### `securitycenter.projects.updateContainerThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `ContainerThreatDetectionSettings`; Response: `ContainerThreatDetectionSettings`

### `securitycenter.projects.updateEventThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `EventThreatDetectionSettings`; Response: `EventThreatDetectionSettings`

### `securitycenter.projects.updateRapidVulnerabilityDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `RapidVulnerabilityDetectionSettings`; Response: `RapidVulnerabilityDetectionSettings`

### `securitycenter.projects.updateSecurityHealthAnalyticsSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `SecurityHealthAnalyticsSettings`; Response: `SecurityHealthAnalyticsSettings`

### `securitycenter.projects.updateVirtualMachineThreatDetectionSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `VirtualMachineThreatDetectionSettings`; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.projects.updateWebSecurityScannerSettings`

- Versions: v1beta2
- `PATCH https://securitycenter.googleapis.com/v1beta2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: `WebSecurityScannerSettings`; Response: `WebSecurityScannerSettings`

### `securitycenter.projects.virtualMachineThreatDetectionSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `VirtualMachineThreatDetectionSettings`

### `securitycenter.projects.webSecurityScannerSettings.calculate`

- Versions: v1beta2
- `GET https://securitycenter.googleapis.com/v1beta2/{+name}:calculate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/securitycenter`
- Request: —; Response: `WebSecurityScannerSettings`

### Example request

Generated from the Discovery entry of `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.listDescendant` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/securityHealthAnalyticsSettings/customModules:listDescendant HTTP/1.1
Host: securitycenter.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.listDescendant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListDescendantSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.securityHealthAnalyticsSettings.customModules.simulate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |

### `securitycenter.organizations.securityHealthAnalyticsSettings.effectiveCustomModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings/effectiveCustomModules/{effectiveCustomModulesId}`. |

### `securitycenter.organizations.securityHealthAnalyticsSettings.effectiveCustomModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEffectiveSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.simulations.attackExposureResults.attackPaths.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}/attackExposureResults/{attackExposureResultsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAttackPathsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.simulations.attackExposureResults.valuedResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}/attackExposureResults/{attackExposureResultsId}`. |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListValuedResourcesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.simulations.attackPaths.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAttackPathsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.simulations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}`. |

### `securitycenter.organizations.simulations.valuedResources.attackPaths.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}/valuedResources/{valuedResourcesId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAttackPathsResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.simulations.valuedResources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}/valuedResources/{valuedResourcesId}`. |

### `securitycenter.organizations.simulations.valuedResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/simulations/{simulationsId}`. |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListValuedResourcesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.sources.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `securitycenter.organizations.sources.findings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |
| `findingId` | query | string | no | — |

### `securitycenter.organizations.sources.findings.externalSystems.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}/findings/{findingsId}/externalSystems/{externalSystemsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.sources.findings.group` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |

### `securitycenter.organizations.sources.findings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |
| `compareDuration` | query | string (google-duration) | no | — Only in v1 (not in v1beta1). Deprecated (`deprecated: true` in the v1 Discovery document). |
| `fieldMask` | query | string (google-fieldmask) | no | — |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListFindingsResponse`); pass its value as `pageToken`. |
| `readTime` | query | string (google-datetime) | no | — Deprecated in v1 only (`deprecated: true` in the v1 Discovery document, not in the v1beta1 one). |

### `securitycenter.organizations.sources.findings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}/findings/{findingsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.sources.findings.setMute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}/findings/{findingsId}`. |

### `securitycenter.organizations.sources.findings.setState` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}/findings/{findingsId}`. |

### `securitycenter.organizations.sources.findings.updateSecurityMarks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}/findings/{findingsId}/securityMarks`. |
| `startTime` | query | string (google-datetime) | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.sources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |

### `securitycenter.organizations.sources.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |

### `securitycenter.organizations.sources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListSourcesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.sources.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.sources.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |

### `securitycenter.organizations.sources.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/sources/{sourcesId}`. |

### `securitycenter.organizations.updateContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/containerThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.updateEventThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/eventThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.updateOrganizationSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/organizationSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.updateRapidVulnerabilityDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/rapidVulnerabilityDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.updateSecurityHealthAnalyticsSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityHealthAnalyticsSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.updateVirtualMachineThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/virtualMachineThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.updateWebSecurityScannerSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/webSecurityScannerSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.organizations.valuedResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListValuedResourcesResponse`); pass its value as `pageToken`. |

### `securitycenter.organizations.virtualMachineThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/virtualMachineThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.organizations.webSecurityScannerSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `organizations/{organizationsId}/webSecurityScannerSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.projects.assets.group` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `securitycenter.projects.assets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `compareDuration` | query | string (google-duration) | no | — |
| `fieldMask` | query | string (google-fieldmask) | no | — |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListAssetsResponse`); pass its value as `pageToken`. |
| `readTime` | query | string (google-datetime) | no | — |

### `securitycenter.projects.assets.updateSecurityMarks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/assets/{assetsId}/securityMarks`. |
| `startTime` | query | string (google-datetime) | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.bigQueryExports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `bigQueryExportId` | query | string | no | — |

### `securitycenter.projects.bigQueryExports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/bigQueryExports/{bigQueryExportsId}`. |

### `securitycenter.projects.bigQueryExports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/bigQueryExports/{bigQueryExportsId}`. |

### `securitycenter.projects.bigQueryExports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListBigQueryExportsResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.bigQueryExports.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/bigQueryExports/{bigQueryExportsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.containerThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/containerThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.projects.eventThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.projects.eventThreatDetectionSettings.customModules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |

### `securitycenter.projects.eventThreatDetectionSettings.customModules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |

### `securitycenter.projects.eventThreatDetectionSettings.customModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |

### `securitycenter.projects.eventThreatDetectionSettings.customModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.eventThreatDetectionSettings.customModules.listDescendant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListDescendantEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.eventThreatDetectionSettings.customModules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings/customModules/{customModulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.eventThreatDetectionSettings.effectiveCustomModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings/effectiveCustomModules/{effectiveCustomModulesId}`. |

### `securitycenter.projects.eventThreatDetectionSettings.effectiveCustomModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEffectiveEventThreatDetectionCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.eventThreatDetectionSettings.validateCustomModule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |

### `securitycenter.projects.findings.bulkMute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `securitycenter.projects.getContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/containerThreatDetectionSettings`. |

### `securitycenter.projects.getEventThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |

### `securitycenter.projects.getRapidVulnerabilityDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/rapidVulnerabilityDetectionSettings`. |

### `securitycenter.projects.getSecurityCenterSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityCenterSettings`. |

### `securitycenter.projects.getSecurityHealthAnalyticsSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |

### `securitycenter.projects.getVirtualMachineThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/virtualMachineThreatDetectionSettings`. |

### `securitycenter.projects.getWebSecurityScannerSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/webSecurityScannerSettings`. |

### `securitycenter.projects.locations.clusters.containerThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/containerThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.projects.locations.clusters.getContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/containerThreatDetectionSettings`. |

### `securitycenter.projects.locations.clusters.updateContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/containerThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.locations.muteConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.projects.locations.muteConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.projects.locations.muteConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/muteConfigs/{muteConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.muteConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `muteConfigId` | query | string | no | — |

### `securitycenter.projects.muteConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.projects.muteConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/muteConfigs/{muteConfigsId}`. |

### `securitycenter.projects.muteConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListMuteConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.muteConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/muteConfigs/{muteConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.notificationConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `configId` | query | string | no | — |

### `securitycenter.projects.notificationConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/notificationConfigs/{notificationConfigsId}`. |

### `securitycenter.projects.notificationConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/notificationConfigs/{notificationConfigsId}`. |

### `securitycenter.projects.notificationConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListNotificationConfigsResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.notificationConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/notificationConfigs/{notificationConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.rapidVulnerabilityDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/rapidVulnerabilityDetectionSettings`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.listDescendant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListDescendantSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings/customModules/{customModulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.securityHealthAnalyticsSettings.customModules.simulate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.effectiveCustomModules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings/effectiveCustomModules/{effectiveCustomModulesId}`. |

### `securitycenter.projects.securityHealthAnalyticsSettings.effectiveCustomModules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListEffectiveSecurityHealthAnalyticsCustomModulesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.sources.findings.externalSystems.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}/findings/{findingsId}/externalSystems/{externalSystemsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.sources.findings.group` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}`. |

### `securitycenter.projects.sources.findings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}`. |
| `compareDuration` | query | string (google-duration) | no | — Deprecated (`deprecated: true` in the Discovery document). |
| `fieldMask` | query | string (google-fieldmask) | no | — |
| `filter` | query | string | no | — |
| `orderBy` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListFindingsResponse`); pass its value as `pageToken`. |
| `readTime` | query | string (google-datetime) | no | — Deprecated (`deprecated: true` in the Discovery document). |

### `securitycenter.projects.sources.findings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}/findings/{findingsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.sources.findings.setMute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}/findings/{findingsId}`. |

### `securitycenter.projects.sources.findings.setState` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}/findings/{findingsId}`. |

### `securitycenter.projects.sources.findings.updateSecurityMarks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/sources/{sourcesId}/findings/{findingsId}/securityMarks`. |
| `startTime` | query | string (google-datetime) | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.sources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`ListSourcesResponse`); pass its value as `pageToken`. |

### `securitycenter.projects.updateContainerThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/containerThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.updateEventThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/eventThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.updateRapidVulnerabilityDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/rapidVulnerabilityDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.updateSecurityHealthAnalyticsSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/securityHealthAnalyticsSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.updateVirtualMachineThreatDetectionSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/virtualMachineThreatDetectionSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.updateWebSecurityScannerSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/webSecurityScannerSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `securitycenter.projects.virtualMachineThreatDetectionSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/virtualMachineThreatDetectionSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

### `securitycenter.projects.webSecurityScannerSettings.calculate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/webSecurityScannerSettings`. |
| `showEligibleModulesOnly` | query | boolean | no | — |

## Notes

- Generated from the Discovery document(s) v1, v1beta2, v1beta1 of `securitycenter` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/securitycenter.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261110) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/securitycenter.v1.json, v1beta2 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/securitycenter.v1beta2.json, v1beta1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/securitycenter.v1beta1.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/securitycenter/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `securitycenter.organizations.updateOrganizationSettings`, `securitycenter.projects.assets.group`, `securitycenter.projects.assets.list`. Avoid them in new code.
- Regional endpoints: the Discovery documents (`securitycenter` v1 revision 20261110, v1beta2 revision 20261202, v1beta1 revision 20261202) each list 3 endpoints of the form `https://securitycenter.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `eu`, `me-central2`, `us`. The method URLs above use the global host `https://securitycenter.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://securitycenter.me-central2.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 22 methods (`securitycenter.organizations.securityHealthAnalyticsSettings.customModules.listDescendant` … `securitycenter.projects.sources.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://securitycenter.googleapis.com/$discovery/rest?version=v1, https://securitycenter.googleapis.com/$discovery/rest?version=v1beta2, https://securitycenter.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
