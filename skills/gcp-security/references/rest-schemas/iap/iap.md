---
source:
  - https://iap.googleapis.com/$discovery/rest?version=v1
  - https://iap.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Identity-Aware Proxy API message schemas (iap)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/iap/`.

### `AccessDeniedPageSettings`

- Custom content configuration for access denied page. IAP allows customers to define a custom URI to use as the error page when access is denied to users. If IAP prevents access to this page, the default IAP error page will be displayed instead.
- Version: v1

### `AccessSettings`

- Access related settings for IAP protected apps.
- Version: v1

### `AllowedDomainsSettings`

- Configuration for IAP allowed domains. Lets you to restrict access to an app and allow access to only the domains that you list.
- Version: v1

### `ApplicationSettings`

- Wrapper over application specific settings for IAP.
- Version: v1

### `AttributePropagationSettings`

- Configuration for propagating attributes to applications protected by IAP.
- Version: v1

### `Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1 (same fields in v1beta1)

### `Brand`

- OAuth brand data. NOTE: Only contains a portion of the data that describes a brand.
- Version: v1

### `CorsSettings`

- Allows customers to configure HTTP request paths that'll allow HTTP `OPTIONS` call to bypass authentication and authorization.
- Version: v1

### `CsmSettings`

- Configuration for RCToken generated for service mesh workloads protected by IAP. RCToken are IAP generated JWTs that can be verified at the application. The RCToken is primarily used for service mesh deployments, and can be scoped to a single mesh by configuring the audience field accordingly.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1beta1)

### `GcipSettings`

- Allows customers to configure tenant IDs for a Cloud Identity Platform (GCIP) instance for each application.
- Version: v1

### `GetIamPolicyRequest`

- Request message for `GetIamPolicy` method.
- Version: v1 (same fields in v1beta1)

### `GetPolicyOptions`

- Encapsulates settings provided to GetIamPolicy.
- Version: v1 (same fields in v1beta1)

### `IapSettings`

- The IAP configurable settings.
- Version: v1

### `IdentityAwareProxyClient`

- Contains the data that describes an Identity Aware Proxy owned client.
- Version: v1

### `ListBrandsResponse`

- Response message for ListBrands.
- Version: v1

### `ListIdentityAwareProxyClientsResponse`

- Response message for ListIdentityAwareProxyClients.
- Version: v1

### `ListTunnelDestGroupsResponse`

- The response from ListTunnelDestGroups.
- Version: v1

### `NextStateOfTags`

- Used for calculating the next state of tags on the resource being passed for the CheckCustomConstraints RPC call. The detail evaluation of each field is described in (internal link) and (internal link).
- Version: v1

### `OAuth2`

- The OAuth 2.0 Settings
- Version: v1

### `OAuthSettings`

- Configuration for OAuth login&consent flow behavior as well as for OAuth Credentials.
- Version: v1

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1beta1)

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `PolicyDelegationSettings`

- PolicyDelegationConfig allows google-internal teams to use IAP for apps hosted in a tenant project. Using these settings, the app can delegate permission check to happen against the linked customer project. This is only ever supposed to be used by google internal teams, hence the restriction on the proto.
- Version: v1

### `PolicyName`

- An internal name for an IAM policy, based on the resource to which the policy applies. Not to be confused with a resource's external full resource name. For more information on this distinction, see (internal link).
- Version: v1

### `ReauthSettings`

- Configuration for IAP reauthentication policies.
- Version: v1

### `ResetIdentityAwareProxyClientSecretRequest`

- The request sent to ResetIdentityAwareProxyClientSecret.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Resource`

- Version: v1

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1 (same fields in v1beta1)

### `TagsFullState`

- Version: v1

### `TagsFullStateForChildResource`

- Version: v1

### `TagsPartialState`

- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta1)

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta1)

### `TunnelDestGroup`

- A TunnelDestGroup.
- Version: v1

### `ValidateIapAttributeExpressionResponse`

- IAP Expression Linter endpoint returns empty response body.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `WorkforceIdentitySettings`

- WorkforceIdentitySettings allows customers to configure workforce pools and OAuth 2.0 settings to gate their applications using a third-party IdP with access control.
- Version: v1

### Shape of `AccessDeniedPageSettings`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "accessDeniedPageUri": "string",
  "generateTroubleshootingUri": "boolean",
  "remediationTokenGenerationEnabled": "boolean"
}
```

