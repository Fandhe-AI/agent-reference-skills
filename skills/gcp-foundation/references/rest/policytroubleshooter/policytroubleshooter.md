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
- Checks whether a principal has a specific permission for a specific resource, and explains why the principal does or doesn't have that permission. # IAM Permissions Policy Troubleshooter analyzes a principal's access based on the policies that the caller has permission to view: - \*\*Allow policies:\*\* Requires `..getIamPolicy` on the target resource specified in `access_tuple.full_resource_name` and on its ancestor resources (for example, `resourcemanager.projects.getIamPolicy` or `resourcemanager.organizations.getIamPolicy`). These permissions are included in the Security Reviewer role (`roles/iam.securityReviewer`). If the role binding contains certain elements (such as custom roles, conditions, service account principal sets, or Google Groups), additional read permissions may be required. - \*\*Deny policies:\*\* Requires `iam.denypolicies.get` and `iam.denypolicies.list` on the target resource and its ancestor resources. These permissions are included in the Deny Reviewer role (`roles/iam.denyReviewer`). - \*\*Principal access boundary (PAB) policies:\*\* Requires `iam.principalaccessboundarypolicies.get` on the organization whose principal set includes the principal. This permission is included in the Principal Access Boundary Policy Viewer role (`roles/iam.principalAccessBoundaryViewer`). Also requires organization-level permissions to view policy bindings for relevant principal sets. These permissions have the form `..searchPolicyBindings`, where \`\` is the principal set and \`\` is the service that owns the principal set (for example, `resourcemanager.projects.searchPolicyBindings` or `iam.workforcePools.searchPolicyBindings`). For more information, see Required permissions for Policy Troubleshooter (https://cloud.google.com/policy-intelligence/docs/troubleshoot-access#required-permissions).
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

- Generated from the Discovery document(s) v3, v1, v3beta, v1beta of `policytroubleshooter` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/policytroubleshooter.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v3 (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/policytroubleshooter.v3.json, v1 (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/policytroubleshooter.v1.json, v3beta (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/policytroubleshooter.v3beta.json, v1beta (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/policytroubleshooter.v1beta.json). Resources on this page: iam.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/policytroubleshooter/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `policytroubleshooter.iam.troubleshoot`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Source: https://policytroubleshooter.googleapis.com/$discovery/rest?version=v3, https://policytroubleshooter.googleapis.com/$discovery/rest?version=v1, https://policytroubleshooter.googleapis.com/$discovery/rest?version=v3beta, https://policytroubleshooter.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
