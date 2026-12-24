---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API REST API (discoveryengine) (part 1/4)

## Signature / Usage

Base URL: `https://discoveryengine.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.distributeLicenseConfig`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+billingAccountLicenseConfig}:distributeLicenseConfig`
- Distributes a LicenseConfig from billing account level to project level.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DistributeLicenseConfigRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1distributelicenseconfigrequest), [`GoogleCloudDiscoveryengineV1betaDistributeLicenseConfigRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadistributelicenseconfigrequest), [`GoogleCloudDiscoveryengineV1alphaDistributeLicenseConfigRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadistributelicenseconfigrequest); Response: [`GoogleCloudDiscoveryengineV1DistributeLicenseConfigResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1distributelicenseconfigresponse), [`GoogleCloudDiscoveryengineV1betaDistributeLicenseConfigResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadistributelicenseconfigresponse), [`GoogleCloudDiscoveryengineV1alphaDistributeLicenseConfigResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadistributelicenseconfigresponse)

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a BillingAccountLicenseConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaBillingAccountLicenseConfig`

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/billingAccountLicenseConfigs`
- Lists all BillingAccountLicenseConfigs for a given billing account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListBillingAccountLicenseConfigsResponse`

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.retractLicenseConfig`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+billingAccountLicenseConfig}:retractLicenseConfig`
- This method is called from the billing account side to retract the LicenseConfig from the given project back to the billing account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RetractLicenseConfigRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1retractlicenseconfigrequest), [`GoogleCloudDiscoveryengineV1betaRetractLicenseConfigRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaretractlicenseconfigrequest), [`GoogleCloudDiscoveryengineV1alphaRetractLicenseConfigRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharetractlicenseconfigrequest); Response: [`GoogleCloudDiscoveryengineV1RetractLicenseConfigResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1retractlicenseconfigresponse), [`GoogleCloudDiscoveryengineV1betaRetractLicenseConfigResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaretractlicenseconfigresponse), [`GoogleCloudDiscoveryengineV1alphaRetractLicenseConfigResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharetractlicenseconfigresponse)

### `discoveryengine.projects.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a Project. Returns NOT_FOUND when the project is not yet created.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaProject`

### `discoveryengine.projects.locations.authorizations.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/authorizations`
- Creates an Authorization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAuthorization`; Response: `GoogleCloudDiscoveryengineV1alphaAuthorization`

### `discoveryengine.projects.locations.authorizations.delete`

- Versions: v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Deletes an Authorization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.authorizations.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets an Authorization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaAuthorization`

### `discoveryengine.projects.locations.authorizations.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/authorizations`
- Lists all Authorizations in the location that `parent` names (`projects/{project}/locations/{location}`, from the path pattern). (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListAuthorizationsResponse`

### `discoveryengine.projects.locations.authorizations.patch`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates an Authorization
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAuthorization`; Response: `GoogleCloudDiscoveryengineV1alphaAuthorization`

### `discoveryengine.projects.locations.cmekConfigs.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- De-provisions a CmekConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.cmekConfigs.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the CmekConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1CmekConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1cmekconfig), [`GoogleCloudDiscoveryengineV1betaCmekConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacmekconfig), [`GoogleCloudDiscoveryengineV1alphaCmekConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacmekconfig)

### `discoveryengine.projects.locations.cmekConfigs.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/cmekConfigs`
- Lists all the CmekConfigs with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListCmekConfigsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listcmekconfigsresponse), [`GoogleCloudDiscoveryengineV1betaListCmekConfigsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistcmekconfigsresponse), [`GoogleCloudDiscoveryengineV1alphaListCmekConfigsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistcmekconfigsresponse)

### `discoveryengine.projects.locations.cmekConfigs.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Provisions a CMEK key for use in a location of a customer's project. This method will also conduct location validation on the provided cmekConfig to make sure the key is valid and can be used in the selected location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1CmekConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1cmekconfig), [`GoogleCloudDiscoveryengineV1betaCmekConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacmekconfig), [`GoogleCloudDiscoveryengineV1alphaCmekConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacmekconfig); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataConnector.acquireAccessToken`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:acquireAccessToken`
- Uses the per-user refresh token minted with AcquireAndStoreRefreshToken to generate and return a new access token and its details. Takes the access token from cache if available. Rotates the stored refresh token if needed. Uses the end user identity to return the user specific access token. Does \*not\* return the credentials configured by the administrator. Used by action execution and UI.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAcquireAccessTokenRequest`; Response: `GoogleCloudDiscoveryengineV1alphaAcquireAccessTokenResponse`

### `discoveryengine.projects.locations.collections.dataConnector.checkRefreshToken`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}:checkRefreshToken`
- Deprecated: Checks the existence of a refresh token for the EUC user for a given connection and returns its details. Use AcquireAccessToken instead and then check the validity of the returned token by asking the 3rd party system. There's no way to know for sure if a refresh token is valid without asking the 3rd party system.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCheckRefreshTokenResponse`

### `discoveryengine.projects.locations.collections.dataConnector.connectorRuns.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/connectorRuns`
- Lists the ConnectorRuns of a DataConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListConnectorRunsResponse`

### `discoveryengine.projects.locations.collections.dataConnector.getConnectorSecret`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}:getConnectorSecret`
- Get the secret for the associated connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaGetConnectorSecretResponse`

### `discoveryengine.projects.locations.collections.dataConnector.invokeConnectorMcp`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:invokeConnectorMcp`
- Makes a call to an MCP connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaInvokeConnectorMcpRequest`; Response: `GoogleCloudDiscoveryengineV1alphaInvokeConnectorMcpResponse`

### `discoveryengine.projects.locations.collections.dataConnector.mcp`

- Versions: v1, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}/mcp`
- ServeMcpDeleteRequest serves a MCP DELETE request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `discoveryengine.projects.locations.collections.dataConnector.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataConnector.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataConnector.startConnectorRun`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}:startConnectorRun`
- Starts an immediate synchronization process for a DataConnector. Third Party Connector Users must specify which entities should be synced. FHIR Connectors must provide a timestamp to indicate the point in time from which data should be synced.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaStartConnectorRunRequest`; Response: `GoogleCloudDiscoveryengineV1alphaConnectorRun`

### `discoveryengine.projects.locations.collections.dataStores.addPatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:addPatientFilter`
- Adds a group of patient IDs as a patient filter for the data store. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. The filter group must be a FHIR resource name of type Group, and the filter will be constructed from the direct members of the group which are Patient resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAddPatientFilterRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.branches.batchGetDocumentsMetadata`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/batchGetDocumentsMetadata`
- Gets index freshness metadata for Documents. Supported for website search only.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1batchgetdocumentsmetadataresponse), [`GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betabatchgetdocumentsmetadataresponse), [`GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphabatchgetdocumentsmetadataresponse)

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.chunks.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a single Chunk: the chunk that `name` names (`projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}/chunks/{chunk}`, from the path pattern), not the whole Document. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaChunk`

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.chunks.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/chunks`
- Gets a list of Chunks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListChunksResponse`

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/documents`
- Creates a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument); Response: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument)

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument)

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.getProcessedDocument`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}:getProcessedDocument`
- Gets the parsed layout information for a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaProcessedDocument`

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/documents:import`
- Bulk import of multiple Documents. Request processing may be synchronous. Non-existing items are created. Note: It is possible for a subset of the Documents to be successfully updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportDocumentsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importdocumentsrequest), [`GoogleCloudDiscoveryengineV1betaImportDocumentsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportdocumentsrequest), [`GoogleCloudDiscoveryengineV1alphaImportDocumentsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportdocumentsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/documents`
- Gets a list of Documents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListDocumentsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listdocumentsresponse), [`GoogleCloudDiscoveryengineV1betaListDocumentsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistdocumentsresponse), [`GoogleCloudDiscoveryengineV1alphaListDocumentsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistdocumentsresponse)

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument); Response: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument)

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/documents:purge`
- Permanently deletes all selected Documents in a branch. This process is asynchronous. Depending on the number of Documents to be deleted, this operation can take hours to complete. Before the delete operation completes, some Documents might still be returned by DocumentService.GetDocument or DocumentService.ListDocuments. With PurgeDocumentsRequest.force set to false, the result lists only a sample: `purgeSample` in `PurgeDocumentsResponse` holds at most 100 names, chosen at random, so do not judge the scope of the deletion from it alone (corrected; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeDocumentsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgedocumentsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgedocumentsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgedocumentsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.branches.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Retrieves a Branch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaBranch`

### `discoveryengine.projects.locations.collections.dataStores.branches.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/branches`
- Lists all Branchs under the specified parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListBranchesResponse`

### `discoveryengine.projects.locations.collections.dataStores.branches.operations.cancel`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.dataStores.branches.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.branches.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataStores.completeQuery`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+dataStore}:completeQuery`
- Completes the specified user input with keyword suggestions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1CompleteQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1completequeryresponse), [`GoogleCloudDiscoveryengineV1betaCompleteQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacompletequeryresponse), [`GoogleCloudDiscoveryengineV1alphaCompleteQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacompletequeryresponse)

### `discoveryengine.projects.locations.collections.dataStores.completionConfig.completeQuery`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+completionConfig}:completeQuery`
- Completes the user input with advanced keyword suggestions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud_search.query`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1advancedcompletequeryrequest), [`GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaadvancedcompletequeryrequest), [`GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaadvancedcompletequeryrequest); Response: [`GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1advancedcompletequeryresponse), [`GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaadvancedcompletequeryresponse), [`GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaadvancedcompletequeryresponse)

