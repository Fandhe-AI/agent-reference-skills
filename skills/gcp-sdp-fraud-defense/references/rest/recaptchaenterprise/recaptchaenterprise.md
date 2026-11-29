---
source: https://recaptchaenterprise.googleapis.com/$discovery/rest?version=v1
---

# reCAPTCHA Enterprise API REST API (recaptchaenterprise)

## Signature / Usage

Base URL: `https://recaptchaenterprise.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `recaptchaenterprise.projects.assessments.annotate`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+name}:annotate`
- Annotates a previously created Assessment to provide additional information on whether the event turned out to be authentic or fraudulent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1AnnotateAssessmentRequest`; Response: `GoogleCloudRecaptchaenterpriseV1AnnotateAssessmentResponse`

### `recaptchaenterprise.projects.assessments.create`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+parent}/assessments`
- Creates an Assessment of the likelihood an event is legitimate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1Assessment`; Response: `GoogleCloudRecaptchaenterpriseV1Assessment`

### `recaptchaenterprise.projects.firewallpolicies.create`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+parent}/firewallpolicies`
- Creates a new FirewallPolicy, specifying conditions at which reCAPTCHA Enterprise actions can be executed. A project may have a maximum of 1000 policies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1FirewallPolicy`; Response: `GoogleCloudRecaptchaenterpriseV1FirewallPolicy`

### `recaptchaenterprise.projects.firewallpolicies.delete`

- Versions: v1
- `DELETE https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Deletes the specified firewall policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `recaptchaenterprise.projects.firewallpolicies.get`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Returns the specified firewall policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1FirewallPolicy`

### `recaptchaenterprise.projects.firewallpolicies.list`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+parent}/firewallpolicies`
- Returns the list of all firewall policies that belong to a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1ListFirewallPoliciesResponse`

### `recaptchaenterprise.projects.firewallpolicies.patch`

- Versions: v1
- `PATCH https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Updates the specified firewall policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1FirewallPolicy`; Response: `GoogleCloudRecaptchaenterpriseV1FirewallPolicy`

### `recaptchaenterprise.projects.firewallpolicies.reorder`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+parent}/firewallpolicies:reorder`
- Reorders all firewall policies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1ReorderFirewallPoliciesRequest`; Response: `GoogleCloudRecaptchaenterpriseV1ReorderFirewallPoliciesResponse`

### `recaptchaenterprise.projects.keys.addIpOverride`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+name}:addIpOverride`
- Adds an IP override to a key. The following restrictions hold: \* The maximum number of IP overrides per key is 1000. \* For any conflict (such as IP already exists or IP part of an existing IP range), an error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1AddIpOverrideRequest`; Response: `GoogleCloudRecaptchaenterpriseV1AddIpOverrideResponse`

### `recaptchaenterprise.projects.keys.create`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+parent}/keys`
- Creates a new reCAPTCHA Enterprise key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1Key`; Response: `GoogleCloudRecaptchaenterpriseV1Key`

### `recaptchaenterprise.projects.keys.delete`

- Versions: v1
- `DELETE https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Deletes the specified key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `recaptchaenterprise.projects.keys.get`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Returns the specified key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1Key`

### `recaptchaenterprise.projects.keys.getMetrics`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Get some aggregated metrics for a Key. This data can be used to build dashboards.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1Metrics`

### `recaptchaenterprise.projects.keys.getPolicy`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Get the policy for a key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1Policy`

