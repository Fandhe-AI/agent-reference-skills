---
source:
  - https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1
  - https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1beta
  - https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1alpha
---

# Agent Identity Credentials API message schemas (agentidentitycredentials)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/agentidentitycredentials/`.

### `GoogleCloudAgentidentitycredentialsV1_ConsentRejected`

- Indicates the user has rejected the permission delegation or canceled the request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsRequest`

- Request message for `FinalizeCredentials`.
- Version: v1

### `GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsResponse`

- Response message for `FinalizeCredentials`. Intentionally empty.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1_Pending`

- Indicates that the credential retrieval is pending. The caller should retry the `RetrieveCredentials` request after some time.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1_RetrieveCredentialsRequest`

- Request message for `RetrieveCredentials`.
- Version: v1

### `GoogleCloudAgentidentitycredentialsV1_RetrieveCredentialsResponse`

- Response message for `RetrieveCredentials`. Contains the access tokens and related artifacts.
- Version: v1

### `GoogleCloudAgentidentitycredentialsV1_Success`

- Message indicating successful retrieval of credentials.
- Version: v1

### `GoogleCloudAgentidentitycredentialsV1_UriConsentRequired`

- Indicates that the user must visit the provided URI to consent to delegate permission to the agent to act on their behalf. The caller can either poll the `RetrieveCredentials` method, or await the /ValidateUserId callback.
- Version: v1

### `GoogleCloudAgentidentitycredentialsV1alpha_ConsentRejected`

- Indicates the user has rejected the permission delegation or canceled the request.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1alpha_ExchangeCredentialsRequest`

- Request message for `ExchangeCredentials`.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_ExchangeCredentialsResponse`

- Response message for `ExchangeCredentials` containing the resulting credentials.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_FinalizeCredentialsRequest`

- Request message for `FinalizeCredentials`.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_FinalizeCredentialsResponse`

- Response message for `FinalizeCredentials`. Intentionally empty.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1alpha_Pending`

- Indicates that the credential retrieval is pending. The caller should retry the `RetrieveCredentials` request after some time.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1alpha_RetrieveCredentialsRequest`

- Request message for `RetrieveCredentials`.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_RetrieveCredentialsResponse`

- Response message for `RetrieveCredentials`. Contains the access tokens and related artifacts.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_Success`

- Message indicating successful retrieval of credentials.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_TokenBinding`

- Configuration for binding downstream credentials to client communication channel properties.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1alpha_UriConsentRequired`

- Indicates that the user must visit the provided URI to consent to delegate permission to the agent to act on their behalf. The caller can either poll the `RetrieveCredentials` method, or await the /ValidateUserId callback.
- Version: v1alpha

### `GoogleCloudAgentidentitycredentialsV1beta_ConsentRejected`

- Indicates the user has rejected the permission delegation or canceled the request.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1beta_FinalizeCredentialsRequest`

- Request message for `FinalizeCredentials`.
- Version: v1beta

### `GoogleCloudAgentidentitycredentialsV1beta_FinalizeCredentialsResponse`

- Response message for `FinalizeCredentials`. Intentionally empty.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1beta_Pending`

- Indicates that the credential retrieval is pending. The caller should retry the `RetrieveCredentials` request after some time.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAgentidentitycredentialsV1beta_RetrieveCredentialsRequest`

- Request message for `RetrieveCredentials`.
- Version: v1beta

### `GoogleCloudAgentidentitycredentialsV1beta_RetrieveCredentialsResponse`

- Response message for `RetrieveCredentials`. Contains the access tokens and related artifacts.
- Version: v1beta

### `GoogleCloudAgentidentitycredentialsV1beta_Success`

- Message indicating successful retrieval of credentials.
- Version: v1beta

### `GoogleCloudAgentidentitycredentialsV1beta_UriConsentRequired`

- Indicates that the user must visit the provided URI to consent to delegate permission to the agent to act on their behalf. The caller can either poll the `RetrieveCredentials` method, or await the /ValidateUserId callback.
- Version: v1beta

### Shape of `GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsRequest`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "consentNonce": "string",
  "userId": "string",
  "userIdValidationState": "string (byte)"
}
```

### Example `GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `CONSENT_NONCE`; replace it with your value.

