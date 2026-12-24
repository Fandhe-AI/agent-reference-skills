---
source:
  - https://secretmanager.googleapis.com/$discovery/rest?version=v1
  - https://secretmanager.googleapis.com/$discovery/rest?version=v1beta2
  - https://secretmanager.googleapis.com/$discovery/rest?version=v1beta1
---

# Secret Manager API REST API (secretmanager)

## Signature / Usage

Base URL: `https://secretmanager.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `secretmanager.projects.locations.get`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `secretmanager.projects.locations.list`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `secretmanager.projects.locations.secrets.addVersion`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+parent}:addVersion`
- Creates a new SecretVersion containing secret data and attaches it to an existing Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AddSecretVersionRequest`; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.create`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+parent}/secrets`
- Creates a new Secret containing no SecretVersions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2); Response: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2)
- Request body fields that not every version has (Discovery documents): `secretType` (v1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `policyMember` (v1 only; defined as `Output only` in the v1 schema, so do not send it in a request body).

### `secretmanager.projects.locations.secrets.delete`

- Versions: v1, v1beta2
- `DELETE https://secretmanager.googleapis.com/v1/{+name}`
- Deletes a Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `secretmanager.projects.locations.secrets.enableManagedRotation`

- Versions: v1
- `POST https://secretmanager.googleapis.com/v1/{+parent}:enableManagedRotation`
- Enables the managed rotation feature for a Secret. This method can only be triggered once for a secret. In order to do further rotations, RotateSecret should be used. This method will add a secret version and update the password in Cloud SQL.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableManagedRotationRequest`; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.get`

- Versions: v1, v1beta2
- `GET https://secretmanager.googleapis.com/v1/{+name}`
- Gets metadata for a given Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2)

### `secretmanager.projects.locations.secrets.getIamPolicy`

- Versions: v1, v1beta2
- `GET https://secretmanager.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a secret. Returns empty policy if the secret exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `secretmanager.projects.locations.secrets.list`

- Versions: v1, v1beta2
- `GET https://secretmanager.googleapis.com/v1/{+parent}/secrets`
- Lists Secrets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSecretsResponse`](../../rest-schemas/secretmanager/secretmanager.md#listsecretsresponse) (same fields in v1, v1beta2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `secretmanager.projects.locations.secrets.patch`

- Versions: v1, v1beta2
- `PATCH https://secretmanager.googleapis.com/v1/{+name}`
- Updates metadata of an existing Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2); Response: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2)
- Request body fields that not every version has (Discovery documents): `secretType` (v1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `policyMember` (v1 only; defined as `Output only` in the v1 schema, so do not send it in a request body).

### `secretmanager.projects.locations.secrets.rotateSecret`

- Versions: v1
- `POST https://secretmanager.googleapis.com/v1/{+parent}:rotateSecret`
- Do a managed rotation for a Secret. This can only be triggered after Managed rotation has been enabled. This method will add a secret version and update the password in Cloud SQL.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RotateSecretRequest`; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.setIamPolicy`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified secret. Replaces any existing policy. Permissions on SecretVersions are enforced according to the policy set on the associated Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `secretmanager.projects.locations.secrets.testIamPermissions`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has for the specified secret. If the secret does not exist, this call returns an empty set of permissions, not a NOT_FOUND error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `secretmanager.projects.locations.secrets.versions.access`

- Versions: v1, v1beta2
- `GET https://secretmanager.googleapis.com/v1/{+name}:access`
- Accesses a SecretVersion. This call returns the secret data. `projects/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessSecretVersionResponse`

### `secretmanager.projects.locations.secrets.versions.destroy`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+name}:destroy`
- Destroys a SecretVersion. Sets the state of the SecretVersion to DESTROYED and irrevocably destroys the secret data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DestroySecretVersionRequest`; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.versions.disable`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+name}:disable`
- Disables a SecretVersion. Sets the state of the SecretVersion to DISABLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableSecretVersionRequest`; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.versions.enable`

- Versions: v1, v1beta2
- `POST https://secretmanager.googleapis.com/v1/{+name}:enable`
- Enables a SecretVersion. Sets the state of the SecretVersion to ENABLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableSecretVersionRequest`; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.versions.get`

