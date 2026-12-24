---
source:
  - https://datastream.googleapis.com/$discovery/rest?version=v1
  - https://datastream.googleapis.com/$discovery/rest?version=v1alpha1
---

# Datastream API REST API (datastream)

## Signature / Usage

Base URL: `https://datastream.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `datastream.projects.locations.connectionProfiles.create`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+parent}/connectionProfiles`
- Use this method to create a connection profile in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ConnectionProfile` (v1)](../../rest-schemas/datastream/datastream-1.md#connectionprofile), [`ConnectionProfile` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#connectionprofile-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `bigqueryProfile`, `dataverseProfile`, `mongodbProfile`, `postgresqlProfile`, `salesforceMarketingCloudProfile`, `salesforceProfile`, `serviceNowProfile`, `spannerProfile`, `sqlServerProfile`, `workdayProfile` (v1 only); `noConnectivity` (v1alpha1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `satisfiesPzi`, `satisfiesPzs` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `datastream.projects.locations.connectionProfiles.delete`

- Versions: v1, v1alpha1
- `DELETE https://datastream.googleapis.com/v1/{+name}`
- Use this method to delete a connection profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datastream.projects.locations.connectionProfiles.discover`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+parent}/connectionProfiles:discover`
- Use this method to discover a connection profile. The discover API call exposes the data objects and metadata belonging to the profile. Typically, a request returns children data objects of a parent data object that's optionally supplied in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DiscoverConnectionProfileRequest` (v1)](../../rest-schemas/datastream/datastream-1.md#discoverconnectionprofilerequest), [`DiscoverConnectionProfileRequest` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#discoverconnectionprofilerequest-v1alpha1); Response: [`DiscoverConnectionProfileResponse` (v1)](../../rest-schemas/datastream/datastream-1.md#discoverconnectionprofileresponse), [`DiscoverConnectionProfileResponse` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#discoverconnectionprofileresponse-v1alpha1)
- Request body fields that not every version has (Discovery documents): `fullHierarchy`, `hierarchyDepth`, `mongodbCluster`, `postgresqlRdbms`, `salesforceOrg`, `sourceCatalog`, `spannerDatabase`, `sqlServerRdbms` (v1 only); `recursionDepth`, `recursive` (v1alpha1 only). Send only the fields of the version you call.

### `datastream.projects.locations.connectionProfiles.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Use this method to get details about a connection profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ConnectionProfile` (v1)](../../rest-schemas/datastream/datastream-1.md#connectionprofile), [`ConnectionProfile` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#connectionprofile-v1alpha1)

### `datastream.projects.locations.connectionProfiles.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+parent}/connectionProfiles`
- Use this method to list connection profiles created in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListConnectionProfilesResponse`](../../rest-schemas/datastream/datastream-1.md#listconnectionprofilesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datastream.projects.locations.connectionProfiles.patch`

