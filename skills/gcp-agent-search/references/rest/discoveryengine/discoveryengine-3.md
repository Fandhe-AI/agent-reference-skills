---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API REST API (discoveryengine) (part 3/4)

## Signature / Usage

Base URL: `https://discoveryengine.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `discoveryengine.projects.locations.dataStores.completionSuggestions.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/completionSuggestions:import`
- Imports CompletionSuggestions for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importcompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportcompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaimportcompletionsuggestionsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.completionSuggestions.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/completionSuggestions:purge`
- Permanently deletes all CompletionSuggestions for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeCompletionSuggestionsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgecompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeCompletionSuggestionsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgecompletionsuggestionsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgecompletionsuggestionsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.controls.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/controls`
- Creates a Control. By default 1000 controls are allowed for a data store. A request can be submitted to adjust this limit. If the Control to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol); Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.dataStores.controls.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Control. If the Control to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.dataStores.controls.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Control.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.dataStores.controls.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/controls`
- Lists all Controls by their parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListControlsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listcontrolsresponse), [`GoogleCloudDiscoveryengineV1betaListControlsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistcontrolsresponse), [`GoogleCloudDiscoveryengineV1alphaListControlsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistcontrolsresponse)

### `discoveryengine.projects.locations.dataStores.controls.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Control. Control action type cannot be changed. If the Control to update does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol); Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.dataStores.conversations.converse`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:converse`
- Converses a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ConverseConversationRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1converseconversationrequest), [`GoogleCloudDiscoveryengineV1betaConverseConversationRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconverseconversationrequest), [`GoogleCloudDiscoveryengineV1alphaConverseConversationRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconverseconversationrequest); Response: [`GoogleCloudDiscoveryengineV1ConverseConversationResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1converseconversationresponse), [`GoogleCloudDiscoveryengineV1betaConverseConversationResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconverseconversationresponse), [`GoogleCloudDiscoveryengineV1alphaConverseConversationResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconverseconversationresponse)

### `discoveryengine.projects.locations.dataStores.conversations.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/conversations`
- Creates a Conversation. If the Conversation to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation); Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.dataStores.conversations.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Conversation. If the Conversation to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.dataStores.conversations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.dataStores.conversations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/conversations`
- Lists all Conversations by their parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListConversationsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listconversationsresponse), [`GoogleCloudDiscoveryengineV1betaListConversationsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistconversationsresponse), [`GoogleCloudDiscoveryengineV1alphaListConversationsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistconversationsresponse)

### `discoveryengine.projects.locations.dataStores.conversations.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Conversation. If the Conversation to update does not exist, a NOT_FOUND error is returned. A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation); Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.dataStores.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/dataStores`
- Creates a DataStore. DataStore is for storing Documents. To serve these documents for Search, or Recommendation use case, an Engine needs to be created separately.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `languageInfo` (v1beta, v1alpha only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `iconUri`, `idpConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send them in a request body).

### `discoveryengine.projects.locations.dataStores.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.deletePatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:deletePatientFilter`
- Deletes the entire patient filter for the data store. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. This method will fail if the data store does not have a patient filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaDeletePatientFiltersRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore)

### `discoveryengine.projects.locations.dataStores.getCompletionConfig`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a CompletionConfig
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

### `discoveryengine.projects.locations.dataStores.getDocumentProcessingConfig`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a DocumentProcessingConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`

### `discoveryengine.projects.locations.dataStores.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM access control policy for a DataStore. A `NOT_FOUND` error is returned if the resource does not exist. An empty policy is returned if the resource exists but does not have a policy set on it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.dataStores.getSiteSearchEngine`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the SiteSearchEngine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1SiteSearchEngine` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1sitesearchengine), [`GoogleCloudDiscoveryengineV1betaSiteSearchEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasitesearchengine), [`GoogleCloudDiscoveryengineV1alphaSiteSearchEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasitesearchengine)

### `discoveryengine.projects.locations.dataStores.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/dataStores`
- Lists all the DataStores associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListDataStoresResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listdatastoresresponse), [`GoogleCloudDiscoveryengineV1betaListDataStoresResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistdatastoresresponse), [`GoogleCloudDiscoveryengineV1alphaListDataStoresResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistdatastoresresponse)

### `discoveryengine.projects.locations.dataStores.models.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.models.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.dataStores.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.dataStores.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a DataStore
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore); Response: [`GoogleCloudDiscoveryengineV1DataStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1datastore), [`GoogleCloudDiscoveryengineV1betaDataStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadatastore), [`GoogleCloudDiscoveryengineV1alphaDataStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadatastore)
- Request body fields that not every version has (Discovery documents): `languageInfo` (v1beta, v1alpha only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `iconUri`, `idpConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send them in a request body).

### `discoveryengine.projects.locations.dataStores.removePatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:removePatientFilter`
- Removes a group of patient IDs from the patient filter for the data store. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. This method will fail if the data store does not have a patient filter. The filter group must be a FHIR resource name of type Group, and the list of patient IDs to remove will be constructed from the direct members of the group which are Patient resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaRemovePatientFilterRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.replacePatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:replacePatientFilter`
- Replaces the patient filter for the data store. This method is essentially a combination of DeletePatientFilters and AddPatientFilter. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. This method will fail if the data store does not have a patient filter. The filter group must be a FHIR resource name of type Group, and the new filter will be constructed from the direct members of the group which are Patient resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaReplacePatientFilterRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.schemas.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/schemas`
- Creates a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Schema` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1schema), [`GoogleCloudDiscoveryengineV1betaSchema` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaschema), [`GoogleCloudDiscoveryengineV1alphaSchema` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaschema); Response: `GoogleLongrunningOperation`
- Output-only response field that not every version has (Discovery documents): `fieldConfigs` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.dataStores.schemas.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.schemas.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Schema` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1schema), [`GoogleCloudDiscoveryengineV1betaSchema` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaschema), [`GoogleCloudDiscoveryengineV1alphaSchema` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaschema)

### `discoveryengine.projects.locations.dataStores.schemas.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/schemas`
- Gets a list of Schemas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListSchemasResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listschemasresponse), [`GoogleCloudDiscoveryengineV1betaListSchemasResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistschemasresponse), [`GoogleCloudDiscoveryengineV1alphaListSchemasResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistschemasresponse)