### `discoveryengine.projects.locations.collections.dataStores.completionSuggestions.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/completionSuggestions:import`
- Imports CompletionSuggestions for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importcompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportcompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaimportcompletionsuggestionsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.completionSuggestions.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/completionSuggestions:purge`
- Permanently deletes all CompletionSuggestions for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgecompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeCompletionSuggestionsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgecompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgecompletionsuggestionsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.controls.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/controls`
- Creates a Control. By default 1000 controls are allowed for a data store. A request can be submitted to adjust this limit. If the Control to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol); Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.collections.dataStores.controls.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Control. If the Control to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.dataStores.controls.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Control.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.collections.dataStores.controls.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/controls`
- Lists all Controls by their parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListControlsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listcontrolsresponse), [`GoogleCloudDiscoveryengineV1betaListControlsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistcontrolsresponse), [`GoogleCloudDiscoveryengineV1alphaListControlsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistcontrolsresponse)

### `discoveryengine.projects.locations.collections.dataStores.controls.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Control. Control action type cannot be changed. If the Control to update does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol); Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.collections.dataStores.conversations.converse`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:converse`
- Converses a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ConverseConversationRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1converseconversationrequest), [`GoogleCloudDiscoveryengineV1betaConverseConversationRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconverseconversationrequest), [`GoogleCloudDiscoveryengineV1alphaConverseConversationRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconverseconversationrequest); Response: [`GoogleCloudDiscoveryengineV1ConverseConversationResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1converseconversationresponse), [`GoogleCloudDiscoveryengineV1betaConverseConversationResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconverseconversationresponse), [`GoogleCloudDiscoveryengineV1alphaConverseConversationResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconverseconversationresponse)

### `discoveryengine.projects.locations.collections.dataStores.conversations.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/conversations`
- Creates a Conversation. If the Conversation to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation); Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.collections.dataStores.conversations.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Conversation. If the Conversation to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.dataStores.conversations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.collections.dataStores.conversations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/conversations`
- Lists all Conversations by their parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListConversationsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listconversationsresponse), [`GoogleCloudDiscoveryengineV1betaListConversationsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistconversationsresponse), [`GoogleCloudDiscoveryengineV1alphaListConversationsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistconversationsresponse)

### `discoveryengine.projects.locations.collections.dataStores.conversations.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Conversation. If the Conversation to update does not exist, a NOT_FOUND error is returned. A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation); Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.collections.dataStores.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/dataStores`
- Creates a DataStore. DataStore is for storing Documents. To serve these documents for Search, or Recommendation use case, an Engine needs to be created separately.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `languageInfo` (v1beta, v1alpha only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `iconUri`, `idpConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send them in a request body).

### `discoveryengine.projects.locations.collections.dataStores.customModels.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+dataStore}/customModels`
- Gets a list of all the custom models.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListCustomModelsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listcustommodelsresponse), [`GoogleCloudDiscoveryengineV1betaListCustomModelsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistcustommodelsresponse), [`GoogleCloudDiscoveryengineV1alphaListCustomModelsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistcustommodelsresponse)

### `discoveryengine.projects.locations.collections.dataStores.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.deletePatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:deletePatientFilter`
- Deletes the entire patient filter for the data store. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. This method will fail if the data store does not have a patient filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaDeletePatientFiltersRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore)

### `discoveryengine.projects.locations.collections.dataStores.getCompletionConfig`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a CompletionConfig
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

### `discoveryengine.projects.locations.collections.dataStores.getDocumentProcessingConfig`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a DocumentProcessingConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`

### `discoveryengine.projects.locations.collections.dataStores.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM access control policy for a DataStore. A `NOT_FOUND` error is returned if the resource does not exist. An empty policy is returned if the resource exists but does not have a policy set on it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.collections.dataStores.getSiteSearchEngine`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the SiteSearchEngine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1SiteSearchEngine` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1sitesearchengine), [`GoogleCloudDiscoveryengineV1betaSiteSearchEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasitesearchengine), [`GoogleCloudDiscoveryengineV1alphaSiteSearchEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasitesearchengine)

### `discoveryengine.projects.locations.collections.dataStores.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/dataStores`
- Lists all the DataStores associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListDataStoresResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listdatastoresresponse), [`GoogleCloudDiscoveryengineV1betaListDataStoresResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistdatastoresresponse), [`GoogleCloudDiscoveryengineV1alphaListDataStoresResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistdatastoresresponse)