### `recaptchaenterprise.projects.keys.list`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+parent}/keys`
- Returns the list of all keys that belong to a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1ListKeysResponse`

### `recaptchaenterprise.projects.keys.listIpOverrides`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+parent}:listIpOverrides`
- Lists all IP overrides for a key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1ListIpOverridesResponse`

### `recaptchaenterprise.projects.keys.migrate`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+name}:migrate`
- Migrates an existing key from reCAPTCHA to reCAPTCHA Enterprise. Once a key is migrated, it can be used from either product. SiteVerify requests are billed as CreateAssessment calls. You must be authenticated as one of the current owners of the reCAPTCHA Key, and your user must have the reCAPTCHA Enterprise Admin IAM role in the destination project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1MigrateKeyRequest`; Response: `GoogleCloudRecaptchaenterpriseV1Key`

### `recaptchaenterprise.projects.keys.patch`

- Versions: v1
- `PATCH https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Updates the specified key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1Key`; Response: `GoogleCloudRecaptchaenterpriseV1Key`

### `recaptchaenterprise.projects.keys.removeIpOverride`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+name}:removeIpOverride`
- Removes an IP override from a key. The following restrictions hold: \* If the IP isn't found in an existing IP override, a `NOT_FOUND` error is returned. \* If the IP is found in an existing IP override, but the override type does not match, a `NOT_FOUND` error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1RemoveIpOverrideRequest`; Response: `GoogleCloudRecaptchaenterpriseV1RemoveIpOverrideResponse`

### `recaptchaenterprise.projects.keys.retrieveLegacySecretKey`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+key}:retrieveLegacySecretKey`
- Returns the secret key related to the specified public key. You must use the legacy secret key only in a 3rd party integration with legacy reCAPTCHA.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1RetrieveLegacySecretKeyResponse`

### `recaptchaenterprise.projects.keys.updatePolicy`

- Versions: v1
- `PATCH https://recaptchaenterprise.googleapis.com/v1/{+name}`
- Updates the policy for a key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1Policy`; Response: `GoogleCloudRecaptchaenterpriseV1Policy`

### `recaptchaenterprise.projects.relatedaccountgroupmemberships.search`

- Versions: v1
- `POST https://recaptchaenterprise.googleapis.com/v1/{+project}/relatedaccountgroupmemberships:search`
- Search group memberships related to a given account.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsRequest`; Response: `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsResponse`

### `recaptchaenterprise.projects.relatedaccountgroups.list`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+parent}/relatedaccountgroups`
- List groups of related accounts.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupsResponse`

### `recaptchaenterprise.projects.relatedaccountgroups.memberships.list`

- Versions: v1
- `GET https://recaptchaenterprise.googleapis.com/v1/{+parent}/memberships`
- Get memberships in a group of related accounts.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupMembershipsResponse`

### Example request

Generated from the Discovery entry of `recaptchaenterprise.projects.firewallpolicies.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/firewallpolicies/FIREWALLPOLICY HTTP/1.1
Host: recaptchaenterprise.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `recaptchaenterprise.projects.assessments.annotate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Assessment, in the format `projects/{project}/assessments/{assessment}`. |

### `recaptchaenterprise.projects.assessments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in which the assessment is created, in the format `projects/{project}`. |

### `recaptchaenterprise.projects.firewallpolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project this policy applies to, in the format `projects/{project}`. |

### `recaptchaenterprise.projects.firewallpolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the policy to be deleted, in the format `projects/{project}/firewallpolicies/{firewallpolicy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/firewallpolicies/{firewallpoliciesId}`. |

### `recaptchaenterprise.projects.firewallpolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested policy, in the format `projects/{project}/firewallpolicies/{firewallpolicy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/firewallpolicies/{firewallpoliciesId}`. |

### `recaptchaenterprise.projects.firewallpolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project to list the policies for, in the format `projects/{project}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of policies to return. Default is 10. Max limit is 1000. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous. ListFirewallPoliciesRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecaptchaenterpriseV1ListFirewallPoliciesResponse`); pass its value as `pageToken`. |

### `recaptchaenterprise.projects.firewallpolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name for the FirewallPolicy in the format `projects/{project}/firewallpolicies/{firewallpolicy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/firewallpolicies/{firewallpoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The mask to control which fields of the policy get updated. If the mask is not present, all fields are updated. |

### `recaptchaenterprise.projects.firewallpolicies.reorder` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project to list the policies for, in the format `projects/{project}`. |

