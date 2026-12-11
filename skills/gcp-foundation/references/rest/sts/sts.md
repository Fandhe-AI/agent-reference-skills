---
source:
  - https://sts.googleapis.com/$discovery/rest?version=v1
  - https://sts.googleapis.com/$discovery/rest?version=v1beta
---

# Security Token Service API REST API (sts)

## Signature / Usage

Base URL: `https://sts.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `sts.organizations.locations.workloadIdentityPools.openid.getJwks`

- Versions: v1
- `GET https://sts.googleapis.com/v1/{+name}/openid/jwks`
- Fetches the signing keys for an agentic or managed workload identity pool and returns them in JWK Set format, defined in RFC 7517 (https://tools.ietf.org/html/rfc7517). For now, only agentic system pools are supported. \*\*Preview\*\* This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://cloud.google.com/terms/service-terms#1). Pre-GA features are available "as is" and might have limited support. For more information, see the launch stage descriptions (https://cloud.google.com/products#product-launch-stages).
- Request: —; Response: `GoogleIdentityStsV1Jwks`

### `sts.organizations.locations.workloadIdentityPools.well-known.getOpenid-configuration`

- Versions: v1
- `GET https://sts.googleapis.com/v1/{+name}/.well-known/openid-configuration`
- Gets the OIDC provider configuration for an agentic or managed workload identity pool following the OIDC 1.0 discovery specification (https://openid.net/specs/openid-connect-discovery-1_0.html#ProviderConfigurationResponse). For now, only agentic system pools are supported. \*\*Preview\*\* This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://cloud.google.com/terms/service-terms#1). Pre-GA features are available "as is" and might have limited support. For more information, see the launch stage descriptions (https://cloud.google.com/products#product-launch-stages).
- Request: —; Response: `GoogleIdentityStsV1OpenIdProviderConfig`

### `sts.projects.locations.workloadIdentityPools.openid.getJwks`

- Versions: v1
- `GET https://sts.googleapis.com/v1/{+name}/openid/jwks`
- Fetches the signing keys for an agentic or managed workload identity pool and returns them in JWK Set format, defined in RFC 7517 (https://tools.ietf.org/html/rfc7517). For now, only agentic system pools are supported. \*\*Preview\*\* This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://cloud.google.com/terms/service-terms#1). Pre-GA features are available "as is" and might have limited support. For more information, see the launch stage descriptions (https://cloud.google.com/products#product-launch-stages).
- Request: —; Response: `GoogleIdentityStsV1Jwks`

### `sts.projects.locations.workloadIdentityPools.well-known.getOpenid-configuration`

- Versions: v1
- `GET https://sts.googleapis.com/v1/{+name}/.well-known/openid-configuration`
- Gets the OIDC provider configuration for an agentic or managed workload identity pool following the OIDC 1.0 discovery specification (https://openid.net/specs/openid-connect-discovery-1_0.html#ProviderConfigurationResponse). For now, only agentic system pools are supported. \*\*Preview\*\* This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://cloud.google.com/terms/service-terms#1). Pre-GA features are available "as is" and might have limited support. For more information, see the launch stage descriptions (https://cloud.google.com/products#product-launch-stages).
- Request: —; Response: `GoogleIdentityStsV1OpenIdProviderConfig`

### `sts.token`

- Versions: v1, v1beta
- `POST https://sts.googleapis.com/v1/token`
- Exchanges a credential for a Google OAuth 2.0 access token. The token asserts an external identity within an identity pool, or it applies a Credential Access Boundary to a Google access token. Note that workforce pools do not support Credential Access Boundaries. When you call this method, do not send the `Authorization` HTTP header in the request. This method does not require the `Authorization` header, and using the header can cause the request to fail.
- Request: [`GoogleIdentityStsV1ExchangeTokenRequest` (v1)](../../rest-schemas/sts/sts.md#googleidentitystsv1exchangetokenrequest), [`GoogleIdentityStsV1betaExchangeTokenRequest` (v1beta)](../../rest-schemas/sts/sts.md#googleidentitystsv1betaexchangetokenrequest); Response: [`GoogleIdentityStsV1ExchangeTokenResponse` (v1)](../../rest-schemas/sts/sts.md#googleidentitystsv1exchangetokenresponse), [`GoogleIdentityStsV1betaExchangeTokenResponse` (v1beta)](../../rest-schemas/sts/sts.md#googleidentitystsv1betaexchangetokenresponse)
- Request body fields that not every version has (Discovery documents): `actorToken`, `actorTokenType` (v1 only). Send only the fields of the version you call.

### Example request

Generated from the Discovery entry of `sts.organizations.locations.workloadIdentityPools.openid.getJwks` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION/workloadIdentityPools/WORKLOAD_IDENTITY_POOL/openid/jwks HTTP/1.1
Host: sts.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `sts.organizations.locations.workloadIdentityPools.openid.getJwks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the pool whose JWKs need to be retrieved. Format: 'organizations/{ORGANIZATION_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' 'projects/{PROJECT_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' Example(s): 'organizations/1234/locations/global/workloadIdentityPools/agents.global.org-1234.system.id.goog' 'projects/12345678/locations/global/workloadIdentityPools/agents.global.proj-12345678.system.id.goog' Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/workloadIdentityPools/{workloadIdentityPoolsId}`. In the text, `organizations/{ORGANIZATION_NUMBER}`, `projects/{PROJECT_NUMBER}` name other routes, not this method (see Notes). |

### `sts.organizations.locations.workloadIdentityPools.well-known.getOpenid-configuration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the pool whose OpenID provider configuration to retrieve. Format: 'organizations/{ORGANIZATION_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' 'projects/{PROJECT_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' Example: 'organizations/1234/locations/global/workloadIdentityPools/agents.global.org-1234.system.id.goog' 'projects/12345678/locations/global/workloadIdentityPools/agents.global.proj-12345678.system.id.goog' Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/workloadIdentityPools/{workloadIdentityPoolsId}`. In the text, `organizations/{ORGANIZATION_NUMBER}`, `projects/{PROJECT_NUMBER}` name other routes, not this method (see Notes). |

### `sts.projects.locations.workloadIdentityPools.openid.getJwks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the pool whose JWKs need to be retrieved. Format: 'organizations/{ORGANIZATION_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' 'projects/{PROJECT_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' Example(s): 'organizations/1234/locations/global/workloadIdentityPools/agents.global.org-1234.system.id.goog' 'projects/12345678/locations/global/workloadIdentityPools/agents.global.proj-12345678.system.id.goog' Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workloadIdentityPools/{workloadIdentityPoolsId}`. In the text, `organizations/{ORGANIZATION_NUMBER}`, `projects/{PROJECT_NUMBER}` name other routes, not this method (see Notes). |

### `sts.projects.locations.workloadIdentityPools.well-known.getOpenid-configuration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the pool whose OpenID provider configuration to retrieve. Format: 'organizations/{ORGANIZATION_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' 'projects/{PROJECT_NUMBER}/locations/global/workloadIdentityPools/{POOL_ID}' Example: 'organizations/1234/locations/global/workloadIdentityPools/agents.global.org-1234.system.id.goog' 'projects/12345678/locations/global/workloadIdentityPools/agents.global.proj-12345678.system.id.goog' Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workloadIdentityPools/{workloadIdentityPoolsId}`. In the text, `organizations/{ORGANIZATION_NUMBER}`, `projects/{PROJECT_NUMBER}` name other routes, not this method (see Notes). |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `sts` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/sts.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/sts.v1.json, v1beta (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/sts.v1beta.json). Resources on this page: organizations, projects, v1.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/sts/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`sts` v1 revision 20261028, v1beta revision 20261028) each list 48 endpoints of the form `https://sts.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `asia-southeast4`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://sts.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://sts.africa-south1.rep.googleapis.com/`) and keep the path.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://sts.googleapis.com/$discovery/rest?version=v1, https://sts.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
