---
source:
  - https://analyticshub.googleapis.com/$discovery/rest?version=v1
  - https://analyticshub.googleapis.com/$discovery/rest?version=v1beta1
---

# Analytics Hub API REST API (analyticshub)

## Signature / Usage

Base URL: `https://analyticshub.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `analyticshub.organizations.locations.dataExchanges.list`

- Versions: v1, v1beta1
- `GET https://analyticshub.googleapis.com/v1/{+organization}/dataExchanges`
- Lists all data exchanges from projects in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListOrgDataExchangesResponse`](../../rest-schemas/analyticshub/analyticshub.md#listorgdataexchangesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `analyticshub.projects.locations.dataExchanges.create`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+parent}/dataExchanges`
- Creates a new data exchange.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DataExchange` (v1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange), [`DataExchange` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange-v1beta1); Response: [`DataExchange` (v1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange), [`DataExchange` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange-v1beta1)
- Request body fields that not every version has (Discovery documents): `discoveryType`, `logLinkedDatasetQueryUserEmail`, `sharingEnvironmentConfig` (v1 only). Send only the fields of the version you call.

### `analyticshub.projects.locations.dataExchanges.delete`

- Versions: v1, v1beta1
- `DELETE https://analyticshub.googleapis.com/v1/{+name}`
- Deletes an existing data exchange.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `analyticshub.projects.locations.dataExchanges.get`

- Versions: v1, v1beta1
- `GET https://analyticshub.googleapis.com/v1/{+name}`
- Gets the details of a data exchange.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`DataExchange` (v1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange), [`DataExchange` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange-v1beta1)

### `analyticshub.projects.locations.dataExchanges.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM policy.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `analyticshub.projects.locations.dataExchanges.list`

- Versions: v1, v1beta1
- `GET https://analyticshub.googleapis.com/v1/{+parent}/dataExchanges`
- Lists all data exchanges in a given project and location.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListDataExchangesResponse`](../../rest-schemas/analyticshub/analyticshub.md#listdataexchangesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `analyticshub.projects.locations.dataExchanges.listSubscriptions`

- Versions: v1
- `GET https://analyticshub.googleapis.com/v1/{+resource}:listSubscriptions`
- Lists all subscriptions on the Data Exchange that `resource` names (`projects/{project}/locations/{location}/dataExchanges/{dataExchange}`, from the path pattern). For a Listing, use `analyticshub.projects.locations.dataExchanges.listings.listSubscriptions`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://analyticshub.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}:listSubscriptions`
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSharedResourceSubscriptionsResponse`

### `analyticshub.projects.locations.dataExchanges.listings.create`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+parent}/listings`
- Creates a new listing.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Listing` (v1)](../../rest-schemas/analyticshub/analyticshub.md#listing), [`Listing` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#listing-v1beta1); Response: [`Listing` (v1)](../../rest-schemas/analyticshub/analyticshub.md#listing), [`Listing` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#listing-v1beta1)
- Request body fields that not every version has (Discovery documents): `discoveryType`, `logLinkedDatasetQueryUserEmail`, `pubsubTopic`, `storedProcedureConfig` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `commercialInfo`, `resourceType` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `analyticshub.projects.locations.dataExchanges.listings.delete`

- Versions: v1, v1beta1
- `DELETE https://analyticshub.googleapis.com/v1/{+name}`
- Deletes a listing.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `analyticshub.projects.locations.dataExchanges.listings.get`

- Versions: v1, v1beta1
- `GET https://analyticshub.googleapis.com/v1/{+name}`
- Gets the details of a listing.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Listing` (v1)](../../rest-schemas/analyticshub/analyticshub.md#listing), [`Listing` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#listing-v1beta1)

### `analyticshub.projects.locations.dataExchanges.listings.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM policy.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `analyticshub.projects.locations.dataExchanges.listings.list`

