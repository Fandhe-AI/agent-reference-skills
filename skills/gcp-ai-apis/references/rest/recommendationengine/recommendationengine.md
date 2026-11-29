---
source: https://recommendationengine.googleapis.com/$discovery/rest?version=v1beta1
---

# Recommendations AI (Beta) REST API (recommendationengine)

## Signature / Usage

Base URL: `https://recommendationengine.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1beta1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version (look the type name up in the `schemas` section of the pinned Discovery document of that version, linked on the `Generated from` line in Notes), a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `recommendationengine.projects.locations.catalogs.catalogItems.create`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/catalogItems`
- Creates a catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1CatalogItem`; Response: `GoogleCloudRecommendationengineV1beta1CatalogItem`

### `recommendationengine.projects.locations.catalogs.catalogItems.delete`

- Versions: v1beta1
- `DELETE https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Deletes a catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `recommendationengine.projects.locations.catalogs.catalogItems.get`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Gets a specific catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommendationengineV1beta1CatalogItem`

### `recommendationengine.projects.locations.catalogs.catalogItems.import`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/catalogItems:import`
- Bulk import of multiple catalog items. Request processing may be synchronous. No partial updating supported. Non-existing items will be created. Operation.response is of type ImportResponse. Note that it is possible for a subset of the items to be successfully updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1ImportCatalogItemsRequest`; Response: `GoogleLongrunningOperation`

### `recommendationengine.projects.locations.catalogs.catalogItems.list`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+parent}/catalogItems`
- Gets a list of catalog items.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommendationengineV1beta1ListCatalogItemsResponse`

### `recommendationengine.projects.locations.catalogs.catalogItems.patch`

- Versions: v1beta1
- `PATCH https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Updates a catalog item. Partial updating is supported. Non-existing items will be created.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1CatalogItem`; Response: `GoogleCloudRecommendationengineV1beta1CatalogItem`

### `recommendationengine.projects.locations.catalogs.eventStores.operations.get`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `recommendationengine.projects.locations.catalogs.eventStores.operations.list`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `recommendationengine.projects.locations.catalogs.eventStores.placements.predict`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+name}:predict`
- Makes a recommendation prediction. If using API Key based authentication, the API Key must be registered using the PredictionApiKeyRegistry service. Learn more (https://cloud.google.com/recommendations-ai/docs/setting-up#register-key).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1PredictRequest`; Response: `GoogleCloudRecommendationengineV1beta1PredictResponse`

### `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.create`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/predictionApiKeyRegistrations`
- Register an API key for use with predict method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1CreatePredictionApiKeyRegistrationRequest`; Response: `GoogleCloudRecommendationengineV1beta1PredictionApiKeyRegistration`

### `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.delete`

- Versions: v1beta1
- `DELETE https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Unregister an apiKey from using for predict method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.list`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+parent}/predictionApiKeyRegistrations`
- List the registered apiKeys for use with predict method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommendationengineV1beta1ListPredictionApiKeyRegistrationsResponse`

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.collect`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+parent}/userEvents:collect`
- Writes a single user event from the browser. This uses a GET request to due to browser restriction of POST-ing to a 3rd party domain. This method is used only by the Recommendations AI JavaScript pixel. Users should not call this method directly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.import`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/userEvents:import`
- Bulk import of User events. Request processing might be synchronous. Events that already exist are skipped. Use this method for backfilling historical user events. Operation.response is of type ImportResponse. Note that it is possible for a subset of the items to be successfully inserted. Operation.metadata is of type ImportMetadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1ImportUserEventsRequest`; Response: `GoogleLongrunningOperation`

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.list`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+parent}/userEvents`
- Gets a list of user events within a time range, with potential filtering. The method does not list unjoined user events. Unjoined user event definition: when a user event is ingested from Recommendations AI User Event APIs, the catalog item included in the user event is connected with the current catalog. If a catalog item of the ingested event is not in the current catalog, it could lead to degraded model quality. This is called an unjoined event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommendationengineV1beta1ListUserEventsResponse`

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.purge`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/userEvents:purge`
- Deletes permanently all user events specified by the filter provided. Depending on the number of events specified by the filter, this operation could take hours or days to complete. To test a filter, use the list command first.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1PurgeUserEventsRequest`; Response: `GoogleLongrunningOperation`

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.rejoin`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/userEvents:rejoin`
- Triggers a user event rejoin operation with latest catalog data. Events will not be annotated with detailed catalog information if catalog item is missing at the time the user event is ingested, and these events are stored as unjoined events with a limited usage on training and serving. This API can be used to trigger a 'join' operation on specified events with latest version of catalog items. It can also be used to correct events joined with wrong catalog items.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1RejoinUserEventsRequest`; Response: `GoogleLongrunningOperation`

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.write`

