---
source: https://essentialcontacts.googleapis.com/$discovery/rest?version=v1
---

# Essential Contacts API REST API (essentialcontacts)

## Signature / Usage

Base URL: `https://essentialcontacts.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `essentialcontacts.folders.contacts.compute`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+parent}/contacts:compute`
- Lists all contacts for the resource that are subscribed to the specified notification categories, including contacts inherited from any parent resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1ComputeContactsResponse`

### `essentialcontacts.folders.contacts.create`

- Versions: v1
- `POST https://essentialcontacts.googleapis.com/v1/{+parent}/contacts`
- Adds a new contact for a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1Contact`; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.folders.contacts.delete`

- Versions: v1
- `DELETE https://essentialcontacts.googleapis.com/v1/{+name}`
- Deletes a contact.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `essentialcontacts.folders.contacts.get`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+name}`
- Gets a single contact.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.folders.contacts.list`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+parent}/contacts`
- Lists the contacts that have been set on a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1ListContactsResponse`

### `essentialcontacts.folders.contacts.patch`

- Versions: v1
- `PATCH https://essentialcontacts.googleapis.com/v1/{+name}`
- Updates a contact. Note: A contact's email address cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1Contact`; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.folders.contacts.sendTestMessage`

- Versions: v1
- `POST https://essentialcontacts.googleapis.com/v1/{+resource}/contacts:sendTestMessage`
- Allows a contact admin to send a test message to contact to verify that it has been configured correctly.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://essentialcontacts.googleapis.com/v1/folders/{foldersId}/contacts:sendTestMessage`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1SendTestMessageRequest`; Response: `GoogleProtobufEmpty`

### `essentialcontacts.organizations.contacts.compute`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+parent}/contacts:compute`
- Lists all contacts for the resource that are subscribed to the specified notification categories, including contacts inherited from any parent resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1ComputeContactsResponse`

### `essentialcontacts.organizations.contacts.create`

- Versions: v1
- `POST https://essentialcontacts.googleapis.com/v1/{+parent}/contacts`
- Adds a new contact for a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1Contact`; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.organizations.contacts.delete`

- Versions: v1
- `DELETE https://essentialcontacts.googleapis.com/v1/{+name}`
- Deletes a contact.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `essentialcontacts.organizations.contacts.get`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+name}`
- Gets a single contact.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.organizations.contacts.list`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+parent}/contacts`
- Lists the contacts that have been set on a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1ListContactsResponse`

### `essentialcontacts.organizations.contacts.patch`

- Versions: v1
- `PATCH https://essentialcontacts.googleapis.com/v1/{+name}`
- Updates a contact. Note: A contact's email address cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1Contact`; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.organizations.contacts.sendTestMessage`

- Versions: v1
- `POST https://essentialcontacts.googleapis.com/v1/{+resource}/contacts:sendTestMessage`
- Allows a contact admin to send a test message to contact to verify that it has been configured correctly.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://essentialcontacts.googleapis.com/v1/organizations/{organizationsId}/contacts:sendTestMessage`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1SendTestMessageRequest`; Response: `GoogleProtobufEmpty`

### `essentialcontacts.projects.contacts.compute`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+parent}/contacts:compute`
- Lists all contacts for the resource that are subscribed to the specified notification categories, including contacts inherited from any parent resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1ComputeContactsResponse`

### `essentialcontacts.projects.contacts.create`

- Versions: v1
- `POST https://essentialcontacts.googleapis.com/v1/{+parent}/contacts`
- Adds a new contact for a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1Contact`; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.projects.contacts.delete`

- Versions: v1
- `DELETE https://essentialcontacts.googleapis.com/v1/{+name}`
- Deletes a contact.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `essentialcontacts.projects.contacts.get`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+name}`
- Gets a single contact.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.projects.contacts.list`

- Versions: v1
- `GET https://essentialcontacts.googleapis.com/v1/{+parent}/contacts`
- Lists the contacts that have been set on a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudEssentialcontactsV1ListContactsResponse`

### `essentialcontacts.projects.contacts.patch`

- Versions: v1
- `PATCH https://essentialcontacts.googleapis.com/v1/{+name}`
- Updates a contact. Note: A contact's email address cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1Contact`; Response: `GoogleCloudEssentialcontactsV1Contact`

### `essentialcontacts.projects.contacts.sendTestMessage`

- Versions: v1
- `POST https://essentialcontacts.googleapis.com/v1/{+resource}/contacts:sendTestMessage`
- Allows a contact admin to send a test message to contact to verify that it has been configured correctly.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://essentialcontacts.googleapis.com/v1/projects/{projectsId}/contacts:sendTestMessage`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudEssentialcontactsV1SendTestMessageRequest`; Response: `GoogleProtobufEmpty`

### Example request