- Versions: v1, v1beta1
- `GET https://analyticshub.googleapis.com/v1/{+parent}/listings`
- Lists all listings in the parent `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListListingsResponse`](../../rest-schemas/analyticshub/analyticshub.md#listlistingsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `analyticshub.projects.locations.dataExchanges.listings.listSubscriptions`

- Versions: v1
- `GET https://analyticshub.googleapis.com/v1/{+resource}:listSubscriptions`
- Lists all subscriptions on the Listing that `resource` names (`projects/{project}/locations/{location}/dataExchanges/{dataExchange}/listings/{listing}`, from the path pattern). For a Data Exchange, use `analyticshub.projects.locations.dataExchanges.listSubscriptions`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://analyticshub.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}:listSubscriptions`
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSharedResourceSubscriptionsResponse`

### `analyticshub.projects.locations.dataExchanges.listings.patch`

- Versions: v1, v1beta1
- `PATCH https://analyticshub.googleapis.com/v1/{+name}`
- Updates an existing listing.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Listing` (v1)](../../rest-schemas/analyticshub/analyticshub.md#listing), [`Listing` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#listing-v1beta1); Response: [`Listing` (v1)](../../rest-schemas/analyticshub/analyticshub.md#listing), [`Listing` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#listing-v1beta1)
- Request body fields that not every version has (Discovery documents): `discoveryType`, `logLinkedDatasetQueryUserEmail`, `pubsubTopic`, `storedProcedureConfig` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `commercialInfo`, `resourceType` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `analyticshub.projects.locations.dataExchanges.listings.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `analyticshub.projects.locations.dataExchanges.listings.subscribe`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+name}:subscribe`
- Subscribes to a listing. A listing can reference a BigQuery dataset or a Pub/Sub topic. Subscribing to a listing for a BigQuery dataset creates a linked dataset (`destinationDataset` in `SubscribeListingRequest`); subscribing to a listing for a Pub/Sub topic creates a linked Pub/Sub subscription (`destinationPubsubSubscription`). Pub/Sub subscriptions are v1 only: the v1beta1 `SubscribeListingRequest` has only `destinationDataset`, so with v1beta1 subscribe only to listings for a BigQuery dataset. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`SubscribeListingRequest` (v1)](../../rest-schemas/analyticshub/analyticshub.md#subscribelistingrequest), [`SubscribeListingRequest` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#subscribelistingrequest-v1beta1); Response: [`SubscribeListingResponse` (v1)](../../rest-schemas/analyticshub/analyticshub.md#subscribelistingresponse), [`SubscribeListingResponse` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#subscribelistingresponse-v1beta1)
- Request body fields that not every version has (Discovery documents): `destinationPubsubSubscription` (v1 only). Send only the fields of the version you call.

### `analyticshub.projects.locations.dataExchanges.listings.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `analyticshub.projects.locations.dataExchanges.patch`

- Versions: v1, v1beta1
- `PATCH https://analyticshub.googleapis.com/v1/{+name}`
- Updates an existing data exchange.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DataExchange` (v1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange), [`DataExchange` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange-v1beta1); Response: [`DataExchange` (v1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange), [`DataExchange` (v1beta1)](../../rest-schemas/analyticshub/analyticshub.md#dataexchange-v1beta1)
- Request body fields that not every version has (Discovery documents): `discoveryType`, `logLinkedDatasetQueryUserEmail`, `sharingEnvironmentConfig` (v1 only). Send only the fields of the version you call.

### `analyticshub.projects.locations.dataExchanges.queryTemplates.approve`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+name}:approve`
- Approves a query template.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApproveQueryTemplateRequest`; Response: `QueryTemplate`

### `analyticshub.projects.locations.dataExchanges.queryTemplates.create`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+parent}/queryTemplates`
- Creates a new QueryTemplate
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `QueryTemplate`; Response: `QueryTemplate`

### `analyticshub.projects.locations.dataExchanges.queryTemplates.delete`

- Versions: v1
- `DELETE https://analyticshub.googleapis.com/v1/{+name}`
- Deletes a query template.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `analyticshub.projects.locations.dataExchanges.queryTemplates.get`

- Versions: v1
- `GET https://analyticshub.googleapis.com/v1/{+name}`
- Gets a QueryTemplate
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryTemplate`

### `analyticshub.projects.locations.dataExchanges.queryTemplates.list`

- Versions: v1
- `GET https://analyticshub.googleapis.com/v1/{+parent}/queryTemplates`
- Lists all QueryTemplates in the parent `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListQueryTemplatesResponse`

### `analyticshub.projects.locations.dataExchanges.queryTemplates.patch`

- Versions: v1
- `PATCH https://analyticshub.googleapis.com/v1/{+name}`
- Updates an existing QueryTemplate
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `QueryTemplate`; Response: `QueryTemplate`

