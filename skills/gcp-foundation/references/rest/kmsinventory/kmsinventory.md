---
source: https://kmsinventory.googleapis.com/$discovery/rest?version=v1
---

# KMS Inventory API REST API (kmsinventory)

## Signature / Usage

Base URL: `https://kmsinventory.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `kmsinventory.organizations.protectedResources.search`

- Versions: v1
- `GET https://kmsinventory.googleapis.com/v1/{+scope}/protectedResources:search`
- Returns metadata about the resources protected by the given Cloud KMS CryptoKey in the given Cloud organization/project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudKmsInventoryV1SearchProtectedResourcesResponse`

### `kmsinventory.projects.cryptoKeys.list`

- Versions: v1
- `GET https://kmsinventory.googleapis.com/v1/{+parent}/cryptoKeys`
- Returns cryptographic keys managed by Cloud KMS in a given Cloud project. Note that this data is sourced from snapshots, meaning it may not completely reflect the actual state of key metadata at call time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudKmsInventoryV1ListCryptoKeysResponse`

### `kmsinventory.projects.locations.keyRings.cryptoKeys.getProtectedResourcesSummary`

- Versions: v1
- `GET https://kmsinventory.googleapis.com/v1/{+name}/protectedResourcesSummary`
- Returns aggregate information about the resources protected by the given Cloud KMS CryptoKey. By default, summary of resources within the same Cloud organization as the key will be returned, which requires the KMS organization service account to be configured(refer https://docs.cloud.google.com/kms/docs/view-key-usage#required-roles). If the KMS organization service account is not configured or key's project is not part of an organization, set fallback_scope to `FALLBACK_SCOPE_PROJECT` to retrieve a summary of protected resources within the key's project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudKmsInventoryV1ProtectedResourcesSummary`

### `kmsinventory.projects.protectedResources.search`

- Versions: v1
- `GET https://kmsinventory.googleapis.com/v1/{+scope}/protectedResources:search`
- Returns metadata about the resources protected by the given Cloud KMS CryptoKey in the given Cloud organization/project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudKmsInventoryV1SearchProtectedResourcesResponse`

### Example request

Generated from the Discovery entry of `kmsinventory.organizations.protectedResources.search` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/protectedResources:search?cryptoKey=CRYPTO_KEY HTTP/1.1
Host: kmsinventory.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `kmsinventory.organizations.protectedResources.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. A scope can be an organization or a project. Resources protected by the crypto key in provided scope will be returned. The following values are allowed: \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/12345678") \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678"). Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `projects/{PROJECT_ID}` (route of `kmsinventory.projects.protectedResources.search`), `projects/{PROJECT_NUMBER}` (route of `kmsinventory.projects.protectedResources.search`) name other routes, not this method (see Notes). |
| `cryptoKey` | query | string | yes | Required. The resource name of the CryptoKey. |
| `pageSize` | query | integer (int32) | no | The maximum number of resources to return. The service may return fewer than this value. If unspecified, at most 500 resources will be returned. The maximum value is 500; values above 500 will be coerced to 500. |
| `pageToken` | query | string | no | A page token, received from a previous KeyTrackingService.SearchProtectedResources call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to KeyTrackingService.SearchProtectedResources must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudKmsInventoryV1SearchProtectedResourcesResponse`); pass its value as `pageToken`. |
| `resourceTypes` | query | repeated string | no | Optional. A list of resource types that this request searches for. If empty, it will search all the trackable resource types (https://cloud.google.com/kms/docs/view-key-usage#tracked-resource-types). Regular expressions are also supported. For example: \* `compute.googleapis.com.*` snapshots resources whose type starts with `compute.googleapis.com`. \* `.*Image` snapshots resources whose type ends with `Image`. \* `.*Image.*` snapshots resources whose type contains `Image`. See RE2 (https://github.com/google/re2/wiki/Syntax) for all supported regular expression syntax. If the regular expression does not match any supported resource type, an INVALID_ARGUMENT error will be returned. |

### `kmsinventory.projects.cryptoKeys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud project for which to retrieve key metadata, in the format `projects/*` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of keys to return. The service may return fewer than this value. If unspecified, at most 1000 keys will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. Pass this into a subsequent request in order to receive the next page of results. In the REST JSON response the field is `nextPageToken` (`GoogleCloudKmsInventoryV1ListCryptoKeysResponse`); pass its value as `pageToken`. |

### `kmsinventory.projects.locations.keyRings.cryptoKeys.getProtectedResourcesSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKey. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |
| `fallbackScope` | query | string enum | no | Optional. The scope to use if the kms organization service account is not configured. Values: `FALLBACK_SCOPE_UNSPECIFIED`, `FALLBACK_SCOPE_PROJECT`. |

### `kmsinventory.projects.protectedResources.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `scope` | path | string | yes | Required. A scope can be an organization or a project. Resources protected by the crypto key in provided scope will be returned. The following values are allowed: \* organizations/{ORGANIZATION_NUMBER} (e.g., "organizations/12345678") \* projects/{PROJECT_ID} (e.g., "projects/foo-bar") \* projects/{PROJECT_NUMBER} (e.g., "projects/12345678"). Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `organizations/{ORGANIZATION_NUMBER}` (route of `kmsinventory.organizations.protectedResources.search`) names another route, not this method (see Notes). |
| `cryptoKey` | query | string | yes | Required. The resource name of the CryptoKey. |
| `pageSize` | query | integer (int32) | no | The maximum number of resources to return. The service may return fewer than this value. If unspecified, at most 500 resources will be returned. The maximum value is 500; values above 500 will be coerced to 500. |
| `pageToken` | query | string | no | A page token, received from a previous KeyTrackingService.SearchProtectedResources call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to KeyTrackingService.SearchProtectedResources must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudKmsInventoryV1SearchProtectedResourcesResponse`); pass its value as `pageToken`. |
| `resourceTypes` | query | repeated string | no | Optional. A list of resource types that this request searches for. If empty, it will search all the trackable resource types (https://cloud.google.com/kms/docs/view-key-usage#tracked-resource-types). Regular expressions are also supported. For example: \* `compute.googleapis.com.*` snapshots resources whose type starts with `compute.googleapis.com`. \* `.*Image` snapshots resources whose type ends with `Image`. \* `.*Image.*` snapshots resources whose type contains `Image`. See RE2 (https://github.com/google/re2/wiki/Syntax) for all supported regular expression syntax. If the regular expression does not match any supported resource type, an INVALID_ARGUMENT error will be returned. |

## Notes

- Generated from the Discovery document(s) v1 of `kmsinventory` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/kmsinventory.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260816) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/kmsinventory.v1.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/kmsinventory/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of `kmsinventory.organizations.protectedResources.search`, `kmsinventory.projects.cryptoKeys.list` and `kmsinventory.projects.protectedResources.search` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://kmsinventory.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