```json
{
  "consentNonce": "CONSENT_NONCE",
  "userId": "USER_ID",
  "userIdValidationState": ""
}
```

## Options / Props

### `GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `consentNonce` | string | Required. The same `consent_nonce` value that was provided during retrieval in the UriConsentRequired (https://cloud.google.com/iam/docs/reference/agentidentitycredentials/rest/v1/projects.locations.authProviders.credentials/retrieve#UriConsentRequired) metadata. |
| `userId` | string | Required. The identity of the end user. |
| `userIdValidationState` | string (byte) | Required. The encrypted state passed back from the consent flow. |

### `GoogleCloudAgentidentitycredentialsV1_RetrieveCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `continueUri` | string | Optional. The URI to redirect the user to after consent is completed. This field is required for auth providers using the 3-legged OAuth flow. For other auth provider types, this field is unused but not rejected. |
| `forceRefreshToken` | string | Optional. Input only. Set this field only if the previous token was expired or invalid. This value must be the full, previously returned token string. Setting this field triggers a refresh of the access token with a stored refresh token, if possible, or a new consent flow. |
| `scopes` | `array<string>` | Optional. The OAuth scopes required for this access. |
| `userId` | string | Required. The identity of the end user. |

### `GoogleCloudAgentidentitycredentialsV1_RetrieveCredentialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `consentRejected` | GoogleCloudAgentidentitycredentialsV1_ConsentRejected | Message indicating consent was rejected. |
| `pending` | GoogleCloudAgentidentitycredentialsV1_Pending | Message indicating credential retrieval is pending. |
| `success` | GoogleCloudAgentidentitycredentialsV1_Success | Message indicating credentials were successfully retrieved. |
| `uriConsentRequired` | GoogleCloudAgentidentitycredentialsV1_UriConsentRequired | Message indicating URI-based consent is required. |

### `GoogleCloudAgentidentitycredentialsV1_Success` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | The expiration time of the token. This does not guarantee that the token will be valid until this time, since the token could be revoked earlier. There could also be clock skew between the auth provider and the client so it may expire slightly earlier. If not set, the token might be permanent or it may be that the service does not (or cannot) know when it will expire. |
| `header` | string | The HTTP header name where the token should be placed. |
| `scopes` | `array<string>` | The scopes actually associated with the retrieved token. End users may have rejected some requested scopes, or the third-party authorization servers can return a different set of scopes than what was asked for. Callers should verify that all required scopes for their intended use are included in this list. |
| `token` | string | The retrieved access token or credential for the end user. On an MCP tool call, for an invalid token the OAuth spec states that this should return `401` or `403`, but MCP servers may implement this differently. If you get any flavor of `PERMISSION_DENIED`, retry your original request to `RetrieveCredentials` with force_refresh_token set to the expired/invalid token string, which will fetch a new token or initiate a new consent flow. |