### `discoveryengine.projects.locations.dataStores.schemas.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Schema` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1schema), [`GoogleCloudDiscoveryengineV1betaSchema` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaschema), [`GoogleCloudDiscoveryengineV1alphaSchema` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaschema); Response: `GoogleLongrunningOperation`
- Output-only response field that not every version has (Discovery documents): `fieldConfigs` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.dataStores.servingConfigs.answer`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:answer`
- Answer query method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AnswerQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryrequest), [`GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryrequest), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryrequest); Response: [`GoogleCloudDiscoveryengineV1AnswerQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryresponse), [`GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryresponse), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryresponse)

### `discoveryengine.projects.locations.dataStores.servingConfigs.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/servingConfigs`
- Creates a ServingConfig. Note: The Google Cloud console works only with the default serving config. Additional ServingConfigs can be created and managed only via the API. A maximum of 100 ServingConfigs are allowed in an Engine, otherwise a RESOURCE_EXHAUSTED error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig); Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `guidedSearchSpec` (v1alpha only); `embeddingConfig`, `personalizationSpec` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.dataStores.servingConfigs.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a ServingConfig. Returns a NOT_FOUND error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.dataStores.servingConfigs.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a ServingConfig. Returns a NotFound error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)

### `discoveryengine.projects.locations.dataStores.servingConfigs.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/servingConfigs`
- Lists all ServingConfigs linked to this dataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListServingConfigsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listservingconfigsresponse), [`GoogleCloudDiscoveryengineV1betaListServingConfigsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistservingconfigsresponse), [`GoogleCloudDiscoveryengineV1alphaListServingConfigsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistservingconfigsresponse)

### `discoveryengine.projects.locations.dataStores.servingConfigs.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a ServingConfig. Returns a NOT_FOUND error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig); Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `guidedSearchSpec` (v1alpha only); `embeddingConfig`, `personalizationSpec` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.dataStores.servingConfigs.recommend`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:recommend`
- Makes a recommendation, which requires a contextual user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RecommendRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recommendrequest), [`GoogleCloudDiscoveryengineV1betaRecommendRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecommendrequest), [`GoogleCloudDiscoveryengineV1alphaRecommendRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecommendrequest); Response: [`GoogleCloudDiscoveryengineV1RecommendResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recommendresponse), [`GoogleCloudDiscoveryengineV1betaRecommendResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecommendresponse), [`GoogleCloudDiscoveryengineV1alphaRecommendResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecommendresponse)

### `discoveryengine.projects.locations.dataStores.servingConfigs.search`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:search`
- Performs a search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchrequest), [`GoogleCloudDiscoveryengineV1betaSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchrequest), [`GoogleCloudDiscoveryengineV1alphaSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchrequest); Response: [`GoogleCloudDiscoveryengineV1SearchResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchresponse), [`GoogleCloudDiscoveryengineV1betaSearchResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchresponse), [`GoogleCloudDiscoveryengineV1alphaSearchResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `useLatestData` (v1alpha only); `embeddingSpec`, `personalizationSpec`, `regionCode`, `servingConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.dataStores.servingConfigs.searchLite`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:searchLite`
- Performs a search. Similar to the SearchService.Search method, but a lite version that allows API key for authentication, where OAuth and IAM checks are not required. Only public website search is supported by this method. If data stores and engines not associated with public website search are specified, a `FAILED_PRECONDITION` error is returned. This method can be used for easy onboarding without having to implement an authentication backend. However, it is strongly recommended to use SearchService.Search instead with required OAuth and IAM checks to provide better data security. With an API key, send it in the `X-Goog-Api-Key` header (or the `key` query parameter); the OAuth scopes listed below apply to OAuth calls (added; see Notes and `search-query-results/preview-search-results.md`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchrequest), [`GoogleCloudDiscoveryengineV1betaSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchrequest), [`GoogleCloudDiscoveryengineV1alphaSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchrequest); Response: [`GoogleCloudDiscoveryengineV1SearchResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchresponse), [`GoogleCloudDiscoveryengineV1betaSearchResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchresponse), [`GoogleCloudDiscoveryengineV1alphaSearchResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `useLatestData` (v1alpha only); `embeddingSpec`, `personalizationSpec`, `regionCode`, `servingConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.dataStores.servingConfigs.streamAnswer`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:streamAnswer`
- Answer query method (streaming). It takes one AnswerQueryRequest and returns multiple AnswerQueryResponse messages in a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AnswerQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryrequest), [`GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryrequest), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryrequest); Response: [`GoogleCloudDiscoveryengineV1AnswerQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryresponse), [`GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryresponse), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryresponse)

### `discoveryengine.projects.locations.dataStores.sessions.answers.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Answer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Answer` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answer), [`GoogleCloudDiscoveryengineV1betaAnswer` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswer), [`GoogleCloudDiscoveryengineV1alphaAnswer` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaanswer)

### `discoveryengine.projects.locations.dataStores.sessions.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/sessions`
- Creates a Session. If the Session to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession); Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.dataStores.sessions.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Session. If the Session to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.dataStores.sessions.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.dataStores.sessions.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/sessions`
- Lists all Sessions by their parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListSessionsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listsessionsresponse), [`GoogleCloudDiscoveryengineV1betaListSessionsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistsessionsresponse), [`GoogleCloudDiscoveryengineV1alphaListSessionsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistsessionsresponse)

### `discoveryengine.projects.locations.dataStores.sessions.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Session. If the Session to update does not exist, a NOT_FOUND error is returned. A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession); Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.dataStores.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM access control policy for a DataStore. A `NOT_FOUND` error is returned if the resource does not exist. \*\*Important:\*\* When setting a policy directly on a DataStore resource, the only recommended roles in the bindings are: `roles/discoveryengine.admin` `roles/discoveryengine.agentspaceAdmin` `roles/discoveryengine.viewer` `roles/discoveryengine.agentspaceViewer` `roles/discoveryengine.user` `roles/discoveryengine.agentspaceUser` Attempting to grant any other role will result in a warning in logging. The `policy` sent replaces the whole existing policy: get it first with the matching `getIamPolicy` and `options.requestedPolicyVersion=3`, keep every binding to retain with its `condition`, and send `version: 3` and the `etag` from that response (added; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.disableAdvancedSiteSearch`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:disableAdvancedSiteSearch`
- Downgrade from advanced site search to basic site search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DisableAdvancedSiteSearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1disableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1betaDisableAdvancedSiteSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadisableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1alphaDisableAdvancedSiteSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadisableadvancedsitesearchrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.enableAdvancedSiteSearch`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:enableAdvancedSiteSearch`
- Upgrade from basic site search to advanced site search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1EnableAdvancedSiteSearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1enableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1betaEnableAdvancedSiteSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaenableadvancedsitesearchrequest), [`GoogleCloudDiscoveryengineV1alphaEnableAdvancedSiteSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaenableadvancedsitesearchrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.recrawlUris`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+siteSearchEngine}:recrawlUris`
- Request on-demand recrawl for a list of URIs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RecrawlUrisRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recrawlurisrequest), [`GoogleCloudDiscoveryengineV1betaRecrawlUrisRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecrawlurisrequest), [`GoogleCloudDiscoveryengineV1alphaRecrawlUrisRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecrawlurisrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.sitemaps.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/sitemaps`
- Creates a Sitemap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Sitemap` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1sitemap), [`GoogleCloudDiscoveryengineV1betaSitemap` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasitemap), [`GoogleCloudDiscoveryengineV1alphaSitemap` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasitemap); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.sitemaps.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Sitemap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.sitemaps.fetch`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/sitemaps:fetch`
- Fetch Sitemaps in a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1FetchSitemapsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1fetchsitemapsresponse), [`GoogleCloudDiscoveryengineV1betaFetchSitemapsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betafetchsitemapsresponse), [`GoogleCloudDiscoveryengineV1alphaFetchSitemapsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphafetchsitemapsresponse)

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.batchCreate`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/targetSites:batchCreate`
- Creates TargetSite in a batch.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://discoveryengine.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites:batchCreate`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1BatchCreateTargetSitesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1batchcreatetargetsitesrequest), [`GoogleCloudDiscoveryengineV1betaBatchCreateTargetSitesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betabatchcreatetargetsitesrequest), [`GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSitesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphabatchcreatetargetsitesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/targetSites`
- Creates a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1TargetSite` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1targetsite), [`GoogleCloudDiscoveryengineV1betaTargetSite` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatargetsite), [`GoogleCloudDiscoveryengineV1alphaTargetSite` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatargetsite); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1TargetSite` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1targetsite), [`GoogleCloudDiscoveryengineV1betaTargetSite` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatargetsite), [`GoogleCloudDiscoveryengineV1alphaTargetSite` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatargetsite)

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/targetSites`
- Gets a list of TargetSites.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListTargetSitesResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listtargetsitesresponse), [`GoogleCloudDiscoveryengineV1betaListTargetSitesResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalisttargetsitesresponse), [`GoogleCloudDiscoveryengineV1alphaListTargetSitesResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalisttargetsitesresponse)

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a TargetSite.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1TargetSite` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1targetsite), [`GoogleCloudDiscoveryengineV1betaTargetSite` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatargetsite), [`GoogleCloudDiscoveryengineV1alphaTargetSite` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatargetsite); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.suggestionDenyListEntries.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/suggestionDenyListEntries:import`
- Imports all SuggestionDenyListEntry for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportSuggestionDenyListEntriesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importsuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1betaImportSuggestionDenyListEntriesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportsuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportsuggestiondenylistentriesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.suggestionDenyListEntries.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/suggestionDenyListEntries:purge`
- Permanently deletes all SuggestionDenyListEntry for a DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeSuggestionDenyListEntriesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgesuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1betaPurgeSuggestionDenyListEntriesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgesuggestiondenylistentriesrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgesuggestiondenylistentriesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.updateCompletionConfig`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the CompletionConfigs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`; Response: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

### `discoveryengine.projects.locations.dataStores.updateDocumentProcessingConfig`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the DocumentProcessingConfig. DocumentProcessingConfig is a singleton resource of DataStore. It's empty when DataStore is created. The first call to this method will set up DocumentProcessingConfig. The `update_mask` query parameter is not supported; if it is set the request returns an error. To update mutable fields, omit `update_mask` and send the full DocumentProcessingConfig as the request body. The entire resource is overwritten, so include all values you want to retain. For example, to update the layout parser, set DocumentProcessingConfig.default_parsing_config (or DocumentProcessingConfig.parsing_config_overrides) and omit `update_mask`. Some fields, such as DocumentProcessingConfig.chunking_config, are immutable and return an error if changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`; Response: `GoogleCloudDiscoveryengineV1alphaDocumentProcessingConfig`

### `discoveryengine.projects.locations.dataStores.userEvents.collect`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:collect`
- Writes a single user event from the browser. This uses a GET request to due to browser restriction of POST-ing to a third-party domain. This method is used only by the Discovery Engine API JavaScript pixel and Google Tag Manager. Users should not call this method directly. The JavaScript pixel authenticates this method with an API key, not with the OAuth scopes listed below (added; see Notes and `user-events-autocomplete/record-user-events.md`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `discoveryengine.projects.locations.dataStores.userEvents.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:import`
- Bulk import of user events. Request processing might be synchronous. Events that already exist are skipped. Use this method for backfilling historical user events. Operation.response is of type ImportResponse. Note that it is possible for a subset of the items to be successfully inserted. Operation.metadata is of type ImportMetadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportUserEventsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importusereventsrequest), [`GoogleCloudDiscoveryengineV1betaImportUserEventsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportusereventsrequest), [`GoogleCloudDiscoveryengineV1alphaImportUserEventsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportusereventsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.userEvents.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:purge`
- Deletes permanently all user events specified by the filter provided. Depending on the number of events specified by the filter, this operation could take hours or days to complete. The deletion cannot be undone, and no `userEvents.list` method exists to test the filter first: before the call, confirm the project, the data store in `parent` and the time range in `filter` (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeUserEventsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgeusereventsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeUserEventsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgeusereventsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeUserEventsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgeusereventsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.userEvents.write`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:write`
- Writes a single user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1UserEvent` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userevent), [`GoogleCloudDiscoveryengineV1betaUserEvent` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserevent), [`GoogleCloudDiscoveryengineV1alphaUserEvent` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserevent); Response: [`GoogleCloudDiscoveryengineV1UserEvent` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userevent), [`GoogleCloudDiscoveryengineV1betaUserEvent` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserevent), [`GoogleCloudDiscoveryengineV1alphaUserEvent` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserevent)