- Versions: v1, v1beta2
- `GET https://secretmanager.googleapis.com/v1/{+name}`
- Gets metadata for a SecretVersion. `projects/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SecretVersion`

### `secretmanager.projects.locations.secrets.versions.list`

- Versions: v1, v1beta2
- `GET https://secretmanager.googleapis.com/v1/{+parent}/versions`
- Lists SecretVersions. This call does not return secret data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSecretVersionsResponse`

### `secretmanager.projects.secrets.addVersion`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+parent}:addVersion`
- Creates a new SecretVersion containing secret data and attaches it to an existing Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AddSecretVersionRequest`](../../rest-schemas/secretmanager/secretmanager.md#addsecretversionrequest) (same fields in v1, v1beta2, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`SecretVersion` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secretversion), [`SecretVersion` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secretversion-v1beta1)

### `secretmanager.projects.secrets.create`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+parent}/secrets`
- Creates a new Secret containing no SecretVersions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2), [`Secret` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta1); Response: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2), [`Secret` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta1)
- Request body fields that not every version has (Discovery documents): `secretType` (v1 only); `annotations`, `customerManagedEncryption`, `etag`, `expireTime`, `rotation`, `topics`, `ttl`, `versionAliases`, `versionDestroyTtl` (v1, v1beta2 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `policyMember` (v1 only; defined as `Output only` in the v1 schema, so do not send it in a request body).

### `secretmanager.projects.secrets.delete`

- Versions: v1, v1beta2, v1beta1
- `DELETE https://secretmanager.googleapis.com/v1/{+name}`
- Deletes a Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `secretmanager.projects.secrets.enableManagedRotation`

- Versions: v1
- `POST https://secretmanager.googleapis.com/v1/{+parent}:enableManagedRotation`
- Enables the managed rotation feature for a Secret. This method can only be triggered once for a secret. In order to do further rotations, RotateSecret should be used. This method will add a secret version and update the password in Cloud SQL.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableManagedRotationRequest`; Response: `SecretVersion`

### `secretmanager.projects.secrets.get`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+name}`
- Gets metadata for a given Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2), [`Secret` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta1)