- Versions: v1beta1
- `POST https://recommendationengine.googleapis.com/v1beta1/{+parent}/userEvents:write`
- Writes a single user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1UserEvent`; Response: `GoogleCloudRecommendationengineV1beta1UserEvent`

### `recommendationengine.projects.locations.catalogs.list`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+parent}/catalogs`
- Lists all the catalog configurations associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommendationengineV1beta1ListCatalogsResponse`

### `recommendationengine.projects.locations.catalogs.operations.get`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `recommendationengine.projects.locations.catalogs.operations.list`

- Versions: v1beta1
- `GET https://recommendationengine.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `recommendationengine.projects.locations.catalogs.patch`

- Versions: v1beta1
- `PATCH https://recommendationengine.googleapis.com/v1beta1/{+name}`
- Updates the catalog configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecommendationengineV1beta1Catalog`; Response: `GoogleCloudRecommendationengineV1beta1Catalog`

### Example request

Generated from the Discovery entry of `recommendationengine.projects.locations.catalogs.catalogItems.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1beta1/projects/PROJECT/locations/LOCATION/catalogs/CATALOG/catalogItems/CATALOG_ITEM HTTP/1.1
Host: recommendationengine.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `recommendationengine.projects.locations.catalogs.catalogItems.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog resource name, such as `projects/*/locations/global/catalogs/default_catalog`. |

### `recommendationengine.projects.locations.catalogs.catalogItems.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of catalog item, such as `projects/*/locations/global/catalogs/default_catalog/catalogItems/some_catalog_item_id`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/catalogItems/{catalogItemsId}`. |

### `recommendationengine.projects.locations.catalogs.catalogItems.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of catalog item. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/catalogItems/{catalogItemsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `recommendationengine.projects.locations.catalogs.catalogItems.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. `projects/1234/locations/global/catalogs/default_catalog` If no updateMask is specified, requires catalogItems.create permission. If updateMask is specified, requires catalogItems.update permission. |