- Versions: v1, v1alpha1
- `PATCH https://datastream.googleapis.com/v1/{+name}`
- Use this method to update the parameters of a connection profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ConnectionProfile` (v1)](../../rest-schemas/datastream/datastream-1.md#connectionprofile), [`ConnectionProfile` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#connectionprofile-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `bigqueryProfile`, `dataverseProfile`, `mongodbProfile`, `postgresqlProfile`, `salesforceMarketingCloudProfile`, `salesforceProfile`, `serviceNowProfile`, `spannerProfile`, `sqlServerProfile`, `workdayProfile` (v1 only); `noConnectivity` (v1alpha1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `satisfiesPzi`, `satisfiesPzs` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `datastream.projects.locations.fetchStaticIps`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}:fetchStaticIps`
- The FetchStaticIps API call exposes the static IP addresses used by Datastream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchStaticIpsResponse`

### `datastream.projects.locations.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `datastream.projects.locations.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `datastream.projects.locations.operations.cancel`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `datastream.projects.locations.operations.delete`

- Versions: v1, v1alpha1
- `DELETE https://datastream.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `datastream.projects.locations.operations.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datastream.projects.locations.operations.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `datastream.projects.locations.privateConnections.create`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+parent}/privateConnections`
- Use this method to create a private connectivity configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`PrivateConnection` (v1)](../../rest-schemas/datastream/datastream-1.md#privateconnection), [`PrivateConnection` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#privateconnection-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `pscInterfaceConfig` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `satisfiesPzi`, `satisfiesPzs` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `datastream.projects.locations.privateConnections.delete`

- Versions: v1, v1alpha1
- `DELETE https://datastream.googleapis.com/v1/{+name}`
- Use this method to delete a private connectivity configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datastream.projects.locations.privateConnections.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Use this method to get details about a private connectivity configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`PrivateConnection` (v1)](../../rest-schemas/datastream/datastream-1.md#privateconnection), [`PrivateConnection` (v1alpha1)](../../rest-schemas/datastream/datastream-1.md#privateconnection-v1alpha1)

### `datastream.projects.locations.privateConnections.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+parent}/privateConnections`
- Use this method to list private connectivity configurations in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListPrivateConnectionsResponse`](../../rest-schemas/datastream/datastream-1.md#listprivateconnectionsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datastream.projects.locations.privateConnections.routes.create`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+parent}/routes`
- Use this method to create a route for a private connectivity configuration in the parent `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Route`; Response: `Operation`

### `datastream.projects.locations.privateConnections.routes.delete`

- Versions: v1, v1alpha1
- `DELETE https://datastream.googleapis.com/v1/{+name}`
- Use this method to delete a route.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datastream.projects.locations.privateConnections.routes.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Use this method to get details about a route.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Route`

### `datastream.projects.locations.privateConnections.routes.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+parent}/routes`
- Use this method to list routes created for a private connectivity configuration in the parent `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRoutesResponse`

### `datastream.projects.locations.streams.create`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+parent}/streams`
- Use this method to create a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Stream` (v1)](../../rest-schemas/datastream/datastream-2.md#stream), [`Stream` (v1alpha1)](../../rest-schemas/datastream/datastream-2.md#stream-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `ruleSets` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `lastRecoveryTime`, `satisfiesPzi`, `satisfiesPzs` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `datastream.projects.locations.streams.delete`

- Versions: v1, v1alpha1
- `DELETE https://datastream.googleapis.com/v1/{+name}`
- Use this method to delete a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datastream.projects.locations.streams.fetchErrors`

- Versions: v1alpha1
- `POST https://datastream.googleapis.com/v1alpha1/{+stream}:fetchErrors`
- Use this method to fetch any errors associated with a stream.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `FetchErrorsRequest`; Response: `Operation`

### `datastream.projects.locations.streams.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Use this method to get details about a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Stream` (v1)](../../rest-schemas/datastream/datastream-2.md#stream), [`Stream` (v1alpha1)](../../rest-schemas/datastream/datastream-2.md#stream-v1alpha1)

### `datastream.projects.locations.streams.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+parent}/streams`
- Use this method to list streams in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListStreamsResponse`](../../rest-schemas/datastream/datastream-1.md#liststreamsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datastream.projects.locations.streams.objects.get`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+name}`
- Use this method to get details about a stream object.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`StreamObject` (v1)](../../rest-schemas/datastream/datastream-2.md#streamobject), [`StreamObject` (v1alpha1)](../../rest-schemas/datastream/datastream-2.md#streamobject-v1alpha1)

### `datastream.projects.locations.streams.objects.list`

- Versions: v1, v1alpha1
- `GET https://datastream.googleapis.com/v1/{+parent}/objects`
- Use this method to list the objects of a specific stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListStreamObjectsResponse`](../../rest-schemas/datastream/datastream-1.md#liststreamobjectsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datastream.projects.locations.streams.objects.lookup`

