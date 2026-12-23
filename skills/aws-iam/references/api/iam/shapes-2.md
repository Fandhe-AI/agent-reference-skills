---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management data types (iam) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `iam`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json#L21687-L21703 (shape `policyType`, lines 21687-21703 of the model file, verbatim):

```json
    "com.amazonaws.iam#policyType": {
      "type": "enum",
      "members": {
        "INLINE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INLINE"
          }
        },
        "MANAGED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "MANAGED"
          }
        }
      }
    },
```

## Options / Props

### OrganizationLevelResourcesExistException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because your organization still has organization-level resources. Delete them before you disable organization-level resources for your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WorkloadIdentityJwtOutboundSignerDetail

- Kind: structure
- Contains the read-only form of one JWT outbound signer, as reported in the `Jwt` member of a [WorkloadIdentityOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html) object.<br>IAM creates these keys with the provider and rotates them on its own schedule, so you attach nothing here. What you read back is which algorithm each key signs under, and since when.<br>This data type carries no status and no retirement times, unlike the X.509 signer detail, because these keys are never disabled, deleted or scheduled to stop. Every key reported is signing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SigningAlgorithm` | string | no | length 1..64; pattern `^[A-Z0-9_]+$` | The JSON Web Signature (JWS) algorithm, `alg`, that the key signs under. It matches both the `alg` header of the credentials this key issues and the `alg` of its JWKS entry. |
| `Configuration` | [WorkloadIdentityJwtSignerConfiguration](shapes-2.md#workloadidentityjwtsignerconfiguration) | no |  | The key's own configuration. |
| `StartSigningTime` | timestamp | no |  | The date and time, in ISO 8601 date-time format, when the provider was created. These keys sign from the moment the provider exists, with no propagation wait. |

### WorkloadIdentityJwtSignerConfiguration

- Kind: structure
- Contains the configuration of an IAM-managed JWT signing key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAlgorithm` | string | yes | length 1..64; pattern `^[A-Z0-9_]+$` | The key's algorithm, for example `ECC_NIST_P384`. |

### WorkloadIdentityOutboundSignerConfiguration

