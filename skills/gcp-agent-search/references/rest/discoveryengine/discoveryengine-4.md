---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API REST API (discoveryengine) (part 4/4)

## Signature / Usage

Base URL: `https://discoveryengine.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.patch`

- Versions: v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1beta/{+name}`
- Updates a SampleQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaSampleQuery` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequery), [`GoogleCloudDiscoveryengineV1alphaSampleQuery` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequery); Response: [`GoogleCloudDiscoveryengineV1betaSampleQuery` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasamplequery), [`GoogleCloudDiscoveryengineV1alphaSampleQuery` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphasamplequery)

### `discoveryengine.projects.locations.setDedicatedCrawlRate`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+location}:setDedicatedCrawlRate`
- Sets the dedicated crawl rate for a crawl_rate_scope. If the dedicated crawl rate was not set, this will enable vertex AI's crawl bot to use the new dedicated crawl rate for crawling. If the dedicated crawl rate was set, vertex AI's crawl bot will try to update the rate to the new value. If the new value is too high, the crawl bot may crawl at a lower rate to avoid overloading the user's website.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaSetDedicatedCrawlRateRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasetdedicatedcrawlraterequest), [`GoogleCloudDiscoveryengineV1alphaSetDedicatedCrawlRateRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasetdedicatedcrawlraterequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.setUpDataConnector`

- Versions: v1, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}:setUpDataConnector`
- Creates a Collection and sets up the DataConnector for it. To stop a DataConnector after setup, use the CollectionService.DeleteCollection method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SetUpDataConnectorRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1setupdataconnectorrequest), [`GoogleCloudDiscoveryengineV1alphaSetUpDataConnectorRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasetupdataconnectorrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.setUpDataConnectorV2`

- Versions: v1, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}:setUpDataConnectorV2`
- Creates a Collection and sets up the DataConnector for it. To stop a DataConnector after setup, use the CollectionService.DeleteCollection method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DataConnector` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1dataconnector), [`GoogleCloudDiscoveryengineV1alphaDataConnector` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadataconnector); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.updateAclConfig`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Default ACL configuration for use in a location of a customer's project. Updates will only reflect to new data stores. Existing data stores will still use the old value.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AclConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1aclconfig), [`GoogleCloudDiscoveryengineV1betaAclConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaaclconfig), [`GoogleCloudDiscoveryengineV1alphaAclConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaaclconfig); Response: [`GoogleCloudDiscoveryengineV1AclConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1aclconfig), [`GoogleCloudDiscoveryengineV1betaAclConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaaclconfig), [`GoogleCloudDiscoveryengineV1alphaAclConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaaclconfig)

### `discoveryengine.projects.locations.updateCmekConfig`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Provisions a CMEK key for use in a location of a customer's project. This method will also conduct location validation on the provided cmekConfig to make sure the key is valid and can be used in the selected location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1CmekConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1cmekconfig), [`GoogleCloudDiscoveryengineV1betaCmekConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacmekconfig), [`GoogleCloudDiscoveryengineV1alphaCmekConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacmekconfig); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.userEvents.collect`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:collect`
- Writes a single user event from the browser. This uses a GET request to due to browser restriction of POST-ing to a third-party domain. This method is used only by the Discovery Engine API JavaScript pixel and Google Tag Manager. Users should not call this method directly. The JavaScript pixel authenticates this method with an API key, not with the OAuth scopes listed below (added; see Notes and `user-events-autocomplete/record-user-events.md`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `discoveryengine.projects.locations.userEvents.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:import`
- Bulk import of user events. Request processing might be synchronous. Events that already exist are skipped. Use this method for backfilling historical user events. Operation.response is of type ImportResponse. Note that it is possible for a subset of the items to be successfully inserted. Operation.metadata is of type ImportMetadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportUserEventsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importusereventsrequest), [`GoogleCloudDiscoveryengineV1betaImportUserEventsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportusereventsrequest), [`GoogleCloudDiscoveryengineV1alphaImportUserEventsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportusereventsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.userEvents.write`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/userEvents:write`
- Writes a single user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1UserEvent` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userevent), [`GoogleCloudDiscoveryengineV1betaUserEvent` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserevent), [`GoogleCloudDiscoveryengineV1alphaUserEvent` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserevent); Response: [`GoogleCloudDiscoveryengineV1UserEvent` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userevent), [`GoogleCloudDiscoveryengineV1betaUserEvent` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserevent), [`GoogleCloudDiscoveryengineV1alphaUserEvent` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserevent)

### `discoveryengine.projects.locations.userStores.batchUpdateUserLicenses`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}:batchUpdateUserLicenses`
- Updates the User License. This method is used for batch assign/unassign licenses to users.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1BatchUpdateUserLicensesRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1batchupdateuserlicensesrequest), [`GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betabatchupdateuserlicensesrequest), [`GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphabatchupdateuserlicensesrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.userStores.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the User Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1UserStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userstore), [`GoogleCloudDiscoveryengineV1betaUserStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserstore), [`GoogleCloudDiscoveryengineV1alphaUserStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserstore)

