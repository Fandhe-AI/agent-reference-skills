---
source: https://accessapproval.googleapis.com/$discovery/rest?version=v1
---

# Access Approval API REST API (accessapproval)

## Signature / Usage

Base URL: `https://accessapproval.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `accessapproval.folders.approvalRequests.approve`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:approve`
- Approves a request and returns the updated ApprovalRequest. Returns NOT_FOUND if the request does not exist. Returns FAILED_PRECONDITION if the request exists but is not in a pending state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApproveApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.folders.approvalRequests.dismiss`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:dismiss`
- Dismisses a request. Returns the updated ApprovalRequest. NOTE: When a request is dismissed, it is considered ignored. Dismissing a request does not prevent access granted by other Access Approval requests. Returns NOT_FOUND if the request does not exist. Returns FAILED_PRECONDITION if the request exists but is not in a pending state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DismissApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.folders.approvalRequests.get`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Gets an approval request. Returns NOT_FOUND if the request does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApprovalRequest`

### `accessapproval.folders.approvalRequests.invalidate`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:invalidate`
- Invalidates an existing ApprovalRequest. Returns the updated ApprovalRequest. NOTE: This action revokes Google access based on this approval request. If the resource has other active approvals, access will remain granted. Returns FAILED_PRECONDITION if the request exists but is not in an approved state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InvalidateApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.folders.approvalRequests.list`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+parent}/approvalRequests`
- Lists approval requests associated with a project, folder, or organization. Approval requests can be filtered by state (pending, active, dismissed). The order is reverse chronological.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListApprovalRequestsResponse`

### `accessapproval.folders.deleteAccessApprovalSettings`

- Versions: v1
- `DELETE https://accessapproval.googleapis.com/v1/{+name}`
- Deletes the settings associated with a project, folder, or organization. This will have the effect of disabling Access Approval for the resource. Access Approval may remain active based on parent resource settings. To confirm the effective settings, call GetAccessApprovalSettings and verify effective setting is disabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `accessapproval.folders.getAccessApprovalSettings`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Gets the Access Approval settings associated with a project, folder, or organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessApprovalSettings`

### `accessapproval.folders.getServiceAccount`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Retrieves the service account that is used by Access Approval to access KMS keys for signing approved approval requests.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessApprovalServiceAccount`

### `accessapproval.folders.updateAccessApprovalSettings`

- Versions: v1
- `PATCH https://accessapproval.googleapis.com/v1/{+name}`
- Updates the settings associated with a project, folder, or organization. Settings to update are determined by the value of field_mask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessApprovalSettings`; Response: `AccessApprovalSettings`

### `accessapproval.organizations.approvalRequests.approve`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:approve`
- Approves a request and returns the updated ApprovalRequest. Returns NOT_FOUND if the request does not exist. Returns FAILED_PRECONDITION if the request exists but is not in a pending state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApproveApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.organizations.approvalRequests.dismiss`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:dismiss`
- Dismisses a request. Returns the updated ApprovalRequest. NOTE: When a request is dismissed, it is considered ignored. Dismissing a request does not prevent access granted by other Access Approval requests. Returns NOT_FOUND if the request does not exist. Returns FAILED_PRECONDITION if the request exists but is not in a pending state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DismissApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.organizations.approvalRequests.get`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Gets an approval request. Returns NOT_FOUND if the request does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApprovalRequest`

### `accessapproval.organizations.approvalRequests.invalidate`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:invalidate`
- Invalidates an existing ApprovalRequest. Returns the updated ApprovalRequest. NOTE: This action revokes Google access based on this approval request. If the resource has other active approvals, access will remain granted. Returns FAILED_PRECONDITION if the request exists but is not in an approved state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InvalidateApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.organizations.approvalRequests.list`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+parent}/approvalRequests`
- Lists approval requests associated with a project, folder, or organization. Approval requests can be filtered by state (pending, active, dismissed). The order is reverse chronological.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListApprovalRequestsResponse`

### `accessapproval.organizations.deleteAccessApprovalSettings`

- Versions: v1
- `DELETE https://accessapproval.googleapis.com/v1/{+name}`
- Deletes the settings associated with a project, folder, or organization. This will have the effect of disabling Access Approval for the resource. Access Approval may remain active based on parent resource settings. To confirm the effective settings, call GetAccessApprovalSettings and verify effective setting is disabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `accessapproval.organizations.getAccessApprovalSettings`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Gets the Access Approval settings associated with a project, folder, or organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessApprovalSettings`

### `accessapproval.organizations.getServiceAccount`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Retrieves the service account that is used by Access Approval to access KMS keys for signing approved approval requests.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessApprovalServiceAccount`