### `discoveryengine.projects.locations.dataStores.widgetConfigs.get`

- Versions: v1, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a WidgetConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig)

### `discoveryengine.projects.locations.dataStores.widgetConfigs.patch`

- Versions: v1, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Update a WidgetConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig); Response: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig)

### `discoveryengine.projects.locations.estimateDataSize`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+location}:estimateDataSize`
- Estimates the data size to be used by a customer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaEstimateDataSizeRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.evaluations.create`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+parent}/evaluations`
- Creates a Evaluation. Upon creation, the evaluation will be automatically triggered and begin execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaEvaluation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaevaluation), [`GoogleCloudDiscoveryengineV1alphaEvaluation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaevaluation); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.evaluations.get`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+name}`
- Gets a Evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaEvaluation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaevaluation), [`GoogleCloudDiscoveryengineV1alphaEvaluation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaevaluation)

### `discoveryengine.projects.locations.evaluations.list`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+parent}/evaluations`
- Gets a list of Evaluations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaListEvaluationsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistevaluationsresponse), [`GoogleCloudDiscoveryengineV1alphaListEvaluationsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistevaluationsresponse)

### `discoveryengine.projects.locations.evaluations.listResults`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+evaluation}:listResults`
- Gets a list of results for a given a Evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistevaluationresultsresponse), [`GoogleCloudDiscoveryengineV1alphaListEvaluationResultsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistevaluationresultsresponse)

### `discoveryengine.projects.locations.evaluations.operations.get`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.getAclConfig`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the AclConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1AclConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1aclconfig), [`GoogleCloudDiscoveryengineV1betaAclConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaaclconfig), [`GoogleCloudDiscoveryengineV1alphaAclConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaaclconfig)

### `discoveryengine.projects.locations.getCmekConfig`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the CmekConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1CmekConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1cmekconfig), [`GoogleCloudDiscoveryengineV1betaCmekConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacmekconfig), [`GoogleCloudDiscoveryengineV1alphaCmekConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacmekconfig)

### `discoveryengine.projects.locations.groundingConfigs.check`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+groundingConfig}:check`
- Performs a grounding check.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1CheckGroundingRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1checkgroundingrequest), [`GoogleCloudDiscoveryengineV1betaCheckGroundingRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacheckgroundingrequest), [`GoogleCloudDiscoveryengineV1alphaCheckGroundingRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacheckgroundingrequest); Response: [`GoogleCloudDiscoveryengineV1CheckGroundingResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1checkgroundingresponse), [`GoogleCloudDiscoveryengineV1betaCheckGroundingResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacheckgroundingresponse), [`GoogleCloudDiscoveryengineV1alphaCheckGroundingResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacheckgroundingresponse)

### `discoveryengine.projects.locations.identityMappingStores.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/identityMappingStores`
- Creates a new Identity Mapping Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1IdentityMappingStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1identitymappingstore), [`GoogleCloudDiscoveryengineV1betaIdentityMappingStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaidentitymappingstore), [`GoogleCloudDiscoveryengineV1alphaIdentityMappingStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaidentitymappingstore); Response: [`GoogleCloudDiscoveryengineV1IdentityMappingStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1identitymappingstore), [`GoogleCloudDiscoveryengineV1betaIdentityMappingStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaidentitymappingstore), [`GoogleCloudDiscoveryengineV1alphaIdentityMappingStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaidentitymappingstore)
- Output-only response field that not every version has (Discovery documents): `idpConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.identityMappingStores.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes the Identity Mapping Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.identityMappingStores.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the Identity Mapping Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1IdentityMappingStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1identitymappingstore), [`GoogleCloudDiscoveryengineV1betaIdentityMappingStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaidentitymappingstore), [`GoogleCloudDiscoveryengineV1alphaIdentityMappingStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaidentitymappingstore)

### `discoveryengine.projects.locations.identityMappingStores.importIdentityMappings`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+identityMappingStore}:importIdentityMappings`
- Imports a list of Identity Mapping Entries to an Identity Mapping Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportIdentityMappingsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importidentitymappingsrequest), [`GoogleCloudDiscoveryengineV1betaImportIdentityMappingsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportidentitymappingsrequest), [`GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportidentitymappingsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.identityMappingStores.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/identityMappingStores`
- Lists all Identity Mapping Stores.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListIdentityMappingStoresResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listidentitymappingstoresresponse), [`GoogleCloudDiscoveryengineV1betaListIdentityMappingStoresResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistidentitymappingstoresresponse), [`GoogleCloudDiscoveryengineV1alphaListIdentityMappingStoresResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistidentitymappingstoresresponse)

### `discoveryengine.projects.locations.identityMappingStores.listIdentityMappings`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+identityMappingStore}:listIdentityMappings`
- Lists Identity Mappings in an Identity Mapping Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListIdentityMappingsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listidentitymappingsresponse), [`GoogleCloudDiscoveryengineV1betaListIdentityMappingsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistidentitymappingsresponse), [`GoogleCloudDiscoveryengineV1alphaListIdentityMappingsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistidentitymappingsresponse)

