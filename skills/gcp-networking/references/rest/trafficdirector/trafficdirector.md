---
source:
  - https://trafficdirector.googleapis.com/$discovery/rest?version=v3
  - https://trafficdirector.googleapis.com/$discovery/rest?version=v2
---

# Traffic Director API REST API (trafficdirector)

## Signature / Usage

Base URL: `https://trafficdirector.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `trafficdirector.discovery.client_status`

- Versions: v3, v2
- `POST https://trafficdirector.googleapis.com/v3/discovery:client_status`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ClientStatusRequest` (v3)](../../rest-schemas/trafficdirector/trafficdirector.md#clientstatusrequest), [`ClientStatusRequest` (v2)](../../rest-schemas/trafficdirector/trafficdirector.md#clientstatusrequest-v2); Response: [`ClientStatusResponse`](../../rest-schemas/trafficdirector/trafficdirector.md#clientstatusresponse) (same fields in v3, v2; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))
- Request body fields that not every version has (Discovery documents): `excludeResourceContents`, `node` (v3 only). Send only the fields of the version you call.

### Example request

Generated from the Discovery entry of `trafficdirector.discovery.client_status` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
POST /v3/discovery:client_status HTTP/1.1
Host: trafficdirector.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Notes

- Generated from the Discovery document(s) v3, v2 of `trafficdirector` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/trafficdirector.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20260810) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/trafficdirector.v3.json, v2 (revision 20260427) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/trafficdirector.v2.json). Resources on this page: discovery.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/trafficdirector/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`trafficdirector` v3 revision 20260810, v2 revision 20260427) each list 47 endpoints of the form `https://trafficdirector.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://trafficdirector.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://trafficdirector.africa-south1.rep.googleapis.com/`) and keep the path.
- Source: https://trafficdirector.googleapis.com/$discovery/rest?version=v3, https://trafficdirector.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
