---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy
---

# VerifyAPIKey policy

The VerifyAPIKey extensible policy enforces verification of API keys (consumer keys) at runtime, so only apps with approved keys can access your APIs. It ensures keys are valid, not revoked and approved for the resources of the associated API products. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Key in query param

The policy reads the key from the flow variable named in `ref`.

```xml
<VerifyAPIKey name="APIKeyVerifier">
    <APIKey ref="request.queryparam.apikey" />
</VerifyAPIKey>
```

### Key in header

```xml
<VerifyAPIKey name="APIKeyVerifier">
    <APIKey ref="request.header.x-apikey" />
</VerifyAPIKey>
```

### Key in form parameter

```xml
<VerifyAPIKey name="APIKeyVerifier">
    <APIKey ref="request.formparam.x-apikey"/>
</VerifyAPIKey>
```

### Key in variable

The policy can reference any variable that contains the key.

```xml
<VerifyAPIKey name="APIKeyVerifier">
    <APIKey ref="requestAPIKey.key"/>
</VerifyAPIKey>
```

Populate the variable, for example with ExtractVariables from a query parameter named `myKey`:

```xml
<ExtractVariables async="false" continueOnError="false" enabled="true" name="SetAPIKeyVar">
    <Source>request</Source>
    <QueryParam name="myKey">
        <Pattern ignoreCase="true">{key}</Pattern>
    </QueryParam>
    <VariablePrefix>requestAPIKey</VariablePrefix>
    <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</ExtractVariables>
```

### Access policy flow variables

After a valid key, flow variables prefixed `verifyapikey.{policy_name}` are populated. Here the policy is named `verify-api-key`.

```xml
<AssignMessage async="false" continueOnError="false" enabled="true" name="accessverifyvars">
    <AssignVariable>
        <Name>devFirstName</Name>
        <Ref>verifyapikey.verify-api-key.developer.firstName</Ref>
        <Value>ErrorOnCopy</Value>
    </AssignVariable>
    <AssignVariable>
        <Name>devLastName</Name>
        <Ref>verifyapikey.verify-api-key.developer.lastName</Ref>
        <Value>ErrorOnCopy</Value>
    </AssignVariable>
    <AssignVariable>
        <Name>devEmail</Name>
        <Ref>verifyapikey.verify-api-key.developer.email</Ref>
        <Value>ErrorOnCopy</Value>
    </AssignVariable>
    <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
    <AssignTo createNew="false" transport="http" type="request"/>
</AssignMessage>
```

### Element reference

Adapted (not in the official docs): the closing tag `</CacheExpiryInSeconds/>` is corrected to `</CacheExpiryInSeconds>` so the XML is well-formed.

```xml
<VerifyAPIKey async="false" continueOnError="false" enabled="true" name="Verify-API-Key-1">
    <DisplayName>Custom label used in UI</DisplayName>
    <APIKey ref="variable_containing_api_key"/>
    <CacheExpiryInSeconds ref="request.queryparam.cache_expiry">Default value</CacheExpiryInSeconds>
</VerifyAPIKey>
```

### Error responses and fault rule

```json
{
   "fault":{
      "faultstring":"Invalid ApiKey",
      "detail":{
         "errorcode":"oauth.v2.InvalidApiKey"
      }
   }
}
```

```json
{
   "fault":{
      "detail":{
         "errorcode":"keymanagement.service.DeveloperStatusNotActive"
      },
      "faultstring":"Developer Status is not Active"
   }
}
```

```xml
<FaultRule name="FailedToResolveAPIKey">
    <Step>
        <Name>AM-FailedToResolveAPIKey</Name>
    </Step>
    <Condition>(fault.name Matches "FailedToResolveAPIKey") </Condition>
</FaultRule>
```

## Options / Props