- Versions: v1
- `POST https://datastream.googleapis.com/v1/{+parent}/objects:lookup`
- Use this method to look up a stream object by its source object identifier.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LookupStreamObjectRequest`; Response: `StreamObject`

### `datastream.projects.locations.streams.objects.startBackfillJob`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+object}:startBackfillJob`
- Use this method to start a backfill job for the specified stream object.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`StartBackfillJobRequest` (v1)](../../rest-schemas/datastream/datastream-2.md#startbackfilljobrequest), — (v1alpha1); Response: [`StartBackfillJobResponse`](../../rest-schemas/datastream/datastream-2.md#startbackfilljobresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datastream.projects.locations.streams.objects.stopBackfillJob`

- Versions: v1, v1alpha1
- `POST https://datastream.googleapis.com/v1/{+object}:stopBackfillJob`
- Use this method to stop a backfill job for the specified stream object.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`StopBackfillJobRequest` (v1)](../../rest-schemas/datastream/datastream-2.md#stopbackfilljobrequest), — (v1alpha1); Response: [`StopBackfillJobResponse`](../../rest-schemas/datastream/datastream-2.md#stopbackfilljobresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datastream.projects.locations.streams.patch`

- Versions: v1, v1alpha1
- `PATCH https://datastream.googleapis.com/v1/{+name}`
- Use this method to update the configuration of a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Stream` (v1)](../../rest-schemas/datastream/datastream-2.md#stream), [`Stream` (v1alpha1)](../../rest-schemas/datastream/datastream-2.md#stream-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `ruleSets` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `lastRecoveryTime`, `satisfiesPzi`, `satisfiesPzs` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `datastream.projects.locations.streams.run`

- Versions: v1
- `POST https://datastream.googleapis.com/v1/{+name}:run`
- Use this method to start, resume or recover a stream with a non default CDC strategy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunStreamRequest`; Response: `Operation`

### Example request

Generated from the Discovery entry of `datastream.projects.locations.connectionProfiles.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/connectionProfiles/CONNECTION_PROFILE HTTP/1.1
Host: datastream.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `datastream.projects.locations.connectionProfiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of ConnectionProfiles. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `connectionProfileId` | query | string | yes | Required. The connection profile identifier. |
| `force` | query | boolean | no | Optional. Create the connection profile without validating it. Only in v1 (not in v1alpha1). |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. Only validate the connection profile, but don't create any resources. The default is false. Only in v1 (not in v1alpha1). |

### `datastream.projects.locations.connectionProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connection profile resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectionProfiles/{connectionProfilesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `datastream.projects.locations.connectionProfiles.discover` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the connection profile type. Must be in the format `projects/*/locations/*`. |

### `datastream.projects.locations.connectionProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connection profile resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectionProfiles/{connectionProfilesId}`. |

### `datastream.projects.locations.connectionProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of connection profiles. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter request. |
| `orderBy` | query | string | no | Optional. Order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of connection profiles to return. If unspecified, at most 50 connection profiles will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. Page token received from a previous `ListConnectionProfiles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListConnectionProfiles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListConnectionProfilesResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.connectionProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectionProfiles/{connectionProfilesId}`. |
| `force` | query | boolean | no | Optional. Update the connection profile without validating it. Only in v1 (not in v1alpha1). |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ConnectionProfile resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. Only validate the connection profile, but don't update any resources. The default is false. |

### `datastream.projects.locations.fetchStaticIps` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for the location for which static IPs should be returned. Must be in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of Ips to return, will likely not be specified. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListStaticIps` call. will likely not be specified. In the REST JSON response the field is `nextPageToken` (`FetchStaticIpsResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `datastream.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datastream.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datastream.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datastream.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `datastream.projects.locations.privateConnections.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of PrivateConnections. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `force` | query | boolean | no | Optional. If set to true, will skip validations. Only in v1 (not in v1alpha1). |
| `privateConnectionId` | query | string | yes | Required. The private connectivity identifier. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. When supplied with PSC Interface config, will get/create the tenant project required for the customer to allow list and won't actually create the private connection. Only in v1 (not in v1alpha1). |

### `datastream.projects.locations.privateConnections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the private connectivity configuration to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |
| `force` | query | boolean | no | Optional. If set to true, any child routes that belong to this PrivateConnection will also be deleted. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `datastream.projects.locations.privateConnections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the private connectivity configuration to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |

### `datastream.projects.locations.privateConnections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of private connectivity configurations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter request. |
| `orderBy` | query | string | no | Optional. Order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Maximum number of private connectivity configurations to return. If unspecified, at most 50 private connectivity configurations that will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. Page token received from a previous `ListPrivateConnections` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPrivateConnections` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPrivateConnectionsResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.privateConnections.routes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of Routes. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `routeId` | query | string | yes | Required. The Route identifier. |

### `datastream.projects.locations.privateConnections.routes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Route resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}/routes/{routesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `datastream.projects.locations.privateConnections.routes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Route resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}/routes/{routesId}`. |

### `datastream.projects.locations.privateConnections.routes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of Routess. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |
| `filter` | query | string | no | Optional. Filter request. |
| `orderBy` | query | string | no | Optional. Order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of Routes to return. The service may return fewer than this value. If unspecified, at most 50 Routes will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. Page token received from a previous `ListRoutes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListRoutes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListRoutesResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.streams.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of streams. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `force` | query | boolean | no | Optional. Create the stream without validating it. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `streamId` | query | string | yes | Required. The stream identifier. |
| `validateOnly` | query | boolean | no | Optional. Only validate the stream, but don't create any resources. The default is false. |

### `datastream.projects.locations.streams.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the stream resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `datastream.projects.locations.streams.fetchErrors` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `stream` | path | string | yes | Name of the Stream resource for which to fetch any errors. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}`. |

### `datastream.projects.locations.streams.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the stream resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}`. |

### `datastream.projects.locations.streams.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns the collection of streams. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter request. |
| `orderBy` | query | string | no | Optional. Order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of streams to return. If unspecified, at most 50 streams will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. Page token received from a previous `ListStreams` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListStreams` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListStreamsResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.streams.objects.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the stream object resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}/objects/{objectsId}`. |

