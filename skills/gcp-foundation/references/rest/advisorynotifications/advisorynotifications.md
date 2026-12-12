---
source: https://advisorynotifications.googleapis.com/$discovery/rest?version=v1
---

# Advisory Notifications API REST API (advisorynotifications)

## Signature / Usage

Base URL: `https://advisorynotifications.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `advisorynotifications.organizations.locations.getSettings`

- Versions: v1
- `GET https://advisorynotifications.googleapis.com/v1/{+name}`
- Get notification settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAdvisorynotificationsV1Settings`

### `advisorynotifications.organizations.locations.notifications.get`

- Versions: v1
- `GET https://advisorynotifications.googleapis.com/v1/{+name}`
- Gets a notification.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAdvisorynotificationsV1Notification`

### `advisorynotifications.organizations.locations.notifications.list`

- Versions: v1
- `GET https://advisorynotifications.googleapis.com/v1/{+parent}/notifications`
- Lists notifications under a given parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAdvisorynotificationsV1ListNotificationsResponse`

### `advisorynotifications.organizations.locations.updateSettings`

- Versions: v1
- `PATCH https://advisorynotifications.googleapis.com/v1/{+name}`
- Update notification settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAdvisorynotificationsV1Settings`; Response: `GoogleCloudAdvisorynotificationsV1Settings`

### `advisorynotifications.projects.locations.getSettings`

- Versions: v1
- `GET https://advisorynotifications.googleapis.com/v1/{+name}`
- Get notification settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAdvisorynotificationsV1Settings`

### `advisorynotifications.projects.locations.notifications.get`

- Versions: v1
- `GET https://advisorynotifications.googleapis.com/v1/{+name}`
- Gets a notification.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAdvisorynotificationsV1Notification`

### `advisorynotifications.projects.locations.notifications.list`

- Versions: v1
- `GET https://advisorynotifications.googleapis.com/v1/{+parent}/notifications`
- Lists notifications under a given parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAdvisorynotificationsV1ListNotificationsResponse`

### `advisorynotifications.projects.locations.updateSettings`

- Versions: v1
- `PATCH https://advisorynotifications.googleapis.com/v1/{+name}`
- Update notification settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAdvisorynotificationsV1Settings`; Response: `GoogleCloudAdvisorynotificationsV1Settings`

### Example request

Generated from the Discovery entry of `advisorynotifications.organizations.locations.getSettings` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION/settings HTTP/1.1
Host: advisorynotifications.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `advisorynotifications.organizations.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the settings to retrieve. Format: organizations/{organization}/locations/{location}/settings or projects/{projects}/locations/{location}/settings. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/settings`. In the text, `projects/{projects}/locations/{location}/settings` (route of `advisorynotifications.projects.locations.getSettings`) names another route, not this method (see Notes). |

### `advisorynotifications.organizations.locations.notifications.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the notification to retrieve. Format: organizations/{organization}/locations/{location}/notifications/{notification} or projects/{projects}/locations/{location}/notifications/{notification}. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/notifications/{notificationsId}`. In the text, `projects/{projects}/locations/{location}/notifications/{notification}` (route of `advisorynotifications.projects.locations.notifications.get`) names another route, not this method (see Notes). |
| `languageCode` | query | string | no | ISO code for requested localization language. If unset, will be interpereted as "en". If the requested language is valid, but not supported for this notification, English will be returned with an "Not applicable" LocalizationState. If the ISO code is invalid (i.e. not a real language), this RPC will throw an error. |

### `advisorynotifications.organizations.locations.notifications.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of notifications. Must be of the form "organizations/{organization}/locations/{location}" or "projects/{project}/locations/{location}". Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project}/locations/{location}` (route of `advisorynotifications.projects.locations.notifications.list`) names another route, not this method (see Notes). |
| `languageCode` | query | string | no | ISO code for requested localization language. If unset, will be interpereted as "en". If the requested language is valid, but not supported for this notification, English will be returned with an "Not applicable" LocalizationState. If the ISO code is invalid (i.e. not a real language), this RPC will throw an error. |
| `pageSize` | query | integer (int32) | no | The maximum number of notifications to return. The service may return fewer than this value. If unspecified or equal to 0, at most 50 notifications will be returned. The maximum value is 50; values above 50 will be coerced to 50. |
| `pageToken` | query | string | no | A page token returned from a previous request. When paginating, all other parameters provided in the request must match the call that returned the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAdvisorynotificationsV1ListNotificationsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Specifies which parts of the notification resource should be returned in the response. Values: `NOTIFICATION_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `advisorynotifications.organizations.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the settings to retrieve. Format: organizations/{organization}/locations/{location}/settings or projects/{projects}/locations/{location}/settings. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/settings`. In the text, `projects/{projects}/locations/{location}/settings` (route of `advisorynotifications.projects.locations.updateSettings`) names another route, not this method (see Notes). |

### `advisorynotifications.projects.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the settings to retrieve. Format: organizations/{organization}/locations/{location}/settings or projects/{projects}/locations/{location}/settings. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. In the text, `organizations/{organization}/locations/{location}/settings` (route of `advisorynotifications.organizations.locations.getSettings`) names another route, not this method (see Notes). |

### `advisorynotifications.projects.locations.notifications.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the notification to retrieve. Format: organizations/{organization}/locations/{location}/notifications/{notification} or projects/{projects}/locations/{location}/notifications/{notification}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notifications/{notificationsId}`. In the text, `organizations/{organization}/locations/{location}/notifications/{notification}` (route of `advisorynotifications.organizations.locations.notifications.get`) names another route, not this method (see Notes). |
| `languageCode` | query | string | no | ISO code for requested localization language. If unset, will be interpereted as "en". If the requested language is valid, but not supported for this notification, English will be returned with an "Not applicable" LocalizationState. If the ISO code is invalid (i.e. not a real language), this RPC will throw an error. |

### `advisorynotifications.projects.locations.notifications.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of notifications. Must be of the form "organizations/{organization}/locations/{location}" or "projects/{project}/locations/{location}". Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization}/locations/{location}` (route of `advisorynotifications.organizations.locations.notifications.list`) names another route, not this method (see Notes). |
| `languageCode` | query | string | no | ISO code for requested localization language. If unset, will be interpereted as "en". If the requested language is valid, but not supported for this notification, English will be returned with an "Not applicable" LocalizationState. If the ISO code is invalid (i.e. not a real language), this RPC will throw an error. |
| `pageSize` | query | integer (int32) | no | The maximum number of notifications to return. The service may return fewer than this value. If unspecified or equal to 0, at most 50 notifications will be returned. The maximum value is 50; values above 50 will be coerced to 50. |
| `pageToken` | query | string | no | A page token returned from a previous request. When paginating, all other parameters provided in the request must match the call that returned the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAdvisorynotificationsV1ListNotificationsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Specifies which parts of the notification resource should be returned in the response. Values: `NOTIFICATION_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `advisorynotifications.projects.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the settings to retrieve. Format: organizations/{organization}/locations/{location}/settings or projects/{projects}/locations/{location}/settings. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. In the text, `organizations/{organization}/locations/{location}/settings` (route of `advisorynotifications.organizations.locations.updateSettings`) names another route, not this method (see Notes). |

## Notes

- Generated from the Discovery document(s) v1 of `advisorynotifications` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/advisorynotifications.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20240707) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/advisorynotifications.v1.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/advisorynotifications/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of `advisorynotifications.organizations.locations.notifications.list` and `advisorynotifications.projects.locations.notifications.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://advisorynotifications.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
