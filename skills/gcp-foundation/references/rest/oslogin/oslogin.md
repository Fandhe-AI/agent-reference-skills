---
source:
  - https://oslogin.googleapis.com/$discovery/rest?version=v1
  - https://oslogin.googleapis.com/$discovery/rest?version=v1beta
  - https://oslogin.googleapis.com/$discovery/rest?version=v1alpha
---

# Cloud OS Login API REST API (oslogin)

## Signature / Usage

Base URL: `https://oslogin.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `oslogin.projects.locations.signSshPublicKey`

- Versions: v1, v1beta, v1alpha
- `POST https://oslogin.googleapis.com/v1/{+parent}:signSshPublicKey`
- Signs an SSH public key for a user to authenticate to a virtual machine on Google Compute Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`SignSshPublicKeyRequest` (v1)](../../rest-schemas/oslogin/oslogin.md#signsshpublickeyrequest), [`GoogleCloudOsloginControlplaneRegionalV1betaSignSshPublicKeyRequest` (v1beta)](../../rest-schemas/oslogin/oslogin.md#googlecloudoslogincontrolplaneregionalv1betasignsshpublickeyrequest), [`GoogleCloudOsloginControlplaneRegionalV1alphaSignSshPublicKeyRequest` (v1alpha)](../../rest-schemas/oslogin/oslogin.md#googlecloudoslogincontrolplaneregionalv1alphasignsshpublickeyrequest); Response: [`SignSshPublicKeyResponse` (v1)](../../rest-schemas/oslogin/oslogin.md#signsshpublickeyresponse), [`GoogleCloudOsloginControlplaneRegionalV1betaSignSshPublicKeyResponse` (v1beta)](../../rest-schemas/oslogin/oslogin.md#googlecloudoslogincontrolplaneregionalv1betasignsshpublickeyresponse), [`GoogleCloudOsloginControlplaneRegionalV1alphaSignSshPublicKeyResponse` (v1alpha)](../../rest-schemas/oslogin/oslogin.md#googlecloudoslogincontrolplaneregionalv1alphasignsshpublickeyresponse)

### `oslogin.users.getLoginProfile`

- Versions: v1, v1beta, v1alpha
- `GET https://oslogin.googleapis.com/v1/{+name}/loginProfile`
- Retrieves the profile information used for logging in to a virtual machine on Google Compute Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`LoginProfile` (v1)](../../rest-schemas/oslogin/oslogin.md#loginprofile), [`LoginProfile` (v1beta, v1alpha)](../../rest-schemas/oslogin/oslogin.md#loginprofile-v1beta)

### `oslogin.users.importSshPublicKey`

- Versions: v1, v1beta, v1alpha
- `POST https://oslogin.googleapis.com/v1/{+parent}:importSshPublicKey`
- Adds an SSH public key and returns the profile information. Default POSIX account information is set when no username and UID exist as part of the login profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SshPublicKey`; Response: [`ImportSshPublicKeyResponse`](../../rest-schemas/oslogin/oslogin.md#importsshpublickeyresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `oslogin.users.projects.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://oslogin.googleapis.com/v1/{+name}`
- Deletes a POSIX account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Empty`

### `oslogin.users.projects.locations.signSshPublicKey`

- Versions: v1beta, v1alpha
- `POST https://oslogin.googleapis.com/v1beta/{+parent}:signSshPublicKey`
- Signs an SSH public key for a user to authenticate to an instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`SignSshPublicKeyRequest` (v1beta, v1alpha)](../../rest-schemas/oslogin/oslogin.md#signsshpublickeyrequest-v1beta); Response: `SignSshPublicKeyResponse`

### `oslogin.users.projects.provisionPosixAccount`

- Versions: v1, v1beta, v1alpha
- `POST https://oslogin.googleapis.com/v1/{+name}`
- Adds a POSIX account and returns the profile information. Default POSIX account information is set when no username and UID exist as part of the login profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProvisionPosixAccountRequest`; Response: `PosixAccount`

### `oslogin.users.projects.zones.signSshPublicKey`

- Versions: v1beta, v1alpha
- `POST https://oslogin.googleapis.com/v1beta/{+parent}:signSshPublicKey`
- Signs an SSH public key for a user to authenticate to an instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`SignSshPublicKeyRequest` (v1beta, v1alpha)](../../rest-schemas/oslogin/oslogin.md#signsshpublickeyrequest-v1beta); Response: `SignSshPublicKeyResponse`

### `oslogin.users.sshPublicKeys.create`

- Versions: v1, v1beta, v1alpha
- `POST https://oslogin.googleapis.com/v1/{+parent}/sshPublicKeys`
- Create an SSH public key
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SshPublicKey`; Response: `SshPublicKey`

### `oslogin.users.sshPublicKeys.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://oslogin.googleapis.com/v1/{+name}`
- Deletes an SSH public key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Empty`

### `oslogin.users.sshPublicKeys.get`

- Versions: v1, v1beta, v1alpha
- `GET https://oslogin.googleapis.com/v1/{+name}`
- Retrieves an SSH public key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `SshPublicKey`

### `oslogin.users.sshPublicKeys.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://oslogin.googleapis.com/v1/{+name}`
- Updates an SSH public key and returns the profile information. This method supports patch semantics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SshPublicKey`; Response: `SshPublicKey`

### Example request

Generated from the Discovery entry of `oslogin.users.getLoginProfile` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/users/USER/loginProfile?projectId=PROJECT_ID HTTP/1.1
Host: oslogin.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `oslogin.projects.locations.signSshPublicKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent for the signing request. Format: projects/{project}/locations/{location} |

### `oslogin.users.getLoginProfile` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The unique ID for the user in format `users/{user}`. |
| `projectId` | query | string | yes | Required. The project ID of the Google Cloud Platform project. |
| `systemId` | query | string | no | Optional. A system ID for filtering the results of the request. |
| `view` | query | string enum | no | The view configures whether to retrieve security keys information. Values: `LOGIN_PROFILE_VIEW_UNSPECIFIED`, `BASIC`, `SECURITY_KEY`. Only in v1beta, v1alpha (not in v1). |
| `operatingSystemType` | query | string enum | no | Optional. The type of operating system associated with the account. Values: `OPERATING_SYSTEM_TYPE_UNSPECIFIED`, `LINUX`, `WINDOWS`. Only in v1alpha (not in v1, v1beta). |

### `oslogin.users.importSshPublicKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The unique ID for the user in format `users/{user}`. |
| `projectId` | query | string | no | The project ID of the Google Cloud Platform project. |
| `regions` | query | repeated string | no | Optional. The regions to which to assert that the key was written. If unspecified, defaults to all regions. Regions are listed at https://cloud.google.com/about/locations#region. |
| `view` | query | string enum | no | The view configures whether to retrieve security keys information. Values: `LOGIN_PROFILE_VIEW_UNSPECIFIED`, `BASIC`, `SECURITY_KEY`. Only in v1beta, v1alpha (not in v1). |

### `oslogin.users.projects.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A reference to the POSIX account to update. POSIX accounts are identified by the project ID they are associated with. A reference to the POSIX account is in format `users/{user}/projects/{project}`. Format for this method (from its `flatPath`): `users/{usersId}/projects/{projectsId}`. |
| `operatingSystemType` | query | string enum | no | Optional. The type of operating system associated with the account. Values: `OPERATING_SYSTEM_TYPE_UNSPECIFIED`, `LINUX`, `WINDOWS`. Only in v1alpha (not in v1, v1beta). |

### `oslogin.users.projects.locations.signSshPublicKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project and region for the signing request. Format for this method (from its `flatPath`): `users/{usersId}/projects/{projectsId}/locations/{locationsId}`. |

### `oslogin.users.projects.provisionPosixAccount` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The unique ID for the user in format `users/{user}/projects/{project}`. |

### `oslogin.users.projects.zones.signSshPublicKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project and region for the signing request. Format for this method (from its `flatPath`): `users/{usersId}/projects/{projectsId}/zones/{zonesId}`. |

### `oslogin.users.sshPublicKeys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The unique ID for the user in format `users/{user}`. |

### `oslogin.users.sshPublicKeys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fingerprint of the public key to update. Public keys are identified by their SHA-256 fingerprint. The fingerprint of the public key is in format `users/{user}/sshPublicKeys/{fingerprint}`. Format for this method (from its `flatPath`): `users/{usersId}/sshPublicKeys/{sshPublicKeysId}`. |

### `oslogin.users.sshPublicKeys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fingerprint of the public key to retrieve. Public keys are identified by their SHA-256 fingerprint. The fingerprint of the public key is in format `users/{user}/sshPublicKeys/{fingerprint}`. |

### `oslogin.users.sshPublicKeys.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fingerprint of the public key to update. Public keys are identified by their SHA-256 fingerprint. The fingerprint of the public key is in format `users/{user}/sshPublicKeys/{fingerprint}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask to control which fields get updated. Updates all if not present. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `oslogin` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/oslogin.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260610) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/oslogin.v1.json, v1beta (revision 20260610) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/oslogin.v1beta.json, v1alpha (revision 20260610) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/oslogin.v1alpha.json). Resources on this page: projects, users.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/oslogin/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://oslogin.googleapis.com/$discovery/rest?version=v1, https://oslogin.googleapis.com/$discovery/rest?version=v1beta, https://oslogin.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