### `recommendationengine.projects.locations.catalogs.catalogItems.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent catalog resource name, such as `projects/*/locations/global/catalogs/default_catalog`. |
| `filter` | query | string | no | Optional. Use of this field is not supported by version v1beta1. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return per page. If zero, the service will choose a reasonable default. |
| `pageToken` | query | string | no | Optional. The previous ListCatalogItemsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommendationengineV1beta1ListCatalogItemsResponse`); pass its value as `pageToken`. |

### `recommendationengine.projects.locations.catalogs.catalogItems.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of catalog item, such as `projects/*/locations/global/catalogs/default_catalog/catalogItems/some_catalog_item_id`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/catalogItems/{catalogItemsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided 'item' to update. If not set, will by default update all fields. |

### `recommendationengine.projects.locations.catalogs.eventStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/eventStores/{eventStoresId}/operations/{operationsId}`. |

### `recommendationengine.projects.locations.catalogs.eventStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/eventStores/{eventStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `recommendationengine.projects.locations.catalogs.eventStores.placements.predict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/eventStores/{eventStoresId}/placements/{placementsId}`. |

### `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource path. `projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store`. |

### `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The API key to unregister including full resource path. `projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store/predictionApiKeyRegistrations/<YOUR_API_KEY>` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/eventStores/{eventStoresId}/predictionApiKeyRegistrations/{predictionApiKeyRegistrationsId}`. |

### `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent placement resource name such as `projects/1234/locations/global/catalogs/default_catalog/eventStores/default_event_store` |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return per page. If unset, the service will choose a reasonable default. |
| `pageToken` | query | string | no | Optional. The previous `ListPredictionApiKeyRegistration.nextPageToken`. |

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.collect` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent eventStore name, such as `projects/1234/locations/global/catalogs/default_catalog/eventStores/default_event_store`. |
| `ets` | query | string (int64) | no | Optional. The event timestamp in milliseconds. This prevents browser caching of otherwise identical get requests. The name is abbreviated to reduce the payload bytes. |
| `uri` | query | string | no | Optional. The url including cgi-parameters but excluding the hash fragment. The URL must be truncated to 1.5K bytes to conservatively be under the 2K bytes. This is often more useful than the referer url, because many browsers only send the domain for 3rd party requests. |
| `userEvent` | query | string | yes | Required. URL encoded UserEvent proto. |

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. `projects/1234/locations/global/catalogs/default_catalog/eventStores/default_event_store` |

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent eventStore resource name, such as `projects/*/locations/*/catalogs/default_catalog/eventStores/default_event_store`. |
| `filter` | query | string | no | Optional. Filtering expression to specify restrictions over returned events. This is a sequence of terms, where each term applies some kind of a restriction to the returned user events. Use this expression to restrict results to a specific time range, or filter events by eventType. eg: eventTime > "2012-04-23T18:25:43.511Z" eventsMissingCatalogItems eventTime<"2012-04-23T18:25:43.511Z" eventType=search We expect only 3 types of fields: \* eventTime: this can be specified a maximum of 2 times, once with a less than operator and once with a greater than operator. The eventTime restrict should result in one contiguous valid eventTime range. \* eventType: only 1 eventType restriction can be specified. \* eventsMissingCatalogItems: specififying this will restrict results to events for which catalog items were not found in the catalog. The default behavior is to return only those events for which catalog items were found. Some examples of valid filters expressions: \* Example 1: eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" \* Example 2: eventTime > "2012-04-23T18:25:43.511Z" eventType = detail-page-view \* Example 3: eventsMissingCatalogItems eventType = search eventTime < "2018-04-23T18:30:43.511Z" \* Example 4: eventTime > "2012-04-23T18:25:43.511Z" \* Example 5: eventType = search \* Example 6: eventsMissingCatalogItems |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return per page. If zero, the service will choose a reasonable default. |
| `pageToken` | query | string | no | Optional. The previous ListUserEventsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommendationengineV1beta1ListUserEventsResponse`); pass its value as `pageToken`. |

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the event_store under which the events are created. The format is `projects/${projectId}/locations/global/catalogs/${catalogId}/eventStores/${eventStoreId}` |

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.rejoin` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of user event, such as `projects/*/locations/*/catalogs/default_catalog/eventStores/default_event_store`. |

### `recommendationengine.projects.locations.catalogs.eventStores.userEvents.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent eventStore resource name, such as "projects/1234/locations/global/catalogs/default_catalog/eventStores/default_event_store". |

### `recommendationengine.projects.locations.catalogs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The account resource name with an associated location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListCatalogs` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommendationengineV1beta1ListCatalogsResponse`); pass its value as `pageToken`. |

### `recommendationengine.projects.locations.catalogs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}/operations/{operationsId}`. |

### `recommendationengine.projects.locations.catalogs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `recommendationengine.projects.locations.catalogs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The fully qualified resource name of the catalog. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/catalogs/{catalogsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided 'catalog' to update. If not set, will only update the catalog_item_level_config field. Currently only fields that can be updated are catalog_item_level_config. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `recommendationengine` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/recommendationengine.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20251113) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/recommendationengine.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are defined in the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Corrected from the source proto: Discovery dropped the `<YOUR_API_KEY>` placeholder at the end of the `name` example of `recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.delete`; in google/cloud/recommendationengine/v1beta1/prediction_apikey_registry_service.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/recommendationengine/v1beta1/prediction_apikey_registry_service.proto) it is `projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store/predictionApiKeyRegistrations/<YOUR_API_KEY>`.
- Source: https://recommendationengine.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
