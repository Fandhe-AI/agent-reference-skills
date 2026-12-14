---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json
---

# Amazon Bedrock operations (bedrock) (part 3/3)

## Signature / Usage

Operations of `bedrock` (sdkId `Bedrock`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListTrustedAccessPrograms`, built from the `smithy.api#http` trait; no values or body.

```http
GET /trusted-access-programs HTTP/1.1
```

## Options / Props

### `ListTrustedAccessPrograms`

- Lists all trusted access programs visible to your account, ordered by program ID. Amazon Bedrock resolves participation for your account and its current organization. If you specify a project, Amazon Bedrock resolves participation for the project, including inheritance from the account and organization. Archived projects remain readable until they expire. Amazon Bedrock returns all visible programs in one response.
- HTTP: `GET /trusted-access-programs` (success 200)
- CLI: `aws bedrock list-trusted-access-programs`
- boto3: `list_trusted_access_programs` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListTrustedAccessPrograms`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `programSummaries`
- Read-only

Request (`ListTrustedAccessProgramsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | query `projectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Reserved for future pagination support. Currently ignored; the response includes all visible programs. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | Reserved for future pagination support. Omit this field. |

Response (`ListTrustedAccessProgramsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `programSummaries` | list<[TrustedAccessProgramSummary](shapes-3.md#trustedaccessprogramsummary)> | body |  | All visible programs with resolved participation, ordered by program ID. Always present, including an empty array when no programs are visible. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Reserved for future pagination support. Currently omitted because the response contains the complete list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutAccountDataRetention`

- Sets the account-wide data retention mode for Amazon Bedrock.
- HTTP: `PUT /data-retention` (success 200)
- CLI: `aws bedrock put-account-data-retention`
- boto3: `put_account_data_retention` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:PutAccountDataRetention`
- Idempotent

Request (`PutAccountDataRetentionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mode` | [DataRetentionMode](shapes-1.md#dataretentionmode) | body | yes |  | The data retention mode to set for the account. |

Response (`PutAccountDataRetentionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mode` | [DataRetentionMode](shapes-1.md#dataretentionmode) | body |  | The data retention mode set for the account. |
| `updatedAt` | timestamp | body |  | The time at which the data retention mode was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutAccountDataRetentionStorage`

- Creates or replaces the calling account's retention storage record for a model provider. Amazon Bedrock identifies the account from your authenticated request. Requires resolved trusted access eligibility for a storage-capable program of the provider at a covering scope; otherwise returns ConflictException. Writes replace the whole record; the last write wins.<br>For `customer_managed` destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.
- HTTP: `PUT /v1/data_retention/storage/{modelProvider}` (success 200)
- CLI: `aws bedrock put-account-data-retention-storage`
- boto3: `put_account_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:PutAccountDataRetentionStorage`
- Idempotent

Request (`PutAccountDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body | yes |  | Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body | no |  | Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed. |

Response (`PutAccountDataRetentionStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scope` | [DataRetentionStorageScope](shapes-1.md#dataretentionstoragescope) | body |  | Scope addressed by the operation that returned this record. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | body |  | Model provider this configuration applies to. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body |  | Where this record delivers retained data. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body |  | The stored destination and key. Present only when storageDestination is customer_managed. |
| `updatedAt` | timestamp | body |  | Time the stored record last changed. |
| `kmsKeyStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the KMS key. Present only when storageDestination is customer_managed. |
| `s3BucketStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the bucket. Present only when storageDestination is customer_managed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutEnforcedGuardrailConfiguration`

- Sets the account-level enforced guardrail configuration.
- HTTP: `PUT /enforcedGuardrailsConfiguration` (success 200)
- CLI: `aws bedrock put-enforced-guardrail-configuration`
- boto3: `put_enforced_guardrail_configuration` (client `bedrock`)
- IAM actions: `bedrock:PutEnforcedGuardrailConfiguration`
- Idempotent

Request (`PutEnforcedGuardrailConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configId` | string | body | no | pattern `^[a-z0-9]+$` | Unique ID for the account enforced configuration. |
| `guardrailInferenceConfig` | [AccountEnforcedGuardrailInferenceInputConfiguration](shapes-3.md#accountenforcedguardrailinferenceinputconfiguration) | body | yes |  | Account-level enforced guardrail input configuration. |

Response (`PutEnforcedGuardrailConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configId` | string | body | pattern `^[a-z0-9]+$` | Unique ID for the account enforced configuration. |
| `updatedAt` | timestamp | body |  | Timestamp. |
| `updatedBy` | string | body |  | The ARN of the role used to update the configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutModelInvocationLoggingConfiguration`

- Set the configuration values for model invocation logging.
- HTTP: `PUT /logging/modelinvocations` (success 200)
- CLI: `aws bedrock put-model-invocation-logging-configuration`
- boto3: `put_model_invocation_logging_configuration` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:PutModelInvocationLoggingConfiguration`, `iam:PassRole`
- Idempotent

Request (`PutModelInvocationLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `loggingConfig` | [LoggingConfig](shapes-3.md#loggingconfig) | body | yes |  | The logging configuration values to set. |

Response (`PutModelInvocationLoggingConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutOrganizationDataRetentionStorage`

- Creates or replaces the organization's retention storage record for a model provider. The organization is resolved from the authenticated caller's management context; the caller must be the organization's management account or a delegated administrator. Requires resolved organization-scope trusted access eligibility for a storage-capable program of the provider; otherwise returns ConflictException. Writes replace the whole record; the last write wins.<br>For `customer_managed` destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.
- HTTP: `PUT /v1/data_retention/organization-storage/{modelProvider}` (success 200)
- CLI: `aws bedrock put-organization-data-retention-storage`
- boto3: `put_organization_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:PutOrganizationDataRetentionStorage`
- Idempotent

Request (`PutOrganizationDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body | yes |  | Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body | no |  | Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed. |

Response (`PutOrganizationDataRetentionStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scope` | [DataRetentionStorageScope](shapes-1.md#dataretentionstoragescope) | body |  | Scope addressed by the operation that returned this record. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | body |  | Model provider this configuration applies to. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body |  | Where this record delivers retained data. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body |  | The stored destination and key. Present only when storageDestination is customer_managed. |
| `updatedAt` | timestamp | body |  | Time the stored record last changed. |
| `kmsKeyStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the KMS key. Present only when storageDestination is customer_managed. |
| `s3BucketStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the bucket. Present only when storageDestination is customer_managed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutProjectDataRetentionStorage`

- Creates or replaces a project's retention storage record for a model provider. The project must be active in this AWS Region and owned by the calling account. A missing or unowned project returns `ResourceNotFoundException`; an archived project returns `ValidationException`.<br>Requires applicable project, account, or organization approval for a storage-capable trusted access program of the provider, with no applicable revocation. Otherwise, the operation returns `ConflictException`. Enrollment is not required to save the configuration.<br>The request replaces the complete stored configuration. The last successful write wins.<br>For `customer_managed` destinations, Amazon Bedrock validates the caller's and service's access to the bucket and key before saving the configuration. The bucket and key must be in the AWS Region where you register the configuration. Validation failures reject the write.
- HTTP: `PUT /v1/projects/{projectIdentifier}/data_retention/storage/{modelProvider}` (success 200)
- CLI: `aws bedrock put-project-data-retention-storage`
- boto3: `put_project_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:PutProjectDataRetentionStorage`
- Idempotent

Request (`PutProjectDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body | yes |  | Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body | no |  | Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed. |

Response (`PutProjectDataRetentionStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scope` | [DataRetentionStorageScope](shapes-1.md#dataretentionstoragescope) | body |  | Scope addressed by the operation that returned this record. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | body |  | Model provider this configuration applies to. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body |  | Where this record delivers retained data. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body |  | The stored destination and key. Present only when storageDestination is customer_managed. |
| `updatedAt` | timestamp | body |  | Time the stored record last changed. |
| `kmsKeyStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the KMS key. Present only when storageDestination is customer_managed. |
| `s3BucketStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the bucket. Present only when storageDestination is customer_managed. |
| `projectArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | ARN of the configured project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutResourcePolicy`

- Adds a resource policy for a Bedrock resource.
- HTTP: `POST /resource-policy` (success 201)
- CLI: `aws bedrock put-resource-policy`
- boto3: `put_resource_policy` (client `bedrock`)
- IAM actions: `bedrock:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..255 | The ARN of the Bedrock resource to which this resource policy applies. |
| `resourcePolicy` | string | body | yes | length 1..20480; pattern `^[\t\n\r -ÿ]+$` | The JSON string representing the Bedrock resource policy. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 1..255 | The ARN of the Bedrock resource to which this resource policy applies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutTrustedAccessProgramAccountEnrollment`

- Sets your account's enrollment preference for a trusted access program. Amazon Bedrock identifies the account from your authenticated request. To enable enrollment, your account needs applicable approval and no applicable revocation, including when you repeat an enabled setting. Otherwise, Amazon Bedrock returns `ConflictException` and preserves the stored setting. With the required permissions, you can set `disabled` or `inherit` even if your account is ineligible or its eligibility is revoked.
- HTTP: `PUT /trusted-access-programs/{programIdentifier}/account-enrollment` (success 200)
- CLI: `aws bedrock put-trusted-access-program-account-enrollment`
- boto3: `put_trusted_access_program_account_enrollment` (client `bedrock`)
- IAM actions: `bedrock:PutTrustedAccessProgramAccountEnrollment`
- Idempotent

Request (`PutTrustedAccessProgramAccountEnrollmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | The identifier of the trusted access program. |
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body | yes |  | The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt. |

Response (`PutTrustedAccessProgramAccountEnrollmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt. |
| `updatedAt` | timestamp | body |  | The time the stored enrollment setting last changed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutTrustedAccessProgramOrganizationEnrollment`

- Sets the current organization's enrollment preference for a trusted access program. The organization and payer account are derived from the authenticated context. Every write requires operation permission and management-account or Bedrock-specific delegated-administrator authority. Enabling requires approval and no revocation for the organization, including when repeating an enabled setting; otherwise returns ConflictException and preserves the stored setting. Account approval alone is insufficient. If you have the required permissions, you can set the enrollment preference to `disabled` or `inherit` even if your organization is ineligible or its eligibility is revoked.
- HTTP: `PUT /trusted-access-programs/{programIdentifier}/organization-enrollment` (success 200)
- CLI: `aws bedrock put-trusted-access-program-organization-enrollment`
- boto3: `put_trusted_access_program_organization_enrollment` (client `bedrock`)
- IAM actions: `bedrock:PutTrustedAccessProgramOrganizationEnrollment`
- Idempotent

Request (`PutTrustedAccessProgramOrganizationEnrollmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | The identifier of the trusted access program. |
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body | yes |  | The enrollment preference to store for the organization. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt. |

Response (`PutTrustedAccessProgramOrganizationEnrollmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt. |
| `updatedAt` | timestamp | body |  | The time the stored enrollment setting last changed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutTrustedAccessProgramProjectEnrollment`

- Sets a named project's enrollment preference for a trusted access program. The project must be active in this Region and owned by the calling account. Enabling requires applicable project, account, or organization approval and no applicable revocation, including when repeating an enabled setting; otherwise returns ConflictException and preserves the stored setting. Authorized disable and inherit writes are allowed while ineligible or revoked. Archived projects reject all writes with ValidationException.
- HTTP: `PUT /trusted-access-programs/{programIdentifier}/project-enrollment/{projectIdentifier}` (success 200)
- CLI: `aws bedrock put-trusted-access-program-project-enrollment`
- boto3: `put_trusted_access_program_project_enrollment` (client `bedrock`)
- IAM actions: `bedrock:PutTrustedAccessProgramProjectEnrollment`
- Idempotent

Request (`PutTrustedAccessProgramProjectEnrollmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | The identifier of the trusted access program. |
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The id or ARN of the named Bedrock project. The default project is not supported; use PutTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException. |
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body | yes |  | The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt. |

Response (`PutTrustedAccessProgramProjectEnrollmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt. |
| `updatedAt` | timestamp | body |  | The time the stored enrollment setting last changed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutUseCaseForModelAccess`

- Put usecase for model access.
- HTTP: `POST /use-case-for-model-access` (success 201)
- CLI: `aws bedrock put-use-case-for-model-access`
- boto3: `put_use_case_for_model_access` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:PutUseCaseForModelAccess`

Request (`PutUseCaseForModelAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `formData` | blob | body | yes | length 10..16384 | Put customer profile Request. |

Response (`PutUseCaseForModelAccessResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `RegisterMarketplaceModelEndpoint`

- Registers an existing Amazon SageMaker endpoint with Amazon Bedrock Marketplace, allowing it to be used with Amazon Bedrock APIs.
- HTTP: `POST /marketplace-model/endpoints/{endpointIdentifier}/registration` (success 200)
- CLI: `aws bedrock register-marketplace-model-endpoint`
- boto3: `register_marketplace_model_endpoint` (client `bedrock`)
- IAM actions: `bedrock:RegisterMarketplaceModelEndpoint`

Request (`RegisterMarketplaceModelEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `endpointIdentifier` | string | uri | yes | length ..2048 | The ARN of the Amazon SageMaker endpoint you want to register with Amazon Bedrock Marketplace. |
| `modelSourceIdentifier` | string | body | yes | length ..2048; pattern `arn:aws:sagemaker:.*:hub-content/SageMakerPublicHub/Model/.*` | The ARN of the model from Amazon Bedrock Marketplace that is deployed on the endpoint. |

Response (`RegisterMarketplaceModelEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `marketplaceModelEndpoint` | [MarketplaceModelEndpoint](shapes-3.md#marketplacemodelendpoint) | body |  | Details about the registered endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-3.md#serviceunavailableexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartAutomatedReasoningPolicyBuildWorkflow`

- Starts a new build workflow for an Automated Reasoning policy. This initiates the process of analyzing source documents and generating policy rules, variables, and types.
- HTTP: `POST /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowType}/start` (success 200)
- CLI: `aws bedrock start-automated-reasoning-policy-build-workflow`
- boto3: `start_automated_reasoning_policy_build_workflow` (client `bedrock`)
- IAM actions: `bedrock:StartAutomatedReasoningPolicyBuildWorkflow`

Request (`StartAutomatedReasoningPolicyBuildWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to start the build workflow. |
| `buildWorkflowType` | [AutomatedReasoningPolicyBuildWorkflowType](shapes-1.md#automatedreasoningpolicybuildworkflowtype) | uri | yes |  | The type of build workflow to start (e.g., DOCUMENT_INGESTION for processing new documents, POLICY_REPAIR for fixing existing policies). |
| `clientRequestToken` | string | header `x-amz-client-token` | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than once. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an error. |
| `sourceContent` | [AutomatedReasoningPolicyBuildWorkflowSource](shapes-1.md#automatedreasoningpolicybuildworkflowsource) | payload | yes |  | The source content for the build workflow, such as documents to analyze or repair instructions for existing policies. |

Response (`StartAutomatedReasoningPolicyBuildWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `buildWorkflowId` | string | body | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the newly started build workflow. Use this ID to track the workflow's progress and retrieve its results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartAutomatedReasoningPolicyTestWorkflow`

- Initiates a test workflow to validate Automated Reasoning policy tests. The workflow executes the specified tests against the policy and generates validation results.
- HTTP: `POST /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-workflows` (success 200)
- CLI: `aws bedrock start-automated-reasoning-policy-test-workflow`
- boto3: `start_automated_reasoning_policy_test_workflow` (client `bedrock`)
- IAM actions: `bedrock:InvokeAutomatedReasoningPolicy`, `bedrock:StartAutomatedReasoningPolicyTestWorkflow`

Request (`StartAutomatedReasoningPolicyTestWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy to test. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The build workflow identifier. The build workflow must show a `COMPLETED` status before running tests. |
| `testCaseIds` | list<string> | body | no | length 1..1 | The list of test identifiers to run. If not provided, all tests for the policy are run. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an error. |

Response (`StartAutomatedReasoningPolicyTestWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the policy for which the test workflow was started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartTrustedAccessProgramAccountApplication`

- Prepare a provider application handoff for the calling account. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.
- HTTP: `POST /trusted-access-programs/{programIdentifier}/account-application` (success 200)
- CLI: `aws bedrock start-trusted-access-program-account-application`
- boto3: `start_trusted_access_program_account_application` (client `bedrock`)
- IAM actions: `bedrock:StartTrustedAccessProgramAccountApplication`

Request (`StartTrustedAccessProgramAccountApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | Identifier of the trusted access program. |

Response (`StartTrustedAccessProgramAccountApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | [TrustedAccessProgramApplicationResult](shapes-3.md#trustedaccessprogramapplicationresult) | body |  | Provider handoff for the calling account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartTrustedAccessProgramOrganizationApplication`

- Prepare a provider application handoff for the calling account's current organization. Requires operation permission and management-account or Bedrock-specific delegated-administrator authority. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.
- HTTP: `POST /trusted-access-programs/{programIdentifier}/organization-application` (success 200)
- CLI: `aws bedrock start-trusted-access-program-organization-application`
- boto3: `start_trusted_access_program_organization_application` (client `bedrock`)
- IAM actions: `bedrock:StartTrustedAccessProgramOrganizationApplication`

Request (`StartTrustedAccessProgramOrganizationApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | Identifier of the trusted access program. |

Response (`StartTrustedAccessProgramOrganizationApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | [TrustedAccessProgramApplicationResult](shapes-3.md#trustedaccessprogramapplicationresult) | body |  | Provider handoff for the calling account's current organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartTrustedAccessProgramProjectApplication`

- Prepare a provider application handoff for a named project. The project must be active in this Region and owned by the calling account. Archived projects return ValidationException. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.
- HTTP: `POST /trusted-access-programs/{programIdentifier}/project-application/{projectIdentifier}` (success 200)
- CLI: `aws bedrock start-trusted-access-program-project-application`
- boto3: `start_trusted_access_program_project_application` (client `bedrock`)
- IAM actions: `bedrock:StartTrustedAccessProgramProjectApplication`

Request (`StartTrustedAccessProgramProjectApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | Identifier of the trusted access program. |
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The id or ARN of the named Bedrock project. The default project is not supported; use StartTrustedAccessProgramAccountApplication for an account-level application. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException. |

Response (`StartTrustedAccessProgramProjectApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | [TrustedAccessProgramApplicationResult](shapes-3.md#trustedaccessprogramapplicationresult) | body |  | Provider handoff for the named project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopAdvancedPromptOptimizationJob`

- Stops an advanced prompt optimization job that is in progress.
- HTTP: `POST /advanced-prompt-optimization-jobs/{jobIdentifier}/stop` (success 200)
- CLI: `aws bedrock stop-advanced-prompt-optimization-job`
- boto3: `stop_advanced_prompt_optimization_job` (client `bedrock`)
- IAM actions: `bedrock:StopAdvancedPromptOptimizationJob`

Request (`StopAdvancedPromptOptimizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^((arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/)?[a-z0-9]{12})$` | The ARN or ID of the advanced prompt optimization job to stop. |

Response (`StopAdvancedPromptOptimizationJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopEvaluationJob`

- Stops an evaluation job that is current being created or running.
- HTTP: `POST /evaluation-job/{jobIdentifier}/stop` (success 200)
- CLI: `aws bedrock stop-evaluation-job`
- boto3: `stop_evaluation_job` (client `bedrock`)
- IAM actions: `bedrock:StopEvaluationJob`

Request (`StopEvaluationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12})$`; sensitive | The Amazon Resource Name (ARN) of the evaluation job you want to stop. |

Response (`StopEvaluationJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopModelCustomizationJob`

- Stops an active model customization job. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /model-customization-jobs/{jobIdentifier}/stop` (success 200)
- CLI: `aws bedrock stop-model-customization-job`
- boto3: `stop_model_customization_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:StopModelCustomizationJob`
- Idempotent

Request (`StopModelCustomizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-customization-job/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*)$` | Job identifier of the job to stop. |

Response (`StopModelCustomizationJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopModelInvocationJob`

- Stops a batch inference job. You're only charged for tokens that were already processed. For more information, see [Stop a batch inference job](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-stop.html).
- HTTP: `POST /model-invocation-job/{jobIdentifier}/stop` (success 200)
- CLI: `aws bedrock stop-model-invocation-job`
- boto3: `stop_model_invocation_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:StopModelInvocationJob`

Request (`StopModelInvocationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^((arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-invocation-job/)?[a-z0-9]{12})$` | The Amazon Resource Name (ARN) of the batch inference job to stop. |

Response (`StopModelInvocationJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `TagResource`

- Associate tags with a resource. For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /tagResource` (success 200)
- CLI: `aws bedrock tag-resource`
- boto3: `tag_resource` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | body | yes | length 20..1011; pattern `(^[a-zA-Z0-9][a-zA-Z0-9\-]*$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported)/[a-z0-9]{12}$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:([0-9]{12}\|)((:(fine-tuning-job\|model-customization-job\|custom-model)/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12})$)\|(:guardrail/[a-z0-9]+$)\|(:automated-reasoning-policy/[a-zA-Z0-9]+(:[a-zA-Z0-9]+)?$)\|(:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)\|(:project/(proj_[a-z2-7]{20}\|default)$)\|(:(provisioned-model\|model-invocation-job\|model-evaluation-job\|evaluation-job\|model-import-job\|imported-model\|async-invoke\|provisioned-model-v2\|provisioned-model-reservation\|prompt-router\|custom-model-deployment)/[a-z0-9]{12}$)))` | The Amazon Resource Name (ARN) of the resource to tag. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | yes | length 0..200 | Tags to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Remove one or more tags from a resource. For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /untagResource` (success 200)
- CLI: `aws bedrock untag-resource`
- boto3: `untag_resource` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | body | yes | length 20..1011; pattern `(^[a-zA-Z0-9][a-zA-Z0-9\-]*$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported)/[a-z0-9]{12}$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:([0-9]{12}\|)((:(fine-tuning-job\|model-customization-job\|custom-model)/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12})$)\|(:guardrail/[a-z0-9]+$)\|(:automated-reasoning-policy/[a-zA-Z0-9]+(:[a-zA-Z0-9]+)?$)\|(:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)\|(:project/(proj_[a-z2-7]{20}\|default)$)\|(:(provisioned-model\|model-invocation-job\|model-evaluation-job\|evaluation-job\|model-import-job\|imported-model\|async-invoke\|provisioned-model-v2\|provisioned-model-reservation\|prompt-router\|custom-model-deployment)/[a-z0-9]{12}$)))` | The Amazon Resource Name (ARN) of the resource to untag. |
| `tagKeys` | list<string> | body | yes | length 0..200 | Tag keys of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAutomatedReasoningPolicy`

- Updates an existing Automated Reasoning policy with new rules, variables, or configuration. This creates a new version of the policy while preserving the previous version.
- HTTP: `PATCH /automated-reasoning-policies/{policyArn}` (success 200)
- CLI: `aws bedrock update-automated-reasoning-policy`
- boto3: `update_automated_reasoning_policy` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UpdateAutomatedReasoningPolicy`
- Idempotent

Request (`UpdateAutomatedReasoningPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy to update. This must be the ARN of a draft policy. |
| `policyDefinition` | [AutomatedReasoningPolicyDefinition](shapes-1.md#automatedreasoningpolicydefinition) | body | yes |  | The updated policy definition containing the formal logic rules, variables, and types. |
| `name` | string | body | no | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The updated name for the Automated Reasoning policy. |
| `description` | string | body | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The updated description for the Automated Reasoning policy. |

Response (`UpdateAutomatedReasoningPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the updated policy. |
| `name` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The updated name of the policy. |
| `definitionHash` | string | body | length 128..128; pattern `^[0-9a-z]{128}$` | The hash of the updated policy definition. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAutomatedReasoningPolicyAnnotations`

- Updates the annotations for an Automated Reasoning policy build workflow. This allows you to modify extracted rules, variables, and types before finalizing the policy.
- HTTP: `PATCH /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations` (success 200)
- CLI: `aws bedrock update-automated-reasoning-policy-annotations`
- boto3: `update_automated_reasoning_policy_annotations` (client `bedrock`)
- IAM actions: `bedrock:UpdateAutomatedReasoningPolicyAnnotations`

Request (`UpdateAutomatedReasoningPolicyAnnotationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to update. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow whose annotations you want to update. |
| `annotations` | list<[AutomatedReasoningPolicyAnnotation](shapes-1.md#automatedreasoningpolicyannotation)> | body | yes | length 0..10 | The updated annotations containing modified rules, variables, and types for the policy. |
| `lastUpdatedAnnotationSetHash` | string | body | yes | length 128..128; pattern `^[0-9a-z]{128}$` | The hash value of the annotation set that you're updating. This is used for optimistic concurrency control to prevent conflicting updates. |

Response (`UpdateAutomatedReasoningPolicyAnnotationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `buildWorkflowId` | string | body | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow. |
| `annotationSetHash` | string | body | length 128..128; pattern `^[0-9a-z]{128}$` | The new hash value representing the updated state of the annotations. |
| `updatedAt` | timestamp | body |  | The timestamp when the annotations were updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAutomatedReasoningPolicyTestCase`

- Updates an existing Automated Reasoning policy test. You can modify the content, query, expected result, and confidence threshold.
- HTTP: `PATCH /automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}` (success 200)
- CLI: `aws bedrock update-automated-reasoning-policy-test-case`
- boto3: `update_automated_reasoning_policy_test_case` (client `bedrock`)
- IAM actions: `bedrock:UpdateAutomatedReasoningPolicyTestCase`
- Idempotent

Request (`UpdateAutomatedReasoningPolicyTestCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test. |
| `testCaseId` | string | uri | yes | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the test to update. |
| `guardContent` | string | body | yes | length ..2048; sensitive | The updated content to be validated by the Automated Reasoning policy. |
| `queryContent` | string | body | no | length ..1024; sensitive | The updated input query or prompt that generated the content. |
| `lastUpdatedAt` | timestamp | body | yes |  | The timestamp when the test was last updated. This is used as a concurrency token to prevent conflicting modifications. |
| `expectedAggregatedFindingsResult` | [AutomatedReasoningCheckResult](shapes-1.md#automatedreasoningcheckresult) | body | yes |  | The updated expected result of the Automated Reasoning check. |
| `confidenceThreshold` | double | body | no | range 0..1 | The updated minimum confidence level for logic validation. If null is provided, the threshold will be removed. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. |

Response (`UpdateAutomatedReasoningPolicyTestCaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the policy that contains the updated test. |
| `testCaseId` | string | body | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the updated test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateCustomModelDeployment`

- Updates a custom model deployment with a new custom model. This allows you to deploy updated models without creating new deployment endpoints.
- HTTP: `PATCH /model-customization/custom-model-deployments/{customModelDeploymentIdentifier}` (success 202)
- CLI: `aws bedrock update-custom-model-deployment`
- boto3: `update_custom_model_deployment` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UpdateCustomModelDeployment`
- Idempotent

Request (`UpdateCustomModelDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelArn` | string | body | yes | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | ARN of the new custom model to deploy. This replaces the currently deployed model. |
| `customModelDeploymentIdentifier` | string | uri | yes | length 1..93; pattern `^(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|^([0-9a-zA-Z][_-]?){1,63}$` | Identifier of the custom model deployment to update with the new custom model. |

Response (`UpdateCustomModelDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customModelDeploymentArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12}$` | ARN of the custom model deployment being updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateGuardrail`

- Updates a guardrail with the values you specify.<br>- Specify a `name` and optional `description`.<br>- Specify messages for when the guardrail successfully blocks a prompt or a model response in the `blockedInputMessaging` and `blockedOutputsMessaging` fields.<br>- Specify topics for the guardrail to deny in the `topicPolicyConfig` object. Each [GuardrailTopicConfig](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GuardrailTopicConfig.html) object in the `topicsConfig` list pertains to one topic.<br>- Give a `name` and `description` so that the guardrail can properly identify the topic.<br>- Specify `DENY` in the `type` field.<br>- (Optional) Provide up to five prompts that you would categorize as belonging to the topic in the `examples` list.<br>- Specify filter strengths for the harmful categories defined in Amazon Bedrock in the `contentPolicyConfig` object. Each [GuardrailContentFilterConfig](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GuardrailContentFilterConfig.html) object in the `filtersConfig` list pertains to a harmful category. For more information, see [Content filters](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-content-filters). For more information about the fields in a content filter, see [GuardrailContentFilterConfig](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GuardrailContentFilterConfig.html).<br>- Specify the category in the `type` field.<br>- Specify the strength of the filter for prompts in the `inputStrength` field and for model responses in the `strength` field of the [GuardrailContentFilterConfig](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GuardrailContentFilterConfig.html).<br>- (Optional) For security, include the ARN of a KMS key in the `kmsKeyId` field.
- HTTP: `PUT /guardrails/{guardrailIdentifier}` (success 202)
- CLI: `aws bedrock update-guardrail`
- boto3: `update_guardrail` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UpdateGuardrail`
- Idempotent

Request (`UpdateGuardrailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `guardrailIdentifier` | string | uri | yes | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail. This can be an ID or the ARN. |
| `name` | string | body | yes | length 1..50; pattern `^[0-9a-zA-Z-_]+$`; sensitive | A name for the guardrail. |
| `description` | string | body | no | length 1..200; sensitive | A description of the guardrail. |
| `topicPolicyConfig` | [GuardrailTopicPolicyConfig](shapes-2.md#guardrailtopicpolicyconfig) | body | no |  | The topic policy to configure for the guardrail. |
| `contentPolicyConfig` | [GuardrailContentPolicyConfig](shapes-2.md#guardrailcontentpolicyconfig) | body | no |  | The content policy to configure for the guardrail. |
| `wordPolicyConfig` | [GuardrailWordPolicyConfig](shapes-2.md#guardrailwordpolicyconfig) | body | no |  | The word policy to configure for the guardrail. |
| `sensitiveInformationPolicyConfig` | [GuardrailSensitiveInformationPolicyConfig](shapes-2.md#guardrailsensitiveinformationpolicyconfig) | body | no |  | The sensitive information policy to configure for the guardrail. |
| `contextualGroundingPolicyConfig` | [GuardrailContextualGroundingPolicyConfig](shapes-2.md#guardrailcontextualgroundingpolicyconfig) | body | no |  | The contextual grounding policy configuration used to update a guardrail. |
| `automatedReasoningPolicyConfig` | [GuardrailAutomatedReasoningPolicyConfig](shapes-2.md#guardrailautomatedreasoningpolicyconfig) | body | no |  | Updated configuration for Automated Reasoning policies associated with the guardrail. |
| `crossRegionConfig` | [GuardrailCrossRegionConfig](shapes-2.md#guardrailcrossregionconfig) | body | no |  | The system-defined guardrail profile that you're using with your guardrail. Guardrail profiles define the destination Amazon Web Services Regions where guardrail inference requests can be automatically routed.<br>For more information, see the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |
| `blockedInputMessaging` | string | body | yes | length 1..500; sensitive | The message to return when the guardrail blocks a prompt. |
| `blockedOutputsMessaging` | string | body | yes | length 1..500; sensitive | The message to return when the guardrail blocks a model response. |
| `kmsKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The ARN of the KMS key with which to encrypt the guardrail. |

Response (`UpdateGuardrailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | body | length ..64; pattern `^[a-z0-9]+$` | The unique identifier of the guardrail |
| `guardrailArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$` | The ARN of the guardrail. |
| `version` | string | body | length 5..5; pattern `^DRAFT$` | The version of the guardrail. |
| `updatedAt` | timestamp | body |  | The date and time at which the guardrail was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateMarketplaceModelEndpoint`

- Updates the configuration of an existing endpoint for a model from Amazon Bedrock Marketplace.
- HTTP: `PATCH /marketplace-model/endpoints/{endpointArn}` (success 200)
- CLI: `aws bedrock update-marketplace-model-endpoint`
- boto3: `update_marketplace_model_endpoint` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UpdateMarketplaceModelEndpoint`, `iam:PassRole`

Request (`UpdateMarketplaceModelEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `endpointArn` | string | uri | yes | length ..2048 | The Amazon Resource Name (ARN) of the endpoint you want to update. |
| `endpointConfig` | [EndpointConfig](shapes-3.md#endpointconfig) | body | yes |  | The new configuration for the endpoint, including the number and type of instances to use. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is listed as not required because Amazon Web Services SDKs automatically generate it for you and set this parameter. If you're not using the Amazon Web Services SDK or the CLI, you must provide this token or the action will fail. |

Response (`UpdateMarketplaceModelEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `marketplaceModelEndpoint` | [MarketplaceModelEndpoint](shapes-3.md#marketplacemodelendpoint) | body |  | Details about the updated endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateProject`

- Updates one mutable project field per call: exactly one of `name` or `dataRetention` must be set. The default project and archived projects cannot be updated.
- HTTP: `POST /projects/{projectIdentifier}` (success 200)
- CLI: `aws bedrock update-project`
- boto3: `update_project` (client `bedrock`)
- IAM actions: `bedrock:UpdateProject`

Request (`UpdateProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The id or ARN of the project to update. |
| `name` | string | body | no | length 1..127; pattern `\S`; sensitive | The project's new display name. Specify this field only when `dataRetention` is omitted. Project names do not have to be unique. |
| `dataRetention` | [ProjectDataRetention](shapes-2.md#projectdataretention) | body | no |  | The project's new data-retention mode. Must be set on its own. |

Response (`UpdateProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The project ID. The account's default project uses `default`; a named project's generated ID starts with `proj_`. |
| `arn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the project. |
| `name` | string | body | length 1..127; pattern `\S`; sensitive | The project's display name. Project names do not have to be unique. |
| `status` | [ProjectStatus](shapes-2.md#projectstatus) | body |  | The project's lifecycle status. |
| `createdAt` | timestamp | body |  | The time the project was created. |
| `archivedAt` | timestamp | body |  | The time the project was archived. |
| `dataRetention` | [ProjectDataRetention](shapes-2.md#projectdataretention) | body |  | The project's data retention setting. A mode of `inherit` defers to the account setting or model default. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateProvisionedModelThroughput`

- Updates the name or associated model for a Provisioned Throughput. For more information, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `PATCH /provisioned-model-throughput/{provisionedModelId}` (success 200)
- CLI: `aws bedrock update-provisioned-model-throughput`
- boto3: `update_provisioned_model_throughput` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UpdateProvisionedModelThroughput`
- Idempotent

Request (`UpdateProvisionedModelThroughputRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provisionedModelId` | string | uri | yes | pattern `^((([0-9a-zA-Z][_-]?)+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}))$` | The Amazon Resource Name (ARN) or name of the Provisioned Throughput to update. |
| `desiredProvisionedModelName` | string | body | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The new name for this Provisioned Throughput. |
| `desiredModelId` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+)$` | The Amazon Resource Name (ARN) of the new model to associate with this Provisioned Throughput. You can't specify this field if this Provisioned Throughput is associated with a base model.<br>If this Provisioned Throughput is associated with a custom model, you can specify one of the following options:<br>- The base model from which the custom model was customized.<br>- Another custom model that was customized from the same base model as the custom model. |

Response (`UpdateProvisionedModelThroughputResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateProject`: `bedrock:UpdateProject` (linked to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_UpdateProject.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bedrock/2023-04-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
