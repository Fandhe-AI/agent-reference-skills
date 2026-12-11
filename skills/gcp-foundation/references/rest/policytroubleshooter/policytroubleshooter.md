---
source:
  - https://policytroubleshooter.googleapis.com/$discovery/rest?version=v3
  - https://policytroubleshooter.googleapis.com/$discovery/rest?version=v1
  - https://policytroubleshooter.googleapis.com/$discovery/rest?version=v3beta
  - https://policytroubleshooter.googleapis.com/$discovery/rest?version=v1beta
---

# Policy Troubleshooter API REST API (policytroubleshooter)

## Signature / Usage

Base URL: `https://policytroubleshooter.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `policytroubleshooter.iam.troubleshoot`

- Versions: v3, v1, v3beta, v1beta
- `POST https://policytroubleshooter.googleapis.com/v3/iam:troubleshoot`
- Checks whether a principal has a specific permission for a specific resource, and explains why the principal does or doesn't have that permission.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudPolicytroubleshooterIamV3TroubleshootIamPolicyRequest` (v3)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooteriamv3troubleshootiampolicyrequest), [`GoogleCloudPolicytroubleshooterV1TroubleshootIamPolicyRequest` (v1)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooterv1troubleshootiampolicyrequest), [`GoogleCloudPolicytroubleshooterIamV3betaTroubleshootIamPolicyRequest` (v3beta)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooteriamv3betatroubleshootiampolicyrequest), [`GoogleCloudPolicytroubleshooterV1betaTroubleshootIamPolicyRequest` (v1beta)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooterv1betatroubleshootiampolicyrequest); Response: [`GoogleCloudPolicytroubleshooterIamV3TroubleshootIamPolicyResponse` (v3)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooteriamv3troubleshootiampolicyresponse), [`GoogleCloudPolicytroubleshooterV1TroubleshootIamPolicyResponse` (v1)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooterv1troubleshootiampolicyresponse), [`GoogleCloudPolicytroubleshooterIamV3betaTroubleshootIamPolicyResponse` (v3beta)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooteriamv3betatroubleshootiampolicyresponse), [`GoogleCloudPolicytroubleshooterV1betaTroubleshootIamPolicyResponse` (v1beta)](../../rest-schemas/policytroubleshooter/policytroubleshooter.md#googlecloudpolicytroubleshooterv1betatroubleshootiampolicyresponse)

### `policytroubleshooter.iam.troubleshootError`

- Versions: v3beta
- `POST https://policytroubleshooter.googleapis.com/v3beta/iam:troubleshootError`
- Checks the access request associated with the error identifier and explains why the access is denied by IAM policies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudPolicytroubleshooterIamV3betaTroubleshootIamPolicyErrorRequest`; Response: `GoogleCloudPolicytroubleshooterIamV3betaTroubleshootIamPolicyErrorResponse`

### Example request

Generated from the Discovery entry of `policytroubleshooter.iam.troubleshoot` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
POST /v3/iam:troubleshoot HTTP/1.1
Host: policytroubleshooter.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Notes

- Generated from the Discovery document(s) v3, v1, v3beta, v1beta of `policytroubleshooter` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/policytroubleshooter.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20260111) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policytroubleshooter.v3.json, v1 (revision 20240707) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policytroubleshooter.v1.json, v3beta (revision 20261025) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policytroubleshooter.v3beta.json, v1beta (revision 20240707) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policytroubleshooter.v1beta.json). Resources on this page: iam.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/policytroubleshooter/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://policytroubleshooter.googleapis.com/$discovery/rest?version=v3, https://policytroubleshooter.googleapis.com/$discovery/rest?version=v1, https://policytroubleshooter.googleapis.com/$discovery/rest?version=v3beta, https://policytroubleshooter.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
