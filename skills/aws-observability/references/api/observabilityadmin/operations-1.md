---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json
---

# CloudWatch Observability Admin Service operations (observabilityadmin)

## Signature / Usage

Operations of `observabilityadmin` (sdkId `ObservabilityAdmin`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCentralizationRuleForOrganization`, built from the `smithy.api#http` trait; no values or body.

```http
POST /CreateCentralizationRuleForOrganization HTTP/1.1
```

## Options / Props

### `CreateCentralizationRuleForOrganization`

- Creates a centralization rule that applies across an Amazon Web Services Organization. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /CreateCentralizationRuleForOrganization`
- CLI: `aws observabilityadmin create-centralization-rule-for-organization`
- boto3: `create_centralization_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateCentralizationRuleForOrganization`, `observabilityadmin:TagResource`

Request (`CreateCentralizationRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleName` | string | body | yes | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | A unique name for the organization-wide centralization rule being created. |
| `Rule` | [CentralizationRule](shapes-1.md#centralizationrule) | body | yes |  | The configuration details for the organization-wide centralization rule, including the source configuration and the destination configuration to centralize telemetry data across the organization. |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value pairs to associate with the organization telemetry rule resource for categorization and management purposes. |

Response (`CreateCentralizationRuleForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the created organization centralization rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateConnector`

- Creates a connector to a third-party cloud provider. With a connector, you can discover resources in the provider and collect their telemetry. Currently, Microsoft Azure is the only supported provider.
- HTTP: `POST /CreateConnector` (success 201)
- CLI: `aws observabilityadmin create-connector`
- boto3: `create_connector` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateConnector`, `observabilityadmin:TagResource`, `iam:PassRole`

Request (`CreateConnectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorConfiguration` | [ConnectorConfiguration](shapes-1.md#connectorconfiguration) | body | yes |  | The configuration for connecting to the third-party cloud provider. |
| `RoleArn` | string | body | yes | length 20..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that CloudWatch assumes to get credentials for the third-party cloud provider. The role must trust the Amazon CloudWatch Observability Admin service principal, `observabilityadmin.amazonaws.com`. The role must also allow `sts:GetWebIdentityToken` for the provider's token exchange audience. |
| `Name` | string | body | yes | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9\-_.]*$` | The name of the connector. The name must be unique in the account and Region (case-sensitive). If another connector already uses the name, the request fails with a `ConflictException`.<br>The name can contain letters, digits, hyphens (-), underscores (\_) and periods (.), and must start with a letter. |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags that you want to apply to the connector. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$`; sensitive | A unique, case-sensitive identifier that you provide to ensure the operation completes no more than one time. If you use an Amazon Web Services SDK, the SDK generates this value and reuses it on retries. If this token matches a previous request with the same parameters, the service returns the connector from the first request without an error. If you use the same token with different parameters, including different tags, the service returns a `ValidationException`. This operation is idempotent when you use the same token and parameters. |

Response (`CreateConnectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connector` | [Connector](shapes-1.md#connector) | body |  | The connector that this request created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDatasetIntegration`

- Creates a dataset integration for the caller's account in the current region and returns its ARN.<br>To use this operation, you must have permission to access the dataset integration resources through the IAM role specified in the `RoleArn` parameter.<br>If a dataset integration already exists for the account, this operation fails with a `ConflictException`.
- HTTP: `POST /CreateDatasetIntegration` (success 201)
- CLI: `aws observabilityadmin create-dataset-integration`
- boto3: `create_dataset_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateDatasetIntegration`, `observabilityadmin:TagResource`, `iam:PassRole`

Request (`CreateDatasetIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RoleArn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon CloudWatch permission to access the resources needed for the dataset integration. |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value pairs to associate with the dataset integration resource for categorization and management purposes. |

Response (`CreateDatasetIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the created dataset integration. |
| `RoleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role associated with the dataset integration. |
| `CreatedAt` | timestamp | body |  | The timestamp when the dataset integration was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the dataset integration was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateS3TableIntegration`

- Creates an integration between CloudWatch and S3 Tables for analytics. This integration enables querying CloudWatch telemetry data using analytics engines like Amazon Athena, Amazon Redshift, and Apache Spark.
- HTTP: `POST /CreateS3TableIntegration`
- CLI: `aws observabilityadmin create-s3-table-integration`
- boto3: `create_s3_table_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateS3TableIntegration`, `observabilityadmin:TagResource`, `iam:PassRole`

Request (`CreateS3TableIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Encryption` | [Encryption](shapes-1.md#encryption) | body | yes |  | The encryption configuration for the S3 Table integration, including the encryption algorithm and KMS key settings. |
| `RoleArn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role that grants permissions for the S3 Table integration to access necessary resources. |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value pairs to associate with the S3 Table integration resource for categorization and management purposes. |

Response (`CreateS3TableIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the created S3 Table integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTelemetryPipeline`

- Creates a telemetry pipeline for processing and transforming telemetry data. The pipeline defines how data flows from sources through processors to destinations, enabling data transformation and delivering capabilities.
- HTTP: `POST /CreateTelemetryPipeline`
- CLI: `aws observabilityadmin create-telemetry-pipeline`
- boto3: `create_telemetry_pipeline` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateTelemetryPipeline`, `observabilityadmin:TagResource`, `iam:PassRole`

Request (`CreateTelemetryPipelineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 3..28; pattern `[a-z][a-z0-9\-]+` | The name of the telemetry pipeline to create. The name must be unique within your account. |
| `Configuration` | [TelemetryPipelineConfiguration](shapes-1.md#telemetrypipelineconfiguration) | body | yes |  | The configuration that defines how the telemetry pipeline processes data, including sources, processors, and destinations. For more information about pipeline components, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/pipeline-components-reference.html) |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value pairs to associate with the telemetry pipeline resource for categorization and management purposes. |

Response (`CreateTelemetryPipelineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the created telemetry pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTelemetryRule`

- Creates a telemetry rule that defines how telemetry should be configured for Amazon Web Services resources in your account. The rule specifies which resources should have telemetry enabled and how that telemetry data should be collected based on resource type, telemetry type, and selection criteria.
- HTTP: `POST /CreateTelemetryRule`
- CLI: `aws observabilityadmin create-telemetry-rule`
- boto3: `create_telemetry_rule` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateTelemetryRule`, `observabilityadmin:TagResource`

Request (`CreateTelemetryRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleName` | string | body | yes | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | A unique name for the telemetry rule being created. |
| `Rule` | [TelemetryRule](shapes-2.md#telemetryrule) | body | yes |  | The configuration details for the telemetry rule, including the resource type, telemetry type, destination configuration, and selection criteria for which resources the rule applies to. |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value pairs to associate with the telemetry rule resource for categorization and management purposes. |

Response (`CreateTelemetryRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the created telemetry rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTelemetryRuleForOrganization`

- Creates a telemetry rule that applies across an Amazon Web Services Organization. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /CreateTelemetryRuleForOrganization`
- CLI: `aws observabilityadmin create-telemetry-rule-for-organization`
- boto3: `create_telemetry_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:CreateTelemetryRuleForOrganization`, `observabilityadmin:TagResource`

Request (`CreateTelemetryRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleName` | string | body | yes | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | A unique name for the organization-wide telemetry rule being created. |
| `Rule` | [TelemetryRule](shapes-2.md#telemetryrule) | body | yes |  | The configuration details for the organization-wide telemetry rule, including the resource type, telemetry type, destination configuration, and selection criteria for which resources the rule applies to across the organization. |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value pairs to associate with the organization telemetry rule resource for categorization and management purposes. |

Response (`CreateTelemetryRuleForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the created organization telemetry rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCentralizationRuleForOrganization`

- Deletes an organization-wide centralization rule. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /DeleteCentralizationRuleForOrganization`
- CLI: `aws observabilityadmin delete-centralization-rule-for-organization`
- boto3: `delete_centralization_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteCentralizationRuleForOrganization`

Request (`DeleteCentralizationRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the organization centralization rule to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConnector`

- Deletes a connector and its telemetry manifest.
- HTTP: `POST /DeleteConnector`
- CLI: `aws observabilityadmin delete-connector`
- boto3: `delete_connector` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteConnector`

Request (`DeleteConnectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorIdentifier` | string | body | yes | length 1..1011; pattern `^([a-z0-9]+\|arn:aws[a-z0-9\-]*:observabilityadmin:[a-z0-9-]+:[0-9]{12}:connector/(azure/)?[a-z0-9]+)$` | The connector to delete. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the connector<br>- The ID of the connector |

Response (`DeleteConnectorOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDatasetIntegration`

- Deletes a dataset integration for the caller's account in the current region. This operation is idempotent; if you submit the same delete more than once, each call succeeds.
- HTTP: `POST /DeleteDatasetIntegration` (success 204)
- CLI: `aws observabilityadmin delete-dataset-integration`
- boto3: `delete_dataset_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteDatasetIntegration`
- Idempotent

Request (`DeleteDatasetIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the dataset integration to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteS3TableIntegration`

- Deletes an S3 Table integration and its associated data. This operation removes the connection between CloudWatch Observability Admin and S3 Tables.
- HTTP: `POST /DeleteS3TableIntegration` (success 204)
- CLI: `aws observabilityadmin delete-s3-table-integration`
- boto3: `delete_s3_table_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteS3TableIntegration`

Request (`DeleteS3TableIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the S3 Table integration to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTelemetryPipeline`

- Deletes a telemetry pipeline and its associated resources. This operation stops data processing and removes the pipeline configuration.
- HTTP: `POST /DeleteTelemetryPipeline`
- CLI: `aws observabilityadmin delete-telemetry-pipeline`
- boto3: `delete_telemetry_pipeline` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteTelemetryPipeline`
- Idempotent

Request (`DeleteTelemetryPipelineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineIdentifier` | string | body | yes | length 1..512 | The ARN of the telemetry pipeline to delete. |

Response (`DeleteTelemetryPipelineOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTelemetryRule`

- Deletes a telemetry rule from your account. Any telemetry configurations previously created by the rule will remain but no new resources will be configured by this rule.
- HTTP: `POST /DeleteTelemetryRule`
- CLI: `aws observabilityadmin delete-telemetry-rule`
- boto3: `delete_telemetry_rule` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteTelemetryRule`

Request (`DeleteTelemetryRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the telemetry rule to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTelemetryRuleForOrganization`

- Deletes an organization-wide telemetry rule. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /DeleteTelemetryRuleForOrganization`
- CLI: `aws observabilityadmin delete-telemetry-rule-for-organization`
- boto3: `delete_telemetry_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:DeleteTelemetryRuleForOrganization`

Request (`DeleteTelemetryRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the organization telemetry rule to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCentralizationRuleForOrganization`

- Retrieves the details of a specific organization centralization rule. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /GetCentralizationRuleForOrganization`
- CLI: `aws observabilityadmin get-centralization-rule-for-organization`
- boto3: `get_centralization_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetCentralizationRuleForOrganization`
- Read-only

Request (`GetCentralizationRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the organization centralization rule to retrieve. |

Response (`GetCentralizationRuleForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | body | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | The name of the organization centralization rule. |
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the organization centralization rule. |
| `CreatorAccountId` | string | body |  | The Amazon Web Services Account that created the organization centralization rule. |
| `CreatedTimeStamp` | long | body |  | The timestamp when the organization centralization rule was created. |
| `CreatedRegion` | string | body | length 1.. | The Amazon Web Services region where the organization centralization rule was created. |
| `LastUpdateTimeStamp` | long | body |  | The timestamp when the organization centralization rule was last updated. |
| `RuleHealth` | [RuleHealth](shapes-1.md#rulehealth) | body |  | The health status of the organization centralization rule. |
| `FailureReason` | [CentralizationFailureReason](shapes-1.md#centralizationfailurereason) | body |  | The reason why an organization centralization rule is marked UNHEALTHY. |
| `TagPropagationStatus` | [TagPropagationStatus](shapes-1.md#tagpropagationstatus) | body |  | The health status of tag propagation for this rule. This status is independent of the overall `RuleHealth` for log delivery. Returns `Healthy` when the most recent tag-propagation attempt succeeded, or `Unhealthy` when the most recent attempt failed. |
| `TagPropagationFailureReason` | [TagPropagationFailureReason](shapes-1.md#tagpropagationfailurereason) | body |  | The reason tag propagation is unhealthy for this rule. Only present when `TagPropagationStatus` is `Unhealthy`. |
| `ContextGraphStatus` | [ContextGraphStatus](shapes-1.md#contextgraphstatus) | body |  | The status of context graph centralization for this rule. Returns `Provisioning` while the context graph is being set up, `Healthy` once it is active, or `Unhealthy` if provisioning failed. This status is independent of the overall `RuleHealth` for log delivery. |
| `CentralizationRule` | [CentralizationRule](shapes-1.md#centralizationrule) | body |  | The configuration details for the organization centralization rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConnector`

- Retrieves the details of a connector.
- HTTP: `POST /GetConnector`
- CLI: `aws observabilityadmin get-connector`
- boto3: `get_connector` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetConnector`
- Read-only

Request (`GetConnectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorIdentifier` | string | body | yes | length 1..1011; pattern `^([a-z0-9]+\|arn:aws[a-z0-9\-]*:observabilityadmin:[a-z0-9-]+:[0-9]{12}:connector/(azure/)?[a-z0-9]+)$` | The connector. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the connector<br>- The ID of the connector |

Response (`GetConnectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connector` | [Connector](shapes-1.md#connector) | body |  | The connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConnectorTelemetryManifest`

- Retrieves the telemetry manifest of a connector and its current version. If the connector has no telemetry manifest, this operation returns a `ResourceNotFoundException`.
- HTTP: `POST /GetConnectorTelemetryManifest`
- CLI: `aws observabilityadmin get-connector-telemetry-manifest`
- boto3: `get_connector_telemetry_manifest` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetConnectorTelemetryManifest`
- Read-only

Request (`GetConnectorTelemetryManifestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorIdentifier` | string | body | yes | length 1..1011; pattern `^([a-z0-9]+\|arn:aws[a-z0-9\-]*:observabilityadmin:[a-z0-9-]+:[0-9]{12}:connector/(azure/)?[a-z0-9]+)$` | The connector. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the connector<br>- The ID of the connector |

Response (`GetConnectorTelemetryManifestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Manifest` | [TelemetryManifest](shapes-1.md#telemetrymanifest) | body |  | The telemetry manifest. |
| `Version` | long | body |  | The current version of the telemetry manifest. Pass this value as `ExpectedVersion` when you next call `PutConnectorTelemetryManifest`. |
| `LastUpdateTimeStamp` | long | body |  | The time when the telemetry manifest was last updated, in milliseconds since the Unix epoch. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConnectorTelemetrySetup`

- Generates the artifacts that you use to create the infrastructure in your cloud provider that delivers the telemetry declared in the connector's telemetry manifest. This operation doesn't change any resources in your cloud provider or in Amazon Web Services.
- HTTP: `POST /GetConnectorTelemetrySetup`
- CLI: `aws observabilityadmin get-connector-telemetry-setup`
- boto3: `get_connector_telemetry_setup` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetConnectorTelemetrySetup`
- Read-only

Request (`GetConnectorTelemetrySetupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorIdentifier` | string | body | yes | length 1..1011; pattern `^([a-z0-9]+\|arn:aws[a-z0-9\-]*:observabilityadmin:[a-z0-9-]+:[0-9]{12}:connector/(azure/)?[a-z0-9]+)$` | The connector whose telemetry manifest you want to generate the setup from. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the connector<br>- The ID of the connector |
| `Format` | [SetupFormat](shapes-1.md#setupformat) | body | no |  | The format of the setup artifacts. If you omit this value, the service uses the default format for the connector's provider (`BICEP` for an Azure connector). If the provider doesn't support the format, the service returns a `ValidationException`. |

Response (`GetConnectorTelemetrySetupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Artifacts` | list<[SetupArtifact](shapes-1.md#setupartifact)> | body | length 0..50 | The setup artifacts to apply in your cloud provider. |
| `RequiredPermissionsToApply` | list<string> | body | length 0..50 | The permissions or roles in your cloud provider that you need to apply the artifacts, for example Azure Contributor and User Access Administrator. |
| `Format` | [SetupFormat](shapes-1.md#setupformat) | body |  | The format of the setup artifacts. |
| `Provider` | [ConnectorProvider](shapes-1.md#connectorprovider) | body |  | The cloud provider that the setup artifacts are for. |
| `ManifestVersion` | long | body |  | The version of the telemetry manifest that the service generated the setup artifacts from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDatasetIntegration`

- Returns the dataset integration for the caller's account in the current region.
- HTTP: `POST /GetDatasetIntegration`
- CLI: `aws observabilityadmin get-dataset-integration`
- boto3: `get_dataset_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetDatasetIntegration`
- Read-only

Request (`GetDatasetIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the dataset integration to retrieve. |

Response (`GetDatasetIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the dataset integration. |
| `RoleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role associated with the dataset integration. |
| `CreatedAt` | timestamp | body |  | The timestamp when the dataset integration was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the dataset integration was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetS3TableIntegration`

- Retrieves information about a specific S3 Table integration, including its configuration, status, and metadata.
- HTTP: `POST /GetS3TableIntegration`
- CLI: `aws observabilityadmin get-s3-table-integration`
- boto3: `get_s3_table_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetS3TableIntegration`
- Read-only

Request (`GetS3TableIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the S3 Table integration to retrieve. |

Response (`GetS3TableIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the S3 Table integration. |
| `RoleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role used by the S3 Table integration. |
| `Status` | [IntegrationStatus](shapes-1.md#integrationstatus) | body |  | The current status of the S3 Table integration. |
| `Encryption` | [Encryption](shapes-1.md#encryption) | body |  | The encryption configuration for the S3 Table integration. |
| `DestinationTableBucketArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the S3 bucket used as the destination for the table data. |
| `CreatedTimeStamp` | long | body |  | The timestamp when the S3 Table integration was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTelemetryEnrichmentStatus`

- Returns the current status of the resource tags for telemetry feature, which enhances telemetry data with additional resource metadata from Resource Explorer.
- HTTP: `POST /GetTelemetryEnrichmentStatus`
- CLI: `aws observabilityadmin get-telemetry-enrichment-status`
- boto3: `get_telemetry_enrichment_status` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetTelemetryEnrichmentStatus`
- Read-only

Request: none

Response (`GetTelemetryEnrichmentStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [TelemetryEnrichmentStatus](shapes-1.md#telemetryenrichmentstatus) | body |  | The current status of the resource tags for telemetry feature (`Running`, `Stopped`, or `Impaired`). |
| `AwsResourceExplorerManagedViewArn` | string | body | length 20..2048; pattern `^arn:aws([a-z0-9\-]+)?:resource-explorer-2:([a-z0-9\-]+)?:([0-9]{12})?:managed-view/(.+)$` | The Amazon Resource Name (ARN) of the Resource Explorer managed view used for resource tags for telemetry, if the feature is enabled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTelemetryEvaluationStatus`

- Returns the current onboarding status of the telemetry config feature, including the status of the feature and reason the feature failed to start or stop.
- HTTP: `POST /GetTelemetryEvaluationStatus`
- CLI: `aws observabilityadmin get-telemetry-evaluation-status`
- boto3: `get_telemetry_evaluation_status` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetTelemetryEvaluationStatus`
- Read-only

Request: none

Response (`GetTelemetryEvaluationStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-1.md#status) | body |  | The onboarding status of the telemetry config feature. |
| `FailureReason` | string | body |  | Describes the reason for the failure status. The field will only be populated if `Status` is `FAILED_START` or `FAILED_STOP`. |
| `HomeRegion` | string | body | length 1.. | The Amazon Web Services Region that is designated as the home region for multi-region telemetry evaluation. The home region is the single management point for all multi-region operations on this account. This field is only present when multi-region telemetry evaluation is active. |
| `RegionStatuses` | list<[RegionStatus](shapes-1.md#regionstatus)> | body |  | A list of per-region telemetry evaluation statuses. Each entry indicates the evaluation status for a specific spoke region included in the multi-region configuration. This field is only present when multi-region telemetry evaluation is active. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTelemetryEvaluationStatusForOrganization`

- This returns the onboarding status of the telemetry configuration feature for the organization. It can only be called by a Management Account of an Amazon Web Services Organization or an assigned Delegated Admin Account of Amazon CloudWatch telemetry config.
- HTTP: `POST /GetTelemetryEvaluationStatusForOrganization`
- CLI: `aws observabilityadmin get-telemetry-evaluation-status-for-organization`
- boto3: `get_telemetry_evaluation_status_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetTelemetryEvaluationStatusForOrganization`
- Read-only

Request: none

Response (`GetTelemetryEvaluationStatusForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-1.md#status) | body |  | The onboarding status of the telemetry config feature for the organization. |
| `FailureReason` | string | body |  | This field describes the reason for the failure status. The field will only be populated if `Status` is `FAILED_START` or `FAILED_STOP`. |
| `HomeRegion` | string | body | length 1.. | The Amazon Web Services Region that is designated as the home region for multi-region telemetry evaluation for the organization. The home region is the single management point for all multi-region operations on this organization. This field is only present when multi-region telemetry evaluation is active. |
| `RegionStatuses` | list<[RegionStatus](shapes-1.md#regionstatus)> | body |  | A list of per-region telemetry evaluation statuses for the organization. Each entry indicates the evaluation status for a specific spoke region included in the multi-region configuration. This field is only present when multi-region telemetry evaluation is active. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTelemetryPipeline`

- Retrieves information about a specific telemetry pipeline, including its configuration, status, and metadata.
- HTTP: `POST /GetTelemetryPipeline`
- CLI: `aws observabilityadmin get-telemetry-pipeline`
- boto3: `get_telemetry_pipeline` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetTelemetryPipeline`
- Read-only

Request (`GetTelemetryPipelineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineIdentifier` | string | body | yes | length 1..512 | The identifier (name or ARN) of the telemetry pipeline to retrieve. |

Response (`GetTelemetryPipelineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipeline` | [TelemetryPipeline](shapes-1.md#telemetrypipeline) | body |  | The complete telemetry pipeline resource information, including configuration, status, and metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTelemetryRule`

- Retrieves the details of a specific telemetry rule in your account.
- HTTP: `POST /GetTelemetryRule`
- CLI: `aws observabilityadmin get-telemetry-rule`
- boto3: `get_telemetry_rule` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetTelemetryRule`
- Read-only

Request (`GetTelemetryRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the telemetry rule to retrieve. |

Response (`GetTelemetryRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | body | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | The name of the telemetry rule. |
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry rule. |
| `CreatedTimeStamp` | long | body |  | The timestamp when the telemetry rule was created. |
| `LastUpdateTimeStamp` | long | body |  | The timestamp when the telemetry rule was last updated. |
| `TelemetryRule` | [TelemetryRule](shapes-2.md#telemetryrule) | body |  | The configuration details of the telemetry rule. |
| `HomeRegion` | string | body | length 1.. | The Amazon Web Services Region where the telemetry rule was originally created. For replicated rules in spoke regions, this indicates the region that manages the rule. For rules created without multi-region scope, this field is not present. |
| `IsReplicated` | boolean | body |  | Indicates whether this telemetry rule is a replica that was created in this region through multi-region fan-out from the home region. Replicated rules cannot be directly updated or deleted in the spoke region. To modify a replicated rule, make changes in the home region. |
| `RegionStatuses` | list<[RegionStatus](shapes-1.md#regionstatus)> | body |  | A list of per-region replication statuses for the telemetry rule. Each entry indicates the replication status of the rule in a specific spoke region. This field is only present for rules created with multi-region scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTelemetryRuleForOrganization`

- Retrieves the details of a specific organization telemetry rule. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /GetTelemetryRuleForOrganization`
- CLI: `aws observabilityadmin get-telemetry-rule-for-organization`
- boto3: `get_telemetry_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetTelemetryRuleForOrganization`
- Read-only

Request (`GetTelemetryRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the organization telemetry rule to retrieve. |

Response (`GetTelemetryRuleForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | body | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | The name of the organization telemetry rule. |
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the organization telemetry rule. |
| `CreatedTimeStamp` | long | body |  | The timestamp when the organization telemetry rule was created. |
| `LastUpdateTimeStamp` | long | body |  | The timestamp when the organization telemetry rule was last updated. |
| `TelemetryRule` | [TelemetryRule](shapes-2.md#telemetryrule) | body |  | The configuration details of the organization telemetry rule. |
| `HomeRegion` | string | body | length 1.. | The Amazon Web Services Region where the organization telemetry rule was originally created. For replicated rules in spoke regions, this indicates the region that manages the rule. For rules created without multi-region scope, this field is not present. |
| `IsReplicated` | boolean | body |  | Indicates whether this organization telemetry rule is a replica that was created in this region through multi-region fan-out from the home region. Replicated rules cannot be directly updated or deleted in the spoke region. To modify a replicated rule, make changes in the home region. |
| `RegionStatuses` | list<[RegionStatus](shapes-1.md#regionstatus)> | body |  | A list of per-region replication statuses for the organization telemetry rule. Each entry indicates the replication status of the rule in a specific spoke region. This field is only present for rules created with multi-region scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetThirdPartyTelemetryEnrichment`

- Returns the details of a third-party telemetry enrichment, including its status and source configuration.
- HTTP: `POST /GetThirdPartyTelemetryEnrichment` (success 200)
- CLI: `aws observabilityadmin get-third-party-telemetry-enrichment`
- boto3: `get_third_party_telemetry_enrichment` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:GetThirdPartyTelemetryEnrichment`
- Read-only

Request (`GetThirdPartyTelemetryEnrichmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TelemetryEnrichmentIdentifier` | string | body | yes | length 1..2048 | The identifier of the enrichment to return. You can specify one of the following:<br>- The name of the enrichment.<br>- The Amazon Resource Name (ARN) of the enrichment. |

Response (`GetThirdPartyTelemetryEnrichmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 20..2048; pattern `^arn:aws(-[a-z]+)*:observabilityadmin:[a-z0-9\-]+:[0-9]{12}:telemetry-enrichments/[a-z][a-z0-9]{9,63}$` | The Amazon Resource Name (ARN) of the enrichment. |
| `Name` | string | body | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the enrichment. |
| `Status` | [ThirdPartyTelemetryEnrichmentStatus](shapes-1.md#thirdpartytelemetryenrichmentstatus) | body |  | The current status of the enrichment. Valid values:<br>- `Initializing` - CloudWatch is setting up the enrichment. Some telemetry can be enriched before setup completes.<br>- `Running` - The enrichment is active.<br>- `Stopped` - The enrichment is stopped.<br>- `Impaired` - The enrichment has a problem. `StatusReason` describes the problem. |
| `StatusReason` | string | body |  | The reason for the current status. This field is present when the status is `Impaired`. |
| `TelemetrySourceConfiguration` | [TelemetrySourceConfigurationOutput](shapes-1.md#telemetrysourceconfigurationoutput) | body |  | The source configuration of the enrichment. |
| `Tags` | map<string, string> | body |  | The tags associated with the enrichment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCentralizationRulesForOrganization`

- Lists all centralization rules in your organization. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /ListCentralizationRulesForOrganization`
- CLI: `aws observabilityadmin list-centralization-rules-for-organization`
- boto3: `list_centralization_rules_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListCentralizationRulesForOrganization`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CentralizationRuleSummaries`
- Read-only

Request (`ListCentralizationRulesForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleNamePrefix` | string | body | no | length 1..100 | A string to filter organization centralization rules whose names begin with the specified prefix. |
| `AllRegions` | boolean | body | no |  | A flag determining whether to return organization centralization rules from all regions or only the current region. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of organization centralization rules to return in a single call. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. |

Response (`ListCentralizationRulesForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CentralizationRuleSummaries` | list<[CentralizationRuleSummary](shapes-1.md#centralizationrulesummary)> | body |  | A list of centralization rule summaries. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConnectors`

- Lists the connectors in the account and Region. This operation returns results in pages. To get the next page, pass the returned `NextToken` in the next call. We recommend that you use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /ListConnectors`
- CLI: `aws observabilityadmin list-connectors`
- boto3: `list_connectors` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ConnectorSummaries`
- Read-only

Request (`ListConnectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of connectors to return in one call. The default is 100. |
| `NextToken` | string | body | no | length 1..8192; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The token for the next page of results, returned by a previous call. |

Response (`ListConnectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorSummaries` | list<[ConnectorSummary](shapes-1.md#connectorsummary)> | body |  | The connectors in the account and Region. |
| `NextToken` | string | body | length 1..8192; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The token to use in the next call to get the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDatasetIntegrations`

- Returns the dataset integrations in your account.
- HTTP: `POST /ListDatasetIntegrations`
- CLI: `aws observabilityadmin list-dataset-integrations`
- boto3: `list_dataset_integrations` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListDatasetIntegrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `DatasetIntegrationSummaries`
- Read-only

Request (`ListDatasetIntegrationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single call. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. |

Response (`ListDatasetIntegrationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DatasetIntegrationSummaries` | list<[DatasetIntegrationSummary](shapes-1.md#datasetintegrationsummary)> | body |  | The dataset integrations in your account. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceTelemetry`

- Returns a list of telemetry configurations for Amazon Web Services resources supported by telemetry config. For more information, see [Auditing CloudWatch telemetry configurations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-cloudwatch.html).
- HTTP: `POST /ListResourceTelemetry`
- CLI: `aws observabilityadmin list-resource-telemetry`
- boto3: `list_resource_telemetry` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListResourceTelemetry`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TelemetryConfigurations`
- Read-only

Request (`ListResourceTelemetryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceIdentifierPrefix` | string | body | no | length 3..768 | A string used to filter resources which have a `ResourceIdentifier` starting with the `ResourceIdentifierPrefix`. |
| `ResourceTypes` | list<[ResourceType](shapes-1.md#resourcetype)> | body | no | length 1..9 | A list of resource types used to filter resources supported by telemetry config. If this parameter is provided, the service returns the resources in the same order as specified in the request. Currently supported resource types for discovery are:<br>- `AWS::EC2::Instance`<br>- `AWS::EC2::VPC`<br>- `AWS::Lambda::Function`<br>- `AWS::EKS::Cluster`<br>- `AWS::WAFv2::WebACL`<br>- `AWS::ElasticLoadBalancingV2::LoadBalancer` (Network Load Balancers only) |
| `TelemetryConfigurationState` | map<[TelemetryType](shapes-1.md#telemetrytype), [TelemetryState](shapes-1.md#telemetrystate)> | body | no |  | A key-value pair to filter resources based on the telemetry type and the state of the telemetry configuration. The key is the telemetry type and the value is the state. |
| `ResourceTags` | map<string, string> | body | no | length 1..50 | A key-value pair to filter resources based on tags associated with the resource. For more information about tags, see [What are tags?](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/what-are-tags.html) |
| `MaxResults` | integer | body | no | range 1..50 | A number field used to limit the number of results within the returned list. |
| `NextToken` | string | body | no |  | The token for the next set of items to return. A previous call generates this token. |

Response (`ListResourceTelemetryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TelemetryConfigurations` | list<[TelemetryConfiguration](shapes-1.md#telemetryconfiguration)> | body |  | A list of telemetry configurations for Amazon Web Services resources supported by telemetry config in the caller's account. |
| `NextToken` | string | body |  | The token for the next set of items to return. A previous call generates this token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceTelemetryForOrganization`

- Returns a list of telemetry configurations for Amazon Web Services resources supported by telemetry config in the organization.
- HTTP: `POST /ListResourceTelemetryForOrganization`
- CLI: `aws observabilityadmin list-resource-telemetry-for-organization`
- boto3: `list_resource_telemetry_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListResourceTelemetryForOrganization`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TelemetryConfigurations`
- Read-only

Request (`ListResourceTelemetryForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIdentifiers` | list<string> | body | no | length 1..10 | A list of Amazon Web Services accounts used to filter the resources to those associated with the specified accounts. |
| `ResourceIdentifierPrefix` | string | body | no | length 3..768 | A string used to filter resources in the organization which have a `ResourceIdentifier` starting with the `ResourceIdentifierPrefix`. |
| `ResourceTypes` | list<[ResourceType](shapes-1.md#resourcetype)> | body | no | length 1..9 | A list of resource types used to filter resources in the organization. If this parameter is provided, the service returns the resources in the same order as specified in the request. Currently supported resource types for discovery are:<br>- `AWS::EC2::Instance`<br>- `AWS::EC2::VPC`<br>- `AWS::Lambda::Function`<br>- `AWS::EKS::Cluster`<br>- `AWS::WAFv2::WebACL`<br>- `AWS::ElasticLoadBalancingV2::LoadBalancer` (Network Load Balancers only) |
| `TelemetryConfigurationState` | map<[TelemetryType](shapes-1.md#telemetrytype), [TelemetryState](shapes-1.md#telemetrystate)> | body | no |  | A key-value pair to filter resources in the organization based on the telemetry type and the state of the telemetry configuration. The key is the telemetry type and the value is the state. |
| `ResourceTags` | map<string, string> | body | no | length 1..50 | A key-value pair to filter resources in the organization based on tags associated with the resource. Fore more information about tags, see [What are tags?](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/what-are-tags.html) |
| `MaxResults` | integer | body | no | range 1..50 | A number field used to limit the number of results within the returned list. |
| `NextToken` | string | body | no |  | The token for the next set of items to return. A previous call provides this token. |

Response (`ListResourceTelemetryForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TelemetryConfigurations` | list<[TelemetryConfiguration](shapes-1.md#telemetryconfiguration)> | body |  | A list of telemetry configurations for Amazon Web Services resources supported by telemetry config in the organization. |
| `NextToken` | string | body |  | The token for the next set of items to return. A previous call provides this token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourcesByConnector`

- Lists resources in your cloud provider that the connector can access, such as management groups, subscriptions, resource types, Regions, resources, and Event Hubs. Use the results to build a telemetry manifest. This operation returns results in pages. To get the next page, pass the returned `NextToken` in the next call. We recommend that you use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /ListResourcesByConnector`
- CLI: `aws observabilityadmin list-resources-by-connector`
- boto3: `list_resources_by_connector` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListResourcesByConnector`
- Read-only

Request (`ListResourcesByConnectorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorIdentifier` | string | body | yes | length 1..1011; pattern `^([a-z0-9]+\|arn:aws[a-z0-9\-]*:observabilityadmin:[a-z0-9-]+:[0-9]{12}:connector/(azure/)?[a-z0-9]+)$` | The connector to use for the query. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the connector<br>- The ID of the connector |
| `Selector` | [ConnectorQuery](shapes-1.md#connectorquery) | body | yes |  | What to list: one cloud provider, and one type of resource in that provider. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in one call. For an `EventHubs` query, a page can contain more results than this value. |
| `NextToken` | string | body | no | length 1..8192; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The token for the next page of results, returned by a previous call. |

Response (`ListResourcesByConnectorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | [ConnectorQueryResults](shapes-1.md#connectorqueryresults) | body |  | The results, in the same shape as the `Selector` that you specified. |
| `NextToken` | string | body | length 1..8192; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The token to use in the next call to get the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListS3TableIntegrations`

- Lists all S3 Table integrations in your account. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /ListS3TableIntegrations`
- CLI: `aws observabilityadmin list-s3-table-integrations`
- boto3: `list_s3_table_integrations` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListS3TableIntegrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `IntegrationSummaries`
- Read-only

Request (`ListS3TableIntegrationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of S3 Table integrations to return in a single call. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. |

Response (`ListS3TableIntegrationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntegrationSummaries` | list<[IntegrationSummary](shapes-1.md#integrationsummary)> | body |  | A list of S3 Table integration summaries containing key information about each integration. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags attached to the specified resource. Supports telemetry rule resources, telemetry pipeline resources, and third-party telemetry enrichment resources.
- HTTP: `POST /ListTagsForResource`
- CLI: `aws observabilityadmin list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry rule resource whose tags you want to list. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The list of tags associated with the telemetry rule resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTelemetryPipelines`

- Returns a list of telemetry pipelines in your account. Returns up to 100 results. If more than 100 telemetry pipelines exist, include the `NextToken` value from the response to retrieve the next set of results.
- HTTP: `POST /ListTelemetryPipelines`
- CLI: `aws observabilityadmin list-telemetry-pipelines`
- boto3: `list_telemetry_pipelines` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListTelemetryPipelines`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PipelineSummaries`
- Read-only

Request (`ListTelemetryPipelinesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of telemetry pipelines to return in a single call. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. |

Response (`ListTelemetryPipelinesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PipelineSummaries` | list<[TelemetryPipelineSummary](shapes-1.md#telemetrypipelinesummary)> | body |  | A list of telemetry pipeline summaries containing key information about each pipeline. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTelemetryRules`

- Lists all telemetry rules in your account. You can filter the results by specifying a rule name prefix.
- HTTP: `POST /ListTelemetryRules`
- CLI: `aws observabilityadmin list-telemetry-rules`
- boto3: `list_telemetry_rules` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListTelemetryRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TelemetryRuleSummaries`
- Read-only

Request (`ListTelemetryRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleNamePrefix` | string | body | no |  | A string to filter telemetry rules whose names begin with the specified prefix. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of telemetry rules to return in a single call. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. |

Response (`ListTelemetryRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TelemetryRuleSummaries` | list<[TelemetryRuleSummary](shapes-1.md#telemetryrulesummary)> | body |  | A list of telemetry rule summaries. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTelemetryRulesForOrganization`

- Lists all telemetry rules in your organization. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /ListTelemetryRulesForOrganization`
- CLI: `aws observabilityadmin list-telemetry-rules-for-organization`
- boto3: `list_telemetry_rules_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListTelemetryRulesForOrganization`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TelemetryRuleSummaries`
- Read-only

Request (`ListTelemetryRulesForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleNamePrefix` | string | body | no |  | A string to filter organization telemetry rules whose names begin with the specified prefix. |
| `SourceAccountIds` | list<string> | body | no | length 1..10 | The list of account IDs to filter organization telemetry rules by their source accounts. |
| `SourceOrganizationUnitIds` | list<string> | body | no | length 1.. | The list of organizational unit IDs to filter organization telemetry rules by their source organizational units. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of organization telemetry rules to return in a single call. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. |

Response (`ListTelemetryRulesForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TelemetryRuleSummaries` | list<[TelemetryRuleSummary](shapes-1.md#telemetryrulesummary)> | body |  | A list of organization telemetry rule summaries. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListThirdPartyTelemetryEnrichments`

- Returns a summary of each third-party telemetry enrichment in your account and Region. To get the full configuration of an enrichment, use `GetThirdPartyTelemetryEnrichment`. The results are paginated. To get the next page of results, use `NextToken`.
- HTTP: `POST /ListThirdPartyTelemetryEnrichments` (success 200)
- CLI: `aws observabilityadmin list-third-party-telemetry-enrichments`
- boto3: `list_third_party_telemetry_enrichments` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ListThirdPartyTelemetryEnrichments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TelemetryEnrichments`
- Read-only

Request (`ListThirdPartyTelemetryEnrichmentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Status` | [ThirdPartyTelemetryEnrichmentStatus](shapes-1.md#thirdpartytelemetryenrichmentstatus) | body | no |  | Returns only the enrichments that have this status. Valid values:<br>- `Initializing` - CloudWatch is setting up the enrichment. Some telemetry can be enriched before setup completes.<br>- `Running` - The enrichment is active.<br>- `Stopped` - The enrichment is stopped.<br>- `Impaired` - The enrichment has a problem. `StatusReason` describes the problem. |
| `TelemetrySource` | [ThirdPartyTelemetrySource](shapes-1.md#thirdpartytelemetrysource) | body | no |  | Returns only the enrichments for this third-party telemetry source. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single call. If you omit this parameter, the operation returns up to 100 results. |
| `NextToken` | string | body | no |  | The token for the next set of results. A previous call generates this token. If you omit this parameter, the operation returns the first page of results. |

Response (`ListThirdPartyTelemetryEnrichmentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TelemetryEnrichments` | list<[ThirdPartyTelemetryEnrichmentSummary](shapes-1.md#thirdpartytelemetryenrichmentsummary)> | body | length ..100 | The enrichments in your account and Region. |
| `NextToken` | string | body |  | A token to resume pagination of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutConnectorTelemetryManifest`

- Creates or replaces the telemetry manifest of a connector. The telemetry manifest declares which resources in your cloud provider to collect telemetry from and which telemetry types to collect. To avoid overwriting changes made by another caller, specify `ExpectedVersion`.
- HTTP: `POST /PutConnectorTelemetryManifest`
- CLI: `aws observabilityadmin put-connector-telemetry-manifest`
- boto3: `put_connector_telemetry_manifest` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:PutConnectorTelemetryManifest`

Request (`PutConnectorTelemetryManifestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorIdentifier` | string | body | yes | length 1..1011; pattern `^([a-z0-9]+\|arn:aws[a-z0-9\-]*:observabilityadmin:[a-z0-9-]+:[0-9]{12}:connector/(azure/)?[a-z0-9]+)$` | The connector. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the connector<br>- The ID of the connector |
| `Manifest` | [TelemetryManifest](shapes-1.md#telemetrymanifest) | body | yes |  | The telemetry manifest. |
| `ExpectedVersion` | long | body | no |  | The version of the telemetry manifest that you expect to replace, as returned by `GetConnectorTelemetryManifest`. Omit this value when you create the first telemetry manifest. If the value doesn't match the current version, the request fails with a `ConflictException`. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$`; sensitive | A unique, case-sensitive identifier that you provide to ensure the operation completes no more than one time. If you use an Amazon Web Services SDK, the SDK generates this value and reuses it on retries. If this token matches a previous request with the same telemetry manifest, the service returns the stored version without an error. If you use the same token with a different telemetry manifest, the service returns a `ValidationException`. This operation is idempotent when you use the same token and parameters. |

Response (`PutConnectorTelemetryManifestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Version` | long | body |  | The version of the telemetry manifest after this update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartTelemetryEnrichment`

- Enables the resource tags for telemetry feature for your account, which enhances telemetry data with additional resource metadata from Resource Explorer to provide richer context for monitoring and observability.
- HTTP: `POST /StartTelemetryEnrichment` (success 202)
- CLI: `aws observabilityadmin start-telemetry-enrichment`
- boto3: `start_telemetry_enrichment` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StartTelemetryEnrichment`

Request: none

Response (`StartTelemetryEnrichmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [TelemetryEnrichmentStatus](shapes-1.md#telemetryenrichmentstatus) | body |  | The status of the resource tags for telemetry feature after the start operation (`Running`, `Stopped`, or `Impaired`). |
| `AwsResourceExplorerManagedViewArn` | string | body | length 20..2048; pattern `^arn:aws([a-z0-9\-]+)?:resource-explorer-2:([a-z0-9\-]+)?:([0-9]{12})?:managed-view/(.+)$` | The Amazon Resource Name (ARN) of the Resource Explorer managed view created for resource tags for telemetry. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartTelemetryEvaluation`

- This action begins onboarding the caller Amazon Web Services account to the telemetry config feature.
- HTTP: `POST /StartTelemetryEvaluation`
- CLI: `aws observabilityadmin start-telemetry-evaluation`
- boto3: `start_telemetry_evaluation` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StartTelemetryEvaluation`

Request (`StartTelemetryEvaluationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Regions` | list<string> | body | no | length 1.. | An optional list of Amazon Web Services Regions to include in multi-region telemetry evaluation. The current region is always implicitly included and must not be specified in this list. When provided, telemetry evaluation starts in the current region and propagates to all specified regions. Mutually exclusive with `AllRegions`. If neither `Regions` nor `AllRegions` is provided, the operation applies only to the current region. |
| `AllRegions` | boolean | body | no |  | If set to `true`, telemetry evaluation starts in all Amazon Web Services Regions where Amazon CloudWatch Observability Admin is available in the current partition. The current region becomes the home region for managing multi-region evaluation. When new regions become available, evaluation automatically expands to include them. Mutually exclusive with `Regions`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartTelemetryEvaluationForOrganization`

- This actions begins onboarding the organization and all member accounts to the telemetry config feature.
- HTTP: `POST /StartTelemetryEvaluationForOrganization`
- CLI: `aws observabilityadmin start-telemetry-evaluation-for-organization`
- boto3: `start_telemetry_evaluation_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StartTelemetryEvaluationForOrganization`

Request (`StartTelemetryEvaluationForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Regions` | list<string> | body | no | length 1.. | An optional list of Amazon Web Services Regions to include in multi-region telemetry evaluation for the organization. The current region is always implicitly included and must not be specified in this list. When provided, telemetry evaluation starts in the current region and propagates to all specified regions for the organization. Mutually exclusive with `AllRegions`. If neither `Regions` nor `AllRegions` is provided, the operation applies only to the current region. |
| `AllRegions` | boolean | body | no |  | If set to `true`, telemetry evaluation for the organization starts in all Amazon Web Services Regions where Amazon CloudWatch Observability Admin is available in the current partition. The current region becomes the home region for managing multi-region evaluation for the organization. When new regions become available, evaluation automatically expands to include them. Mutually exclusive with `Regions`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartTelemetryPipelineRefresh`

- Starts a refresh of an external-cloud telemetry pipeline. The refresh re-reads the connector's telemetry manifest and re-discovers the sources in scope.<br>The pipeline must be in the `ACTIVE` or `UPDATE_FAILED` state, with no refresh already running. You can use `GetTelemetryPipeline` to track the refresh.
- HTTP: `POST /StartTelemetryPipelineRefresh`
- CLI: `aws observabilityadmin start-telemetry-pipeline-refresh`
- boto3: `start_telemetry_pipeline_refresh` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StartTelemetryPipelineRefresh`

Request (`StartTelemetryPipelineRefreshInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineIdentifier` | string | body | yes | length 1..512 | The Amazon Resource Name (ARN) of the telemetry pipeline to refresh. |

Response (`StartTelemetryPipelineRefreshOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartThirdPartyTelemetryEnrichment`

- Starts a third-party telemetry enrichment. An enrichment adds resource metadata, such as tags, from a third-party telemetry source to the telemetry that CloudWatch receives from the resources of that source.<br>You specify an Amazon Web Services Config connector for your third-party environment, such as a Microsoft Azure tenant. You can use each connector for only one enrichment.<br>To use this operation, you must have the `config:PutThirdPartyServiceLinkedConfigurationRecorder` permission. If the Amazon Web Services Config service-linked role does not exist in your account, you must also have the `iam:CreateServiceLinkedRole` permission.
- HTTP: `POST /StartThirdPartyTelemetryEnrichment` (success 202)
- CLI: `aws observabilityadmin start-third-party-telemetry-enrichment`
- boto3: `start_third_party_telemetry_enrichment` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StartThirdPartyTelemetryEnrichment`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `config:PutThirdPartyServiceLinkedConfigurationRecorder`, `iam:CreateServiceLinkedRole`

Request (`StartThirdPartyTelemetryEnrichmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | A name for the enrichment. The name must be unique in your account and Region. You can use the name instead of the ARN to identify the enrichment in other operations. |
| `TelemetrySourceConfiguration` | [TelemetrySourceConfigurationInput](shapes-1.md#telemetrysourceconfigurationinput) | body | yes |  | The third-party telemetry source to collect resource metadata from. Specify exactly one telemetry source. |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to associate with the enrichment resource. |

Response (`StartThirdPartyTelemetryEnrichmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 20..2048; pattern `^arn:aws(-[a-z]+)*:observabilityadmin:[a-z0-9\-]+:[0-9]{12}:telemetry-enrichments/[a-z][a-z0-9]{9,63}$` | The Amazon Resource Name (ARN) of the enrichment. |
| `Name` | string | body | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the enrichment. |
| `Status` | [ThirdPartyTelemetryEnrichmentStatus](shapes-1.md#thirdpartytelemetryenrichmentstatus) | body |  | The status of the enrichment after the start operation. Valid values:<br>- `Initializing` - CloudWatch is setting up the enrichment. Some telemetry can be enriched before setup completes.<br>- `Running` - The enrichment is active.<br>- `Stopped` - The enrichment is stopped.<br>- `Impaired` - The enrichment has a problem. `StatusReason` describes the problem. |
| `StatusReason` | string | body |  | The reason for the current status. This field is present when the status is `Impaired`. |
| `TelemetrySourceConfiguration` | [TelemetrySourceConfigurationOutput](shapes-1.md#telemetrysourceconfigurationoutput) | body |  | The source configuration of the enrichment. |
| `Tags` | map<string, string> | body |  | The tags associated with the enrichment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopTelemetryEnrichment`

- Disables the resource tags for telemetry feature for your account, stopping the enhancement of telemetry data with additional resource metadata.
- HTTP: `POST /StopTelemetryEnrichment` (success 202)
- CLI: `aws observabilityadmin stop-telemetry-enrichment`
- boto3: `stop_telemetry_enrichment` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StopTelemetryEnrichment`

Request: none

Response (`StopTelemetryEnrichmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [TelemetryEnrichmentStatus](shapes-1.md#telemetryenrichmentstatus) | body |  | The status of the resource tags for telemetry feature after the stop operation (`Running`, `Stopped`, or `Impaired`). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StopTelemetryEvaluation`

- This action begins offboarding the caller Amazon Web Services account from the telemetry config feature.
- HTTP: `POST /StopTelemetryEvaluation`
- CLI: `aws observabilityadmin stop-telemetry-evaluation`
- boto3: `stop_telemetry_evaluation` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StopTelemetryEvaluation`

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopTelemetryEvaluationForOrganization`

- This action offboards the Organization of the caller Amazon Web Services account from the telemetry config feature.
- HTTP: `POST /StopTelemetryEvaluationForOrganization`
- CLI: `aws observabilityadmin stop-telemetry-evaluation-for-organization`
- boto3: `stop_telemetry_evaluation_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StopTelemetryEvaluationForOrganization`

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopThirdPartyTelemetryEnrichment`

- Stops a third-party telemetry enrichment. CloudWatch stops adding resource metadata from the third-party telemetry source to your telemetry.<br>To use this operation, you must have the `config:DeleteServiceLinkedConfigurationRecorder` permission.
- HTTP: `POST /StopThirdPartyTelemetryEnrichment` (success 202)
- CLI: `aws observabilityadmin stop-third-party-telemetry-enrichment`
- boto3: `stop_third_party_telemetry_enrichment` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:StopThirdPartyTelemetryEnrichment`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `config:DeleteServiceLinkedConfigurationRecorder`

Request (`StopThirdPartyTelemetryEnrichmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TelemetryEnrichmentIdentifier` | string | body | yes | length 1..2048 | The identifier of the enrichment to stop. You can specify one of the following:<br>- The name of the enrichment.<br>- The Amazon Resource Name (ARN) of the enrichment. |

Response (`StopThirdPartyTelemetryEnrichmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the enrichment. |
| `TelemetrySource` | [ThirdPartyTelemetrySource](shapes-1.md#thirdpartytelemetrysource) | body |  | The third-party telemetry source of the enrichment. |
| `Status` | [ThirdPartyTelemetryEnrichmentStatus](shapes-1.md#thirdpartytelemetryenrichmentstatus) | body |  | The status of the enrichment after the stop operation. Valid values:<br>- `Initializing` - CloudWatch is setting up the enrichment. Some telemetry can be enriched before setup completes.<br>- `Running` - The enrichment is active.<br>- `Stopped` - The enrichment is stopped.<br>- `Impaired` - The enrichment has a problem. `StatusReason` describes the problem. |
| `StatusReason` | string | body |  | The reason for the current status. This field is present when the status is `Impaired`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or updates tags for a resource. Supports telemetry rule resources, telemetry pipeline resources, and third-party telemetry enrichment resources.
- HTTP: `POST /TagResource`
- CLI: `aws observabilityadmin tag-resource`
- boto3: `tag_resource` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry rule resource to tag. |
| `Tags` | map<string, string> | body | yes | length 1..50 | The key-value pairs to add or update for the telemetry rule resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `TestTelemetryPipeline`

- Tests a pipeline configuration with sample records to validate data processing before deployment. This operation helps ensure your pipeline configuration works as expected.
- HTTP: `POST /TestTelemetryPipeline`
- CLI: `aws observabilityadmin test-telemetry-pipeline`
- boto3: `test_telemetry_pipeline` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:TestTelemetryPipeline`

Request (`TestTelemetryPipelineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Records` | list<[Record](shapes-1.md#record)> | body | yes |  | The sample records to process through the pipeline configuration for testing purposes. |
| `Configuration` | [TelemetryPipelineConfiguration](shapes-1.md#telemetrypipelineconfiguration) | body | yes |  | The pipeline configuration to test with the provided sample records. |
| `SignalType` | [SignalType](shapes-1.md#signaltype) | body | no | model default `"LOG"` | The type of telemetry signal to test. If not specified, defaults to log processing. |

Response (`TestTelemetryPipelineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[PipelineOutput](shapes-1.md#pipelineoutput)> | body |  | The results of processing the test records through the pipeline configuration, including any outputs or errors. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a resource. Supports telemetry rule resources, telemetry pipeline resources, and third-party telemetry enrichment resources.
- HTTP: `POST /UntagResource`
- CLI: `aws observabilityadmin untag-resource`
- boto3: `untag_resource` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry rule resource to remove tags from. |
| `TagKeys` | list<string> | body | yes | length 1..50 | The list of tag keys to remove from the telemetry rule resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCentralizationRuleForOrganization`

- Updates an existing centralization rule that applies across an Amazon Web Services Organization. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /UpdateCentralizationRuleForOrganization`
- CLI: `aws observabilityadmin update-centralization-rule-for-organization`
- boto3: `update_centralization_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:UpdateCentralizationRuleForOrganization`

Request (`UpdateCentralizationRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the organization centralization rule to update. |
| `Rule` | [CentralizationRule](shapes-1.md#centralizationrule) | body | yes |  | The configuration details for the organization-wide centralization rule, including the source configuration and the destination configuration to centralize telemetry data across the organization. |

Response (`UpdateCentralizationRuleForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the updated organization centralization rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDatasetIntegration`

- Updates a dataset integration for the caller's account in the current region. This operation is idempotent; if you submit the same update more than once, each call succeeds.
- HTTP: `POST /UpdateDatasetIntegration`
- CLI: `aws observabilityadmin update-dataset-integration`
- boto3: `update_dataset_integration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:UpdateDatasetIntegration`, `iam:PassRole`
- Idempotent

Request (`UpdateDatasetIntegrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the dataset integration to update. |
| `RoleArn` | string | body | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role to associate with the dataset integration. |

Response (`UpdateDatasetIntegrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the updated dataset integration. |
| `RoleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role associated with the updated dataset integration. |
| `CreatedAt` | timestamp | body |  | The timestamp when the dataset integration was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the dataset integration was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTelemetryPipeline`

- Updates the configuration of an existing telemetry pipeline.<br>Note:<br>The following attributes cannot be updated after pipeline creation:<br>- Pipeline name - The pipeline name is immutable<br>- Pipeline ARN - The ARN is automatically generated and cannot be changed<br>- Source type - Once a pipeline is created with a specific source type (such as S3, CloudWatch Logs, GitHub, or third-party sources), it cannot be changed to a different source type<br>Processors can be added, removed, or modified. However, some processors are not supported for third-party pipelines and cannot be added through updates.<br>Source-Specific Update Rules<br>CloudWatch Logs Sources (Vended and Custom)<br>Updatable: `sts_role_arn`<br>Fixed: `data_source_name`, `data_source_type`, sink (must remain `@original`)<br>S3 Sources (Crowdstrike, Zscaler, SentinelOne, Custom)<br>Updatable: All SQS configuration parameters, `sts_role_arn`, codec settings, compression type, bucket ownership settings, sink log group<br>Fixed: `notification_type`, `aws.region`<br>GitHub Audit Logs<br>Updatable: All Amazon Web Services Secrets Manager attributes, `scope` (can switch between ORGANIZATION/ENTERPRISE), `organization` or `enterprise` name, `range`, authentication credentials (PAT or GitHub App)<br>Microsoft Sources (Entra ID, Office365, Windows)<br>Updatable: All Amazon Web Services Secrets Manager attributes, `tenant_id`, `workspace_id` (Windows only), OAuth2 credentials (`client_id`, `client_secret`)<br>Okta Sources (SSO, Auth0)<br>Updatable: All Amazon Web Services Secrets Manager attributes, `domain`, `range`, OAuth2 credentials (`client_id`, `client_secret`)<br>Palo Alto Networks<br>Updatable: All Amazon Web Services Secrets Manager attributes, `hostname`, basic authentication credentials (`username`, `password`)<br>ServiceNow CMDB<br>Updatable: All Amazon Web Services Secrets Manager attributes, `instance_url`, `range`, OAuth2 credentials (`client_id`, `client_secret`)<br>Wiz CNAPP<br>Updatable: All Amazon Web Services Secrets Manager attributes, `region`, `range`, OAuth2 credentials (`client_id`, `client_secret`)
- HTTP: `POST /UpdateTelemetryPipeline`
- CLI: `aws observabilityadmin update-telemetry-pipeline`
- boto3: `update_telemetry_pipeline` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:UpdateTelemetryPipeline`, `iam:PassRole`

Request (`UpdateTelemetryPipelineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineIdentifier` | string | body | yes | length 1..512 | The ARN of the telemetry pipeline to update. |
| `Configuration` | [TelemetryPipelineConfiguration](shapes-1.md#telemetrypipelineconfiguration) | body | yes |  | The new configuration for the telemetry pipeline, including updated sources, processors, and destinations. |

Response (`UpdateTelemetryPipelineOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTelemetryRule`

- Updates an existing telemetry rule in your account. If multiple users attempt to modify the same telemetry rule simultaneously, a ConflictException is returned to provide specific error information for concurrent modification scenarios.
- HTTP: `POST /UpdateTelemetryRule`
- CLI: `aws observabilityadmin update-telemetry-rule`
- boto3: `update_telemetry_rule` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:UpdateTelemetryRule`

Request (`UpdateTelemetryRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the telemetry rule to update. |
| `Rule` | [TelemetryRule](shapes-2.md#telemetryrule) | body | yes |  | The new configuration details for the telemetry rule. |

Response (`UpdateTelemetryRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the updated telemetry rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTelemetryRuleForOrganization`

- Updates an existing telemetry rule that applies across an Amazon Web Services Organization. This operation can only be called by the organization's management account or a delegated administrator account.
- HTTP: `POST /UpdateTelemetryRuleForOrganization`
- CLI: `aws observabilityadmin update-telemetry-rule-for-organization`
- boto3: `update_telemetry_rule_for_organization` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:UpdateTelemetryRuleForOrganization`

Request (`UpdateTelemetryRuleForOrganizationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleIdentifier` | string | body | yes | length 1..1011 | The identifier (name or ARN) of the organization telemetry rule to update. |
| `Rule` | [TelemetryRule](shapes-2.md#telemetryrule) | body | yes |  | The new configuration details for the organization telemetry rule, including resource type, telemetry type, and destination configuration. |

Response (`UpdateTelemetryRuleForOrganizationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the updated organization telemetry rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ValidateTelemetryPipelineConfiguration`

- Validates a pipeline configuration without creating the pipeline. This operation checks the configuration for syntax errors and compatibility issues.
- HTTP: `POST /ValidateTelemetryPipelineConfiguration`
- CLI: `aws observabilityadmin validate-telemetry-pipeline-configuration`
- boto3: `validate_telemetry_pipeline_configuration` (client `observabilityadmin`)
- IAM actions: `observabilityadmin:ValidateTelemetryPipelineConfiguration`

Request (`ValidateTelemetryPipelineConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Configuration` | [TelemetryPipelineConfiguration](shapes-1.md#telemetrypipelineconfiguration) | body | yes |  | The pipeline configuration to validate for syntax and compatibility. |

Response (`ValidateTelemetryPipelineConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Errors` | list<[ValidationError](shapes-1.md#validationerror)> | body |  | A list of validation errors found in the pipeline configuration, if any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_observabilityadmin.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `StartThirdPartyTelemetryEnrichment`: `observabilityadmin:StartThirdPartyTelemetryEnrichment` (linked to https://docs.aws.amazon.com/cloudwatch/latest/observabilityadmin/API_StartThirdPartyTelemetryEnrichment.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/observabilityadmin/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/observabilityadmin/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