### `discoveryengine.projects.locations.collections.dataStores.models.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.models.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataStores.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataStores.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a DataStore
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore); Response: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore)
- Request body fields that not every version has (Discovery documents): `languageInfo` (v1beta, v1alpha only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `iconUri`, `idpConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send them in a request body).

### `discoveryengine.projects.locations.collections.dataStores.removePatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:removePatientFilter`
- Removes a group of patient IDs from the patient filter for the data store. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. This method will fail if the data store does not have a patient filter. The filter group must be a FHIR resource name of type Group, and the list of patient IDs to remove will be constructed from the direct members of the group which are Patient resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaRemovePatientFilterRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.replacePatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:replacePatientFilter`
- Replaces the patient filter for the data store. This method is essentially a combination of DeletePatientFilters and AddPatientFilter. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. This method will fail if the data store does not have a patient filter. The filter group must be a FHIR resource name of type Group, and the new filter will be constructed from the direct members of the group which are Patient resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaReplacePatientFilterRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.schemas.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/schemas`
- Creates a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Schema` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1schema), [`GoogleCloudDiscoveryengineV1betaSchema` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaschema), [`GoogleCloudDiscoveryengineV1alphaSchema` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaschema); Response: `GoogleLongrunningOperation`
- Output-only response field that not every version has (Discovery documents): `fieldConfigs` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.collections.dataStores.schemas.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.schemas.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Schema` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1schema), [`GoogleCloudDiscoveryengineV1betaSchema` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaschema), [`GoogleCloudDiscoveryengineV1alphaSchema` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaschema)

### `discoveryengine.projects.locations.collections.dataStores.schemas.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/schemas`
- Gets a list of Schemas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListSchemasResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listschemasresponse), [`GoogleCloudDiscoveryengineV1betaListSchemasResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistschemasresponse), [`GoogleCloudDiscoveryengineV1alphaListSchemasResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistschemasresponse)

### `discoveryengine.projects.locations.collections.dataStores.schemas.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.schemas.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataStores.schemas.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Schema` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1schema), [`GoogleCloudDiscoveryengineV1betaSchema` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaschema), [`GoogleCloudDiscoveryengineV1alphaSchema` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaschema); Response: `GoogleLongrunningOperation`
- Output-only response field that not every version has (Discovery documents): `fieldConfigs` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.answer`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:answer`
- Answer query method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AnswerQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryrequest), [`GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryrequest), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryrequest); Response: [`GoogleCloudDiscoveryengineV1AnswerQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryresponse), [`GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryresponse), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryresponse)

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/servingConfigs`
- Creates a ServingConfig. Note: The Google Cloud console works only with the default serving config. Additional ServingConfigs can be created and managed only via the API. A maximum of 100 ServingConfigs are allowed in an Engine, otherwise a RESOURCE_EXHAUSTED error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig); Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `guidedSearchSpec` (v1alpha only); `embeddingConfig`, `personalizationSpec` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a ServingConfig. Returns a NOT_FOUND error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a ServingConfig. Returns a NotFound error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/servingConfigs`
- Lists all ServingConfigs linked to this dataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListServingConfigsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listservingconfigsresponse), [`GoogleCloudDiscoveryengineV1betaListServingConfigsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistservingconfigsresponse), [`GoogleCloudDiscoveryengineV1alphaListServingConfigsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistservingconfigsresponse)

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a ServingConfig. Returns a NOT_FOUND error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig); Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `guidedSearchSpec` (v1alpha only); `embeddingConfig`, `personalizationSpec` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.recommend`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:recommend`
- Makes a recommendation, which requires a contextual user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RecommendRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recommendrequest), [`GoogleCloudDiscoveryengineV1betaRecommendRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecommendrequest), [`GoogleCloudDiscoveryengineV1alphaRecommendRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecommendrequest); Response: [`GoogleCloudDiscoveryengineV1RecommendResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recommendresponse), [`GoogleCloudDiscoveryengineV1betaRecommendResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecommendresponse), [`GoogleCloudDiscoveryengineV1alphaRecommendResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecommendresponse)

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.search`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:search`
- Performs a search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchrequest), [`GoogleCloudDiscoveryengineV1betaSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchrequest), [`GoogleCloudDiscoveryengineV1alphaSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchrequest); Response: [`GoogleCloudDiscoveryengineV1SearchResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchresponse), [`GoogleCloudDiscoveryengineV1betaSearchResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchresponse), [`GoogleCloudDiscoveryengineV1alphaSearchResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `useLatestData` (v1alpha only); `embeddingSpec`, `personalizationSpec`, `regionCode`, `servingConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.searchLite`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:searchLite`
- Performs a search. Similar to the SearchService.Search method, but a lite version that allows API key for authentication, where OAuth and IAM checks are not required. Only public website search is supported by this method. If data stores and engines not associated with public website search are specified, a `FAILED_PRECONDITION` error is returned. This method can be used for easy onboarding without having to implement an authentication backend. However, it is strongly recommended to use SearchService.Search instead with required OAuth and IAM checks to provide better data security. With an API key, send it in the `X-Goog-Api-Key` header (or the `key` query parameter); the OAuth scopes listed below apply to OAuth calls (added; see Notes and `search-query-results/preview-search-results.md`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchrequest), [`GoogleCloudDiscoveryengineV1betaSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchrequest), [`GoogleCloudDiscoveryengineV1alphaSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchrequest); Response: [`GoogleCloudDiscoveryengineV1SearchResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchresponse), [`GoogleCloudDiscoveryengineV1betaSearchResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchresponse), [`GoogleCloudDiscoveryengineV1alphaSearchResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `useLatestData` (v1alpha only); `embeddingSpec`, `personalizationSpec`, `regionCode`, `servingConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.streamAnswer`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:streamAnswer`
- Answer query method (streaming). It takes one AnswerQueryRequest and returns multiple AnswerQueryResponse messages in a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AnswerQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryrequest), [`GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryrequest), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryrequest); Response: [`GoogleCloudDiscoveryengineV1AnswerQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryresponse), [`GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryresponse), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryresponse)

### `discoveryengine.projects.locations.collections.dataStores.sessions.answers.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Answer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Answer` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answer), [`GoogleCloudDiscoveryengineV1betaAnswer` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswer), [`GoogleCloudDiscoveryengineV1alphaAnswer` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaanswer)