### Example `AccessDeniedPageSettings` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "accessDeniedPageUri": "",
  "generateTroubleshootingUri": false,
  "remediationTokenGenerationEnabled": false
}
```

## Options / Props

### `AccessDeniedPageSettings` fields

| Field | Type | Description |
|---|---|---|
| `accessDeniedPageUri` | string | The URI to be redirected to when access is denied. |
| `generateTroubleshootingUri` | boolean | Whether to generate a troubleshooting URL on access denied events to this application. |
| `remediationTokenGenerationEnabled` | boolean | Whether to generate remediation token on access denied events to this application. |

### `AccessSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowedDomainsSettings` | AllowedDomainsSettings | Optional. Settings to configure and enable allowed domains. |
| `corsSettings` | CorsSettings | Optional. Configuration to allow cross-origin requests via IAP. |
| `gcipSettings` | GcipSettings | Optional. GCIP claims and endpoint configurations for 3p identity providers. |
| `identitySources` | `array<string enum>` | Optional. Identity sources that IAP can use to authenticate the end user. Only one identity source can be configured. Values: `IDENTITY_SOURCE_UNSPECIFIED`, `WORKFORCE_IDENTITY_FEDERATION`. |
| `oauthSettings` | OAuthSettings | Optional. Settings to configure IAP's OAuth behavior. |
| `policyDelegationSettings` | PolicyDelegationSettings | Optional. Settings to allow google-internal teams to use IAP for apps hosted in a tenant project. |
| `reauthSettings` | ReauthSettings | Optional. Settings to configure reauthentication policies in IAP. |
| `workforceIdentitySettings` | WorkforceIdentitySettings | Optional. Settings to configure the workforce identity federation, including workforce pools and OAuth 2.0 settings. |

### `AllowedDomainsSettings` fields

| Field | Type | Description |
|---|---|---|
| `domains` | `array<string>` | Optional. List of trusted domains. |
| `enable` | boolean | Optional. Configuration for customers to opt in for the feature. |

### `ApplicationSettings` fields

| Field | Type | Description |
|---|---|---|
| `accessDeniedPageSettings` | AccessDeniedPageSettings | Optional. Customization for Access Denied page. |
| `attributePropagationSettings` | AttributePropagationSettings | Optional. Settings to configure attribute propagation. |
| `cookieDomain` | string | The Domain value to set for cookies generated by IAP. This value is not validated by the API, but will be ignored at runtime if invalid. |
| `csmSettings` | CsmSettings | Optional. Settings to configure IAP's behavior for a service mesh. |

### `AttributePropagationSettings` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Optional. Whether the provided attribute propagation settings should be evaluated on user requests. If set to true, attributes returned from the expression will be propagated in the set output credentials. |
| `expression` | string | Optional. Raw string CEL expression. Must return a list of attributes. A maximum of 45 attributes can be selected. Expressions can select different attribute types from `attributes`: `attributes.saml_attributes`, `attributes.iap_attributes`. The following functions are supported: - filter `.filter(, )`: Returns a subset of `` where `` is true for every item. - in ` in `: Returns true if `` contains ``. - selectByName `.selectByName()`: Returns the attribute in \`\` with the given \`\` name, otherwise returns empty. - emitAs `.emitAs()`: Sets the \`\` name field to the given \`\` for propagation in selected output credentials. - strict `.strict()`: Ignores the `x-goog-iap-attr-` prefix for the provided \`\` when propagating with the `HEADER` output credential, such as request headers. - append `.append()` OR `.append()`: Appends the provided `` or `` to the end of \`\`. Example expression: `attributes.saml_attributes.filter(x, x.name in ['test']).append(attributes.iap_attributes.selectByName('exact').emitAs('custom').strict())` |
| `outputCredentials` | `array<string enum>` | Optional. Which output credentials attributes selected by the CEL expression should be propagated in. All attributes will be fully duplicated in each selected output credential. Values: `OUTPUT_CREDENTIALS_UNSPECIFIED`, `HEADER`, `JWT`, `RCTOKEN`. |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `Brand` fields

| Field | Type | Description |
|---|---|---|
| `applicationTitle` | string | Application name displayed on OAuth consent screen. |
| `name` | string | Output only. Identifier of the brand. NOTE: GCP project number achieves the same brand identification purpose as only one brand per project can be created. |
| `orgInternalOnly` | boolean | Output only. Whether the brand is only intended for usage inside the G Suite organization only. |
| `supportEmail` | string | Support email displayed on the OAuth consent screen. |

### `CorsSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowHttpOptions` | boolean | Configuration to allow HTTP `OPTIONS` calls to skip authentication and authorization. If undefined, IAP will not apply any special logic to `OPTIONS` requests. |

### `CsmSettings` fields

| Field | Type | Description |
|---|---|---|
| `rctokenAud` | string | Audience claim set in the generated RCToken. This value is not validated by IAP. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `GcipSettings` fields

| Field | Type | Description |
|---|---|---|
| `loginPageUri` | string | Login page URI associated with the GCIP tenants. Typically, all resources within the same project share the same login page, though it could be overridden at the sub resource level. |
| `tenantIds` | `array<string>` | Optional. GCIP tenant IDs that are linked to the IAP resource. `tenant_ids` could be a string beginning with a number character to indicate authenticating with GCIP tenant flow, or in the format of `_` to indicate authenticating with GCIP agent flow. If agent flow is used, `tenant_ids` should only contain one single element, while for tenant flow, `tenant_ids` can contain multiple elements. |

### `GetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `options` | GetPolicyOptions | OPTIONAL: A `GetPolicyOptions` object for specifying options to `GetIamPolicy`. |

