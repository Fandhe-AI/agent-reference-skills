---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json
---

# AWS Clean Rooms Service operations (cleanrooms) (part 1/2)

## Signature / Usage

Operations of `cleanrooms` (sdkId `CleanRooms`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetCollaborationAnalysisTemplate`, built from the `smithy.api#http` trait; no values or body.

```http
POST /collaborations/{collaborationIdentifier}/batch-analysistemplates HTTP/1.1
```

## Options / Props

### `BatchGetCollaborationAnalysisTemplate`

- Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs).
- HTTP: `POST /collaborations/{collaborationIdentifier}/batch-analysistemplates` (success 200)
- CLI: `aws cleanrooms batch-get-collaboration-analysis-template`
- boto3: `batch_get_collaboration_analysis_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:BatchGetCollaborationAnalysisTemplate`
- Read-only

Request (`BatchGetCollaborationAnalysisTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| `analysisTemplateArns` | list<string> | body | yes | length 1..10 | The Amazon Resource Name (ARN) associated with the analysis template within a collaboration. |

Response (`BatchGetCollaborationAnalysisTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationAnalysisTemplates` | list<[CollaborationAnalysisTemplate](shapes-3.md#collaborationanalysistemplate)> | body | length ..10 | The retrieved list of analysis templates within a collaboration. |
| `errors` | list<[BatchGetCollaborationAnalysisTemplateError](shapes-1.md#batchgetcollaborationanalysistemplateerror)> | body | length ..10 | Error reasons for collaboration analysis templates that could not be retrieved. One error is returned for every collaboration analysis template that could not be retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetSchema`

- Retrieves multiple schemas by their identifiers.
- HTTP: `POST /collaborations/{collaborationIdentifier}/batch-schema` (success 200)
- CLI: `aws cleanrooms batch-get-schema`
- boto3: `batch_get_schema` (client `cleanrooms`)
- IAM actions: `cleanrooms:BatchGetSchema`
- Read-only

Request (`BatchGetSchemaInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the schemas belong to. Currently accepts collaboration ID. |
| `names` | list<string> | body | yes | length 1..25 | The names for the schema objects to retrieve. |

Response (`BatchGetSchemaOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schemas` | list<[Schema](shapes-3.md#schema)> | body | length ..25 | The retrieved list of schemas. |
| `errors` | list<[BatchGetSchemaError](shapes-1.md#batchgetschemaerror)> | body | length ..25 | Error reasons for schemas that could not be retrieved. One error is returned for every schema that could not be retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetSchemaAnalysisRule`

- Retrieves multiple analysis rule schemas.
- HTTP: `POST /collaborations/{collaborationIdentifier}/batch-schema-analysis-rule` (success 200)
- CLI: `aws cleanrooms batch-get-schema-analysis-rule`
- boto3: `batch_get_schema_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:BatchGetSchemaAnalysisRule`
- Read-only

Request (`BatchGetSchemaAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the schema analysis rule. |
| `schemaAnalysisRuleRequests` | list<[SchemaAnalysisRuleRequest](shapes-3.md#schemaanalysisrulerequest)> | body | yes | length 1..25 | The information that's necessary to retrieve a schema analysis rule. |

Response (`BatchGetSchemaAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRules` | list<[AnalysisRule](shapes-2.md#analysisrule)> | body | length ..25 | The retrieved list of analysis rules. |
| `errors` | list<[BatchGetSchemaAnalysisRuleError](shapes-1.md#batchgetschemaanalysisruleerror)> | body | length ..25 | Error reasons for schemas that could not be retrieved. One error is returned for every schema that could not be retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAnalysisTemplate`

- Creates a new analysis template.
- HTTP: `POST /memberships/{membershipIdentifier}/analysistemplates` (success 200)
- CLI: `aws cleanrooms create-analysis-template`
- boto3: `create_analysis_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateAnalysisTemplate`, `cleanrooms:TagResource`, `iam:PassRole`

Request (`CreateAnalysisTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the analysis template. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `name` | string | body | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the analysis template. |
| `format` | [AnalysisFormat](shapes-1.md#analysisformat) | body | yes |  | The format of the analysis template. |
| `source` | [AnalysisSource](shapes-3.md#analysissource) | body | yes |  | The information in the analysis template. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |
| `analysisParameters` | list<[AnalysisParameter](shapes-2.md#analysisparameter)> | body | no | length 0..50 | The parameters of the analysis template. |
| `schema` | [AnalysisSchema](shapes-1.md#analysisschema) | body | no |  |  |
| `errorMessageConfiguration` | [ErrorMessageConfiguration](shapes-1.md#errormessageconfiguration) | body | no |  | The configuration that specifies the level of detail in error messages returned by analyses using this template. When set to `DETAILED`, error messages include more information to help troubleshoot issues with PySpark jobs. Detailed error messages may expose underlying data, including sensitive information. Recommended for faster troubleshooting in development and testing environments. |
| `syntheticDataParameters` | [SyntheticDataParameters](shapes-3.md#syntheticdataparameters) | body | no |  | The parameters for generating synthetic data when running the analysis template. |

Response (`CreateAnalysisTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisTemplate` | [AnalysisTemplate](shapes-3.md#analysistemplate) | body |  | The analysis template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateCollaboration`

- Creates a new collaboration.
- HTTP: `POST /collaborations` (success 200)
- CLI: `aws cleanrooms create-collaboration`
- boto3: `create_collaboration` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateCollaboration`, `cleanrooms:TagResource`

Request (`CreateCollaborationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `members` | list<[MemberSpecification](shapes-3.md#memberspecification)> | body | yes | length 0.. | A list of initial members, not including the creator. This list is immutable. |
| `name` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The display name for a collaboration. |
| `description` | string | body | no | length 0..255; pattern `^(?!\s+$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$`; model default `""` | A description of the collaboration provided by the collaboration owner. |
| `creatorMemberAbilities` | list<[MemberAbility](shapes-2.md#memberability)> | body | yes |  | The abilities granted to the collaboration creator. |
| `creatorMLMemberAbilities` | [MLMemberAbilities](shapes-2.md#mlmemberabilities) | body | no |  | The ML abilities granted to the collaboration creator. |
| `creatorDisplayName` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The display name of the collaboration creator. |
| `dataEncryptionMetadata` | [DataEncryptionMetadata](shapes-1.md#dataencryptionmetadata) | body | no |  | The settings for client-side encryption with Cryptographic Computing for Clean Rooms. |
| `queryLogStatus` | [CollaborationQueryLogStatus](shapes-1.md#collaborationquerylogstatus) | body | yes |  | An indicator as to whether query logging has been enabled or disabled for the collaboration.<br>When `ENABLED`, Clean Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `jobLogStatus` | [CollaborationJobLogStatus](shapes-1.md#collaborationjoblogstatus) | body | no |  | Specifies whether job logs are enabled for this collaboration.<br>When `ENABLED`, Clean Rooms logs details about jobs run within this collaboration; those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |
| `creatorPaymentConfiguration` | [PaymentConfiguration](shapes-3.md#paymentconfiguration) | body | no |  | The collaboration creator's payment responsibilities set by the collaboration creator.<br>If the collaboration creator hasn't specified anyone as the member paying for query compute costs, then the member who can query is the default payer. |
| `analyticsEngine` | [AnalyticsEngine](shapes-1.md#analyticsengine) | body | no |  | The analytics engine.<br>Note:<br>After July 16, 2025, the `CLEAN_ROOMS_SQL` parameter will no longer be available. |
| `autoApprovedChangeRequestTypes` | list<[AutoApprovedChangeType](shapes-1.md#autoapprovedchangetype)> | body | no |  | The types of change requests that are automatically approved for this collaboration. |
| `allowedResultRegions` | list<[SupportedS3Region](shapes-3.md#supporteds3region)> | body | no |  | The Amazon Web Services Regions where collaboration query results can be stored. When specified, results can only be written to these Regions. This parameter enables you to meet your compliance and data governance requirements, and implement regional data governance policies. |
| `isMetricsEnabled` | boolean | body | no |  | An indicator as to whether metrics have been enabled or disabled for the collaboration.<br>When `true`, collaboration members can opt in to Amazon CloudWatch metrics for their membership queries. The default value is `false`. |

Response (`CreateCollaborationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaboration` | [Collaboration](shapes-3.md#collaboration) | body |  | The collaboration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateCollaborationChangeRequest`

- Creates a new change request to modify an existing collaboration. This enables post-creation modifications to collaborations through a structured API-driven approach.
- HTTP: `POST /collaborations/{collaborationIdentifier}/changeRequests` (success 200)
- CLI: `aws cleanrooms create-collaboration-change-request`
- boto3: `create_collaboration_change_request` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateCollaborationChangeRequest`

Request (`CreateCollaborationChangeRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that the change request is made against. |
| `changes` | list<[ChangeInput](shapes-3.md#changeinput)> | body | yes | length 1..10 | The list of changes to apply to the collaboration. Each change specifies the type of modification and the details of what should be changed. |

Response (`CreateCollaborationChangeRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationChangeRequest` | [CollaborationChangeRequest](shapes-3.md#collaborationchangerequest) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateConfiguredAudienceModelAssociation`

- Provides the details necessary to create a configured audience model association.
- HTTP: `POST /memberships/{membershipIdentifier}/configuredaudiencemodelassociations` (success 200)
- CLI: `aws cleanrooms create-configured-audience-model-association`
- boto3: `create_configured_audience_model_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateConfiguredAudienceModelAssociation`, `cleanrooms:TagResource`

Request (`CreateConfiguredAudienceModelAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The configured audience model is associated to the collaboration that this membership belongs to. Accepts a membership ID. |
| `configuredAudienceModelArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | A unique identifier for the configured audience model that you want to associate. |
| `configuredAudienceModelAssociationName` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model association. |
| `manageResourcePolicies` | boolean | body | yes |  | When `TRUE`, indicates that the resource policy for the configured audience model resource being associated is configured for Clean Rooms to manage permissions related to the given collaboration. When `FALSE`, indicates that the configured audience model resource owner will manage permissions related to the given collaboration.<br>Setting this to `TRUE` requires you to have permissions to create, update, and delete the resource policy for the `cleanrooms-ml` resource when you call the DeleteConfiguredAudienceModelAssociation resource. In addition, if you are the collaboration creator and specify `TRUE`, you must have the same permissions when you call the DeleteMember and DeleteCollaboration APIs. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description of the configured audience model association. |

Response (`CreateConfiguredAudienceModelAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelAssociation` | [ConfiguredAudienceModelAssociation](shapes-1.md#configuredaudiencemodelassociation) | body |  | Information about the configured audience model association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateConfiguredTable`

- Creates a new configured table resource.
- HTTP: `POST /configuredTables` (success 200)
- CLI: `aws cleanrooms create-configured-table`
- boto3: `create_configured_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateConfiguredTable`, `cleanrooms:TagResource`
- Idempotent

Request (`CreateConfiguredTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured table. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description for the configured table. |
| `tableReference` | [TableReference](shapes-3.md#tablereference) | body | yes |  | A reference to the table being configured. |
| `allowedColumns` | list<string> | body | yes | length 1.. | The columns of the underlying table that can be used by collaborations or analysis rules. |
| `analysisMethod` | [AnalysisMethod](shapes-1.md#analysismethod) | body | yes |  | The analysis method allowed for the configured tables.<br>`DIRECT_QUERY` allows SQL queries to be run directly on this table.<br>`DIRECT_JOB` allows PySpark jobs to be run directly on this table.<br>`MULTIPLE` allows both SQL queries and PySpark jobs to be run directly on this table. |
| `selectedAnalysisMethods` | list<[SelectedAnalysisMethod](shapes-3.md#selectedanalysismethod)> | body | no |  | The analysis methods to enable for the configured table. When configured, you must specify at least two analysis methods. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |

Response (`CreateConfiguredTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTable` | [ConfiguredTable](shapes-3.md#configuredtable) | body |  | The created configured table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateConfiguredTableAnalysisRule`

- Creates a new analysis rule for a configured table. Currently, only one analysis rule can be created for a given configured table.
- HTTP: `POST /configuredTables/{configuredTableIdentifier}/analysisRule` (success 200)
- CLI: `aws cleanrooms create-configured-table-analysis-rule`
- boto3: `create_configured_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateConfiguredTableAnalysisRule`
- Idempotent

Request (`CreateConfiguredTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the configured table to create the analysis rule for. Currently accepts the configured table ID. |
| `analysisRuleType` | [ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype) | body | yes |  | The type of analysis rule. |
| `analysisRulePolicy` | [ConfiguredTableAnalysisRulePolicy](shapes-2.md#configuredtableanalysisrulepolicy) | body | yes |  | The analysis rule policy that was created for the configured table. |

Response (`CreateConfiguredTableAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [ConfiguredTableAnalysisRule](shapes-2.md#configuredtableanalysisrule) | body |  | The analysis rule that was created for the configured table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateConfiguredTableAssociation`

- Creates a configured table association. A configured table association links a configured table with a collaboration.
- HTTP: `POST /memberships/{membershipIdentifier}/configuredTableAssociations` (success 200)
- CLI: `aws cleanrooms create-configured-table-association`
- boto3: `create_configured_table_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateConfiguredTableAssociation`, `cleanrooms:TagResource`, `iam:PassRole`

Request (`CreateConfiguredTableAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the configured table association. This name is used to query the underlying configured table. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description for the configured table association. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The configured table is associated to the collaboration that this membership belongs to. Currently accepts a membership ID. |
| `configuredTableIdentifier` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the configured table to be associated to. Currently accepts a configured table ID. |
| `roleArn` | string | body | yes | length 32..512; pattern `^arn:aws:iam::[\w]+:role/[\w+=./@-]+$` | The service will assume this role to access catalog metadata and query the table. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |

Response (`CreateConfiguredTableAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTableAssociation` | [ConfiguredTableAssociation](shapes-2.md#configuredtableassociation) | body |  | The configured table association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateConfiguredTableAssociationAnalysisRule`

- Creates a new analysis rule for an associated configured table.
- HTTP: `POST /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule` (success 200)
- CLI: `aws cleanrooms create-configured-table-association-analysis-rule`
- boto3: `create_configured_table_association_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateConfiguredTableAssociationAnalysisRule`
- Idempotent

Request (`CreateConfiguredTableAssociationAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table association. Currently accepts the configured table association ID. |
| `analysisRuleType` | [ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype) | body | yes |  | The type of analysis rule. |
| `analysisRulePolicy` | [ConfiguredTableAssociationAnalysisRulePolicy](shapes-1.md#configuredtableassociationanalysisrulepolicy) | body | yes |  | The analysis rule policy that was created for the configured table association. |

Response (`CreateConfiguredTableAssociationAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [ConfiguredTableAssociationAnalysisRule](shapes-1.md#configuredtableassociationanalysisrule) | body |  | The analysis rule for the conﬁgured table association. In the console, the `ConfiguredTableAssociationAnalysisRule` is referred to as the collaboration analysis rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIdMappingTable`

- Creates an ID mapping table.
- HTTP: `POST /memberships/{membershipIdentifier}/idmappingtables` (success 200)
- CLI: `aws cleanrooms create-id-mapping-table`
- boto3: `create_id_mapping_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateIdMappingTable`, `cleanrooms:TagResource`

Request (`CreateIdMappingTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID mapping table. |
| `name` | string | body | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | A name for the ID mapping table. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description of the ID mapping table. |
| `inputReferenceConfig` | [IdMappingTableInputReferenceConfig](shapes-1.md#idmappingtableinputreferenceconfig) | body | yes |  | The input reference configuration needed to create the ID mapping table. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services KMS key. This value is used to encrypt the mapping table data that is stored by Clean Rooms. |

Response (`CreateIdMappingTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idMappingTable` | [IdMappingTable](shapes-2.md#idmappingtable) | body |  | The ID mapping table that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIdNamespaceAssociation`

- Creates an ID namespace association.
- HTTP: `POST /memberships/{membershipIdentifier}/idnamespaceassociations` (success 200)
- CLI: `aws cleanrooms create-id-namespace-association`
- boto3: `create_id_namespace_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateIdNamespaceAssociation`, `cleanrooms:TagResource`

Request (`CreateIdNamespaceAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID namespace association. |
| `inputReferenceConfig` | [IdNamespaceAssociationInputReferenceConfig](shapes-1.md#idnamespaceassociationinputreferenceconfig) | body | yes |  | The input reference configuration needed to create the ID namespace association. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |
| `name` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name for the ID namespace association. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ID namespace association. |
| `idMappingConfig` | [IdMappingConfig](shapes-1.md#idmappingconfig) | body | no |  | The configuration settings for the ID mapping table. |

Response (`CreateIdNamespaceAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceAssociation` | [IdNamespaceAssociation](shapes-1.md#idnamespaceassociation) | body |  | The ID namespace association that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIntermediateTable`

- Creates an intermediate table in a membership. The intermediate table is owned by the member with the CAN_QUERY ability. To populate the table with results, use `PopulateIntermediateTable`.
- HTTP: `POST /memberships/{membershipIdentifier}/intermediateTables` (success 200)
- CLI: `aws cleanrooms create-intermediate-table`
- boto3: `create_intermediate_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateIntermediateTable`, `cleanrooms:TagResource`

Request (`CreateIntermediateTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership where the intermediate table is created. |
| `name` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The display name for the intermediate table. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description of the intermediate table. |
| `populationAnalysisConfiguration` | [PopulationAnalysisConfiguration](shapes-2.md#populationanalysisconfiguration) | body | yes |  | The configuration that defines the analysis used to populate the intermediate table. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the customer-managed KMS key used to encrypt the intermediate table data. |
| `retentionInDays` | integer | body | no | range 1..365 | The number of days to retain populated data versions. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |

Response (`CreateIntermediateTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intermediateTable` | [IntermediateTable](shapes-2.md#intermediatetable) | body |  | The intermediate table that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIntermediateTableAnalysisRule`

- Creates an analysis rule for an intermediate table. Only the CUSTOM analysis rule type is supported. Only the intermediate table owner can call this operation.
- HTTP: `POST /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule` (success 200)
- CLI: `aws cleanrooms create-intermediate-table-analysis-rule`
- boto3: `create_intermediate_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateIntermediateTableAnalysisRule`
- Idempotent

Request (`CreateIntermediateTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table for which to create the analysis rule. |
| `analysisRuleType` | [IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype) | body | yes |  | The type of analysis rule to create. Currently, only `CUSTOM` is supported. |
| `analysisRulePolicy` | [IntermediateTableAnalysisRulePolicy](shapes-2.md#intermediatetableanalysisrulepolicy) | body | yes |  | The analysis rule policy to apply to the intermediate table. |

Response (`CreateIntermediateTableAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [IntermediateTableAnalysisRule](shapes-2.md#intermediatetableanalysisrule) | body |  | The analysis rule that was created for the intermediate table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateMembership`

- Creates a membership for a specific collaboration identifier and joins the collaboration.
- HTTP: `POST /memberships` (success 200)
- CLI: `aws cleanrooms create-membership`
- boto3: `create_membership` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreateMembership`, `cleanrooms:TagResource`, `iam:PassRole`

Request (`CreateMembershipInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the associated collaboration. |
| `queryLogStatus` | [MembershipQueryLogStatus](shapes-2.md#membershipquerylogstatus) | body | yes |  | An indicator as to whether query logging has been enabled or disabled for the membership.<br>When `ENABLED`, Clean Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `jobLogStatus` | [MembershipJobLogStatus](shapes-2.md#membershipjoblogstatus) | body | no |  | An indicator as to whether job logging has been enabled or disabled for the collaboration.<br>When `ENABLED`, Clean Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |
| `defaultResultConfiguration` | [MembershipProtectedQueryResultConfiguration](shapes-2.md#membershipprotectedqueryresultconfiguration) | body | no |  | The default protected query result configuration as specified by the member who can receive results. |
| `defaultJobResultConfiguration` | [MembershipProtectedJobResultConfiguration](shapes-2.md#membershipprotectedjobresultconfiguration) | body | no |  | The default job result configuration that determines how job results are protected and managed within this membership. This configuration applies to all jobs. |
| `paymentConfiguration` | [MembershipPaymentConfiguration](shapes-2.md#membershippaymentconfiguration) | body | no |  | The payment responsibilities accepted by the collaboration member.<br>Not required if the collaboration member has the member ability to run queries.<br>Required if the collaboration member doesn't have the member ability to run queries but is configured as a payer by the collaboration creator. |
| `isMetricsEnabled` | boolean | body | no |  | An indicator as to whether Amazon CloudWatch metrics have been enabled or disabled for the membership.<br>Amazon CloudWatch metrics are only available when the collaboration has metrics enabled. This option can be set by collaboration members who have the ability to run queries (analysis runners) or by members who are configured as payers.<br>When `true`, metrics about query execution are collected in Amazon CloudWatch. The default value is `false`. |

Response (`CreateMembershipOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membership` | [Membership](shapes-2.md#membership) | body |  | The membership that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreatePrivacyBudgetTemplate`

- Creates a privacy budget template for a specified collaboration. Each collaboration can have only one privacy budget template. If you need to change the privacy budget template, use the UpdatePrivacyBudgetTemplate operation.
- HTTP: `POST /memberships/{membershipIdentifier}/privacybudgettemplates` (success 200)
- CLI: `aws cleanrooms create-privacy-budget-template`
- boto3: `create_privacy_budget_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:CreatePrivacyBudgetTemplate`, `cleanrooms:TagResource`

Request (`CreatePrivacyBudgetTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The privacy budget template is created in the collaboration that this membership belongs to. Accepts a membership ID. |
| `autoRefresh` | [PrivacyBudgetTemplateAutoRefresh](shapes-2.md#privacybudgettemplateautorefresh) | body | no |  | How often the privacy budget refreshes.<br>Important:<br>If you plan to regularly bring new data into the collaboration, you can use `CALENDAR_MONTH` to automatically get a new privacy budget for the collaboration every calendar month. Choosing this option allows arbitrary amounts of information to be revealed about rows of the data when repeatedly queries across refreshes. Avoid choosing this if the same rows will be repeatedly queried between privacy budget refreshes. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | body | yes |  | Specifies the type of the privacy budget template. |
| `parameters` | [PrivacyBudgetTemplateParametersInput](shapes-2.md#privacybudgettemplateparametersinput) | body | yes |  | Specifies your parameters for the privacy budget template. |
| `tags` | map<string, string> | body | no | length 0..200 | An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource. |

Response (`CreatePrivacyBudgetTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privacyBudgetTemplate` | [PrivacyBudgetTemplate](shapes-2.md#privacybudgettemplate) | body |  | A summary of the elements in the privacy budget template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAnalysisTemplate`

- Deletes an analysis template.
- HTTP: `DELETE /memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-analysis-template`
- boto3: `delete_analysis_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteAnalysisTemplate`
- Idempotent

Request (`DeleteAnalysisTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `analysisTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the analysis template resource. |

Response (`DeleteAnalysisTemplateOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteCollaboration`

- Deletes a collaboration. It can only be called by the collaboration owner.
- HTTP: `DELETE /collaborations/{collaborationIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-collaboration`
- boto3: `delete_collaboration` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteCollaboration`
- Idempotent

Request (`DeleteCollaborationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the collaboration. |

Response (`DeleteCollaborationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteConfiguredAudienceModelAssociation`

- Provides the information necessary to delete a configured audience model association.
- HTTP: `DELETE /memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-configured-audience-model-association`
- boto3: `delete_configured_audience_model_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteConfiguredAudienceModelAssociation`
- Idempotent

Request (`DeleteConfiguredAudienceModelAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the configured audience model association that you want to delete. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the membership that contains the audience model association that you want to delete. |

Response (`DeleteConfiguredAudienceModelAssociationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteConfiguredTable`

- Deletes a configured table.
- HTTP: `DELETE /configuredTables/{configuredTableIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-configured-table`
- boto3: `delete_configured_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteConfiguredTable`
- Idempotent

Request (`DeleteConfiguredTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table to delete. |

Response (`DeleteConfiguredTableOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteConfiguredTableAnalysisRule`

- Deletes a configured table analysis rule.
- HTTP: `DELETE /configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}` (success 204)
- CLI: `aws cleanrooms delete-configured-table-analysis-rule`
- boto3: `delete_configured_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteConfiguredTableAnalysisRule`
- Idempotent

Request (`DeleteConfiguredTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the configured table that the analysis rule applies to. Currently accepts the configured table ID. |
| `analysisRuleType` | [ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype) | uri | yes |  | The analysis rule type to be deleted. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type. |

Response (`DeleteConfiguredTableAnalysisRuleOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteConfiguredTableAssociation`

- Deletes a configured table association.
- HTTP: `DELETE /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-configured-table-association`
- boto3: `delete_configured_table_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteConfiguredTableAssociation`
- Idempotent

Request (`DeleteConfiguredTableAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table association to be deleted. Currently accepts the configured table ID. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |

Response (`DeleteConfiguredTableAssociationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteConfiguredTableAssociationAnalysisRule`

- Deletes an analysis rule for a configured table association.
- HTTP: `DELETE /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}` (success 204)
- CLI: `aws cleanrooms delete-configured-table-association-analysis-rule`
- boto3: `delete_configured_table_association_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteConfiguredTableAssociationAnalysisRule`
- Idempotent

Request (`DeleteConfiguredTableAssociationAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identiﬁer for the conﬁgured table association that's related to the analysis rule that you want to delete. |
| `analysisRuleType` | [ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype) | uri | yes |  | The type of the analysis rule that you want to delete. |

Response (`DeleteConfiguredTableAssociationAnalysisRuleOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteIdMappingTable`

- Deletes an ID mapping table.
- HTTP: `DELETE /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-id-mapping-table`
- boto3: `delete_id_mapping_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteIdMappingTable`
- Idempotent

Request (`DeleteIdMappingTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idMappingTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID mapping table that you want to delete. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID mapping table that you want to delete. |

Response (`DeleteIdMappingTableOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteIdNamespaceAssociation`

- Deletes an ID namespace association.
- HTTP: `DELETE /memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-id-namespace-association`
- boto3: `delete_id_namespace_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteIdNamespaceAssociation`
- Idempotent

Request (`DeleteIdNamespaceAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID namespace association that you want to delete. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID namespace association that you want to delete. |

Response (`DeleteIdNamespaceAssociationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteIntermediateTable`

- Deletes an intermediate table. The delete is idempotent. Only the intermediate table owner can call this operation.
- HTTP: `DELETE /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-intermediate-table`
- boto3: `delete_intermediate_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteIntermediateTable`
- Idempotent

Request (`DeleteIntermediateTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table to delete. |

Response (`DeleteIntermediateTableOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteIntermediateTableAnalysisRule`

- Deletes an analysis rule from an intermediate table. After the analysis rule is deleted, the intermediate table becomes unqueryable until a new analysis rule is attached. Only the intermediate table owner can call this operation.
- HTTP: `DELETE /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}` (success 204)
- CLI: `aws cleanrooms delete-intermediate-table-analysis-rule`
- boto3: `delete_intermediate_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteIntermediateTableAnalysisRule`
- Idempotent

Request (`DeleteIntermediateTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table from which to delete the analysis rule. |
| `analysisRuleType` | [IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype) | uri | yes |  | The type of analysis rule to delete. Currently, only `CUSTOM` is supported. |

Response (`DeleteIntermediateTableAnalysisRuleOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteMember`

- Removes the specified member from a collaboration. The removed member is placed in the Removed status and can't interact with the collaboration. The removed member's data is inaccessible to active members of the collaboration.
- HTTP: `DELETE /collaborations/{collaborationIdentifier}/member/{accountId}` (success 204)
- CLI: `aws cleanrooms delete-member`
- boto3: `delete_member` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteMember`
- Idempotent

Request (`DeleteMemberInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the associated collaboration. |
| `accountId` | string | uri | yes | length 12..12; pattern `^\d+$` | The account ID of the member to remove. |

Response (`DeleteMemberOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteMembership`

- Deletes a specified membership. All resources under a membership must be deleted.
- HTTP: `DELETE /memberships/{membershipIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-membership`
- boto3: `delete_membership` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeleteMembership`
- Idempotent

Request (`DeleteMembershipInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |

Response (`DeleteMembershipOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeletePrivacyBudgetTemplate`

- Deletes a privacy budget template for a specified collaboration.
- HTTP: `DELETE /memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}` (success 204)
- CLI: `aws cleanrooms delete-privacy-budget-template`
- boto3: `delete_privacy_budget_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:DeletePrivacyBudgetTemplate`
- Idempotent

Request (`DeletePrivacyBudgetTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The privacy budget template is deleted from the collaboration that this membership belongs to. Accepts a membership ID. |
| `privacyBudgetTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for your privacy budget template. |

Response (`DeletePrivacyBudgetTemplateOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DisallowIntermediateTable`

- Marks an intermediate table as invalid when it references the caller's base table. The data provider (base table owner) calls this operation, not the intermediate table owner. By default, the operation also marks all descendant intermediate tables as invalid.
- HTTP: `POST /memberships/{membershipIdentifier}/disallowIntermediateTable` (success 200)
- CLI: `aws cleanrooms disallow-intermediate-table`
- boto3: `disallow_intermediate_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:DisallowIntermediateTable`
- Idempotent

Request (`DisallowIntermediateTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table to disallow. |
| `intermediateTableName` | string | body | yes | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the intermediate table to disallow. |
| `includeDescendants` | boolean | body | no | model default `true` | Specifies whether to cascade the disallow action to descendant intermediate tables. Default is `true`. |

Response (`DisallowIntermediateTableOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAnalysisLogExport`

- Returns information about an analysis log export, including its current status and, if the export failed, the reason for the failure.<br>Poll this operation until the `status` is `SUCCESS` or `FAILED`. An export can't be canceled after it starts.
- HTTP: `GET /memberships/{membershipIdentifier}/analysislogexports/{analysisLogExportIdentifier}` (success 200)
- CLI: `aws cleanrooms get-analysis-log-export`
- boto3: `get_analysis_log_export` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetAnalysisLogExport`
- Read-only

Request (`GetAnalysisLogExportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the analysis log export belongs to. Currently accepts the membership ID. |
| `analysisLogExportIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the analysis log export to retrieve. |

Response (`GetAnalysisLogExportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisLogExport` | [AnalysisLogExport](shapes-2.md#analysislogexport) | body |  | The analysis log export processing metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAnalysisTemplate`

- Retrieves an analysis template.
- HTTP: `GET /memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}` (success 200)
- CLI: `aws cleanrooms get-analysis-template`
- boto3: `get_analysis_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetAnalysisTemplate`
- Read-only

Request (`GetAnalysisTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `analysisTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the analysis template resource. |

Response (`GetAnalysisTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisTemplate` | [AnalysisTemplate](shapes-3.md#analysistemplate) | body |  | The analysis template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCollaboration`

- Returns metadata about a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}` (success 200)
- CLI: `aws cleanrooms get-collaboration`
- boto3: `get_collaboration` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetCollaboration`
- Read-only

Request (`GetCollaborationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the collaboration. |

Response (`GetCollaborationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaboration` | [Collaboration](shapes-3.md#collaboration) | body |  | The entire collaboration for this identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCollaborationAnalysisTemplate`

- Retrieves an analysis template within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/analysistemplates/{analysisTemplateArn}` (success 200)
- CLI: `aws cleanrooms get-collaboration-analysis-template`
- boto3: `get_collaboration_analysis_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetCollaborationAnalysisTemplate`
- Read-only

Request (`GetCollaborationAnalysisTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| `analysisTemplateArn` | string | uri | yes | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) associated with the analysis template within a collaboration. |

Response (`GetCollaborationAnalysisTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationAnalysisTemplate` | [CollaborationAnalysisTemplate](shapes-3.md#collaborationanalysistemplate) | body |  | The analysis template within a collaboration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCollaborationChangeRequest`

- Retrieves detailed information about a specific collaboration change request.
- HTTP: `GET /collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}` (success 200)
- CLI: `aws cleanrooms get-collaboration-change-request`
- boto3: `get_collaboration_change_request` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetCollaborationChangeRequest`
- Read-only

Request (`GetCollaborationChangeRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that the change request is made against. |
| `changeRequestIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the change request to retrieve. |

Response (`GetCollaborationChangeRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationChangeRequest` | [CollaborationChangeRequest](shapes-3.md#collaborationchangerequest) | body |  | The collaboration change request that was requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCollaborationConfiguredAudienceModelAssociation`

- Retrieves a configured audience model association within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms get-collaboration-configured-audience-model-association`
- boto3: `get_collaboration_configured_audience_model_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetCollaborationConfiguredAudienceModelAssociation`
- Read-only

Request (`GetCollaborationConfiguredAudienceModelAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the configured audience model association belongs to. Accepts a collaboration ID. |
| `configuredAudienceModelAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the configured audience model association that you want to retrieve. |

Response (`GetCollaborationConfiguredAudienceModelAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationConfiguredAudienceModelAssociation` | [CollaborationConfiguredAudienceModelAssociation](shapes-1.md#collaborationconfiguredaudiencemodelassociation) | body |  | The metadata of the configured audience model association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCollaborationIdNamespaceAssociation`

- Retrieves an ID namespace association from a specific collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms get-collaboration-id-namespace-association`
- boto3: `get_collaboration_id_namespace_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetCollaborationIdNamespaceAssociation`
- Read-only

Request (`GetCollaborationIdNamespaceAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the ID namespace association that you want to retrieve. |
| `idNamespaceAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID namespace association that you want to retrieve. |

Response (`GetCollaborationIdNamespaceAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationIdNamespaceAssociation` | [CollaborationIdNamespaceAssociation](shapes-1.md#collaborationidnamespaceassociation) | body |  | The ID namespace association that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCollaborationPrivacyBudgetTemplate`

- Returns details about a specified privacy budget template.
- HTTP: `GET /collaborations/{collaborationIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}` (success 200)
- CLI: `aws cleanrooms get-collaboration-privacy-budget-template`
- boto3: `get_collaboration_privacy_budget_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetCollaborationPrivacyBudgetTemplate`
- Read-only

Request (`GetCollaborationPrivacyBudgetTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your collaborations. |
| `privacyBudgetTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your privacy budget templates. |

Response (`GetCollaborationPrivacyBudgetTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationPrivacyBudgetTemplate` | [CollaborationPrivacyBudgetTemplate](shapes-2.md#collaborationprivacybudgettemplate) | body |  | Returns the details of the privacy budget template that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetConfiguredAudienceModelAssociation`

- Returns information about a configured audience model association.
- HTTP: `GET /memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms get-configured-audience-model-association`
- boto3: `get_configured_audience_model_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetConfiguredAudienceModelAssociation`
- Read-only

Request (`GetConfiguredAudienceModelAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the configured audience model association that you want to retrieve. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that contains the configured audience model association that you want to retrieve. |

Response (`GetConfiguredAudienceModelAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelAssociation` | [ConfiguredAudienceModelAssociation](shapes-1.md#configuredaudiencemodelassociation) | body |  | Information about the configured audience model association that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetConfiguredTable`

- Retrieves a configured table.
- HTTP: `GET /configuredTables/{configuredTableIdentifier}` (success 200)
- CLI: `aws cleanrooms get-configured-table`
- boto3: `get_configured_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetConfiguredTable`
- Read-only

Request (`GetConfiguredTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table to retrieve. |

Response (`GetConfiguredTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTable` | [ConfiguredTable](shapes-3.md#configuredtable) | body |  | The retrieved configured table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetConfiguredTableAnalysisRule`

- Retrieves a configured table analysis rule.
- HTTP: `GET /configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}` (success 200)
- CLI: `aws cleanrooms get-configured-table-analysis-rule`
- boto3: `get_configured_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetConfiguredTableAnalysisRule`
- Read-only

Request (`GetConfiguredTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the configured table to retrieve. Currently accepts the configured table ID. |
| `analysisRuleType` | [ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype) | uri | yes |  | The analysis rule to be retrieved. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type. |

Response (`GetConfiguredTableAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [ConfiguredTableAnalysisRule](shapes-2.md#configuredtableanalysisrule) | body |  | The entire analysis rule output. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetConfiguredTableAssociation`

- Retrieves a configured table association.
- HTTP: `GET /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms get-configured-table-association`
- boto3: `get_configured_table_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetConfiguredTableAssociation`
- Read-only

Request (`GetConfiguredTableAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the configured table association to retrieve. Currently accepts the configured table ID. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |

Response (`GetConfiguredTableAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTableAssociation` | [ConfiguredTableAssociation](shapes-2.md#configuredtableassociation) | body |  | The entire configured table association object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetConfiguredTableAssociationAnalysisRule`

- Retrieves the analysis rule for a configured table association.
- HTTP: `GET /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}` (success 200)
- CLI: `aws cleanrooms get-configured-table-association-analysis-rule`
- boto3: `get_configured_table_association_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetConfiguredTableAssociationAnalysisRule`
- Read-only

Request (`GetConfiguredTableAssociationAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identiﬁer for the conﬁgured table association that's related to the analysis rule. |
| `analysisRuleType` | [ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype) | uri | yes |  | The type of analysis rule that you want to retrieve. |

Response (`GetConfiguredTableAssociationAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [ConfiguredTableAssociationAnalysisRule](shapes-1.md#configuredtableassociationanalysisrule) | body |  | The analysis rule for the conﬁgured table association. In the console, the `ConfiguredTableAssociationAnalysisRule` is referred to as the collaboration analysis rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIdMappingTable`

- Retrieves an ID mapping table.
- HTTP: `GET /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}` (success 200)
- CLI: `aws cleanrooms get-id-mapping-table`
- boto3: `get_id_mapping_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetIdMappingTable`
- Read-only

Request (`GetIdMappingTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idMappingTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID mapping table identifier that you want to retrieve. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID mapping table that you want to retrieve. |

Response (`GetIdMappingTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idMappingTable` | [IdMappingTable](shapes-2.md#idmappingtable) | body |  | The ID mapping table that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIdNamespaceAssociation`

- Retrieves an ID namespace association.
- HTTP: `GET /memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms get-id-namespace-association`
- boto3: `get_id_namespace_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetIdNamespaceAssociation`
- Read-only

Request (`GetIdNamespaceAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID namespace association that you want to retrieve. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID namespace association that you want to retrieve. |

Response (`GetIdNamespaceAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceAssociation` | [IdNamespaceAssociation](shapes-1.md#idnamespaceassociation) | body |  | The ID namespace association that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIntermediateTable`

- Retrieves an intermediate table. Returns the full details of the intermediate table, including schema, table dependencies, inherited constraints, child resources, and status. Only the intermediate table owner can call this operation.
- HTTP: `GET /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}` (success 200)
- CLI: `aws cleanrooms get-intermediate-table`
- boto3: `get_intermediate_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetIntermediateTable`
- Read-only

Request (`GetIntermediateTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table to retrieve. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |

Response (`GetIntermediateTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intermediateTable` | [IntermediateTable](shapes-2.md#intermediatetable) | body |  | The intermediate table retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIntermediateTableAnalysisRule`

- Retrieves the analysis rule for an intermediate table.
- HTTP: `GET /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}` (success 200)
- CLI: `aws cleanrooms get-intermediate-table-analysis-rule`
- boto3: `get_intermediate_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetIntermediateTableAnalysisRule`
- Read-only

Request (`GetIntermediateTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table for which to retrieve the analysis rule. |
| `analysisRuleType` | [IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype) | uri | yes |  | The type of analysis rule to retrieve. Currently, only `CUSTOM` is supported. |

Response (`GetIntermediateTableAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [IntermediateTableAnalysisRule](shapes-2.md#intermediatetableanalysisrule) | body |  | The analysis rule for the intermediate table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetMembership`

- Retrieves a specified membership for an identifier.
- HTTP: `GET /memberships/{membershipIdentifier}` (success 200)
- CLI: `aws cleanrooms get-membership`
- boto3: `get_membership` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetMembership`
- Read-only

Request (`GetMembershipInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |

Response (`GetMembershipOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membership` | [Membership](shapes-2.md#membership) | body |  | The membership retrieved for the provided identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetPrivacyBudgetTemplate`

- Returns details for a specified privacy budget template.
- HTTP: `GET /memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}` (success 200)
- CLI: `aws cleanrooms get-privacy-budget-template`
- boto3: `get_privacy_budget_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetPrivacyBudgetTemplate`
- Read-only

Request (`GetPrivacyBudgetTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The privacy budget template is retrieved from the collaboration that this membership belongs to. Accepts a membership ID. |
| `privacyBudgetTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for your privacy budget template. |

Response (`GetPrivacyBudgetTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privacyBudgetTemplate` | [PrivacyBudgetTemplate](shapes-2.md#privacybudgettemplate) | body |  | Returns the details of the privacy budget template that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetProtectedJob`

- Returns job processing metadata.
- HTTP: `GET /memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}` (success 200)
- CLI: `aws cleanrooms get-protected-job`
- boto3: `get_protected_job` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetProtectedJob`
- Read-only

Request (`GetProtectedJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership in a protected job instance. |
| `protectedJobIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the protected job instance. |

Response (`GetProtectedJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `protectedJob` | [ProtectedJob](shapes-3.md#protectedjob) | body |  | The protected job metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetProtectedQuery`

- Returns query processing metadata.
- HTTP: `GET /memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}` (success 200)
- CLI: `aws cleanrooms get-protected-query`
- boto3: `get_protected_query` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetProtectedQuery`
- Read-only

Request (`GetProtectedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership in a protected query instance. |
| `protectedQueryIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a protected query instance. |

Response (`GetProtectedQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `protectedQuery` | [ProtectedQuery](shapes-3.md#protectedquery) | body |  | The query processing metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetSchema`

- Retrieves the schema for a relation within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/schemas/{name}` (success 200)
- CLI: `aws cleanrooms get-schema`
- boto3: `get_schema` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetSchema`
- Read-only

Request (`GetSchemaInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID. |
| `name` | string | uri | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the relation to retrieve the schema for. |

Response (`GetSchemaOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schema` | [Schema](shapes-3.md#schema) | body |  | The entire schema object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetSchemaAnalysisRule`

- Retrieves a schema analysis rule.
- HTTP: `GET /collaborations/{collaborationIdentifier}/schemas/{name}/analysisRule/{type}` (success 200)
- CLI: `aws cleanrooms get-schema-analysis-rule`
- boto3: `get_schema_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:GetSchemaAnalysisRule`
- Read-only

Request (`GetSchemaAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID. |
| `name` | string | uri | yes | length ..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of the schema to retrieve the analysis rule for. |
| `type` | [AnalysisRuleType](shapes-1.md#analysisruletype) | uri | yes |  | The type of the schema analysis rule to retrieve. Schema analysis rules are uniquely identified by a combination of the collaboration, the schema name, and their type. |

Response (`GetSchemaAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [AnalysisRule](shapes-2.md#analysisrule) | body |  | A specification about how data from the configured table can be used. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAnalysisLogExports`

- Lists analysis log exports, sorted by the most recent export. Results are paginated. Use the `nextToken` parameter to retrieve additional results.
- HTTP: `GET /memberships/{membershipIdentifier}/analysislogexports` (success 200)
- CLI: `aws cleanrooms list-analysis-log-exports`
- boto3: `list_analysis_log_exports` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListAnalysisLogExports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `analysisLogExports`
- Read-only

Request (`ListAnalysisLogExportsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership to list analysis log exports for. Currently accepts the membership ID. |
| `analysisIdentifier` | string | query `analysisIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A filter on the unique identifier of the protected query that the analysis logs were exported for. |
| `status` | [AnalysisLogExportStatus](shapes-1.md#analysislogexportstatus) | query `status` | no |  | A filter on the status of the analysis log export. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListAnalysisLogExportsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `analysisLogExports` | list<[AnalysisLogExportSummary](shapes-2.md#analysislogexportsummary)> | body |  | A list of analysis log exports. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAnalysisTemplates`

- Lists analysis templates that the caller owns.
- HTTP: `GET /memberships/{membershipIdentifier}/analysistemplates` (success 200)
- CLI: `aws cleanrooms list-analysis-templates`
- boto3: `list_analysis_templates` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListAnalysisTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `analysisTemplateSummaries`
- Read-only

Request (`ListAnalysisTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListAnalysisTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `analysisTemplateSummaries` | list<[AnalysisTemplateSummary](shapes-1.md#analysistemplatesummary)> | body |  | Lists analysis template metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCollaborationAnalysisTemplates`

- Lists analysis templates within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/analysistemplates` (success 200)
- CLI: `aws cleanrooms list-collaboration-analysis-templates`
- boto3: `list_collaboration_analysis_templates` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborationAnalysisTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationAnalysisTemplateSummaries`
- Read-only

Request (`ListCollaborationAnalysisTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListCollaborationAnalysisTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `collaborationAnalysisTemplateSummaries` | list<[CollaborationAnalysisTemplateSummary](shapes-1.md#collaborationanalysistemplatesummary)> | body |  | The metadata of the analysis template within a collaboration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCollaborationChangeRequests`

- Lists all change requests for a collaboration with pagination support. Returns change requests sorted by creation time.
- HTTP: `GET /collaborations/{collaborationIdentifier}/changeRequests` (success 200)
- CLI: `aws cleanrooms list-collaboration-change-requests`
- boto3: `list_collaboration_change_requests` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborationChangeRequests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationChangeRequestSummaries`
- Read-only

Request (`ListCollaborationChangeRequestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that the change request is made against. |
| `status` | [ChangeRequestStatus](shapes-1.md#changerequeststatus) | query `status` | no |  | A filter to only return change requests with the specified status. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. |

Response (`ListCollaborationChangeRequestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationChangeRequestSummaries` | list<[CollaborationChangeRequestSummary](shapes-3.md#collaborationchangerequestsummary)> | body |  | The list of collaboration change request summaries. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/cleanrooms/2022-02-17/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cleanrooms/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