### `<VerifyAPIKey>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. Use `<DisplayName>` for a natural-language UI label. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off even if attached to a flow. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Default | Presence | Type | Valid values and behavior |
|---|---|---|---|---|
| `<DisplayName>` | N/A; the `name` attribute is used if omitted | Optional | String | UI label. |
| `<APIKey>` | NA | Required | String | Flow variable that contains the API key (for example `request.header.x-apikey`). Attribute `ref` (Required, N/A): variable that contains the key; only one location is allowed per policy. |
| `<CacheExpiryInSeconds>` | 180 seconds if omitted | Optional | Integer | An integer from 1 to 180, inclusive, in seconds. Attribute `ref` (Optional, N/A): flow variable with the expiration; it takes precedence over the default value. Performance drops as the interval decreases. |

### General flow variables (prefix `verifyapikey.{policy_name}`)

| Variable | Description |
|---|---|
| `client_id` | The consumer key (aka API key or app key) supplied by the requesting app. |
| `client_secret` | The consumer secret associated with the consumer key. |
| `redirection_uris` | Any redirect URIs in the request. |
| `developer.app.id` | ID of the developer or AppGroup app making the request. Do not use it as a Quota policy identifier, KVM key or identifier sent to targets; it is generated internally and not guaranteed to stay the same over time. |
| `developer.app.name` | App name of the developer or AppGroup app. |
| `developer.id` | ID of the developer or AppGroup registered as owner of the app. Same restrictions as `developer.app.id`. |
| `developer.{custom_attrib_name}` | Custom attributes derived from the app key profile. |
| `DisplayName` | The value of the policy's `<DisplayName>` attribute. |
| `failed` | Set to "true" when API key validation fails. |
| `{custom_app_attrib}` | Custom attribute from the app profile; an app key custom attribute with the same name takes precedence. |
| `apiproduct.name*` | Name of the API product used to validate the request. |
| `apiproduct.{custom_attrib_name}*` | Custom attribute from the API product profile. |
| `apiproduct.developer.quota.limit*` | Quota limit set on the API product, if any. |
| `apiproduct.developer.quota.interval*` | Quota interval set on the API product, if any. |
| `apiproduct.developer.quota.timeunit*` | Quota time unit set on the API product, if any. |

`*` API product variables are populated automatically if the API products are configured with valid environment, proxies and resources (derived from `proxy.pathsuffix`).

### App flow variables (prefix `verifyapikey.{policy_name}.app`)

| Variable | Description |
|---|---|
| `name`, `id`, `DisplayName` | Name, ID and display name of the app. |
| `accessType` | Unused by Apigee. |
| `callbackUrl` | Callback URL of the app; typically used only for OAuth. |
| `status` | App status, such as 'approved' or 'revoked'. |
| `apiproducts` | Array of API products associated with the app. |
| `appFamily` | App family containing the app, or "default". |
| `appParentStatus` | Status of the app's parent, such as 'active' or 'inactive'. |
| `appType` | App type as "Developer". |
| `appParentId` | ID of the parent app. |
| `created_at`, `created_by` | When the app was created and the email address of the developer who created it. |
| `last_modified_at`, `last_modified_by` | When the app was last updated and the email address of the developer who updated it. |
| `{app_custom_attributes}` | Any custom app attribute. |

### AppGroup flow variables (prefix `verifyapikey.{policy_name}.appgroup`)

Populated only if `verifyapikey.{policy_name}.app.appType` is "AppGroup".

| Variable | Description |
|---|---|
| `name`, `displayName` | The AppGroup name and display name. |
| `id` | AppGroup ID; generated internally and not guaranteed to stay the same over time. Do not use it as a Quota identifier, KVM key or identifier sent to targets. |
| `appOwnerStatus` | Status of the app owner: 'active', 'inactive', or 'login_lock'. |
| `created_at`, `created_by` | When the AppGroup was created and the email address of its creator. |
| `last_modified_at`, `last_modified_by` | When the AppGroup was last modified and the email address of the modifier. |
| `{appgroup_custom_attributes}` | Any custom AppGroup attribute. |

### Developer flow variables (prefix `verifyapikey.{policy_name}.developer`)

