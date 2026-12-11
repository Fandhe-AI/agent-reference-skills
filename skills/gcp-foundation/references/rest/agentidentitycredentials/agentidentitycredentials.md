---
source:
  - https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1
  - https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1beta
  - https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1alpha
---

# Agent Identity Credentials API REST API (agentidentitycredentials)

## Signature / Usage

Base URL: `https://agentidentitycredentials.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `agentidentitycredentials.projects.locations.authProviders.credentials.exchange`

- Versions: v1alpha
- `POST https://agentidentitycredentials.googleapis.com/v1alpha/{+authProvider}/credentials:exchange`
- Swaps an input credential for a target credential as per the rules and provider defined in the given auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAgentidentitycredentialsV1alpha_ExchangeCredentialsRequest`; Response: `GoogleCloudAgentidentitycredentialsV1alpha_ExchangeCredentialsResponse`

### `agentidentitycredentials.projects.locations.authProviders.credentials.finalize`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentitycredentials.googleapis.com/v1/{+authProvider}/credentials:finalize`
- Finalizes the credentials after a successful consent flow.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsRequest` (v1)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1_finalizecredentialsrequest), [`GoogleCloudAgentidentitycredentialsV1beta_FinalizeCredentialsRequest` (v1beta)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1beta_finalizecredentialsrequest), [`GoogleCloudAgentidentitycredentialsV1alpha_FinalizeCredentialsRequest` (v1alpha)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1alpha_finalizecredentialsrequest); Response: [`GoogleCloudAgentidentitycredentialsV1_FinalizeCredentialsResponse` (v1)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1_finalizecredentialsresponse), [`GoogleCloudAgentidentitycredentialsV1beta_FinalizeCredentialsResponse` (v1beta)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1beta_finalizecredentialsresponse), [`GoogleCloudAgentidentitycredentialsV1alpha_FinalizeCredentialsResponse` (v1alpha)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1alpha_finalizecredentialsresponse)

### `agentidentitycredentials.projects.locations.authProviders.credentials.retrieve`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentitycredentials.googleapis.com/v1/{+authProvider}/credentials:retrieve`
- Retrieves authorization credentials for an auth provider, or indicates what action needs to be taken to obtain credentials. If the `token` field in the response is populated, credential retrieval was successful. If one of the fields in the `result` oneof is populated, further action is required to obtain credentials, such as redirecting the user for consent. View comments on `RetrieveCredentialsResponse` for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAgentidentitycredentialsV1_RetrieveCredentialsRequest` (v1)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1_retrievecredentialsrequest), [`GoogleCloudAgentidentitycredentialsV1beta_RetrieveCredentialsRequest` (v1beta)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1beta_retrievecredentialsrequest), [`GoogleCloudAgentidentitycredentialsV1alpha_RetrieveCredentialsRequest` (v1alpha)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1alpha_retrievecredentialsrequest); Response: [`GoogleCloudAgentidentitycredentialsV1_RetrieveCredentialsResponse` (v1)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1_retrievecredentialsresponse), [`GoogleCloudAgentidentitycredentialsV1beta_RetrieveCredentialsResponse` (v1beta)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1beta_retrievecredentialsresponse), [`GoogleCloudAgentidentitycredentialsV1alpha_RetrieveCredentialsResponse` (v1alpha)](../../rest-schemas/agentidentitycredentials/agentidentitycredentials.md#googlecloudagentidentitycredentialsv1alpha_retrievecredentialsresponse)

### Example request

Generated from the Discovery entry of `agentidentitycredentials.projects.locations.authProviders.credentials.finalize` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
POST /v1/projects/PROJECT/locations/LOCATION/authProviders/AUTH_PROVIDER/credentials:finalize HTTP/1.1
Host: agentidentitycredentials.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `agentidentitycredentials.projects.locations.authProviders.credentials.exchange` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `authProvider` | path | string | yes | Required. The resource name of the auth provider. Format: `projects/{project}/locations/{location}/authProviders/{auth_provider}` |

### `agentidentitycredentials.projects.locations.authProviders.credentials.finalize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `authProvider` | path | string | yes | Required. The resource name of the auth provider. Format: `projects/{project}/locations/{location}/authProviders/{auth_provider}` |

### `agentidentitycredentials.projects.locations.authProviders.credentials.retrieve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `authProvider` | path | string | yes | Required. The resource name of the auth provider. Format: `projects/{project}/locations/{location}/authProviders/{auth_provider}` |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `agentidentitycredentials` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/agentidentitycredentials.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260813) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/agentidentitycredentials.v1.json, v1beta (revision 20260813) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/agentidentitycredentials.v1beta.json, v1alpha (revision 20260912) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/agentidentitycredentials.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/agentidentitycredentials/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1, https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1beta, https://agentidentitycredentials.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