### `analyticshub.projects.locations.dataExchanges.queryTemplates.submit`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+name}:submit`
- Submits a query template for approval.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SubmitQueryTemplateRequest`; Response: `QueryTemplate`

### `analyticshub.projects.locations.dataExchanges.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `analyticshub.projects.locations.dataExchanges.subscribe`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+name}:subscribe`
- Creates a Subscription to a Data Clean Room. This is a long-running operation as it will create one or more linked datasets. Throws a Bad Request error if the Data Exchange does not contain any listings.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SubscribeDataExchangeRequest`; Response: `Operation`

### `analyticshub.projects.locations.dataExchanges.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `analyticshub.projects.locations.subscriptions.delete`

- Versions: v1
- `DELETE https://analyticshub.googleapis.com/v1/{+name}`
- Deletes a subscription.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `analyticshub.projects.locations.subscriptions.get`

- Versions: v1
- `GET https://analyticshub.googleapis.com/v1/{+name}`
- Gets the details of a Subscription.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Subscription`

### `analyticshub.projects.locations.subscriptions.getIamPolicy`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM policy.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `analyticshub.projects.locations.subscriptions.list`

- Versions: v1
- `GET https://analyticshub.googleapis.com/v1/{+parent}/subscriptions`
- Lists all subscriptions in a given project and location.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSubscriptionsResponse`

### `analyticshub.projects.locations.subscriptions.refresh`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+name}:refresh`
- Refreshes a Subscription to a Data Exchange. A Data Exchange can become stale when a publisher adds or removes data. This is a long-running operation as it may create many linked datasets.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RefreshSubscriptionRequest`; Response: `Operation`

### `analyticshub.projects.locations.subscriptions.revoke`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+name}:revoke`
- Revokes a given subscription.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RevokeSubscriptionRequest`; Response: `RevokeSubscriptionResponse`

### `analyticshub.projects.locations.subscriptions.setIamPolicy`

- Versions: v1
- `POST https://analyticshub.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy.
- Scopes: `https://www.googleapis.com/auth/bigquery`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### Example request

Generated from the Discovery entry of `analyticshub.organizations.locations.dataExchanges.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION/dataExchanges HTTP/1.1
Host: analyticshub.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `analyticshub.organizations.locations.dataExchanges.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. The organization resource path of the projects containing DataExchanges. e.g. `organizations/myorg/locations/us`. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in a single response page. Leverage the page tokens to iterate through the entire collection. |
| `pageToken` | query | string | no | Page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListOrgDataExchangesResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.dataExchanges.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path of the data exchange. e.g. `projects/myproject/locations/us`. |
| `dataExchangeId` | query | string | yes | Required. The ID of the data exchange. Must contain only Unicode letters, numbers (0-9), underscores (\_). Max length: 100 bytes. |

### `analyticshub.projects.locations.dataExchanges.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full name of the data exchange resource that you want to delete. For example, `projects/myproject/locations/us/dataExchanges/123`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |

### `analyticshub.projects.locations.dataExchanges.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the data exchange. e.g. `projects/myproject/locations/us/dataExchanges/123`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |

### `analyticshub.projects.locations.dataExchanges.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |

