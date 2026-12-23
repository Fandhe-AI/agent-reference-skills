---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management operations (iam) (part 4/5)

## Signature / Usage

Operations of `iam` (sdkId `IAM`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateWorkloadIdentityProvider`

- Creates a workload identity provider in your account or in your organization, according to `ResourceScope`. A provider is the issuer and the trust boundary for every workload identifier minted under it.<br>The provider's name must be unique within the collection it is created in. A name conflict returns `EntityAlreadyExistsException`.<br>IAM creates one JSON Web Token (JWT) outbound signer for each supported signing algorithm along with the provider.
- HTTP: `POST /` with `Action=CreateWorkloadIdentityProvider`
- CLI: `aws iam create-workload-identity-provider`
- boto3: `create_workload_identity_provider` (client `iam`)
- IAM actions: `iam:CreateWorkloadIdentityProvider`, `iam:TagWorkloadIdentityProvider`

Request (`CreateWorkloadIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderName` | string | yes | length 1..128; pattern `^[A-Za-z0-9_.-]+$` | The friendly name of the provider to create. The name must be unique within the collection the provider is created in, and it becomes the resource name segment of the provider's ARN. |
| `Description` | string | no | length 0..255; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A description of the provider. If you omit it, the provider carries no description and responses omit the `Description` element. |
| `Scheme` | [workloadIdentityProviderSchemeType](shapes-2.md#workloadidentityproviderschemetype) | yes |  | The naming scheme of the identifiers minted under the provider.<br>- `SPIFFE` – Renders the identifier in the form defined by SPIFFE (Secure Production Identity Framework For Everyone), an open standard for workload identity, rooted at the provider's `WorkloadIdentityDomain`.<br>- `NONE` – Renders the path alone, with neither the `spiffe://` prefix nor the domain. |
| `WorkloadIdentityDomain` | string | no | length 1..64; pattern `^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?){0,31}$` | The domain that roots the identifiers minted under the provider. Use lowercase characters only.<br>This parameter is required when `Scheme` is `SPIFFE`, because the domain is the naming root rendered into every identifier. Do not include it when `Scheme` is `NONE`. |
| `ResourceScope` | [workloadIdentityProviderScopeType](shapes-2.md#workloadidentityproviderscopetype) | no |  | The scope the provider is created at, which is fixed at creation. `ACCOUNT` creates the provider in your account and `ORGANIZATION` creates it in your organization. If you do not include this parameter, it defaults to `ACCOUNT`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new provider. Each tag consists of a key name and an associated value. Both members of a tag are required. Tag keys are case sensitive, and two tag keys that differ only in case are rejected with `InvalidInputException`. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`CreateWorkloadIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 20..2048 | The Amazon Resource Name (ARN) specifying the provider, for example `arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ResourceScope` | [workloadIdentityProviderScopeType](shapes-2.md#workloadidentityproviderscopetype) |  | The resolved scope of the provider, so `ACCOUNT` is reported when the request omitted it. |
| `ProviderName` | string | length 1..128; pattern `^[A-Za-z0-9_.-]+$` | The friendly name of the provider, as supplied on the request. |
| `ProviderId` | string | length 16..128; pattern `^[\w]+$` | The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with `AWPA` for an account-scoped provider and `AWPO` for an organization-scoped provider. |
| `Description` | string | length 0..255; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the provider. Present only when the provider carries one. |
| `Scheme` | [workloadIdentityProviderSchemeType](shapes-2.md#workloadidentityproviderschemetype) |  | The naming scheme of the provider. `SPIFFE` roots every identifier at the provider's domain, and `NONE` renders the path alone. |
| `WorkloadIdentityDomain` | string | length 1..64; pattern `^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?){0,31}$` | The domain that roots the identifiers minted under the provider. Present only when a domain is claimed. |
| `OutboundSigners` | [WorkloadIdentityOutboundSigners](shapes-2.md#workloadidentityoutboundsigners) |  | The provider's outbound signing material. On a create this carries the JWT signers only, one for each supported signing algorithm, plus the publishing endpoints. The `X509` list is empty, because you attach a certificate authority after the provider exists. Present only when the provider holds signing material. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags attached to the provider. Present only when the provider carries tags. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `CreateDate` | timestamp |  | The date and time, in ISO 8601 date-time format, when the provider was created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateWorkloadIdentityProviderOutboundSigner`

- Attaches an Amazon Web Services Private CA certificate authority to a workload identity provider as an X.509 outbound signer, in a slot that is empty. An outbound signer is the signing authority a provider uses to issue credentials of one format. It belongs to its provider and has no ARN of its own. IAM groups X.509 signers into slots by key algorithm.<br>For an organization-scoped provider, only the organization's management account or a delegated administrator can call this operation.<br>The new signer starts in `IN_TRANSITION` and begins signing after `SigningDelayInHours`. Until then, the provider issues no X.509 credentials from it. To see the new signer and its `StartSigningTime`, call [GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html) or [ListWorkloadIdentityProviderOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviderOutboundSigners.html).<br>If the slot for the certificate authority's key algorithm already holds any signer, the request fails with `EntityAlreadyExistsException`. That includes a signer that is disabled, `VALIDATING` or `INACTIVE`. To replace the authority in a slot, use [UpdateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateWorkloadIdentityProviderOutboundSigner.html). To free the slot, use [DeleteWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProviderOutboundSigner.html).<br>The certificate authority must meet all of the following requirements, and a certificate authority that fails any of them returns `InvalidInputException`:<br>- It is in the US East (N. Virginia) Amazon Web Services Region, `us-east-1`.<br>- Its status is `ACTIVE`.<br>- Its type is `ROOT` or `SUBORDINATE`. A subordinate certificate authority must chain up to a root certificate authority, which is the certificate IAM publishes as the trust anchor.<br>- Its key algorithm is one of `EC_prime256v1`, `EC_secp384r1`, `EC_secp521r1`, `RSA_2048`, `RSA_3072` or `RSA_4096`. ML-DSA and SM2 keys are not supported.<br>- It is a service-affiliated certificate authority created for use with IAM Workload Identity, with a `UsageMode` of `SERVICE_AFFILIATED` and a service affiliation code of `IAM_WORKLOAD_IDENTITY`.<br>IAM chooses the signature algorithm from the certificate authority's key algorithm rather than from the certificate authority's configured signing algorithm:<br>- `EC_prime256v1` signs with `ECDSA_SHA_256`.<br>- `EC_secp384r1` signs with `ECDSA_SHA_384`.<br>- `EC_secp521r1` signs with `ECDSA_SHA_512`.<br>- `RSA_2048` signs with `RSASSA_PKCS1_V1_5_SHA_256`.<br>- `RSA_3072` and `RSA_4096` sign with `RSASSA_PKCS1_V1_5_SHA_384`.<br>Note:<br>IAM calls Amazon Web Services Private CA with your credentials, so you need the `acm-pca` permissions on the certificate authority. If the certificate authority is in another account, that certificate authority's resource policy must grant them too.
- HTTP: `POST /` with `Action=CreateWorkloadIdentityProviderOutboundSigner`
- CLI: `aws iam create-workload-identity-provider-outbound-signer`
- boto3: `create_workload_identity_provider_outbound_signer` (client `iam`)
- IAM actions: `iam:CreateWorkloadIdentityProviderOutboundSigner`

Request (`CreateWorkloadIdentityProviderOutboundSignerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider. |
| `OutboundSigner` | [WorkloadIdentityOutboundSignerConfiguration](shapes-2.md#workloadidentityoutboundsignerconfiguration) | yes |  | The certificate authority to attach. Specify the `X509` member. |
| `SigningDelayInHours` | integer | no | range 1..48 | The number of hours before the new signer starts signing. During that time IAM publishes the signer's trust material, so verifiers can obtain it before the signer starts signing.<br>Default: 1. |

Response (`CreateWorkloadIdentityProviderOutboundSignerResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateWorkloadIdentityTemplate`

- Creates a workload identity template under a workload identity provider.<br>The operation accepts two mutually exclusive modes, and the member you supply decides which one you are in. `TemplateDefinition` puts the request in template definition mode, and `PathPattern` puts it in direct authoring mode.<br>Use template definition mode when a service-owned definition already covers the workload you are onboarding. IAM then renders the pattern and the attestation policy for you, so there is less to get wrong. Use direct authoring mode when no definition covers your case, or when you need a pattern or an attestation policy that the available definitions do not offer.<br>- Template definition mode – You name a service-owned definition through `TemplateDefinition` and supply only the values that definition leaves open. [WorkloadIdentityTemplateDefinitionType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html) carries which values a given definition leaves open and the name it gives each one. IAM renders `PathPattern` and `AttestationPolicy` from the definition, so you author neither. In this mode, `Tags` is the only other request parameter you can supply.<br>- Direct authoring mode – You must supply `Name`, `WorkloadIdentityProviderArn` and `PathPattern` yourself, and you can supply `Description`, `PathPrefix`, `AttestationPolicy` and `Tags`.<br>Because the two modes make different members mandatory, no member of this request is unconditionally required, and every parameter below therefore reads `Required: No`. The per-mode rules are what govern. `TemplateDefinition` is required in template definition mode and forbidden in direct authoring mode. `Name`, `WorkloadIdentityProviderArn` and `PathPattern` are required in direct authoring mode and forbidden in template definition mode, where IAM renders all three from the definition.<br>`AttestationPolicy` is optional on this operation. A policy supplied here is equivalent to one supplied later by [PutWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutWorkloadIdentityTemplateAttestationPolicy.html), and a template created without one admits nothing until a policy is set.
- HTTP: `POST /` with `Action=CreateWorkloadIdentityTemplate`
- CLI: `aws iam create-workload-identity-template`
- boto3: `create_workload_identity_template` (client `iam`)
- IAM actions: `iam:AssociateWorkloadIdentityTemplate`, `iam:CreateWorkloadIdentityTemplate`, `iam:PutWorkloadIdentityTemplateAttestationPolicy`, `iam:TagWorkloadIdentityTemplate`

Request (`CreateWorkloadIdentityTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[A-Za-z0-9_-]+$` | The name of the template. It is the leaf of the template's own resource ARN and it does not appear in any rendered identifier.<br>Required in direct authoring mode, and forbidden in template definition mode. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A description of the template. If you omit it, the template carries no description and responses omit the `Description` element.<br>Forbidden in template definition mode. |
| `ResourceScope` | [WorkloadIdentityResourceScopeType](shapes-2.md#workloadidentityresourcescopetype) | no |  | The scope the template is created at. An `ORGANIZATION`-scoped template belongs to your organization. If you do not include this parameter, it defaults to `ACCOUNT`.<br>An `ORGANIZATION`-scoped template must reference an organization-scoped provider. An `ACCOUNT`-scoped template can reference an account-scoped provider in your account or an organization-scoped provider in your organization.<br>Forbidden in template definition mode. |
| `WorkloadIdentityProviderArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider to create the template under.<br>Required in direct authoring mode, and forbidden in template definition mode, where the service renders it from the definition. |
| `PathPrefix` | string | no | length 1..64; pattern `^(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+(?:/(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)*$` | The namespace between the provider's naming root and the rendered pattern. Segments only, with no leading slash, no trailing slash and no empty segment.<br>Forbidden in template definition mode. |
| `PathPattern` | string | no | length 3..16384; pattern `^(?=.*\{)(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)(?:/(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+))*$` | The pattern that workload identifiers are rendered from. For the pattern grammar, and for the checks the regular expression cannot express, see [WorkloadIdentityTemplatePathPatternType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplatePathPatternType.html).<br>Required in direct authoring mode, and forbidden in template definition mode, where the service renders it from the definition. |
| `AttestationPolicy` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The attestation policy that decides which workloads can be attested through the template. A policy supplied here is equivalent to one supplied later by [PutWorkloadIdentityTemplateAttestationPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutWorkloadIdentityTemplateAttestationPolicy.html).<br>Forbidden in template definition mode, where the service renders the policy from the definition. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new template. Each tag consists of a key name and an associated value. Tag keys are case sensitive, and two tag keys that differ only in case are rejected with `InvalidInputException`. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>`Tags` is accepted in both modes. A template definition never carries tags of its own.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |
| `TemplateDefinition` | [WorkloadIdentityTemplateDefinitionType](shapes-2.md#workloadidentitytemplatedefinitiontype) | no |  | The service-owned definition to render the template from, carrying only the values that definition leaves open. For the values a definition leaves open and the name of each, see [WorkloadIdentityTemplateDefinitionType](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html).<br>Supplying this parameter selects template definition mode. It is forbidden in direct authoring mode. |

Response (`CreateWorkloadIdentityTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..128; pattern `^[A-Za-z0-9_-]+$` | The name of the template. In template definition mode, the service renders it from the definition. |
| `TemplateId` | string | length 16..128; pattern `^[\w]+$` | The template's immutable identifier, which is distinct from its ARN. IAM prefixes it with `AWTA` for an account-scoped template and `AWTO` for an organization-scoped template. A template that is deleted and recreated under the same name keeps the ARN but gets a new identifier. |
| `Description` | string | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the template. Omitted when none was supplied. |
| `ResourceScope` | [WorkloadIdentityResourceScopeType](shapes-2.md#workloadidentityresourcescopetype) |  | The resolved scope, so you learn which scope applied even when you omitted the parameter. |
| `Arn` | string | length 20..2048 | The template's own Amazon Resource Name (ARN). `Name` is its leaf. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>For an `ORGANIZATION`-scoped template, the account segment of the ARN is the organization ID, for example `arn:aws:iam::o-abc123def4:workload-identity-template/PaymentsFleet`. |
| `WorkloadIdentityProviderArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the provider the template was created under. In template definition mode, the service renders it from the definition. |
| `PathPrefix` | string | length 1..64; pattern `^(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+(?:/(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)*$` | The namespace the pattern sits under. Omitted when none was supplied. |
| `PathPattern` | string | length 3..16384; pattern `^(?=.*\{)(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+)(?:/(?:\{[A-Za-z0-9:/._-]+\}\|(?!\.{1,2}(?:/\|$))[A-Za-z0-9._-]+))*$` | The pattern that workload identifiers are rendered from. |
| `AttestationPolicy` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The attestation policy set by this call. Echoed when a policy was set by this call, and omitted otherwise. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags attached to the template. Omitted when no tags were supplied. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `CreateDate` | timestamp |  | The date and time, in ISO 8601 date-time format, when the template was created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteWorkloadIdentityProvider`

- Deletes a workload identity provider.<br>The provider must be empty first. A workload identity template that still references it causes `DeleteConflictException`. Delete every X.509 outbound signer on the provider before you delete the provider itself. A provider that does not exist returns `NoSuchEntityException` rather than success, so a mis-addressed ARN cannot read as a completed delete.<br>The response carries a `DeletionTaskId`, a unique token that expires 24 hours after the call. Pass it to [GetWorkloadIdentityProviderDeletionStatus](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProviderDeletionStatus.html) to read the status of the deletion.
- HTTP: `POST /` with `Action=DeleteWorkloadIdentityProvider`
- CLI: `aws iam delete-workload-identity-provider`
- boto3: `delete_workload_identity_provider` (client `iam`)
- IAM actions: `iam:DeleteWorkloadIdentityProvider`

Request (`DeleteWorkloadIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider to delete. |

Response (`DeleteWorkloadIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletionTaskId` | string | length 1..1000 | The identifier of the deletion. Pass it to [GetWorkloadIdentityProviderDeletionStatus](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProviderDeletionStatus.html) to read the deletion's status. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteWorkloadIdentityProviderOutboundSigner`

- Permanently removes one X.509 outbound signer entry from a workload identity provider. The provider stops signing with that entry's certificate authority, and IAM stops publishing the entry's trust material. The certificate authority itself is not deleted.<br>For an organization-scoped provider, only the organization's management account or a delegated administrator can call this operation.<br>Important:<br>Credentials issued by a deleted signer can no longer be verified. To stop signing while keeping existing credentials verifiable, use [DisableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableWorkloadIdentityProviderOutboundSigner.html) and wait until the signer is `INACTIVE` before you delete it.<br>You can delete a `VALIDATING` or an `INACTIVE` entry. IAM rejects an `ACTIVE` or an `IN_TRANSITION` entry with `InvalidInputException`, so disable the signer first.<br>You identify the entry by its certificate authority, through the identifier and the account. IAM removes only that entry, even if the slot holds others. After you delete the last entry in a slot, [CreateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProviderOutboundSigner.html) can fill the slot again.<br>IAM releases the association in Amazon Web Services Private CA using your credentials. If Amazon Web Services Private CA refuses to release the association, IAM removes nothing. If Amazon Web Services Private CA reports that the association is already gone, the deletion goes ahead. In neither case is the certificate authority or its certificate deleted. The certificate authority remains in Amazon Web Services Private CA in your account, and deleting it there is a separate action that you take yourself.<br>Delete every X.509 outbound signer on a provider before you delete the provider itself.
- HTTP: `POST /` with `Action=DeleteWorkloadIdentityProviderOutboundSigner`
- CLI: `aws iam delete-workload-identity-provider-outbound-signer`
- boto3: `delete_workload_identity_provider_outbound_signer` (client `iam`)
- IAM actions: `iam:DeleteWorkloadIdentityProviderOutboundSigner`

Request (`DeleteWorkloadIdentityProviderOutboundSignerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the workload identity provider. |
| `OutboundSigner` | [WorkloadIdentityOutboundSignerConfiguration](shapes-2.md#workloadidentityoutboundsignerconfiguration) | yes |  | The certificate authority of the signer to delete. Specify the `X509` member. `AccountId` must match the account recorded for the signer. |

Response (`DeleteWorkloadIdentityProviderOutboundSignerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadIdentityProviderArn` | string | length 20..2048 | The provider's Amazon Resource Name (ARN), exactly as specified in the request. |
| `OutboundSigner` | [WorkloadIdentityOutboundSignerConfiguration](shapes-2.md#workloadidentityoutboundsignerconfiguration) |  | The certificate authority whose signer was removed, exactly as specified in the request. |
| `Status` | [workloadIdentityOutboundSignerDeletionStatusType](shapes-2.md#workloadidentityoutboundsignerdeletionstatustype) |  | The status of the deletion. The value is `SUCCEEDED`. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `PutUserPolicy`

- Adds or updates an inline policy document that is embedded in the specified IAM user.<br>An IAM user can also have a managed policy attached to it. To attach a managed policy to a user, use [`AttachUserPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachUserPolicy.html). To create a new managed policy, use [`CreatePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicy.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>For information about the maximum number of inline policies that you can embed in a user, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.<br>Note:<br>Because policy documents can be large, you should use POST rather than GET when calling `PutUserPolicy`. For general information about using the Query API with IAM, see [Making query requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/IAM_UsingQueryAPI.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=PutUserPolicy`
- CLI: `aws iam put-user-policy`
- boto3: `put_user_policy` (client `iam`)
- IAM actions: `iam:PutUserPolicy`

Request (`PutUserPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to associate the policy with.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy document.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>You must provide policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `PutUserPolicy`, lines 16161-16169 of the model file, verbatim): To attach a policy to an IAM user

```json
          {
            "title": "To attach a policy to an IAM user",
            "documentation": "The following command attaches a policy to the IAM user named Bob.",
            "input": {
              "UserName": "Bob",
              "PolicyName": "AllAccessPolicy",
              "PolicyDocument": "{\"Version\":\"2012-10-17\",\"Statement\":{\"Effect\":\"Allow\",\"Action\":\"*\",\"Resource\":\"*\"}}"
            }
          }
```

### `RejectDelegationRequest`

- Rejects a delegation request, denying the requested temporary access.<br>Once a request is rejected, it cannot be accepted or updated later. Rejected requests expire after 7 days.<br>When rejecting a request, an optional explanation can be added using the `Notes` request parameter.<br>For more details, see [Managing Permissions for Delegation Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html#temporary-delegation-managing-permissions).
- HTTP: `POST /` with `Action=RejectDelegationRequest`
- CLI: `aws iam reject-delegation-request`
- boto3: `reject_delegation_request` (client `iam`)
- IAM actions: `iam:RejectDelegationRequest`

Request (`RejectDelegationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | yes | length 16..128; pattern `^[\w-]+$` | The unique identifier of the delegation request to reject. |
| `Notes` | string | no | length 0..500; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | Optional notes explaining the reason for rejecting the delegation request. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `RemoveClientIDFromOpenIDConnectProvider`

- Removes the specified client ID (also known as audience) from the list of client IDs registered for the specified IAM OpenID Connect (OIDC) provider resource object.<br>This operation is idempotent; it does not fail or return an error if you try to remove a client ID that does not exist.
- HTTP: `POST /` with `Action=RemoveClientIDFromOpenIDConnectProvider`
- CLI: `aws iam remove-client-id-from-open-id-connect-provider`
- boto3: `remove_client_id_from_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:RemoveClientIDFromOpenIDConnectProvider`

Request (`RemoveClientIDFromOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM OIDC provider resource to remove the client ID from. You can get a list of OIDC provider ARNs by using the [ListOpenIDConnectProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html) operation.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ClientID` | string | yes | length 1..255 | The client ID (also known as audience) to remove from the IAM OIDC provider resource. For more information about client IDs, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html). |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `RemoveRoleFromInstanceProfile`

- Removes the specified IAM role from the specified Amazon EC2 instance profile.<br>Important:<br>Make sure that you do not have any Amazon EC2 instances running with the role you are about to remove from the instance profile. Removing a role from an instance profile that is associated with a running instance might break any applications running on the instance.<br>For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide. For more information about instance profiles, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=RemoveRoleFromInstanceProfile`
- CLI: `aws iam remove-role-from-instance-profile`
- boto3: `remove_role_from_instance_profile` (client `iam`)
- IAM actions: `iam:RemoveRoleFromInstanceProfile`

Request (`RemoveRoleFromInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the instance profile to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to remove.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `RemoveRoleFromInstanceProfile`, lines 16340-16347 of the model file, verbatim): To remove a role from an instance profile

```json
          {
            "title": "To remove a role from an instance profile",
            "documentation": "The following command removes the role named Test-Role from the instance profile named ExampleInstanceProfile.",
            "input": {
              "RoleName": "Test-Role",
              "InstanceProfileName": "ExampleInstanceProfile"
            }
          }
```

### `RemoveUserFromGroup`

- Removes the specified user from the specified group.
- HTTP: `POST /` with `Action=RemoveUserFromGroup`
- CLI: `aws iam remove-user-from-group`
- boto3: `remove_user_from_group` (client `iam`)
- IAM actions: `iam:RemoveUserFromGroup`

Request (`RemoveUserFromGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to remove.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `RemoveUserFromGroup`, lines 16395-16402 of the model file, verbatim): To remove a user from an IAM group

```json
          {
            "title": "To remove a user from an IAM group",
            "documentation": "The following command removes the user named Bob from the IAM group named Admins.",
            "input": {
              "UserName": "Bob",
              "GroupName": "Admins"
            }
          }
```

### `ResetServiceSpecificCredential`

- Resets the password for a service-specific credential. The new password is Amazon Web Services generated and cryptographically strong. It cannot be configured by the user. Resetting the password immediately invalidates the previous password associated with this user.
- HTTP: `POST /` with `Action=ResetServiceSpecificCredential`
- CLI: `aws iam reset-service-specific-credential`
- boto3: `reset_service_specific_credential` (client `iam`)
- IAM actions: `iam:ResetServiceSpecificCredential`

Request (`ResetServiceSpecificCredentialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the service-specific credential. If this value is not specified, then the operation assumes the user whose credentials are used to call the operation.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `ServiceSpecificCredentialId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier of the service-specific credential.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |

Response (`ResetServiceSpecificCredentialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceSpecificCredential` | [ServiceSpecificCredential](shapes-1.md#servicespecificcredential) |  | A structure with details about the updated service-specific credential, including the new password.<br>Important:<br>This is the only time that you can access the password. You cannot recover the password later, but you can reset it again. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `ResyncMFADevice`

- Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers.<br>For more information about creating and working with virtual MFA devices, see [Using a virtual MFA device](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_VirtualMFA.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ResyncMFADevice`
- CLI: `aws iam resync-mfa-device`
- boto3: `resync_mfa_device` (client `iam`)
- IAM actions: `iam:ResyncMFADevice`

Request (`ResyncMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user whose MFA device you want to resynchronize.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | Serial number that uniquely identifies the MFA device.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `AuthenticationCode1` | string | yes | length 6..6; pattern `^[\d]+$` | An authentication code emitted by the device.<br>The format for this parameter is a sequence of six digits. |
| `AuthenticationCode2` | string | yes | length 6..6; pattern `^[\d]+$` | A subsequent authentication code emitted by the device.<br>The format for this parameter is a sequence of six digits. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidAuthenticationCodeException`](shapes-1.md#invalidauthenticationcodeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `SendDelegationToken`

- Sends the exchange token for an accepted delegation request.<br>The exchange token is sent to the partner via an asynchronous notification channel, established by the partner.<br>The delegation request must be in the `ACCEPTED` state when calling this API. After the `SendDelegationToken` API call is successful, the request transitions to a `FINALIZED` state and cannot be rolled back. However, a user may reject an accepted request before the `SendDelegationToken` API is called.<br>For more details, see [Managing Permissions for Delegation Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html#temporary-delegation-managing-permissions).
- HTTP: `POST /` with `Action=SendDelegationToken`
- CLI: `aws iam send-delegation-token`
- boto3: `send_delegation_token` (client `iam`)
- IAM actions: `iam:SendDelegationToken`

Request (`SendDelegationTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | yes | length 16..128; pattern `^[\w-]+$` | The unique identifier of the delegation request for which to send the token. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `SetDefaultPolicyVersion`

- Sets the specified version of the specified policy as the policy's default (operative) version.<br>This operation affects all users, groups, and roles that the policy is attached to. To list the users, groups, and roles that the policy is attached to, use [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html).<br>For information about managed policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=SetDefaultPolicyVersion`
- CLI: `aws iam set-default-policy-version`
- boto3: `set_default_policy_version` (client `iam`)
- IAM actions: `iam:SetDefaultPolicyVersion`

Request (`SetDefaultPolicyVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy whose default version you want to set.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `VersionId` | string | yes | pattern `^v[1-9][0-9]*(\.[A-Za-z0-9-]*)?$` | The version of the policy to set as the default (operative) version.<br>For more information about managed policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `SetSecurityTokenServicePreferences`

- Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services account.<br>By default, Security Token Service (STS) is available as a global service, and all STS requests go to a single endpoint at `https://sts.amazonaws.com`. Amazon Web Services recommends using Regional STS endpoints to reduce latency, build in redundancy, and increase session token availability. For information about Regional endpoints for STS, see [Security Token Service endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/sts.html) in the Amazon Web Services General Reference.<br>If you make an STS call to the global endpoint, the resulting session tokens might be valid in some Regions but not others. It depends on the version that is set in this operation. Version 1 tokens are valid only in Amazon Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and might affect systems where you temporarily store tokens. For information, see [Activating and deactivating STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the IAM User Guide.<br>To view the current session token version, see the `GlobalEndpointTokenVersion` entry in the response of the [GetAccountSummary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountSummary.html) operation.
- HTTP: `POST /` with `Action=SetSecurityTokenServicePreferences`
- CLI: `aws iam set-security-token-service-preferences`
- boto3: `set_security_token_service_preferences` (client `iam`)
- IAM actions: `iam:SetSecurityTokenServicePreferences`

Request (`SetSecurityTokenServicePreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalEndpointTokenVersion` | [globalEndpointTokenVersion](shapes-1.md#globalendpointtokenversion) | yes |  | The version of the global endpoint token. Version 1 tokens are valid only in Amazon Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and might affect systems where you temporarily store tokens.<br>For information, see [Activating and deactivating STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the IAM User Guide. |

Response: none

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `SetSecurityTokenServicePreferences`, lines 17735-17741 of the model file, verbatim): To delete an access key for an IAM user

```json
          {
            "title": "To delete an access key for an IAM user",
            "documentation": "The following command sets the STS global endpoint token to version 2. Version 2 tokens are valid in all Regions.",
            "input": {
              "GlobalEndpointTokenVersion": "v2Token"
            }
          }
```

### `SimulateCustomPolicy`

- Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations and Amazon Web Services resources to determine the policies' effective permissions. The policies are provided as strings.<br>The simulation does not perform the API operations; it only checks the authorization to determine if the simulated policies allow or deny the operations. You can simulate resources that don't exist in your account.<br>If you want to simulate existing policies that are attached to an IAM user, group, or role, use [SimulatePrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulatePrincipalPolicy.html) instead.<br>Context keys are variables that are maintained by Amazon Web Services and its services and which provide details about the context of an API query request. You can use the `Condition` element of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct simulation, use [GetContextKeysForCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForCustomPolicy.html).<br>If the output is long, you can use `MaxItems` and `Marker` parameters to paginate the results.<br>Note:<br>The IAM policy simulator evaluates statements in identity-based policies, service control policies (SCPs) including their condition keys and resource scoping, and the inputs that you provide during simulation. The policy simulator results can differ from your live Amazon Web Services environment. We recommend that you check your policies against your live Amazon Web Services environment after testing using the policy simulator to confirm that you have the desired results. For more information about using the policy simulator, see [Testing IAM policies with the IAM policy simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html)in the IAM User Guide.
- HTTP: `POST /` with `Action=SimulateCustomPolicy`
- CLI: `aws iam simulate-custom-policy`
- boto3: `simulate_custom_policy` (client `iam`)
- IAM actions: `iam:SimulateCustomPolicy`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EvaluationResults`, pageSize `MaxItems`

Request (`SimulateCustomPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyInputList` | list<string> | yes |  | A list of policy documents to include in the simulation. Each document is specified as a string containing the complete, valid JSON text of an IAM policy. Do not include any resource-based policies in this parameter. Any resource-based policy must be submitted with the `ResourcePolicy` parameter. The policies cannot be "scope-down" policies, such as you could include in a call to [GetFederationToken](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetFederationToken.html) or one of the [AssumeRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AssumeRole.html) API operations. In other words, do not use policies designed to restrict what a user can do while using the temporary credentials.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `PermissionsBoundaryPolicyInputList` | list<string> | no |  | The IAM permissions boundary policy to simulate. The permissions boundary sets the maximum permissions that an IAM entity can have. You can input only one permissions boundary when you pass a policy to this operation. For more information about permissions boundaries, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. The policy input is specified as a string that contains the complete, valid JSON text of a permissions boundary policy.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `OrderedOrganizationPolicyInputList` | list<[OrderedOrganizationPolicyType](shapes-1.md#orderedorganizationpolicytype)> | no | length 0..7 | An ordered list of service control policies (SCPs) to include in the simulation. Each element represents one level of an Organizations hierarchy, from the organization root to the account.<br>The simulator evaluates SCPs in the order that you provide, consistent with how Organizations enforces SCPs. The first element must represent the organization root, and the last element must represent the account. Any elements between them represent organizational units (OUs) in descending order.<br>Use this parameter to simulate the effect of an SCP hierarchy without calling [SimulatePrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulatePrincipalPolicy.html). |
| `ActionNames` | list<string> | yes |  | A list of names of API operations to evaluate in the simulation. Each operation is evaluated against each resource. Each operation must include the service identifier, such as `iam:CreateUser`. This operation does not support using wildcards (\*) in an action name. |
| `ResourceArns` | list<string> | no |  | A list of ARNs of Amazon Web Services resources to include in the simulation. If this parameter is not provided, then the value defaults to `*` (all resources). Each API in the `ActionNames` parameter is evaluated for each resource in this list. The simulation determines the access result (allowed or denied) of each combination and reports it in the response. You can simulate resources that don't exist in your account.<br>The simulation does not automatically retrieve policies for the specified resources. If you want to include a resource policy in the simulation, then you must include the policy as a string in the `ResourcePolicy` parameter.<br>If you include a `ResourcePolicy`, then it must be applicable to all of the resources included in the simulation or you receive an invalid input error.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>Note:<br>Simulation of resource-based policies isn't supported for IAM roles. |
| `ResourcePolicy` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A resource-based policy to include in the simulation provided as a string. Each resource in the simulation is treated as if it had this policy attached. You can include only one resource-based policy in a simulation.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`)<br>Note:<br>Simulation of resource-based policies isn't supported for IAM roles. |
| `ResourceOwner` | string | no | length 1..2048 | An ARN representing the Amazon Web Services account ID that specifies the owner of any simulated resource that does not identify its owner in the resource ARN. Examples of resource ARNs include an S3 bucket or object. If `ResourceOwner` is specified, it is also used as the account owner of any `ResourcePolicy` included in the simulation. If the `ResourceOwner` parameter is not specified, then the owner of the resources and the resource policy defaults to the account of the identity provided in `CallerArn`. This parameter is required only if you specify a resource-based policy and account that owns the resource is different from the account that owns the simulated calling user `CallerArn`.<br>The ARN for an account uses the following syntax: `arn:aws:iam::AWS-account-ID:root`. For example, to represent the account with the 112233445566 ID, use the following ARN: `arn:aws:iam::112233445566-ID:root`. |
| `CallerArn` | string | no | length 1..2048 | The ARN of the IAM user, group, or role that you want to use as the simulated caller of the API operations. `CallerArn` is required if you include a `ResourcePolicy` so that the policy's `Principal` element has a value to use in evaluating the policy.<br>You cannot specify the ARN of an assumed role, federated user, or a service principal. |
| `ContextEntries` | list<[ContextEntry](shapes-1.md#contextentry)> | no |  | A list of context keys and corresponding values for the simulation to use. Whenever a context key is evaluated in one of the simulated IAM permissions policies, the corresponding value is supplied. |
| `ResourceHandlingOption` | string | no | length 1..64 | Specifies the type of simulation to run. Different API operations that support resource-based policies require different combinations of resources. By specifying the type of simulation to run, you enable the policy simulator to enforce the presence of the required resources to ensure reliable simulation results. If your simulation does not match one of the following scenarios, then you can omit this parameter. The following list shows each of the supported scenario values and the resources that you must define to run the simulation.<br>Each of the Amazon EC2 scenarios requires that you specify instance, image, and security group resources. If your scenario includes an EBS volume, then you must specify that volume as a resource. If the Amazon EC2 scenario includes VPC, then you must supply the network interface resource. If it includes an IP subnet, then you must specify the subnet resource. For more information on the Amazon EC2 scenario options, see [Supported platforms](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-supported-platforms.html) in the Amazon EC2 User Guide.<br>- EC2-VPC-InstanceStore<br>instance, image, security group, network interface<br>- EC2-VPC-InstanceStore-Subnet<br>instance, image, security group, network interface, subnet<br>- EC2-VPC-EBS<br>instance, image, security group, network interface, volume<br>- EC2-VPC-EBS-Subnet<br>instance, image, security group, network interface, subnet, volume |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |

Response (`SimulatePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationResults` | list<[EvaluationResult](shapes-1.md#evaluationresult)> |  | The results of the simulation. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyEvaluationException`](shapes-1.md#policyevaluationexception)

### `SimulatePrincipalPolicy`

- Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon Web Services resources to determine the policies' effective permissions. The entity can be an IAM user, group, or role. If you specify a user, then the simulation also includes all of the policies that are attached to groups that the user belongs to. You can simulate resources that don't exist in your account.<br>You can optionally include a list of one or more additional policies specified as strings to include in the simulation. If you want to simulate only policies specified as strings, use [SimulateCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulateCustomPolicy.html) instead.<br>You can also optionally include one resource-based policy to be evaluated with each of the resources included in the simulation for IAM users only.<br>The simulation does not perform the API operations; it only checks the authorization to determine if the simulated policies allow or deny the operations.<br>For cross-account simulations, `EvalDecisionDetails` returns the decision for each policy type (identity-based policy, resource-based policy, and permissions boundary). This helps you identify which policy type is responsible for an allow or deny decision when policies span multiple accounts.<br>Note: This operation discloses information about the permissions granted to other users. If you do not want users to see other user's permissions, then consider allowing them to use [SimulateCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulateCustomPolicy.html) instead.<br>Context keys are variables maintained by Amazon Web Services and its services that provide details about the context of an API query request. You can use the `Condition` element of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct simulation, use [GetContextKeysForPrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForPrincipalPolicy.html).<br>If the output is long, you can use the `MaxItems` and `Marker` parameters to paginate the results.<br>Note:<br>The IAM policy simulator evaluates statements in identity-based policies, service control policies (SCPs) including their condition keys and resource scoping, and the inputs that you provide during simulation. The policy simulator results can differ from your live Amazon Web Services environment. We recommend that you check your policies against your live Amazon Web Services environment after testing using the policy simulator to confirm that you have the desired results. For more information about using the policy simulator, see [Testing IAM policies with the IAM policy simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html)in the IAM User Guide.
- HTTP: `POST /` with `Action=SimulatePrincipalPolicy`
- CLI: `aws iam simulate-principal-policy`
- boto3: `simulate_principal_policy` (client `iam`)
- IAM actions: `iam:SimulatePrincipalPolicy`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EvaluationResults`, pageSize `MaxItems`

Request (`SimulatePrincipalPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicySourceArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of a user, group, or role whose policies you want to include in the simulation. If you specify a user, group, or role, the simulation includes all policies that are associated with that entity. If you specify a user, the simulation also includes all policies that are attached to any groups the user belongs to.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `PolicyInputList` | list<string> | no |  | An optional list of additional policy documents to include in the simulation. Each document is specified as a string containing the complete, valid JSON text of an IAM policy.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `PermissionsBoundaryPolicyInputList` | list<string> | no |  | The IAM permissions boundary policy to simulate. The permissions boundary sets the maximum permissions that the entity can have. You can input only one permissions boundary when you pass a policy to this operation. An IAM entity can only have one permissions boundary in effect at a time. For example, if a permissions boundary is attached to an entity and you pass in a different permissions boundary policy using this parameter, then the new permissions boundary policy is used for the simulation. For more information about permissions boundaries, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. The policy input is specified as a string containing the complete, valid JSON text of a permissions boundary policy.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `PolicyExclusionList` | list<[PolicyIdentifier](shapes-1.md#policyidentifier)> | no | length 0..256 | A list of policies to exclude from the simulation. Use this parameter to test what the simulation result would be if a policy were removed, without changing which policies are actually attached to the principal identified by `PolicySourceArn`.<br>Each entry is a [PolicyIdentifier](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PolicyIdentifier.html) that identifies one or more policies to exclude by policy type, by Amazon Resource Name (ARN), or by the name of an inline policy and the entity it is attached to.<br>Syntactically invalid identifiers, such as malformed ARNs or wildcards in disallowed positions, cause the request to fail with an `InvalidInput` error. Syntactically valid identifiers that don't match any attached policy are ignored. Resource control policies (RCPs) are not supported in this release; identifiers that target RCPs are also ignored. |
| `ActionNames` | list<string> | yes |  | A list of names of API operations to evaluate in the simulation. Each operation is evaluated for each resource. Each operation must include the service identifier, such as `iam:CreateUser`. |
| `ResourceArns` | list<string> | no |  | A list of ARNs of Amazon Web Services resources to include in the simulation. If this parameter is not provided, then the value defaults to `*` (all resources). Each API in the `ActionNames` parameter is evaluated for each resource in this list. The simulation determines the access result (allowed or denied) of each combination and reports it in the response. You can simulate resources that don't exist in your account.<br>The simulation does not automatically retrieve policies for the specified resources. If you want to include a resource policy in the simulation, then you must include the policy as a string in the `ResourcePolicy` parameter.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>Note:<br>Simulation of resource-based policies isn't supported for IAM roles. |
| `ResourcePolicy` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A resource-based policy to include in the simulation provided as a string. Each resource in the simulation is treated as if it had this policy attached. You can include only one resource-based policy in a simulation.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`)<br>Note:<br>Simulation of resource-based policies isn't supported for IAM roles. |
| `ResourceOwner` | string | no | length 1..2048 | An Amazon Web Services account ID that specifies the owner of any simulated resource that does not identify its owner in the resource ARN. Examples of resource ARNs include an S3 bucket or object. If `ResourceOwner` is specified, it is also used as the account owner of any `ResourcePolicy` included in the simulation. If the `ResourceOwner` parameter is not specified, then the owner of the resources and the resource policy defaults to the account of the identity provided in `CallerArn`. This parameter is required only if you specify a resource-based policy and account that owns the resource is different from the account that owns the simulated calling user `CallerArn`. |
| `CallerArn` | string | no | length 1..2048 | The ARN of the IAM user, group, or role that you want to specify as the simulated caller of the API operations. If you do not specify a `CallerArn`, it defaults to the ARN of the user, group, or role that you specify in `PolicySourceArn`. If you include both a `PolicySourceArn` (for example, `arn:aws:iam::123456789012:user/David`) and a `CallerArn` (for example, `arn:aws:iam::123456789012:user/Bob`), the result is that you simulate calling the API operations as Bob, as if Bob had David's policies.<br>You can specify the ARN of an IAM user, group, or role. You cannot specify the ARN of an assumed role, federated user, or a service principal.<br>`CallerArn` is required if you include a `ResourcePolicy` and the `PolicySourceArn` is not the ARN for an IAM user, group, or role. This is required so that the resource-based policy's `Principal` element has a value to use in evaluating the policy.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ContextEntries` | list<[ContextEntry](shapes-1.md#contextentry)> | no |  | A list of context keys and corresponding values for the simulation to use. Whenever a context key is evaluated in one of the simulated IAM permissions policies, the corresponding value is supplied. |
| `ResourceHandlingOption` | string | no | length 1..64 | Specifies the type of simulation to run. Different API operations that support resource-based policies require different combinations of resources. By specifying the type of simulation to run, you enable the policy simulator to enforce the presence of the required resources to ensure reliable simulation results. If your simulation does not match one of the following scenarios, then you can omit this parameter. The following list shows each of the supported scenario values and the resources that you must define to run the simulation.<br>Each of the Amazon EC2 scenarios requires that you specify instance, image, and security group resources. If your scenario includes an EBS volume, then you must specify that volume as a resource. If the Amazon EC2 scenario includes VPC, then you must supply the network interface resource. If it includes an IP subnet, then you must specify the subnet resource. For more information on the Amazon EC2 scenario options, see [Supported platforms](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-supported-platforms.html) in the Amazon EC2 User Guide.<br>- EC2-VPC-InstanceStore<br>instance, image, security group, network interface<br>- EC2-VPC-InstanceStore-Subnet<br>instance, image, security group, network interface, subnet<br>- EC2-VPC-EBS<br>instance, image, security group, network interface, volume<br>- EC2-VPC-EBS-Subnet<br>instance, image, security group, network interface, subnet, volume |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |

Response (`SimulatePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationResults` | list<[EvaluationResult](shapes-1.md#evaluationresult)> |  | The results of the simulation. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PolicyEvaluationException`](shapes-1.md#policyevaluationexception)

### `TagInstanceProfile`

- Adds one or more tags to an IAM instance profile. If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>Each tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM instance profile that has a specified tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.
- HTTP: `POST /` with `Action=TagInstanceProfile`
- CLI: `aws iam tag-instance-profile`
- boto3: `tag_instance_profile` (client `iam`)
- IAM actions: `iam:TagInstanceProfile`

Request (`TagInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM instance profile to which you want to add tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the IAM instance profile. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagMFADevice`

- Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM virtual MFA device that has a specified tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.
- HTTP: `POST /` with `Action=TagMFADevice`
- CLI: `aws iam tag-mfa-device`
- boto3: `tag_mfa_device` (client `iam`)
- IAM actions: `iam:TagMFADevice`

Request (`TagMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The unique identifier for the IAM virtual MFA device to which you want to add tags. For virtual MFA devices, the serial number is the same as the ARN.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the IAM virtual MFA device. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagOpenIDConnectProvider`

- Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. For more information about these providers, see [About web identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html). If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to only an OIDC provider that has a specified tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.
- HTTP: `POST /` with `Action=TagOpenIDConnectProvider`
- CLI: `aws iam tag-open-id-connect-provider`
- boto3: `tag_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:TagOpenIDConnectProvider`

Request (`TagOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The ARN of the OIDC identity provider in IAM to which you want to add tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the OIDC identity provider in IAM. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagPolicy`

- Adds one or more tags to an IAM customer managed policy. If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM customer managed policy that has a specified tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.
- HTTP: `POST /` with `Action=TagPolicy`
- CLI: `aws iam tag-policy`
- boto3: `tag_policy` (client `iam`)
- IAM actions: `iam:TagPolicy`

Request (`TagPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The ARN of the IAM customer managed policy to which you want to add tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the IAM customer managed policy. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagRole`

- Adds one or more tags to an IAM role. The role can be a regular role or a service-linked role. If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM role that has a specified tag attached. You can also restrict access to only those resources that have a certain tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>- Cost allocation - Use tags to help track which individuals and teams are using which Amazon Web Services resources.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.<br>For more information about tagging, see [Tagging IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=TagRole`
- CLI: `aws iam tag-role`
- boto3: `tag_role` (client `iam`)
- IAM actions: `iam:TagRole`

Request (`TagRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM role to which you want to add tags.<br>This parameter accepts (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the IAM role. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `TagRole`, lines 20368-20384 of the model file, verbatim): To add a tag key and value to an IAM role

```json
          {
            "title": "To add a tag key and value to an IAM role",
            "documentation": "The following example shows how to add tags to an existing role.",
            "input": {
              "RoleName": "taggedrole",
              "Tags": [
                {
                  "Key": "Dept",
                  "Value": "Accounting"
                },
                {
                  "Key": "CostCenter",
                  "Value": "12345"
                }
              ]
            }
          }
```

### `TagSAMLProvider`

- Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. For more information about these providers, see [About SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html). If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only a SAML identity provider that has a specified tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.
- HTTP: `POST /` with `Action=TagSAMLProvider`
- CLI: `aws iam tag-saml-provider`
- boto3: `tag_saml_provider` (client `iam`)
- IAM actions: `iam:TagSAMLProvider`

Request (`TagSAMLProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLProviderArn` | string | yes | length 20..2048 | The ARN of the SAML identity provider in IAM to which you want to add tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the SAML identity provider in IAM. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagServerCertificate`

- Adds one or more tags to an IAM server certificate. If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>Note:<br>For certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information about IAM server certificates, [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only a server certificate that has a specified tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>- Cost allocation - Use tags to help track which individuals and teams are using which Amazon Web Services resources.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.
- HTTP: `POST /` with `Action=TagServerCertificate`
- CLI: `aws iam tag-server-certificate`
- boto3: `tag_server_certificate` (client `iam`)
- IAM actions: `iam:TagServerCertificate`

Request (`TagServerCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM server certificate to which you want to add tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the IAM server certificate. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `TagUser`

- Adds one or more tags to an IAM user. If a tag with the same key name already exists, then that tag is overwritten with the new value.<br>A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following:<br>- Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.<br>- Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to only an IAM requesting user that has a specified tag attached. You can also restrict access to only those resources that have a certain tag attached. For examples of policies that show how to use tags to control access, see [Control access using IAM tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the IAM User Guide.<br>- Cost allocation - Use tags to help track which individuals and teams are using which Amazon Web Services resources.<br>Note:<br>- If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>- Amazon Web Services always interprets the tag `Value` as a single string. If you need to store an array, you can store comma-separated values in the string. However, you must interpret the value in your code.<br>For more information about tagging, see [Tagging IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=TagUser`
- CLI: `aws iam tag-user`
- boto3: `tag_user` (client `iam`)
- IAM actions: `iam:TagUser`

Request (`TagUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user to which you want to add tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | The list of tags that you want to attach to the IAM user. Each tag consists of a key name and an associated value. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `TagUser`, lines 20562-20578 of the model file, verbatim): To add a tag key and value to an IAM user

```json
          {
            "title": "To add a tag key and value to an IAM user",
            "documentation": "The following example shows how to add tags to an existing user.",
            "input": {
              "UserName": "anika",
              "Tags": [
                {
                  "Key": "Dept",
                  "Value": "Accounting"
                },
                {
                  "Key": "CostCenter",
                  "Value": "12345"
                }
              ]
            }
          }
```

### `UntagInstanceProfile`

- Removes the specified tags from the IAM instance profile. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagInstanceProfile`
- CLI: `aws iam untag-instance-profile`
- boto3: `untag_instance_profile` (client `iam`)
- IAM actions: `iam:UntagInstanceProfile`

Request (`UntagInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM instance profile from which you want to remove tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified instance profile. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagMFADevice`

- Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagMFADevice`
- CLI: `aws iam untag-mfa-device`
- boto3: `untag_mfa_device` (client `iam`)
- IAM actions: `iam:UntagMFADevice`

Request (`UntagMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The unique identifier for the IAM virtual MFA device from which you want to remove tags. For virtual MFA devices, the serial number is the same as the ARN.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified instance profile. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagOpenIDConnectProvider`

- Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. For more information about OIDC providers, see [About web identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html). For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagOpenIDConnectProvider`
- CLI: `aws iam untag-open-id-connect-provider`
- boto3: `untag_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:UntagOpenIDConnectProvider`

Request (`UntagOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The ARN of the OIDC provider in IAM from which you want to remove tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified OIDC provider. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagPolicy`

- Removes the specified tags from the customer managed policy. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagPolicy`
- CLI: `aws iam untag-policy`
- boto3: `untag_policy` (client `iam`)
- IAM actions: `iam:UntagPolicy`

Request (`UntagPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The ARN of the IAM customer managed policy from which you want to remove tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified policy. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagRole`

- Removes the specified tags from the role. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagRole`
- CLI: `aws iam untag-role`
- boto3: `untag_role` (client `iam`)
- IAM actions: `iam:UntagRole`

Request (`UntagRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM role from which you want to remove tags.<br>This parameter accepts (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified role. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UntagRole`, lines 18893-18902 of the model file, verbatim): To remove a tag from an IAM role

```json
          {
            "title": "To remove a tag from an IAM role",
            "documentation": "The following example shows how to remove a tag with the key 'Dept' from a role named 'taggedrole'.",
            "input": {
              "RoleName": "taggedrole",
              "TagKeys": [
                "Dept"
              ]
            }
          }
```

### `UntagSAMLProvider`

- Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in IAM. For more information about these providers, see [About web identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html). For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagSAMLProvider`
- CLI: `aws iam untag-saml-provider`
- boto3: `untag_saml_provider` (client `iam`)
- IAM actions: `iam:UntagSAMLProvider`

Request (`UntagSAMLProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLProviderArn` | string | yes | length 20..2048 | The ARN of the SAML identity provider in IAM from which you want to remove tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified SAML identity provider. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagServerCertificate`

- Removes the specified tags from the IAM server certificate. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>For certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information about IAM server certificates, [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagServerCertificate`
- CLI: `aws iam untag-server-certificate`
- boto3: `untag_server_certificate` (client `iam`)
- IAM actions: `iam:UntagServerCertificate`

Request (`UntagServerCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM server certificate from which you want to remove tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified IAM server certificate. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UntagUser`

- Removes the specified tags from the user. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UntagUser`
- CLI: `aws iam untag-user`
- boto3: `untag_user` (client `iam`)
- IAM actions: `iam:UntagUser`

Request (`UntagUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user from which you want to remove tags.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `TagKeys` | list<string> | yes | length 0..50 | A list of key names as a simple array of strings. The tags with matching keys are removed from the specified user. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UntagUser`, lines 19046-19055 of the model file, verbatim): To remove a tag from an IAM user

```json
          {
            "title": "To remove a tag from an IAM user",
            "documentation": "The following example shows how to remove tags that are attached to a user named 'anika'.",
            "input": {
              "UserName": "anika",
              "TagKeys": [
                "Dept"
              ]
            }
          }
```

### `UpdateAccessKey`

- Changes the status of the specified access key from Active to Inactive, or vice versa. This operation can be used to disable a user's key as part of a key rotation workflow.<br>If the `UserName` is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary access key is used, then `UserName` is required. If a long-term key is assigned to the user, then `UserName` is not required. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.<br>For information about rotating keys, see [Managing keys and certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/ManagingCredentials.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UpdateAccessKey`
- CLI: `aws iam update-access-key`
- boto3: `update_access_key` (client `iam`)
- IAM actions: `iam:UpdateAccessKey`

Request (`UpdateAccessKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user whose key you want to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `AccessKeyId` | string | yes | length 16..128; pattern `^[\w]+$` | The access key ID of the secret access key you want to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status you want to assign to the secret access key. `Active` means that the key can be used for programmatic calls to Amazon Web Services, while `Inactive` means that the key cannot be used. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateAccessKey`, lines 19106-19114 of the model file, verbatim): To activate or deactivate an access key for an IAM user

```json
          {
            "title": "To activate or deactivate an access key for an IAM user",
            "documentation": "The following command deactivates the specified access key (access key ID and secret access key) for the IAM user named Bob.",
            "input": {
              "UserName": "Bob",
              "Status": "Inactive",
              "AccessKeyId": "AKIAIOSFODNN7EXAMPLE"
            }
          }
```

### `UpdateAccountPasswordPolicy`

- Updates the password policy settings for the Amazon Web Services account.<br>Note:<br>This operation does not support partial updates. No parameters are required, but if you do not specify a parameter, that parameter's value reverts to its default value. See the Request Parameters section for each parameter's default value. Also note that some parameters do not allow the default parameter to be explicitly set. Instead, to invoke the default value, do not include that parameter when you invoke the operation.<br>For more information about using a password policy, see [Managing an IAM password policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_ManagingPasswordPolicies.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UpdateAccountPasswordPolicy`
- CLI: `aws iam update-account-password-policy`
- boto3: `update_account_password_policy` (client `iam`)
- IAM actions: `iam:UpdateAccountPasswordPolicy`

Request (`UpdateAccountPasswordPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumPasswordLength` | integer | no | range 6..128 | The minimum number of characters allowed in an IAM user password.<br>If you do not specify a value for this parameter, then the operation uses the default value of `6`. |
| `RequireSymbols` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one of the following non-alphanumeric characters:<br>! @ # $ % ^ & \* ( ) \_ + - = [ ] { } \| '<br>If you do not specify a value for this parameter, then the operation uses the default value of `false`. The result is that passwords do not require at least one symbol character. |
| `RequireNumbers` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one numeric character (0 to 9).<br>If you do not specify a value for this parameter, then the operation uses the default value of `false`. The result is that passwords do not require at least one numeric character. |
| `RequireUppercaseCharacters` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one uppercase character from the ISO basic Latin alphabet (A to Z).<br>If you do not specify a value for this parameter, then the operation uses the default value of `false`. The result is that passwords do not require at least one uppercase character. |
| `RequireLowercaseCharacters` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one lowercase character from the ISO basic Latin alphabet (a to z).<br>If you do not specify a value for this parameter, then the operation uses the default value of `false`. The result is that passwords do not require at least one lowercase character. |
| `AllowUsersToChangePassword` | boolean | no | model default `false` | Allows all IAM users in your account to use the Amazon Web Services Management Console to change their own passwords. For more information, see [Permitting IAM users to change their own passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_enable-user-change.html) in the IAM User Guide.<br>If you do not specify a value for this parameter, then the operation uses the default value of `false`. The result is that IAM users in the account do not automatically have permissions to change their own password. |
| `MaxPasswordAge` | integer | no | range 1..1095 | The number of days that an IAM user password is valid.<br>If you do not specify a value for this parameter, then the operation uses the default value of `0`. The result is that IAM user passwords never expire. |
| `PasswordReusePrevention` | integer | no | range 1..24 | Specifies the number of previous passwords that IAM users are prevented from reusing.<br>If you do not specify a value for this parameter, then the operation uses the default value of `0`. The result is that IAM users are not prevented from reusing previous passwords. |
| `HardExpiry` | boolean | no |  | Prevents IAM users who are accessing the account via the Amazon Web Services Management Console from setting a new console password after their password has expired. The IAM user cannot access the console until an administrator resets the password.<br>If you do not specify a value for this parameter, then the operation uses the default value of `false`. The result is that IAM users can change their passwords after they expire and continue to sign in as the user.<br>Note:<br>In the Amazon Web Services Management Console, the custom password policy option Allow users to change their own password gives IAM users permissions to `iam:ChangePassword` for only their user and to the `iam:GetAccountPasswordPolicy` action. This option does not attach a permissions policy to each user, rather the permissions are applied at the account-level for all users by IAM. IAM users with `iam:ChangePassword` permission and active access keys can reset their own expired console password using the CLI or API. |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateAccountPasswordPolicy`, lines 19171-19178 of the model file, verbatim): To set or change the current account password policy

```json
          {
            "title": "To set or change the current account password policy",
            "documentation": "The following command sets the password policy to require a minimum length of eight characters and to require one or more numbers in the password:",
            "input": {
              "MinimumPasswordLength": 8,
              "RequireNumbers": true
            }
          }
```

### `UpdateAssumeRolePolicy`

- Updates the policy that grants an IAM entity permission to assume a role. This is typically referred to as the "role trust policy". For more information about roles, see [Using roles to delegate permissions and federate identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/roles-toplevel.html).
- HTTP: `POST /` with `Action=UpdateAssumeRolePolicy`
- CLI: `aws iam update-assume-role-policy`
- boto3: `update_assume_role_policy` (client `iam`)
- IAM actions: `iam:UpdateAssumeRolePolicy`

Request (`UpdateAssumeRolePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to update with the new policy.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy that grants an entity permission to assume the role.<br>You must provide policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `UpdateAssumeRolePolicy`, lines 19277-19284 of the model file, verbatim): To update the trust policy for an IAM role

```json
          {
            "title": "To update the trust policy for an IAM role",
            "documentation": "The following command updates the role trust policy for the role named Test-Role:",
            "input": {
              "PolicyDocument": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"Service\":[\"ec2.amazonaws.com\"]},\"Action\":[\"sts:AssumeRole\"]}]}",
              "RoleName": "S3AccessForEC2Instances"
            }
          }
```

### `UpdateDelegationRequest`

- Updates an existing delegation request with additional information. When the delegation request is updated, it reaches the `PENDING_APPROVAL` state.<br>Once a delegation request has an owner, that owner gets a default permission to update the delegation request. For more details, see [Managing Permissions for Delegation Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html#temporary-delegation-managing-permissions).
- HTTP: `POST /` with `Action=UpdateDelegationRequest`
- CLI: `aws iam update-delegation-request`
- boto3: `update_delegation_request` (client `iam`)
- IAM actions: `iam:UpdateDelegationRequest`

Request (`UpdateDelegationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | yes | length 16..128; pattern `^[\w-]+$` | The unique identifier of the delegation request to update. |
| `Notes` | string | no | length 0..500; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | Additional notes or comments to add to the delegation request. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UpdateGroup`

- Updates the name and/or the path of the specified IAM group.<br>Important:<br>You should understand the implications of changing a group's path or name. For more information, see [Renaming users and groups](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_WorkingWithGroupsAndUsers.html) in the IAM User Guide.<br>Note:<br>The person making the request (the principal), must have permission to change the role group with the old name and the new name. For example, to change the group named `Managers` to `MGRs`, the principal must have a policy that allows them to update both groups. If the principal has permission to update the `Managers` group, but not the `MGRs` group, then the update fails. For more information about permissions, see [Access management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html).
- HTTP: `POST /` with `Action=UpdateGroup`
- CLI: `aws iam update-group`
- boto3: `update_group` (client `iam`)
- IAM actions: `iam:UpdateGroup`

Request (`UpdateGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | Name of the IAM group to update. If you're changing the name of the group, this is the original name.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `NewPath` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | New path for the IAM group. Only include this if changing the group's path.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `NewGroupName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | New name for the IAM group. Only include this if changing the group's name.<br>IAM user, group, role, and policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource". |

Response: none

Errors: [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateGroup`, lines 19382-19389 of the model file, verbatim): To rename an IAM group

```json
          {
            "title": "To rename an IAM group",
            "documentation": "The following command changes the name of the IAM group Test to Test-1.",
            "input": {
              "GroupName": "Test",
              "NewGroupName": "Test-1"
            }
          }
```

### `UpdateLoginProfile`

- Changes the password or the maximum sign-in session duration for the specified IAM user. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change the password for any IAM user. Use [ChangePassword](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ChangePassword.html) to change your own password in the My Security Credentials page in the Amazon Web Services Management Console.<br>For more information about modifying passwords, see [Managing passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_ManagingLogins.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UpdateLoginProfile`
- CLI: `aws iam update-login-profile`
- boto3: `update_login_profile` (client `iam`)
- IAM actions: `iam:UpdateLoginProfile`

Request (`UpdateLoginProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user whose password you want to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Password` | string | no | length 1..128; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | The new password for the specified IAM user.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`)<br>However, the format can be further restricted by the account administrator by setting a password policy on the Amazon Web Services account. For more information, see [UpdateAccountPasswordPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateAccountPasswordPolicy.html). |
| `PasswordResetRequired` | boolean | no |  | Allows this new password to be used only once by requiring the specified IAM user to set a new password on next sign-in. |
| `MaxSigninSessionDuration` | integer | no | range 3600..7776000 | The maximum duration (in seconds) of an Amazon Web Services Sign-In session for the specified IAM user. This setting can have a value from 1 hour (3600 seconds) to 90 days (7776000 seconds), inclusive, and replaces any value currently configured for the user.<br>If you omit both this parameter and `ResetMaxSigninSessionDuration`, the current setting is unchanged. You cannot specify this parameter and set `ResetMaxSigninSessionDuration` to `true` in the same request. If you update only the sign-in session duration, the user's password and `PasswordResetRequired` setting do not change.<br>Changes to this setting apply to new sign-in sessions. Sessions that are already established are not affected.<br>Note:<br>This setting is not supported for the root user. |
| `ResetMaxSigninSessionDuration` | boolean | no |  | Specifies whether to clear the maximum sign-in session duration for the specified IAM user. Set this value to `true` to return the setting to its unset state, so that the existing sign-in session behavior applies. When the setting is unset, the user's `MaxSigninSessionDuration` is omitted from responses.<br>If you set this value to `false` or omit it, the current setting is not cleared. You cannot set this value to `true` and specify `MaxSigninSessionDuration` in the same request. Clearing a setting that is already unset has no effect. |

Response: none

Errors: [`EntityTemporarilyUnmodifiableException`](shapes-1.md#entitytemporarilyunmodifiableexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PasswordPolicyViolationException`](shapes-1.md#passwordpolicyviolationexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UpdateOpenIDConnectProvider`

- Updates the configuration of an existing IAM OpenID Connect (OIDC) identity provider resource object. Use this operation to set, change, or remove the trusted identity propagation context provider, and to associate or disassociate an IAM Identity Center instance with the provider.<br>Note:<br>This operation does not update the OIDC provider's server certificate thumbprints. Thumbprints are managed only by the [UpdateOpenIDConnectProviderThumbprint](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateOpenIDConnectProviderThumbprint.html) operation. To change a provider's thumbprints, call that operation instead.<br>To remove a configuration rather than replace it, use the `RemoveContextProvider` and `RemoveIdentityCenterInstance` parameters. For each configuration, provide either the new value or the corresponding `Remove` flag in a single request, but not both. For example, specifying both `ContextProvider` and `RemoveContextProvider` in the same request is not allowed.<br>A single request can change either the context provider or the IAM Identity Center association, but not both. To change both, make separate `UpdateOpenIDConnectProvider` requests. To remove the context provider, first remove the IAM Identity Center association in a separate request.<br>To control who can configure trusted identity propagation on an OIDC provider, use the [iam:EnableIdentityPropagation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityPropagation), [iam:EnableIdentityCenterAssociation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityCenterAssociation), [iam:ResourceIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityProviderIssuers), [iam:RequestIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityCenterInstanceArn), and [iam:ResourceIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityCenterInstanceArn) condition keys in IAM policies. The `Request` keys contain the values in the request. The `Resource` keys contain the values stored on the provider.
- HTTP: `POST /` with `Action=UpdateOpenIDConnectProvider`
- CLI: `aws iam update-open-id-connect-provider`
- boto3: `update_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:UpdateOpenIDConnectProvider`

Request (`UpdateOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM OIDC provider resource object to update. You can get a list of OIDC provider resource ARNs by using the [ListOpenIDConnectProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html) operation.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ContextProvider` | [ContextProvider](shapes-1.md#contextprovider) | no |  | The trusted identity propagation context provider configuration to set on the OIDC provider. This configuration defines the subject mapping and the source-to-target key mappings that are used when trusted context is injected. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html).<br>To remove the existing context provider instead of replacing it, use `RemoveContextProvider`. Do not specify both `ContextProvider` and `RemoveContextProvider` in the same request. |
| `IdentityCenterInstanceArn` | string | no | length 1..1224 | The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the OIDC provider.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference.<br>To disassociate the currently associated instance instead of changing it, use `RemoveIdentityCenterInstance`. Do not specify both `IdentityCenterInstanceArn` and `RemoveIdentityCenterInstance` in the same request. |
| `RemoveContextProvider` | boolean | no | model default `false` | Specifies whether to remove the existing context provider configuration from the OIDC provider. Set this value to `true` to remove the context provider.<br>This parameter is mutually exclusive with `ContextProvider`. In a single request, specify either a new `ContextProvider` value or `RemoveContextProvider`, but not both. |
| `RemoveIdentityCenterInstance` | boolean | no | model default `false` | Specifies whether to disassociate the IAM Identity Center instance from the OIDC provider. Set this value to `true` to remove the association.<br>This parameter is mutually exclusive with `IdentityCenterInstanceArn`. In a single request, specify either a new `IdentityCenterInstanceArn` value or `RemoveIdentityCenterInstance`, but not both. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateOpenIDConnectProvider`, lines 19526-19543 of the model file, verbatim): To set the context provider for an OIDC provider

```json
          {
            "title": "To set the context provider for an OIDC provider",
            "documentation": "The following example sets a trusted identity propagation context provider on an existing OIDC provider. The context provider uses the sub claim as the subject and maps the department claim to a trusted context key.",
            "input": {
              "OpenIDConnectProviderArn": "arn:aws:iam::123456789012:oidc-provider/server.example.com",
              "ContextProvider": {
                "SubjectSourceKey": "sub",
                "SubjectTypeValue": "user",
                "KeyDefinitionList": [
                  {
                    "SourceKey": "department",
                    "TargetKey": "department"
                  }
                ]
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateOpenIDConnectProvider`, lines 19544-19552 of the model file, verbatim): To associate an IAM Identity Center instance with an OIDC provider

```json
          {
            "title": "To associate an IAM Identity Center instance with an OIDC provider",
            "documentation": "The following example associates an IAM Identity Center instance with an existing OIDC provider.",
            "input": {
              "OpenIDConnectProviderArn": "arn:aws:iam::123456789012:oidc-provider/server.example.com",
              "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
            },
            "output": {}
          }
```

### `UpdateOpenIDConnectProviderThumbprint`

- Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC) provider resource object with a new list of thumbprints.<br>The list that you pass with this operation completely replaces the existing list of thumbprints. (The lists are not merged.)<br>Typically, you need to update a thumbprint only when the identity provider certificate changes, which occurs rarely. However, if the provider's certificate does change, any attempt to assume an IAM role that specifies the OIDC provider as a principal fails until the certificate thumbprint is updated.<br>Note:<br>Amazon Web Services secures communication with OIDC identity providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration.<br>Note:<br>Trust for the OIDC provider is derived from the provider certificate and is validated by the thumbprint. Therefore, it is best to limit access to the `UpdateOpenIDConnectProviderThumbprint` operation to highly privileged users.
- HTTP: `POST /` with `Action=UpdateOpenIDConnectProviderThumbprint`
- CLI: `aws iam update-open-id-connect-provider-thumbprint`
- boto3: `update_open_id_connect_provider_thumbprint` (client `iam`)
- IAM actions: `iam:UpdateOpenIDConnectProviderThumbprint`

Request (`UpdateOpenIDConnectProviderThumbprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM OIDC provider resource object for which you want to update the thumbprint. You can get a list of OIDC provider ARNs by using the [ListOpenIDConnectProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html) operation.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ThumbprintList` | list<string> | yes |  | A list of certificate thumbprints that are associated with the specified IAM OpenID Connect provider. For more information, see [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html). |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UpdateRole`

- Updates the description, maximum session duration, or maximum sign-in session duration of a role. You cannot change the maximum sign-in session duration of a service-linked role.
- HTTP: `POST /` with `Action=UpdateRole`
- CLI: `aws iam update-role`
- boto3: `update_role` (client `iam`)
- IAM actions: `iam:UpdateRole`

Request (`UpdateRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role that you want to modify. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The new description that you want to apply to the specified role. |
| `MaxSessionDuration` | integer | no | range 3600..43200 | The maximum session duration (in seconds) that you want to set for the specified role. If you do not specify a value for this setting, the default value of one hour is applied. This setting can have a value from 1 hour to 12 hours.<br>Anyone who assumes the role from the CLI or API can use the `DurationSeconds` API parameter or the `duration-seconds` CLI parameter to request a longer session. The `MaxSessionDuration` setting determines the maximum duration that can be requested using the `DurationSeconds` parameter. If users don't specify a value for the `DurationSeconds` parameter, their security credentials are valid for one hour by default. This applies when you use the `AssumeRole*` API operations or the `assume-role*` CLI operations but does not apply when you use those operations to create a console URL. For more information, see [Using IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html) in the IAM User Guide.<br>Note:<br>IAM role credentials provided by Amazon EC2 instances assigned to the role are not subject to the specified maximum session duration. |
| `MaxSigninSessionDuration` | integer | no | range 3600..7776000 | The maximum duration (in seconds) of an Amazon Web Services Sign-In session for users who sign in with the specified role. This setting can have a value from 1 hour (3600 seconds) to 90 days (7776000 seconds), inclusive, and replaces any value currently configured for the role. This setting is independent of `MaxSessionDuration`.<br>If you omit both this parameter and `ResetMaxSigninSessionDuration`, the current setting is unchanged. You cannot specify this parameter and set `ResetMaxSigninSessionDuration` to `true` in the same request.<br>Changes to this setting apply to new sign-in sessions. Sessions that are already established are not affected.<br>Note:<br>You cannot set this value on a service-linked role. |
| `ResetMaxSigninSessionDuration` | boolean | no |  | Specifies whether to clear the role's maximum sign-in session duration. Set this value to `true` to return the setting to its unset state, so that the existing sign-in session behavior applies. When the setting is unset, the role's `MaxSigninSessionDuration` is omitted from responses.<br>If you set this value to `false` or omit it, the current setting is not cleared. You cannot set this value to `true` and specify `MaxSigninSessionDuration` in the same request. Clearing a setting that is already unset has no effect.<br>Note:<br>You cannot reset this value on a service-linked role. |

Response (`UpdateRoleResponse`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

### `UpdateRoleDescription`

- Use [UpdateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateRole.html) instead.<br>Modifies only the description of a role. This operation performs the same function as the `Description` parameter in the `UpdateRole` operation.
- HTTP: `POST /` with `Action=UpdateRoleDescription`
- CLI: `aws iam update-role-description`
- boto3: `update_role_description` (client `iam`)
- IAM actions: `iam:UpdateRoleDescription`

Request (`UpdateRoleDescriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role that you want to modify. |
| `Description` | string | yes | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The new description that you want to apply to the specified role. |

Response (`UpdateRoleDescriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Role` | [Role](shapes-1.md#role) |  | A structure that contains details about the modified role. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

### `UpdateSAMLProvider`

- Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. To rotate private keys, add your new private key and then remove the old key in a separate request.<br>You can also use this operation to set, change, or remove the trusted identity propagation context provider, and to associate or disassociate an IAM Identity Center instance with the provider. To remove a configuration rather than replace it, use the `RemoveContextProvider` and `RemoveIdentityCenterInstance` parameters. For each configuration, provide either the new value or the corresponding `Remove` flag in a single request, but not both.<br>A single request can change either the context provider or the provider metadata, but not both. Provider metadata includes the SAML metadata document, assertion encryption mode, private keys, and IAM Identity Center association. To change both, make separate `UpdateSAMLProvider` requests. To remove the context provider, first remove the IAM Identity Center association in a separate request.<br>To control who can configure trusted identity propagation on a SAML provider, use the [iam:EnableIdentityPropagation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityPropagation), [iam:EnableIdentityCenterAssociation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityCenterAssociation), [iam:RequestIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityProviderIssuers), [iam:ResourceIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityProviderIssuers), [iam:RequestIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityCenterInstanceArn), and [iam:ResourceIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityCenterInstanceArn) condition keys in IAM policies. The `Request` keys contain the values in the request. The `Resource` keys contain the values stored on the provider.
- HTTP: `POST /` with `Action=UpdateSAMLProvider`
- CLI: `aws iam update-saml-provider`
- boto3: `update_saml_provider` (client `iam`)
- IAM actions: `iam:UpdateSAMLProvider`

Request (`UpdateSAMLProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLMetadataDocument` | string | no | length 1000..10000000 | An XML document generated by an identity provider (IdP) that supports SAML 2.0. The document includes the issuer's name, expiration information, and keys that can be used to validate the SAML authentication response (assertions) that are received from the IdP. You must generate the metadata document using the identity management software that is used as your IdP. |
| `SAMLProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the SAML provider to update.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `AssertionEncryptionMode` | [assertionEncryptionModeType](shapes-1.md#assertionencryptionmodetype) | no |  | Specifies the encryption setting for the SAML provider. |
| `AddPrivateKey` | string | no | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | Specifies the new private key from your external identity provider. The private key must be a .pem file that uses AES-GCM or AES-CBC encryption algorithm to decrypt SAML assertions. |
| `RemovePrivateKey` | string | no | length 22..64; pattern `^[A-Z0-9]+$` | The Key ID of the private key to remove. |
| `ContextProvider` | [ContextProvider](shapes-1.md#contextprovider) | no |  | The trusted identity propagation context provider configuration to associate with the SAML provider. This replaces the existing context provider configuration. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html). |
| `IdentityCenterInstanceArn` | string | no | length 1..1224 | The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the SAML provider.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference. |
| `RemoveContextProvider` | boolean | no | model default `false` | Specifies whether to remove the existing trusted identity propagation context provider configuration from the SAML provider. When set to `true`, the context provider is removed. This parameter is mutually exclusive with `ContextProvider`. |
| `RemoveIdentityCenterInstance` | boolean | no | model default `false` | Specifies whether to disassociate the IAM Identity Center instance from the SAML provider. When set to `true`, the instance is disassociated. This parameter is mutually exclusive with `IdentityCenterInstanceArn`. |

Response (`UpdateSAMLProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SAMLProviderArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the SAML provider that was updated. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateSAMLProvider`, lines 19804-19823 of the model file, verbatim): To set the context provider for a SAML provider

```json
          {
            "title": "To set the context provider for a SAML provider",
            "documentation": "The following example sets a trusted identity propagation context provider on an existing SAML provider. The context provider uses the email attribute as the subject and maps the department attribute to a trusted context key.",
            "input": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity",
              "ContextProvider": {
                "SubjectSourceKey": "email",
                "SubjectTypeValue": "user",
                "KeyDefinitionList": [
                  {
                    "SourceKey": "department",
                    "TargetKey": "department"
                  }
                ]
              }
            },
            "output": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateSAMLProvider`, lines 19824-19834 of the model file, verbatim): To associate an IAM Identity Center instance with a SAML provider

```json
          {
            "title": "To associate an IAM Identity Center instance with a SAML provider",
            "documentation": "The following example associates an IAM Identity Center instance with an existing SAML provider.",
            "input": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity",
              "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
            },
            "output": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity"
            }
          }
```

### `UpdateSSHPublicKey`

- Sets the status of an IAM user's SSH public key to active or inactive. SSH public keys that are inactive cannot be used for authentication. This operation can be used to disable a user's SSH public key as part of a key rotation work flow.<br>The SSH public key affected by this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see [Set up CodeCommit for SSH connections](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-credentials-ssh.html) in the CodeCommit User Guide.
- HTTP: `POST /` with `Action=UpdateSSHPublicKey`
- CLI: `aws iam update-ssh-public-key`
- boto3: `update_ssh_public_key` (client `iam`)
- IAM actions: `iam:UpdateSSHPublicKey`

Request (`UpdateSSHPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the SSH public key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SSHPublicKeyId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the SSH public key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status to assign to the SSH public key. `Active` means that the key can be used for authentication with an CodeCommit repository. `Inactive` means that the key cannot be used. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `UpdateServerCertificate`

- Updates the name and/or the path of the specified server certificate stored in IAM.<br>For more information about working with server certificates, see [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide. This topic also includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.<br>Important:<br>You should understand the implications of changing a server certificate's path or name. For more information, see [Renaming a server certificate](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs_manage.html#RenamingServerCerts) in the IAM User Guide.<br>Note:<br>The person making the request (the principal), must have permission to change the server certificate with the old name and the new name. For example, to change the certificate named `ProductionCert` to `ProdCert`, the principal must have a policy that allows them to update both certificates. If the principal has permission to update the `ProductionCert` group, but not the `ProdCert` certificate, then the update fails. For more information about permissions, see [Access management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UpdateServerCertificate`
- CLI: `aws iam update-server-certificate`
- boto3: `update_server_certificate` (client `iam`)
- IAM actions: `iam:UpdateServerCertificate`

Request (`UpdateServerCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the server certificate that you want to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `NewPath` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The new path for the server certificate. Include this only if you are updating the server certificate's path.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `NewServerCertificateName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The new name for the server certificate. Include this only if you are updating the server certificate's name. The name of the certificate cannot contain any spaces.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UpdateServiceSpecificCredential`

- Sets the status of a service-specific credential to `Active` or `Inactive`. Service-specific credentials that are inactive cannot be used for authentication to the service. This operation can be used to disable a user's service-specific credential as part of a credential rotation work flow.
- HTTP: `POST /` with `Action=UpdateServiceSpecificCredential`
- CLI: `aws iam update-service-specific-credential`
- boto3: `update_service_specific_credential` (client `iam`)
- IAM actions: `iam:UpdateServiceSpecificCredential`

Request (`UpdateServiceSpecificCredentialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the service-specific credential. If you do not specify this value, then the operation assumes the user whose credentials are used to call the operation.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `ServiceSpecificCredentialId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier of the service-specific credential.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status to be assigned to the service-specific credential. |

Response: none

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `UpdateSigningCertificate`

- Changes the status of the specified user signing certificate from active to disabled, or vice versa. This operation can be used to disable an IAM user's signing certificate as part of a certificate rotation work flow.<br>If the `UserName` field is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.
- HTTP: `POST /` with `Action=UpdateSigningCertificate`
- CLI: `aws iam update-signing-certificate`
- boto3: `update_signing_certificate` (client `iam`)
- IAM actions: `iam:UpdateSigningCertificate`

Request (`UpdateSigningCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user the signing certificate belongs to.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `CertificateId` | string | yes | length 24..128; pattern `^[\w]+$` | The ID of the signing certificate you want to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status you want to assign to the certificate. `Active` means that the certificate can be used for programmatic calls to Amazon Web Services `Inactive` means that the certificate cannot be used. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateSigningCertificate`, lines 20090-20098 of the model file, verbatim): To change the active status of a signing certificate for an IAM user

```json
          {
            "title": "To change the active status of a signing certificate for an IAM user",
            "documentation": "The following command changes the status of a signing certificate for a user named Bob to Inactive.",
            "input": {
              "UserName": "Bob",
              "CertificateId": "TA7SMP42TDN5Z26OBPJE7EXAMPLE",
              "Status": "Inactive"
            }
          }
```

### `UpdateUser`

- Updates the name and/or the path of the specified IAM user.<br>Important:<br>You should understand the implications of changing an IAM user's path or name. For more information, see [Renaming an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_manage.html#id_users_renaming) and [Renaming an IAM group](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_rename.html) in the IAM User Guide.<br>Note:<br>To change a user name, the requester must have appropriate permissions on both the source object and the target object. For example, to change Bob to Robert, the entity making the request must have permission on Bob and Robert, or must have permission on all (\*). For more information about permissions, see [Permissions and policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/PermissionsAndPolicies.html).
- HTTP: `POST /` with `Action=UpdateUser`
- CLI: `aws iam update-user`
- boto3: `update_user` (client `iam`)
- IAM actions: `iam:UpdateUser`

Request (`UpdateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | Name of the user to update. If you're changing the name of the user, this is the original user name.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `NewPath` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | New path for the IAM user. Include this parameter only if you're changing the user's path.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `NewUserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | New name for the user. Include this parameter only if you're changing the user's name.<br>IAM user, group, role, and policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource". |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityTemporarilyUnmodifiableException`](shapes-1.md#entitytemporarilyunmodifiableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UpdateUser`, lines 20161-20168 of the model file, verbatim): To change an IAM user's name

```json
          {
            "title": "To change an IAM user's name",
            "documentation": "The following command changes the name of the IAM user Bob to Robert. It does not change the user's path.",
            "input": {
              "UserName": "Bob",
              "NewUserName": "Robert"
            }
          }
```

### `UploadSSHPublicKey`

- Uploads an SSH public key and associates it with the specified IAM user.<br>The SSH public key uploaded by this operation can be used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see [Set up CodeCommit for SSH connections](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-credentials-ssh.html) in the CodeCommit User Guide.
- HTTP: `POST /` with `Action=UploadSSHPublicKey`
- CLI: `aws iam upload-ssh-public-key`
- boto3: `upload_ssh_public_key` (client `iam`)
- IAM actions: `iam:UploadSSHPublicKey`

Request (`UploadSSHPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user to associate the SSH public key with.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SSHPublicKeyBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The SSH public key. The public key must be encoded in ssh-rsa format or PEM format. The minimum bit-length of the public key is 2048 bits. For example, you can generate a 2048-bit key, and the resulting PEM file is 1679 bytes long.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response (`UploadSSHPublicKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SSHPublicKey` | [SSHPublicKey](shapes-1.md#sshpublickey) |  | Contains information about the SSH public key. |

Errors: [`DuplicateSSHPublicKeyException`](shapes-1.md#duplicatesshpublickeyexception), [`InvalidPublicKeyException`](shapes-1.md#invalidpublickeyexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`UnrecognizedPublicKeyEncodingException`](shapes-1.md#unrecognizedpublickeyencodingexception)

### `UploadServerCertificate`

- Uploads a server certificate entity for the Amazon Web Services account. The server certificate entity includes a public key certificate, a private key, and an optional certificate chain, which should all be PEM-encoded.<br>We recommend that you use [Certificate Manager](https://docs.aws.amazon.com/acm/) to provision, manage, and deploy your server certificates. With ACM you can request a certificate, deploy it to Amazon Web Services resources, and let ACM handle certificate renewals for you. Certificates provided by ACM are free. For more information about using ACM, see the [Certificate Manager User Guide](https://docs.aws.amazon.com/acm/latest/userguide/).<br>For more information about working with server certificates, see [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide. This topic includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.<br>For information about the number of server certificates you can upload, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.<br>Note:<br>Because the body of the public key certificate, private key, and the certificate chain can be large, you should use POST rather than GET when calling `UploadServerCertificate`. For information about setting up signatures and authorization through the API, see [Signing Amazon Web Services API requests](https://docs.aws.amazon.com/general/latest/gr/signing_aws_api_requests.html) in the Amazon Web Services General Reference. For general information about using the Query API with IAM, see [Calling the API by making HTTP query requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/programming.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UploadServerCertificate`
- CLI: `aws iam upload-server-certificate`
- boto3: `upload_server_certificate` (client `iam`)
- IAM actions: `iam:TagServerCertificate`, `iam:UploadServerCertificate`

Request (`UploadServerCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path for the server certificate. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/). This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters.<br>Note:<br>If you are uploading a server certificate specifically for use with Amazon CloudFront distributions, you must specify a path using the `path` parameter. The path must begin with `/cloudfront` and must include a trailing slash (for example, `/cloudfront/test/`). |
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name for the server certificate. Do not include the path in this value. The name of the certificate cannot contain any spaces.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `CertificateBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The contents of the public key certificate in PEM-encoded format.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `PrivateKey` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | The contents of the private key in PEM-encoded format.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `CertificateChain` | string | no | length 1..2097152; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The contents of the certificate chain. This is typically a concatenation of the PEM-encoded public key certificates of the chain.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new IAM server certificate resource. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`UploadServerCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerCertificateMetadata` | [ServerCertificateMetadata](shapes-1.md#servercertificatemetadata) |  | The meta information of the uploaded server certificate without its certificate body, certificate chain, and private key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | A list of tags that are attached to the new IAM server certificate. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`KeyPairMismatchException`](shapes-1.md#keypairmismatchexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedCertificateException`](shapes-1.md#malformedcertificateexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `UploadSigningCertificate`

- Uploads an X.509 signing certificate and associates it with the specified IAM user. Some Amazon Web Services services require you to use certificates to validate requests that are signed with a corresponding private key. When you upload the certificate, its default status is `Active`.<br>For information about when you would use an X.509 signing certificate, see [Managing server certificates in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide.<br>If the `UserName` is not specified, the IAM user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.<br>Note:<br>Because the body of an X.509 certificate can be large, you should use POST rather than GET when calling `UploadSigningCertificate`. For information about setting up signatures and authorization through the API, see [Signing Amazon Web Services API requests](https://docs.aws.amazon.com/general/latest/gr/signing_aws_api_requests.html) in the Amazon Web Services General Reference. For general information about using the Query API with IAM, see [Making query requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/IAM_UsingQueryAPI.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=UploadSigningCertificate`
- CLI: `aws iam upload-signing-certificate`
- boto3: `upload_signing_certificate` (client `iam`)
- IAM actions: `iam:UploadSigningCertificate`

Request (`UploadSigningCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user the signing certificate is for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `CertificateBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The contents of the signing certificate.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response (`UploadSigningCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [SigningCertificate](shapes-1.md#signingcertificate) |  | Information about the certificate. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DuplicateCertificateException`](shapes-1.md#duplicatecertificateexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidCertificateException`](shapes-1.md#invalidcertificateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedCertificateException`](shapes-1.md#malformedcertificateexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `UploadSigningCertificate`, lines 20427-20443 of the model file, verbatim): To upload a signing certificate for an IAM user

```json
          {
            "title": "To upload a signing certificate for an IAM user",
            "documentation": "The following command uploads a signing certificate for the IAM user named Bob.",
            "input": {
              "UserName": "Bob",
              "CertificateBody": "-----BEGIN CERTIFICATE-----<certificate-body>-----END CERTIFICATE-----"
            },
            "output": {
              "Certificate": {
                "CertificateId": "ID123456789012345EXAMPLE",
                "UserName": "Bob",
                "Status": "Active",
                "CertificateBody": "-----BEGIN CERTIFICATE-----<certificate-body>-----END CERTIFICATE-----",
                "UploadDate": "2015-06-06T21:40:08.121Z"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/iam/2010-05-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `CreateWorkloadIdentityProvider`, `CreateWorkloadIdentityProviderOutboundSigner`, `CreateWorkloadIdentityTemplate`, `DeleteWorkloadIdentityProvider`, `DeleteWorkloadIdentityProviderOutboundSigner`, `TagRole`, `TagUser`, `UpdateDelegationRequest` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
