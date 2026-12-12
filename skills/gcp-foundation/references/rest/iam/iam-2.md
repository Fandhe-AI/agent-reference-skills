---
source: https://iam.googleapis.com/$discovery/rest?version=v1
---

# Identity and Access Management (IAM) API REST API (iam) (part 2/2)

## Signature / Usage

Base URL: `https://iam.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `iam.projects.serviceAccounts.keys.list`

- Versions: v1
- `GET https://iam.googleapis.com/v1/{+name}/keys`
- Lists every ServiceAccountKey for a service account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceAccountKeysResponse`

### `iam.projects.serviceAccounts.keys.upload`

- Versions: v1
- `POST https://iam.googleapis.com/v1/{+name}/keys:upload`
- Uploads the public key portion of a key pair that you manage, and associates the public key with a ServiceAccount. After you upload the public key, you can use the private key from the key pair as a service account key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UploadServiceAccountKeyRequest`; Response: `ServiceAccountKey`

### `iam.projects.serviceAccounts.list`

- Versions: v1
- `GET https://iam.googleapis.com/v1/{+name}/serviceAccounts`
- Lists every ServiceAccount that belongs to a specific project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceAccountsResponse`

### `iam.projects.serviceAccounts.patch`

- Versions: v1
- `PATCH https://iam.googleapis.com/v1/{+name}`
- Patches a ServiceAccount.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PatchServiceAccountRequest`; Response: `ServiceAccount`

### `iam.projects.serviceAccounts.setIamPolicy`

- Versions: v1
- `POST https://iam.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy that is attached to a ServiceAccount. Use this method to grant or revoke access to the service account. For example, you could grant a principal the ability to impersonate the service account. This method does not enable the service account to access other resources. To grant roles to a service account on a resource, follow these steps: 1. Call the resource's `getIamPolicy` method to get its current IAM policy. 2. Edit the policy so that it binds the service account to an IAM role for the resource. 3. Call the resource's `setIamPolicy` method to update its IAM policy. For detailed instructions, see Manage access to project, folders, and organizations (https://cloud.google.com/iam/help/service-accounts/granting-access-to-service-accounts) or Manage access to other resources (https://cloud.google.com/iam/help/access/manage-other-resources).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `iam.projects.serviceAccounts.signBlob`

- Versions: v1
- `POST https://iam.googleapis.com/v1/{+name}:signBlob`
- Signs a blob using the system-managed private key for a ServiceAccount.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SignBlobRequest`; Response: `SignBlobResponse`

### `iam.projects.serviceAccounts.signJwt`

- Versions: v1
- `POST https://iam.googleapis.com/v1/{+name}:signJwt`
- Signs a JSON Web Token (JWT) using the system-managed private key for a ServiceAccount.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SignJwtRequest`; Response: `SignJwtResponse`

### `iam.projects.serviceAccounts.testIamPermissions`

- Versions: v1
- `POST https://iam.googleapis.com/v1/{+resource}:testIamPermissions`
- Tests whether the caller has the specified permissions on a ServiceAccount.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `iam.projects.serviceAccounts.undelete`

- Versions: v1
- `POST https://iam.googleapis.com/v1/{+name}:undelete`
- Restores a deleted ServiceAccount. \*\*Important:\*\* It is not always possible to restore a deleted service account. Use this method only as a last resort. After you delete a service account, IAM permanently removes the service account 30 days later. There is no way to restore a deleted service account that has been permanently removed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UndeleteServiceAccountRequest`; Response: `UndeleteServiceAccountResponse`

### `iam.projects.serviceAccounts.update`

- Versions: v1
- `PUT https://iam.googleapis.com/v1/{+name}`
- \*\*Note:\*\* We are in the process of deprecating this method. Use PatchServiceAccount instead. Updates a ServiceAccount. You can update only the `display_name` field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceAccount`; Response: `ServiceAccount`

### `iam.roles.get`

- Versions: v1
- `GET https://iam.googleapis.com/v1/{+name}`
- Gets the definition of a Role.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Role`

### `iam.roles.list`

- Versions: v1
- `GET https://iam.googleapis.com/v1/roles`
- Lists every predefined Role that IAM supports, or every custom role that is defined for an organization or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRolesResponse`

### `iam.roles.queryGrantableRoles`

- Versions: v1
- `POST https://iam.googleapis.com/v1/roles:queryGrantableRoles`
- Lists roles that can be granted on a Google Cloud resource. A role is grantable if the IAM policy for the resource can contain bindings to the role.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `QueryGrantableRolesRequest`; Response: `QueryGrantableRolesResponse`