- Kind: union
- Contains the certificate authority of an X.509 outbound signer, as you specify it on the [CreateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProviderOutboundSigner.html), [UpdateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateWorkloadIdentityProviderOutboundSigner.html) and [DeleteWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProviderOutboundSigner.html) operations.<br>This data type is a union, and `X509` is its only member. There is no JWT member, because IAM manages JWT signing keys itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `X509` | [WorkloadIdentityPrivateCa](shapes-2.md#workloadidentityprivateca) | no |  | The Amazon Web Services Private CA certificate authority of the X.509 signer. |

### WorkloadIdentityOutboundSignerDetailConfiguration

- Kind: union
- Contains the authority of a listed outbound signer.<br>This data type is a union: only one member is set, and `SignerType` on the enclosing [WorkloadIdentityOutboundSignerSummary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerSummary.html) says which one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `X509` | [WorkloadIdentityPrivateCa](shapes-2.md#workloadidentityprivateca) | no |  | The Amazon Web Services Private CA certificate authority of the signer. Set when `SignerType` is `X509`. |
| `Jwt` | [WorkloadIdentityJwtSignerConfiguration](shapes-2.md#workloadidentityjwtsignerconfiguration) | no |  | The IAM-managed signing key of the signer. Set when `SignerType` is `JWT`. |

### WorkloadIdentityOutboundSignerSummary

- Kind: structure
- Contains information about one outbound signer of a workload identity provider.<br>This data type is used as a response element in the [ListWorkloadIdentityProviderOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviderOutboundSigners.html) operation. It is the flat form of what [WorkloadIdentityOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html) reports per credential format, so `SignerType` tells you an entry's format and which member of `Configuration` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SignerType` | [workloadIdentityOutboundSignerTypeType](shapes-2.md#workloadidentityoutboundsignertypetype) | yes |  | The credential format of the signer. It is also the value you pass to [DisableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableWorkloadIdentityProviderOutboundSigner.html) or [EnableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableWorkloadIdentityProviderOutboundSigner.html) to act on the signers of that format. |
| `Configuration` | [WorkloadIdentityOutboundSignerDetailConfiguration](shapes-2.md#workloadidentityoutboundsignerdetailconfiguration) | no |  | The signer's authority. The `X509` member is set for X.509 signers and the `Jwt` member for JWT signers. |
| `Status` | [workloadIdentityOutboundSignerStatusType](shapes-2.md#workloadidentityoutboundsignerstatustype) | no |  | The signer's status. IAM calculates it from the signer's times rather than storing it. The start time counts as inside the signing window and the end time as outside it. Returned for X.509 signers only.<br>- `IN_TRANSITION` – Attached, but `StartSigningTime` has not arrived. IAM publishes the signer's trust material so that verifiers can obtain it before the signer starts signing.<br>- `ACTIVE` – Signing new credentials. This is the only status that issues credentials.<br>- `VALIDATING` – No longer signing, but IAM still publishes the signer's trust material, so credentials it issued still verify.<br>- `INACTIVE` – Retired. The signer neither signs nor verifies. |
| `SigningAlgorithm` | string | no | length 1..64; pattern `^[A-Z0-9_]+$` | The JSON Web Signature (JWS) algorithm, `alg`, that the signer uses. Returned for JWT signers only. |
| `StartSigningTime` | timestamp | yes |  | The date and time, in ISO 8601 date-time format, when the signer starts or started signing. For JWT signers, this is when the provider was created. |
| `EndSigningTime` | timestamp | no |  | The date and time, in ISO 8601 date-time format, when the signer stops or stopped signing. Absent while there is no end to the signing window. Returned for X.509 signers only. |
| `DiscoveryExpirationTime` | timestamp | no |  | The date and time, in ISO 8601 date-time format, when the signer's trust material stops being published. Absent while the trust material remains published. Returned for X.509 signers only. |

### WorkloadIdentityOutboundSigners

- Kind: structure
- Contains a workload identity provider's outbound signing material. An outbound signer is the signing authority a provider uses to issue credentials of one format.<br>This data type is used as a response element in the [CreateWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProvider.html) and [GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html) operations. None of the outbound signer operations returns it.<br>The two format members are named `X509` and `Jwt`, after the credential the signers under them issue, and they are spelled the way the `SignerType` enumeration spells them. A format with no signer reports an empty list, a format in the middle of a rotation reports both entries, and retired entries are omitted. There is one `OidcIssuerUri` and one `BundleEndpointUrl` per provider, covering every signer reported here.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `X509` | list<[WorkloadIdentityX509OutboundSignerDetail](shapes-2.md#workloadidentityx509outboundsignerdetail)> | no | length 0..10 | The provider's X.509 outbound signers. The list is empty until a certificate authority is attached. |
| `Jwt` | list<[WorkloadIdentityJwtOutboundSignerDetail](shapes-2.md#workloadidentityjwtoutboundsignerdetail)> | no | length 0..10 | The provider's JSON Web Token (JWT) outbound signers, one for each supported signing algorithm, created with the provider. |
| `OidcIssuerUri` | string | no | length 1..255 | The issuer URI of the provider. It matches the `iss` claim of the JWT SPIFFE Verifiable Identity Document (SVID) credentials that the provider issues, and it is the OpenID Connect (OIDC) discovery root for the provider's JSON Web Key Set (JWKS). |
| `BundleEndpointUrl` | string | no | length 1..255 | The SPIFFE trust bundle endpoint for the provider's trust domain. |

### WorkloadIdentityPrivateCa

- Kind: structure
- Contains an Amazon Web Services Private CA certificate authority, identified by its ID and its owning account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_-]+$` | The certificate authority's ID, which is the last segment of its Amazon Resource Name (ARN), for example `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. IAM looks the certificate authority up in the Amazon Web Services Region of the IAM endpoint you call. |
| `AccountId` | string | yes | pattern `^\d{12}$` | The account that owns the certificate authority. You must specify it even when the certificate authority is in your own account. |

### WorkloadIdentityProviderListEntry

- Kind: structure
- Contains information about one workload identity provider. This data type is used as a response element in the [ListWorkloadIdentityProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviders.html) operation.<br>The entry is trimmed for enumeration, so a principal that is granted the list operation does not thereby read every provider's full configuration. To read a provider whole, call [GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) specifying the provider. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ProviderName` | string | yes | length 1..128; pattern `^[A-Za-z0-9_.-]+$` | The friendly name that identifies the provider. |
| `ProviderId` | string | yes | length 16..128; pattern `^[\w]+$` | The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with `AWPA` for an account-scoped provider and `AWPO` for an organization-scoped provider. |
| `ResourceScope` | [workloadIdentityProviderScopeType](shapes-2.md#workloadidentityproviderscopetype) | yes |  | The scope the provider was created at. |
| `Scheme` | [workloadIdentityProviderSchemeType](shapes-2.md#workloadidentityproviderschemetype) | yes |  | The naming scheme of the identifiers minted under the provider. `SPIFFE` roots every identifier at the provider's domain, and `NONE` renders the path alone. |
| `Description` | string | no | length 0..255; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the provider. Present only when the provider carries one. |
| `WorkloadIdentityDomain` | string | no | length 1..64; pattern `^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?){0,31}$` | The rendered naming root of the provider. Present only when a domain is claimed. |
| `CreateDate` | timestamp | yes |  | The date and time, in ISO 8601 date-time format, when the provider was created. |

### WorkloadIdentityReplacementValueEntry

- Kind: structure
- Contains one entry of the `ReplacementValues` map of a [WorkloadIdentityTemplateDefinitionType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html) object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | yes | length 1..20 | The values this entry supplies to the template definition.<br>The value is a list rather than a single string because a policy condition routinely takes several values. |

### WorkloadIdentityResourceScopeType

- Kind: enum
- Contains the scope a workload identity or a workload identity template is created at. `ACCOUNT` is your account and `ORGANIZATION` is your organization.

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |

### WorkloadIdentityTemplateDefinitionType

- Kind: structure
- Names a service-owned template definition and carries only the values that definition leaves open.<br>This data type is used as a request parameter in the [CreateWorkloadIdentityTemplate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityTemplate.html) operation, where supplying it selects the template definition mode. In that mode the service renders `PathPattern` and `AttestationPolicy` from the definition, so you author neither.<br>There is no `Tags` member here. Tags are the request's top-level `Tags` parameter in both modes, as on every other create operation, so a definition carries only the values it leaves open and `ReplacementValues` is never a channel for tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateDefinitionArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the service-owned template definition to render from. |
| `ReplacementValues` | map<string, [WorkloadIdentityReplacementValueEntry](shapes-2.md#workloadidentityreplacementvalueentry)> | no | length 0..30 | The values the definition leaves open, keyed by the name the definition gives each one. |

### WorkloadIdentityTemplateDeletionStatusType

- Kind: enum
- Contains the status of a workload identity template deletion, returned as `Status` by the [DeleteWorkloadIdentityTemplate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityTemplate.html) operation.<br>The deletion is synchronous, so `SUCCEEDED` is the only value a response can carry.

| Value | Description |
|---|---|
| `SUCCEEDED` |  |

### WorkloadIdentityTemplateSummary

- Kind: structure
- Contains information about one workload identity template, as the template appears on a [ListWorkloadIdentityTemplates](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplates.html) page.<br>The summary does not carry the attestation policy or the tags. Both are read through their own operations, [GetWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityTemplateAttestationPolicy.html) and [ListWorkloadIdentityTemplateTags](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplateTags.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[A-Za-z0-9_-]+$` | The name of the template, and the leaf of its own resource ARN. |
| `Arn` | string | yes | length 20..2048 | The template's own Amazon Resource Name (ARN). For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider the template was created under. |
| `ResourceScope` | [WorkloadIdentityResourceScopeType](shapes-2.md#workloadidentityresourcescopetype) | yes |  | The scope the template is stored at. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the template. |
| `PathPrefix` | string | no | length 1..64; pattern `^(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+(?:/(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)*$` | The namespace the pattern sits under. |
| `PathPattern` | string | yes | length 3..16384; pattern `^(?=.*\{)(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)(?:/(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+))*$` | The pattern that workload identifiers are rendered from. |
| `CreateDate` | timestamp | yes |  | The date and time, in ISO 8601 date-time format, when the template was created. |

### WorkloadIdentityX509OutboundSignerDetail

- Kind: structure
- Contains the read-only form of one X.509 outbound signer, as reported in the `X509` member of a [WorkloadIdentityOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html) object.<br>The times and the status say the same thing two ways. The times are authoritative, so you can always reconstruct the state by comparing them to the current time. `Status` is IAM's own reading of those times, so the common question of whether a signer is signing does not require the arithmetic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [WorkloadIdentityPrivateCa](shapes-2.md#workloadidentityprivateca) | no |  | The certificate authority that you attached, read back. |
| `Status` | [workloadIdentityOutboundSignerStatusType](shapes-2.md#workloadidentityoutboundsignerstatustype) | no |  | The signer's status, which IAM derives from the signer's times rather than storing. For what each value means, see [WorkloadIdentityOutboundSignerSummary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerSummary.html). |
| `StartSigningTime` | timestamp | no |  | The date and time, in ISO 8601 date-time format, when the signer begins or began signing. |
| `EndSigningTime` | timestamp | no |  | The date and time, in ISO 8601 date-time format, when the signer stops or stopped signing. Absent while the signer has no scheduled end, which is the steady state. It is set once a rotation, a disable or a delete takes the signer out of service. |
| `DiscoveryExpirationTime` | timestamp | no |  | The date and time, in ISO 8601 date-time format, when the signer's trust material stops being published. Absent while the trust material stays published. Once set, it is later than `EndSigningTime`, because the trust material outlives the signing window so that credentials the signer already issued keep verifying until they expire. |

### permissionCheckStatusType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### policyOwnerEntityType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `ROLE` |  |
| `GROUP` |  |

### policyScopeType

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `AWS` |  |
| `Local` |  |

### policyType

- Kind: enum

| Value | Description |
|---|---|
| `INLINE` |  |
| `MANAGED` |  |

### sortKeyType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_NAMESPACE_ASCENDING` |  |
| `SERVICE_NAMESPACE_DESCENDING` |  |
| `LAST_AUTHENTICATED_TIME_ASCENDING` |  |
| `LAST_AUTHENTICATED_TIME_DESCENDING` |  |

### stateType

- Kind: enum

| Value | Description |
|---|---|
| `UNASSIGNED` |  |
| `ASSIGNED` |  |
| `PENDING_APPROVAL` |  |
| `FINALIZED` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |
| `EXPIRED` |  |

### statusType

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |
| `Expired` |  |

### summaryKeyType

- Kind: enum

| Value | Description |
|---|---|
| `Users` |  |
| `UsersQuota` |  |
| `Groups` |  |
| `GroupsQuota` |  |
| `ServerCertificates` |  |
| `ServerCertificatesQuota` |  |
| `UserPolicySizeQuota` |  |
| `GroupPolicySizeQuota` |  |
| `GroupsPerUserQuota` |  |
| `SigningCertificatesPerUserQuota` |  |
| `AccessKeysPerUserQuota` |  |
| `MFADevices` |  |
| `MFADevicesInUse` |  |
| `AccountMFAEnabled` |  |
| `AccountAccessKeysPresent` |  |
| `AccountPasswordPresent` |  |
| `AccountSigningCertificatesPresent` |  |
| `AttachedPoliciesPerGroupQuota` |  |
| `AttachedPoliciesPerRoleQuota` |  |
| `AttachedPoliciesPerUserQuota` |  |
| `Policies` |  |
| `PoliciesQuota` |  |
| `PolicySizeQuota` |  |
| `PolicyVersionsInUse` |  |
| `PolicyVersionsInUseQuota` |  |
| `VersionsPerPolicyQuota` |  |
| `GlobalEndpointTokenVersion` |  |
| `AssumeRolePolicySizeQuota` |  |
| `InstanceProfiles` |  |
| `InstanceProfilesQuota` |  |
| `Providers` |  |
| `RolePolicySizeQuota` |  |
| `Roles` |  |
| `RolesQuota` |  |

### summaryStateType

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `NOT_AVAILABLE` |  |
| `NOT_SUPPORTED` |  |
| `FAILED` |  |
### workloadIdentityOutboundSignerDeletionStatusType

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |

### workloadIdentityOutboundSignerStatusType

- Kind: enum

| Value | Description |
|---|---|
| `IN_TRANSITION` |  |
| `ACTIVE` |  |
| `VALIDATING` |  |
| `INACTIVE` |  |

### workloadIdentityOutboundSignerTypeType

- Kind: enum

| Value | Description |
|---|---|
| `X509` |  |
| `JWT` |  |

### workloadIdentityProviderSchemeType

- Kind: enum
- Contains the naming scheme of the identifiers minted under a workload identity provider.<br>- `SPIFFE` – Renders the identifier in the form defined by SPIFFE (Secure Production Identity Framework For Everyone), an open standard for workload identity, rooted at the provider's `WorkloadIdentityDomain`.<br>- `NONE` – Renders the path alone, with neither the `spiffe://` prefix nor the domain.

| Value | Description |
|---|---|
| `NONE` |  |
| `SPIFFE` |  |

### workloadIdentityProviderScopeType

- Kind: enum
- Contains the scope a workload identity provider is created at, which is fixed at creation. `ACCOUNT` is your account and `ORGANIZATION` is your organization.

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Interim update: the sections `OrganizationLevelResourcesExistException`, `WorkloadIdentityJwtOutboundSignerDetail`, `WorkloadIdentityJwtSignerConfiguration`, `WorkloadIdentityOutboundSignerConfiguration`, `WorkloadIdentityOutboundSignerDetailConfiguration`, `WorkloadIdentityOutboundSignerSummary`, `WorkloadIdentityOutboundSigners`, `WorkloadIdentityPrivateCa`, `WorkloadIdentityProviderListEntry`, `WorkloadIdentityReplacementValueEntry`, `WorkloadIdentityResourceScopeType`, `WorkloadIdentityTemplateDefinitionType`, `WorkloadIdentityTemplateDeletionStatusType`, `WorkloadIdentityTemplateSummary`, `WorkloadIdentityX509OutboundSignerDetail`, `workloadIdentityOutboundSignerDeletionStatusType`, `workloadIdentityOutboundSignerStatusType`, `workloadIdentityOutboundSignerTypeType`, `workloadIdentityProviderSchemeType`, `workloadIdentityProviderScopeType` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
