---
source:
  - https://binaryauthorization.googleapis.com/$discovery/rest?version=v1
  - https://binaryauthorization.googleapis.com/$discovery/rest?version=v1beta1
---

# Binary Authorization API REST API (binaryauthorization)

## Signature / Usage

Base URL: `https://binaryauthorization.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `binaryauthorization.projects.attestors.create`

- Versions: v1, v1beta1
- `POST https://binaryauthorization.googleapis.com/v1/{+parent}/attestors`
- Creates an attestor, and returns a copy of the new attestor. Returns `NOT_FOUND` if the project does not exist, `INVALID_ARGUMENT` if the request is malformed, `ALREADY_EXISTS` if the attestor already exists.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Attestor` (v1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor), [`Attestor` (v1beta1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor-v1beta1); Response: [`Attestor` (v1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor), [`Attestor` (v1beta1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor-v1beta1)
- Request body fields that not every version has (Discovery documents): `userOwnedGrafeasNote` (v1 only); `userOwnedDrydockNote` (v1beta1 only). Send only the fields of the version you call.

### `binaryauthorization.projects.attestors.delete`

- Versions: v1, v1beta1
- `DELETE https://binaryauthorization.googleapis.com/v1/{+name}`
- Deletes an attestor. Returns `NOT_FOUND` if the attestor does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `binaryauthorization.projects.attestors.get`

- Versions: v1, v1beta1
- `GET https://binaryauthorization.googleapis.com/v1/{+name}`
- Gets an attestor. Returns `NOT_FOUND` if the attestor does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Attestor` (v1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor), [`Attestor` (v1beta1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor-v1beta1)

### `binaryauthorization.projects.attestors.getIamPolicy`

- Versions: v1, v1beta1
- `GET https://binaryauthorization.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IamPolicy`

### `binaryauthorization.projects.attestors.list`

- Versions: v1, v1beta1
- `GET https://binaryauthorization.googleapis.com/v1/{+parent}/attestors`
- Lists attestors. Returns `INVALID_ARGUMENT` if the project does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListAttestorsResponse`](../../rest-schemas/binaryauthorization/binaryauthorization.md#listattestorsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `binaryauthorization.projects.attestors.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://binaryauthorization.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `IamPolicy`

### `binaryauthorization.projects.attestors.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://binaryauthorization.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `binaryauthorization.projects.attestors.update`

- Versions: v1, v1beta1
- `PUT https://binaryauthorization.googleapis.com/v1/{+name}`
- Updates an attestor. Returns `NOT_FOUND` if the attestor does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Attestor` (v1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor), [`Attestor` (v1beta1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor-v1beta1); Response: [`Attestor` (v1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor), [`Attestor` (v1beta1)](../../rest-schemas/binaryauthorization/binaryauthorization.md#attestor-v1beta1)
- Request body fields that not every version has (Discovery documents): `userOwnedGrafeasNote` (v1 only); `userOwnedDrydockNote` (v1beta1 only). Send only the fields of the version you call.

### `binaryauthorization.projects.attestors.validateAttestationOccurrence`

- Versions: v1, v1beta1
- `POST https://binaryauthorization.googleapis.com/v1/{+attestor}:validateAttestationOccurrence`
- Returns whether the given `Attestation` for the given image URI was signed by the given `Attestor`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ValidateAttestationOccurrenceRequest`; Response: `ValidateAttestationOccurrenceResponse`

### `binaryauthorization.projects.getPolicy`

- Versions: v1, v1beta1
- `GET https://binaryauthorization.googleapis.com/v1/{+name}`
- A policy specifies the attestors that must attest to a container image, before the project is allowed to deploy that image. There is at most one policy per project. All image admission requests are permitted if a project has no policy. Gets the policy for this project. Returns a default policy if the project does not have one.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `binaryauthorization.projects.platforms.gke.policies.evaluate`

- Versions: v1
- `POST https://binaryauthorization.googleapis.com/v1/{+name}:evaluate`
- Evaluates a Kubernetes object versus a GKE platform policy. Returns `NOT_FOUND` if the policy doesn't exist, `INVALID_ARGUMENT` if the policy or request is malformed and `PERMISSION_DENIED` if the client does not have sufficient permissions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvaluateGkePolicyRequest`; Response: `EvaluateGkePolicyResponse`

### `binaryauthorization.projects.platforms.policies.create`

- Versions: v1
- `POST https://binaryauthorization.googleapis.com/v1/{+parent}/policies`
- Creates a platform policy, and returns a copy of it. Returns `NOT_FOUND` if the project or platform doesn't exist, `INVALID_ARGUMENT` if the request is malformed, `ALREADY_EXISTS` if the policy already exists, and `INVALID_ARGUMENT` if the policy contains a platform-specific policy that does not match the platform value specified in the URL.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PlatformPolicy`; Response: `PlatformPolicy`

### `binaryauthorization.projects.platforms.policies.delete`

- Versions: v1
- `DELETE https://binaryauthorization.googleapis.com/v1/{+name}`
- Deletes a platform policy. Returns `NOT_FOUND` if the policy doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `binaryauthorization.projects.platforms.policies.get`

- Versions: v1
- `GET https://binaryauthorization.googleapis.com/v1/{+name}`
- Gets a platform policy. Returns `NOT_FOUND` if the policy doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PlatformPolicy`

### `binaryauthorization.projects.platforms.policies.list`

- Versions: v1
- `GET https://binaryauthorization.googleapis.com/v1/{+parent}/policies`
- Lists platform policies owned by a project in the specified platform. Returns `INVALID_ARGUMENT` if the project or the platform doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPlatformPoliciesResponse`

### `binaryauthorization.projects.platforms.policies.replacePlatformPolicy`

- Versions: v1
- `PUT https://binaryauthorization.googleapis.com/v1/{+name}`
- Replaces a platform policy. Returns `NOT_FOUND` if the policy doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PlatformPolicy`; Response: `PlatformPolicy`

### `binaryauthorization.projects.policy.getIamPolicy`

- Versions: v1, v1beta1
- `GET https://binaryauthorization.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IamPolicy`