### `datastream.projects.locations.streams.objects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent stream that owns the collection of objects. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of objects to return. Default is 50. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. Page token received from a previous `ListStreamObjectsRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListStreamObjectsRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListStreamObjectsResponse`); pass its value as `pageToken`. |

### `datastream.projects.locations.streams.objects.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent stream that owns the collection of objects. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}`. |

### `datastream.projects.locations.streams.objects.startBackfillJob` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `object` | path | string | yes | Required. The name of the stream object resource to start a backfill job for. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}/objects/{objectsId}`. |

### `datastream.projects.locations.streams.objects.stopBackfillJob` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `object` | path | string | yes | Required. The name of the stream object resource to stop the backfill job for. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}/objects/{objectsId}`. |

### `datastream.projects.locations.streams.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The stream's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/streams/{streamsId}`. |
| `force` | query | boolean | no | Optional. Update the stream without validating it. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the stream resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. Only validate the stream with the changes, without actually updating it. The default is false. |

### `datastream.projects.locations.streams.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the stream resource to start, in the format: projects/{project_id}/locations/{location}/streams/{stream_name} |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `datastream` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/datastream.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261105) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/datastream.v1.json, v1alpha1 (revision 20260719) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/datastream.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/datastream/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `datastream.projects.locations.streams.fetchErrors`. Avoid them in new code.
- Corrected from the Discovery document: the description of `datastream.projects.locations.privateConnections.routes.create` is "Use this method to create a route for a private connectivity configuration in a project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/privateConnections/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `datastream.projects.locations.privateConnections.routes.list` is "Use this method to list routes created for a private connectivity configuration in a project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/privateConnections/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `datastream.projects.locations.connectionProfiles.patch`, `name` in `datastream.projects.locations.streams.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery documents (`datastream` v1 revision 20261105, v1alpha1 revision 20260719) each list 45 endpoints of the form `https://datastream.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://datastream.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://datastream.africa-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Deprecated version (the `v1alpha1` Discovery document only; `v1` is generally available): the Datastream documentation says "The v1 version of the Datastream API is now generally available. If you're using the v1alpha1 version of this API, then we strongly recommend migrating to the v1 version. The v1alpha1 version will be deprecated by the end of 2022." (https://docs.cloud.google.com/datastream/docs/use-the-datastream-api (retrieved 2026-11-28)); it gives no shutdown date. The `v1alpha1` methods and types are listed because the pinned Discovery document is still published; use `v1`.
- Source: https://datastream.googleapis.com/$discovery/rest?version=v1, https://datastream.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
