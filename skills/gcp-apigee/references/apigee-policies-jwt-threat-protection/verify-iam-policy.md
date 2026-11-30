---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-iam-policy
---

# Verify IAM policy

The VerifyIAM policy enforces authorization checks on API access based on Google Cloud IAM, as an alternative to the OAuthv2 and VerifyAPIKey policies. It is a Standard policy (deployable to any environment type). This page applies to Apigee, but not to Apigee hybrid ("This policy is not available with Apigee hybrid at this time."); Apigee Edge is documented separately. Use of VerifyIAM is subject to the characteristics and limitations of IAM-based access control described in the IAM-based API authentication overview.

## Signature / Usage

### Element reference

```xml
<VerifyIAM async="false" continueOnError="false" enabled="true" name="MyVerifyIAMPolicy">
    <DisplayName>Custom label used in UI</DisplayName>
    <CredentialSource>flow_variable_name_containing_credential_value</CredentialSource>
</VerifyIAM>
```

### Read the credential from a query parameter

```xml
<VerifyIAM async="false" continueOnError="false" enabled="true" name="Verify-IAM-Permissions-1">
    <DisplayName>VerifyIAM policy for flow 1</DisplayName>
    <CredentialSource>request.queryparam.token</CredentialSource>
</VerifyIAM>
```

## Options / Props

### Attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy: letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off while it stays attached. | true | Optional |
| `async` | Deprecated. | false | Deprecated |

### Child elements

| Element | Presence | Type | Default | Description |
|---|---|---|---|---|
| `<DisplayName>` | Optional | String | The policy `name` | Label in the management UI proxy editor. |
| `<CredentialSource>` | Optional | Flow variable | N/A | Flow variable containing the credential value. Typically the client sends it in a query parameter, HTTP header or form parameter; name the corresponding variable such as `request.queryparam.token`. When read from the reference, a direct value is expected (no `Bearer` prefix). If omitted, the value is assumed to be in the authorization header in the standard format "Bearer xyz". |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.verifyiam.CredentialSourceRefUnresolved` | `400` | Flow variable provided inside credential source could not be resolved. |
| `steps.verifyiam.CredentialValueNotProvided` | `400` | Credential not found. If the credential source reference is not provided, we look at the default place like authorization header. |
| `steps.verifyiam.Forbidden` | `403` | Request could not be forwarded due to lack of sufficient permissions or missing access scopes or any other related issues. |
| `steps.verifyiam.MiscellaneousAuthorizationConfigurationError` | `500` | An issue with the authentication request to IAM. The API producer needs to fix this error based on details in the error response. |
| `steps.verifyiam.Unauthorized` | `401` | Problem with the credential, such as the value being invalid or expired. |
| `steps.verifyiam.UnexpectedAuthorizationInfrastructureError` | `500` | Internal error. |

### Deployment errors

This policy does not return any policy-specific deployment errors.

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault listed in the runtime errors table; it is the last part of the fault code. | `fault.name="Unauthorized"` |
| `verifyiam.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `verifyiam.Verify-IAMToken.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-iam-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/iam/iam-overview (retrieved 2026-11-30; linked from the page for the IAM-based access control solution and its limitations)
- Fault variables can be used to build fault rule conditions.
- Distance: IAM itself (roles, permissions, service accounts) is in `gcp-foundation`; OAuthv2 and VerifyAPIKey are separate Apigee policy pages.

## Related

- [OAuthv2 policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy)
- [VerifyAPIKey policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy)
- [IAM-based API authentication overview](https://docs.cloud.google.com/apigee/docs/api-platform/security/iam/iam-overview)