### `discoveryengine.projects.locations.collections.dataStores.sessions.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/sessions`
- Creates a Session. If the Session to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession); Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.collections.dataStores.sessions.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Session. If the Session to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.dataStores.sessions.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.collections.dataStores.sessions.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/sessions`
- Lists all Sessions by their parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListSessionsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listsessionsresponse), [`GoogleCloudDiscoveryengineV1betaListSessionsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistsessionsresponse), [`GoogleCloudDiscoveryengineV1alphaListSessionsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistsessionsresponse)

### `discoveryengine.projects.locations.collections.dataStores.sessions.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Session. If the Session to update does not exist, a NOT_FOUND error is returned. A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession); Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.collections.dataStores.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM access control policy for a DataStore. A `NOT_FOUND` error is returned if the resource does not exist. \*\*Important:\*\* When setting a policy directly on a DataStore resource, the only recommended roles in the bindings are: `roles/discoveryengine.admin` `roles/discoveryengine.agentspaceAdmin` `roles/discoveryengine.viewer` `roles/discoveryengine.agentspaceViewer` `roles/discoveryengine.user` `roles/discoveryengine.agentspaceUser` Attempting to grant any other role will result in a warning in logging. The `policy` sent replaces the whole existing policy: get it first with the matching `getIamPolicy` and `options.requestedPolicyVersion=3`, keep every binding to retain with its `condition`, and send `version: 3` and the `etag` from that response (added; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.batchVerifyTargetSites`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}:batchVerifyTargetSites`
- Verify target sites' ownership and validity. This API sends all the target sites under site search engine for verification.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1BatchVerifyTargetSitesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1batchverifytargetsitesrequest), [`GoogleCloudDiscoveryengineV1betaBatchVerifyTargetSitesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betabatchverifytargetsitesrequest), [`GoogleCloudDiscoveryengineV1alphaBatchVerifyTargetSitesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphabatchverifytargetsitesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.disableAdvancedSiteSearch`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:disableAdvancedSiteSearch`
- Downgrade from advanced site search to basic site search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DisableAdvancedSiteSearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1disableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1betaDisableAdvancedSiteSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadisableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1alphaDisableAdvancedSiteSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadisableadvancedsitesearchrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.enableAdvancedSiteSearch`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:enableAdvancedSiteSearch`
- Upgrade from basic site search to advanced site search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1EnableAdvancedSiteSearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1enableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1betaEnableAdvancedSiteSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaenableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1alphaEnableAdvancedSiteSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaenableadvancedsitesearchrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.fetchDomainVerificationStatus`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:fetchDomainVerificationStatus`
- Returns list of target sites with its domain verification status. This method can only be called under data store with BASIC_SITE_SEARCH state at the moment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1FetchDomainVerificationStatusResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1fetchdomainverificationstatusresponse), [`GoogleCloudDiscoveryengineV1betaFetchDomainVerificationStatusResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betafetchdomainverificationstatusresponse), [`GoogleCloudDiscoveryengineV1alphaFetchDomainVerificationStatusResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphafetchdomainverificationstatusresponse)

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.getUriPatternDocumentData`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+siteSearchEngine}:getUriPatternDocumentData`
- Gets the URI Pattern to Document data mapping for an Advanced Site Search DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaGetUriPatternDocumentDataResponse`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.recrawlUris`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:recrawlUris`
- Request on-demand recrawl for a list of URIs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RecrawlUrisRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recrawlurisrequest), [`GoogleCloudDiscoveryengineV1betaRecrawlUrisRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecrawlurisrequest), [`GoogleCloudDiscoveryengineV1alphaRecrawlUrisRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecrawlurisrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.setUriPatternDocumentData`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+siteSearchEngine}:setUriPatternDocumentData`
- Sets the URI Pattern to Document data mapping for an Advanced Site Search DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaSetUriPatternDocumentDataRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.sitemaps.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/sitemaps`
- Creates a Sitemap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Sitemap` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1sitemap), [`GoogleCloudDiscoveryengineV1betaSitemap` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasitemap), [`GoogleCloudDiscoveryengineV1alphaSitemap` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasitemap); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.sitemaps.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Sitemap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.sitemaps.fetch`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/sitemaps:fetch`
- Fetch Sitemaps in a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1FetchSitemapsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1fetchsitemapsresponse), [`GoogleCloudDiscoveryengineV1betaFetchSitemapsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betafetchsitemapsresponse), [`GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphafetchsitemapsresponse)

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.batchCreate`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/targetSites:batchCreate`
- Creates TargetSite in a batch.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://discoveryengine.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites:batchCreate`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1BatchCreateTargetSitesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1batchcreatetargetsitesrequest), [`GoogleCloudDiscoveryengineV1betaBatchCreateTargetSitesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betabatchcreatetargetsitesrequest), [`GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSitesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphabatchcreatetargetsitesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/targetSites`
- Creates a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1TargetSite` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1targetsite), [`GoogleCloudDiscoveryengineV1betaTargetSite` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatargetsite), [`GoogleCloudDiscoveryengineV1alphaTargetSite` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatargetsite); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1TargetSite` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1targetsite), [`GoogleCloudDiscoveryengineV1betaTargetSite` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatargetsite), [`GoogleCloudDiscoveryengineV1alphaTargetSite` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatargetsite)

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/targetSites`
- Gets a list of TargetSites.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListTargetSitesResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listtargetsitesresponse), [`GoogleCloudDiscoveryengineV1betaListTargetSitesResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalisttargetsitesresponse), [`GoogleCloudDiscoveryengineV1alphaListTargetSitesResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalisttargetsitesresponse)

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1TargetSite` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1targetsite), [`GoogleCloudDiscoveryengineV1betaTargetSite` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatargetsite), [`GoogleCloudDiscoveryengineV1alphaTargetSite` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatargetsite); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.suggestionDenyListEntries.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/suggestionDenyListEntries:import`
- Imports all SuggestionDenyListEntry for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importsuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportsuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportsuggestiondenylistentriesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.suggestionDenyListEntries.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/suggestionDenyListEntries:purge`
- Permanently deletes all SuggestionDenyListEntry for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgesuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgesuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgesuggestiondenylistentriesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.trainCustomModel`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+dataStore}:trainCustomModel`
- Trains a custom model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1TrainCustomModelRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1traincustommodelrequest), [`GoogleCloudDiscoveryengineV1betaTrainCustomModelRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatraincustommodelrequest), [`GoogleCloudDiscoveryengineV1alphaTrainCustomModelRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatraincustommodelrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.updateCompletionConfig`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the CompletionConfigs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`; Response: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

### `discoveryengine.projects.locations.collections.dataStores.updateDocumentProcessingConfig`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the DocumentProcessingConfig. DocumentProcessingConfig is a singleton resource of DataStore. It's empty when DataStore is created. The first call to this method will set up DocumentProcessingConfig. The `update_mask` query parameter is not supported; if it is set the request returns an error. To update mutable fields, omit `update_mask` and send the full DocumentProcessingConfig as the request body. The entire resource is overwritten, so include all values you want to retain. For example, to update the layout parser, set DocumentProcessingConfig.default_parsing_config (or DocumentProcessingConfig.parsing_config_overrides) and omit `update_mask`. Some fields, such as DocumentProcessingConfig.chunking_config, are immutable and return an error if changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`; Response: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`

### `discoveryengine.projects.locations.collections.dataStores.userEvents.collect`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:collect`
- Writes a single user event from the browser. This uses a GET request to due to browser restriction of POST-ing to a third-party domain. This method is used only by the Discovery Engine API JavaScript pixel and Google Tag Manager. Users should not call this method directly. The JavaScript pixel authenticates this method with an API key, not with the OAuth scopes listed below (added; see Notes and `user-events-autocomplete/record-user-events.md`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `discoveryengine.projects.locations.collections.dataStores.userEvents.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:import`
- Bulk import of user events. Request processing might be synchronous. Events that already exist are skipped. Use this method for backfilling historical user events. Operation.response is of type ImportResponse. Note that it is possible for a subset of the items to be successfully inserted. Operation.metadata is of type ImportMetadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportUserEventsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importusereventsrequest), [`GoogleCloudDiscoveryengineV1betaImportUserEventsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportusereventsrequest), [`GoogleCloudDiscoveryengineV1alphaImportUserEventsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportusereventsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.userEvents.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:purge`
- Deletes permanently all user events specified by the filter provided. Depending on the number of events specified by the filter, this operation could take hours or days to complete. The deletion cannot be undone, and no `userEvents.list` method exists to test the filter first: before the call, confirm the project, the data store in `parent` and the time range in `filter` (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeUserEventsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgeusereventsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeUserEventsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgeusereventsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeUserEventsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgeusereventsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.dataStores.userEvents.write`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:write`
- Writes a single user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1UserEvent` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userevent), [`GoogleCloudDiscoveryengineV1betaUserEvent` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserevent), [`GoogleCloudDiscoveryengineV1alphaUserEvent` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserevent); Response: [`GoogleCloudDiscoveryengineV1UserEvent` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userevent), [`GoogleCloudDiscoveryengineV1betaUserEvent` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserevent), [`GoogleCloudDiscoveryengineV1alphaUserEvent` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserevent)

### Example request

Generated from the Discovery entry of `discoveryengine.projects.locations.cmekConfigs.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. For a `us` or `eu` resource, send the request to `https://us-discoveryengine.googleapis.com` or `https://eu-discoveryengine.googleapis.com` (connect to that host and set `Host` to it) with `locations/us` or `locations/eu` in the path (Notes). `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/cmekConfigs/CMEK_CONFIG HTTP/1.1
Host: discoveryengine.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.distributeLicenseConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `billingAccountLicenseConfig` | path | string | yes | Required. Full resource name of BillingAccountLicenseConfig. Format: `billingAccounts/{billing_account}/billingAccountLicenseConfigs/{billing_account_license_config_id}`. |

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of BillingAccountLicenseConfig. Format: `billingAccounts/{billing_account}/billingAccountLicenseConfigs/{billing_account_license_config_id}`. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/billingAccountLicenseConfigs/{billingAccountLicenseConfigsId}`. |

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `billingAccounts/{billing_account}`. |
| `pageSize` | query | integer (int32) | no | Optional. Not supported. |
| `pageToken` | query | string | no | Optional. Not supported. |

### `discoveryengine.billingAccounts.billingAccountLicenseConfigs.retractLicenseConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `billingAccountLicenseConfig` | path | string | yes | Required. Full resource name of BillingAccountLicenseConfig. Format: `billingAccounts/{billing_account}/billingAccountLicenseConfigs/{billing_account_license_config_id}`. |

### `discoveryengine.projects.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of a Project, such as `projects/{project_id_or_number}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `discoveryengine.projects.locations.authorizations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}` |
| `authorizationId` | query | string | yes | Required. The ID to use for the authorization, which will become the final component of the resource name. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with a length limit of 63 characters. |

### `discoveryengine.projects.locations.authorizations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of Authorization. Format: `projects/{project}/locations/{location}/authorizations/{authorization}` If the caller does not have permission to delete the authorization, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the authorization to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizations/{authorizationsId}`. |

### `discoveryengine.projects.locations.authorizations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of Authorization. Format: `projects/{project}/locations/{location}/authorizations/{authorization}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizations/{authorizationsId}`. |

### `discoveryengine.projects.locations.authorizations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Maximum number of Authorizations to return. If unspecified, defaults to 100. The maximum allowed value is 1000; anything above that will be coerced down to 1000. |
| `pageToken` | query | string | no | A page token ListAuthorizationsResponse.next_page_token, received from a previous AuthorizationService.ListAuthorizations call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ListAuthorizations must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListAuthorizationsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.authorizations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the authorization. Format: `projects/{project}/locations/{location}/authorizations/{authorization}` It must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizations/{authorizationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. |

### `discoveryengine.projects.locations.cmekConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CmekConfig to delete, such as `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfigs/{cmekConfigsId}`. |

### `discoveryengine.projects.locations.cmekConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of CmekConfig, such as `projects/*/locations/*/cmekConfig` or `projects/*/locations/*/cmekConfigs/*`. If the caller does not have permission to access the CmekConfig, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfigs/{cmekConfigsId}`. In the text, `projects/*/locations/*/cmekConfig` (route of `discoveryengine.projects.locations.getCmekConfig`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.cmekConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name, such as `projects/{project}/locations/{location}`. If the caller does not have permission to list CmekConfigs under this location, regardless of whether or not a CmekConfig exists, a PERMISSION_DENIED error is returned. |

### `discoveryengine.projects.locations.cmekConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CmekConfig of the form `projects/{project}/locations/{location}/cmekConfig` or `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfigs/{cmekConfigsId}`. In the text, `projects/{project}/locations/{location}/cmekConfig` (route of `discoveryengine.projects.locations.updateCmekConfig`) names another route, not this method (see Notes). |
| `setDefault` | query | boolean | no | Set the following CmekConfig as the default to be used for child resources if one is not specified. |

### `discoveryengine.projects.locations.collections.dataConnector.acquireAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the connector for which a token is queried. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |

### `discoveryengine.projects.locations.collections.dataConnector.checkRefreshToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the connector for which a token is queried. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |

### `discoveryengine.projects.locations.collections.dataConnector.connectorRuns.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent DataConnector resource name, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataConnector`. If the caller does not have permission to list ConnectorRuns under this DataConnector, regardless of whether or not this DataConnector exists, a `PERMISSION_DENIED` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, defaults to 10. The maximum value is 50; values above 50 will be coerced to 50. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListConnectorRuns` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListConnectorRuns` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListConnectorRunsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataConnector.getConnectorSecret` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the associated data connector. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |

### `discoveryengine.projects.locations.collections.dataConnector.invokeConnectorMcp` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. DataConnector resource. The data connector used for making the MCP call. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |

### `discoveryengine.projects.locations.collections.dataConnector.mcp` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The DataConnector the MCP request is for. Format: `projects/{project}/locations/{location}/collections/{collection}/dataConnector`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |
| `httpBody.contentType` | query | string | no | The HTTP Content-Type header value specifying the content type of the body. |
| `httpBody.data` | query | string (byte) | no | The HTTP request/response body as raw binary. |
| `httpBody.extensions` | query | `repeated map<string, any>` | no | Application specific response metadata. Must be set in the first response for streaming APIs. |

### `discoveryengine.projects.locations.collections.dataConnector.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataConnector.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataConnector.startConnectorRun` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Connector name of the form `projects/{project}/locations/{location}/collections/{collection_id}/dataConnector` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |

### `discoveryengine.projects.locations.collections.dataStores.addPatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore already has a patient filter, an ALREADY_EXISTS error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.batchGetDocumentsMetadata` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |
| `matcher.fhirMatcher.fhirResources` | query | repeated string | conditional | Required. The FHIR resources to match by. Format: projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir/{resource_type}/{fhir_resource_id} |
| `matcher.urisMatcher.uris` | query | repeated string | no | The exact URIs to match by. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.chunks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Chunk, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}/chunks/{chunk}`. If the caller does not have permission to access the Chunk, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested Chunk does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}/chunks/{chunksId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.chunks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent document resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. If the caller does not have permission to list Chunks under this document, regardless of whether or not this document exists, a `PERMISSION_DENIED` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of Chunks to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token ListChunksResponse.next_page_token, received from a previous ChunkService.ListChunks call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ChunkService.ListChunks must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListChunksResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |
| `documentId` | query | string | yes | Required. The ID to use for the Document, which becomes the final component of the Document.name. If the caller does not have permission to create the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. This field must be unique among all Documents with the same parent. Otherwise, an `ALREADY_EXISTS` error is returned. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Document, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. If the caller does not have permission to delete the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the Document to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Document, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. If the caller does not have permission to access the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested Document does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.getProcessedDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Document, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. If the caller does not have permission to access the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested Document does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. |
| `imageId` | query | string | no | Optional. Specifies config for IMAGE_BYTES. |
| `processedDocumentFormat` | query | string enum | no | What format output should be. If unspecified, defaults to JSON. Values: `PROCESSED_DOCUMENT_FORMAT_UNSPECIFIED`, `JSON`. |
| `processedDocumentType` | query | string enum | yes | Required. What type of processing to return. Values: `PROCESSED_DOCUMENT_TYPE_UNSPECIFIED`, `PARSED_DOCUMENT`, `CHUNKED_DOCUMENT`, `IMAGE_CONVERTED_DOCUMENT`, `IMAGE_BYTES`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}`. Requires create/update permission. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}`. Use `default_branch` as the branch ID, to list documents under the default branch. If the caller does not have permission to list Documents under this branch, regardless of whether or not this branch exists, a `PERMISSION_DENIED` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of Documents to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 are set to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token ListDocumentsResponse.next_page_token, received from a previous DocumentService.ListDocuments call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to DocumentService.ListDocuments must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListDocumentsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the document. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. |
| `allowMissing` | query | boolean | no | If set to `true` and the Document is not found, a new Document is be created. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided imported 'document' to update. If not set, by default updates all fields. |

### `discoveryengine.projects.locations.collections.dataStores.branches.documents.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the branch to retrieve. "default_branch" can be used as a special branch_id, it returns the default branch that has been set for the document. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `view` | query | string enum | no | The view to apply to the returned Branch. Defaults to BranchView.BRANCH_VIEW_BASIC if unspecified. Values: `BRANCH_VIEW_UNSPECIFIED`, `BRANCH_VIEW_BASIC`, `BRANCH_VIEW_FULL`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `view` | query | string enum | no | The view to apply to the returned Branch. Defaults to BranchView.BRANCH_VIEW_BASIC if unspecified. Values: `BRANCH_VIEW_UNSPECIFIED`, `BRANCH_VIEW_BASIC`, `BRANCH_VIEW_FULL`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.branches.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. The parent data store resource name for which the completion is performed, such as `projects/*/locations/global/collections/default_collection/dataStores/default_data_store`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `includeTailSuggestions` | query | boolean | no | Indicates if tail suggestions should be returned if there are no suggestions that match the full query. Even if set to true, if there are suggestions that match the full query, those are returned and no tail suggestions are returned. |
| `query` | query | string | yes | Required. The typeahead input used to fetch suggestions. Maximum length is 128 characters. |
| `queryModel` | query | string | no | Specifies the autocomplete data model. This overrides any model specified in the Configuration > Autocomplete section of the Cloud console. Currently supported values: \* `document` - Using suggestions generated from user-imported documents. \* `search-history` - Using suggestions generated from the past history of SearchService.Search API calls. Do not use it when there is no traffic for Search API. \* `user-event` - Using suggestions generated from user-imported search events. \* `document-completable` - Using suggestions taken directly from user-imported document fields marked as completable. Default values: \* `document` is the default model for regular dataStores. \* `search-history` is the default model for site search dataStores. |
| `userPseudoId` | query | string | no | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.collections.dataStores.completionConfig.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `completionConfig` | path | string | yes | Required. The completion_config of the parent dataStore or engine resource name for which the completion is performed, such as `projects/*/locations/global/collections/default_collection/dataStores/*/completionConfig` `projects/*/locations/global/collections/default_collection/engines/*/completionConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/completionConfig`. In the text, `projects/*/locations/global/collections/default_collection/engines/*/completionConfig` (route of `discoveryengine.projects.locations.collections.engines.completionConfig.completeQuery`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.completionSuggestions.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name for which to import customer autocomplete suggestions. Follows pattern `projects/*/locations/*/collections/*/dataStores/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.completionSuggestions.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name for which to purge completion suggestions. Follows pattern `projects/*/locations/*/collections/*/dataStores/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.controls.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent data store. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}` or `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. In the text, `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` (route of `discoveryengine.projects.locations.collections.engines.controls.create`) names another route, not this method (see Notes). |
| `controlId` | query | string | yes | Required. The ID to use for the Control, which will become the final component of the Control's resource name. This value must be within 1-63 characters. Valid characters are /a-z-\_/. |

### `discoveryengine.projects.locations.collections.dataStores.controls.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to delete. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/controls/{control_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.controls.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to get. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/controls/{control_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store resource name. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}` or `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. In the text, `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` (route of `discoveryengine.projects.locations.collections.engines.controls.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. A filter to apply on the list results. Currently this field is unsupported; omit it (corrected from the Discovery document, which also says it lists the products under the parent branch; see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListControls` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListControlsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.controls.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided Control to update. The following are NOT supported: \* Control.name \* Control.solution_type If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.dataStores.conversations.converse` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to converse in (corrected from the Discovery document, which says "to get"; see Notes). Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`. Use `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/-` to activate auto session mode, which automatically creates a new conversation inside a ConverseConversation session. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.conversations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent data store. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to delete. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to get. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `filter` | query | string | no | A filter to apply on the list results. The supported features are: user_pseudo_id, state. Example: "user_pseudo_id = some_id" |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `conversation_name` Example: `update_time desc,create_time` (corrected from the Discovery document, which shows two quoted strings; see Notes) |
| `pageSize` | query | integer (int32) | no | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListConversations` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListConversationsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.conversations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` (corrected from the Discovery document, which writes `dataStore`; see Notes) or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. In the text, `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (route of `discoveryengine.projects.locations.collections.engines.conversations.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Conversation to update. The following are NOT supported: \* Conversation.name If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.dataStores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}/collections/{collection}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |
| `cmekConfigName` | query | string | no | Resource name of the CmekConfig to use for protecting this DataStore. |
| `createAdvancedSiteSearch` | query | boolean | no | A boolean flag indicating whether user want to directly create an advanced data store for site search. If the data store is not configured as site search (GENERIC vertical and PUBLIC_WEBSITE content_config), this flag will be ignored. |
| `dataStoreId` | query | string | yes | Required. The ID to use for the DataStore, which will become the final component of the DataStore's resource name. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `disableCmek` | query | boolean | no | DataStore without CMEK protections. If a default CmekConfig is set for the project, setting this field will override the default CmekConfig as well. |
| `skipDefaultSchemaCreation` | query | boolean | no | A boolean flag indicating whether to skip the default schema creation for the data store. Only enable this flag if you are certain that the default schema is incompatible with your use case. If set to true, you must manually create a schema for the data store before any documents can be ingested. This flag cannot be specified if `data_store.starting_schema` is specified. |

### `discoveryengine.projects.locations.collections.dataStores.customModels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. The resource name of the parent Data Store, such as `projects/*/locations/global/collections/default_collection/dataStores/default_data_store`. This field is used to identify the data store where to fetch the models from. |

### `discoveryengine.projects.locations.collections.dataStores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to delete the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the DataStore to delete does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.deletePatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore does not have a patient filter, a NOT_FOUND error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `view` | query | string enum | no | Optional. The view to apply to the returned DataStore. Defaults to DataStoreView.DATA_STORE_VIEW_BASIC if unspecified. DataStoreView.DATA_STORE_VIEW_FULL additionally populates DataStore.icon_uri for a connector-backed data store. Resolving the connector icon requires extra lookups, so request it only when the caller renders the icon. Values: `DATA_STORE_VIEW_UNSPECIFIED`, `DATA_STORE_VIEW_BASIC`, `DATA_STORE_VIEW_FULL`. Only in v1alpha (not in v1, v1beta). |

### `discoveryengine.projects.locations.collections.dataStores.getCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full CompletionConfig resource name. Format: `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/completionConfig`. In the text, `projects/*/locations/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.dataStores.getCompletionConfig`), `projects/*/locations/*/collections/*/engines/*/completionConfig` (route of `discoveryengine.projects.locations.collections.engines.getCompletionConfig`) name other routes, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.getDocumentProcessingConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full DocumentProcessingConfig resource name. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/documentProcessingConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/documentProcessingConfig`. |

### `discoveryengine.projects.locations.collections.dataStores.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `discoveryengine.projects.locations.collections.dataStores.getSiteSearchEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of SiteSearchEngine, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. If the caller does not have permission to access the \[SiteSearchEngine\], regardless of whether or not it exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name, such as `projects/{project}/locations/{location}/collections/{collection_id}`. If the caller does not have permission to list DataStores under this location, regardless of whether or not this data store exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |
| `filter` | query | string | no | Filter by solution type . For example: `filter = 'solution_type:SOLUTION_TYPE_SEARCH'` |
| `pageSize` | query | integer (int32) | no | Maximum number of DataStores to return. If unspecified, defaults to 10. The maximum allowed value is 50. Values above 50 will be coerced to 50. If this field is negative, an INVALID_ARGUMENT is returned. |
| `pageToken` | query | string | no | A page token ListDataStoresResponse.next_page_token, received from a previous DataStoreService.ListDataStores call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to DataStoreService.ListDataStores must match the call that provided the page token. Otherwise, an INVALID_ARGUMENT error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListDataStoresResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The view to apply to the returned DataStores. Defaults to DataStoreView.DATA_STORE_VIEW_BASIC if unspecified. DataStoreView.DATA_STORE_VIEW_FULL additionally populates DataStore.icon_uri for connector-backed data stores. Resolving connector icons requires extra lookups, so request it only when the caller renders the icons. Values: `DATA_STORE_VIEW_UNSPECIFIED`, `DATA_STORE_VIEW_BASIC`, `DATA_STORE_VIEW_FULL`. Only in v1alpha (not in v1, v1beta). |

### `discoveryengine.projects.locations.collections.dataStores.models.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/models/{modelsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.models.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/models/{modelsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The full resource name of the data store. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided DataStore to update. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. |

### `discoveryengine.projects.locations.collections.dataStores.removePatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore does not have a patient filter, a NOT_FOUND error will be returned Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.replacePatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore already has a patient filter, an ALREADY_EXISTS error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.schemas.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `schemaId` | query | string | yes | Required. The ID to use for the Schema, which becomes the final component of the Schema.name. This field should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. |

### `discoveryengine.projects.locations.collections.dataStores.schemas.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the schema, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. |

### `discoveryengine.projects.locations.collections.dataStores.schemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the schema, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. |

### `discoveryengine.projects.locations.collections.dataStores.schemas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of Schemas to return. The service may return fewer than this value. If unspecified, at most 100 Schemas are returned. The maximum value is 1000; values above 1000 are set to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous SchemaService.ListSchemas call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SchemaService.ListSchemas must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListSchemasResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.schemas.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/schemas/{schemasId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.schemas.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.schemas.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the schema, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the Schema is not found, a new Schema is created. In this situation, `update_mask` is ignored. |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.answer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config`, or `projects/*/locations/global/collections/default_collection/dataStores/*/servingConfigs/default_serving_config`. Or the resource name of the agent engine serving config, such as: `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_agent_answer`. (use when `enable_agent_invocation` set to true, and you have custom `AI_MODE` agent engine configured) This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.answer`), `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_agent_answer` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.answer`) name other routes, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `servingConfigId` | query | string | yes | Required. The ID to use for the ServingConfig, which will become the final component of the ServingConfig's resource name. This value should be 4-63 characters, and valid characters are /a-zA-Z0-9+/. |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 100. If a value greater than 100 is provided, at most 100 results are returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListServingConfigs` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListServingConfigsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided ServingConfig to update. The following are NOT supported: \* ServingConfig.name If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.recommend` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. Full resource name of a ServingConfig: `projects/*/locations/global/collections/*/engines/*/servingConfigs/*`, or `projects/*/locations/global/collections/*/dataStores/*/servingConfigs/*` . Give a serving config that exists under the data store; the default serving config rule (the engine ID as its ID) and the Engine example of the Discovery text belong to `discoveryengine.projects.locations.collections.engines.servingConfigs.recommend` (shortened; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/*/engines/*/servingConfigs/*` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.recommend`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config`, or `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config`. This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.search`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.searchLite` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config`, or `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config`. This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.searchLite`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.servingConfigs.streamAnswer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config`, or `projects/*/locations/global/collections/default_collection/dataStores/*/servingConfigs/default_serving_config`. Or the resource name of the agent engine serving config, such as: `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_agent_answer`. (use when `enable_agent_invocation` set to true, and you have custom `AI_MODE` agent engine configured) This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`), `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_agent_answer` (route of `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`) name other routes, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.dataStores.sessions.answers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Answer to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/sessions/{sessionsId}/answers/{answersId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent data store. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `sessionId` | query | string | no | Optional. The ID to use for the session, which will become the final component of the session's resource name. This value should be 1-63 characters, and valid characters are /a-z0-9{0,61}\[a-z0-9\]/. If not specified, a unique ID will be generated. |

### `discoveryengine.projects.locations.collections.dataStores.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Session to delete. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/sessions/{sessionsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Session to get. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/sessions/{sessionsId}`. |
| `includeAnswerDetails` | query | boolean | no | Optional. If set to true, the full session including all answer details will be returned. |

### `discoveryengine.projects.locations.collections.dataStores.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |
| `filter` | query | string | no | A comma-separated list of fields to filter by, in EBNF grammar. The supported fields are: \* `user_pseudo_id` \* `state` \* `display_name` \* `starred` \* `is_pinned` \* `labels` \* `create_time` \* `update_time` \* `collaborative_project` Examples: \* `user_pseudo_id = some_id` \* `display_name = "some_name"` \* `starred = true` \* `is_pinned=true AND (NOT labels:hidden)` \* `create_time > "1970-01-01T12:00:00Z"` \* `collaborative_project = "projects/123/locations/global/collections/default_collection/engines/default_engine/collaborative_projects/cp1"` (corrected from the Discovery document, which splits the name into two quoted strings; see Notes) |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `session_name` \* `is_pinned` \* `display_name` Example: \* `update_time desc` \* `create_time` \* `is_pinned desc,update_time desc`: list sessions by is_pinned first, then by update_time. |
| `pageSize` | query | integer (int32) | no | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSessions` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListSessionsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.sessions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Session to update. The following are NOT supported: \* Session.name If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.dataStores.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.batchVerifyTargetSites` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource shared by all TargetSites being verified. `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.disableAdvancedSiteSearch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.enableAdvancedSiteSearch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.fetchDomainVerificationStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. The site search engine resource under which we fetch all the domain verification status. `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum value is 1000; values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT error is returned. |
| `pageToken` | query | string | no | A page token, received from a previous `FetchDomainVerificationStatus` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `FetchDomainVerificationStatus` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1FetchDomainVerificationStatusResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.getUriPatternDocumentData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine, such as `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.recrawlUris` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine, such as `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.setUriPatternDocumentData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine, such as `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.sitemaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name of the SiteSearchEngine, such as `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.sitemaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Sitemap. If the caller does not have permission to access the Sitemap, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested Sitemap does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/sitemaps/{sitemapsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.sitemaps.fetch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name of the SiteSearchEngine, such as `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |
| `matcher.urisMatcher.uris` | query | repeated string | no | The Sitemap uris. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource shared by all TargetSites being created. `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. The `parent` field in the `CreateTargetSiteRequest` messages of `requests` must either be empty or match this field (corrected from the Discovery document, which names `CreateBookRequest`; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name of TargetSite, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of TargetSite. If the caller does not have permission to access the TargetSite, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested TargetSite does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/{targetSitesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of TargetSite. If the caller does not have permission to access the TargetSite, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested TargetSite does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/{targetSitesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent site search engine resource name, such as `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine`. If the caller does not have permission to list TargetSites under this site search engine, regardless of whether or not this branch exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine`. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum value is 1000; values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT error is returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListTargetSites` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTargetSites` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListTargetSitesResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The fully qualified resource name of the target site. The `target_site_id` is system-generated. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/{targetSitesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.dataStores.suggestionDenyListEntries.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name for which to import denylist entries. Follows pattern `projects/*/locations/*/collections/*/dataStores/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.suggestionDenyListEntries.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store whose suggestion denylist entries are all permanently deleted (corrected from the Discovery document, which says "for which to import denylist entries"; see Notes). Follows pattern `projects/*/locations/*/collections/*/dataStores/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.trainCustomModel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. The resource name of the Data Store, such as `projects/*/locations/global/collections/default_collection/dataStores/default_data_store`. This field is used to identify the data store where to train the models. |

### `discoveryengine.projects.locations.collections.dataStores.updateCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. Fully qualified name `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/completionConfig`. In the text, `projects/*/locations/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.dataStores.updateCompletionConfig`), `projects/*/locations/*/collections/*/engines/*/completionConfig` (route of `discoveryengine.projects.locations.collections.engines.updateCompletionConfig`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided CompletionConfig to update. The following are the only supported fields: \* CompletionConfig.matching_order \* CompletionConfig.max_suggestions \* CompletionConfig.min_prefix_length \* CompletionConfig.query_model \* CompletionConfig.enable_mode \* CompletionConfig.query_frequency_threshold \* CompletionConfig.num_unique_users_threshold \* CompletionConfig.should_serve_content_suggestions \* CompletionConfig.filter_pii_suggestions_using_dlp If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.dataStores.updateDocumentProcessingConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The full resource name of the Document Processing Config. Format: `projects/*/locations/*/collections/*/dataStores/*/documentProcessingConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/documentProcessingConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Not supported. If `update_mask` is set, the request returns an `UnsupportedFieldError`. To update mutable fields, omit `update_mask`; the full DocumentProcessingConfig in the request body then overwrites the existing resource. See the method description for details. |

### `discoveryengine.projects.locations.collections.dataStores.userEvents.collect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. If the collect user event action is applied in DataStore level, the format is: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. If the collect user event action is applied in Location level, for example, the event with Document across multiple DataStore, the format is: `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. In the text, `projects/{project}/locations/{location}` (route of `discoveryengine.projects.locations.userEvents.collect`) names another route, not this method (see Notes). |
| `ets` | query | string (int64) | no | The event timestamp in milliseconds. This prevents browser caching of otherwise identical get requests. The name is abbreviated to reduce the payload bytes. |
| `uri` | query | string | no | The URL including cgi-parameters but excluding the hash fragment with a length limit of 5,000 characters. This is often more useful than the referer URL, because many browsers only send the domain for third-party requests. |
| `userEvent` | query | string | yes | Required. URL encoded UserEvent proto with a length limit of 2,000,000 characters. |

### `discoveryengine.projects.locations.collections.dataStores.userEvents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent DataStore resource name, of the form `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.userEvents.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the data store whose user events are deleted (corrected from the Discovery document, which says "the catalog under which the events are created"; see Notes). The format is `projects/{project}/locations/global/collections/{collection}/dataStores/{dataStore}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.collections.dataStores.userEvents.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. If the write user event action is applied in DataStore level, the format is: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. If the write user event action is applied in Location level, for example, the event with Document across multiple DataStore, the format is: `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}`. In the text, `projects/{project}/locations/{location}` (route of `discoveryengine.projects.locations.userEvents.write`) names another route, not this method (see Notes). |
| `writeAsync` | query | boolean | no | If set to true, the user event is written asynchronously after validation, and the API responds without waiting for the write. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json). Resources on this page: billingAccounts, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/discoveryengine/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `discoveryengine.projects.locations.collections.dataConnector.checkRefreshToken`. Avoid them in new code.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `discoveryengine.projects.locations.collections.dataStores.siteSearchEngine.targetSites.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.dataStores.branches.get` gives the resource name format `projects/*/locations/global/dataStores/default_data_store/branches/some_branch_id`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/branches/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.collections.dataStores.servingConfigs.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.dataStores.servingConfigs.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/servingConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.dataStores.servingConfigs.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/servingConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.collections.dataStores.servingConfigs.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.dataStores.sessions.answers.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine_id}/sessions/{session_id}/answers/{answer_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/sessions/[^/]+/answers/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`discoveryengine` v1 revision 20261202, v1beta revision 20261202, v1alpha revision 20261202) each list 1 endpoint of the form `https://discoveryengine.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://discoveryengine.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://discoveryengine.us.rep.googleapis.com/`) and keep the path.
- Corrected from the Discovery document: the `parent` description of `siteSearchEngine.targetSites.batchCreate` says "The parent field in the CreateBookRequest messages must either be empty or match this field.", but the `requests` field of `BatchCreateTargetSitesRequest` is an array of `CreateTargetSiteRequest` (v1, v1beta and v1alpha), and no `CreateBookRequest` type exists in these Discovery documents.
- Corrected from the Discovery document: the `parent` description of `suggestionDenyListEntries.purge` says "The parent data store resource name for which to import denylist entries.", but the method description is "Permanently deletes all SuggestionDenyListEntry for a DataStore.", so `parent` names the data store whose entries are deleted; the import wording is copied from `suggestionDenyListEntries.import`.
- Corrected from the Discovery document: the `chunks.get` description says "Gets a Document.", but the response is `GoogleCloudDiscoveryengineV1alphaChunk` and the `name` path pattern ends in `/documents/[^/]+/chunks/[^/]+$` (v1alpha), so the method gets one chunk of a document.
- Corrected from the Discovery document: the `authorizations.list` description says "Lists all Authorizations under an Engine.", but its `parent` is "Format: `projects/{project}/locations/{location}`" with the path pattern `^projects/[^/]+/locations/[^/]+$` (v1alpha), which names a location, not an engine.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Corrected from the Discovery document: the `filter` description of the `controls.list` methods reads "Supported features: * List all the products under the parent branch if filter is unset. Currently this field is unsupported.", text that describes product listing, while these methods list the controls of the data store or engine in `parent`; the table keeps only that the field is unsupported.
- Corrected from the Discovery document: the `orderBy` example of the `conversations.list` methods reads `"update_time desc" "create_time"`, while the text asks for a comma-separated list; the table gives the single value `update_time desc,create_time`.
- Added to the Discovery document: the `setIamPolicy` descriptions do not say that the request replaces the existing policy. The official guide says "The `setIamPolicy` method replaces the existing policy. To avoid removing existing permissions, your request must include all the policy bindings you want to retain, in addition to any new or modified bindings." and, for the `getIamPolicy` response, "Copy the `etag` value from the response. This value is required to update the IAM policy." (https://docs.cloud.google.com/gemini/enterprise/docs/iam-policy-for-apps , retrieved 2026-11-21; see `gemini-enterprise-agents-admin/iam-policy-for-apps.md`). For conditions, this Discovery document says for `options.requestedPolicyVersion` "Requests for policies with any conditional role bindings must specify version 3." and for `GoogleIamV1Policy.version` "Any operation that affects conditional role bindings must specify version `3`." and "If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost.".
- Added to the Discovery document: the `searchLite` entries list only OAuth scopes. The official guide calls `searchLite` with `?key=API_KEY` (https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results , retrieved 2026-11-21), and the Google Cloud system parameters page maps the `key` URL query parameter to the `X-Goog-Api-Key` HTTP header (https://docs.cloud.google.com/apis/docs/system-parameters , retrieved 2026-11-22; see `search-query-results/preview-search-results.md`).
- Added to the Discovery document: the `userEvents.collect` entries list only OAuth scopes. The official guide says "An API key is required if you use a JavaScript pixel to collect user events from users' browsers." and creates that key "for calls to the `userEvents.collect` method" (https://docs.cloud.google.com/generative-ai-app-builder/docs/record-user-events , retrieved 2026-11-21; see `user-events-autocomplete/record-user-events.md`).
- The `servingConfig` description of the `dataStores.servingConfigs.recommend` methods ends with "One default serving config is created along with your recommendation engine creation. The engine ID is used as the ID of the default serving config. For example, for Engine `projects/*/locations/global/collections/*/engines/my-engine`, you can use `projects/*/locations/global/collections/*/engines/my-engine/servingConfigs/my-engine` for your RecommendationService.Recommend requests.", the rule and example of the `engines` route; on the `dataStores` routes, `servingConfig` is a serving config under the data store (see the format from the `flatPath`).
- Corrected from the Discovery document: `name` of the `conversations.converse` methods is described as "Required. The resource name of the Conversation to get.", but these methods (`POST .../conversations/*:converse`) converse in the conversation that `name` names; getting a conversation is `conversations.get`.
- Corrected from the Discovery document: the `documents.purge` descriptions say "To get a list of the Documents to be deleted, set PurgeDocumentsRequest.force to false.", but the `PurgeDocumentsResponse` schema (v1, v1beta and v1alpha) describes `purgeSample` as "A sample of document names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random." and `purgeCount` as "The total count of documents purged as a result of the operation.".
- Corrected from the Discovery document: the descriptions of the `conversations.patch` and `sessions.patch` methods read "Updates a Conversation. Conversation action type cannot be changed. ..." and "Updates a Session. Session action type cannot be changed. ...", the sentence of `controls.patch` ("Control action type cannot be changed.") with the resource name changed; the `Conversation` and `Session` schemas have no action type, so that sentence is omitted on this page.
- Corrected from the Discovery document: the `parent` description of the `userEvents.purge` methods reads "Required. The resource name of the catalog under which the events are created."; the method deletes the user events of the data store named by `parent`, and the same description gives a `dataStores/{dataStore}` format, so the table calls it the data store whose user events are deleted.
- Corrected from the Discovery document: the `name` description of the `conversations.patch` methods gives `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; the collection is `dataStores` (the path pattern of `discoveryengine.projects.locations.collections.dataStores.conversations.patch` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`).
- Corrected from the Discovery document: in the `filter` description of the `sessions.list` methods, the `collaborative_project` example reads `"projects/123/locations/global/collections/default_collection/engines/" "default_engine/collaborative_projects/cp1"`, which splits one resource name into two quoted strings; the table joins them into one quoted resource name.
- Deprecated: the patient filter methods marked "must be a healthcare data store" (`addPatientFilter`, `deletePatientFilter`, `removePatientFilter`, `replacePatientFilter`) need a healthcare data store, and "Agent Search for healthcare is deprecated and won't be available after May 15, 2027." (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data , retrieved 2026-11-21); do not adopt them in new implementations.
- Corrected from the Discovery document: the `userEvents.purge` description says "To test a filter, use the list command first.", but the `discoveryengine` Discovery documents (v1, v1beta, v1alpha) define no `userEvents.list` method (the `userEvents` methods are `collect`, `import`, `purge` and `write`), and the `force` field of `PurgeUserEventsRequest` is "currently not supported. Purge user event requests will permanently delete all purgeable events.", so a filter cannot be tested this way before the purge. Confirm the project, data store and time range in `filter`, and try the purge in a disposable project on a narrow time range first (see `references/user-events-autocomplete/manage-user-events.md`).
- Multi-region hosts (from the official docs, not in the Discovery documents): resources in the `us` or `eu` multi-region are reached through `us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, with `locations/us` or `locations/eu` in the path, and `global` resources through `discoveryengine.googleapis.com` (the official streamAssist page, https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist: "The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."). The `us-` host is written out in the official CMEK examples; the `eu-` host is the same form with `eu`. These multi-region hosts are separate from the regional endpoint form `discoveryengine.LOCATION.rep.googleapis.com` that the Discovery document lists.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
