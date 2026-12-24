---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management operations (iam) (part 5/5)

## Signature / Usage

Operations of `iam` (sdkId `IAM`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteWorkloadIdentityProviderResourcePolicy`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=DeleteWorkloadIdentityProviderResourcePolicy&Version=2010-05-08
```

## Options / Props

### `DeleteWorkloadIdentityProviderResourcePolicy`

- Removes the resource policy from a workload identity provider and leaves the provider in place.<br>Important:<br>Removing the policy while member accounts hold records bound to this provider leaves those members unable to delete their own records, because [DeleteWorkloadIdentityTemplate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityTemplate.html) requires `iam:DisassociateWorkloadIdentityTemplate` permission on the provider.
- HTTP: `POST /` with `Action=DeleteWorkloadIdentityProviderResourcePolicy`
- CLI: `aws iam delete-workload-identity-provider-resource-policy`
- boto3: `delete_workload_identity_provider_resource_policy` (client `iam`)
- IAM actions: `iam:DeleteWorkloadIdentityProviderResourcePolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:DisassociateWorkloadIdentityTemplate`

Request (`DeleteWorkloadIdentityProviderResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider whose resource policy you want to remove. |

Response (`DeleteWorkloadIdentityProviderResourcePolicyResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteWorkloadIdentityTemplate`

- Deletes a workload identity template, addressed by its own ARN. A template that does not exist returns `NoSuchEntityException` rather than success, so a mis-addressed ARN cannot read as a completed delete.
- HTTP: `POST /` with `Action=DeleteWorkloadIdentityTemplate`
- CLI: `aws iam delete-workload-identity-template`
- boto3: `delete_workload_identity_template` (client `iam`)
- IAM actions: `iam:DeleteWorkloadIdentityTemplate`, `iam:DisassociateWorkloadIdentityTemplate`

Request (`DeleteWorkloadIdentityTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the template to delete. |

Response (`DeleteWorkloadIdentityTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the deleted template. |
| `Status` | [WorkloadIdentityTemplateDeletionStatusType](shapes-2.md#workloadidentitytemplatedeletionstatustype) |  | The status of the deletion. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteWorkloadIdentityTemplateAttestationPolicy`

- Removes a workload identity template's attestation policy and leaves the template itself in place. The template admits nothing until a policy is set again.<br>A template that holds no policy returns `NoSuchEntityException` rather than success.
- HTTP: `POST /` with `Action=DeleteWorkloadIdentityTemplateAttestationPolicy`
- CLI: `aws iam delete-workload-identity-template-attestation-policy`
- boto3: `delete_workload_identity_template_attestation_policy` (client `iam`)
- IAM actions: `iam:DeleteWorkloadIdentityTemplateAttestationPolicy`

Request (`DeleteWorkloadIdentityTemplateAttestationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the template whose policy is removed. |

Response (`DeleteWorkloadIdentityTemplateAttestationPolicyResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DisableOrganizationLevelResources`

- Disables your organization's ability to create organization-level resources. An organization-level resource is an IAM resource that your organization owns instead of an individual Amazon Web Services account owning it. After you disable this capability, your organization returns to its default state and cannot create organization-level resources until the management account enables the capability again.<br>The organization-level resources that this capability governs include workload identity providers and workload identity templates that you create with a `ResourceScope` of `ORGANIZATION`.<br>Delete your organization's organization-level resources before you call this operation. If any organization-level resource still exists, IAM rejects the request with `OrganizationLevelResourcesExistException`. To delete an organization-scoped workload identity provider or workload identity template, see [DeleteWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProvider.html) and [DeleteWorkloadIdentityTemplate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityTemplate.html).<br>This operation acts on the organization that the calling account belongs to. Only the management account of that organization can call this operation. A delegated administrator for IAM cannot call it.
- HTTP: `POST /` with `Action=DisableOrganizationLevelResources`
- CLI: `aws iam disable-organization-level-resources`
- boto3: `disable_organization_level_resources` (client `iam`)
- IAM actions: `iam:DisableOrganizationLevelResources`

Request (`DisableOrganizationLevelResourcesRequest`):

(no members)

Response (`DisableOrganizationLevelResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of the organization that the calling account belongs to. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | The features that are enabled for your organization after this call. This is the organization's complete set of enabled features, so the feature that you disabled is no longer in the list. |

Errors: [`CallerIsNotManagementAccountException`](shapes-1.md#callerisnotmanagementaccountexception), [`OrganizationLevelResourcesExistException`](shapes-2.md#organizationlevelresourcesexistexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DisableWorkloadIdentityProviderOutboundSigner`

- Immediately stops a workload identity provider from issuing X.509 credentials.<br>For an organization-scoped provider, only the organization's management account or a delegated administrator can call this operation.<br>- It stops every X.509 signer that is signing or waiting to sign – That includes both halves of a rotation in progress, across all slots. A signing entry gets an `EndSigningTime` of now, and an entry still in `IN_TRANSITION` stops before it ever signs.<br>- It keeps trust material published for 12 hours – Every stopped entry gets a `DiscoveryExpirationTime` of now plus 12 hours, so credentials it already issued keep verifying. Stopped entries become `VALIDATING`, then `INACTIVE` after 12 hours.<br>- It removes nothing – IAM keeps the certificate authority associations and the signer configuration, so [EnableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableWorkloadIdentityProviderOutboundSigner.html) can resume signing.<br>- It is idempotent – Calling it again while a signer is still `VALIDATING` succeeds and changes nothing.
- HTTP: `POST /` with `Action=DisableWorkloadIdentityProviderOutboundSigner`
- CLI: `aws iam disable-workload-identity-provider-outbound-signer`
- boto3: `disable_workload_identity_provider_outbound_signer` (client `iam`)
- IAM actions: `iam:DisableWorkloadIdentityProviderOutboundSigner`

Request (`DisableWorkloadIdentityProviderOutboundSignerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider. |
| `SignerType` | [workloadIdentityOutboundSignerTypeType](shapes-2.md#workloadidentityoutboundsignertypetype) | yes |  | The credential format to disable. The value must be `X509`. IAM rejects `JWT`, because IAM manages the outbound signers for JWT credentials, and you cannot disable, enable or delete them. |

Response (`DisableWorkloadIdentityProviderOutboundSignerResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `EnableOrganizationLevelResources`

- Enables your organization to create organization-level resources. An organization-level resource is an IAM resource that your organization owns instead of an individual Amazon Web Services account owning it.<br>Creating organization-level resources is an opt-in capability. Your organization cannot create organization-level resources until the management account enables the capability by calling this operation.<br>The organization-level resources that this capability governs include workload identity providers and workload identity templates that you create with a `ResourceScope` of `ORGANIZATION`. For more information, see [CreateWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProvider.html) and [CreateWorkloadIdentityTemplate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityTemplate.html).<br>This operation acts on the organization that the calling account belongs to. Only the management account of that organization can call this operation. A delegated administrator for IAM cannot call it.<br>Before you call this operation, your organization must be configured with the following settings:<br>- You must manage your Amazon Web Services accounts in [Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html).<br>- Your organization must have All features enabled. For more information, see [Available feature sets](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#feature-set) in the Organizations User Guide.<br>- Enable trusted access for Identity and Access Management in Organizations. For details, see [IAM and Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-iam.html) in the Organizations User Guide.
- HTTP: `POST /` with `Action=EnableOrganizationLevelResources`
- CLI: `aws iam enable-organization-level-resources`
- boto3: `enable_organization_level_resources` (client `iam`)
- IAM actions: `iam:EnableOrganizationLevelResources`

Request (`EnableOrganizationLevelResourcesRequest`):

(no members)

Response (`EnableOrganizationLevelResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of the organization that the calling account belongs to. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | The features that are enabled for your organization after this call. This is the organization's complete set of enabled features, not only the feature that you enabled. |

Errors: [`CallerIsNotManagementAccountException`](shapes-1.md#callerisnotmanagementaccountexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `EnableWorkloadIdentityProviderOutboundSigner`

- Resumes X.509 signing that was stopped with [DisableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableWorkloadIdentityProviderOutboundSigner.html).<br>For an organization-scoped provider, only the organization's management account or a delegated administrator can call this operation.<br>In each slot, IAM resumes the entry that stopped signing most recently, even if that entry has already become `INACTIVE`. Each resumed entry returns to `IN_TRANSITION` and IAM clears its end and expiration times. The entry starts signing after `SigningDelayInHours`, so its trust material reaches verifiers again first. Other entries keep retiring on their own schedule.<br>Two rules govern which entries IAM can resume. IAM never resumes an entry that a cancelled rotation stopped before it ever signed, and it does resume an entry that you disabled during its `IN_TRANSITION` period.<br>Important:<br>IAM does not recheck the certificate authority when it resumes a signer. Confirm that the certificate authority is still active in Amazon Web Services Private CA before you enable the signer. Otherwise, credentials issued after signing resumes fail.
- HTTP: `POST /` with `Action=EnableWorkloadIdentityProviderOutboundSigner`
- CLI: `aws iam enable-workload-identity-provider-outbound-signer`
- boto3: `enable_workload_identity_provider_outbound_signer` (client `iam`)
- IAM actions: `iam:EnableWorkloadIdentityProviderOutboundSigner`

Request (`EnableWorkloadIdentityProviderOutboundSignerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider. |
| `SignerType` | [workloadIdentityOutboundSignerTypeType](shapes-2.md#workloadidentityoutboundsignertypetype) | yes |  | The credential format to resume. The value must be `X509`. IAM rejects `JWT`, because IAM manages the outbound signers for JWT credentials, and you cannot disable, enable or delete them. |
| `SigningDelayInHours` | integer | no | range 1..48 | The number of hours before each resumed signer starts signing.<br>Default: 1. |

Response (`EnableWorkloadIdentityProviderOutboundSignerResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetWorkloadIdentityProvider`

- Retrieves a workload identity provider by ARN, including its tags and its outbound signers.
- HTTP: `POST /` with `Action=GetWorkloadIdentityProvider`
- CLI: `aws iam get-workload-identity-provider`
- boto3: `get_workload_identity_provider` (client `iam`)
- IAM actions: `iam:GetWorkloadIdentityProvider`

Request (`GetWorkloadIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider to read. |

Response (`GetWorkloadIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 20..2048 | The Amazon Resource Name (ARN) specifying the provider. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ResourceScope` | [workloadIdentityProviderScopeType](shapes-2.md#workloadidentityproviderscopetype) |  | The scope the provider was created at. |
| `ProviderName` | string | length 1..128; pattern `^[A-Za-z0-9_.-]+$` | The friendly name of the provider. |
| `ProviderId` | string | length 16..128; pattern `^[\w]+$` | The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with `AWPA` for an account-scoped provider and `AWPO` for an organization-scoped provider. |
| `Description` | string | length 0..255; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the provider. Present only when the provider carries one. |
| `Scheme` | [workloadIdentityProviderSchemeType](shapes-2.md#workloadidentityproviderschemetype) |  | The naming scheme of the provider. `SPIFFE` roots every identifier at the provider's domain, and `NONE` renders the path alone. |
| `WorkloadIdentityDomain` | string | length 1..64; pattern `^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?){0,31}$` | The domain that roots the identifiers minted under the provider. Present only when a domain is claimed. |
| `OutboundSigners` | [WorkloadIdentityOutboundSigners](shapes-2.md#workloadidentityoutboundsigners) |  | The provider's outbound signing material. Present only when the provider holds signing material.<br>This element reports at most ten signers per credential format and omits retired entries. To see every entry, including retired ones, call [ListWorkloadIdentityProviderOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviderOutboundSigners.html). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags attached to the provider. Present only when the provider carries tags. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `CreateDate` | timestamp |  | The date and time, in ISO 8601 date-time format, when the provider was created. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetWorkloadIdentityProviderDeletionStatus`

- Reads the status of the deletion whose identifier [DeleteWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProvider.html) returned. Only the account that sent the delete can read it, and only until the identifier expires.
- HTTP: `POST /` with `Action=GetWorkloadIdentityProviderDeletionStatus`
- CLI: `aws iam get-workload-identity-provider-deletion-status`
- boto3: `get_workload_identity_provider_deletion_status` (client `iam`)
- IAM actions: `iam:GetWorkloadIdentityProviderDeletionStatus`

Request (`GetWorkloadIdentityProviderDeletionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeletionTaskId` | string | yes | length 1..1000 | The identifier of the deletion to read, which is the value returned by [DeleteWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProvider.html). |

Response (`GetWorkloadIdentityProviderDeletionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the provider the deletion applied to. |
| `Status` | [DeletionTaskStatusType](shapes-1.md#deletiontaskstatustype) |  | The state of the deletion. `SUCCEEDED` means the deletion completed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetWorkloadIdentityProviderResourcePolicy`

- Reads the resource policy on a workload identity provider.<br>`NoSuchEntityException` covers both a provider that does not exist and a provider that has no resource policy.
- HTTP: `POST /` with `Action=GetWorkloadIdentityProviderResourcePolicy`
- CLI: `aws iam get-workload-identity-provider-resource-policy`
- boto3: `get_workload_identity_provider_resource_policy` (client `iam`)
- IAM actions: `iam:GetWorkloadIdentityProviderResourcePolicy`

Request (`GetWorkloadIdentityProviderResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider whose resource policy you want to read. |

Response (`GetWorkloadIdentityProviderResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 20..2048 | The provider's Amazon Resource Name (ARN). Note that this element is named `Arn`, not `WorkloadIdentityProviderArn` as on the request. |
| `PolicyDocument` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource policy attached to the provider, returned exactly as stored. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetWorkloadIdentityTemplate`

- Retrieves a workload identity template, including its tags, addressed by its own ARN rather than by any name.<br>The attestation policy is deliberately not returned here. It is read through [GetWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityTemplateAttestationPolicy.html), so a principal that is granted the template read does not thereby learn what the template will attest.
- HTTP: `POST /` with `Action=GetWorkloadIdentityTemplate`
- CLI: `aws iam get-workload-identity-template`
- boto3: `get_workload_identity_template` (client `iam`)
- IAM actions: `iam:GetWorkloadIdentityTemplate`

Request (`GetWorkloadIdentityTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the template to retrieve. |

Response (`GetWorkloadIdentityTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..128; pattern `^[A-Za-z0-9_-]+$` | The name of the template. |
| `TemplateId` | string | length 16..128; pattern `^[\w]+$` | The template's immutable identifier, which is distinct from its ARN. IAM prefixes it with `AWTA` for an account-scoped template and `AWTO` for an organization-scoped template. A template that is deleted and recreated under the same name keeps the ARN but gets a new identifier. |
| `Description` | string | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the template. Omitted when the template carries none. |
| `ResourceScope` | [WorkloadIdentityResourceScopeType](shapes-2.md#workloadidentityresourcescopetype) |  | The scope the template is stored at. |
| `Arn` | string | length 20..2048 | The template's own Amazon Resource Name (ARN). For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>For an `ORGANIZATION`-scoped template, the account segment of the ARN is the organization ID, for example `arn:aws:iam::o-abc123def4:workload-identity-template/PaymentsFleet`. |
| `WorkloadIdentityProviderArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the provider the template was created under. |
| `PathPrefix` | string | length 1..64; pattern `^(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+(?:/(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)*$` | The namespace the pattern sits under. Omitted when the template carries none. |
| `PathPattern` | string | length 3..16384; pattern `^(?=.*\{)(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)(?:/(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+))*$` | The pattern that workload identifiers are rendered from. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags attached to the template. Omitted when the template carries none. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `CreateDate` | timestamp |  | The date and time, in ISO 8601 date-time format, when the template was created. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetWorkloadIdentityTemplateAttestationPolicy`

- Retrieves a workload identity template's attestation policy.<br>`NoSuchEntityException` covers both a template that does not exist and a template that holds no policy.
- HTTP: `POST /` with `Action=GetWorkloadIdentityTemplateAttestationPolicy`
- CLI: `aws iam get-workload-identity-template-attestation-policy`
- boto3: `get_workload_identity_template_attestation_policy` (client `iam`)
- IAM actions: `iam:GetWorkloadIdentityTemplateAttestationPolicy`

Request (`GetWorkloadIdentityTemplateAttestationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the template whose policy is retrieved. |

Response (`GetWorkloadIdentityTemplateAttestationPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the template, echoed from the request. |
| `AttestationPolicy` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The template's attestation policy. A success always carries a policy. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListWorkloadIdentityProviderOutboundSigners`

- Lists every outbound signer of a workload identity provider: X.509 and JWT, in every status, including retired (`INACTIVE`) entries.<br>For an organization-scoped provider, any account in the organization can call this operation.<br>[GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html) also returns the provider's signers, but at most ten per credential format and without retired entries. Use this operation to see every entry, for example to find retired entries to delete.<br>- One flat list – `SignerType` on each entry tells you its format and which member of `Configuration` is set.<br>- Consistent order, not chronological – Signers are returned in the same order on every call, but that order is not by signing time, so a signer recorded later can appear before one recorded earlier. Sort on `StartSigningTime` if you need time order.<br>- Consistent paging – Signers created or deleted between calls do not shift the page boundary, so each entry appears at most once.<br>- Markers are tied to the request – A marker only works with the same provider ARN, spelled exactly as in the request that returned it.<br>A provider with no signers returns an empty list with `IsTruncated` set to `false`. You can paginate the results using the `MaxItems` and `Marker` parameters. If `IsTruncated` is `true`, pass the returned `Marker` in the next request to retrieve the next page, and repeat until `IsTruncated` is `false`.
- HTTP: `POST /` with `Action=ListWorkloadIdentityProviderOutboundSigners`
- CLI: `aws iam list-workload-identity-provider-outbound-signers`
- boto3: `list_workload_identity_provider_outbound_signers` (client `iam`)
- IAM actions: `iam:ListWorkloadIdentityProviderOutboundSigners`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OutboundSigners`, pageSize `MaxItems`

Request (`ListWorkloadIdentityProviderOutboundSignersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start.<br>Pass the value unmodified. A marker only works with the same provider ARN, spelled exactly as in the request that returned it. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListWorkloadIdentityProviderOutboundSignersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutboundSigners` | list<[WorkloadIdentityOutboundSignerSummary](shapes-2.md#workloadidentityoutboundsignersummary)> | length 0..1000 | The outbound signers on this page. The list is empty when the provider has no signers. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListWorkloadIdentityProviderTags`

- Lists the tags that are attached to the specified workload identity provider. If no tags are attached to the specified resource, the response contains an empty list. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. If `IsTruncated` is `true`, pass the returned `Marker` in the next request to retrieve the next page.
- HTTP: `POST /` with `Action=ListWorkloadIdentityProviderTags`
- CLI: `aws iam list-workload-identity-provider-tags`
- boto3: `list_workload_identity_provider_tags` (client `iam`)
- IAM actions: `iam:ListWorkloadIdentityProviderTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListWorkloadIdentityProviderTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider for which you want to see the list of tags. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start.<br>Omit it on the first call. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of tags you want in the response. If additional tags exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>There is no default value, so a request that omits this parameter leaves the page size to the service. IAM might return fewer results even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListWorkloadIdentityProviderTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags that are currently attached to the workload identity provider. Each tag consists of a key name and an associated value. The list is empty when the provider carries no tags. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListWorkloadIdentityProviders`

- Lists the workload identity providers in one collection. If there are none, the operation returns an empty list.<br>`ResourceScope` selects the collection and defaults to `ACCOUNT`, matching the create default, so you list an organization's providers by passing `ORGANIZATION`.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListWorkloadIdentityProviders`
- CLI: `aws iam list-workload-identity-providers`
- boto3: `list_workload_identity_providers` (client `iam`)
- IAM actions: `iam:ListWorkloadIdentityProviders`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `WorkloadIdentityProviders`, pageSize `MaxItems`

Request (`ListWorkloadIdentityProvidersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceScope` | [workloadIdentityProviderScopeType](shapes-2.md#workloadidentityproviderscopetype) | no |  | The collection to list. `ACCOUNT` lists the providers in your account and `ORGANIZATION` lists the providers in your organization. If you do not include this parameter, it defaults to `ACCOUNT`. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListWorkloadIdentityProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadIdentityProviders` | list<[WorkloadIdentityProviderListEntry](shapes-2.md#workloadidentityproviderlistentry)> | length 0..1000 | A list of providers. The list is empty when the collection holds no provider. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListWorkloadIdentityTemplateTags`

- Lists the tags that are attached to the specified workload identity template. If no tags are attached to the specified resource, the response contains an empty list. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. If `IsTruncated` is `true`, pass the returned `Marker` in the next request to retrieve the next page.
- HTTP: `POST /` with `Action=ListWorkloadIdentityTemplateTags`
- CLI: `aws iam list-workload-identity-template-tags`
- boto3: `list_workload_identity_template_tags` (client `iam`)
- IAM actions: `iam:ListWorkloadIdentityTemplateTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListWorkloadIdentityTemplateTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity template for which you want to see the list of tags. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start.<br>Omit it on the first call. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of tags you want in the response. If additional tags exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>There is no default value, so a request that omits this parameter leaves the page size to the service. IAM might return fewer results even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListWorkloadIdentityTemplateTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags that are currently attached to the workload identity template. Each tag consists of a key name and an associated value. The list is empty when the template carries no tags. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListWorkloadIdentityTemplates`

- Lists the workload identity templates under a workload identity provider. If there are none, the operation returns an empty list.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListWorkloadIdentityTemplates`
- CLI: `aws iam list-workload-identity-templates`
- boto3: `list_workload_identity_templates` (client `iam`)
- IAM actions: `iam:ListWorkloadIdentityTemplates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `WorkloadIdentityTemplates`, pageSize `MaxItems`

Request (`ListWorkloadIdentityTemplatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider whose templates are listed. |
| `ResourceScope` | [WorkloadIdentityResourceScopeType](shapes-2.md#workloadidentityresourcescopetype) | no |  | The scope to list templates at. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Filter` | string | no | length 1..256 | A filter expression that narrows the page to templates whose attestation policy admits a given service principal.<br>The only supported attribute is `service_principal` and the only supported filter type is `=`, so an expression reads `service_principal = "eks.amazonaws.com"`. The value is the service principal as it is written in a policy, for example `eks.amazonaws.com`. Whitespace around `=` is optional. If you omit the filter, the list is not filtered. A filter that is present but blank is rejected. A value that IAM does not recognize as a service principal returns `InvalidInputException` rather than an empty page. |

Response (`ListWorkloadIdentityTemplatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadIdentityTemplates` | list<[WorkloadIdentityTemplateSummary](shapes-2.md#workloadidentitytemplatesummary)> |  | A list of templates. The list is empty when nothing matches. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `PutWorkloadIdentityProviderResourcePolicy`

- Attaches a resource policy to a workload identity provider, or replaces the one attached. A provider carries at most one resource policy, and the policy is a property of the provider rather than a resource of its own.<br>A member account binding to an organization-scoped provider needs a matching `Allow` here for `iam:AssociateWorkloadIdentityTemplate` or `iam:DisassociateWorkloadIdentityTemplate`, in addition to its own identity policy.
- HTTP: `POST /` with `Action=PutWorkloadIdentityProviderResourcePolicy`
- CLI: `aws iam put-workload-identity-provider-resource-policy`
- boto3: `put_workload_identity_provider_resource_policy` (client `iam`)
- IAM actions: `iam:PutWorkloadIdentityProviderResourcePolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:AssociateWorkloadIdentityTemplate`, `iam:DisassociateWorkloadIdentityTemplate`

Request (`PutWorkloadIdentityProviderResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider to attach the policy to. |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource policy to attach, written whole.<br>Application-level quotas can bind sooner than the length constraint shown here, in which case the request returns `LimitExceededException`. |

Response (`PutWorkloadIdentityProviderResourcePolicyResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `PutWorkloadIdentityTemplateAttestationPolicy`

- Sets a workload identity template's attestation policy. The operation is an upsert, so any previous policy is superseded.
- HTTP: `POST /` with `Action=PutWorkloadIdentityTemplateAttestationPolicy`
- CLI: `aws iam put-workload-identity-template-attestation-policy`
- boto3: `put_workload_identity_template_attestation_policy` (client `iam`)
- IAM actions: `iam:PutWorkloadIdentityTemplateAttestationPolicy`

Request (`PutWorkloadIdentityTemplateAttestationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the template whose policy is set. |
| `AttestationPolicy` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The attestation policy to set on the template.<br>The policy's conditions must fit the template's stored `PathPattern`. A policy that does not returns `InvalidInputException`. |

Response (`PutWorkloadIdentityTemplateAttestationPolicyResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagWorkloadIdentityProvider`

- Adds tags to the specified workload identity provider. A supplied key replaces the value of an existing tag with that key, and tags with other keys are unchanged. Tag keys are case sensitive. A request that would leave the provider with two tag keys that differ only in case is rejected with `InvalidInputException`, whether both keys are in the request or one is already attached. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=TagWorkloadIdentityProvider`
- CLI: `aws iam tag-workload-identity-provider`
- boto3: `tag_workload_identity_provider` (client `iam`)
- IAM actions: `iam:TagWorkloadIdentityProvider`

Request (`TagWorkloadIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider to which you want to add tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The tags to add to the workload identity provider. Each tag consists of a key name and an associated value. No member can be null, and IAM rejects a tag key in the reserved `aws:` namespace.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the provider's tags are not changed. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagWorkloadIdentityTemplate`

- Adds tags to the specified workload identity template. A supplied key replaces the value of an existing tag with that key, and tags with other keys are unchanged. Tag keys are case sensitive. A request that would leave the template with two tag keys that differ only in case is rejected with `InvalidInputException`, whether both keys are in the request or one is already attached. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=TagWorkloadIdentityTemplate`
- CLI: `aws iam tag-workload-identity-template`
- boto3: `tag_workload_identity_template` (client `iam`)
- IAM actions: `iam:TagWorkloadIdentityTemplate`

Request (`TagWorkloadIdentityTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity template to which you want to add tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The tags to add to the workload identity template. Each tag consists of a key name and an associated value. No member can be null, and IAM rejects a tag key in the reserved `aws:` namespace.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the template's tags are not changed. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagWorkloadIdentityProvider`

- Removes the specified tag keys from the workload identity provider. In a valid request, IAM ignores keys that are not attached to the resource. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagWorkloadIdentityProvider`
- CLI: `aws iam untag-workload-identity-provider`
- boto3: `untag_workload_identity_provider` (client `iam`)
- IAM actions: `iam:UntagWorkloadIdentityProvider`

Request (`UntagWorkloadIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider from which you want to remove tags. |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified workload identity provider. No member can be null. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagWorkloadIdentityTemplate`

- Removes the specified tag keys from the workload identity template. In a valid request, IAM ignores keys that are not attached to the resource. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagWorkloadIdentityTemplate`
- CLI: `aws iam untag-workload-identity-template`
- boto3: `untag_workload_identity_template` (client `iam`)
- IAM actions: `iam:UntagWorkloadIdentityTemplate`

Request (`UntagWorkloadIdentityTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity template from which you want to remove tags. |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified workload identity template. No member can be null. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UpdateWorkloadIdentityProviderOutboundSigner`

- Rotates the X.509 outbound signer in a slot to a different Amazon Web Services Private CA certificate authority with the same key algorithm. You can also use it to cancel or re-time a rotation that is already in progress.<br>For an organization-scoped provider, only the organization's management account or a delegated administrator can call this operation.<br>The certificate authority you specify determines what happens:<br>- A new authority – IAM adds a new entry that starts signing after `SigningDelayInHours`. The current signer keeps signing until that moment and then stops, so there is no gap and no overlap in signing. The current signer stays `VALIDATING` for 12 hours after it stops, then becomes `INACTIVE`.<br>- The authority that is currently signing – If a rotation is pending, IAM cancels it and signing continues without interruption. If no rotation is pending, the request makes no change.<br>- The authority that is being rotated in – This changes the rotation's timing. Its start time moves to now plus `SigningDelayInHours`, and the current signer stops at that same moment. IAM adds no entry. You can shorten the delay, and IAM does not check that the delay leaves verifiers enough time to obtain the new trust material.<br>- An authority whose entry in the slot has stopped signing – An entry that is disabled, `VALIDATING` or `INACTIVE` attaches again as the incoming signer, following the rotation process above.<br>A slot holds at most five entries. When a rotation would exceed that, IAM first deletes the oldest `INACTIVE` entries in the slot, calling [DeleteWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProviderOutboundSigner.html) on your behalf. Those deletions are permanent even if the rotation then fails. If there are not enough `INACTIVE` entries, the request fails with `LimitExceededException`.<br>This operation only rotates within a slot. The certificate authority must therefore use the same key algorithm as the slot's signer, and it must meet the certificate authority requirements listed under [CreateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProviderOutboundSigner.html). To start using a different key algorithm, use `CreateWorkloadIdentityProviderOutboundSigner` to fill that slot.
- HTTP: `POST /` with `Action=UpdateWorkloadIdentityProviderOutboundSigner`
- CLI: `aws iam update-workload-identity-provider-outbound-signer`
- boto3: `update_workload_identity_provider_outbound_signer` (client `iam`)
- IAM actions: `iam:UpdateWorkloadIdentityProviderOutboundSigner`

Request (`UpdateWorkloadIdentityProviderOutboundSignerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider. |
| `OutboundSigner` | [WorkloadIdentityOutboundSignerConfiguration](shapes-2.md#workloadidentityoutboundsignerconfiguration) | yes |  | The certificate authority to rotate to. Specify the `X509` member. |
| `SigningDelayInHours` | integer | no | range 1..48 | The number of hours before the incoming authority starts signing.<br>Default: 24. |

Response (`UpdateWorkloadIdentityProviderOutboundSignerResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/iam/2010-05-08/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