### Example request

Generated from the Discovery entry of `iam.projects.serviceAccounts.keys.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/serviceAccounts/SERVICE_ACCOUNT/keys HTTP/1.1
Host: iam.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `iam.projects.serviceAccounts.keys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the service account. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. |
| `keyTypes` | query | repeated string enum | no | Filters the types of keys the user wants to include in the list response. Duplicate key types are not allowed. If no key type is provided, all keys are returned. Values: `KEY_TYPE_UNSPECIFIED`, `USER_MANAGED`, `SYSTEM_MANAGED`. |

### `iam.projects.serviceAccounts.keys.upload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the service account key. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. |

### `iam.projects.serviceAccounts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the project associated with the service accounts, such as `projects/my-project-123`. |
| `pageSize` | query | integer (int32) | no | Optional limit on the number of service accounts to include in the response. Further accounts can subsequently be obtained by including the ListServiceAccountsResponse.next_page_token in a subsequent request. The default is 20, and the maximum is 100. In the REST JSON response the field is `nextPageToken` (`ListServiceAccountsResponse`). |
| `pageToken` | query | string | no | Optional pagination token returned in an earlier ListServiceAccountsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListServiceAccountsResponse`); pass its value as `pageToken`. |

### `iam.projects.serviceAccounts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the service account. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. Format for this method (from its `flatPath`): `projects/{projectsId}/serviceAccounts/{serviceAccountsId}`. |

### `iam.projects.serviceAccounts.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/serviceAccounts/{serviceAccountsId}`. |

### `iam.projects.serviceAccounts.signBlob` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Deprecated. Migrate to Service Account Credentials API (https://cloud.google.com/iam/help/credentials/migrate-api). The resource name of the service account. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. |

### `iam.projects.serviceAccounts.signJwt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Deprecated. Migrate to Service Account Credentials API (https://cloud.google.com/iam/help/credentials/migrate-api). The resource name of the service account. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. |

### `iam.projects.serviceAccounts.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/serviceAccounts/{serviceAccountsId}`. |

### `iam.projects.serviceAccounts.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the service account. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. Format for this method (from its `flatPath`): `projects/{projectsId}/serviceAccounts/{serviceAccountsId}`. |

### `iam.projects.serviceAccounts.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the service account. Use one of the following formats: \* `projects/{PROJECT_ID}/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/{PROJECT_ID}/serviceAccounts/{UNIQUE_ID}` As an alternative, you can use the `-` wildcard character instead of the project ID: \* `projects/-/serviceAccounts/{EMAIL_ADDRESS}` \* `projects/-/serviceAccounts/{UNIQUE_ID}` When possible, avoid using the `-` wildcard character, because it can cause response messages to contain misleading error codes. For example, if you try to access the service account `projects/-/serviceAccounts/fake@example.com`, which does not exist, the response contains an HTTP `403 Forbidden` error instead of a `404 Not Found` error. |

### `iam.roles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `roles/{rolesId}`. The Discovery description reads "The `name` parameter's value depends on the target resource for the request, namely roles (https://cloud.google.com/iam/docs/reference/rest/v1/roles), projects (https://cloud.google.com/iam/docs/reference/rest/v1/projects.roles), or organizations (https://cloud.google.com/iam/docs/reference/rest/v1/organizations.roles). Each resource type's `name` value format is described below: \* roles.get (https://cloud.google.com/iam/docs/reference/rest/v1/roles/get): `roles/{ROLE_NAME}`. This method returns results from all predefined roles (https://cloud.google.com/iam/docs/understanding-roles#predefined_roles) in IAM. Example request URL: `https://iam.googleapis.com/v1/roles/{ROLE_NAME}` \* projects.roles.get (https://cloud.google.com/iam/docs/reference/rest/v1/projects.roles/get): `projects/{PROJECT_ID}/roles/{CUSTOM_ROLE_ID}`. This method returns only custom roles (https://cloud.google.com/iam/docs/understanding-custom-roles) that have been created at the project level. Example request URL: `https://iam.googleapis.com/v1/projects/{PROJECT_ID}/roles/{CUSTOM_ROLE_ID}` \* organizations.roles.get (https://cloud.google.com/iam/docs/reference/rest/v1/organizations.roles/get): `organizations/{ORGANIZATION_ID}/roles/{CUSTOM_ROLE_ID}`. This method returns only custom roles (https://cloud.google.com/iam/docs/understanding-custom-roles) that have been created at the organization level. Example request URL: `https://iam.googleapis.com/v1/organizations/{ORGANIZATION_ID}/roles/{CUSTOM_ROLE_ID}` Note: Wildcard (\*) values are invalid; you must specify a complete project ID or organization ID."; in it, `projects/{PROJECT_ID}/roles/{CUSTOM_ROLE_ID}` (route of `iam.projects.roles.get`), `organizations/{ORGANIZATION_ID}/roles/{CUSTOM_ROLE_ID}` (route of `iam.organizations.roles.get`) name other routes, not this method (see Notes). |