### `secretmanager.projects.secrets.getIamPolicy`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a secret. Returns empty policy if the secret exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `secretmanager.projects.secrets.list`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+parent}/secrets`
- Lists Secrets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSecretsResponse`](../../rest-schemas/secretmanager/secretmanager.md#listsecretsresponse) (same fields in v1, v1beta2, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `secretmanager.projects.secrets.patch`

- Versions: v1, v1beta2, v1beta1
- `PATCH https://secretmanager.googleapis.com/v1/{+name}`
- Updates metadata of an existing Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2), [`Secret` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta1); Response: [`Secret` (v1)](../../rest-schemas/secretmanager/secretmanager.md#secret), [`Secret` (v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta2), [`Secret` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secret-v1beta1)
- Request body fields that not every version has (Discovery documents): `secretType` (v1 only); `annotations`, `customerManagedEncryption`, `etag`, `expireTime`, `rotation`, `topics`, `ttl`, `versionAliases`, `versionDestroyTtl` (v1, v1beta2 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `policyMember` (v1 only; defined as `Output only` in the v1 schema, so do not send it in a request body).

### `secretmanager.projects.secrets.rotateSecret`

- Versions: v1
- `POST https://secretmanager.googleapis.com/v1/{+parent}:rotateSecret`
- Do a managed rotation for a Secret. This can only be triggered after Managed rotation has been enabled. This method will add a secret version and update the password in Cloud SQL.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RotateSecretRequest`; Response: `SecretVersion`

### `secretmanager.projects.secrets.setIamPolicy`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified secret. Replaces any existing policy. Permissions on SecretVersions are enforced according to the policy set on the associated Secret.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `secretmanager.projects.secrets.testIamPermissions`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has for the specified secret. If the secret does not exist, this call returns an empty set of permissions, not a NOT_FOUND error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `secretmanager.projects.secrets.versions.access`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+name}:access`
- Accesses a SecretVersion. This call returns the secret data. `projects/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`AccessSecretVersionResponse`](../../rest-schemas/secretmanager/secretmanager.md#accesssecretversionresponse) (same fields in v1, v1beta2, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `secretmanager.projects.secrets.versions.destroy`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+name}:destroy`
- Destroys a SecretVersion. Sets the state of the SecretVersion to DESTROYED and irrevocably destroys the secret data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DestroySecretVersionRequest` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#destroysecretversionrequest), [`DestroySecretVersionRequest` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#destroysecretversionrequest-v1beta1); Response: [`SecretVersion` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secretversion), [`SecretVersion` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secretversion-v1beta1)
- Request body fields that not every version has (Discovery documents): `etag` (v1, v1beta2 only). Send only the fields of the version you call.

### `secretmanager.projects.secrets.versions.disable`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+name}:disable`
- Disables a SecretVersion. Sets the state of the SecretVersion to DISABLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DisableSecretVersionRequest` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#disablesecretversionrequest), [`DisableSecretVersionRequest` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#disablesecretversionrequest-v1beta1); Response: [`SecretVersion` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secretversion), [`SecretVersion` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secretversion-v1beta1)
- Request body fields that not every version has (Discovery documents): `etag` (v1, v1beta2 only). Send only the fields of the version you call.

### `secretmanager.projects.secrets.versions.enable`

- Versions: v1, v1beta2, v1beta1
- `POST https://secretmanager.googleapis.com/v1/{+name}:enable`
- Enables a SecretVersion. Sets the state of the SecretVersion to ENABLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`EnableSecretVersionRequest` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#enablesecretversionrequest), [`EnableSecretVersionRequest` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#enablesecretversionrequest-v1beta1); Response: [`SecretVersion` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secretversion), [`SecretVersion` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secretversion-v1beta1)
- Request body fields that not every version has (Discovery documents): `etag` (v1, v1beta2 only). Send only the fields of the version you call.

### `secretmanager.projects.secrets.versions.get`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+name}`
- Gets metadata for a SecretVersion. `projects/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`SecretVersion` (v1, v1beta2)](../../rest-schemas/secretmanager/secretmanager.md#secretversion), [`SecretVersion` (v1beta1)](../../rest-schemas/secretmanager/secretmanager.md#secretversion-v1beta1)

### `secretmanager.projects.secrets.versions.list`

- Versions: v1, v1beta2, v1beta1
- `GET https://secretmanager.googleapis.com/v1/{+parent}/versions`
- Lists SecretVersions. This call does not return secret data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSecretVersionsResponse`](../../rest-schemas/secretmanager/secretmanager.md#listsecretversionsresponse) (same fields in v1, v1beta2, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### Example request

Generated from the Discovery entry of `secretmanager.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: secretmanager.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `secretmanager.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `secretmanager.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `secretmanager.projects.locations.secrets.addVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret to associate with the SecretVersion in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. In the text, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.addVersion`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project to associate with the Secret, in the format `projects/*` or `projects/*/locations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `projects/*` (route of `secretmanager.projects.secrets.create`) names another route, not this method (see Notes). |
| `secretId` | query | string | yes | Required. This must be unique within the project. A secret ID is a string with a maximum length of 255 characters and can contain uppercase and lowercase letters, numerals, and the hyphen (`-`) and underscore (`_`) characters. |

### `secretmanager.projects.locations.secrets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. The Discovery description reads "The resource name of the Secret to delete in the format `projects/*/secrets/*`."; in it, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.delete`) names another route, not this method (see Notes). |
| `etag` | query | string | no | Optional. Etag of the Secret. The request succeeds if it matches the etag of the currently stored secret object. If the etag is omitted, the request succeeds. |

### `secretmanager.projects.locations.secrets.enableManagedRotation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret to associate with the SecretVersion in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. In the text, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.enableManagedRotation`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Secret, in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. In the text, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.get`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `secretmanager.projects.locations.secrets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project associated with the Secrets, in the format `projects/*` or `projects/*/locations/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `projects/*` (route of `secretmanager.projects.secrets.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter string, adhering to the rules in List-operation filtering (https://cloud.google.com/secret-manager/docs/filtering). List only secrets matching the filter. If filter is empty, all secrets are listed. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to be returned in a single page. If set to 0, the server decides the number of results to return. If the number is greater than 25000, it is capped at 25000. |
| `pageToken` | query | string | no | Optional. Pagination token, returned earlier via ListSecretsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListSecretsResponse`); pass its value as `pageToken`. |

### `secretmanager.projects.locations.secrets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. The Discovery description reads "Output only. The resource name of the Secret in the format `projects/*/secrets/*`."; in it, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the fields to be updated. |

### `secretmanager.projects.locations.secrets.rotateSecret` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret to associate with the SecretVersion in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. In the text, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.rotateSecret`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. |

### `secretmanager.projects.locations.secrets.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. |

### `secretmanager.projects.locations.secrets.versions.access` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. `projects/*/secrets/*/versions/latest` or `projects/*/locations/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/secrets/*/versions/*` (route of `secretmanager.projects.secrets.versions.access`), `projects/*/secrets/*/versions/latest` (route of `secretmanager.projects.secrets.versions.access`) name other routes, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.versions.destroy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion to destroy in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/secrets/*/versions/*` (route of `secretmanager.projects.secrets.versions.destroy`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.versions.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion to disable in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/secrets/*/versions/*` (route of `secretmanager.projects.secrets.versions.disable`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.versions.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion to enable in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/secrets/*/versions/*` (route of `secretmanager.projects.secrets.versions.enable`) names another route, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. `projects/*/secrets/*/versions/latest` or `projects/*/locations/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/secrets/*/versions/*` (route of `secretmanager.projects.secrets.versions.get`), `projects/*/secrets/*/versions/latest` (route of `secretmanager.projects.secrets.versions.get`) name other routes, not this method (see Notes). |

### `secretmanager.projects.locations.secrets.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret associated with the SecretVersions to list, in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/secrets/{secretsId}`. In the text, `projects/*/secrets/*` (route of `secretmanager.projects.secrets.versions.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter string, adhering to the rules in List-operation filtering (https://cloud.google.com/secret-manager/docs/filtering). List only secret versions matching the filter. If filter is empty, all secret versions are listed. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to be returned in a single page. If set to 0, the server decides the number of results to return. If the number is greater than 25000, it is capped at 25000. |
| `pageToken` | query | string | no | Optional. Pagination token, returned earlier via ListSecretVersionsResponse.next_page_token\]\[\]. In the REST JSON response the field is `nextPageToken` (`ListSecretVersionsResponse`); pass its value as `pageToken`. |

### `secretmanager.projects.secrets.addVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret to associate with the SecretVersion in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. In the text, `projects/*/locations/*/secrets/*` (route of `secretmanager.projects.locations.secrets.addVersion`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project to associate with the Secret, in the format `projects/*` or `projects/*/locations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `projects/*/locations/*` (route of `secretmanager.projects.locations.secrets.create`) names another route, not this method (see Notes). |
| `secretId` | query | string | yes | Required. This must be unique within the project. A secret ID is a string with a maximum length of 255 characters and can contain uppercase and lowercase letters, numerals, and the hyphen (`-`) and underscore (`_`) characters. |

### `secretmanager.projects.secrets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Secret to delete in the format `projects/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. |
| `etag` | query | string | no | Optional. Etag of the Secret. The request succeeds if it matches the etag of the currently stored secret object. If the etag is omitted, the request succeeds. Only in v1, v1beta2 (not in v1beta1). |

### `secretmanager.projects.secrets.enableManagedRotation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret to associate with the SecretVersion in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. In the text, `projects/*/locations/*/secrets/*` (route of `secretmanager.projects.locations.secrets.enableManagedRotation`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Secret, in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. In the text, `projects/*/locations/*/secrets/*` (route of `secretmanager.projects.locations.secrets.get`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `secretmanager.projects.secrets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project associated with the Secrets, in the format `projects/*` or `projects/*/locations/*` Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `projects/*/locations/*` (route of `secretmanager.projects.locations.secrets.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter string, adhering to the rules in List-operation filtering (https://cloud.google.com/secret-manager/docs/filtering). List only secrets matching the filter. If filter is empty, all secrets are listed. Only in v1, v1beta2 (not in v1beta1). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to be returned in a single page. If set to 0, the server decides the number of results to return. If the number is greater than 25000, it is capped at 25000. |
| `pageToken` | query | string | no | Optional. Pagination token, returned earlier via ListSecretsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListSecretsResponse`); pass its value as `pageToken`. |

### `secretmanager.projects.secrets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the Secret in the format `projects/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the fields to be updated. |

### `secretmanager.projects.secrets.rotateSecret` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret to associate with the SecretVersion in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. In the text, `projects/*/locations/*/secrets/*` (route of `secretmanager.projects.locations.secrets.rotateSecret`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. |

### `secretmanager.projects.secrets.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. |

### `secretmanager.projects.secrets.versions.access` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. `projects/*/secrets/*/versions/latest` or `projects/*/locations/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/locations/*/secrets/*/versions/*` (route of `secretmanager.projects.locations.secrets.versions.access`), `projects/*/locations/*/secrets/*/versions/latest` (route of `secretmanager.projects.locations.secrets.versions.access`) name other routes, not this method (see Notes). |

### `secretmanager.projects.secrets.versions.destroy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion to destroy in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/locations/*/secrets/*/versions/*` (route of `secretmanager.projects.locations.secrets.versions.destroy`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.versions.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion to disable in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/locations/*/secrets/*/versions/*` (route of `secretmanager.projects.locations.secrets.versions.disable`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.versions.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion to enable in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/locations/*/secrets/*/versions/*` (route of `secretmanager.projects.locations.secrets.versions.enable`) names another route, not this method (see Notes). |

### `secretmanager.projects.secrets.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. `projects/*/secrets/*/versions/latest` or `projects/*/locations/*/secrets/*/versions/latest` is an alias to the most recently created SecretVersion. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}/versions/{versionsId}`. In the text, `projects/*/locations/*/secrets/*/versions/*` (route of `secretmanager.projects.locations.secrets.versions.get`), `projects/*/locations/*/secrets/*/versions/latest` (route of `secretmanager.projects.locations.secrets.versions.get`) name other routes, not this method (see Notes). |

### `secretmanager.projects.secrets.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Secret associated with the SecretVersions to list, in the format `projects/*/secrets/*` or `projects/*/locations/*/secrets/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/secrets/{secretsId}`. In the text, `projects/*/locations/*/secrets/*` (route of `secretmanager.projects.locations.secrets.versions.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter string, adhering to the rules in List-operation filtering (https://cloud.google.com/secret-manager/docs/filtering). List only secret versions matching the filter. If filter is empty, all secret versions are listed. Only in v1, v1beta2 (not in v1beta1). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to be returned in a single page. If set to 0, the server decides the number of results to return. If the number is greater than 25000, it is capped at 25000. |
| `pageToken` | query | string | no | Optional. Pagination token, returned earlier via ListSecretVersionsResponse.next_page_token\]\[\]. In the REST JSON response the field is `nextPageToken` (`ListSecretVersionsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta2, v1beta1 of `secretmanager` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/secretmanager.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261021) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/secretmanager.v1.json, v1beta2 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/secretmanager.v1beta2.json, v1beta1 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/secretmanager.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/secretmanager/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `secretmanager.projects.locations.secrets.patch`, `name` in `secretmanager.projects.secrets.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `name` in `secretmanager.projects.locations.secrets.delete` gives the resource name format `projects/*/secrets/*`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/secrets/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `secretmanager.projects.locations.secrets.patch` gives the resource name format `projects/*/secrets/*`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/secrets/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`secretmanager` v1 revision 20261021, v1beta2 revision 20260814, v1beta1 revision 20260814) each list 52 endpoints of the form `https://secretmanager.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `ca`, `ch`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `sa`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://secretmanager.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://secretmanager.me-central2.rep.googleapis.com/`) and keep the path.
- Regional secrets: the `projects.locations.secrets.*` methods manage regional secrets, which use the regional endpoints listed above ("Endpoints: Regional endpoints" for the regional service in `secret-manager/global-regionalized-service-comparison.md`); a regional endpoint only lets a request proceed if the resource exists in the endpoint's location (`secret-manager/locations.md`, for example `https://secretmanager.me-central2.rep.googleapis.com` for a secret in `me-central2`).
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://secretmanager.googleapis.com/$discovery/rest?version=v1, https://secretmanager.googleapis.com/$discovery/rest?version=v1beta2, https://secretmanager.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