### `discoveryengine.projects.locations.userStores.licenseConfigsUsageStats.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/licenseConfigsUsageStats`
- Lists all the LicenseConfigUsageStatss associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListLicenseConfigsUsageStatsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listlicenseconfigsusagestatsresponse), [`GoogleCloudDiscoveryengineV1betaListLicenseConfigsUsageStatsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistlicenseconfigsusagestatsresponse), [`GoogleCloudDiscoveryengineV1alphaListLicenseConfigsUsageStatsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistlicenseconfigsusagestatsresponse)

### `discoveryengine.projects.locations.userStores.operations.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.userStores.operations.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.userStores.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates the User Store.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1UserStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userstore), [`GoogleCloudDiscoveryengineV1betaUserStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserstore), [`GoogleCloudDiscoveryengineV1alphaUserStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserstore); Response: [`GoogleCloudDiscoveryengineV1UserStore` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1userstore), [`GoogleCloudDiscoveryengineV1betaUserStore` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betauserstore), [`GoogleCloudDiscoveryengineV1alphaUserStore` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphauserstore)

### `discoveryengine.projects.locations.userStores.userAvailabilities.batchUpdate`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/userAvailabilities:batchUpdate`
- Updates multiple UserAvailabilitys.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserAvailabilitiesRequest`; Response: `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserAvailabilitiesResponse`

### `discoveryengine.projects.locations.userStores.userAvailabilities.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/userAvailabilities`
- Lists the UserAvailabilitys.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListUserAvailabilitiesResponse`

### `discoveryengine.projects.locations.userStores.userAvailability.update`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/userAvailability:update`
- Updates a UserAvailability.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaUpdateUserAvailabilityRequest`; Response: `GoogleCloudDiscoveryengineV1alphaUserAvailability`

### `discoveryengine.projects.locations.userStores.userLicenses.export`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/userLicenses:export`
- Exports all the UserLicenses under the parent UserStore as a single CSV document. This is the backend for the admin console "Download as CSV" action: it reuses the ListUserLicenses read path so admins can sort/filter offline in Excel or Sheets. The response carries the full CSV (header row followed by data rows) inline in ExportUserLicensesResponse.csv_data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaExportUserLicensesRequest`; Response: `GoogleCloudDiscoveryengineV1alphaExportUserLicensesResponse`

### `discoveryengine.projects.locations.userStores.userLicenses.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/userLicenses`
- Lists the User Licenses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListUserLicensesResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listuserlicensesresponse), [`GoogleCloudDiscoveryengineV1betaListUserLicensesResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistuserlicensesresponse), [`GoogleCloudDiscoveryengineV1alphaListUserLicensesResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistuserlicensesresponse)

### `discoveryengine.projects.operations.cancel`

- Versions: v1
- `POST https://discoveryengine.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.patch`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the editable settings of a Discovery Engine Project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaProject`; Response: `GoogleCloudDiscoveryengineV1alphaProject`

### `discoveryengine.projects.provision`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:provision`
- Provisions the project resource. During the process, related systems will get prepared and initialized. Caller must read the Terms for data use (https://cloud.google.com/retail/data-use-terms), and optionally specify in request to provide consent to that service terms.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ProvisionProjectRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1provisionprojectrequest), [`GoogleCloudDiscoveryengineV1betaProvisionProjectRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaprovisionprojectrequest), [`GoogleCloudDiscoveryengineV1alphaProvisionProjectRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaprovisionprojectrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.reportConsentChange`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+project}:reportConsentChange`
- Updates service terms for this project. This method can be used to retroactively accept the latest terms. Terms available for update: \* Terms for data use (https://cloud.google.com/retail/data-use-terms)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaReportConsentChangeRequest`; Response: `GoogleCloudDiscoveryengineV1alphaProject`

### Example request

Generated from the Discovery entry of `discoveryengine.projects.locations.userStores.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. For a `us` or `eu` resource, send the request to `https://us-discoveryengine.googleapis.com` or `https://eu-discoveryengine.googleapis.com` (connect to that host and set `Host` to it) with `locations/us` or `locations/eu` in the path (Notes). `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/userStores/USER_STORE HTTP/1.1
Host: discoveryengine.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `discoveryengine.projects.locations.sampleQuerySets.sampleQueries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The full resource name of the sample query, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}/sampleQueries/{sample_query}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sampleQuerySets/{sampleQuerySetsId}/sampleQueries/{sampleQueriesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided imported 'simple query' to update. If not set, will by default update all fields. |

### `discoveryengine.projects.locations.setDedicatedCrawlRate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location resource where crawl rate management will be performed. Format: `projects/{project}/locations/{location}` |

### `discoveryengine.projects.locations.setUpDataConnector` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of Collection, in the format of `projects/{project}/locations/{location}`. |

### `discoveryengine.projects.locations.setUpDataConnectorV2` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of Collection, in the format of `projects/{project}/locations/{location}`. |
| `collectionDisplayName` | query | string | yes | Required. The display name of the Collection. Should be human readable, used to display collections in the Console Dashboard. UTF-8 encoded string with limit of 1024 characters. |
| `collectionId` | query | string | yes | Required. The ID to use for the Collection, which will become the final component of the Collection's resource name. A new Collection is created as part of the DataConnector setup. DataConnector is a singleton resource under Collection, managing all DataStores of the Collection. Should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.updateAclConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the acl configuration. Format: `projects/{project}/locations/{location}/aclConfig`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aclConfig`. |

### `discoveryengine.projects.locations.updateCmekConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CmekConfig of the form `projects/{project}/locations/{location}/cmekConfig` or `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cmekConfig`. In the text, `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}` (route of `discoveryengine.projects.locations.cmekConfigs.patch`) names another route, not this method (see Notes). |
| `setDefault` | query | boolean | no | Set the following CmekConfig as the default to be used for child resources if one is not specified. |

### `discoveryengine.projects.locations.userEvents.collect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. If the collect user event action is applied in DataStore level, the format is: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. If the collect user event action is applied in Location level, for example, the event with Document across multiple DataStore, the format is: `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}` (route of `discoveryengine.projects.locations.collections.dataStores.userEvents.collect`) names another route, not this method (see Notes). |
| `ets` | query | string (int64) | no | The event timestamp in milliseconds. This prevents browser caching of otherwise identical get requests. The name is abbreviated to reduce the payload bytes. |
| `uri` | query | string | no | The URL including cgi-parameters but excluding the hash fragment with a length limit of 5,000 characters. This is often more useful than the referer URL, because many browsers only send the domain for third-party requests. |
| `userEvent` | query | string | yes | Required. URL encoded UserEvent proto with a length limit of 2,000,000 characters. |

### `discoveryengine.projects.locations.userEvents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "Parent DataStore resource name, of the form `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`"; in it, `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}` (route of `discoveryengine.projects.locations.collections.dataStores.userEvents.import`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.userEvents.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. If the write user event action is applied in DataStore level, the format is: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`. If the write user event action is applied in Location level, for example, the event with Document across multiple DataStore, the format is: `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}` (route of `discoveryengine.projects.locations.collections.dataStores.userEvents.write`) names another route, not this method (see Notes). |
| `writeAsync` | query | boolean | no | If set to true, the user event is written asynchronously after validation, and the API responds without waiting for the write. |

### `discoveryengine.projects.locations.userStores.batchUpdateUserLicenses` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`. |

### `discoveryengine.projects.locations.userStores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the User Store to get. Format: `projects/{project}/locations/{location}/userStores/{user_store_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/userStores/{userStoresId}`. |

### `discoveryengine.projects.locations.userStores.licenseConfigsUsageStats.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent UserStore resource name (corrected from the Discovery document, which says "branch"; see Notes), such as `projects/{project}/locations/{location}/userStores/{user_store_id}`. |

### `discoveryengine.projects.locations.userStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/userStores/{userStoresId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.userStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/userStores/{userStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.userStores.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the User Store, in the format of `projects/{project}/locations/{location}/userStores/{user_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/userStores/{userStoresId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `discoveryengine.projects.locations.userStores.userAvailabilities.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`. |

### `discoveryengine.projects.locations.userStores.userAvailabilities.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`. |
| `filter` | query | string | no | Optional. Filter for the list request. Supported fields (only `user_principal` is supported for now): \* `user_principal` (will be normalized for matching) Examples: \* `user_principal = "user1@example.com"` to list user availability for `user1@example.com`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, defaults to 100. The maximum value is 1000; values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT error is returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListUserAvailabilities` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListUserAvailabilities` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListUserAvailabilitiesResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.userStores.userAvailability.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`. |

### `discoveryengine.projects.locations.userStores.userLicenses.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`. All UserLicenses under this UserStore are exported. |

### `discoveryengine.projects.locations.userStores.userLicenses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`. |
| `filter` | query | string | no | Optional. Filter for the list request. Supported fields: \* `license_assignment_state` \* `user_principal` \* Examples: \* `license_assignment_state = ASSIGNED` to list assigned user licenses. \* `license_assignment_state = NO_LICENSE` to list not licensed users. \* `license_assignment_state = NO_LICENSE_ATTEMPTED_LOGIN` to list users who attempted login but no license assigned. \* `license_assignment_state != NO_LICENSE_ATTEMPTED_LOGIN` to filter out users who attempted login but no license assigned. \* `user_principal = user1@example.com` to list user license for `user1@example.com`. |
| `orderBy` | query | string | no | Optional. The order in which the UserLicenses are listed. The value must be a comma-separated list of fields. Default sorting order is ascending. To specify descending order for a field, append a " desc" suffix. Redundant space characters in the syntax are insignificant. Supported fields (only `user_principal` is supported for now): \* `user_principal` If not set, the default ordering is by `user_principal`. Examples: \* `user_principal` to order by `user_principal` in ascending order. \* `user_principal desc` to order by `user_principal` in descending order. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, defaults to 100. The maximum value is 1000; values above 1000 will be coerced to 1000. If this field is negative, an INVALID_ARGUMENT error is returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListUserLicenses` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListUserLicenses` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListUserLicensesResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `discoveryengine.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `discoveryengine.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Full resource name of the project, for example `projects/{project}`. Note that when making requests, project number and project id are both acceptable, but the server will always respond in project number. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Supported fields: \* `customer_provided_config` \* `customer_provided_config.notebooklm_config.observability_config` In the REST URL, send each path in lowerCamelCase: `customerProvidedConfig`, `customerProvidedConfig.notebooklmConfig.observabilityConfig` (see Notes). |

### `discoveryengine.projects.provision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of a Project, such as `projects/{project_id_or_number}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `discoveryengine.projects.reportConsentChange` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Full resource name of a Project, such as `projects/{project_id_or_number}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/discoveryengine/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `parent` in `discoveryengine.projects.locations.userStores.userAvailability.update`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `discoveryengine.projects.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.userEvents.import` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`discoveryengine` v1 revision 20261106, v1beta revision 20261106, v1alpha revision 20261106) each list 1 endpoint of the form `https://discoveryengine.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://discoveryengine.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://discoveryengine.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Added to the Discovery document: the `userEvents.collect` entries list only OAuth scopes. The official guide says "An API key is required if you use a JavaScript pixel to collect user events from users' browsers." and creates that key "for calls to the `userEvents.collect` method" (https://docs.cloud.google.com/generative-ai-app-builder/docs/record-user-events , retrieved 2026-11-21; see `user-events-autocomplete/record-user-events.md`).
- Corrected from the Discovery document: the `parent` descriptions corrected for the word "branch" read "The parent branch resource name, such as ..."; the example that follows names a location (`projects/{project}/locations/{location}`) or a UserStore (`.../userStores/{user_store_id}`), not a branch, so the table names that resource.
- Multi-region hosts (from the official docs, not in the Discovery documents): resources in the `us` or `eu` multi-region are reached through `us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, with `locations/us` or `locations/eu` in the path, and `global` resources through `discoveryengine.googleapis.com` (the official streamAssist page, https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist: "The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."). The `us-` host is written out in the official CMEK examples; the `eu-` host is the same form with `eu`. These multi-region hosts are separate from the regional endpoint form `discoveryengine.LOCATION.rep.googleapis.com` that the Discovery document lists.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