### `analyticshub.projects.locations.dataExchanges.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path of the data exchanges. e.g. `projects/myproject/locations/us`. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in a single response page. Leverage the page tokens to iterate through the entire collection. |
| `pageToken` | query | string | no | Page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListDataExchangesResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.dataExchanges.listSubscriptions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. Resource name of the Data Exchange whose subscriptions are listed. e.g. `projects/123/locations/us/dataExchanges/456`. (Corrected from the Discovery document; the original description is quoted in Notes.) |
| `includeDeletedSubscriptions` | query | boolean | no | If selected, includes deleted subscriptions in the response (up to 63 days after deletion). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in a single response page. |
| `pageToken` | query | string | no | Page token, returned by a previous call. In the REST JSON response the field is `nextPageToken` (`ListSharedResourceSubscriptionsResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.dataExchanges.listings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path of the listing. e.g. `projects/myproject/locations/us/dataExchanges/123`. |
| `listingId` | query | string | yes | Required. The ID of the listing to create. Must contain only Unicode letters, numbers (0-9), underscores (\_). Max length: 100 bytes. |

### `analyticshub.projects.locations.dataExchanges.listings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the listing to delete. e.g. `projects/myproject/locations/us/dataExchanges/123/listings/456`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |
| `deleteCommercial` | query | boolean | conditional | Optional. If the listing is commercial then this field must be set to true, otherwise a failure is thrown. This acts as a safety guard to avoid deleting commercial listings accidentally. Only in v1 (not in v1beta1). |

### `analyticshub.projects.locations.dataExchanges.listings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the listing. e.g. `projects/myproject/locations/us/dataExchanges/123/listings/456`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |

### `analyticshub.projects.locations.dataExchanges.listings.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |

### `analyticshub.projects.locations.dataExchanges.listings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path of the listing. e.g. `projects/myproject/locations/us/dataExchanges/123`. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in a single response page. Leverage the page tokens to iterate through the entire collection. |
| `pageToken` | query | string | no | Page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListListingsResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.dataExchanges.listings.listSubscriptions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. Resource name of the Listing whose subscriptions are listed. e.g. `projects/123/locations/us/dataExchanges/456/listings/789`. (Corrected from the Discovery document; the original description is quoted in Notes.) |
| `includeDeletedSubscriptions` | query | boolean | no | If selected, includes deleted subscriptions in the response (up to 63 days after deletion). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in a single response page. |
| `pageToken` | query | string | no | Page token, returned by a previous call. In the REST JSON response the field is `nextPageToken` (`ListSharedResourceSubscriptionsResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.dataExchanges.listings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the listing. e.g. `projects/myproject/locations/us/dataExchanges/123/listings/456` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask specifies the fields to update in the listing resource. The fields specified in the `updateMask` are relative to the resource and are not a full request. |

### `analyticshub.projects.locations.dataExchanges.listings.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |

### `analyticshub.projects.locations.dataExchanges.listings.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the listing that you want to subscribe to. e.g. `projects/myproject/locations/us/dataExchanges/123/listings/456`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |

### `analyticshub.projects.locations.dataExchanges.listings.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/listings/{listingsId}`. |

### `analyticshub.projects.locations.dataExchanges.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the data exchange. e.g. `projects/myproject/locations/us/dataExchanges/123`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask specifies the fields to update in the data exchange resource. The fields specified in the `updateMask` are relative to the resource and are not a full request. |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.approve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource path of the QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myqueryTemplate`. |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The data exchange that contains the new QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123`. Give the ID of the new QueryTemplate in `queryTemplateId`. (Corrected from the Discovery document; the original description is quoted in Notes.) |
| `queryTemplateId` | query | string | yes | Required. The ID of the QueryTemplate to create. Must contain only Unicode letters, numbers (0-9), underscores (\_). Max length: 100 bytes. |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource path of the QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myqueryTemplate`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/queryTemplates/{queryTemplatesId}`. |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource path of the QueryTemplate itself. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myqueryTemplate`. (Corrected from the Discovery document; the original description is quoted in Notes.) |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path of the QueryTemplates. e.g. `projects/myproject/locations/us/dataExchanges/123`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return in a single response page. Leverage the page tokens to iterate through the entire collection. |
| `pageToken` | query | string | no | Optional. Page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListQueryTemplatesResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/456` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}/queryTemplates/{queryTemplatesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask specifies the fields to update in the query template resource. The fields specified in the `updateMask` are relative to the resource and are not a full request. |

### `analyticshub.projects.locations.dataExchanges.queryTemplates.submit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource path of the QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myqueryTemplate`. |

### `analyticshub.projects.locations.dataExchanges.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |

### `analyticshub.projects.locations.dataExchanges.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Data Exchange. e.g. `projects/publisherproject/locations/us/dataExchanges/123` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |

### `analyticshub.projects.locations.dataExchanges.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataExchanges/{dataExchangesId}`. |

### `analyticshub.projects.locations.subscriptions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the subscription to delete. e.g. projects/123/locations/us/subscriptions/456 Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |

### `analyticshub.projects.locations.subscriptions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the subscription. e.g. projects/123/locations/us/subscriptions/456 Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |

### `analyticshub.projects.locations.subscriptions.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |

### `analyticshub.projects.locations.subscriptions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path of the subscription. e.g. projects/myproject/locations/us |
| `filter` | query | string | no | An expression for filtering the results of the request. Eligible fields for filtering are: + `listing` + `data_exchange` Alternatively, a literal wrapped in double quotes may be provided. This will be checked for an exact match against both fields above. In all cases, the full Data Exchange or Listing resource name must be provided. Some example of using filters: + data_exchange="projects/myproject/locations/us/dataExchanges/123" + listing="projects/123/locations/us/dataExchanges/456/listings/789" + "projects/myproject/locations/us/dataExchanges/123" |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in a single response page. |
| `pageToken` | query | string | no | Page token, returned by a previous call. In the REST JSON response the field is `nextPageToken` (`ListSubscriptionsResponse`); pass its value as `pageToken`. |

### `analyticshub.projects.locations.subscriptions.refresh` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Subscription to refresh. e.g. `projects/subscriberproject/locations/us/subscriptions/123` |

### `analyticshub.projects.locations.subscriptions.revoke` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the subscription to revoke. e.g. projects/123/locations/us/subscriptions/456 |

### `analyticshub.projects.locations.subscriptions.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `analyticshub` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/analyticshub.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/analyticshub.v1.json, v1beta1 (revision 20260914) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/analyticshub.v1beta1.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/analyticshub/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `analyticshub.projects.locations.dataExchanges.listings.list` is "Lists all listings in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `analyticshub.projects.locations.dataExchanges.queryTemplates.list` is "Lists all QueryTemplates in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `analyticshub.projects.locations.dataExchanges.listings.patch`, `name` in `analyticshub.projects.locations.dataExchanges.patch`, `name` in `analyticshub.projects.locations.dataExchanges.queryTemplates.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the `parent` parameter of `analyticshub.projects.locations.dataExchanges.queryTemplates.create` and the `name` parameter of `analyticshub.projects.locations.dataExchanges.queryTemplates.get` are both described as "The parent resource path of the QueryTemplate" with an example that ends in the template ID (`create`: "Required. The parent resource path of the QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myQueryTemplate`."; `get`: the same sentence with `myqueryTemplate`). The table cells for these two parameters are replaced with corrected descriptions. Their path patterns in the same document differ: `parent` of `create` is the data exchange (`^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+$`, for example `projects/myproject/locations/us/dataExchanges/123`), and the new template ID goes in the query parameter `queryTemplateId`; `name` of `get` is the full name of the template (`^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+/queryTemplates/[^/]+$`), as for `approve`, `delete` and `submit`.
- Corrected from the Discovery document: the description of `analyticshub.projects.locations.dataExchanges.listings.subscribe` is "Subscribes to a listing. Currently, with Analytics Hub, you can create listings that reference only BigQuery datasets. Upon subscription to a listing for a BigQuery dataset, Analytics Hub creates a linked dataset in the subscriber's project." and is replaced on this page, because it says that listings can reference only BigQuery datasets, but its request type `SubscribeListingRequest` in the v1 document has both `destinationDataset` ("Input only. BigQuery destination dataset to create for the subscriber.") and `destinationPubsubSubscription` ("Input only. Destination Pub/Sub subscription to create for the subscriber."), and [analytics-hub-introduction.md](../../sharing-analytics-hub/analytics-hub-introduction.md) says that subscribing to a listing with a shared Pub/Sub topic creates a linked Pub/Sub subscription in the subscriber project. Subscribing to a listing for a BigQuery dataset creates a linked dataset; subscribing to a listing for a Pub/Sub topic creates a linked Pub/Sub subscription. This applies to v1 only: the v1beta1 `SubscribeListingRequest` has only `destinationDataset`, so the v1beta1 method subscribes only to listings for a BigQuery dataset.
- Corrected from the Discovery document: `analyticshub.projects.locations.dataExchanges.listSubscriptions` and `analyticshub.projects.locations.dataExchanges.listings.listSubscriptions` share the URL template `v1/{+resource}:listSubscriptions`, the description "Lists all subscriptions on a given Data Exchange or Listing." and the `resource` description "Required. Resource name of the requested target. This resource may be either a Listing or a DataExchange. e.g. projects/123/locations/us/dataExchanges/456 OR e.g. projects/123/locations/us/dataExchanges/456/listings/789". Their `resource` path patterns differ (`^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+$` and `^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+/listings/[^/]+$`), so on this page each method's description and `resource` example are limited to the resource its pattern accepts..
- `analyticshub.projects.locations.dataExchanges.subscribe`, `analyticshub.projects.locations.subscriptions.delete` and `analyticshub.projects.locations.subscriptions.refresh` return a long-running `Operation`. The Discovery documents of this API define no `operations` resource, so this page lists no method that gets the operation. The returned `Operation` is its state at the time of the response: if `done` is `true`, either `error` or `response` is set; if `done` is `false`, the operation is still in progress, and the methods on this page and that first response alone cannot confirm that it finished or failed (official reference: https://docs.cloud.google.com/bigquery/docs/reference/analytics-hub/rest/v1/Operation , retrieved 2026-11-20).
- Source: https://analyticshub.googleapis.com/$discovery/rest?version=v1, https://analyticshub.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