Generated from the Discovery entry of `essentialcontacts.folders.contacts.compute` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/contacts:compute HTTP/1.1
Host: essentialcontacts.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `essentialcontacts.folders.contacts.compute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the resource to compute contacts for. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.compute`), `projects/{project}` (route of `essentialcontacts.projects.contacts.compute`) name other routes, not this method (see Notes). |
| `notificationCategories` | query | repeated string enum | no | The categories of notifications to compute contacts for. If ALL is included in this list, contacts subscribed to any notification category will be returned. Values: `NOTIFICATION_CATEGORY_UNSPECIFIED`, `ALL`, `SUSPENSION`, `SECURITY`, `TECHNICAL`, `BILLING`, `LEGAL`, `PRODUCT_UPDATES`, `TECHNICAL_INCIDENTS`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. If not specified, the default page_size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ComputeContactsResponse`). |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ComputeContactsResponse`); pass its value as `pageToken`. |

### `essentialcontacts.folders.contacts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to save this contact for. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.create`), `projects/{project}` (route of `essentialcontacts.projects.contacts.create`) name other routes, not this method (see Notes). |

### `essentialcontacts.folders.contacts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the contact to delete. Format: organizations/{organization}/contacts/{contact}, folders/{folder}/contacts/{contact} or projects/{project}/contacts/{contact} (where {project} is the project number). Format for this method (from its `flatPath`): `folders/{foldersId}/contacts/{contactsId}`. In the text, `organizations/{organization}/contacts/{contact}` (route of `essentialcontacts.organizations.contacts.delete`), `projects/{project}/contacts/{contact}` (route of `essentialcontacts.projects.contacts.delete`) name other routes, not this method (see Notes). |

### `essentialcontacts.folders.contacts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the contact to retrieve. Format: organizations/{organization}/contacts/{contact}, folders/{folder}/contacts/{contact} or projects/{project}/contacts/{contact} (where {project} is the project number). Format for this method (from its `flatPath`): `folders/{foldersId}/contacts/{contactsId}`. In the text, `organizations/{organization}/contacts/{contact}` (route of `essentialcontacts.organizations.contacts.get`), `projects/{project}/contacts/{contact}` (route of `essentialcontacts.projects.contacts.get`) name other routes, not this method (see Notes). |

### `essentialcontacts.folders.contacts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.list`), `projects/{project}` (route of `essentialcontacts.projects.contacts.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. If not specified, the default page_size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ListContactsResponse`). |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ListContactsResponse`); pass its value as `pageToken`. |

### `essentialcontacts.folders.contacts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The identifier for the contact. Format: {resource_type}/{resource_id}/contacts/{contact_id}. Format for this method (from its `flatPath`): `folders/{foldersId}/contacts/{contactsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The update mask applied to the resource. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `essentialcontacts.folders.contacts.sendTestMessage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The name of the resource to send the test message for. All contacts must either be set directly on this resource or inherited from another resource that is an ancestor of this one. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.sendTestMessage`), `projects/{project}` (route of `essentialcontacts.projects.contacts.sendTestMessage`) name other routes, not this method (see Notes). |

### `essentialcontacts.organizations.contacts.compute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the resource to compute contacts for. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder}` (route of `essentialcontacts.folders.contacts.compute`), `projects/{project}` (route of `essentialcontacts.projects.contacts.compute`) name other routes, not this method (see Notes). |
| `notificationCategories` | query | repeated string enum | no | The categories of notifications to compute contacts for. If ALL is included in this list, contacts subscribed to any notification category will be returned. Values: `NOTIFICATION_CATEGORY_UNSPECIFIED`, `ALL`, `SUSPENSION`, `SECURITY`, `TECHNICAL`, `BILLING`, `LEGAL`, `PRODUCT_UPDATES`, `TECHNICAL_INCIDENTS`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. If not specified, the default page_size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ComputeContactsResponse`). |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ComputeContactsResponse`); pass its value as `pageToken`. |

### `essentialcontacts.organizations.contacts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to save this contact for. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder}` (route of `essentialcontacts.folders.contacts.create`), `projects/{project}` (route of `essentialcontacts.projects.contacts.create`) name other routes, not this method (see Notes). |

### `essentialcontacts.organizations.contacts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the contact to delete. Format: organizations/{organization}/contacts/{contact}, folders/{folder}/contacts/{contact} or projects/{project}/contacts/{contact} (where {project} is the project number). Format for this method (from its `flatPath`): `organizations/{organizationsId}/contacts/{contactsId}`. In the text, `folders/{folder}/contacts/{contact}` (route of `essentialcontacts.folders.contacts.delete`), `projects/{project}/contacts/{contact}` (route of `essentialcontacts.projects.contacts.delete`) name other routes, not this method (see Notes). |

### `essentialcontacts.organizations.contacts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the contact to retrieve. Format: organizations/{organization}/contacts/{contact}, folders/{folder}/contacts/{contact} or projects/{project}/contacts/{contact} (where {project} is the project number). Format for this method (from its `flatPath`): `organizations/{organizationsId}/contacts/{contactsId}`. In the text, `folders/{folder}/contacts/{contact}` (route of `essentialcontacts.folders.contacts.get`), `projects/{project}/contacts/{contact}` (route of `essentialcontacts.projects.contacts.get`) name other routes, not this method (see Notes). |