### `accessapproval.organizations.updateAccessApprovalSettings`

- Versions: v1
- `PATCH https://accessapproval.googleapis.com/v1/{+name}`
- Updates the settings associated with a project, folder, or organization. Settings to update are determined by the value of field_mask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessApprovalSettings`; Response: `AccessApprovalSettings`

### `accessapproval.projects.approvalRequests.approve`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:approve`
- Approves a request and returns the updated ApprovalRequest. Returns NOT_FOUND if the request does not exist. Returns FAILED_PRECONDITION if the request exists but is not in a pending state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApproveApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.projects.approvalRequests.dismiss`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:dismiss`
- Dismisses a request. Returns the updated ApprovalRequest. NOTE: When a request is dismissed, it is considered ignored. Dismissing a request does not prevent access granted by other Access Approval requests. Returns NOT_FOUND if the request does not exist. Returns FAILED_PRECONDITION if the request exists but is not in a pending state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DismissApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.projects.approvalRequests.get`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Gets an approval request. Returns NOT_FOUND if the request does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApprovalRequest`

### `accessapproval.projects.approvalRequests.invalidate`

- Versions: v1
- `POST https://accessapproval.googleapis.com/v1/{+name}:invalidate`
- Invalidates an existing ApprovalRequest. Returns the updated ApprovalRequest. NOTE: This action revokes Google access based on this approval request. If the resource has other active approvals, access will remain granted. Returns FAILED_PRECONDITION if the request exists but is not in an approved state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InvalidateApprovalRequestMessage`; Response: `ApprovalRequest`

### `accessapproval.projects.approvalRequests.list`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+parent}/approvalRequests`
- Lists approval requests associated with a project, folder, or organization. Approval requests can be filtered by state (pending, active, dismissed). The order is reverse chronological.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListApprovalRequestsResponse`

### `accessapproval.projects.deleteAccessApprovalSettings`

- Versions: v1
- `DELETE https://accessapproval.googleapis.com/v1/{+name}`
- Deletes the settings associated with a project, folder, or organization. This will have the effect of disabling Access Approval for the resource. Access Approval may remain active based on parent resource settings. To confirm the effective settings, call GetAccessApprovalSettings and verify effective setting is disabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `accessapproval.projects.getAccessApprovalSettings`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Gets the Access Approval settings associated with a project, folder, or organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessApprovalSettings`

### `accessapproval.projects.getServiceAccount`

- Versions: v1
- `GET https://accessapproval.googleapis.com/v1/{+name}`
- Retrieves the service account that is used by Access Approval to access KMS keys for signing approved approval requests.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessApprovalServiceAccount`

### `accessapproval.projects.updateAccessApprovalSettings`

- Versions: v1
- `PATCH https://accessapproval.googleapis.com/v1/{+name}`
- Updates the settings associated with a project, folder, or organization. Settings to update are determined by the value of field_mask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessApprovalSettings`; Response: `AccessApprovalSettings`

### Example request

Generated from the Discovery entry of `accessapproval.folders.approvalRequests.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/approvalRequests/APPROVAL_REQUEST HTTP/1.1
Host: accessapproval.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `accessapproval.folders.approvalRequests.approve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the approval request to approve. Format for this method (from its `flatPath`): `folders/{foldersId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.folders.approvalRequests.dismiss` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the ApprovalRequest to dismiss. Format for this method (from its `flatPath`): `folders/{foldersId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.folders.approvalRequests.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the approval request to retrieve. Format: "{projects\|folders\|organizations}/{id}/approvalRequests/{approval_request}" Format for this method (from its `flatPath`): `folders/{foldersId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.folders.approvalRequests.invalidate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the ApprovalRequest to invalidate. Format for this method (from its `flatPath`): `folders/{foldersId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.folders.approvalRequests.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource. This may be "projects/{project}", "folders/{folder}", or "organizations/{organization}". Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `projects/{project}` (route of `accessapproval.projects.approvalRequests.list`), `organizations/{organization}` (route of `accessapproval.organizations.approvalRequests.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | A filter on the type of approval requests to retrieve. Must be one of the following values: \* \[not set\]: Requests that are pending or have active approvals. \* ALL: All requests. \* PENDING: Only pending requests. \* ACTIVE: Only active (i.e. currently approved) requests. \* DISMISSED: Only requests that have been dismissed, or requests that are not approved and past expiration. \* EXPIRED: Only requests that have been approved, and the approval has expired. \* HISTORY: Active, dismissed and expired requests. |
| `pageSize` | query | integer (int32) | no | Requested page size. |
| `pageToken` | query | string | no | A token identifying the page of results to return. In the REST JSON response the field is `nextPageToken` (`ListApprovalRequestsResponse`); pass its value as `pageToken`. |

### `accessapproval.folders.deleteAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the AccessApprovalSettings to delete. Format for this method (from its `flatPath`): `folders/{foldersId}/accessApprovalSettings`. |

### `accessapproval.folders.getAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the AccessApprovalSettings to retrieve. Format: "{projects\|folders\|organizations}/{id}/accessApprovalSettings" Format for this method (from its `flatPath`): `folders/{foldersId}/accessApprovalSettings`. |

### `accessapproval.folders.getServiceAccount` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the AccessApprovalServiceAccount to retrieve. Format for this method (from its `flatPath`): `folders/{foldersId}/serviceAccount`. |

### `accessapproval.folders.updateAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the settings. Format is one of: \* "projects/{project}/accessApprovalSettings" \* "folders/{folder}/accessApprovalSettings" \* "organizations/{organization}/accessApprovalSettings" Format for this method (from its `flatPath`): `folders/{foldersId}/accessApprovalSettings`. In the text, `projects/{project}/accessApprovalSettings` (route of `accessapproval.projects.updateAccessApprovalSettings`), `organizations/{organization}/accessApprovalSettings` (route of `accessapproval.organizations.updateAccessApprovalSettings`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the settings. Only the top level fields of AccessApprovalSettings (notification_emails & enrolled_services) are supported. For each field, if it is included, the currently stored value will be entirely overwritten with the value of the field passed in this request. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask If this field is left unset, only the notification_emails field will be updated. |

### `accessapproval.organizations.approvalRequests.approve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the approval request to approve. Format for this method (from its `flatPath`): `organizations/{organizationsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.organizations.approvalRequests.dismiss` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the ApprovalRequest to dismiss. Format for this method (from its `flatPath`): `organizations/{organizationsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.organizations.approvalRequests.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the approval request to retrieve. Format: "{projects\|folders\|organizations}/{id}/approvalRequests/{approval_request}" Format for this method (from its `flatPath`): `organizations/{organizationsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.organizations.approvalRequests.invalidate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the ApprovalRequest to invalidate. Format for this method (from its `flatPath`): `organizations/{organizationsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.organizations.approvalRequests.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource. This may be "projects/{project}", "folders/{folder}", or "organizations/{organization}". Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `projects/{project}` (route of `accessapproval.projects.approvalRequests.list`), `folders/{folder}` (route of `accessapproval.folders.approvalRequests.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | A filter on the type of approval requests to retrieve. Must be one of the following values: \* \[not set\]: Requests that are pending or have active approvals. \* ALL: All requests. \* PENDING: Only pending requests. \* ACTIVE: Only active (i.e. currently approved) requests. \* DISMISSED: Only requests that have been dismissed, or requests that are not approved and past expiration. \* EXPIRED: Only requests that have been approved, and the approval has expired. \* HISTORY: Active, dismissed and expired requests. |
| `pageSize` | query | integer (int32) | no | Requested page size. |
| `pageToken` | query | string | no | A token identifying the page of results to return. In the REST JSON response the field is `nextPageToken` (`ListApprovalRequestsResponse`); pass its value as `pageToken`. |

### `accessapproval.organizations.deleteAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the AccessApprovalSettings to delete. Format for this method (from its `flatPath`): `organizations/{organizationsId}/accessApprovalSettings`. |

### `accessapproval.organizations.getAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the AccessApprovalSettings to retrieve. Format: "{projects\|folders\|organizations}/{id}/accessApprovalSettings" Format for this method (from its `flatPath`): `organizations/{organizationsId}/accessApprovalSettings`. |

### `accessapproval.organizations.getServiceAccount` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the AccessApprovalServiceAccount to retrieve. Format for this method (from its `flatPath`): `organizations/{organizationsId}/serviceAccount`. |

### `accessapproval.organizations.updateAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the settings. Format is one of: \* "projects/{project}/accessApprovalSettings" \* "folders/{folder}/accessApprovalSettings" \* "organizations/{organization}/accessApprovalSettings" Format for this method (from its `flatPath`): `organizations/{organizationsId}/accessApprovalSettings`. In the text, `projects/{project}/accessApprovalSettings` (route of `accessapproval.projects.updateAccessApprovalSettings`), `folders/{folder}/accessApprovalSettings` (route of `accessapproval.folders.updateAccessApprovalSettings`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the settings. Only the top level fields of AccessApprovalSettings (notification_emails & enrolled_services) are supported. For each field, if it is included, the currently stored value will be entirely overwritten with the value of the field passed in this request. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask If this field is left unset, only the notification_emails field will be updated. |

### `accessapproval.projects.approvalRequests.approve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the approval request to approve. Format for this method (from its `flatPath`): `projects/{projectsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.projects.approvalRequests.dismiss` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the ApprovalRequest to dismiss. Format for this method (from its `flatPath`): `projects/{projectsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.projects.approvalRequests.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the approval request to retrieve. Format: "{projects\|folders\|organizations}/{id}/approvalRequests/{approval_request}" Format for this method (from its `flatPath`): `projects/{projectsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.projects.approvalRequests.invalidate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the ApprovalRequest to invalidate. Format for this method (from its `flatPath`): `projects/{projectsId}/approvalRequests/{approvalRequestsId}`. |

### `accessapproval.projects.approvalRequests.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent resource. This may be "projects/{project}", "folders/{folder}", or "organizations/{organization}". Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `folders/{folder}` (route of `accessapproval.folders.approvalRequests.list`), `organizations/{organization}` (route of `accessapproval.organizations.approvalRequests.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | A filter on the type of approval requests to retrieve. Must be one of the following values: \* \[not set\]: Requests that are pending or have active approvals. \* ALL: All requests. \* PENDING: Only pending requests. \* ACTIVE: Only active (i.e. currently approved) requests. \* DISMISSED: Only requests that have been dismissed, or requests that are not approved and past expiration. \* EXPIRED: Only requests that have been approved, and the approval has expired. \* HISTORY: Active, dismissed and expired requests. |
| `pageSize` | query | integer (int32) | no | Requested page size. |
| `pageToken` | query | string | no | A token identifying the page of results to return. In the REST JSON response the field is `nextPageToken` (`ListApprovalRequestsResponse`); pass its value as `pageToken`. |

### `accessapproval.projects.deleteAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the AccessApprovalSettings to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/accessApprovalSettings`. |

### `accessapproval.projects.getAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the AccessApprovalSettings to retrieve. Format: "{projects\|folders\|organizations}/{id}/accessApprovalSettings" Format for this method (from its `flatPath`): `projects/{projectsId}/accessApprovalSettings`. |

### `accessapproval.projects.getServiceAccount` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the AccessApprovalServiceAccount to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/serviceAccount`. |

### `accessapproval.projects.updateAccessApprovalSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the settings. Format is one of: \* "projects/{project}/accessApprovalSettings" \* "folders/{folder}/accessApprovalSettings" \* "organizations/{organization}/accessApprovalSettings" Format for this method (from its `flatPath`): `projects/{projectsId}/accessApprovalSettings`. In the text, `folders/{folder}/accessApprovalSettings` (route of `accessapproval.folders.updateAccessApprovalSettings`), `organizations/{organization}/accessApprovalSettings` (route of `accessapproval.organizations.updateAccessApprovalSettings`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the settings. Only the top level fields of AccessApprovalSettings (notification_emails & enrolled_services) are supported. For each field, if it is included, the currently stored value will be entirely overwritten with the value of the field passed in this request. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask If this field is left unset, only the notification_emails field will be updated. |

## Notes

- Generated from the Discovery document(s) v1 of `accessapproval` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/accessapproval.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260807) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/accessapproval.v1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/accessapproval/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath` (the form of the path variable shown in the table); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb.
- Source: https://accessapproval.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