### `GoogleCloudAgentidentitycredentialsV1_UriConsentRequired` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUri` | string | Output only. The URL where the user should be redirected to grant consent. This will always be present. |
| `consentNonce` | string | Output only. A one-time, randomly generated value that validates the entire consent flow is handled by a single user, avoiding CSRF attacks. It must be submitted with the `FinalizeCredentials` request to complete the OAuth exchange. This will always be present. Implemented per RFC 6819 Section 5.3.5 (https://www.rfc-editor.org/rfc/rfc6819#section-5.3.5). |
| `uid` | string | Output only. The unique ID of the credentials retrieval operation. |

### `GoogleCloudAgentidentitycredentialsV1alpha_ExchangeCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `scopes` | `array<string>` | Optional. The desired downstream OAuth scopes to request for the exchanged token. |
| `sourceCredential` | string | Required. The incoming identity or assertion token to be exchanged. |
| `targetTokenType` | string enum | Optional. The desired target token type to be returned from the exchange. If unspecified, defaults to the token type configured on the AuthProvider. Values: `TARGET_TOKEN_TYPE_UNSPECIFIED`, `TARGET_TOKEN_TYPE_ACCESS_TOKEN`, `TARGET_TOKEN_TYPE_ID_JAG`. |
| `tokenBinding` | GoogleCloudAgentidentitycredentialsV1alpha_TokenBinding | Optional. The token binding parameters to be applied to downstream tokens and embedded into the ID-JAG assertion. |

### `GoogleCloudAgentidentitycredentialsV1alpha_ExchangeCredentialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `acquireTime` | string (google-datetime) | Optional. The time when the token was acquired. |
| `expireTime` | string (google-datetime) | Optional. The expiration time of the exchanged access token. |
| `scopes` | `array<string>` | The scopes actually associated with the retrieved token. |
| `token` | string | The user-consented workforce access token resulting from the exchange. |

### `GoogleCloudAgentidentitycredentialsV1alpha_FinalizeCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `consentNonce` | string | Required. The same `consent_nonce` value that was provided during retrieval in the UriConsentRequired (https://cloud.google.com/iam/docs/reference/agentidentitycredentials/rest/v1/projects.locations.authProviders.credentials/retrieve#UriConsentRequired) metadata. |
| `userId` | string | Required. The identity of the end user. |
| `userIdValidationState` | string (byte) | Required. The encrypted state passed back from the consent flow. |

### `GoogleCloudAgentidentitycredentialsV1alpha_RetrieveCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `continueUri` | string | Optional. The URI to redirect the user to after consent is completed. This field is required for auth providers using the 3-legged OAuth flow. For other auth provider types, this field is unused but not rejected. |
| `forceRefreshToken` | string | Optional. Input only. Set this field only if the previous token was expired or invalid. This value must be the full, previously returned token string. Setting this field triggers a refresh of the access token with a stored refresh token, if possible, or a new consent flow. |
| `scopes` | `array<string>` | Optional. The OAuth scopes required for this access. |
| `userId` | string | Required. The identity of the end user. |

### `GoogleCloudAgentidentitycredentialsV1alpha_RetrieveCredentialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `consentRejected` | GoogleCloudAgentidentitycredentialsV1alpha_ConsentRejected | Message indicating consent was rejected. |
| `pending` | GoogleCloudAgentidentitycredentialsV1alpha_Pending | Message indicating credential retrieval is pending. |
| `success` | GoogleCloudAgentidentitycredentialsV1alpha_Success | Message indicating credentials were successfully retrieved. |
| `uriConsentRequired` | GoogleCloudAgentidentitycredentialsV1alpha_UriConsentRequired | Message indicating URI-based consent is required. |

### `GoogleCloudAgentidentitycredentialsV1alpha_Success` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | The expiration time of the token. This does not guarantee that the token will be valid until this time, since the token could be revoked earlier. There could also be clock skew between the auth provider and the client so it may expire slightly earlier. If not set, the token might be permanent or it may be that the service does not (or cannot) know when it will expire. |
| `header` | string | The HTTP header name where the token should be placed. |
| `scopes` | `array<string>` | The scopes actually associated with the retrieved token. End users may have rejected some requested scopes, or the third-party authorization servers can return a different set of scopes than what was asked for. Callers should verify that all required scopes for their intended use are included in this list. |
| `token` | string | The retrieved access token or credential for the end user. On an MCP tool call, for an invalid token the OAuth spec states that this should return `401` or `403`, but MCP servers may implement this differently. If you get any flavor of `PERMISSION_DENIED`, retry your original request to `RetrieveCredentials` with force_refresh_token set to the expired/invalid token string, which will fetch a new token or initiate a new consent flow. |

### `GoogleCloudAgentidentitycredentialsV1alpha_TokenBinding` fields

| Field | Type | Description |
|---|---|---|
| `certificateFingerprint` | string | Optional. The base64url-encoded SHA-256 hash of the DER-encoded X.509 client certificate, as defined in RFC 8705 Section 3.1 (corresponding to "x5t#S256"). Format requirements: - Base64url encoding (RFC 4648 Section 5) using URL-safe characters ('-' and '\_') without padding ('='). - Exactly 43 characters long for a 256-bit SHA-256 digest. |

### `GoogleCloudAgentidentitycredentialsV1alpha_UriConsentRequired` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUri` | string | Output only. The URL where the user should be redirected to grant consent. This will always be present. |
| `consentNonce` | string | Output only. A one-time, randomly generated value that validates the entire consent flow is handled by a single user, avoiding CSRF attacks. It must be submitted with the `FinalizeCredentials` request to complete the OAuth exchange. This will always be present. Implemented per RFC 6819 Section 5.3.5 (https://www.rfc-editor.org/rfc/rfc6819#section-5.3.5). |
| `uid` | string | Output only. The unique ID of the credentials retrieval operation. |

### `GoogleCloudAgentidentitycredentialsV1beta_FinalizeCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `consentNonce` | string | Required. The same `consent_nonce` value that was provided during retrieval in the UriConsentRequired (https://cloud.google.com/iam/docs/reference/agentidentitycredentials/rest/v1/projects.locations.authProviders.credentials/retrieve#UriConsentRequired) metadata. |
| `userId` | string | Required. The identity of the end user. |
| `userIdValidationState` | string (byte) | Required. The encrypted state passed back from the consent flow. |

### `GoogleCloudAgentidentitycredentialsV1beta_RetrieveCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `continueUri` | string | Optional. The URI to redirect the user to after consent is completed. This field is required for auth providers using the 3-legged OAuth flow. For other auth provider types, this field is unused but not rejected. |
| `forceRefreshToken` | string | Optional. Input only. Set this field only if the previous token was expired or invalid. This value must be the full, previously returned token string. Setting this field triggers a refresh of the access token with a stored refresh token, if possible, or a new consent flow. |
| `scopes` | `array<string>` | Optional. The OAuth scopes required for this access. |
| `userId` | string | Required. The identity of the end user. |

### `GoogleCloudAgentidentitycredentialsV1beta_RetrieveCredentialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `consentRejected` | GoogleCloudAgentidentitycredentialsV1beta_ConsentRejected | Message indicating consent was rejected. |
| `pending` | GoogleCloudAgentidentitycredentialsV1beta_Pending | Message indicating credential retrieval is pending. |
| `success` | GoogleCloudAgentidentitycredentialsV1beta_Success | Message indicating credentials were successfully retrieved. |
| `uriConsentRequired` | GoogleCloudAgentidentitycredentialsV1beta_UriConsentRequired | Message indicating URI-based consent is required. |

### `GoogleCloudAgentidentitycredentialsV1beta_Success` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | The expiration time of the token. This does not guarantee that the token will be valid until this time, since the token could be revoked earlier. There could also be clock skew between the auth provider and the client so it may expire slightly earlier. If not set, the token might be permanent or it may be that the service does not (or cannot) know when it will expire. |
| `header` | string | The HTTP header name where the token should be placed. |
| `scopes` | `array<string>` | The scopes actually associated with the retrieved token. End users may have rejected some requested scopes, or the third-party authorization servers can return a different set of scopes than what was asked for. Callers should verify that all required scopes for their intended use are included in this list. |
| `token` | string | The retrieved access token or credential for the end user. On an MCP tool call, for an invalid token the OAuth spec states that this should return `401` or `403`, but MCP servers may implement this differently. If you get any flavor of `PERMISSION_DENIED`, retry your original request to `RetrieveCredentials` with force_refresh_token set to the expired/invalid token string, which will fetch a new token or initiate a new consent flow. |

### `GoogleCloudAgentidentitycredentialsV1beta_UriConsentRequired` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUri` | string | Output only. The URL where the user should be redirected to grant consent. This will always be present. |
| `consentNonce` | string | Output only. A one-time, randomly generated value that validates the entire consent flow is handled by a single user, avoiding CSRF attacks. It must be submitted with the `FinalizeCredentials` request to complete the OAuth exchange. This will always be present. Implemented per RFC 6819 Section 5.3.5 (https://www.rfc-editor.org/rfc/rfc6819#section-5.3.5). |
| `uid` | string | Output only. The unique ID of the credentials retrieval operation. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `agentidentitycredentials` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/agentidentitycredentials.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260813) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/agentidentitycredentials.v1.json, v1beta (revision 20260813) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/agentidentitycredentials.v1beta.json, v1alpha (revision 20260912) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/agentidentitycredentials.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1, https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1beta, https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