### `essentialcontacts.organizations.contacts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder}` (route of `essentialcontacts.folders.contacts.list`), `projects/{project}` (route of `essentialcontacts.projects.contacts.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. If not specified, the default page_size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ListContactsResponse`). |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ListContactsResponse`); pass its value as `pageToken`. |

### `essentialcontacts.organizations.contacts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The identifier for the contact. Format: {resource_type}/{resource_id}/contacts/{contact_id}. Format for this method (from its `flatPath`): `organizations/{organizationsId}/contacts/{contactsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The update mask applied to the resource. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `essentialcontacts.organizations.contacts.sendTestMessage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The name of the resource to send the test message for. All contacts must either be set directly on this resource or inherited from another resource that is an ancestor of this one. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder}` (route of `essentialcontacts.folders.contacts.sendTestMessage`), `projects/{project}` (route of `essentialcontacts.projects.contacts.sendTestMessage`) name other routes, not this method (see Notes). |

### `essentialcontacts.projects.contacts.compute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the resource to compute contacts for. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.compute`), `folders/{folder}` (route of `essentialcontacts.folders.contacts.compute`) name other routes, not this method (see Notes). |
| `notificationCategories` | query | repeated string enum | no | The categories of notifications to compute contacts for. If ALL is included in this list, contacts subscribed to any notification category will be returned. Values: `NOTIFICATION_CATEGORY_UNSPECIFIED`, `ALL`, `SUSPENSION`, `SECURITY`, `TECHNICAL`, `BILLING`, `LEGAL`, `PRODUCT_UPDATES`, `TECHNICAL_INCIDENTS`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. If not specified, the default page_size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ComputeContactsResponse`). |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ComputeContactsResponse`); pass its value as `pageToken`. |

### `essentialcontacts.projects.contacts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to save this contact for. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.create`), `folders/{folder}` (route of `essentialcontacts.folders.contacts.create`) name other routes, not this method (see Notes). |

### `essentialcontacts.projects.contacts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the contact to delete. Format: organizations/{organization}/contacts/{contact}, folders/{folder}/contacts/{contact} or projects/{project}/contacts/{contact} (where {project} is the project number). Format for this method (from its `flatPath`): `projects/{projectsId}/contacts/{contactsId}`. In the text, `organizations/{organization}/contacts/{contact}` (route of `essentialcontacts.organizations.contacts.delete`), `folders/{folder}/contacts/{contact}` (route of `essentialcontacts.folders.contacts.delete`) name other routes, not this method (see Notes). |

### `essentialcontacts.projects.contacts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the contact to retrieve. Format: organizations/{organization}/contacts/{contact}, folders/{folder}/contacts/{contact} or projects/{project}/contacts/{contact} (where {project} is the project number). Format for this method (from its `flatPath`): `projects/{projectsId}/contacts/{contactsId}`. In the text, `organizations/{organization}/contacts/{contact}` (route of `essentialcontacts.organizations.contacts.get`), `folders/{folder}/contacts/{contact}` (route of `essentialcontacts.folders.contacts.get`) name other routes, not this method (see Notes). |

### `essentialcontacts.projects.contacts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.list`), `folders/{folder}` (route of `essentialcontacts.folders.contacts.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of `next_page_token` in the response indicates that more results might be available. If not specified, the default page_size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ListContactsResponse`). |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters should be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudEssentialcontactsV1ListContactsResponse`); pass its value as `pageToken`. |

### `essentialcontacts.projects.contacts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The identifier for the contact. Format: {resource_type}/{resource_id}/contacts/{contact_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/contacts/{contactsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The update mask applied to the resource. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `essentialcontacts.projects.contacts.sendTestMessage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The name of the resource to send the test message for. All contacts must either be set directly on this resource or inherited from another resource that is an ancestor of this one. Format: organizations/{organization}, folders/{folder} or projects/{project} (where {project} is the project number). Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `organizations/{organization}` (route of `essentialcontacts.organizations.contacts.sendTestMessage`), `folders/{folder}` (route of `essentialcontacts.folders.contacts.sendTestMessage`) name other routes, not this method (see Notes). |

## Notes

- Generated from the Discovery document(s) v1 of `essentialcontacts` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/essentialcontacts.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260319) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/essentialcontacts.v1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/essentialcontacts/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `essentialcontacts.folders.contacts.patch`, `name` in `essentialcontacts.organizations.contacts.patch`, `name` in `essentialcontacts.projects.contacts.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Added to the Discovery description: the `pageToken` rows of `essentialcontacts.folders.contacts.compute`, `essentialcontacts.folders.contacts.list`, `essentialcontacts.organizations.contacts.compute`, `essentialcontacts.organizations.contacts.list`, `essentialcontacts.projects.contacts.compute` and `essentialcontacts.projects.contacts.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Added to the Discovery description: the `pageSize` rows of `essentialcontacts.folders.contacts.compute`, `essentialcontacts.folders.contacts.list`, `essentialcontacts.organizations.contacts.compute`, `essentialcontacts.organizations.contacts.list`, `essentialcontacts.projects.contacts.compute` and `essentialcontacts.projects.contacts.list` end with "In the REST JSON response the field is `nextPageToken` (...)."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://essentialcontacts.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
