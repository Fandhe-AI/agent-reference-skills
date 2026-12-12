---
source: https://iamcredentials.googleapis.com/$discovery/rest?version=v1
---

# IAM Service Account Credentials API REST API (iamcredentials)

## Signature / Usage

Base URL: `https://iamcredentials.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `iamcredentials.locations.workforcePools.getAllowedLocations`

- Versions: v1
- `GET https://iamcredentials.googleapis.com/v1/{+name}/allowedLocations`
- Returns the trust boundary info for a given workforce pool.
- Request: —; Response: `WorkforcePoolAllowedLocations`

### `iamcredentials.projects.locations.workloadIdentityPools.getAllowedLocations`

- Versions: v1
- `GET https://iamcredentials.googleapis.com/v1/{+name}/allowedLocations`
- Returns the trust boundary info for a given workload identity pool.
- Request: —; Response: `WorkloadIdentityPoolAllowedLocations`

### `iamcredentials.projects.serviceAccounts.generateAccessToken`

- Versions: v1
- `POST https://iamcredentials.googleapis.com/v1/{+name}:generateAccessToken`
- Generates an OAuth 2.0 access token for a service account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAccessTokenRequest`; Response: `GenerateAccessTokenResponse`

### `iamcredentials.projects.serviceAccounts.generateIdToken`

- Versions: v1
- `POST https://iamcredentials.googleapis.com/v1/{+name}:generateIdToken`
- Generates an OpenID Connect ID token for a service account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateIdTokenRequest`; Response: `GenerateIdTokenResponse`

### `iamcredentials.projects.serviceAccounts.getAllowedLocations`

- Versions: v1
- `GET https://iamcredentials.googleapis.com/v1/{+name}/allowedLocations`
- Returns the trust boundary info for a given service account.
- Request: —; Response: `ServiceAccountAllowedLocations`

### `iamcredentials.projects.serviceAccounts.signBlob`

- Versions: v1
- `POST https://iamcredentials.googleapis.com/v1/{+name}:signBlob`
- Signs a blob using a service account's system-managed private key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SignBlobRequest`; Response: `SignBlobResponse`

### `iamcredentials.projects.serviceAccounts.signJwt`

- Versions: v1
- `POST https://iamcredentials.googleapis.com/v1/{+name}:signJwt`
- Signs a JWT using a service account's system-managed private key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SignJwtRequest`; Response: `SignJwtResponse`

### Example request

Generated from the Discovery entry of `iamcredentials.locations.workforcePools.getAllowedLocations` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/locations/LOCATION/workforcePools/WORKFORCE_POOL/allowedLocations HTTP/1.1
Host: iamcredentials.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `iamcredentials.locations.workforcePools.getAllowedLocations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of workforce pool. Format for this method (from its `flatPath`): `locations/{locationsId}/workforcePools/{workforcePoolsId}`. |

### `iamcredentials.projects.locations.workloadIdentityPools.getAllowedLocations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of workload identity pool. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workloadIdentityPools/{workloadIdentityPoolsId}`. |

### `iamcredentials.projects.serviceAccounts.generateAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the service account for which the credentials are requested, in the following format: `projects/-/serviceAccounts/{ACCOUNT_EMAIL_OR_UNIQUEID}`. The `-` wildcard character is required; replacing it with a project ID is invalid. |

### `iamcredentials.projects.serviceAccounts.generateIdToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the service account for which the credentials are requested, in the following format: `projects/-/serviceAccounts/{ACCOUNT_EMAIL_OR_UNIQUEID}`. The `-` wildcard character is required; replacing it with a project ID is invalid. |

### `iamcredentials.projects.serviceAccounts.getAllowedLocations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of service account. Format: `projects/-/serviceAccounts/{service_account_email}`. Format for this method (from its `flatPath`): `projects/{projectsId}/serviceAccounts/{serviceAccountsId}`. |

### `iamcredentials.projects.serviceAccounts.signBlob` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the service account for which the credentials are requested, in the following format: `projects/-/serviceAccounts/{ACCOUNT_EMAIL_OR_UNIQUEID}`. The `-` wildcard character is required; replacing it with a project ID is invalid. |

### `iamcredentials.projects.serviceAccounts.signJwt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the service account for which the credentials are requested, in the following format: `projects/-/serviceAccounts/{ACCOUNT_EMAIL_OR_UNIQUEID}`. The `-` wildcard character is required; replacing it with a project ID is invalid. |

## Notes

- Generated from the Discovery document(s) v1 of `iamcredentials` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/iamcredentials.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260630) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/iamcredentials.v1.json). Resources on this page: locations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/iamcredentials/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://iamcredentials.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
