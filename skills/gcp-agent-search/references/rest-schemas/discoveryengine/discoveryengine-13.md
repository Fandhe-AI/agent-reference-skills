---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 13/13)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction`

- Creates a one-way mapping of terms in search query to synonyms. The specified synonyms will act as synonyms for each of the specified search terms. The search terms will not act as synonyms for each other. Example: Query with "shoes" will also be considered as query with "running shoes", but query with "running shoes" will not be considered as query with "shoes".
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToTargetPrincipal`

- Transfers ownership to a specific user.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationRequest`

- Request message for the AuthorizationService.ValidateUserAuthorization method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationResponse`

- Response message for the AuthorizationService.ValidateUserAuthorization method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaControlOnewaySynonymsAction`

- Creates a one-way mapping of terms in search query to synonyms. The specified synonyms will act as synonyms for each of the specified search terms. The search terms will not act as synonyms for each other. Example: Query with "shoes" will also be considered as query with "running shoes", but query with "running shoes" will not be considered as query with "shoes".
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### Shape of `GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "synonyms": "array<string>",
  "terms": "array<string>"
}
```

### Example `GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "synonyms": [],
  "terms": []
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1ControlOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Required. Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |
| `terms` | `array<string>` | Required. Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |

### `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequestTransferToTargetPrincipal` fields

| Field | Type | Description |
|---|---|---|
| `principal` | string | Required. The new owner, as an IAM member string. Use `user:` for Google identities (e.g. `user:alice@example.com`); use `principal://` for workforce identity federation principals. The new owner must be an individual user who has signed in to the app and has a license that allows creating agents. Groups and service accounts are not supported. |

### `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationRequest` fields

| Field | Type | Description |
|---|---|---|
| `downstreamConnector` | string | Required. The downstream connector (auth provider) resource name from the consent redirect (`auth_provider_name`). Named `downstream_connector` to disambiguate from the "connector" in the remote agent. |
| `userIdValidationState` | string (byte) | Required. The opaque, encrypted validation state returned by Auth Manager in the consent redirect. Forwarded verbatim to FinalizeCredentials. |

### `GoogleCloudDiscoveryengineV1betaControlOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Required. Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |
| `terms` | `array<string>` | Required. Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
