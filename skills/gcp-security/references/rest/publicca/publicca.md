---
source:
  - https://publicca.googleapis.com/$discovery/rest?version=v1
  - https://publicca.googleapis.com/$discovery/rest?version=v1beta1
  - https://publicca.googleapis.com/$discovery/rest?version=v1alpha1
---

# Public Certificate Authority API REST API (publicca)

## Signature / Usage

Base URL: `https://publicca.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `publicca.projects.locations.externalAccountKeys.create`

- Versions: v1, v1beta1, v1alpha1
- `POST https://publicca.googleapis.com/v1/{+parent}/externalAccountKeys`
- Creates a new ExternalAccountKey bound to the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExternalAccountKey`; Response: `ExternalAccountKey`

### Example request

Generated from the Discovery entry of `publicca.projects.locations.externalAccountKeys.create` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
POST /v1/projects/PROJECT/locations/LOCATION/externalAccountKeys HTTP/1.1
Host: publicca.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `publicca.projects.locations.externalAccountKeys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this external_account_key will be created. Format: projects/\[project_id\]/locations/\[location\]. At present only the "global" location is supported. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1, v1alpha1 of `publicca` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/publicca.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20240702) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/publicca.v1.json, v1beta1 (revision 20240702) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/publicca.v1beta1.json, v1alpha1 (revision 20240702) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/publicca.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/publicca/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://publicca.googleapis.com/$discovery/rest?version=v1, https://publicca.googleapis.com/$discovery/rest?version=v1beta1, https://publicca.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