### `discoveryengine.projects.locations.identityMappingStores.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.identityMappingStores.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.identityMappingStores.purgeIdentityMappings`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+identityMappingStore}:purgeIdentityMappings`
- Purges specified or all Identity Mapping Entries from an Identity Mapping Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeIdentityMappingsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgeidentitymappingsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeIdentityMappingsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgeidentitymappingsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeIdentityMappingsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgeidentitymappingsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.knowledgeSpaces.operations.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.licenseConfigs.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/licenseConfigs`
- Creates a LicenseConfig This method should only be used for creating NotebookLm licenses or Gemini Enterprise free trial licenses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1LicenseConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1licenseconfig), [`GoogleCloudDiscoveryengineV1betaLicenseConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalicenseconfig), [`GoogleCloudDiscoveryengineV1alphaLicenseConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalicenseconfig); Response: [`GoogleCloudDiscoveryengineV1LicenseConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1licenseconfig), [`GoogleCloudDiscoveryengineV1betaLicenseConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalicenseconfig), [`GoogleCloudDiscoveryengineV1alphaLicenseConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalicenseconfig)
- Request body fields that not every version has (Discovery documents): `alertPolicyResourceConfig` (v1alpha only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `billingAccountLicenseConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.licenseConfigs.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a LicenseConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1LicenseConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1licenseconfig), [`GoogleCloudDiscoveryengineV1betaLicenseConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalicenseconfig), [`GoogleCloudDiscoveryengineV1alphaLicenseConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalicenseconfig)

### `discoveryengine.projects.locations.licenseConfigs.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/licenseConfigs`
- Lists all the LicenseConfigs associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListLicenseConfigsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listlicenseconfigsresponse), [`GoogleCloudDiscoveryengineV1betaListLicenseConfigsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistlicenseconfigsresponse), [`GoogleCloudDiscoveryengineV1alphaListLicenseConfigsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistlicenseconfigsresponse)

### `discoveryengine.projects.locations.licenseConfigs.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates the LicenseConfig
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1LicenseConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1licenseconfig), [`GoogleCloudDiscoveryengineV1betaLicenseConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalicenseconfig), [`GoogleCloudDiscoveryengineV1alphaLicenseConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalicenseconfig); Response: [`GoogleCloudDiscoveryengineV1LicenseConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1licenseconfig), [`GoogleCloudDiscoveryengineV1betaLicenseConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalicenseconfig), [`GoogleCloudDiscoveryengineV1alphaLicenseConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalicenseconfig)
- Request body fields that not every version has (Discovery documents): `alertPolicyResourceConfig` (v1alpha only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `billingAccountLicenseConfig` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.notebooks.audioOverviews.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/audioOverviews`
- Generates a new audio overview.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudNotebooklmV1alphaCreateAudioOverviewRequest`; Response: `GoogleCloudNotebooklmV1alphaCreateAudioOverviewResponse`

### `discoveryengine.projects.locations.notebooks.audioOverviews.delete`

- Versions: v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Deletes an audio overview.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.notebooks.batchDelete`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/notebooks:batchDelete`
- Batch deletes Notebooks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudNotebooklmV1alphaBatchDeleteNotebooksRequest`; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.notebooks.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/notebooks`
- Creates a notebook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudNotebooklmV1alphaNotebook`; Response: `GoogleCloudNotebooklmV1alphaNotebook`

### `discoveryengine.projects.locations.notebooks.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a notebook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudNotebooklmV1alphaNotebook`

### `discoveryengine.projects.locations.notebooks.listRecentlyViewed`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/notebooks:listRecentlyViewed`
- Lists the notebooks ordered by last view time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudNotebooklmV1alphaListRecentlyViewedNotebooksResponse`

### `discoveryengine.projects.locations.notebooks.share`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:share`
- Shares a notebook to other accounts.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudNotebooklmV1alphaShareNotebookRequest`; Response: `GoogleCloudNotebooklmV1alphaShareNotebookResponse`

### `discoveryengine.projects.locations.notebooks.sources.batchCreate`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/sources:batchCreate`
- Creates a list of Sources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudNotebooklmV1alphaBatchCreateSourcesRequest`; Response: `GoogleCloudNotebooklmV1alphaBatchCreateSourcesResponse`

### `discoveryengine.projects.locations.notebooks.sources.batchDelete`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/sources:batchDelete`
- Deletes multiple sources
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudNotebooklmV1alphaBatchDeleteSourcesRequest`; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.notebooks.sources.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a Source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudNotebooklmV1alphaSource`

### `discoveryengine.projects.locations.obtainCrawlRate`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+location}:obtainCrawlRate`
- Obtains the time series data of organic or dedicated crawl rate for monitoring. When dedicated crawl rate is not set, it will return vertex AI's organic crawl rate time series. Organic crawl means Google automatically crawl the internet at its own convenience. When dedicated crawl rate is set, it will return vertex AI's dedicated crawl rate time series.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaObtainCrawlRateRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaobtaincrawlraterequest), [`GoogleCloudDiscoveryengineV1alphaObtainCrawlRateRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaobtaincrawlraterequest); Response: [`GoogleCloudDiscoveryengineV1betaObtainCrawlRateResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaobtaincrawlrateresponse), [`GoogleCloudDiscoveryengineV1alphaObtainCrawlRateResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaobtaincrawlrateresponse)

### `discoveryengine.projects.locations.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.podcasts.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.provision`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:provision`
- Provisions the project resource. During the process, related systems will get prepared and initialized. Caller must read the Terms for data use (https://cloud.google.com/retail/data-use-terms), and optionally specify in request to provide consent to that service terms.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ProvisionProjectRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1provisionprojectrequest), [`GoogleCloudDiscoveryengineV1betaProvisionProjectRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaprovisionprojectrequest), [`GoogleCloudDiscoveryengineV1alphaProvisionProjectRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaprovisionprojectrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.queryConfigurablePricingUsageStats`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+project}/locations/{location}:queryConfigurablePricingUsageStats`
- Queries configurable pricing usage stats for a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponse`

### `discoveryengine.projects.locations.rankingConfigs.rank`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+rankingConfig}:rank`
- Ranks a list of text records based on the given input query.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RankRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1rankrequest), [`GoogleCloudDiscoveryengineV1betaRankRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarankrequest), [`GoogleCloudDiscoveryengineV1alphaRankRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharankrequest); Response: [`GoogleCloudDiscoveryengineV1RankResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1rankresponse), [`GoogleCloudDiscoveryengineV1betaRankResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarankresponse), [`GoogleCloudDiscoveryengineV1alphaRankResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharankresponse)

### `discoveryengine.projects.locations.removeDedicatedCrawlRate`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+location}:removeDedicatedCrawlRate`
- Removes the dedicated crawl rate for a craw_rate_scope. If the dedicated crawl rate was set, this will disable vertex AI's crawl bot from using the dedicated crawl rate for crawling. If the dedicated crawl rate was not set, this is a no-op.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaRemoveDedicatedCrawlRateRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaremovededicatedcrawlraterequest), [`GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharemovededicatedcrawlraterequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.requirements.checkRequirement`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+location}/requirements:checkRequirement`
- Check a particular requirement.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCheckRequirementRequest`; Response: `GoogleCloudDiscoveryengineV1alphaCheckRequirementResponse`

### `discoveryengine.projects.locations.sampleQuerySets.create`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+parent}/sampleQuerySets`
- Creates a SampleQuerySet
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaSampleQuerySet` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequeryset), [`GoogleCloudDiscoveryengineV1alphaSampleQuerySet` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequeryset); Response: [`GoogleCloudDiscoveryengineV1betaSampleQuerySet` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequeryset), [`GoogleCloudDiscoveryengineV1alphaSampleQuerySet` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequeryset)

### `discoveryengine.projects.locations.sampleQuerySets.delete`

- Versions: v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1beta/{+name}`
- Deletes a SampleQuerySet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.sampleQuerySets.get`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+name}`
- Gets a SampleQuerySet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaSampleQuerySet` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequeryset), [`GoogleCloudDiscoveryengineV1alphaSampleQuerySet` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequeryset)

### `discoveryengine.projects.locations.sampleQuerySets.list`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+parent}/sampleQuerySets`
- Gets a list of SampleQuerySets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaListSampleQuerySetsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistsamplequerysetsresponse), [`GoogleCloudDiscoveryengineV1alphaListSampleQuerySetsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistsamplequerysetsresponse)

### `discoveryengine.projects.locations.sampleQuerySets.operations.get`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.sampleQuerySets.patch`

- Versions: v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1beta/{+name}`
- Updates a SampleQuerySet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaSampleQuerySet` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequeryset), [`GoogleCloudDiscoveryengineV1alphaSampleQuerySet` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequeryset); Response: [`GoogleCloudDiscoveryengineV1betaSampleQuerySet` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequeryset), [`GoogleCloudDiscoveryengineV1alphaSampleQuerySet` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequeryset)

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.create`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+parent}/sampleQueries`
- Creates a SampleQuery
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaSampleQuery` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequery), [`GoogleCloudDiscoveryengineV1alphaSampleQuery` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequery); Response: [`GoogleCloudDiscoveryengineV1betaSampleQuery` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequery), [`GoogleCloudDiscoveryengineV1alphaSampleQuery` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequery)

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.delete`

- Versions: v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1beta/{+name}`
- Deletes a SampleQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.get`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+name}`
- Gets a SampleQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaSampleQuery` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequery), [`GoogleCloudDiscoveryengineV1alphaSampleQuery` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequery)

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.import`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+parent}/sampleQueries:import`
- Bulk import of multiple SampleQuerys. Sample queries that already exist may be deleted. Note: It is possible for a subset of the SampleQuerys to be successfully imported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaImportSampleQueriesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportsamplequeriesrequest), [`GoogleCloudDiscoveryengineV1alphaImportSampleQueriesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportsamplequeriesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.list`

- Versions: v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1beta/{+parent}/sampleQueries`
- Gets a list of SampleQuerys.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1betaListSampleQueriesResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistsamplequeriesresponse), [`GoogleCloudDiscoveryengineV1alphaListSampleQueriesResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistsamplequeriesresponse)

### Example request