### `iam.roles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional limit on the number of roles to include in the response. The default is 300, and the maximum is 1,000. |
| `pageToken` | query | string | no | Optional pagination token returned in an earlier ListRolesResponse. In the REST JSON response the field is `nextPageToken` (`ListRolesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | no | The `parent` parameter's value depends on the target resource for the request, namely roles (https://cloud.google.com/iam/docs/reference/rest/v1/roles), projects (https://cloud.google.com/iam/docs/reference/rest/v1/projects.roles), or organizations (https://cloud.google.com/iam/docs/reference/rest/v1/organizations.roles). Each resource type's `parent` value format is described below: \* roles.list (https://cloud.google.com/iam/docs/reference/rest/v1/roles/list): An empty string. This method doesn't require a resource; it simply returns all predefined roles (https://cloud.google.com/iam/docs/understanding-roles#predefined_roles) in IAM. Example request URL: `https://iam.googleapis.com/v1/roles` \* projects.roles.list (https://cloud.google.com/iam/docs/reference/rest/v1/projects.roles/list): `projects/{PROJECT_ID}`. This method lists all project-level custom roles (https://cloud.google.com/iam/docs/understanding-custom-roles). Example request URL: `https://iam.googleapis.com/v1/projects/{PROJECT_ID}/roles` \* organizations.roles.list (https://cloud.google.com/iam/docs/reference/rest/v1/organizations.roles/list): `organizations/{ORGANIZATION_ID}`. This method lists all organization-level custom roles (https://cloud.google.com/iam/docs/understanding-custom-roles). Example request URL: `https://iam.googleapis.com/v1/organizations/{ORGANIZATION_ID}/roles` Note: Wildcard (\*) values are invalid; you must specify a complete project ID or organization ID. |
| `showDeleted` | query | boolean | no | Include Roles that have been deleted. |
| `view` | query | string enum | no | Optional view for the returned Role objects. When `FULL` is specified, the `includedPermissions` field is returned, which includes a list of all permissions in the role. The default value is `BASIC`, which does not return the `includedPermissions` field. Values: `BASIC`, `FULL`. |

## Notes

- Generated from the Discovery document(s) v1 of `iam` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/iam.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261023) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/iam.v1.json). Resources on this page: projects, roles.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/iam/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `iam.projects.serviceAccounts.signBlob`, `iam.projects.serviceAccounts.signJwt`. Avoid them in new code.
- Methods whose description mentions deprecation (this can be about the method itself or about the deprecation status of the resources it handles, such as deprecated images; these methods are not marked `deprecated: true` in Discovery): `iam.projects.serviceAccounts.update`; read the method description above to see which applies and whether it names a replacement.
- Added to the Discovery description: the `pageToken` rows of `iam.projects.serviceAccounts.list` and `iam.roles.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Added to the Discovery description: the `pageSize` row of `iam.projects.serviceAccounts.list` ends with "In the REST JSON response the field is `nextPageToken` (...)."; the Discovery description does not say this. The name and the response type come from the same method in the Discovery document.
- Migration: `iam.projects.serviceAccounts.signBlob` and `signJwt` are deprecated; use `projects.serviceAccounts.signBlob` / `signJwt` of the IAM Service Account Credentials API (`iamcredentials`), and use `iam.projects.serviceAccounts.patch` instead of `update` (its description says it is being deprecated in favor of PatchServiceAccount).
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://iam.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