### `recaptchaenterprise.projects.keys.addIpOverride` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the key to which the IP override is added, in the format `projects/{project}/keys/{key}`. |

### `recaptchaenterprise.projects.keys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in which the key is created, in the format `projects/{project}`. |

### `recaptchaenterprise.projects.keys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the key to be deleted, in the format `projects/{project}/keys/{key}`. Format for this method (from its `flatPath`): `projects/{projectsId}/keys/{keysId}`. |

### `recaptchaenterprise.projects.keys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested key, in the format `projects/{project}/keys/{key}`. Format for this method (from its `flatPath`): `projects/{projectsId}/keys/{keysId}`. |

### `recaptchaenterprise.projects.keys.getMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested metrics, in the format `projects/{project}/keys/{key}/metrics`. Format for this method (from its `flatPath`): `projects/{projectsId}/keys/{keysId}/metrics`. |

### `recaptchaenterprise.projects.keys.getPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the policy to get, in the format `projects/{project}/keys/{key}/policy`. Format for this method (from its `flatPath`): `projects/{projectsId}/keys/{keysId}/policy`. |

### `recaptchaenterprise.projects.keys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project that contains the keys that is listed, in the format `projects/{project}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of keys to return. Default is 10. Max limit is 1000. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous. ListKeysRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecaptchaenterpriseV1ListKeysResponse`); pass its value as `pageToken`. |

### `recaptchaenterprise.projects.keys.listIpOverrides` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent key for which the IP overrides are listed, in the format `projects/{project}/keys/{key}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of overrides to return. Default is 10. Max limit is 100. If the number of overrides is less than the page_size, all overrides are returned. If the page size is more than 100, it is coerced to 100. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListIpOverridesRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecaptchaenterpriseV1ListIpOverridesResponse`); pass its value as `pageToken`. |

### `recaptchaenterprise.projects.keys.migrate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the key to be migrated, in the format `projects/{project}/keys/{key}`. |

### `recaptchaenterprise.projects.keys.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name for the Key in the format `projects/{project}/keys/{key}`. Format for this method (from its `flatPath`): `projects/{projectsId}/keys/{keysId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The mask to control which fields of the key get updated. If the mask is not present, all fields are updated. |

### `recaptchaenterprise.projects.keys.removeIpOverride` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the key from which the IP override is removed, in the format `projects/{project}/keys/{key}`. |

### `recaptchaenterprise.projects.keys.retrieveLegacySecretKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `key` | path | string | yes | Required. The public key name linked to the requested secret key in the format `projects/{project}/keys/{key}`. |

### `recaptchaenterprise.projects.keys.updatePolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name for this policy./policy" for a policy under a key. Format for this method (from its `flatPath`): `projects/{projectsId}/keys/{keysId}/policy`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The mask to control which fields of the policy get updated. If the mask is not present, all fields are updated. |

### `recaptchaenterprise.projects.relatedaccountgroupmemberships.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. The name of the project to search related account group memberships from. Specify the project name in the following format: `projects/{project}`. |

### `recaptchaenterprise.projects.relatedaccountgroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project to list related account groups from, in the format `projects/{project}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of groups to return. The service might return fewer than this value. If unspecified, at most 50 groups are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListRelatedAccountGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListRelatedAccountGroups` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupsResponse`); pass its value as `pageToken`. |

### `recaptchaenterprise.projects.relatedaccountgroups.memberships.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name for the related account group in the format `projects/{project}/relatedaccountgroups/{relatedaccountgroup}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of accounts to return. The service might return fewer than this value. If unspecified, at most 50 accounts are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListRelatedAccountGroupMemberships` call. When paginating, all other parameters provided to `ListRelatedAccountGroupMemberships` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupMembershipsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1 of `recaptchaenterprise` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/recaptchaenterprise.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/recaptchaenterprise.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/recaptchaenterprise/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://recaptchaenterprise.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