### `GetPolicyOptions` fields

| Field | Type | Description |
|---|---|---|
| `requestedPolicyVersion` | integer (int32) | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `IapSettings` fields

| Field | Type | Description |
|---|---|---|
| `accessSettings` | AccessSettings | Optional. Top level wrapper for all access related setting in IAP |
| `applicationSettings` | ApplicationSettings | Optional. Top level wrapper for all application related settings in IAP |
| `name` | string | Required. The resource name of the IAP protected resource. |

### `IdentityAwareProxyClient` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Human-friendly name given to the OAuth client. |
| `name` | string | Output only. Unique identifier of the OAuth client. |
| `secret` | string | Output only. Client secret of the OAuth client. |

### `ListBrandsResponse` fields

| Field | Type | Description |
|---|---|---|
| `brands` | `array<Brand>` | Brands existing in the project. |

### `ListIdentityAwareProxyClientsResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityAwareProxyClients` | `array<IdentityAwareProxyClient>` | Clients existing in the brand. |
| `nextPageToken` | string | A token, which can be send as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListTunnelDestGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that you can send as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `tunnelDestGroups` | `array<TunnelDestGroup>` | TunnelDestGroup existing in the project. |

### `NextStateOfTags` fields

| Field | Type | Description |
|---|---|---|
| `tagsFullState` | TagsFullState | — |
| `tagsFullStateForChildResource` | TagsFullStateForChildResource | — |
| `tagsPartialState` | TagsPartialState | — |

### `OAuth2` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The OAuth 2.0 client ID registered in the workforce identity federation OAuth 2.0 Server. |
| `clientSecret` | string | Input only. The OAuth 2.0 client secret created while registering the client ID. |
| `clientSecretSha256` | string | Output only. SHA256 hash value for the client secret. This field is returned by IAP when the settings are retrieved. |

### `OAuthSettings` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Optional. OAuth 2.0 client ID used in the OAuth flow. This allows for client sharing. The risks of client sharing are outlined here: https://cloud.google.com/iap/docs/sharing-oauth-clients#risks. |
| `clientSecret` | string | Optional. Input only. OAuth secret paired with client ID. |
| `clientSecretSha256` | string | Output only. OAuth secret SHA256 paired with client ID. |
| `loginHint` | string | Domain hint to send as hd=? parameter in OAuth request flow. Enables redirect to primary IDP by skipping Google's login screen. https://developers.google.com/identity/protocols/OpenIDConnect#hd-param Note: IAP does not verify that the id token's hd claim matches this value since access behavior is managed by IAM policies. |
| `programmaticClients` | `array<string>` | Optional. List of client ids allowed to use IAP programmatically. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `PolicyDelegationSettings` fields