Generated from the Discovery entry of `discoveryengine.projects.locations.dataStores.controls.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. For a `us` or `eu` resource, send the request to `https://us-discoveryengine.googleapis.com` or `https://eu-discoveryengine.googleapis.com` (connect to that host and set `Host` to it) with `locations/us` or `locations/eu` in the path (Notes). `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/dataStores/DATA_STORE/controls/CONTROL HTTP/1.1
Host: discoveryengine.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `discoveryengine.projects.locations.dataStores.completionSuggestions.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name for which to import customer autocomplete suggestions. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.completionSuggestions.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name for which to purge completion suggestions. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.controls.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent data store. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `controlId` | query | string | yes | Required. The ID to use for the Control, which will become the final component of the Control's resource name. This value must be within 1-63 characters. Valid characters are /a-z-\_/. |

### `discoveryengine.projects.locations.dataStores.controls.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.controls.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. A filter to apply on the list results. Currently this field is unsupported; omit it (corrected from the Discovery document, which also says it lists the products under the parent branch; see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListControls` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListControlsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.controls.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided Control to update. The following are NOT supported: \* Control.name \* Control.solution_type If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.dataStores.conversations.converse` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to converse in (corrected from the Discovery document, which says "to get"; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) Auto session mode (a `name` ending in `/conversations/-`) is documented only for the `dataStores` route (`discoveryengine.projects.locations.collections.dataStores.conversations.converse`); for this route it is not documented (see Notes). |

### `discoveryengine.projects.locations.dataStores.conversations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent data store. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | A filter to apply on the list results. The supported features are: user_pseudo_id, state. Example: "user_pseudo_id = some_id" |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `conversation_name` Example: `update_time desc,create_time` (corrected from the Discovery document, which shows two quoted strings; see Notes) |
| `pageSize` | query | integer (int32) | no | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListConversations` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListConversationsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.conversations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name of the conversation (shortened from the Discovery document, whose two formats, under `collections/`, belong to other routes; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/conversations/{conversationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Conversation to update. The following are NOT supported: \* Conversation.name If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.dataStores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The parent resource name, such as `projects/{project}/locations/{location}/collections/{collection}`."; in it, `projects/{project}/locations/{location}/collections/{collection}` (route of `discoveryengine.projects.locations.collections.dataStores.create`) names another route, not this method (see Notes). |
| `cmekConfigName` | query | string | no | Resource name of the CmekConfig to use for protecting this DataStore. |
| `createAdvancedSiteSearch` | query | boolean | no | A boolean flag indicating whether user want to directly create an advanced data store for site search. If the data store is not configured as site search (GENERIC vertical and PUBLIC_WEBSITE content_config), this flag will be ignored. |
| `dataStoreId` | query | string | yes | Required. The ID to use for the DataStore, which will become the final component of the DataStore's resource name. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `disableCmek` | query | boolean | no | DataStore without CMEK protections. If a default CmekConfig is set for the project, setting this field will override the default CmekConfig as well. |
| `skipDefaultSchemaCreation` | query | boolean | no | A boolean flag indicating whether to skip the default schema creation for the data store. Only enable this flag if you are certain that the default schema is incompatible with your use case. If set to true, you must manually create a schema for the data store before any documents can be ingested. This flag cannot be specified if `data_store.starting_schema` is specified. |

### `discoveryengine.projects.locations.dataStores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of DataStore. If the caller does not have permission to delete the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the DataStore to delete does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.deletePatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore does not have a patient filter, a NOT_FOUND error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of DataStore. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `view` | query | string enum | no | Optional. The view to apply to the returned DataStore. Defaults to DataStoreView.DATA_STORE_VIEW_BASIC if unspecified. DataStoreView.DATA_STORE_VIEW_FULL additionally populates DataStore.icon_uri for a connector-backed data store. Resolving the connector icon requires extra lookups, so request it only when the caller renders the icon. Values: `DATA_STORE_VIEW_UNSPECIFIED`, `DATA_STORE_VIEW_BASIC`, `DATA_STORE_VIEW_FULL`. Only in v1alpha (not in v1, v1beta). |

### `discoveryengine.projects.locations.dataStores.getCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full CompletionConfig resource name. Format: `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/completionConfig`. In the text, `projects/*/locations/*/collections/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.collections.dataStores.getCompletionConfig`), `projects/*/locations/*/collections/*/engines/*/completionConfig` (route of `discoveryengine.projects.locations.collections.engines.getCompletionConfig`) name other routes, not this method (see Notes). |

### `discoveryengine.projects.locations.dataStores.getDocumentProcessingConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full DocumentProcessingConfig resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/documentProcessingConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `discoveryengine.projects.locations.dataStores.getSiteSearchEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of SiteSearchEngine. If the caller does not have permission to access the \[SiteSearchEngine\], regardless of whether or not it exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The parent branch resource name, such as `projects/{project}/locations/{location}/collections/{collection_id}`. If the caller does not have permission to list DataStores under this location, regardless of whether or not this data store exists, a PERMISSION_DENIED error is returned."; in it, `projects/{project}/locations/{location}/collections/{collection_id}` (route of `discoveryengine.projects.locations.collections.dataStores.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Filter by solution type . For example: `filter = 'solution_type:SOLUTION_TYPE_SEARCH'` |
| `pageSize` | query | integer (int32) | no | Maximum number of DataStores to return. If unspecified, defaults to 10. The maximum allowed value is 50. Values above 50 will be coerced to 50. If this field is negative, an INVALID_ARGUMENT is returned. |
| `pageToken` | query | string | no | A page token ListDataStoresResponse.next_page_token, received from a previous DataStoreService.ListDataStores call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to DataStoreService.ListDataStores must match the call that provided the page token. Otherwise, an INVALID_ARGUMENT error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListDataStoresResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The view to apply to the returned DataStores. Defaults to DataStoreView.DATA_STORE_VIEW_BASIC if unspecified. DataStoreView.DATA_STORE_VIEW_FULL additionally populates DataStore.icon_uri for connector-backed data stores. Resolving connector icons requires extra lookups, so request it only when the caller renders the icons. Values: `DATA_STORE_VIEW_UNSPECIFIED`, `DATA_STORE_VIEW_BASIC`, `DATA_STORE_VIEW_FULL`. Only in v1alpha (not in v1, v1beta). |

### `discoveryengine.projects.locations.dataStores.models.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/models/{modelsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.dataStores.models.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/models/{modelsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.dataStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.dataStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.dataStores.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The full resource name of the data store. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided DataStore to update. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. |

### `discoveryengine.projects.locations.dataStores.removePatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore does not have a patient filter, a NOT_FOUND error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.replacePatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore already has a patient filter, an ALREADY_EXISTS error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.schemas.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `schemaId` | query | string | yes | Required. The ID to use for the Schema, which becomes the final component of the Schema.name. This field should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. |

### `discoveryengine.projects.locations.dataStores.schemas.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the schema. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.schemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the schema. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.schemas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | The maximum number of Schemas to return. The service may return fewer than this value. If unspecified, at most 100 Schemas are returned. The maximum value is 1000; values above 1000 are set to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous SchemaService.ListSchemas call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SchemaService.ListSchemas must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListSchemasResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.schemas.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the schema. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/schemas/{schemasId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `allowMissing` | query | boolean | no | If set to true, and the Schema is not found, a new Schema is created. In this situation, `update_mask` is ignored. |

### `discoveryengine.projects.locations.dataStores.servingConfigs.answer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config. Or the resource name of the agent engine serving config. (use when `enable_agent_invocation` set to true, and you have custom `AI_MODE` agent engine configured) This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.servingConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `servingConfigId` | query | string | yes | Required. The ID to use for the ServingConfig, which will become the final component of the ServingConfig's resource name. This value should be 4-63 characters, and valid characters are /a-zA-Z0-9+/. |

### `discoveryengine.projects.locations.dataStores.servingConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.servingConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.servingConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 100. If a value greater than 100 is provided, at most 100 results are returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListServingConfigs` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListServingConfigsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.servingConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided ServingConfig to update. The following are NOT supported: \* ServingConfig.name If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.dataStores.servingConfigs.recommend` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. Full resource name of a ServingConfig. Give a serving config that exists under the data store; the default serving config rule (the engine ID as its ID) and the Engine example of the Discovery text belong to `discoveryengine.projects.locations.collections.engines.servingConfigs.recommend` (shortened; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.servingConfigs.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config. This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.servingConfigs.searchLite` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config. This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.servingConfigs.streamAnswer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config. Or the resource name of the agent engine serving config. (use when `enable_agent_invocation` set to true, and you have custom `AI_MODE` agent engine configured) This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/servingConfigs/{servingConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.sessions.answers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Answer to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/sessions/{sessionsId}/answers/{answersId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent data store. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `sessionId` | query | string | no | Optional. The ID to use for the session, which will become the final component of the session's resource name. This value should be 1-63 characters, and valid characters are /a-z0-9{0,61}\[a-z0-9\]/. If not specified, a unique ID will be generated. |

### `discoveryengine.projects.locations.dataStores.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Session to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Session to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `includeAnswerDetails` | query | boolean | no | Optional. If set to true, the full session including all answer details will be returned. |

### `discoveryengine.projects.locations.dataStores.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | A comma-separated list of fields to filter by, in EBNF grammar. The supported fields are: \* `user_pseudo_id` \* `state` \* `display_name` \* `starred` \* `is_pinned` \* `labels` \* `create_time` \* `update_time` \* `collaborative_project` Examples: \* `user_pseudo_id = some_id` \* `display_name = "some_name"` \* `starred = true` \* `is_pinned=true AND (NOT labels:hidden)` \* `create_time > "1970-01-01T12:00:00Z"` \* `collaborative_project = "projects/123/locations/global/collections/default_collection/engines/default_engine/collaborative_projects/cp1"` (corrected from the Discovery document, which splits the name into two quoted strings; see Notes) |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `session_name` \* `is_pinned` \* `display_name` Example: \* `update_time desc` \* `create_time` \* `is_pinned desc,update_time desc`: list sessions by is_pinned first, then by update_time. |
| `pageSize` | query | integer (int32) | no | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSessions` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListSessionsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.sessions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Session to update. The following are NOT supported: \* Session.name If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.dataStores.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.disableAdvancedSiteSearch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine, such as `projects/{project}/locations/{location}/dataStores/{data_store_id}/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.enableAdvancedSiteSearch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine, such as `projects/{project}/locations/{location}/dataStores/{data_store_id}/siteSearchEngine`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.recrawlUris` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `siteSearchEngine` | path | string | yes | Required. Full resource name of the SiteSearchEngine. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.sitemaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name of the SiteSearchEngine. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.sitemaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Sitemap. If the caller does not have permission to access the Sitemap, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested Sitemap does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine/sitemaps/{sitemapsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.sitemaps.fetch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name of the SiteSearchEngine. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `matcher.urisMatcher.uris` | query | repeated string | no | The Sitemap uris. |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource shared by all TargetSites being created. The `parent` field in the `CreateTargetSiteRequest` messages of `requests` must either be empty or match this field (corrected from the Discovery document, which names `CreateBookRequest`; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource name of TargetSite. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of TargetSite. If the caller does not have permission to access the TargetSite, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested TargetSite does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/{targetSitesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of TargetSite. If the caller does not have permission to access the TargetSite, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested TargetSite does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/{targetSitesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent site search engine resource name. If the caller does not have permission to list TargetSites under this site search engine, regardless of whether or not this branch exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum value is 1000; values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT error is returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListTargetSites` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTargetSites` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListTargetSitesResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The fully qualified resource name of the target site. The `target_site_id` is system-generated. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/siteSearchEngine/targetSites/{targetSitesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.suggestionDenyListEntries.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name for which to import denylist entries. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.suggestionDenyListEntries.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data store whose suggestion denylist entries are all permanently deleted (corrected from the Discovery document, which says "for which to import denylist entries"; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.updateCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. Fully qualified name `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/completionConfig`. In the text, `projects/*/locations/*/collections/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.collections.dataStores.updateCompletionConfig`), `projects/*/locations/*/collections/*/engines/*/completionConfig` (route of `discoveryengine.projects.locations.collections.engines.updateCompletionConfig`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided CompletionConfig to update. The following are the only supported fields: \* CompletionConfig.matching_order \* CompletionConfig.max_suggestions \* CompletionConfig.min_prefix_length \* CompletionConfig.query_model \* CompletionConfig.enable_mode \* CompletionConfig.query_frequency_threshold \* CompletionConfig.num_unique_users_threshold \* CompletionConfig.should_serve_content_suggestions \* CompletionConfig.filter_pii_suggestions_using_dlp If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.dataStores.updateDocumentProcessingConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The full resource name of the Document Processing Config. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/documentProcessingConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Not supported. If `update_mask` is set, the request returns an `UnsupportedFieldError`. To update mutable fields, omit `update_mask`; the full DocumentProcessingConfig in the request body then overwrites the existing resource. See the method description for details. |

### `discoveryengine.projects.locations.dataStores.userEvents.collect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. The Discovery description reads "The parent resource name. If the collect user event action is applied in DataStore level, the format is: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. If the collect user event action is applied in Location level, for example, the event with Document across multiple DataStore, the format is: `projects/{project}/locations/{location}`."; in it, `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}` (route of `discoveryengine.projects.locations.collections.dataStores.userEvents.collect`), `projects/{project}/locations/{location}` (route of `discoveryengine.projects.locations.userEvents.collect`) name other routes, not this method (see Notes). |
| `ets` | query | string (int64) | no | The event timestamp in milliseconds. This prevents browser caching of otherwise identical get requests. The name is abbreviated to reduce the payload bytes. |
| `uri` | query | string | no | The URL including cgi-parameters but excluding the hash fragment with a length limit of 5,000 characters. This is often more useful than the referer URL, because many browsers only send the domain for third-party requests. |
| `userEvent` | query | string | yes | Required. URL encoded UserEvent proto with a length limit of 2,000,000 characters. |

### `discoveryengine.projects.locations.dataStores.userEvents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent DataStore resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.userEvents.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the data store whose user events are deleted (corrected from the Discovery document, which says "the catalog under which the events are created"; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.userEvents.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. The Discovery description reads "The parent resource name. If the write user event action is applied in DataStore level, the format is: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. If the write user event action is applied in Location level, for example, the event with Document across multiple DataStore, the format is: `projects/{project}/locations/{location}`."; in it, `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}` (route of `discoveryengine.projects.locations.collections.dataStores.userEvents.write`), `projects/{project}/locations/{location}` (route of `discoveryengine.projects.locations.userEvents.write`) name other routes, not this method (see Notes). |
| `writeAsync` | query | boolean | no | If set to true, the user event is written asynchronously after validation, and the API responds without waiting for the write. |

### `discoveryengine.projects.locations.dataStores.widgetConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full WidgetConfig resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/widgetConfigs/{widgetConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `acceptCache` | query | boolean | no | Optional. Whether it's acceptable to load the widget config from cache. If set to true, recent changes on widget configs may take a few minutes to reflect on the end user's view. It's recommended to set to true for maturely developed widgets, as it improves widget performance. Set to false to see changes reflected in prod right away, if your widget is under development. |
| `getWidgetConfigRequestOption.turnOffCollectionComponents` | query | boolean | no | Optional. Whether to turn off collection_components in WidgetConfig to reduce latency and data transmission. |
| `languageCode` | query | string | no | Optional. BCP-47 language tag (e.g. "en", "fr-CA"). Used to localize human-readable strings in the response, such as the model selector `display_name` / `description` on `WidgetConfig.UiSettings.ModelConfigInfo`. Empty / unset falls back to the default language (English). |
| `modelInfoView` | query | string enum | no | Optional. Selects which view of `WidgetConfig.UiSettings.ModelConfigInfo` the backend computes. `ADMIN` is set by the Cloud Console admin "Feature Management" page to receive the admin-surfaced model set with `ResolvedModel.admin_view` populated; `END_USER_MOBILE` is set by the Gemini Enterprise mobile app to receive the mobile model set; unset / `END_USER_WEB` returns the end-user web selector. Values: `MODEL_INFO_VIEW_UNSPECIFIED`, `END_USER_WEB`, `ADMIN`, `END_USER_MOBILE`. |

### `discoveryengine.projects.locations.dataStores.widgetConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the widget config. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/widgetConfigs/{widgetConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided WidgetConfig to update. The following are the only supported fields: \* WidgetConfig.enable_autocomplete If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.estimateDataSize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. Full resource name of the location, such as `projects/{project}/locations/{location}`. |

### `discoveryengine.projects.locations.evaluations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}`. |

### `discoveryengine.projects.locations.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Evaluation, such as `projects/{project}/locations/{location}/evaluations/{evaluation}`. If the caller does not have permission to access the Evaluation, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested Evaluation does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}`. |

### `discoveryengine.projects.locations.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name, such as `projects/{project}/locations/{location}`. If the caller does not have permission to list Evaluations under this location, regardless of whether or not this location exists, a `PERMISSION_DENIED` error is returned. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of Evaluations to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | Optional. A page token ListEvaluationsResponse.next_page_token, received from a previous EvaluationService.ListEvaluations call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to EvaluationService.ListEvaluations must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1betaListEvaluationsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.evaluations.listResults` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `evaluation` | path | string | yes | Required. The evaluation resource name, such as `projects/{project}/locations/{location}/evaluations/{evaluation}`. If the caller does not have permission to list ListEvaluationResultsResponse.EvaluationResult under this evaluation, regardless of whether or not this evaluation set exists, a `PERMISSION_DENIED` error is returned. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of ListEvaluationResultsResponse.EvaluationResult to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | Optional. A page token ListEvaluationResultsResponse.next_page_token, received from a previous EvaluationService.ListEvaluationResults call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to EvaluationService.ListEvaluationResults must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1betaListEvaluationResultsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.evaluations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.getAclConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of AclConfig, such as `projects/*/locations/*/aclConfig`. If the caller does not have permission to access the AclConfig, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aclConfig`. |

### `discoveryengine.projects.locations.getCmekConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of CmekConfig, such as `projects/*/locations/*/cmekConfig` or `projects/*/locations/*/cmekConfigs/*`. If the caller does not have permission to access the CmekConfig, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfig`. In the text, `projects/*/locations/*/cmekConfigs/*` (route of `discoveryengine.projects.locations.cmekConfigs.get`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.groundingConfigs.check` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groundingConfig` | path | string | yes | Required. The resource name of the grounding config, such as `projects/*/locations/global/groundingConfigs/default_grounding_config`. |

### `discoveryengine.projects.locations.identityMappingStores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent collection resource name, such as `projects/{project}/locations/{location}`. |
| `cmekConfigName` | query | string | no | Resource name of the CmekConfig to use for protecting this Identity Mapping Store. |
| `disableCmek` | query | boolean | no | Identity Mapping Store without CMEK protections. If a default CmekConfig is set for the project, setting this field will override the default CmekConfig as well. |
| `identityMappingStoreId` | query | string | yes | Required. The ID of the Identity Mapping Store to create. The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 63 characters. |

### `discoveryengine.projects.locations.identityMappingStores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Identity Mapping Store to delete. Format: `projects/{project}/locations/{location}/identityMappingStores/{identityMappingStore}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/identityMappingStores/{identityMappingStoresId}`. |

### `discoveryengine.projects.locations.identityMappingStores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Identity Mapping Store to get. Format: `projects/{project}/locations/{location}/identityMappingStores/{identityMappingStore}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/identityMappingStores/{identityMappingStoresId}`. |

### `discoveryengine.projects.locations.identityMappingStores.importIdentityMappings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `identityMappingStore` | path | string | yes | Required. The name of the Identity Mapping Store to import Identity Mapping Entries to. Format: `projects/{project}/locations/{location}/identityMappingStores/{identityMappingStore}` |

### `discoveryengine.projects.locations.identityMappingStores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the Identity Mapping Stores to list. Format: `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of IdentityMappingStores to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListIdentityMappingStores` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListIdentityMappingStores` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListIdentityMappingStoresResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.identityMappingStores.listIdentityMappings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `identityMappingStore` | path | string | yes | Required. The name of the Identity Mapping Store to list Identity Mapping Entries in. Format: `projects/{project}/locations/{location}/identityMappingStores/{identityMappingStore}` |
| `pageSize` | query | integer (int32) | no | Maximum number of IdentityMappings to return. If unspecified, defaults to 2000. The maximum allowed value is 10000. Values above 10000 will be coerced to 10000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListIdentityMappings` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListIdentityMappings` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListIdentityMappingsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.identityMappingStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/identityMappingStores/{identityMappingStoresId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.identityMappingStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/identityMappingStores/{identityMappingStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.identityMappingStores.purgeIdentityMappings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `identityMappingStore` | path | string | yes | Required. The name of the Identity Mapping Store to purge Identity Mapping Entries from. Format: `projects/{project}/locations/{location}/identityMappingStores/{identityMappingStore}` |

### `discoveryengine.projects.locations.knowledgeSpaces.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeSpaces/{knowledgeSpacesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.licenseConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}`. |
| `licenseConfigId` | query | string | no | Optional. The ID to use for the LicenseConfig, which will become the final component of the LicenseConfig's resource name. We are using the tier (product edition) name as the license config id such as `search` or `search_and_assistant`. |

### `discoveryengine.projects.locations.licenseConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of LicenseConfig, such as `projects/{project}/locations/{location}/licenseConfigs/*`. If the caller does not have permission to access the LicenseConfig, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested LicenseConfig does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/licenseConfigs/{licenseConfigsId}`. |

### `discoveryengine.projects.locations.licenseConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name (corrected from the Discovery document, which says "branch"; see Notes), such as `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. The filter to apply to the list results. The supported fields are: \* `subscription_tier` \* `state` Examples: \* `subscription_tier=SUBSCRIPTION_TIER_SEARCH,state=ACTIVE` - Lists all active search license configs. \* `state=ACTIVE` - Lists all active license configs. The filter string should be a comma-separated list of field=value pairs. |
| `pageSize` | query | integer (int32) | no | Optional. Not supported. |
| `pageToken` | query | string | no | Optional. Not supported. |

### `discoveryengine.projects.locations.licenseConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The fully qualified resource name of the license config. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/licenseConfigs/{licenseConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided LicenseConfig to update. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. |

### `discoveryengine.projects.locations.notebooks.audioOverviews.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this notebook will be created. Format: projects/{project}/locations/{location}/notebooks/{notebook} |

### `discoveryengine.projects.locations.notebooks.audioOverviews.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the AudioOverview, such as `projects/{project}/locations/{location}/notebooks/{notebook}/audioOverviews/{audio_overview_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebooks/{notebooksId}/audioOverviews/{audioOverviewsId}`. |

### `discoveryengine.projects.locations.notebooks.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name (corrected from the Discovery document, which says "branch"; see Notes), such as `projects/{project}/locations/{location}`. |

### `discoveryengine.projects.locations.notebooks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}`. |

### `discoveryengine.projects.locations.notebooks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Notebook, such as `projects/{project}/locations/{location}/notebooks/{notebook_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebooks/{notebooksId}`. |

### `discoveryengine.projects.locations.notebooks.listRecentlyViewed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name (corrected from the Discovery document, which says "branch"; see Notes), such as `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of Notebooks to return. If unspecified, defaults to "500". The maximum allowed value is "500". If this field is negative, will use the default value. |
| `pageToken` | query | string | no | Optional. The page token, provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudNotebooklmV1alphaListRecentlyViewedNotebooksResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.notebooks.share` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Notebook, such as `projects/{project}/locations/{location}/notebooks/{notebook_id}`. |

### `discoveryengine.projects.locations.notebooks.sources.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the sources will be created. Format: projects/{project}/locations/{location}/notebooks/{notebook} |

### `discoveryengine.projects.locations.notebooks.sources.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the sources will be deleted. Format: projects/{project}/locations/{location}/notebooks/{notebook} |

### `discoveryengine.projects.locations.notebooks.sources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for source Format: projects/{project}/locations/{location}/notebooks/{notebook}/sources/{source} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notebooks/{notebooksId}/sources/{sourcesId}`. |

### `discoveryengine.projects.locations.obtainCrawlRate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location resource where crawl rate management will be performed. Format: `projects/{project}/locations/{location}` |

### `discoveryengine.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `discoveryengine.projects.locations.podcasts.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/podcasts/{podcastsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.provision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `discoveryengine.projects.provision`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `discoveryengine.projects.locations.queryConfigurablePricingUsageStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. The project to query usage stats for. Format: projects/{project} |
| `location` | path | string | yes | Required. The location to query usage stats for. |
| `metricTypes` | query | repeated string enum | no | Optional. The metric types to return usage for. Values: `BILLING_METRIC_TYPE_UNSPECIFIED`, `DAILY_MDN_QPM`, `DAILY_MIN_QPM`, `DAILY_MAX_QPM`, `DAILY_SEARCH_REQUEST`, `TOTAL_STORAGE`. |
| `timeRange.endDate.day` | query | integer (int32) | no | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `timeRange.endDate.month` | query | integer (int32) | no | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `timeRange.endDate.year` | query | integer (int32) | no | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |
| `timeRange.startDate.day` | query | integer (int32) | no | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `timeRange.startDate.month` | query | integer (int32) | no | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `timeRange.startDate.year` | query | integer (int32) | no | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `discoveryengine.projects.locations.rankingConfigs.rank` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `rankingConfig` | path | string | yes | Required. The resource name of the rank service config, such as `projects/{project_num}/locations/{location}/rankingConfigs/default_ranking_config`. |

### `discoveryengine.projects.locations.removeDedicatedCrawlRate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location resource where crawl rate management will be performed. Format: `projects/{project}/locations/{location}` |

### `discoveryengine.projects.locations.requirements.checkRequirement` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. Full resource name of the location. Format `projects/{project_number_or_id}/locations/{location}` |

### `discoveryengine.projects.locations.sampleQuerySets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}`. |
| `sampleQuerySetId` | query | string | yes | Required. The ID to use for the SampleQuerySet, which will become the final component of the SampleQuerySet.name. If the caller does not have permission to create the SampleQuerySet, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. This field must be unique among all SampleQuerySets with the same parent. Otherwise, an `ALREADY_EXISTS` error is returned. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.sampleQuerySets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of SampleQuerySet, such as `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}`. If the caller does not have permission to delete the SampleQuerySet, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the SampleQuerySet to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}`. |

### `discoveryengine.projects.locations.sampleQuerySets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of SampleQuerySet, such as `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}`. If the caller does not have permission to access the SampleQuerySet, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested SampleQuerySet does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}`. |

### `discoveryengine.projects.locations.sampleQuerySets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name, such as `projects/{project}/locations/{location}`. If the caller does not have permission to list SampleQuerySets under this location, regardless of whether or not this location exists, a `PERMISSION_DENIED` error is returned. |
| `pageSize` | query | integer (int32) | no | Maximum number of SampleQuerySets to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token ListSampleQuerySetsResponse.next_page_token, received from a previous SampleQuerySetService.ListSampleQuerySets call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SampleQuerySetService.ListSampleQuerySets must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1betaListSampleQuerySetsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.sampleQuerySets.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.sampleQuerySets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The full resource name of the SampleQuerySet, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided imported 'sample query set' to update. If not set, will by default update all fields. |

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}/sampleQuerySets/{sampleQuerySet}`. |
| `sampleQueryId` | query | string | yes | Required. The ID to use for the SampleQuery, which will become the final component of the SampleQuery.name. If the caller does not have permission to create the SampleQuery, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. This field must be unique among all SampleQuerys with the same parent. Otherwise, an `ALREADY_EXISTS` error is returned. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of SampleQuery, such as `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}/sampleQueries/{sample_query}`. If the caller does not have permission to delete the SampleQuery, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the SampleQuery to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}/sampleQueries/{sampleQueriesId}`. |

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of SampleQuery, such as `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}/sampleQueries/{sample_query}`. If the caller does not have permission to access the SampleQuery, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested SampleQuery does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}/sampleQueries/{sampleQueriesId}`. |

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent sample query set resource name, such as `projects/{project}/locations/{location}/sampleQuerySets/{sampleQuerySet}`. If the caller does not have permission to list SampleQuerys under this sample query set, regardless of whether or not this sample query set exists, a `PERMISSION_DENIED` error is returned. |

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent sample query set resource name, such as `projects/{project}/locations/{location}/sampleQuerySets/{sampleQuerySet}`. If the caller does not have permission to list SampleQuerys under this sample query set, regardless of whether or not this sample query set exists, a `PERMISSION_DENIED` error is returned. |
| `pageSize` | query | integer (int32) | no | Maximum number of SampleQuerys to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token ListSampleQueriesResponse.next_page_token, received from a previous SampleQueryService.ListSampleQueries call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to SampleQueryService.ListSampleQueries must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1betaListSampleQueriesResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/discoveryengine/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `discoveryengine.projects.locations.dataStores.siteSearchEngine.targetSites.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.completionSuggestions.import` gives the resource name format `projects/*/locations/*/collections/*/dataStores/*`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.completionSuggestions.purge` gives the resource name format `projects/*/locations/*/collections/*/dataStores/*`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.controls.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.controls.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/controls/{control_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/controls/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.controls.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/controls/{control_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/controls/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.controls.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.conversations.converse` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/conversations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.conversations.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.conversations.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/conversations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.conversations.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/conversations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.conversations.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.getDocumentProcessingConfig` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/documentProcessingConfig`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/documentProcessingConfig$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.patch` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.schemas.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.schemas.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/schemas/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.schemas.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/schemas/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.schemas.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.schemas.patch` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/schemas/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.servingConfigs.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.servingConfigs.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/servingConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.servingConfigs.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/servingConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.servingConfigs.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.sessions.answers.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/engines/{engine_id}/sessions/{session_id}/answers/{answer_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/sessions/[^/]+/answers/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.sessions.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.sessions.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.sessions.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.sessions.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.suggestionDenyListEntries.import` gives the resource name format `projects/*/locations/*/collections/*/dataStores/*`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.suggestionDenyListEntries.purge` gives the resource name format `projects/*/locations/*/collections/*/dataStores/*`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/.*$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.updateDocumentProcessingConfig` gives the resource name format `projects/*/locations/*/collections/*/dataStores/*/documentProcessingConfig`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/documentProcessingConfig$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.userEvents.collect` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.userEvents.import` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.userEvents.purge` gives the resource name format `projects/{project}/locations/global/collections/{collection}/dataStores/{dataStore}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.dataStores.userEvents.write` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.widgetConfigs.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/widgetConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.widgetConfigs.patch` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/widgetConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`discoveryengine` v1 revision 20261202, v1beta revision 20261202, v1alpha revision 20261202) each list 1 endpoint of the form `https://discoveryengine.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://discoveryengine.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://discoveryengine.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the methods marked "Shortened from the Discovery description, which lists the forms of both routes" share their URL template with another route, and their path-variable descriptions list the resource-name forms of both routes (for example "Must be in the format projects/{project_id}/locations/{location_id} or projects/{project_id}." or "If you are using the regionless method ... If you are using the regionalized method ..."); the table removes those sentences and gives only the form of the route in the method's `flatPath`, with the method to use for the other form.
- Corrected from the Discovery document: the `parent` description of `siteSearchEngine.targetSites.batchCreate` says "The parent field in the CreateBookRequest messages must either be empty or match this field.", but the `requests` field of `BatchCreateTargetSitesRequest` is an array of `CreateTargetSiteRequest` (v1, v1beta and v1alpha), and no `CreateBookRequest` type exists in these Discovery documents.
- Corrected from the Discovery document: the `parent` description of `suggestionDenyListEntries.purge` says "The parent data store resource name for which to import denylist entries.", but the method description is "Permanently deletes all SuggestionDenyListEntry for a DataStore.", so `parent` names the data store whose entries are deleted; the import wording is copied from `suggestionDenyListEntries.import`.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Corrected from the Discovery document: the `filter` description of the `controls.list` methods reads "Supported features: * List all the products under the parent branch if filter is unset. Currently this field is unsupported.", text that describes product listing, while these methods list the controls of the data store or engine in `parent`; the table keeps only that the field is unsupported.
- Corrected from the Discovery document: the `orderBy` example of the `conversations.list` methods reads `"update_time desc" "create_time"`, while the text asks for a comma-separated list; the table gives the single value `update_time desc,create_time`.
- Added to the Discovery document: the `setIamPolicy` descriptions do not say that the request replaces the existing policy. The official guide says "The `setIamPolicy` method replaces the existing policy. To avoid removing existing permissions, your request must include all the policy bindings you want to retain, in addition to any new or modified bindings." and, for the `getIamPolicy` response, "Copy the `etag` value from the response. This value is required to update the IAM policy." (https://docs.cloud.google.com/gemini/enterprise/docs/iam-policy-for-apps , retrieved 2026-11-21; see `gemini-enterprise-agents-admin/iam-policy-for-apps.md`). For conditions, this Discovery document says for `options.requestedPolicyVersion` "Requests for policies with any conditional role bindings must specify version 3." and for `GoogleIamV1Policy.version` "Any operation that affects conditional role bindings must specify version `3`." and "If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost.".
- Added to the Discovery document: the `searchLite` entries list only OAuth scopes. The official guide calls `searchLite` with `?key=API_KEY` (https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results , retrieved 2026-11-21), and the Google Cloud system parameters page maps the `key` URL query parameter to the `X-Goog-Api-Key` HTTP header (https://docs.cloud.google.com/apis/docs/system-parameters , retrieved 2026-11-22; see `search-query-results/preview-search-results.md`).
- Added to the Discovery document: the `userEvents.collect` entries list only OAuth scopes. The official guide says "An API key is required if you use a JavaScript pixel to collect user events from users' browsers." and creates that key "for calls to the `userEvents.collect` method" (https://docs.cloud.google.com/generative-ai-app-builder/docs/record-user-events , retrieved 2026-11-21; see `user-events-autocomplete/record-user-events.md`).
- The `servingConfig` description of the `dataStores.servingConfigs.recommend` methods ends with "One default serving config is created along with your recommendation engine creation. The engine ID is used as the ID of the default serving config. For example, for Engine `projects/*/locations/global/collections/*/engines/my-engine`, you can use `projects/*/locations/global/collections/*/engines/my-engine/servingConfigs/my-engine` for your RecommendationService.Recommend requests.", the rule and example of the `engines` route; on the `dataStores` routes, `servingConfig` is a serving config under the data store (see the format from the `flatPath`).
- Corrected from the Discovery document: `name` of the `conversations.converse` methods is described as "Required. The resource name of the Conversation to get.", but these methods (`POST .../conversations/*:converse`) converse in the conversation that `name` names; getting a conversation is `conversations.get`.
- Corrected from the Discovery document: the descriptions of the `conversations.patch` and `sessions.patch` methods read "Updates a Conversation. Conversation action type cannot be changed. ..." and "Updates a Session. Session action type cannot be changed. ...", the sentence of `controls.patch` ("Control action type cannot be changed.") with the resource name changed; the `Conversation` and `Session` schemas have no action type, so that sentence is omitted on this page.
- Shortened from the Discovery document: the `name` description of `discoveryengine.projects.locations.dataStores.conversations.patch` reads "Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`."; both formats contain `collections/` and so are names of other routes, not of this route, whose `flatPath` has no `collections/`; the table gives the format from the method's `flatPath`. The first format writes the collection as `dataStore`, a typo in the Discovery document: the route `discoveryengine.projects.locations.collections.dataStores.conversations.patch` takes `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` (plural `dataStores`; its path pattern is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`), and the second belongs to `discoveryengine.projects.locations.collections.engines.conversations.patch`.
- Corrected from the Discovery document: the `parent` description of the `userEvents.purge` methods reads "Required. The resource name of the catalog under which the events are created."; the method deletes the user events of the data store named by `parent`, and the same description gives a `dataStores/{dataStore}` format, so the table calls it the data store whose user events are deleted.
- Corrected from the Discovery document: the `parent` descriptions corrected for the word "branch" read "The parent branch resource name, such as ..."; the example that follows names a location (`projects/{project}/locations/{location}`) or a UserStore (`.../userStores/{user_store_id}`), not a branch, so the table names that resource.
- The `name` description of `discoveryengine.projects.locations.collections.engines.conversations.converse` is the text of the `dataStores` route: "Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`. Use `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/-` to activate auto session mode, which automatically creates a new conversation inside a ConverseConversation session." Its path pattern (`.../engines/[^/]+/conversations/[^/]+$`) accepts `-` as the conversation ID, but no Discovery document says that `-` starts auto session mode on the Engine route; use the `dataStores` route for the documented procedure.
- Corrected from the Discovery document: in the `filter` description of the `sessions.list` methods, the `collaborative_project` example reads `"projects/123/locations/global/collections/default_collection/engines/" "default_engine/collaborative_projects/cp1"`, which splits one resource name into two quoted strings; the table joins them into one quoted resource name.
- Deprecated: the patient filter methods marked "must be a healthcare data store" (`addPatientFilter`, `deletePatientFilter`, `removePatientFilter`, `replacePatientFilter`) need a healthcare data store, and "Agent Search for healthcare is deprecated and won't be available after May 15, 2027." (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data , retrieved 2026-11-21); do not adopt them in new implementations.
- Corrected from the Discovery document: the `userEvents.purge` description says "To test a filter, use the list command first.", but the `discoveryengine` Discovery documents (v1, v1beta, v1alpha) define no `userEvents.list` method (the `userEvents` methods are `collect`, `import`, `purge` and `write`), and the `force` field of `PurgeUserEventsRequest` is "currently not supported. Purge user event requests will permanently delete all purgeable events.", so a filter cannot be tested this way before the purge. Confirm the project, data store and time range in `filter`, and try the purge in a disposable project on a narrow time range first (see `references/user-events-autocomplete/manage-user-events.md`).
- Multi-region hosts (from the official docs, not in the Discovery documents): resources in the `us` or `eu` multi-region are reached through `us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, with `locations/us` or `locations/eu` in the path, and `global` resources through `discoveryengine.googleapis.com` (the official streamAssist page, https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist: "The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."). The `us-` host is written out in the official CMEK examples; the `eu-` host is the same form with `eu`. These multi-region hosts are separate from the regional endpoint form `discoveryengine.LOCATION.rep.googleapis.com` that the Discovery document lists.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