| Variable | Description |
|---|---|
| `id` | Returns `{org_name}@@@{developer_id}`. |
| `userName`, `firstName`, `lastName`, `email` | The developer's user name, first name, last name and email address. |
| `status` | The developer's status: active, inactive, or login_lock. |
| `apps` | Array of apps associated with the developer; accessing it results in high latency when the number of apps is greater than 10. |
| `created_at`, `created_by` | When the developer was created and the email address of the creator. |
| `last_modified_at`, `last_modified_by` | When the developer was last modified and the email address of the modifier. |
| `{developer_custom_attributes}` | Any custom developer attribute. |

### Analytics and monetization flow variables

Analytics dimensions populated by the VerifyAPIKey and OAuth policies: `apiproduct.name`, `developer.app.name`, `client_id`, `developer.id`. If an active published rate plan is found, these variables are populated:

| Variable | Description |
|---|---|
| `mint.mintng_is_apiproduct_monetized` | `true` if an active published rate plan is found. |
| `mint.mintng_rate_plan_id` | Rate plan ID. |
| `mint.rateplan_end_time_ms` | Expiration time for the rate plan, for example `1619433556408`. |
| `mint.rateplan_start_time_ms` | Activation time of the rate plan, for example `1618433956209`. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `keymanagement.service.consumer_key_missing_api_product_association` | `400` | The application credential is missing an API product association (all app types, such as developer apps and AppGroup apps). |
| `keymanagement.service.DeveloperStatusNotActive` | `401` | The developer who created the developer app has an inactive status; apps created by that developer are deactivated. An admin can change the status with the Apigee API (Set Developer Status) or the UI. |
| `keymanagement.service.invalid_client-app_not_approved` | `401` | The developer app associated with the key is revoked and cannot access any API products. An org admin can change the app status with the Apigee API. |
| `oauth.v2.FailedToResolveAPIKey` | `401` | The variable in `<APIKey>` does not exist (cannot be resolved). |
| `oauth.v2.InvalidApiKey` | `401` | The key received is invalid; it must exactly match the key in Apigee's database. A regenerated key invalidates the old one. |
| `oauth.v2.InvalidApiKeyForGivenResource` | `401` | The key is valid but does not match an approved key in the developer app associated with your API proxy through a product. |

### Deployment errors

| Error name | Cause |
|---|---|
| `SpecifyValueOrRefApiKey` | The `<APIKey>` element does not have a value or key specified. |

### Fault variables

| Variable | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the last part of the fault code in the runtime errors table. | `fault.name Matches "FailedToResolveAPIKey"` |
| `oauthV2.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `oauthV2.VK-VerifyAPIKey.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid. This is an Extensible policy; use may have cost or utilization implications depending on your Apigee license (see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy#policy-types).
- Deprecated: the `async` attribute ("This attribute is deprecated.").
- Permissive: passing the API key in a query parameter is allowed but the source calls it generally poor practice because query parameters can appear in browser history and network logs; place the key in a header or form parameter instead.
- Corrected from the official docs: the element reference showed `<CacheExpiryInSeconds ref="request.queryparam.cache_expiry">Default value</CacheExpiryInSeconds/>`.
- Source: the source says Apigee does not currently report the `ApiKeyNotApproved` error accurately; a key whose status is `revoked` or `pending` produces `FailedToResolveAPIKey` instead (see https://discuss.google.dev/t/verify-api-key-not-reporting-api-key-not-approved/1705).
- API keys are also called app keys and consumer keys; in OAuth they are called "client id".
- For error handling trap the `errorcode` part of the error response, not the `faultstring`.
- Omitted: the two `curl` examples (plain `http://` calls passing a key) and the "Learn Apigee" sample links. Source for samples: https://github.com/apigee/api-platform-samples/tree/master/learn-edge/apikey-security-1
- Policy schemas: https://github.com/apigee/api-platform-samples/tree/master/schemas/policy
- Related tutorial: https://docs.cloud.google.com/apigee/docs/api-platform/tutorials/secure-calls-your-api-through-api-key-validation

## Related

- [oauthv2-policy.md](./oauthv2-policy.md)
- [basic-authentication-policy.md](./basic-authentication-policy.md)