| Field | Type | Description |
|---|---|---|
| `iamPermission` | string | Permission to check in IAM. |
| `iamServiceName` | string | The DNS name of the service (e.g. "resourcemanager.googleapis.com"). This should be the domain name part of the full resource names (see https://aip.dev/122#full-resource-names), which is usually the same as IamServiceSpec.service of the service where the resource type is defined. |
| `policyName` | PolicyName | Policy name to be checked |
| `resource` | Resource | IAM resource to check permission on |

### `PolicyName` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Identifies an instance of the type. ID format varies by type. The ID format is defined in the IAM .service file that defines the type, either in path_mapping or in a comment. |
| `region` | string | For Cloud IAM: The location of the Policy. Must be empty or "global" for Policies owned by global IAM. (A sentence on regional IAM policies that points to Google-internal references is left out; see Notes.) For Local IAM: This field should be set to "local". |
| `type` | string | Resource type. Types are defined in IAM's .service files. Valid values for type might be 'storage_buckets', 'compute_instances', 'resourcemanager_customers', 'billing_accounts', etc. |

### `ReauthSettings` fields

| Field | Type | Description |
|---|---|---|
| `maxAge` | string (google-duration) | Optional. Reauth session lifetime, how long before a user has to reauthenticate again. |
| `method` | string enum | Optional. Reauth method requested. Values: `METHOD_UNSPECIFIED`, `LOGIN`, `PASSWORD` (deprecated, see Notes), `SECURE_KEY`, `ENROLLED_SECOND_FACTORS`. |
| `policyType` | string enum | Optional. How IAP determines the effective policy in cases of hierarchical policies. Policies are merged from higher in the hierarchy to lower in the hierarchy. Values: `POLICY_TYPE_UNSPECIFIED`, `MINIMUM`, `DEFAULT`. |

### `Resource` fields

| Field | Type | Description |
|---|---|---|
| `expectedNextState` | `map<string, any>` | The proto or JSON formatted expected next state of the resource, wrapped in a google.protobuf.Any proto, against which the policy rules are evaluated. Services not integrated with custom org policy can omit this field. Services integrated with custom org policy must populate this field for all requests where the API call changes the state of the resource. Custom org policy backend uses these attributes to enforce custom org policies. For create operations, GCP service is expected to pass resource from customer request as is. For update/patch operations, GCP service is expected to compute the next state with the patch provided by the user. See (internal link) for additional details. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `labels` | `map<string, string>` | The service defined labels of the resource on which the conditions will be evaluated. The semantics - including the key names - are vague to IAM. If the effective condition has a reference to a `resource.labels[foo]` construct, IAM consults with this map to retrieve the values associated with `foo` key for Conditions evaluation. If the provided key is not found in the labels map, the condition would evaluate to false. This field is in limited use. If your intended use case is not expected to express resource.labels attribute in IAM Conditions, leave this field empty. Before planning on using this attribute please: \* Read (internal link) and ensure your service can meet the data availability and management requirements. \* Talk to iam-conditions-eng@ about your use case. |
| `locations` | `array<string>` | The locations of the resource. This field is used to determine whether the request is compliant with Trust Boundaries. Usage: - Must not be empty for services in-scope for Trust Boundaries. Once Trust Boundaries is GA, empty values will cause the request to be rejected if customers enforce Trust Boundaries on the parent CRM nodes. - For global resources: use a single value of "global". - For regional/multi-regional resources: use name of the GCP region(s) where the resource exists (e.g., \["us-east1", "us-west1"\]). For multi-regional resources specify the name of each GCP region in the resource's multi-region. NOTE: Only GCP cloud region names are supported - (internal link). - Constraints: - Individual location strings must be less than 1000 bytes. - The cumulative size of all locations must be less than 16KB. |
| `name` | string | The \*\*relative\*\* name of the resource, which is the URI path of the resource without the leading "/". See https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-name for examples used by other GCP Services. This field is \*\*required\*\* for services integrated with resource-attribute-based IAM conditions and/or CustomOrgPolicy. This field requires special handling for parents-only permissions such as `create` and `list`. See the document linked below for further details. See (internal link) for specific details on populating this field. |
| `nextStateOfTags` | NextStateOfTags | Used for calculating the next state of tags on the resource being passed for Custom Org Policy enforcement. NOTE: Only one of the tags representations (i.e. numeric or namespaced) should be populated. The input tags will be converted to the same representation before the calculation. This behavior intentionally may differ from other tags related fields in CheckPolicy request, which may require both formats to be passed in. IMPORTANT: If tags are unchanged, this field should not be set. |
| `service` | string | The name of the service this resource belongs to. It is configured using the official_service_name of the Service as defined in service configurations under //configs/cloud/resourcetypes. For example, the official_service_name of cloud resource manager service is set as 'cloudresourcemanager.googleapis.com' according to //configs/cloud/resourcetypes/google/cloud/resourcemanager/prod.yaml This field is \*\*required\*\* for services integrated with resource-attribute-based IAM conditions and/or CustomOrgPolicy. This field requires special handling for parents-only permissions such as `create` and `list`. See the document linked below for further details. See (internal link) for specific details on populating this field. |
| `type` | string | The public resource type name of the resource. It is configured using the official_name of the ResourceType as defined in service configurations under //configs/cloud/resourcetypes. For example, the official_name for GCP projects is set as 'cloudresourcemanager.googleapis.com/Project' according to //configs/cloud/resourcetypes/google/cloud/resourcemanager/prod.yaml This field is \*\*required\*\* for services integrated with resource-attribute-based IAM conditions and/or CustomOrgPolicy. This field requires special handling for parents-only permissions such as `create` and `list`. See the document linked below for further details. See (internal link) for specific details on populating this field. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |

### `TagsFullState` fields

| Field | Type | Description |
|---|---|---|
| `tags` | `map<string, string>` | If TagsFullState is initialized, the values in this field fully represent all the tags in the next state (the current tag values are not used). If tags.size() == 0, the next state of tags would be no tags for evaluation purposes. Only one type of tags reference (numeric or namespace) is required to be passed. |

### `TagsFullStateForChildResource` fields

| Field | Type | Description |
|---|---|---|
| `tags` | `map<string, string>` | If TagsFullStateForChildResource is initialized, the values in this field represent all the tags in the next state for the child resource. Only one type of tags reference (numeric or namespace) is required to be passed. IMPORTANT: This field should only be used when the target resource IAM policy name is UNKNOWN and the resource's parent IAM policy name is being passed in the request. |

### `TagsPartialState` fields

| Field | Type | Description |
|---|---|---|
| `tagKeysToRemove` | `array<string>` | Keys of the tags that should be removed for evaluation purposes. IMPORTANT: Currently only numeric references are supported. Once support for namespace references is added, both the tag references (numeric and namespace) will be removed. |
| `tagsToUpsert` | `map<string, string>` | Tags that’ll be updated or added to the current state of tags for evaluation purposes. If a key exists in both "tags_to_upsert" and "tag_keys_to_remove", the one in "tag_keys_to_remove" is ignored. Only one type of tags reference (numeric or namespace) is required to be passed. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `TunnelDestGroup` fields

| Field | Type | Description |
|---|---|---|
| `cidrs` | `array<string>` | Optional. Unordered list. List of CIDRs that this group applies to. |
| `fqdns` | `array<string>` | Optional. Unordered list. List of FQDNs that this group applies to. |
| `name` | string | Identifier. Identifier for the TunnelDestGroup. Must be unique within the project and contain only lower case letters (a-z) and dashes (-). |

### `WorkforceIdentitySettings` fields

| Field | Type | Description |
|---|---|---|
| `oauth2` | OAuth2 | OAuth 2.0 settings for IAP to perform OIDC flow with workforce identity federation services. |
| `workforcePools` | `array<string>` | The workforce pool resources. Only one workforce pool is accepted. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `iap` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/iap.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260428) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/iap.v1.json, v1beta1 (revision 20240701) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/iap.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Shortened from the Discovery document: the `PolicyName.region` description has one more sentence on regional IAM policies, which points to two Google-internal references (a region list and an FAQ page); they are not reachable outside Google, so the sentence is left out. No public page retrieved for this skill lists the regions of regional IAM policies.
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `AttributePropagationSettings.expression`, `Resource.name`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://iap.googleapis.com/$discovery/rest?version=v1, https://iap.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