### `binaryauthorization.projects.policy.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://binaryauthorization.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `IamPolicy`

### `binaryauthorization.projects.policy.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://binaryauthorization.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `binaryauthorization.projects.updatePolicy`

- Versions: v1, v1beta1
- `PUT https://binaryauthorization.googleapis.com/v1/{+name}`
- Creates or updates a project's policy, and returns a copy of the new policy. A policy is always updated as a whole, to avoid race conditions with concurrent policy enforcement (or management!) requests. Returns `NOT_FOUND` if the project does not exist, `INVALID_ARGUMENT` if the request is malformed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Policy`; Response: `Policy`

### `binaryauthorization.systempolicy.getPolicy`

- Versions: v1, v1beta1
- `GET https://binaryauthorization.googleapis.com/v1/{+name}`
- Gets the current system policy in the specified location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### Example request

Generated from the Discovery entry of `binaryauthorization.projects.attestors.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/attestors/ATTESTOR HTTP/1.1
Host: binaryauthorization.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `binaryauthorization.projects.attestors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of this attestor. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `attestorId` | query | string | yes | Required. The attestors ID. |

### `binaryauthorization.projects.attestors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the attestors to delete, in the format `projects/*/attestors/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/attestors/{attestorsId}`. |

### `binaryauthorization.projects.attestors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the attestor to retrieve, in the format `projects/*/attestors/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/attestors/{attestorsId}`. |

### `binaryauthorization.projects.attestors.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/attestors/{attestorsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `binaryauthorization.projects.attestors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project associated with the attestors, in the format `projects/*`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server may return fewer results than requested. If unspecified, the server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. Typically, this is the value of ListAttestorsResponse.next_page_token returned from the previous call to the `ListAttestors` method. In the REST JSON response the field is `nextPageToken` (`ListAttestorsResponse`); pass its value as `pageToken`. |

### `binaryauthorization.projects.attestors.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/attestors/{attestorsId}`. |

### `binaryauthorization.projects.attestors.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/attestors/{attestorsId}`. |

### `binaryauthorization.projects.attestors.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name, in the format: `projects/*/attestors/*`. This field may not be updated. Format for this method (from its `flatPath`): `projects/{projectsId}/attestors/{attestorsId}`. |

### `binaryauthorization.projects.attestors.validateAttestationOccurrence` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `attestor` | path | string | yes | Required. The resource name of the Attestor of the occurrence, in the format `projects/*/attestors/*`. |

### `binaryauthorization.projects.getPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the policy to retrieve, in the format `projects/*/policy`. Format for this method (from its `flatPath`): `projects/{projectsId}/policy`. |

### `binaryauthorization.projects.platforms.gke.policies.evaluate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the platform policy to evaluate in the format `projects/*/platforms/*/policies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/platforms/gke/policies/{policiesId}`. |

### `binaryauthorization.projects.platforms.policies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of this platform policy. Format for this method (from its `flatPath`): `projects/{projectsId}/platforms/{platformsId}`. |
| `policyId` | query | string | yes | Required. The platform policy ID. |

### `binaryauthorization.projects.platforms.policies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the platform policy to delete, in the format `projects/*/platforms/*/policies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/platforms/{platformsId}/policies/{policiesId}`. |
| `etag` | query | string | no | Optional. Used to prevent deleting the policy when another request has updated it since it was retrieved. |

### `binaryauthorization.projects.platforms.policies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the platform policy to retrieve in the format `projects/*/platforms/*/policies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/platforms/{platformsId}/policies/{policiesId}`. |

### `binaryauthorization.projects.platforms.policies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the platform associated with the platform policies using the format `projects/*/platforms/*`. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server may return fewer results than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. Typically, this is the value of ListPlatformPoliciesResponse.next_page_token returned from the previous call to the `ListPlatformPolicies` method. In the REST JSON response the field is `nextPageToken` (`ListPlatformPoliciesResponse`); pass its value as `pageToken`. |

### `binaryauthorization.projects.platforms.policies.replacePlatformPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The relative resource name of the Binary Authorization platform policy, in the form of `projects/*/platforms/*/policies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/platforms/{platformsId}/policies/{policiesId}`. |

### `binaryauthorization.projects.policy.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/policy`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `binaryauthorization.projects.policy.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/policy`. |

### `binaryauthorization.projects.policy.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/policy`. |

### `binaryauthorization.projects.updatePolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name, in the format `projects/*/policy`. There is at most one policy per project. Format for this method (from its `flatPath`): `projects/{projectsId}/policy`. |

### `binaryauthorization.systempolicy.getPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name, in the format `locations/*/policy`. Note that the system policy is not associated with a project. Format for this method (from its `flatPath`): `locations/{locationsId}/policy`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `binaryauthorization` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/binaryauthorization.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260703) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/binaryauthorization.v1.json, v1beta1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/binaryauthorization.v1beta1.json). Resources on this page: projects, systempolicy.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/binaryauthorization/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `binaryauthorization.projects.platforms.policies.replacePlatformPolicy`, `name` in `binaryauthorization.projects.updatePolicy`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Source: https://binaryauthorization.googleapis.com/$discovery/rest?version=v1, https://binaryauthorization.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
