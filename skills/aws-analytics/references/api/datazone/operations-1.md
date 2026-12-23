---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone operations (datazone) (part 1/5)

## Signature / Usage

Operations of `datazone` (sdkId `DataZone`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptPredictions`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /v2/domains/{domainIdentifier}/assets/{identifier}/accept-predictions HTTP/1.1
```

## Options / Props

### `AcceptPredictions`

- Accepts automatically generated business-friendly metadata for your Amazon DataZone assets.
- HTTP: `PUT /v2/domains/{domainIdentifier}/assets/{identifier}/accept-predictions` (success 200)
- CLI: `aws datazone accept-predictions`
- boto3: `accept_predictions` (client `datazone`)
- IAM actions: `datazone:AcceptPredictions`
- Idempotent

Request (`AcceptPredictionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the asset. |
| `revision` | string | query `revision` | no | length 1..64 | The revision that is to be made to the asset. |
| `acceptRule` | [AcceptRule](shapes-1.md#acceptrule) | body | no |  | Specifies the rule (or the conditions) under which a prediction can be accepted. |
| `acceptChoices` | list<[AcceptChoice](shapes-1.md#acceptchoice)> | body | no |  | Specifies the prediction (aka, the automatically generated piece of metadata) and the target (for example, a column name) that can be accepted. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`AcceptPredictionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `assetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset. |
| `revision` | string | body | length 1..64 | The revision that is to be made to the asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `AcceptSubscriptionRequest`

- Accepts a subscription request to a specific asset.
- HTTP: `PUT /v2/domains/{domainIdentifier}/subscription-requests/{identifier}/accept` (success 200)
- CLI: `aws datazone accept-subscription-request`
- boto3: `accept_subscription_request` (client `datazone`)
- IAM actions: `datazone:AcceptSubscriptionRequest`
- Idempotent

Request (`AcceptSubscriptionRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The Amazon DataZone domain where the specified subscription request is being accepted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the subscription request that is to be accepted. |
| `decisionComment` | string | body | no | length 1..4096; sensitive | A description that specifies the reason for accepting the specified subscription request. |
| `assetScopes` | list<[AcceptedAssetScope](shapes-1.md#acceptedassetscope)> | body | no |  | The asset scopes of the accept subscription request. |
| `assetPermissions` | list<[AssetPermission](shapes-3.md#assetpermission)> | body | no |  | The asset permissions of the accept subscription request. |

Response (`AcceptSubscriptionRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request. |
| `createdBy` | string | body |  | Specifies the Amazon DataZone user that accepted the specified subscription request. |
| `updatedBy` | string | body |  | Specifies the Amazon DataZone user who updated the subscription request. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone domain where the specified subscription request was accepted. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | body |  | Specifies the status of the subscription request. |
| `createdAt` | timestamp | body |  | The timestamp that specifies when the subscription request was accepted. |
| `updatedAt` | timestamp | body |  | Specifies the timestamp when subscription request was updated. |
| `requestReason` | string | body | length 1..4096; sensitive | Specifies the reason for requesting a subscription to the asset. |
| `subscribedPrincipals` | list<[SubscribedPrincipal](shapes-4.md#subscribedprincipal)> | body | length 1..1 | Specifies the Amazon DataZone users who are subscribed to the asset specified in the subscription request. |
| `subscribedListings` | list<[SubscribedListing](shapes-3.md#subscribedlisting)> | body | length 1..1 | Specifies the asset for which the subscription request was created. |
| `reviewerId` | string | body |  | Specifes the ID of the Amazon DataZone user who reviewed the subscription request. |
| `decisionComment` | string | body | length 1..4096; sensitive | Specifies the reason for accepting the subscription request. |
| `existingSubscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the existing subscription. |
| `metadataForms` | list<[FormOutput](shapes-1.md#formoutput)> | body |  | The metadata form in the subscription request. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which subscription grants for this subscription request are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `AddEntityOwner`

- Adds the owner of an entity (a domain unit).
- HTTP: `POST /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/addOwner` (success 201)
- CLI: `aws datazone add-entity-owner`
- boto3: `add_entity_owner` (client `datazone`)
- IAM actions: `datazone:AddEntityOwner`
- Idempotent

Request (`AddEntityOwnerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which you want to add the entity owner. |
| `entityType` | [DataZoneEntityType](shapes-1.md#datazoneentitytype) | uri | yes |  | The type of an entity. |
| `entityIdentifier` | string | uri | yes |  | The ID of the entity to which you want to add an owner. |
| `owner` | [OwnerProperties](shapes-2.md#ownerproperties) | body | yes |  | The owner that you want to add to the entity. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`AddEntityOwnerOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `AddPolicyGrant`

- Adds a policy grant (an authorization policy) to a specified entity, including domain units, environment blueprint configurations, or environment profiles.
- HTTP: `POST /v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/addGrant` (success 201)
- CLI: `aws datazone add-policy-grant`
- boto3: `add_policy_grant` (client `datazone`)
- IAM actions: `datazone:AddPolicyGrant`
- Idempotent

Request (`AddPolicyGrantInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to add a policy grant. |
| `entityType` | [TargetEntityType](shapes-4.md#targetentitytype) | uri | yes |  | The type of entity (resource) to which the grant is added. |
| `entityIdentifier` | string | uri | yes |  | The ID of the entity (resource) to which you want to add a policy grant. |
| `policyType` | [ManagedPolicyType](shapes-2.md#managedpolicytype) | body | yes |  | The type of policy that you want to grant. |
| `principal` | [PolicyGrantPrincipal](shapes-4.md#policygrantprincipal) | body | yes |  | The principal to whom the permissions are granted. |
| `detail` | [PolicyGrantDetail](shapes-4.md#policygrantdetail) | body | yes |  | The details of the policy grant. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`AddPolicyGrantOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | body | pattern `^[A-Za-z0-9+/]{10}$` | The ID of the policy grant that was added to a specified entity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `AssociateEnvironmentRole`

- Associates the environment role in Amazon DataZone.
- HTTP: `PUT /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}` (success 200)
- CLI: `aws datazone associate-environment-role`
- boto3: `associate_environment_role` (client `datazone`)
- IAM actions: `datazone:AssociateEnvironmentRole`, `iam:PassRole`

Request (`AssociateEnvironmentRoleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the environment role is associated. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone environment. |
| `environmentRoleArn` | string | uri | yes |  | The ARN of the environment role. |

Response (`AssociateEnvironmentRoleOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `AssociateGovernedTerms`

- Associates governed terms with an asset.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/associate-governed-terms` (success 200)
- CLI: `aws datazone associate-governed-terms`
- boto3: `associate_governed_terms` (client `datazone`)
- IAM actions: `datazone:AssociateGovernedTerms`

Request (`AssociateGovernedTermsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where governed terms are to be associated with an asset. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset with which you want to associate a governed term. |
| `entityType` | [GovernedEntityType](shapes-2.md#governedentitytype) | uri | yes |  | The type of the asset with which you want to associate a governed term. |
| `governedGlossaryTerms` | list<string> | body | yes | length 1..5 | The glossary terms in a restricted glossary. |

Response (`AssociateGovernedTermsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `BatchGetAttributesMetadata`

- Gets the attribute metadata.
- HTTP: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata` (success 200)
- CLI: `aws datazone batch-get-attributes-metadata`
- boto3: `batch_get_attributes_metadata` (client `datazone`)
- IAM actions: `datazone:BatchGetAttributesMetadata`
- Read-only

Request (`BatchGetAttributesMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID where you want to get the attribute metadata. |
| `entityType` | [AttributeEntityType](shapes-1.md#attributeentitytype) | uri | yes |  | The entity type for which you want to get attribute metadata. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The entity ID for which you want to get attribute metadata. |
| `entityRevision` | string | query `entityRevision` | no | length 1..64 | The entity revision for which you want to get attribute metadata. |
| `attributeIdentifiers` | list<string> | query `attributeIdentifier` | yes | length 1..5 | The attribute identifier. |

Response (`BatchGetAttributesMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributes` | list<[BatchGetAttributeOutput](shapes-1.md#batchgetattributeoutput)> | body |  | The results of the BatchGetAttributesMetadata action. |
| `errors` | list<[AttributeError](shapes-1.md#attributeerror)> | body |  | The errors generated when the BatchGetAttributesMetadata action is invoked. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `BatchPutAttributesMetadata`

- Writes the attribute metadata.
- HTTP: `PUT /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata` (success 200)
- CLI: `aws datazone batch-put-attributes-metadata`
- boto3: `batch_put_attributes_metadata` (client `datazone`)
- IAM actions: `datazone:BatchPutAttributesMetadata`
- Idempotent

Request (`BatchPutAttributesMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID where you want to write the attribute metadata. |
| `entityType` | [AttributeEntityType](shapes-1.md#attributeentitytype) | uri | yes |  | The entity type for which you want to write the attribute metadata. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The entity ID for which you want to write the attribute metadata. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |
| `attributes` | list<[AttributeInput](shapes-1.md#attributeinput)> | body | yes | length ..5 | The attributes of the metadata. |

Response (`BatchPutAttributesMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[AttributeError](shapes-1.md#attributeerror)> | body |  | The errors generated when the BatchPutAttributeMetadata action is invoked. |
| `attributes` | list<[BatchPutAttributeOutput](shapes-1.md#batchputattributeoutput)> | body |  | The results of the BatchPutAttributeMetadata action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CancelMetadataGenerationRun`

- Cancels the metadata generation run.<br>Prerequisites:<br>- The run must exist and be in a cancelable status (e.g., SUBMITTED, IN_PROGRESS).<br>- Runs in SUCCEEDED status cannot be cancelled.<br>- User must have access to the run and cancel permissions.
- HTTP: `POST /v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}/cancel` (success 200)
- CLI: `aws datazone cancel-metadata-generation-run`
- boto3: `cancel_metadata_generation_run` (client `datazone`)
- IAM actions: `datazone:CancelMetadataGenerationRun`

Request (`CancelMetadataGenerationRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the metadata generation run is to be cancelled. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the metadata generation run. |

Response (`CancelMetadataGenerationRunOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CancelSubscription`

- Cancels the subscription to the specified asset.
- HTTP: `PUT /v2/domains/{domainIdentifier}/subscriptions/{identifier}/cancel` (success 200)
- CLI: `aws datazone cancel-subscription`
- boto3: `cancel_subscription` (client `datazone`)
- IAM actions: `datazone:CancelSubscription`
- Idempotent

Request (`CancelSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone domain where the subscription request is being cancelled. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the subscription that is being cancelled. |

Response (`CancelSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription. |
| `createdBy` | string | body |  | Specifies the Amazon DataZone user who is cancelling the subscription. |
| `updatedBy` | string | body |  | The Amazon DataZone user that cancelled the subscription. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone domain where the subscription is being cancelled. |
| `status` | [SubscriptionStatus](shapes-4.md#subscriptionstatus) | body |  | The status of the request to cancel the subscription. |
| `createdAt` | timestamp | body |  | The timestamp that specifies when the request to cancel the subscription was created. |
| `updatedAt` | timestamp | body |  | The timestamp that specifies when the subscription was cancelled. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The Amazon DataZone user who is made a subscriber to the specified asset by the subscription that is being cancelled. |
| `subscribedListing` | [SubscribedListing](shapes-3.md#subscribedlisting) | body |  | The asset to which a subscription is being cancelled. |
| `subscriptionRequestId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the subscripton request for the subscription that is being cancelled. |
| `retainPermissions` | boolean | body |  | Specifies whether the permissions to the asset are retained after the subscription is cancelled. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which grants for this subscription are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateAccountPool`

- Creates an account pool.
- HTTP: `POST /v2/domains/{domainIdentifier}/account-pools` (success 201)
- CLI: `aws datazone create-account-pool`
- boto3: `create_account_pool` (client `datazone`)
- IAM actions: `datazone:CreateAccountPool`, `iam:PassRole`

Request (`CreateAccountPoolInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the account pool is created. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool. |
| `description` | string | body | no | length ..2048; sensitive | The description of the account pool. |
| `resolutionStrategy` | [ResolutionStrategy](shapes-3.md#resolutionstrategy) | body | yes |  | The mechanism used to resolve the account selection from the account pool. |
| `accountSource` | [AccountSource](shapes-1.md#accountsource) | body | yes |  | The source of accounts for the account pool. In the current release, it's either a static list of accounts provided by the customer or a custom Amazon Web Services Lambda handler. |

Response (`CreateAccountPoolOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the account pool is created. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool. |
| `description` | string | body | length ..2048; sensitive | The description of the account pool. |
| `resolutionStrategy` | [ResolutionStrategy](shapes-3.md#resolutionstrategy) | body |  | The mechanism used to resolve the account selection from the account pool. |
| `accountSource` | [AccountSource](shapes-1.md#accountsource) | body |  | The source of accounts for the account pool. In the current release, it's either a static list of accounts provided by the customer or a custom Amazon Web Services Lambda handler. |
| `createdBy` | string | body |  | The user who created the account pool. |
| `createdAt` | timestamp | body |  | The timestamp at which the account pool was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp at which the account pool was last updated. |
| `updatedBy` | string | body |  | The user who last updated the account pool. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain where the account pool is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateAsset`

- Creates an asset in Amazon DataZone catalog.<br>Before creating assets, make sure that the following requirements are met:<br>- `--domain-identifier` must refer to an existing domain.<br>- `--owning-project-identifier` must be a valid project within the domain.<br>- Asset type must be created beforehand using `create-asset-type`, or be a supported system-defined type. For more information, see [create-asset-type](https://docs.aws.amazon.com/cli/latest/reference/datazone/create-asset-type.html).<br>- `--type-revision` (if used) must match a valid revision of the asset type.<br>- `formsInput` is required when it is associated as required in the `asset-type`. For more information, see [create-form-type](https://docs.aws.amazon.com/cli/latest/reference/datazone/create-form-type.html).<br>- Form content must include all required fields as per the form schema (e.g., `bucketArn`).<br>You must invoke the following pre-requisite commands before invoking this API:<br>- [CreateFormType](https://docs.aws.amazon.com/datazone/latest/APIReference/API_CreateFormType.html)<br>- [CreateAssetType](https://docs.aws.amazon.com/datazone/latest/APIReference/API_CreateAssetType.html)
- HTTP: `POST /v2/domains/{domainIdentifier}/assets` (success 201)
- CLI: `aws datazone create-asset`
- boto3: `create_asset` (client `datazone`)
- IAM actions: `datazone:CreateAsset`
- Idempotent

Request (`CreateAssetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; sensitive | Asset name. |
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | Amazon DataZone domain where the asset is created. |
| `externalIdentifier` | string | body | no | length 1..600 | The external identifier of the asset.<br>If the value for the `externalIdentifier` parameter is specified, it must be a unique value. |
| `typeIdentifier` | string | body | yes | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The unique identifier of this asset's type. |
| `typeRevision` | string | body | no | length 1..64 | The revision of this asset's type. |
| `description` | string | body | no | length ..2048; sensitive | Asset description. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | Glossary terms attached to the asset. |
| `formsInput` | list<[FormInput](shapes-1.md#forminput)> | body | no | length 0..10; sensitive | Metadata forms attached to the asset. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the project that owns this asset. |
| `predictionConfiguration` | [PredictionConfiguration](shapes-3.md#predictionconfiguration) | body | no |  | The configuration of the automatically generated business-friendly metadata for the asset. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateAssetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the created asset. |
| `name` | string | body | length 1..256; sensitive | The name of the created asset. |
| `typeIdentifier` | string | body | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The identifier of the created asset type. |
| `typeRevision` | string | body | length 1..64 | The revision type of the asset. |
| `externalIdentifier` | string | body | length 1..600 | The external identifier of the asset. |
| `revision` | string | body | length 1..64 | The revision of the asset. |
| `description` | string | body | length ..2048; sensitive | The description of the created asset. |
| `createdAt` | timestamp | body |  | The timestamp of when the asset was created. |
| `createdBy` | string | body |  | The Amazon DataZone user that created this asset in the catalog. |
| `firstRevisionCreatedAt` | timestamp | body |  | The timestamp of when the first revision of the asset took place. |
| `firstRevisionCreatedBy` | string | body |  | The Amazon DataZone user that made the first revision of the asset. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms that are attached to the created asset. |
| `governedGlossaryTerms` | list<string> | body | length 0..20 | The glossary terms in a restricted glossary. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project that owns the created asset. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset was created. |
| `listing` | [AssetListingDetails](shapes-2.md#assetlistingdetails) | body |  | The details of an asset published in an Amazon DataZone catalog. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms that are attached to the created asset. |
| `readOnlyFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The read-only metadata forms that are attached to the created asset. |
| `latestTimeSeriesDataPointFormsOutput` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | body |  | The latest data point that was imported into the time series form for the asset. |
| `predictionConfiguration` | [PredictionConfiguration](shapes-3.md#predictionconfiguration) | body |  | The configuration of the automatically generated business-friendly metadata for the asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateAssetFilter`

- Creates a data asset filter.<br>Asset filters provide a sophisticated way to create controlled views of data assets by selecting specific columns or applying row-level filters. This capability is crucial for organizations that need to share data while maintaining security and privacy controls. For example, your database might be filtered to show only non-PII fields to certain users, or sales data might be filtered by region for different regional teams. Asset filters enable fine-grained access control while maintaining a single source of truth.<br>Prerequisites:<br>- A valid domain (`--domain-identifier`) must exist.<br>- A data asset (`--asset-identifier`) must already be created under that domain.<br>- The asset must have the referenced columns available in its schema for column-based filtering.<br>- You cannot specify both (`columnConfiguration`, `rowConfiguration`)at the same time.
- HTTP: `POST /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters` (success 201)
- CLI: `aws datazone create-asset-filter`
- boto3: `create_asset_filter` (client `datazone`)
- IAM actions: `datazone:CreateAssetFilter`
- Idempotent

Request (`CreateAssetFilterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which you want to create an asset filter. |
| `assetIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the asset filter. |
| `description` | string | body | no | length ..2048; sensitive | The description of the asset filter. |
| `configuration` | [AssetFilterConfiguration](shapes-3.md#assetfilterconfiguration) | body | yes |  | The configuration of the asset filter. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateAssetFilterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the asset filter is created. |
| `assetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the asset filter. |
| `description` | string | body | length ..2048; sensitive | The description of the asset filter. |
| `status` | [FilterStatus](shapes-1.md#filterstatus) | body |  | The status of the asset filter. |
| `configuration` | [AssetFilterConfiguration](shapes-3.md#assetfilterconfiguration) | body |  | The configuration of the asset filter. |
| `createdAt` | timestamp | body |  | The timestamp at which the asset filter was created. |
| `errorMessage` | string | body |  | The error message that is displayed if the asset filter is not created successfully. |
| `effectiveColumnNames` | list<string> | body |  | The column names in the asset filter. |
| `effectiveRowFilter` | string | body |  | The row filter in the asset filter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateAssetRevision`

- Creates a revision of the asset.<br>Asset revisions represent new versions of existing assets, capturing changes to either the underlying data or its metadata. They maintain a historical record of how assets evolve over time, who made changes, and when those changes occurred. This versioning capability is crucial for governance and compliance, allowing organizations to track changes, understand their impact, and roll back if necessary.<br>Prerequisites:<br>- Asset must already exist in the domain with identifier.<br>- `formsInput` is required when asset has the form type. `typeRevision` should be the latest version of form type.<br>- The form content must include all required fields (e.g., `bucketArn` for `S3ObjectCollectionForm`).<br>- The owning project of the original asset must still exist and be active.<br>- User must have write access to the project and domain.
- HTTP: `POST /v2/domains/{domainIdentifier}/assets/{identifier}/revisions` (success 200)
- CLI: `aws datazone create-asset-revision`
- boto3: `create_asset_revision` (client `datazone`)
- IAM actions: `datazone:CreateAssetRevision`
- Idempotent

Request (`CreateAssetRevisionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; sensitive | Te revised name of the asset. |
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The unique identifier of the domain where the asset is being revised. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the asset. |
| `typeRevision` | string | body | no | length 1..64 | The revision type of the asset. |
| `description` | string | body | no | length ..2048; sensitive | The revised description of the asset. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms to be attached to the asset as part of asset revision. |
| `formsInput` | list<[FormInput](shapes-1.md#forminput)> | body | no | length 0..10; sensitive | The metadata forms to be attached to the asset as part of asset revision. |
| `predictionConfiguration` | [PredictionConfiguration](shapes-3.md#predictionconfiguration) | body | no |  | The configuration of the automatically generated business-friendly metadata for the asset. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateAssetRevisionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the asset revision. |
| `name` | string | body | length 1..256; sensitive | The revised name of the asset. |
| `typeIdentifier` | string | body | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The identifier of the revision type. |
| `typeRevision` | string | body | length 1..64 | The revision type of the asset. |
| `externalIdentifier` | string | body | length 1..600 | The external identifier of the asset. |
| `revision` | string | body | length 1..64 | The revision of the asset. |
| `description` | string | body | length ..2048; sensitive | The revised asset description. |
| `createdAt` | timestamp | body |  | The timestamp of when the asset revision occured. |
| `createdBy` | string | body |  | The Amazon DataZone user who performed the asset revision. |
| `firstRevisionCreatedAt` | timestamp | body |  | The timestamp of when the first asset revision occured. |
| `firstRevisionCreatedBy` | string | body |  | The Amazon DataZone user who performed the first asset revision. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms that were attached to the asset as part of asset revision. |
| `governedGlossaryTerms` | list<string> | body | length 0..20 | The glossary terms in a restricted glossary. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the revised project that owns the asset. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone domain where the asset was revised. |
| `listing` | [AssetListingDetails](shapes-2.md#assetlistingdetails) | body |  | The details of an asset published in an Amazon DataZone catalog. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms that were attached to the asset as part of the asset revision. |
| `readOnlyFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The read-only metadata forms that were attached to the asset as part of the asset revision. |
| `latestTimeSeriesDataPointFormsOutput` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | body |  | The latest data point that was imported into the time series form for the asset. |
| `predictionConfiguration` | [PredictionConfiguration](shapes-3.md#predictionconfiguration) | body |  | The configuration of the automatically generated business-friendly metadata for the asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateAssetType`

- Creates a custom asset type.<br>Prerequisites:<br>- The `formsInput` field is required, however, can be passed as empty (e.g. `-forms-input {})`.<br>- You must have `CreateAssetType` permissions.<br>- The domain-identifier and owning-project-identifier must be valid and active.<br>- The name of the asset type must be unique within the domain — duplicate names will cause failure.<br>- JSON input must be valid — incorrect formatting causes Invalid JSON errors.
- HTTP: `POST /v2/domains/{domainIdentifier}/asset-types` (success 201)
- CLI: `aws datazone create-asset-type`
- boto3: `create_asset_type` (client `datazone`)
- IAM actions: `datazone:CreateAssetType`

Request (`CreateAssetTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone domain where the custom asset type is being created. |
| `name` | string | body | yes | length 1..256; pattern `^[^\.]*` | The name of the custom asset type. |
| `description` | string | body | no | length ..2048; sensitive | The descripton of the custom asset type. |
| `formsInput` | map<string, [FormEntryInput](shapes-1.md#formentryinput)> | body | yes | length 0..10 | The metadata forms that are to be attached to the custom asset type. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project that is to own the custom asset type. |

Response (`CreateAssetTypeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset type was created. |
| `name` | string | body | length 1..256; pattern `^[^\.]*` | The name of the asset type. |
| `revision` | string | body | length 1..64 | The revision of the custom asset type. |
| `description` | string | body | length ..2048; sensitive | The description of the custom asset type. |
| `formsOutput` | map<string, [FormEntryOutput](shapes-1.md#formentryoutput)> | body | length 0..10 | The metadata forms that are attached to the asset type. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project that currently owns this asset type. |
| `originDomainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where the asset type was originally created. |
| `originProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project where the asset type was originally created. |
| `createdAt` | timestamp | body |  | The timestamp of when the asset type is to be created. |
| `createdBy` | string | body |  | The Amazon DataZone user who creates this custom asset type. |
| `updatedAt` | timestamp | body |  | The timestamp of when the custom type was created. |
| `updatedBy` | string | body |  | The Amazon DataZone user that created the custom asset type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateConnection`

- Creates a new connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.
- HTTP: `POST /v2/domains/{domainIdentifier}/connections` (success 201)
- CLI: `aws datazone create-connection`
- boto3: `create_connection` (client `datazone`)
- IAM actions: `datazone:CreateConnection`, `iam:PassRole`
- Idempotent

Request (`CreateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `awsLocation` | [AwsLocation](shapes-1.md#awslocation) | body | no |  | The location where the connection is created. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | body | no |  | The configurations of the connection. |
| `description` | string | body | no | length ..128; sensitive | A connection description. |
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the connection is created. |
| `environmentIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment where the connection is created. |
| `name` | string | body | yes | length ..64 | The connection name. |
| `props` | [ConnectionPropertiesInput](shapes-4.md#connectionpropertiesinput) | body | no |  | The connection props. |
| `enableTrustedIdentityPropagation` | boolean | body | no |  | Specifies whether the trusted identity propagation is enabled. |
| `scope` | [ConnectionScope](shapes-1.md#connectionscope) | body | no |  | The scope of the connection. |

Response (`CreateConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | body | length ..128 | The ID of the connection. |
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | body |  | The configurations of the connection. |
| `description` | string | body | length ..2048; sensitive | The connection description. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the connection is created. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit where the connection is created. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment where the connection is created. |
| `name` | string | body | length ..64 | The connection name. |
| `physicalEndpoints` | list<[PhysicalEndpoint](shapes-3.md#physicalendpoint)> | body |  | The physical endpoints of the connection. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project where the connection is created. |
| `props` | [ConnectionPropertiesOutput](shapes-4.md#connectionpropertiesoutput) | body |  | The connection props. |
| `type` | [ConnectionType](shapes-1.md#connectiontype) | body |  | The connection type. |
| `scope` | [ConnectionScope](shapes-1.md#connectionscope) | body |  | The scope of the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateDataProduct`

- Creates a data product.<br>A data product is a comprehensive package that combines data assets with their associated metadata, documentation, and access controls. It's designed to serve specific business needs or use cases, making it easier for users to find and consume data appropriately. Data products include important information about data quality, freshness, and usage guidelines, effectively bridging the gap between data producers and consumers while ensuring proper governance.<br>Prerequisites:<br>- The domain must exist and be accessible.<br>- The owning project must be valid and active.<br>- The name must be unique within the domain (no existing data product with the same name).<br>- User must have create permissions for data products in the project.
- HTTP: `POST /v2/domains/{domainIdentifier}/data-products` (success 201)
- CLI: `aws datazone create-data-product`
- boto3: `create_data_product` (client `datazone`)
- IAM actions: `datazone:CreateDataProduct`
- Idempotent

Request (`CreateDataProductInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product is created. |
| `name` | string | body | yes | length 1..64; sensitive | The name of the data product. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the data product. |
| `description` | string | body | no | length 1..4096; sensitive | The description of the data product. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms of the data product. |
| `formsInput` | list<[FormInput](shapes-1.md#forminput)> | body | no | length 0..10; sensitive | The metadata forms of the data product. |
| `items` | list<[DataProductItem](shapes-1.md#dataproductitem)> | body | no | length 1.. | The data assets of the data product. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateDataProductOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product lives. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product. |
| `revision` | string | body | length 1..64 | The revision of the data product. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the data product. |
| `name` | string | body | length 1..64; sensitive | The name of the data product. |
| `status` | [DataProductStatus](shapes-1.md#dataproductstatus) | body | model default `"CREATED"` | The status of the data product. |
| `description` | string | body | length 1..4096; sensitive | The description of the data product. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms of the data product. |
| `items` | list<[DataProductItem](shapes-1.md#dataproductitem)> | body | length 1.. | The data assets of the data product. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms of the data product. |
| `createdAt` | timestamp | body |  | The timestamp at which the data product was created. |
| `createdBy` | string | body |  | The user who created the data product. |
| `firstRevisionCreatedAt` | timestamp | body |  | The timestamp at which the first revision of the data product was created. |
| `firstRevisionCreatedBy` | string | body |  | The user who created the first revision of the data product. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateDataProductRevision`

- Creates a data product revision.<br>Prerequisites:<br>- The original data product must exist in the given domain.<br>- User must have permissions on the data product.<br>- The domain must be valid and accessible.<br>- The new revision name must comply with naming constraints (if required).
- HTTP: `POST /v2/domains/{domainIdentifier}/data-products/{identifier}/revisions` (success 201)
- CLI: `aws datazone create-data-product-revision`
- boto3: `create_data_product_revision` (client `datazone`)
- IAM actions: `datazone:CreateDataProductRevision`
- Idempotent

Request (`CreateDataProductRevisionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product revision is created. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product revision. |
| `name` | string | body | yes | length 1..64; sensitive | The name of the data product revision. |
| `description` | string | body | no | length 1..4096; sensitive | The description of the data product revision. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms of the data product revision. |
| `items` | list<[DataProductItem](shapes-1.md#dataproductitem)> | body | no | length 1.. | The data assets of the data product revision. |
| `formsInput` | list<[FormInput](shapes-1.md#forminput)> | body | no | length 0..10; sensitive | The metadata forms of the data product revision. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateDataProductRevisionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where data product revision is created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product revision. |
| `revision` | string | body | length 1..64 | The revision of the data product revision. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the data product revision. |
| `name` | string | body | length 1..64; sensitive | The name of the data product revision. |
| `status` | [DataProductStatus](shapes-1.md#dataproductstatus) | body | model default `"CREATED"` | The status of the data product revision. |
| `description` | string | body | length 1..4096; sensitive | The description of the data product revision. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms of the data product revision. |
| `items` | list<[DataProductItem](shapes-1.md#dataproductitem)> | body | length 1.. | The data assets of the data product revision. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms of the data product revision. |
| `createdAt` | timestamp | body |  | The timestamp at which the data product revision is created. |
| `createdBy` | string | body |  | The user who created the data product revision. |
| `firstRevisionCreatedAt` | timestamp | body |  | The timestamp at which the first revision of the data product is created. |
| `firstRevisionCreatedBy` | string | body |  | The user who created the first revision of the data product. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateDataSource`

- Creates an Amazon DataZone data source.
- HTTP: `POST /v2/domains/{domainIdentifier}/data-sources` (success 201)
- CLI: `aws datazone create-data-source`
- boto3: `create_data_source` (client `datazone`)
- IAM actions: `datazone:CreateDataSource`, `iam:PassRole`
- Idempotent

Request (`CreateDataSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; sensitive | The name of the data source. |
| `description` | string | body | no | length ..2048; sensitive | The description of the data source. |
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where the data source is created. |
| `projectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project in which you want to add this data source. |
| `environmentIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone environment to which the data source publishes assets. |
| `connectionIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the connection. |
| `type` | string | body | yes | length 1..256 | The type of the data source. In Amazon DataZone, you can use data sources to import technical metadata of assets (data) from the source databases or data warehouses into Amazon DataZone. In the current release of Amazon DataZone, you can create and run data sources for Amazon Web Services Glue and Amazon Redshift. |
| `configuration` | [DataSourceConfigurationInput](shapes-3.md#datasourceconfigurationinput) | body | no |  | Specifies the configuration of the data source. It can be set to either `glueRunConfiguration` or `redshiftRunConfiguration`. |
| `recommendation` | [RecommendationConfiguration](shapes-3.md#recommendationconfiguration) | body | no |  | Specifies whether the business name generation is to be enabled for this data source. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | body | no |  | Specifies whether the data source is enabled. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | body | no | sensitive | The schedule of the data source runs. |
| `publishOnImport` | boolean | body | no |  | Specifies whether the assets that this data source creates in the inventory are to be also automatically published to the catalog. |
| `assetFormsInput` | list<[FormInput](shapes-1.md#forminput)> | body | no | length 0..10; sensitive | The metadata forms that are to be attached to the assets that this data source works with. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateDataSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the data source. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The status of the data source. |
| `type` | string | body | length 1..256 | The type of the data source. |
| `name` | string | body | length 1..256; sensitive | The name of the data source. |
| `description` | string | body | length ..2048; sensitive | The description of the data source. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data source is created. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project to which the data source is added. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique identifier of the Amazon DataZone environment to which the data source publishes assets. |
| `connectionId` | string | body |  | The ID of the connection. |
| `configuration` | [DataSourceConfigurationOutput](shapes-3.md#datasourceconfigurationoutput) | body |  | Specifies the configuration of the data source. It can be set to either `glueRunConfiguration` or `redshiftRunConfiguration`. |
| `recommendation` | [RecommendationConfiguration](shapes-3.md#recommendationconfiguration) | body |  | Specifies whether the business name generation is to be enabled for this data source. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | body |  | Specifies whether the data source is enabled. |
| `publishOnImport` | boolean | body |  | Specifies whether the assets that this data source creates in the inventory are to be also automatically published to the catalog. |
| `assetFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms attached to the assets that this data source creates. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | body | sensitive | The schedule of the data source runs. |
| `lastRunStatus` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | body |  | The status of the last run of this data source. |
| `lastRunAt` | timestamp | body |  | The timestamp that specifies when the data source was last run. |
| `lastRunErrorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdAt` | timestamp | body |  | The timestamp of when the data source was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the data source was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateDesignation`

- Creates a new user-defined designation with a Cedar permit policy. The designation defines a named role that can be assigned to project members through `CreateProjectMembership` or granted through `AddPolicyGrant`.
- HTTP: `POST /v2/domains/{domainIdentifier}/designations` (success 201)
- CLI: `aws datazone create-designation`
- boto3: `create_designation` (client `datazone`)
- IAM actions: `datazone:CreateDesignation`

Request (`CreateDesignationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the designation is created. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$` | The name of the designation. The name must be unique within the domain. |
| `description` | string | body | no | length ..2048; sensitive | A human-readable description of the designation and its intended use. |
| `policy` | string | body | yes | length 1..10000 | The Cedar permit policy that defines the actions holders of this designation are allowed to perform. |
| `deletionProtection` | boolean | body | no | model default `true` | Specifies whether deletion protection is enabled for this designation. Defaults to `true` when omitted. When enabled, `DeleteDesignation` is rejected until protection is disabled through `UpdateDesignation`. |

Response (`CreateDesignationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the designation was created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$` | The name of the designation. The name is unique within the domain. |
| `description` | string | body | length ..2048; sensitive | A human-readable description of the designation and its intended use. |
| `designationType` | [DesignationType](shapes-1.md#designationtype) | body |  | The classification of this designation. Valid values:<br>- `MANAGED` — System-defined designations that cannot be modified or deleted.<br>- `USER_CREATED` — Designations created through `CreateDesignation`. |
| `policy` | string | body | length 1..10000 | The Cedar permit policy that governs the actions holders of this designation are allowed to perform. |
| `deletionProtection` | boolean | body |  | Specifies whether deletion protection is enabled for this designation. When `true`, `DeleteDesignation` is rejected until protection is disabled through `UpdateDesignation`. |
| `createdBy` | string | body |  | The identifier of the Amazon DataZone user who created the designation. |
| `createdAt` | timestamp | body |  | The date and time when the designation was created. |
| `lastUpdatedAt` | timestamp | body |  | The date and time when the designation was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateDomain`

- Creates an Amazon DataZone domain.
- HTTP: `POST /v2/domains` (success 201)
- CLI: `aws datazone create-domain`
- boto3: `create_domain` (client `datazone`)
- IAM actions: `datazone:CreateDomain`, `datazone:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name of the Amazon DataZone domain. |
| `description` | string | body | no |  | The description of the Amazon DataZone domain. |
| `singleSignOn` | [SingleSignOn](shapes-4.md#singlesignon) | body | no |  | The single-sign on configuration of the Amazon DataZone domain. |
| `domainExecutionRole` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The domain execution role that is created when an Amazon DataZone domain is created. The domain execution role is created in the Amazon Web Services account that houses the Amazon DataZone domain. |
| `kmsKeyIdentifier` | string | body | no | length 1..1024; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The identifier of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt the Amazon DataZone domain, metadata, and reporting data. |
| `tags` | map<string, string> | body | no |  | The tags specified for the Amazon DataZone domain. |
| `domainVersion` | [DomainVersion](shapes-1.md#domainversion) | body | no |  | The version of the domain that is created. |
| `serviceRole` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The service role of the domain that is created. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `rootDomainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the root domain unit. |
| `name` | string | body |  | The name of the Amazon DataZone domain. |
| `description` | string | body |  | The description of the Amazon DataZone domain. |
| `singleSignOn` | [SingleSignOn](shapes-4.md#singlesignon) | body |  | The single-sign on configuration of the Amazon DataZone domain. |
| `domainExecutionRole` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The domain execution role that is created when an Amazon DataZone domain is created. The domain execution role is created in the Amazon Web Services account that houses the Amazon DataZone domain. |
| `arn` | string | body |  | The ARN of the Amazon DataZone domain. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The identifier of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt the Amazon DataZone domain, metadata, and reporting data. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | body |  | The status of the Amazon DataZone domain. |
| `portalUrl` | string | body |  | The URL of the data portal for this Amazon DataZone domain. |
| `tags` | map<string, string> | body |  | The tags specified for the Amazon DataZone domain. |
| `domainVersion` | [DomainVersion](shapes-1.md#domainversion) | body |  | The version of the domain that is created. |
| `serviceRole` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | Te service role of the domain that is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateDomainUnit`

- Creates a domain unit in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/domain-units` (success 201)
- CLI: `aws datazone create-domain-unit`
- boto3: `create_domain_unit` (client `datazone`)
- IAM actions: `datazone:CreateDomainUnit`
- Idempotent

Request (`CreateDomainUnitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to crate a domain unit. |
| `name` | string | body | yes | length 1..128; pattern `^[\w -]+$`; sensitive | The name of the domain unit. |
| `parentDomainUnitIdentifier` | string | body | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the parent domain unit. |
| `description` | string | body | no | length ..2048; sensitive | The description of the domain unit. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateDomainUnitOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the domain unit was created. |
| `name` | string | body | length 1..128; pattern `^[\w -]+$`; sensitive | The name of the domain unit. |
| `parentDomainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the parent domain unit. |
| `description` | string | body | length ..2048; sensitive | The description of the domain unit. |
| `owners` | list<[DomainUnitOwnerProperties](shapes-1.md#domainunitownerproperties)> | body | length ..20 | The owners of the domain unit. |
| `ancestorDomainUnitIds` | list<string> | body |  | The IDs of the ancestor domain units. |
| `createdAt` | timestamp | body |  | The timestamp at which the domain unit was created. |
| `createdBy` | string | body |  | The user who created the domain unit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateEnvironment`

- Create an Amazon DataZone environment.
- HTTP: `POST /v2/domains/{domainIdentifier}/environments` (success 201)
- CLI: `aws datazone create-environment`
- boto3: `create_environment` (client `datazone`)
- IAM actions: `datazone:CreateEnvironment`

Request (`CreateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project in which this environment is created. |
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the environment is created. |
| `description` | string | body | no |  | The description of the Amazon DataZone environment. |
| `name` | string | body | yes |  | The name of the Amazon DataZone environment. |
| `environmentProfileIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{0,36}$` | The identifier of the environment profile that is used to create this Amazon DataZone environment. |
| `userParameters` | list<[EnvironmentParameter](shapes-1.md#environmentparameter)> | body | no |  | The user parameters of this Amazon DataZone environment. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms that can be used in this Amazon DataZone environment. |
| `environmentAccountIdentifier` | string | body | no |  | The ID of the account in which the environment is being created. |
| `environmentAccountRegion` | string | body | no |  | The region of the account in which the environment is being created. |
| `environmentBlueprintIdentifier` | string | body | no |  | The ID of the blueprint with which the environment is being created.<br>Note:<br>This parameter is only valid for V1 domains. If provided for a V2 domain, the service returns a ValidationException. |
| `deploymentOrder` | integer | body | no |  | The deployment order of the environment. |
| `environmentConfigurationId` | string | body | no |  | The configuration ID of the environment. |
| `environmentConfigurationName` | string | body | no | length 1..64; pattern `^[\w -]+$`; sensitive | The configuration name of the environment. |

Response (`CreateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project in which this environment is created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of this Amazon DataZone environment. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the environment is created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created this environment. |
| `createdAt` | timestamp | body |  | The timestamp of when the environment was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this environment was updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of this environment. |
| `description` | string | body | length ..2048; sensitive | The description of this Amazon DataZone environment. |
| `environmentProfileId` | string | body | pattern `^[a-zA-Z0-9_-]{0,36}$`; model default `""` | The ID of the environment profile with which this Amazon DataZone environment was created. |
| `awsAccountId` | string | body | pattern `^\d{12}$` | The Amazon Web Services account in which the Amazon DataZone environment is created. |
| `awsAccountRegion` | string | body | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region in which the Amazon DataZone environment is created. |
| `provider` | string | body |  | The provider of this Amazon DataZone environment. |
| `provisionedResources` | list<[Resource](shapes-3.md#resource)> | body |  | The provisioned resources of this Amazon DataZone environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The status of this Amazon DataZone environment. |
| `environmentActions` | list<[ConfigurableEnvironmentAction](shapes-1.md#configurableenvironmentaction)> | body |  | The configurable actions of this Amazon DataZone environment. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms that can be used in this Amazon DataZone environment. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters of this Amazon DataZone environment. |
| `lastDeployment` | [Deployment](shapes-1.md#deployment) | body |  | The details of the last deployment of this Amazon DataZone environment. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body |  | The provisioning properties of this Amazon DataZone environment. |
| `deploymentProperties` | [DeploymentProperties](shapes-1.md#deploymentproperties) | body |  | The deployment properties of this Amazon DataZone environment. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint with which this Amazon DataZone environment was created. |
| `environmentConfigurationId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; sensitive | The configuration ID of the environment. |
| `environmentConfigurationName` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The configuration name of the environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateEnvironmentAction`

- Creates an action for the environment, for example, creates a console link for an analytics tool that is available in this environment.
- HTTP: `POST /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions` (success 201)
- CLI: `aws datazone create-environment-action`
- boto3: `create_environment_action` (client `datazone`)
- IAM actions: `datazone:CreateEnvironmentAction`

Request (`CreateEnvironmentActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the environment action is created. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which the environment action is created. |
| `name` | string | body | yes |  | The name of the environment action. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | body | yes |  | The parameters of the environment action. |
| `description` | string | body | no |  | The description of the environment action that is being created in the environment. |

Response (`CreateEnvironmentActionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which the environment action is created. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which the environment is created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment action. |
| `name` | string | body |  | The name of the environment action. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | body |  | The parameters of the environment action. |
| `description` | string | body |  | The description of the environment action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateEnvironmentBlueprint`

- Creates a Amazon DataZone blueprint.
- HTTP: `POST /v2/domains/{domainIdentifier}/environment-blueprints` (success 201)
- CLI: `aws datazone create-environment-blueprint`
- boto3: `create_environment_blueprint` (client `datazone`)
- IAM actions: `datazone:CreateEnvironmentBlueprint`

Request (`CreateEnvironmentBlueprintInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain in which this blueprint is created. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$` | The name of this Amazon DataZone blueprint. |
| `description` | string | body | no | length ..2048; sensitive | The description of the Amazon DataZone blueprint. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body | yes |  | The provisioning properties of this Amazon DataZone blueprint. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body | no |  | The user parameters of this Amazon DataZone blueprint. |
| `blueprintCategory` | [BlueprintCategory](shapes-1.md#blueprintcategory) | body | no |  | The category of the Amazon DataZone blueprint. The only valid value is `TOOLING`, which creates a blueprint that provisions the tooling resources of a project. |

Response (`CreateEnvironmentBlueprintOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of this Amazon DataZone blueprint. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$` | The name of this Amazon DataZone blueprint. |
| `description` | string | body | length ..2048; sensitive | The description of this Amazon DataZone blueprint. |
| `provider` | string | body |  | The provider of this Amazon DataZone blueprint. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body |  | The provisioning properties of this Amazon DataZone blueprint. |
| `deploymentProperties` | [DeploymentProperties](shapes-1.md#deploymentproperties) | body |  | The deployment properties of this Amazon DataZone blueprint. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters of this Amazon DataZone blueprint. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms attached to this Amazon DataZone blueprint. |
| `blueprintCategory` | [BlueprintCategory](shapes-1.md#blueprintcategory) | body |  | The category of the Amazon DataZone blueprint. The only valid value is `TOOLING`, which indicates a blueprint that provisions the tooling resources of a project. |
| `createdAt` | timestamp | body |  | The timestamp at which the environment blueprint was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this blueprint was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateEnvironmentProfile`

- Creates an Amazon DataZone environment profile.
- HTTP: `POST /v2/domains/{domainIdentifier}/environment-profiles` (success 201)
- CLI: `aws datazone create-environment-profile`
- boto3: `create_environment_profile` (client `datazone`)
- IAM actions: `datazone:CreateEnvironmentProfile`

Request (`CreateEnvironmentProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this environment profile is created. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of this Amazon DataZone environment profile. |
| `description` | string | body | no | length ..2048; sensitive | The description of this Amazon DataZone environment profile. |
| `environmentBlueprintIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint with which this environment profile is created. |
| `projectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project in which to create the environment profile. |
| `userParameters` | list<[EnvironmentParameter](shapes-1.md#environmentparameter)> | body | no |  | The user parameters of this Amazon DataZone environment profile. |
| `awsAccountId` | string | body | no | pattern `^\d{12}$` | The Amazon Web Services account in which the Amazon DataZone environment is created. |
| `awsAccountRegion` | string | body | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region in which this environment profile is created. |

Response (`CreateEnvironmentProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{0,36}$` | The ID of this Amazon DataZone environment profile. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this environment profile is created. |
| `awsAccountId` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID in which this Amazon DataZone environment profile is created. |
| `awsAccountRegion` | string | body | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region in which this Amazon DataZone environment profile is created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created this environment profile. |
| `createdAt` | timestamp | body |  | The timestamp of when this environment profile was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this environment profile was updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of this Amazon DataZone environment profile. |
| `description` | string | body | length ..2048; sensitive | The description of this Amazon DataZone environment profile. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint with which this environment profile is created. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project in which this environment profile is created. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters of this Amazon DataZone environment profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateFormType`

- Creates a metadata form type.<br>Prerequisites:<br>- The domain must exist and be in an `ENABLED` state.<br>- The owning project must exist and be accessible.<br>- The name must be unique within the domain.<br>For custom form types, to indicate that a field should be searchable, annotate it with `@amazon.datazone#searchable`. By default, searchable fields are indexed for semantic search, where related query terms will match the attribute value even if they are not stemmed or keyword matches. To indicate that a field should be indexed for lexical search (which disables semantic search but supports stemmed and partial matches), annotate it with `@amazon.datazone#searchable(modes:["LEXICAL"])`. To indicate that a field should be indexed for technical identifier search (for more information on technical identifier search, see: [https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/](https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/)), annotate it with `@amazon.datazone#searchable(modes:["TECHNICAL"])`.<br>To denote that a field will store glossary term ids (which are filterable via the Search/SearchListings APIs), annotate it with `@amazon.datazone#glossaryterm("${GLOSSARY_ID}")`, where `${GLOSSARY_ID}` is the id of the glossary that the glossary terms stored in the field belong to.
- HTTP: `POST /v2/domains/{domainIdentifier}/form-types` (success 201)
- CLI: `aws datazone create-form-type`
- boto3: `create_form_type` (client `datazone`)
- IAM actions: `datazone:CreateFormType`

Request (`CreateFormTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this metadata form type is created. |
| `name` | string | body | yes | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of this Amazon DataZone metadata form type. |
| `model` | [Model](shapes-2.md#model) | body | yes | sensitive | The model of this Amazon DataZone metadata form type. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project that owns this metadata form type. |
| `status` | [FormTypeStatus](shapes-1.md#formtypestatus) | body | no |  | The status of this Amazon DataZone metadata form type. |
| `description` | string | body | no | length ..2048; sensitive | The description of this Amazon DataZone metadata form type. |

Response (`CreateFormTypeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this metadata form type is created. |
| `name` | string | body | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of this Amazon DataZone metadata form type. |
| `revision` | string | body | length 1..64 | The revision of this Amazon DataZone metadata form type. |
| `description` | string | body | length ..2048; sensitive | The description of this Amazon DataZone metadata form type. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns this Amazon DataZone metadata form type. |
| `originDomainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this metadata form type was originally created. |
| `originProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project in which this Amazon DataZone metadata form type was originally created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateGlossary`

- Creates an Amazon DataZone business glossary.<br>Specifies that this is a create glossary policy.<br>A glossary serves as the central repository for business terminology and definitions within an organization. It helps establish and maintain a common language across different departments and teams, reducing miscommunication and ensuring consistent interpretation of business concepts. Glossaries can include hierarchical relationships between terms, cross-references, and links to actual data assets, making them invaluable for both business users and technical teams trying to understand and use data correctly.<br>Prerequisites:<br>- Domain must exist and be in an active state.<br>- Owning project must exist and be accessible by the caller.<br>- The glossary name must be unique within the domain.
- HTTP: `POST /v2/domains/{domainIdentifier}/glossaries` (success 201)
- CLI: `aws datazone create-glossary`
- boto3: `create_glossary` (client `datazone`)
- IAM actions: `datazone:CreateGlossary`
- Idempotent

Request (`CreateGlossaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary is created. |
| `name` | string | body | yes | length 1..256; sensitive | The name of this business glossary. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that currently owns business glossary. |
| `description` | string | body | no | length ..4096; sensitive | The description of this business glossary. |
| `status` | [GlossaryStatus](shapes-2.md#glossarystatus) | body | no |  | The status of this business glossary. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | no | length 1..1 | The usage restriction of the restricted glossary. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateGlossaryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary is created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of this business glossary. |
| `name` | string | body | length 1..256; sensitive | The name of this business glossary. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that currently owns this business glossary. |
| `description` | string | body | length ..4096; sensitive | The description of this business glossary. |
| `status` | [GlossaryStatus](shapes-2.md#glossarystatus) | body |  | The status of this business glossary. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | length 1..1 | The usage restriction of the restricted glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateGlossaryTerm`

- Creates a business glossary term.<br>A glossary term represents an individual entry within the Amazon DataZone glossary, serving as a standardized definition for a specific business concept or data element. Each term can include rich metadata such as detailed definitions, synonyms, related terms, and usage examples. Glossary terms can be linked directly to data assets, providing business context to technical data elements. This linking capability helps users understand the business meaning of data fields and ensures consistent interpretation across different systems and teams. Terms can also have relationships with other terms, creating a semantic network that reflects the complexity of business concepts.<br>Prerequisites:<br>- Domain must exist.<br>- Glossary must exist.<br>- The term name must be unique within the glossary.<br>- Ensure term does not conflict with existing terms in hierarchy.
- HTTP: `POST /v2/domains/{domainIdentifier}/glossary-terms` (success 201)
- CLI: `aws datazone create-glossary-term`
- boto3: `create_glossary_term` (client `datazone`)
- IAM actions: `datazone:CreateGlossaryTerm`
- Idempotent

Request (`CreateGlossaryTermInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary term is created. |
| `glossaryIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary in which this term is created. |
| `name` | string | body | yes | length 1..256; sensitive | The name of this business glossary term. |
| `status` | [GlossaryTermStatus](shapes-2.md#glossarytermstatus) | body | no |  | The status of this business glossary term. |
| `shortDescription` | string | body | no | length ..1024; sensitive | The short description of this business glossary term. |
| `longDescription` | string | body | no | length ..4096; sensitive | The long description of this business glossary term. |
| `termRelations` | [TermRelations](shapes-4.md#termrelations) | body | no |  | The term relations of this business glossary term. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateGlossaryTermOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of this business glossary term. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary term is created. |
| `glossaryId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary in which this term is created. |
| `name` | string | body | length 1..256; sensitive | The name of this business glossary term. |
| `status` | [GlossaryTermStatus](shapes-2.md#glossarytermstatus) | body |  | The status of this business glossary term. |
| `shortDescription` | string | body | length ..1024; sensitive | The short description of this business glossary term. |
| `longDescription` | string | body | length ..4096; sensitive | The long description of this business glossary term. |
| `termRelations` | [TermRelations](shapes-4.md#termrelations) | body |  | The term relations of this business glossary term. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | length 1..1 | The usage restriction of the restricted glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateGroupProfile`

- Creates a group profile in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/group-profiles` (success 201)
- CLI: `aws datazone create-group-profile`
- boto3: `create_group_profile` (client `datazone`)
- IAM actions: `datazone:CreateGroupProfile`
- Idempotent

Request (`CreateGroupProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the group profile is created. |
| `groupIdentifier` | string | body | no | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  ]+)` | The identifier of the group for which the group profile is created. |
| `rolePrincipalArn` | string | body | no |  | The ARN of the IAM role that will be associated with the group profile. This role defines the permissions that group members will assume when accessing Amazon DataZone resources. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateGroupProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the group profile is created. |
| `id` | string | body | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the group profile. |
| `status` | [GroupProfileStatus](shapes-2.md#groupprofilestatus) | body |  | The status of the group profile. |
| `groupName` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9+=,.@-]+$`; sensitive | The name of the group for which group profile is created. |
| `rolePrincipalArn` | string | body |  | The ARN of the IAM role principal. This role is associated with the group profile. |
| `rolePrincipalId` | string | body |  | The unique identifier of the IAM role principal. This principal is associated with the group profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateListingChangeSet`

- Publishes a listing (a record of an asset at a given time) or removes a listing from the catalog.
- HTTP: `POST /v2/domains/{domainIdentifier}/listings/change-set` (success 200)
- CLI: `aws datazone create-listing-change-set`
- boto3: `create_listing_change_set` (client `datazone`)
- IAM actions: `datazone:CreateListingChangeSet`

Request (`CreateListingChangeSetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain. |
| `entityIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset. |
| `entityType` | [EntityType](shapes-1.md#entitytype) | body | yes |  | The type of an entity. |
| `entityRevision` | string | body | no | length 1..64 | The revision of an asset. |
| `action` | [ChangeAction](shapes-1.md#changeaction) | body | yes |  | Specifies whether to publish or unpublish a listing. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateListingChangeSetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `listingId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the listing (a record of an asset at a given time). |
| `listingRevision` | string | body | length 1..64 | The revision of a listing. |
| `status` | [ListingStatus](shapes-2.md#listingstatus) | body |  | Specifies the status of the listing. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateNotebook`

- Creates a [notebook](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio. A notebook is a collaborative document within a project that contains code cells for interactive computing.
- HTTP: `POST /v2/domains/{domainIdentifier}/notebooks` (success 201)
- CLI: `aws datazone create-notebook`
- boto3: `create_notebook` (client `datazone`)
- IAM actions: `datazone:CreateNotebook`
- Idempotent

Request (`CreateNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which to create the notebook. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `name` | string | body | yes | length 1..256; sensitive | The name of the notebook. The name must be between 1 and 256 characters. |
| `description` | string | body | no | length ..2048; sensitive | The description of the notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body | no |  | The type of the notebook. |
| `metadata` | map<string, string> | body | no | length ..50 | The metadata for the notebook, specified as key-value pairs. You can specify up to 50 entries, with keys up to 128 characters and values up to 1024 characters. |
| `parameters` | map<string, string> | body | no | length ..50; sensitive | The sensitive parameters for the notebook, specified as key-value pairs. You can specify up to 50 entries, with keys up to 128 characters and values up to 1024 characters. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`CreateNotebookOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `name` | string | body | length 1..256; sensitive | The name of the notebook. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `cellOrder` | list<[CellInformation](shapes-1.md#cellinformation)> | body | length 0..200 | The ordered list of cells in the notebook. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | body |  | The status of the notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body |  | The type of the notebook. |
| `description` | string | body | length ..2048; sensitive | The description of the notebook. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook was created. |
| `createdBy` | string | body |  | The identifier of the user who created the notebook. |
| `updatedAt` | timestamp | body |  | The timestamp of when the notebook was last updated. |
| `updatedBy` | string | body |  | The identifier of the user who last updated the notebook. |
| `lockedBy` | string | body |  | The identifier of the user who locked the notebook. |
| `lockedAt` | timestamp | body |  | The timestamp of when the notebook was locked. |
| `lockExpiresAt` | timestamp | body |  | The timestamp of when the notebook lock expires. |
| `computeId` | string | body | length ..64 | The identifier of the compute associated with the notebook. |
| `metadata` | map<string, string> | body | length ..50 | The metadata of the notebook. |
| `parameters` | map<string, string> | body | length ..50; sensitive | The sensitive parameters of the notebook. |
| `environmentConfiguration` | [EnvironmentConfig](shapes-3.md#environmentconfig) | body |  | The environment configuration of the notebook. |
| `error` | [NotebookError](shapes-2.md#notebookerror) | body |  | The error details if the notebook creation failed. |
| `gitMetadata` | [GitMetadata](shapes-1.md#gitmetadata) | body |  | The Git metadata associated with the notebook. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateProject`

- Creates an Amazon DataZone project.
- HTTP: `POST /v2/domains/{domainIdentifier}/projects` (success 201)
- CLI: `aws datazone create-project`
- boto3: `create_project` (client `datazone`)
- IAM actions: `datazone:CreateProject`, `iam:PassRole`

Request (`CreateProjectInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this project is created. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the Amazon DataZone project. |
| `description` | string | body | no | length ..2048; sensitive | The description of the Amazon DataZone project. |
| `resourceTags` | map<string, string> | body | no | length ..25 | The resource tags of the project. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms that can be used in this Amazon DataZone project. |
| `domainUnitId` | string | body | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. This parameter is not required and if it is not specified, then the project is created at the root domain unit level. |
| `projectProfileId` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile. |
| `userParameters` | list<[EnvironmentConfigurationUserParameter](shapes-1.md#environmentconfigurationuserparameter)> | body | no |  | The user parameters of the project. |
| `projectCategory` | string | body | no |  | The category of the project. Set to 'ADMIN' designates this as an administrative project for the Amazon DataZone domain. |
| `projectExecutionRole` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The default project IAM role that is used to access project resources and run computes such as Glue and Sagemaker. |
| `membershipAssignments` | list<[ProjectMembershipAssignment](shapes-4.md#projectmembershipassignment)> | body | no |  | The members to be assigned to the project. |

Response (`CreateProjectOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the project was created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project. |
| `description` | string | body | length ..2048; sensitive | The description of the project. |
| `projectStatus` | [ProjectStatus](shapes-3.md#projectstatus) | body |  | The status of the Amazon DataZone project that was created. |
| `failureReasons` | list<[ProjectDeletionError](shapes-3.md#projectdeletionerror)> | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the project. |
| `createdAt` | timestamp | body |  | The timestamp of when the project was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp of when the project was last updated. |
| `resourceTags` | list<[ResourceTag](shapes-3.md#resourcetag)> | body | length ..25 | The resource tags of the project. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms that can be used in the project. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `projectProfileId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The project profile ID. |
| `userParameters` | list<[EnvironmentConfigurationUserParameter](shapes-1.md#environmentconfigurationuserparameter)> | body |  | The user parameters of the project. |
| `environmentDeploymentDetails` | [EnvironmentDeploymentDetails](shapes-2.md#environmentdeploymentdetails) | body |  | The environment deployment details. |
| `projectCategory` | string | body |  | The category of the project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateProjectMembership`

- Creates a project membership in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/projects/{projectIdentifier}/createMembership` (success 201)
- CLI: `aws datazone create-project-membership`
- boto3: `create_project_membership` (client `datazone`)
- IAM actions: `datazone:CreateProjectMembership`

Request (`CreateProjectMembershipInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which project membership is created. |
| `projectIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project for which this project membership was created. |
| `member` | [Member](shapes-2.md#member) | body | yes |  | The project member whose project membership was created. |
| `designation` | [UserDesignation](shapes-4.md#userdesignation) | body | yes |  | The designation of the project membership. |
| `userCreatedDesignationId` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the user-created designation to assign to the project member. Required when `designation` is `USER_CREATED_DESIGNATION`; must not be provided otherwise. |

Response (`CreateProjectMembershipOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateProjectProfile`

- Creates a project profile.
- HTTP: `POST /v2/domains/{domainIdentifier}/project-profiles` (success 201)
- CLI: `aws datazone create-project-profile`
- boto3: `create_project_profile` (client `datazone`)
- IAM actions: `datazone:CreateProjectProfile`

Request (`CreateProjectProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | A domain ID of the project profile. |
| `name` | string | body | yes | length 1..64; pattern `^[\w -]+$`; sensitive | Project profile name. |
| `description` | string | body | no | length ..2048; sensitive | A description of a project profile. |
| `status` | [Status](shapes-3.md#status) | body | no |  | Project profile status. |
| `projectResourceTags` | list<[ResourceTagParameter](shapes-3.md#resourcetagparameter)> | body | no | length ..25 | The resource tags of the project profile. |
| `allowCustomProjectResourceTags` | boolean | body | no |  | Specifies whether custom project resource tags are supported. |
| `projectResourceTagsDescription` | string | body | no | length ..2048; sensitive | Field viewable through the UI that provides a project user with the allowed resource tag specifications. |
| `environmentConfigurations` | list<[EnvironmentConfiguration](shapes-3.md#environmentconfiguration)> | body | no |  | Environment configurations of the project profile. |
| `domainUnitIdentifier` | string | body | no | length 1..256; pattern `^[a-z0-9_\-]+$` | A domain unit ID of the project profile. |

Response (`CreateProjectProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where a project profile is created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | Project profile ID. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | Project profile name. |
| `description` | string | body | length ..2048; sensitive | A project profile description. |
| `status` | [Status](shapes-3.md#status) | body |  | Project profile status. |
| `projectResourceTags` | list<[ResourceTagParameter](shapes-3.md#resourcetagparameter)> | body | length ..25 | The resource tags of the project profile. |
| `allowCustomProjectResourceTags` | boolean | body |  | Specifies whether custom project resource tags are supported. |
| `projectResourceTagsDescription` | string | body | length ..2048; sensitive | Field viewable through the UI that provides a project user with the allowed resource tag specifications. |
| `environmentConfigurations` | list<[EnvironmentConfiguration](shapes-3.md#environmentconfiguration)> | body |  | Environment configurations of a project profile. |
| `createdBy` | string | body |  | A user who created a project profile. |
| `createdAt` | timestamp | body |  | A timestamp at which a project profile is created. |
| `lastUpdatedAt` | timestamp | body |  | A timestamp when a project profile was last updated. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit where a project profile is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateRule`

- Creates a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.
- HTTP: `POST /v2/domains/{domainIdentifier}/rules` (success 201)
- CLI: `aws datazone create-rule`
- boto3: `create_rule` (client `datazone`)
- IAM actions: `datazone:CreateRule`
- Idempotent

Request (`CreateRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the rule is created. |
| `name` | string | body | yes | length 1..256; pattern `^[\w -]+$`; sensitive | The name of the rule. |
| `target` | [RuleTarget](shapes-3.md#ruletarget) | body | yes |  | The target of the rule. |
| `action` | [RuleAction](shapes-3.md#ruleaction) | body | yes |  | The action of the rule. |
| `scope` | [RuleScope](shapes-3.md#rulescope) | body | yes |  | The scope of the rule. |
| `detail` | [RuleDetail](shapes-3.md#ruledetail) | body | yes |  | The detail of the rule. |
| `description` | string | body | no | length ..2048; sensitive | The description of the rule. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule. |
| `name` | string | body | length 1..256; pattern `^[\w -]+$`; sensitive | The name of the rule. |
| `ruleType` | [RuleType](shapes-3.md#ruletype) | body |  | The type of the rule. |
| `target` | [RuleTarget](shapes-3.md#ruletarget) | body |  | The target of the rule. |
| `action` | [RuleAction](shapes-3.md#ruleaction) | body |  | The action of the rule. |
| `scope` | [RuleScope](shapes-3.md#rulescope) | body |  | The scope of the rule. |
| `detail` | [RuleDetail](shapes-3.md#ruledetail) | body |  | The detail of the rule. |
| `targetType` | [RuleTargetType](shapes-3.md#ruletargettype) | body |  | The target type of the rule. |
| `description` | string | body | length ..2048; sensitive | The description of the rule. |
| `createdAt` | timestamp | body |  | The timestamp at which the rule is created. |
| `createdBy` | string | body |  | The user who creates the rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateSubscriptionGrant`

- Creates a subsscription grant in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/subscription-grants` (success 200)
- CLI: `aws datazone create-subscription-grant`
- boto3: `create_subscription_grant` (client `datazone`)
- IAM actions: `datazone:CreateSubscriptionGrant`

Request (`CreateSubscriptionGrantInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription grant is created. |
| `environmentIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which the subscription grant is created. |
| `subscriptionTargetIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target for which the subscription grant is created. |
| `grantedEntity` | [GrantedEntityInput](shapes-2.md#grantedentityinput) | body | yes |  | The entity to which the subscription is to be granted. |
| `assetTargetNames` | list<[AssetTargetNameMap](shapes-1.md#assettargetnamemap)> | body | no |  | The names of the assets for which the subscription grant is created. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |
| `subscribedPrincipal` | [SubscribedPrincipalInput](shapes-3.md#subscribedprincipalinput) | body | no |  | The principal to which the subscription grant is given. |
| `subscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body | no |  | The location in which the subscription grant is fulfilled. If you don't specify a location, the grant is fulfilled in place, in the same account and Region as the published resource. If you specify a location, you must provide both the account ID and the Region. |

Response (`CreateSubscriptionGrantOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription grant. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription grant. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription grant. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription grant is created. |
| `createdAt` | timestamp | body |  | A timestamp of when the subscription grant is created. |
| `updatedAt` | timestamp | body |  | A timestamp of when the subscription grant was updated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID for which subscription grant is created. |
| `subscriptionTargetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target for which the subscription grant is created. |
| `grantedEntity` | [GrantedEntity](shapes-2.md#grantedentity) | body |  | The entity to which the subscription is granted. |
| `status` | [SubscriptionGrantOverallStatus](shapes-3.md#subscriptiongrantoverallstatus) | body |  | The status of the subscription grant. |
| `assets` | list<[SubscribedAsset](shapes-3.md#subscribedasset)> | body |  | The assets for which the subscription grant is created. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The principal that has the subscription grant. |
| `subscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The location in which the subscription grant is fulfilled. |
| `subscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; deprecated: Multiple subscriptions can exist for a single grant | The identifier of the subscription grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateSubscriptionRequest`

- Creates a subscription request in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/subscription-requests` (success 200)
- CLI: `aws datazone create-subscription-request`
- boto3: `create_subscription_request` (client `datazone`)
- IAM actions: `datazone:CreateSubscriptionRequest`

Request (`CreateSubscriptionRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription request is created. |
| `subscribedPrincipals` | list<[SubscribedPrincipalInput](shapes-3.md#subscribedprincipalinput)> | body | yes | length 1..1 | The Amazon DataZone principals for whom the subscription request is created. |
| `subscribedListings` | list<[SubscribedListingInput](shapes-3.md#subscribedlistinginput)> | body | yes | length 1..1 | The published asset for which the subscription grant is to be created. |
| `requestReason` | string | body | yes | length 1..4096; sensitive | The reason for the subscription request. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |
| `metadataForms` | list<[FormInput](shapes-1.md#forminput)> | body | no |  | The metadata form included in the subscription request. |
| `assetPermissions` | list<[AssetPermission](shapes-3.md#assetpermission)> | body | no |  | The asset permissions of the subscription request. |
| `assetScopes` | list<[AcceptedAssetScope](shapes-1.md#acceptedassetscope)> | body | no |  | The asset scopes of the subscription request. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body | no |  | The default location in which subscription grants for this subscription request are fulfilled. If you don't specify a location, grants are fulfilled in place, in the same account and Region as the published resource. |

Response (`CreateSubscriptionRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription request. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription request. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription request. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in whcih the subscription request is created. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | body |  | The status of the subscription request. |
| `createdAt` | timestamp | body |  | A timestamp of when the subscription request is created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription request was updated. |
| `requestReason` | string | body | length 1..4096; sensitive | The reason for the subscription request. |
| `subscribedPrincipals` | list<[SubscribedPrincipal](shapes-4.md#subscribedprincipal)> | body | length 1..1 | The subscribed principals of the subscription request. |
| `subscribedListings` | list<[SubscribedListing](shapes-3.md#subscribedlisting)> | body | length 1..1 | The published asset for which the subscription grant is to be created. |
| `reviewerId` | string | body |  | The ID of the reviewer of the subscription request. |
| `decisionComment` | string | body | length 1..4096; sensitive | The decision comment of the subscription request. |
| `existingSubscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the existing subscription. |
| `metadataForms` | list<[FormOutput](shapes-1.md#formoutput)> | body |  | The metadata form included in the subscription request. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which subscription grants for this subscription request are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateSubscriptionTarget`

- Creates a subscription target in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets` (success 200)
- CLI: `aws datazone create-subscription-target`
- boto3: `create_subscription_target` (client `datazone`)
- IAM actions: `datazone:CreateSubscriptionTarget`, `iam:PassRole`

Request (`CreateSubscriptionTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which subscription target is created. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which subscription target is created. |
| `name` | string | body | yes | length 1..256; sensitive | The name of the subscription target. |
| `type` | string | body | yes |  | The type of the subscription target. |
| `subscriptionTargetConfig` | list<[SubscriptionTargetForm](shapes-4.md#subscriptiontargetform)> | body | yes |  | The configuration of the subscription target. |
| `authorizedPrincipals` | list<string> | body | yes | length 1..20 | The authorized principals of the subscription target. |
| `manageAccessRole` | string | body | yes | pattern `^arn:aws(\|-cn\|-us-gov):iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The manage access role that is used to create the subscription target. |
| `applicableAssetTypes` | list<string> | body | yes |  | The asset types that can be included in the subscription target. |
| `provider` | string | body | no |  | The provider of the subscription target. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |
| `subscriptionGrantCreationMode` | [SubscriptionGrantCreationMode](shapes-3.md#subscriptiongrantcreationmode) | body | no |  | Determines the subscription grant creation mode for this target, defining if grants are auto-created upon subscription approval or managed manually. |

Response (`CreateSubscriptionTargetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target. |
| `authorizedPrincipals` | list<string> | body | length 1..20 | The authorised principals of the subscription target. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription target was created. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | ??? |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which the subscription target was created. |
| `name` | string | body | length 1..256; sensitive | The name of the subscription target. |
| `type` | string | body |  | The type of the subscription target. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription target. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription target. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription target was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription target was updated. |
| `manageAccessRole` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The manage access role with which the subscription target was created. |
| `applicableAssetTypes` | list<string> | body |  | The asset types that can be included in the subscription target. |
| `subscriptionTargetConfig` | list<[SubscriptionTargetForm](shapes-4.md#subscriptiontargetform)> | body |  | The configuration of the subscription target. |
| `provider` | string | body |  | The provider of the subscription target. |
| `subscriptionGrantCreationMode` | [SubscriptionGrantCreationMode](shapes-3.md#subscriptiongrantcreationmode) | body |  | Determines the subscription grant creation mode for this target, defining if grants are auto-created upon subscription approval or managed manually. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `CreateSubscriptionGrant`: `subscriptionId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Multiple subscriptions can exist for a single grant").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/datazone/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datazone/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
