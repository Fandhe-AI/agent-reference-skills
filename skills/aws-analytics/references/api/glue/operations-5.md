---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue operations (glue) (part 5/6)

## Signature / Usage

Operations of `glue` (sdkId `Glue`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListMLTransforms`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSGlue.ListMLTransforms
```

## Options / Props

### `ListMLTransforms`

- Retrieves a sortable, filterable list of existing Glue machine learning transforms in this Amazon Web Services account, or the resources with the specified tag. This operation takes the optional `Tags` field, which you can use as a filter of the responses so that tagged resources can be retrieved as a group. If you choose to use tag filtering, only resources with the tags are retrieved.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListMLTransforms`
- CLI: `aws glue list-ml-transforms`
- boto3: `list_ml_transforms` (client `glue`)
- IAM actions: `glue:ListMLTransforms`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMLTransformsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |
| `Filter` | [TransformFilterCriteria](shapes-6.md#transformfiltercriteria) | no |  | A `TransformFilterCriteria` used to filter the machine learning transforms. |
| `Sort` | [TransformSortCriteria](shapes-6.md#transformsortcriteria) | no |  | A `TransformSortCriteria` used to sort the machine learning transforms. |
| `Tags` | map<string, string> | no | length 0..50 | Specifies to return only these tagged resources. |

Response (`ListMLTransformsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformIds` | list<string> |  | The identifiers of all the machine learning transforms in the account, or the machine learning transforms with the specified tags. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last metric available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListMaterializedViewRefreshTaskRuns`

- List all task runs for a particular account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListMaterializedViewRefreshTaskRuns`
- CLI: `aws glue list-materialized-view-refresh-task-runs`
- boto3: `list_materialized_view_refresh_task_runs` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MaterializedViewRefreshTaskRuns`, pageSize `MaxResults`

Request (`ListMaterializedViewRefreshTaskRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the account ID is used by default. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database where the table resides. |
| `TableName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the materialized view. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListMaterializedViewRefreshTaskRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaterializedViewRefreshTaskRuns` | list<[MaterializedViewRefreshTaskRun](shapes-3.md#materializedviewrefreshtaskrun)> |  | The results of the ListMaterializedViewRefreshTaskRuns action. |
| `NextToken` | string |  | A continuation token, if not all task run IDs have yet been returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListRegistries`

- Returns a list of registries that you have created, with minimal registry information. Registries in the `Deleting` status will not be included in the results. Empty results will be returned if there are no registries available.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListRegistries`
- CLI: `aws glue list-registries`
- boto3: `list_registries` (client `glue`)
- IAM actions: `glue:ListRegistries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Registries`, pageSize `MaxResults`

Request (`ListRegistriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | Maximum number of results required per page. If the value is not supplied, this will be defaulted to 25 per page. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListRegistriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Registries` | list<[RegistryListItem](shapes-4.md#registrylistitem)> |  | An array of `RegistryDetailedListItem` objects containing minimal details of each registry. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `ListSchemaVersions`

- Returns a list of schema versions that you have created, with minimal information. Schema versions in Deleted status will not be included in the results. Empty results will be returned if there are no schema versions available.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListSchemaVersions`
- CLI: `aws glue list-schema-versions`
- boto3: `list_schema_versions` (client `glue`)
- IAM actions: `glue:ListSchemaVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Schemas`, pageSize `MaxResults`

Request (`ListSchemaVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results required per page. If the value is not supplied, this will be defaulted to 25 per page. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListSchemaVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Schemas` | list<[SchemaVersionListItem](shapes-5.md#schemaversionlistitem)> |  | An array of `SchemaVersionList` objects containing details of each schema version. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `ListSchemas`

- Returns a list of schemas with minimal details. Schemas in Deleting status will not be included in the results. Empty results will be returned if there are no schemas available.<br>When the `RegistryId` is not provided, all the schemas across registries will be part of the API response.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListSchemas`
- CLI: `aws glue list-schemas`
- boto3: `list_schemas` (client `glue`)
- IAM actions: `glue:ListSchemas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Schemas`, pageSize `MaxResults`

Request (`ListSchemasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryId` | [RegistryId](shapes-4.md#registryid) | no |  | A wrapper structure that may contain the registry name and Amazon Resource Name (ARN). |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results required per page. If the value is not supplied, this will be defaulted to 25 per page. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListSchemasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Schemas` | list<[SchemaListItem](shapes-5.md#schemalistitem)> |  | An array of `SchemaListItem` objects containing details of each schema. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `ListSessions`

- Retrieve a list of sessions.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListSessions`
- CLI: `aws glue list-sessions`
- boto3: `list_sessions` (client `glue`)
- IAM actions: `glue:ListSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..400000 | The token for the next set of results, or null if there are no more result. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results. |
| `Tags` | map<string, string> | no | length 0..50 | Tags belonging to the session. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |

Response (`ListSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ids` | list<string> |  | Returns the ID of the session. |
| `Sessions` | list<[Session](shapes-7.md#session)> |  | Returns the session object. |
| `NextToken` | string | length 0..400000 | The token for the next set of results, or null if there are no more result. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListStatements`

- Lists statements for the session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListStatements`
- CLI: `aws glue list-statements`
- boto3: `list_statements` (client `glue`)
- IAM actions: `glue:ListStatements`

Request (`ListStatementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Session ID of the statements. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request to list statements. |
| `NextToken` | string | no | length 0..400000 | A continuation token, if this is a continuation call. |

Response (`ListStatementsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Statements` | list<[Statement](shapes-5.md#statement)> |  | Returns the list of statements. |
| `NextToken` | string | length 0..400000 | A continuation token, if not all statements have yet been returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListTableOptimizerRuns`

- Lists the history of previous optimizer runs for a specific table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListTableOptimizerRuns`
- CLI: `aws glue list-table-optimizer-runs`
- boto3: `list_table_optimizer_runs` (client `glue`)
- IAM actions: `glue:ListTableOptimizerRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TableOptimizerRuns`, pageSize `MaxResults`

Request (`ListTableOptimizerRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `Type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | yes |  | The type of table optimizer. |
| `MaxResults` | integer | no | model default `0` | The maximum number of optimizer runs to return on each call. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListTableOptimizerRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CatalogId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `NextToken` | string |  | A continuation token for paginating the returned list of optimizer runs, returned if the current segment of the list is not the last. |
| `TableOptimizerRuns` | list<[TableOptimizerRun](shapes-5.md#tableoptimizerrun)> |  | A list of the optimizer runs associated with a table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception), [`ValidationException`](shapes-6.md#validationexception)

### `ListTriggers`

- Retrieves the names of all trigger resources in this Amazon Web Services account, or the resources with the specified tag. This operation allows you to see which resources are available in your account, and their names.<br>This operation takes the optional `Tags` field, which you can use as a filter on the response so that tagged resources can be retrieved as a group. If you choose to use tags filtering, only resources with the tag are retrieved.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListTriggers`
- CLI: `aws glue list-triggers`
- boto3: `list_triggers` (client `glue`)
- IAM actions: `glue:ListTriggers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TriggerNames`, pageSize `MaxResults`

Request (`ListTriggersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `DependentJobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job for which to retrieve triggers. The trigger that can start this job is returned. If there is no such trigger, all triggers are returned. |
| `MaxResults` | integer | no | range 1..200 | The maximum size of a list to return. |
| `Tags` | map<string, string> | no | length 0..50 | Specifies to return only these tagged resources. |

Response (`ListTriggersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TriggerNames` | list<string> |  | The names of all triggers in the account, or the triggers with the specified tags. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last metric available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListUsageProfiles`

- List all the Glue usage profiles.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListUsageProfiles`
- CLI: `aws glue list-usage-profiles`
- boto3: `list_usage_profiles` (client `glue`)
- IAM actions: `glue:ListUsageProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Profiles`, pageSize `MaxResults`

Request (`ListUsageProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..400000 | A continuation token, included if this is a continuation call. |
| `MaxResults` | integer | no | range 1..200 | The maximum number of usage profiles to return in a single response. |

Response (`ListUsageProfilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Profiles` | list<[UsageProfileDefinition](shapes-6.md#usageprofiledefinition)> |  | A list of usage profile (`UsageProfileDefinition`) objects. |
| `NextToken` | string | length 0..400000 | A continuation token, present if the current list segment is not the last. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListWorkflows`

- Lists names of workflows created in the account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListWorkflows`
- CLI: `aws glue list-workflows`
- boto3: `list_workflows` (client `glue`)
- IAM actions: `glue:ListWorkflows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Workflows`, pageSize `MaxResults`

Request (`ListWorkflowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..25 | The maximum size of a list to return. |

Response (`ListWorkflowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workflows` | list<string> | length 1..25 | List of names of workflows in the account. |
| `NextToken` | string |  | A continuation token, if not all workflow names have been returned. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ModifyIntegration`

- Modifies a Zero-ETL integration in the caller's account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ModifyIntegration`
- CLI: `aws glue modify-integration`
- boto3: `modify_integration` (client `glue`)
- IAM actions: `glue:ModifyIntegration`

Request (`ModifyIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | yes | length 1..128 | The Amazon Resource Name (ARN) for the integration. |
| `Description` | string | no | length 0..1000; pattern `^[\S\s]*$` | A description of the integration. |
| `DataFilter` | string | no | length 1..2048 | Selects source tables for the integration using Maxwell filter syntax. |
| `IntegrationConfig` | [IntegrationConfig](shapes-3.md#integrationconfig) | no |  | The configuration settings for the integration. Currently, only the RefreshInterval can be modified. |
| `IntegrationName` | string | no | length 1..128 | A unique name for an integration in Glue. |

Response (`ModifyIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 1..512 | The ARN of the source for the integration. |
| `TargetArn` | string | length 1..512 | The ARN of the target for the integration. |
| `IntegrationName` | string | length 1..128 | A unique name for an integration in Glue. |
| `Description` | string | length 0..1000; pattern `^[\S\s]*$` | A description of the integration. |
| `IntegrationArn` | string | length 1..128 | The Amazon Resource Name (ARN) for the integration. |
| `KmsKeyId` | string | length 1..2048 | The ARN of a KMS key used for encrypting the channel. |
| `AdditionalEncryptionContext` | map<string, string> |  | An optional set of non-secret key–value pairs that contains additional contextual information for encryption. |
| `Tags` | list<[Tag](shapes-6.md#tag)> |  | Metadata assigned to the resource consisting of a list of key-value pairs. |
| `Status` | [IntegrationStatus](shapes-3.md#integrationstatus) |  | The status of the integration being modified.<br>The possible statuses are:<br>- CREATING: The integration is being created.<br>- ACTIVE: The integration creation succeeds.<br>- MODIFYING: The integration is being modified.<br>- FAILED: The integration creation fails.<br>- DELETING: The integration is deleted.<br>- SYNCING: The integration is synchronizing.<br>- NEEDS_ATTENTION: The integration needs attention, such as synchronization. |
| `CreateTime` | timestamp |  | The time when the integration was created, in UTC. |
| `Errors` | list<[IntegrationError](shapes-3.md#integrationerror)> |  | A list of errors associated with the integration modification. |
| `DataFilter` | string | length 1..2048 | Selects source tables for the integration using Maxwell filter syntax. |
| `IntegrationConfig` | [IntegrationConfig](shapes-3.md#integrationconfig) |  | The updated configuration settings for the integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IntegrationConflictOperationFault`](shapes-3.md#integrationconflictoperationfault), [`IntegrationNotFoundFault`](shapes-3.md#integrationnotfoundfault), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`InvalidIntegrationStateFault`](shapes-3.md#invalidintegrationstatefault), [`InvalidStateException`](shapes-3.md#invalidstateexception), [`ValidationException`](shapes-6.md#validationexception)

### `PostLineageEvent`

- Publishes a lineage event to the Glue Data Catalog. The event describes a run and the datasets that it reads and writes. Glue uses the event to build the lineage graph that you retrieve with `GetLineageNode`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PostLineageEvent`
- CLI: `aws glue post-lineage-event`
- boto3: `post_lineage_event` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PostLineageEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Event` | string | yes | length 0..300000; sensitive | The lineage event that you want to post, in OpenLineage format. Supported event types are run events and dataset events. |

Response (`PostLineageEventResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `PublishDataQualityResultV2`

- Note:<br>This operation is intended for internal use. Do not call it directly.<br>AWS Glue Data Quality uses this operation to publish a data quality result.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PublishDataQualityResultV2`
- CLI: `aws glue publish-data-quality-result-v2`
- boto3: `publish_data_quality_result_v2` (client `glue`)
- IAM actions: `glue:PublishDataQuality`
- Idempotent

Request (`PublishDataQualityResultV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | map<string, string> | yes | length 1..10 | The dimensions for the result. |
| `Tags` | map<string, string> | no | length 1..5 | The tags for the result. |
| `ExecutionStartedOn` | timestamp | no |  | The time execution started for the result. |
| `ExecutionCompletedOn` | timestamp | no |  | The time execution completed for the result. |
| `Score` | double | yes | range 0.0..1.0 | The score for the result. |
| `RuleResults` | list<[DataQualityRuleResult](shapes-2.md#dataqualityruleresult)> | yes | length 0..2000 | The rule level results. |
| `AnalyzerResults` | list<[DataQualityAnalyzerResult](shapes-2.md#dataqualityanalyzerresult)> | no | length 0..2000 | The analyzer level results. |
| `Observations` | list<[DataQualityObservation](shapes-3.md#dataqualityobservation)> | no | length 0..50 | The observations for the result. |
| `AggregatedMetrics` | [DataQualityAggregatedMetrics](shapes-1.md#dataqualityaggregatedmetrics) | no |  | The aggregated metrics for the result. |
| `Statistics` | list<[StatisticSummary](shapes-6.md#statisticsummary)> | no |  | The statistics for the result. |
| `RunConfiguration` | [DataQualityConfigurationV2](shapes-4.md#dataqualityconfigurationv2) | no |  | The run configuration for the result. |
| `ClientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The client token for the request. |
| `EvaluationContext` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The evaluation context for the result. |
| `Descriptors` | map<string, string> | no | length 0..10 | The descriptors for the result. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ruleset name for the result. |
| `DataQualitySecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The security configuration for the result. |
| `Telemetry` | [DataQualityTelemetry](shapes-2.md#dataqualitytelemetry) | no |  |  |

Response (`PublishDataQualityResultV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the result. |

Errors: [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `PutAsset`

- Creates or updates an asset in Glue Data Catalog. If the asset already exists, this operation updates it; otherwise, a new asset is created.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutAsset`
- CLI: `aws glue put-asset`
- boto3: `put_asset` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutAssetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetTypeIdentifier` | string | no | length 1..256 | The identifier of the asset type for the asset. This field is required. |
| `Identifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. If an asset with this identifier already exists, it is updated. |
| `Name` | string | yes | length 1..256 | The name of the asset. |
| `Description` | string | no | length 0..2048 | The description of the asset. |
| `Forms` | map<string, [AssetFormInput](shapes-1.md#assetforminput)> | yes |  | The forms to set on the asset, keyed by form name. Each entry specifies the form type and its JSON content. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`PutAssetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `Name` | string | length 1..256 | The name of the asset. |
| `Description` | string | length 0..2048 | The description of the asset. |
| `AssetTypeId` | string | length 1..256 | The identifier of the asset type for this asset. |
| `CreatedAt` | timestamp |  | The timestamp at which the asset was created. |
| `Forms` | map<string, [AssetFormEntry](shapes-1.md#assetformentry)> |  | The forms attached to the asset, keyed by form name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `PutAttachment`

- Attaches a form to an asset or an iterable form item in Glue Data Catalog. If an attachment with the same name already exists, it is overwritten.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutAttachment`
- CLI: `aws glue put-attachment`
- boto3: `put_attachment` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetIdentifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset to attach the form to. |
| `IterableFormName` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form. When specified along with `itemIdentifier`, the attachment targets an item within the iterable form rather than the asset itself. |
| `ItemIdentifier` | string | no | length 1..1087 | The identifier of the item within the iterable form. Required when `iterableFormName` is specified. |
| `AttachmentName` | string | yes | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the attachment. |
| `Content` | string | yes |  | The JSON content of the form, conforming to the schema of the specified form type. |
| `FormTypeIdentifier` | string | no | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type for this attachment. This field is required. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`PutAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssetId` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `IterableFormName` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form, if the attachment targets an item. |
| `ItemId` | string |  | The identifier of the item within the iterable form, if applicable. |
| `AttachmentName` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the attachment. |
| `Content` | string |  | The JSON content of the form that was attached. |
| `FormTypeId` | string | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type for this attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `PutCatalogDiscovery`

- Turns business context and search on or off for the Glue Data Catalog in your account. Set `Mode` to `OPTED_IN` to turn it on, or to `OPTED_OUT` to turn it off.<br>A call with the mode that is already set has no effect, unless the last change failed. In that case the call runs the change again. If an earlier change is still in progress, the call fails with a `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutCatalogDiscovery`
- CLI: `aws glue put-catalog-discovery`
- boto3: `put_catalog_discovery` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`PutCatalogDiscoveryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [CatalogDiscoveryMode](shapes-1.md#catalogdiscoverymode) | no |  | The catalog discovery mode to set. Valid values are `OPTED_IN` and `OPTED_OUT`. This field is required. |

Response (`PutCatalogDiscoveryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Mode` | [CatalogDiscoveryMode](shapes-1.md#catalogdiscoverymode) |  | The catalog discovery mode that is set. |
| `Errors` | list<[CatalogDiscoveryError](shapes-1.md#catalogdiscoveryerror)> | length 0..25 | The problems that occurred while Glue set up the change and that you can fix, such as a missing permission. The mode is still set. After you fix a problem, call `PutCatalogDiscovery` again with the same mode to run the setup again. The list is empty when nothing failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `PutDataCatalogEncryptionSettings`

- Sets the security configuration for a specified catalog. After the configuration has been set, the specified encryption is applied to every catalog write thereafter.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutDataCatalogEncryptionSettings`
- CLI: `aws glue put-data-catalog-encryption-settings`
- boto3: `put_data_catalog_encryption_settings` (client `glue`)
- IAM actions: `glue:PutDataCatalogEncryptionSettings`, `iam:PassRole`

Request (`PutDataCatalogEncryptionSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog to set the security configuration for. If none is provided, the Amazon Web Services account ID is used by default. |
| `DataCatalogEncryptionSettings` | [DataCatalogEncryptionSettings](shapes-2.md#datacatalogencryptionsettings) | yes |  | The security configuration to set. |

Response (`PutDataCatalogEncryptionSettingsResponse`):

(no members)

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `PutDataCatalogExportConfiguration`

- Creates or updates the export configuration for the Glue Data Catalog. Use this operation to enable or disable the export of catalog metadata to S3 Tables.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutDataCatalogExportConfiguration`
- CLI: `aws glue put-data-catalog-export-configuration`
- boto3: `put_data_catalog_export_configuration` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutDataCatalogExportConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `S3TablesConfiguration` | [S3TablesConfiguration](shapes-5.md#s3tablesconfiguration) | no |  | The S3 Tables configuration for the export. The encryption configuration applies only when Glue creates the table bucket that holds the exported catalog metadata. If not specified, the default encryption settings are used. |
| `Assets` | [AssetsExport](shapes-2.md#assetsexport) | no |  | The export setting for asset metadata. Set `S3TablesExport` to `ENABLED` to start exporting asset metadata to S3 Tables, or to `DISABLED` to stop exporting. |
| `Lineage` | [LineageExport](shapes-3.md#lineageexport) | no |  | The export setting for lineage events. Set `S3TablesExport` to `ENABLED` to start exporting lineage events to the `lineage.events` table in the same `aws-catalog` table bucket and with the same encryption configuration as the catalog metadata export, or to `DISABLED` to stop exporting. |
| `DataQuality` | [DataQualityExport](shapes-2.md#dataqualityexport) | no |  | The export setting for data quality results. Set `S3TablesExport` to `ENABLED` to start exporting Glue Data Quality results to tables in the same `aws-catalog` table bucket and with the same encryption configuration as the catalog metadata export, or to `DISABLED` to stop exporting. Results produced before the export is enabled are not exported. |

Response (`PutDataCatalogExportConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3TablesConfiguration` | [S3TablesConfiguration](shapes-5.md#s3tablesconfiguration) |  | The S3 Tables configuration for the export. |
| `Assets` | [AssetsExport](shapes-2.md#assetsexport) |  | The export setting for asset metadata. |
| `Lineage` | [LineageExport](shapes-3.md#lineageexport) |  | The export setting for lineage events. |
| `DataQuality` | [DataQualityExport](shapes-2.md#dataqualityexport) |  | The export setting for data quality results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `PutDataQualityProfileAnnotation`

- Annotate all datapoints for a Profile.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutDataQualityProfileAnnotation`
- CLI: `aws glue put-data-quality-profile-annotation`
- boto3: `put_data_quality_profile_annotation` (client `glue`)
- IAM actions: `glue:PutDataQualityProfileAnnotation`

Request (`PutDataQualityProfileAnnotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the data quality monitoring profile to annotate. |
| `InclusionAnnotation` | [InclusionAnnotationValue](shapes-3.md#inclusionannotationvalue) | yes |  | The inclusion annotation value to apply to the profile. |

Response (`PutDataQualityProfileAnnotationResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `PutFormType`

- Creates or updates a form type in Glue Data Catalog. A form type defines the schema for structured metadata that can be attached to assets.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutFormType`
- CLI: `aws glue put-form-type`
- boto3: `put_form_type` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutFormTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[A-Z]\w*$` | The name of the form type. Must start with an uppercase letter. |
| `Schema` | string | yes | length 1..100000 | The Smithy IDL schema definition for the form type. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`PutFormTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type. |
| `Name` | string | length 1..128; pattern `^[A-Z]\w*$` | The name of the form type. |
| `Schema` | string | length 1..100000 | The Smithy IDL schema of the form type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `PutResourcePolicy`

- Sets the Data Catalog resource policy for access control.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutResourcePolicy`
- CLI: `aws glue put-resource-policy`
- boto3: `put_resource_policy` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyInJson` | string | yes | length 2.. | Contains the policy document to set, in JSON format. |
| `ResourceArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | Do not use. For internal use only. |
| `PolicyHashCondition` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The hash value returned when the previous policy was set using `PutResourcePolicy`. Its purpose is to prevent concurrent modifications of a policy. Do not use this parameter if no previous policy has been set. |
| `PolicyExistsCondition` | [ExistCondition](shapes-2.md#existcondition) | no |  | A value of `MUST_EXIST` is used to update a policy. A value of `NOT_EXIST` is used to create a new policy. If a value of `NONE` or a null value is used, the call does not depend on the existence of a policy. |
| `EnableHybrid` | [EnableHybridValues](shapes-2.md#enablehybridvalues) | no |  | If `'TRUE'`, indicates that you are using both methods to grant cross-account access to Data Catalog resources:<br>- By directly updating the resource policy with `PutResourePolicy`<br>- By using the Grant permissions command on the Amazon Web Services Management Console.<br>Must be set to `'TRUE'` if you have already used the Management Console to grant cross-account access, otherwise the call fails. Default is 'FALSE'. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyHash` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A hash of the policy that has just been set. This must be included in a subsequent call that overwrites or updates this policy. |

Errors: [`ConditionCheckFailureException`](shapes-1.md#conditioncheckfailureexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `PutSchemaVersionMetadata`

- Puts the metadata key value pair for a specified schema version ID. A maximum of 10 key value pairs will be allowed per schema version. They can be added over one or more calls.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutSchemaVersionMetadata`
- CLI: `aws glue put-schema-version-metadata`
- boto3: `put_schema_version_metadata` (client `glue`)
- IAM actions: `glue:PutSchemaVersionMetadata`

Request (`PutSchemaVersionMetadataInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | no |  | The unique ID for the schema. |
| `SchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | no |  | The version number of the schema. |
| `SchemaVersionId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique version ID of the schema version. |
| `MetadataKeyValue` | [MetadataKeyValuePair](shapes-3.md#metadatakeyvaluepair) | yes |  | The metadata key's corresponding value. |

Response (`PutSchemaVersionMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) for the schema. |
| `SchemaName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name for the schema. |
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name for the registry. |
| `LatestVersion` | boolean | model default `false` | The latest version of the schema. |
| `VersionNumber` | long | range 1..100000 | The version number of the schema. |
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique version ID of the schema version. |
| `MetadataKey` | string | length 1..128; pattern `^[a-zA-Z0-9+-=._./@]+$` | The metadata key. |
| `MetadataValue` | string | length 1..256; pattern `^[a-zA-Z0-9+-=._./@]+$` | The value of the metadata key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `PutWorkflowRunProperties`

- Puts the specified workflow run properties for the given workflow run. If a property already exists for the specified run, then it overrides the value otherwise adds the property to existing properties.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.PutWorkflowRunProperties`
- CLI: `aws glue put-workflow-run-properties`
- boto3: `put_workflow_run_properties` (client `glue`)
- IAM actions: `glue:PutWorkflowRunProperties`

Request (`PutWorkflowRunPropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow which was run. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the workflow run for which the run properties should be updated. |
| `RunProperties` | map<string, string> | yes |  | The properties to put for the specified run.<br>Run properties may be logged. Do not pass plaintext secrets as properties. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to use them within the workflow run. |

Response (`PutWorkflowRunPropertiesResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `QuerySchemaVersionMetadata`

- Queries for the schema version metadata information.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.QuerySchemaVersionMetadata`
- CLI: `aws glue query-schema-version-metadata`
- boto3: `query_schema_version_metadata` (client `glue`)
- IAM actions: `glue:QuerySchemaVersionMetadata`

Request (`QuerySchemaVersionMetadataInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | no |  | A wrapper structure that may contain the schema name and Amazon Resource Name (ARN). |
| `SchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | no |  | The version number of the schema. |
| `SchemaVersionId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique version ID of the schema version. |
| `MetadataList` | list<[MetadataKeyValuePair](shapes-3.md#metadatakeyvaluepair)> | no |  | Search key-value pairs for metadata, if they are not provided all the metadata information will be fetched. |
| `MaxResults` | integer | no | range 1..50 | Maximum number of results required per page. If the value is not supplied, this will be defaulted to 25 per page. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`QuerySchemaVersionMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetadataInfoMap` | map<string, [MetadataInfo](shapes-4.md#metadatainfo)> |  | A map of a metadata key and associated values. |
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique version ID of the schema version. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `RegisterConnectionType`

- Registers a custom connection type in Glue based on the configuration provided. This operation enables customers to configure custom connectors for any data source with REST-based APIs, eliminating the need for building custom Lambda connectors.<br>The registered connection type stores details about how requests and responses are interpreted by REST sources, including connection properties, authentication configuration, and REST configuration with entity definitions. Once registered, customers can create connections using this connection type and work with them the same way as natively supported Glue connectors.<br>Supports multiple authentication types including Basic, OAuth2 (Client Credentials, JWT Bearer, Authorization Code), and Custom Auth configurations.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.RegisterConnectionType`
- CLI: `aws glue register-connection-type`
- boto3: `register_connection_type` (client `glue`)
- IAM actions: `glue:RegisterConnectionType`, `glue:TagResource`

Request (`RegisterConnectionTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionType` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection type. Must be between 1 and 255 characters and must be prefixed with "REST-" to indicate it is a REST-based connector. |
| `IntegrationType` | [IntegrationType](shapes-3.md#integrationtype) | yes |  | The integration type for the connection. Currently only "REST" protocol is supported. |
| `Description` | string | no | length 0..1024 | A description of the connection type. Can be up to 2048 characters and provides details about the purpose and functionality of the connection type. |
| `ConnectionProperties` | [ConnectionPropertiesConfiguration](shapes-4.md#connectionpropertiesconfiguration) | yes |  | Defines the base URL and additional request parameters needed during connection creation for this connection type. |
| `ConnectorAuthenticationConfiguration` | [ConnectorAuthenticationConfiguration](shapes-4.md#connectorauthenticationconfiguration) | yes |  | Defines the supported authentication types and required properties for this connection type, including Basic, OAuth2, and Custom authentication methods. |
| `RestConfiguration` | [RestConfiguration](shapes-5.md#restconfiguration) | yes |  | Defines the HTTP request and response configuration, validation endpoint, and entity configurations for REST API interactions. |
| `Tags` | map<string, string> | no | length 0..50 | The tags you assign to the connection type. |

Response (`RegisterConnectionTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionTypeArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the registered connection type. This unique identifier can be used to reference the connection type in other Glue operations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ValidationException`](shapes-6.md#validationexception)

### `RegisterSchemaVersion`

- Adds a new version to the existing schema. Returns an error if new version of schema does not meet the compatibility requirements of the schema set. This API will not create a new schema set and will return a 404 error if the schema set is not already present in the Schema Registry.<br>If this is the first schema definition to be registered in the Schema Registry, this API will store the schema version and return immediately. Otherwise, this call has the potential to run longer than other operations due to compatibility modes. You can call the `GetSchemaVersion` API with the `SchemaVersionId` to check compatibility modes.<br>If the same schema definition is already stored in Schema Registry as a version, the schema ID of the existing schema is returned to the caller.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.RegisterSchemaVersion`
- CLI: `aws glue register-schema-version`
- boto3: `register_schema_version` (client `glue`)
- IAM actions: `glue:RegisterSchemaVersion`

Request (`RegisterSchemaVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided. |
| `SchemaDefinition` | string | yes | length 1..170000; pattern `\S` | The schema definition using the `DataFormat` setting for the `SchemaName`. |

Response (`RegisterSchemaVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique ID that represents the version of this schema. |
| `VersionNumber` | long | range 1..100000 | The version of this schema (for sync flow only, in case this is the first version). |
| `Status` | [SchemaVersionStatus](shapes-5.md#schemaversionstatus) |  | The status of the schema version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `RemoveSchemaVersionMetadata`

- Removes a key value pair from the schema version metadata for the specified schema version ID.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.RemoveSchemaVersionMetadata`
- CLI: `aws glue remove-schema-version-metadata`
- boto3: `remove_schema_version_metadata` (client `glue`)
- IAM actions: `glue:RemoveSchemaVersionMetadata`

Request (`RemoveSchemaVersionMetadataInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | no |  | A wrapper structure that may contain the schema name and Amazon Resource Name (ARN). |
| `SchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | no |  | The version number of the schema. |
| `SchemaVersionId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique version ID of the schema version. |
| `MetadataKeyValue` | [MetadataKeyValuePair](shapes-3.md#metadatakeyvaluepair) | yes |  | The value of the metadata key. |

Response (`RemoveSchemaVersionMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `SchemaName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema. |
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry. |
| `LatestVersion` | boolean | model default `false` | The latest version of the schema. |
| `VersionNumber` | long | range 1..100000 | The version number of the schema. |
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version ID for the schema version. |
| `MetadataKey` | string | length 1..128; pattern `^[a-zA-Z0-9+-=._./@]+$` | The metadata key. |
| `MetadataValue` | string | length 1..256; pattern `^[a-zA-Z0-9+-=._./@]+$` | The value of the metadata key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `ResetJobBookmark`

- Resets a bookmark entry.<br>For more information about enabling and using job bookmarks, see:<br>- [Tracking processed data using job bookmarks](https://docs.aws.amazon.com/glue/latest/dg/monitor-continuations.html)<br>- [Job parameters used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html)<br>- [Job structure](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-jobs-job.html#aws-glue-api-jobs-job-Job)
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ResetJobBookmark`
- CLI: `aws glue reset-job-bookmark`
- boto3: `reset_job_bookmark` (client `glue`)
- IAM actions: `glue:ResetJobBookmark`

Request (`ResetJobBookmarkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes |  | The name of the job in question. |
| `RunId` | string | no |  | The unique run identifier associated with this job run. |

Response (`ResetJobBookmarkResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobBookmarkEntry` | [JobBookmarkEntry](shapes-3.md#jobbookmarkentry) |  | The reset bookmark entry. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ResumeWorkflowRun`

- Restarts selected nodes of a previous partially completed workflow run and resumes the workflow run. The selected nodes and all nodes that are downstream from the selected nodes are run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ResumeWorkflowRun`
- CLI: `aws glue resume-workflow-run`
- boto3: `resume_workflow_run` (client `glue`)
- IAM actions: `glue:ResumeWorkflowRun`

Request (`ResumeWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow to resume. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the workflow run to resume. |
| `NodeIds` | list<string> | yes |  | A list of the node IDs for the nodes you want to restart. The nodes that are to be restarted must have a run attempt in the original run. |

Response (`ResumeWorkflowRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The new ID assigned to the resumed workflow run. Each resume of a workflow run will have a new run ID. |
| `NodeIds` | list<string> |  | A list of the node IDs for the nodes that were actually restarted. |

Errors: [`ConcurrentRunsExceededException`](shapes-1.md#concurrentrunsexceededexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalWorkflowStateException`](shapes-3.md#illegalworkflowstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `RunStatement`

- Executes the statement.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.RunStatement`
- CLI: `aws glue run-statement`
- boto3: `run_statement` (client `glue`)
- IAM actions: `glue:RunStatement`

Request (`RunStatementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Session Id of the statement to be run. |
| `Code` | string | yes | length 0..68000 | The statement code to be run. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |

Response (`RunStatementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | integer | model default `0` | Returns the Id of the statement that was run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`SessionBusyException`](shapes-5.md#sessionbusyexception), [`ValidationException`](shapes-6.md#validationexception)

### `SearchAssets`

- Searches for assets in Glue Data Catalog using full-text search, filters, and sorting. Returns matching assets with relevance-ranked results.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.SearchAssets`
- CLI: `aws glue search-assets`
- boto3: `search_assets` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`SearchAssetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchText` | string | no | length 1..1000 | The text to search for. At least one of `searchText` or `filterClause` must be provided. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `Sort` | [SearchSort](shapes-5.md#searchsort) | no |  | The sort criteria for the search results. |
| `FilterClause` | [SearchFilterClause](shapes-5.md#searchfilterclause) | no |  | The filter clause to apply to the search. Supports nested AND/OR logic with attribute-level and map-level filters. |

Response (`SearchAssetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[SearchResultItem](shapes-5.md#searchresultitem)> |  | The list of assets matching the search criteria. |
| `NextToken` | string |  | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `SearchTables`

- Searches a set of tables based on properties in the table metadata as well as on the parent database. You can search against text or filter conditions.<br>You can only get tables that you have access to based on the security policies defined in Lake Formation. You need at least a read-only access to the table for it to be returned. If you do not have access to all the columns in the table, these columns will not be searched against when returning the list of tables back to you. If you have access to the columns but not the data in the columns, those columns and the associated metadata for those columns will be included in the search.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.SearchTables`
- CLI: `aws glue search-tables`
- boto3: `search_tables` (client `glue`)
- IAM actions: `glue:SearchTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`SearchTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier, consisting of `account_id`. |
| `NextToken` | string | no |  | A continuation token, included if this is a continuation call. |
| `Filters` | list<[PropertyPredicate](shapes-4.md#propertypredicate)> | no |  | A list of key-value pairs, and a comparator used to filter the search results. Returns all entities matching the predicate.<br>The `Comparator` member of the `PropertyPredicate` struct is used only for time fields, and can be omitted for other field types. Also, when comparing string values, such as when `Key=Name`, a fuzzy match algorithm is used. The `Key` field (for example, the value of the `Name` field) is split on certain punctuation characters, for example, -, :, #, etc. into tokens. Then each token is exact-match compared with the `Value` member of `PropertyPredicate`. For example, if `Key=Name` and `Value=link`, tables named `customer-link` and `xx-link-yy` are returned, but `xxlinkyy` is not returned. |
| `SearchText` | string | no | length 1..1024 | A string used for a text search.<br>Specifying a value in quotes filters based on an exact match to the value. |
| `SortCriteria` | list<[SortCriterion](shapes-5.md#sortcriterion)> | no | length 0..1 | A list of criteria for sorting the results by a field name, in an ascending or descending order. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of tables to return in a single response. |
| `ResourceShareType` | [ResourceShareType](shapes-4.md#resourcesharetype) | no |  | Allows you to specify that you want to search the tables shared with your account. The allowable values are `FOREIGN` or `ALL`.<br>- If set to `FOREIGN`, will search the tables shared with your account.<br>- If set to `ALL`, will search the tables shared with your account, as well as the tables in yor local account. |
| `IncludeStatusDetails` | boolean | no |  | Specifies whether to include status details related to a request to create or update an Glue Data Catalog view. |

Response (`SearchTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | A continuation token, present if the current list segment is not the last. |
| `TableList` | list<[Table](shapes-6.md#table)> |  | A list of the requested `Table` objects. The `SearchTables` response returns only the tables that you have access to. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartBlueprintRun`

- Starts a new run of the specified blueprint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartBlueprintRun`
- CLI: `aws glue start-blueprint-run`
- boto3: `start_blueprint_run` (client `glue`)
- IAM actions: `glue:StartBlueprintRun`, `iam:PassRole`

Request (`StartBlueprintRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | yes | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `Parameters` | string | no | length 1..131072 | Specifies the parameters as a `BlueprintParameters` object. |
| `RoleArn` | string | yes | length 1..1024; pattern `^arn:aws[^:]*:iam::[0-9]*:role/.+$` | Specifies the IAM role used to create the workflow. |

Response (`StartBlueprintRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The run ID for this blueprint run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalBlueprintStateException`](shapes-3.md#illegalblueprintstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StartColumnStatisticsTaskRun`

- Starts a column statistics task run, for a specified table and columns.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartColumnStatisticsTaskRun`
- CLI: `aws glue start-column-statistics-task-run`
- boto3: `start_column_statistics_task_run` (client `glue`)
- IAM actions: `glue:StartColumnStatisticsTaskRun`, `iam:PassRole`

Request (`StartColumnStatisticsTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table to generate statistics. |
| `ColumnNameList` | list<string> | no |  | A list of the column names to generate statistics. If none is supplied, all column names for the table will be used by default. |
| `Role` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The IAM role that the service assumes to generate statistics. |
| `SampleSize` | double | no | range 0..100; model default `0` | The percentage of rows used to generate statistics. If none is supplied, the entire table will be used to generate stats. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the security configuration that is used to encrypt CloudWatch logs for the column stats task run. |

Response (`StartColumnStatisticsTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsTaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the column statistics task run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ColumnStatisticsTaskRunningException`](shapes-1.md#columnstatisticstaskrunningexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StartColumnStatisticsTaskRunSchedule`

- Starts a column statistics task run schedule.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartColumnStatisticsTaskRunSchedule`
- CLI: `aws glue start-column-statistics-task-run-schedule`
- boto3: `start_column_statistics_task_run_schedule` (client `glue`)
- IAM actions: `glue:StartColumnStatisticsTaskRunSchedule`

Request (`StartColumnStatisticsTaskRunScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to start a column statistic task run schedule. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`StartColumnStatisticsTaskRunScheduleResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartCrawler`

- Starts a crawl using the specified crawler, regardless of what is scheduled. If the crawler is already running, returns a [CrawlerRunningException](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-exceptions.html#aws-glue-api-exceptions-CrawlerRunningException).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartCrawler`
- CLI: `aws glue start-crawler`
- boto3: `start_crawler` (client `glue`)
- IAM actions: `glue:StartCrawler`

Request (`StartCrawlerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the crawler to start. |

Response (`StartCrawlerResponse`):

(no members)

Errors: [`CrawlerRunningException`](shapes-1.md#crawlerrunningexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartCrawlerSchedule`

- Changes the schedule state of the specified crawler to `SCHEDULED`, unless the crawler is already running or the schedule state is already `SCHEDULED`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartCrawlerSchedule`
- CLI: `aws glue start-crawler-schedule`
- boto3: `start_crawler_schedule` (client `glue`)
- IAM actions: `glue:StartCrawlerSchedule`

Request (`StartCrawlerScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the crawler to schedule. |

Response (`StartCrawlerScheduleResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`NoScheduleException`](shapes-4.md#noscheduleexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`SchedulerRunningException`](shapes-5.md#schedulerrunningexception), [`SchedulerTransitioningException`](shapes-5.md#schedulertransitioningexception)

### `StartDataQualityRuleRecommendationRun`

- Starts a recommendation run that is used to generate rules when you don't know what rules to write. Glue Data Quality analyzes the data and comes up with recommendations for a potential ruleset. You can then triage the ruleset and modify the generated ruleset to your liking.<br>Recommendation runs are automatically deleted after 90 days.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartDataQualityRuleRecommendationRun`
- CLI: `aws glue start-data-quality-rule-recommendation-run`
- boto3: `start_data_quality_rule_recommendation_run` (client `glue`)
- IAM actions: `glue:StartDataQualityRuleRecommendationRun`, `iam:PassRole`
- Idempotent

Request (`StartDataQualityRuleRecommendationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-2.md#datasource) | yes |  | The data source (Glue table) associated with this run. |
| `Role` | string | yes |  | The IAM role that Glue assumes to access resources for the run.<br>For more information, see [Configure IAM permissions for Glue Data Quality](https://docs.aws.amazon.com/glue/latest/dg/data-quality-authorization.html). |
| `NumberOfWorkers` | integer | no |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | no | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `CreatedRulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the ruleset. |
| `DataQualitySecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration created with the data quality encryption option. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Used for idempotency and is recommended to be set to a random ID (such as a UUID) to avoid creating or starting multiple instances of the same resource. |
| `AdditionalRunOptions` | [DataQualityRuleRecommendationRunAdditionalRunOptions](shapes-2.md#dataqualityrulerecommendationrunadditionalrunoptions) | no |  | Additional run options you can specify for a recommendation run. |
| `RecommendationMode` | [RecommendationMode](shapes-4.md#recommendationmode) | no |  | The mode that Glue Data Quality uses to recommend rules.<br>The default is `BASIC`. |

Response (`StartDataQualityRuleRecommendationRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartDataQualityRulesetEvaluationRun`

- Once you have a ruleset definition (either recommended or your own), you call this operation to evaluate the ruleset against a data source (Glue table). The evaluation computes results which you can retrieve with the `GetDataQualityResult` API.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartDataQualityRulesetEvaluationRun`
- CLI: `aws glue start-data-quality-ruleset-evaluation-run`
- boto3: `start_data_quality_ruleset_evaluation_run` (client `glue`)
- IAM actions: `glue:StartDataQualityRulesetEvaluationRun`, `iam:PassRole`
- Idempotent

Request (`StartDataQualityRulesetEvaluationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-2.md#datasource) | yes |  | The data source (Glue table) associated with this run. |
| `Role` | string | yes |  | An IAM role supplied to encrypt the results of the run. |
| `NumberOfWorkers` | integer | no |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | no | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Used for idempotency and is recommended to be set to a random ID (such as a UUID) to avoid creating or starting multiple instances of the same resource. |
| `AdditionalRunOptions` | [DataQualityEvaluationRunAdditionalRunOptions](shapes-4.md#dataqualityevaluationrunadditionalrunoptions) | no |  | Additional run options you can specify for an evaluation run. |
| `RulesetNames` | list<string> | yes | length 1..10 | A list of ruleset names. |
| `AdditionalDataSources` | map<string, [DataSource](shapes-2.md#datasource)> | no |  | A map of reference strings to additional data sources you can specify for an evaluation run. |

Response (`StartDataQualityRulesetEvaluationRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartExportLabelsTaskRun`

- Begins an asynchronous task to export all labeled data for a particular transform. This task is the only label-related API call that is not part of the typical active learning workflow. You typically use `StartExportLabelsTaskRun` when you want to work with all of your existing labels at the same time, such as when you want to remove or change labels that were previously submitted as truth. This API operation accepts the `TransformId` whose labels you want to export and an Amazon Simple Storage Service (Amazon S3) path to export the labels to. The operation returns a `TaskRunId`. You can check on the status of your task run by calling the `GetMLTaskRun` API.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartExportLabelsTaskRun`
- CLI: `aws glue start-export-labels-task-run`
- boto3: `start_export_labels_task_run` (client `glue`)
- IAM actions: `glue:StartExportLabelsTaskRun`

Request (`StartExportLabelsTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `OutputS3Path` | string | yes |  | The Amazon S3 path where you export the labels. |

Response (`StartExportLabelsTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the task run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartImportLabelsTaskRun`

- Enables you to provide additional labels (examples of truth) to be used to teach the machine learning transform and improve its quality. This API operation is generally used as part of the active learning workflow that starts with the `StartMLLabelingSetGenerationTaskRun` call and that ultimately results in improving the quality of your machine learning transform.<br>After the `StartMLLabelingSetGenerationTaskRun` finishes, Glue machine learning will have generated a series of questions for humans to answer. (Answering these questions is often called 'labeling' in the machine learning workflows). In the case of the `FindMatches` transform, these questions are of the form, “What is the correct way to group these rows together into groups composed entirely of matching records?” After the labeling process is finished, users upload their answers/labels with a call to `StartImportLabelsTaskRun`. After `StartImportLabelsTaskRun` finishes, all future runs of the machine learning transform use the new and improved labels and perform a higher-quality transformation.<br>By default, `StartMLLabelingSetGenerationTaskRun` continually learns from and combines all labels that you upload unless you set `Replace` to true. If you set `Replace` to true, `StartImportLabelsTaskRun` deletes and forgets all previously uploaded labels and learns only from the exact set that you upload. Replacing labels can be helpful if you realize that you previously uploaded incorrect labels, and you believe that they are having a negative effect on your transform quality.<br>You can check on the status of your task run by calling the `GetMLTaskRun` operation.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartImportLabelsTaskRun`
- CLI: `aws glue start-import-labels-task-run`
- boto3: `start_import_labels_task_run` (client `glue`)
- IAM actions: `glue:StartImportLabelsTaskRun`

Request (`StartImportLabelsTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `InputS3Path` | string | yes |  | The Amazon Simple Storage Service (Amazon S3) path from where you import the labels. |
| `ReplaceAllLabels` | boolean | no | model default `false` | Indicates whether to overwrite your existing labels. |

Response (`StartImportLabelsTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the task run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StartJobRun`

- Starts a job run using a job definition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartJobRun`
- CLI: `aws glue start-job-run`
- boto3: `start_job_run` (client `glue`)
- IAM actions: `glue:GetUsageProfile`, `glue:StartJobRun`

Request (`StartJobRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition to use. |
| `JobRunQueuingEnabled` | boolean | no |  | Specifies whether job run queuing is enabled for the job run.<br>A value of true means job run queuing is enabled for the job run. If false or not populated, the job run will not be considered for queueing. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of a previous `JobRun` to retry. |
| `Arguments` | map<string, string> | no |  | The job arguments associated with this run. For this job run, they replace the default arguments set in the job definition itself.<br>You can specify arguments here that your own job-execution script consumes, as well as arguments that Glue itself consumes.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Secrets Manager or other secret management mechanism if you intend to keep them within the Job.<br>For information about how to specify and consume your own Job arguments, see the [Calling Glue APIs in Python](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python-calling.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Spark jobs, see the [Special Parameters Used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Ray jobs, see [Using job parameters in Ray jobs](https://docs.aws.amazon.com/glue/latest/dg/author-job-ray-job-parameters.html) in the developer guide. |
| `AllocatedCapacity` | integer | no | model default `0`; deprecated: This property is deprecated, use MaxCapacity instead. | This field is deprecated. Use `MaxCapacity` instead.<br>The number of Glue data processing units (DPUs) to allocate to this JobRun. You can allocate a minimum of 2 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/). |
| `Timeout` | integer | no | range 1.. | The `JobRun` timeout in minutes. This is the maximum time that a job run can consume resources before it is terminated and enters `TIMEOUT` status. This value overrides the timeout value set in the parent job.<br>Jobs must have timeout values less than 7 days or 10080 minutes. Otherwise, the jobs will throw an exception.<br>When the value is left blank, the timeout is defaulted to 2,880 minutes for Glue version 4.0 and earlier, or 480 minutes for Glue version 5.0 and later.<br>Any existing Glue jobs that had a timeout value greater than 7 days will be defaulted to 7 days. For instance if you have specified a timeout of 20 days for a batch job, it will be stopped on the 7th day.<br>For streaming jobs, if you have set up a maintenance window, it will be restarted during the maintenance window after 7 days. |
| `MaxCapacity` | double | no |  | For Glue version 1.0 or earlier jobs, using the standard worker type, the number of Glue data processing units (DPUs) that can be allocated when this job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>For Glue version 2.0+ jobs, you cannot specify a `Maximum capacity`. Instead, you should specify a `Worker type` and the `Number of workers`.<br>Do not set `MaxCapacity` if using `WorkerType` and `NumberOfWorkers`.<br>The value that can be allocated for `MaxCapacity` depends on whether you are running a Python shell job, an Apache Spark ETL job, or an Apache Spark streaming ETL job:<br>- When you specify a Python shell job (`JobCommand.Name`="pythonshell"), you can allocate either 0.0625 or 1 DPU. The default is 0.0625 DPU.<br>- When you specify an Apache Spark ETL job (`JobCommand.Name`="glueetl") or Apache Spark streaming ETL job (`JobCommand.Name`="gluestreaming"), you can allocate from 2 to 100 DPUs. The default is 10 DPUs. This job type cannot have a fractional DPU allocation. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this job run. |
| `NotificationProperty` | [NotificationProperty](shapes-4.md#notificationproperty) | no |  | Specifies configuration properties of a job run notification. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a job runs. Accepts a value of G.025X, G.1X, G.2X, G.4X, G.8X, G.12X, G.16X, R.1X, R.2X, R.4X, or R.8X for Spark jobs. Accepts the value Z.2X for Ray jobs.<br>- For the `G.025X` worker type, each worker maps to 0.25 DPU (2 vCPUs, 4 GB of memory) with 84GB disk, and provides 1 executor per worker. We recommend this worker type for low volume streaming jobs. This worker type is only available for Glue version 3.0 or later streaming jobs.<br>- For the `G.1X` worker type, each worker maps to 1 DPU (4 vCPUs, 16 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.2X` worker type, each worker maps to 2 DPU (8 vCPUs, 32 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.4X` worker type, each worker maps to 4 DPU (16 vCPUs, 64 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.8X` worker type, each worker maps to 8 DPU (32 vCPUs, 128 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.12X` worker type, each worker maps to 12 DPU (48 vCPUs, 192 GB of memory) with 768GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.16X` worker type, each worker maps to 16 DPU (64 vCPUs, 256 GB of memory) with 1024GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.1X` worker type, each worker maps to 1 M-DPU (4 vCPUs, 32 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.2X` worker type, each worker maps to 2 M-DPU (8 vCPUs, 64 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.4X` worker type, each worker maps to 4 M-DPU (16 vCPUs, 128 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.8X` worker type, each worker maps to 8 M-DPU (32 vCPUs, 256 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `Z.2X` worker type, each worker maps to 2 M-DPU (8vCPUs, 64 GB of memory) with 128 GB disk, and provides up to 8 Ray workers based on the autoscaler. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when a job runs. |
| `ExecutionClass` | [ExecutionClass](shapes-2.md#executionclass) | no | length 0..16 | Indicates whether the job is run with a standard or flexible execution class. The standard execution-class is ideal for time-sensitive workloads that require fast job startup and dedicated resources.<br>The flexible execution class is appropriate for time-insensitive jobs whose start and completion times may vary.<br>Only jobs with Glue version 3.0 and above and command type `glueetl` will be allowed to set `ExecutionClass` to `FLEX`. The flexible execution class is available for Spark jobs. |
| `ExecutionRoleSessionPolicy` | string | no | length 2..2048 | This inline session policy to the StartJobRun API allows you to dynamically restrict the permissions of the specified execution role for the scope of the job, without requiring the creation of additional IAM roles. |

Response (`StartJobRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID assigned to this job run. |

Errors: [`ConcurrentRunsExceededException`](shapes-1.md#concurrentrunsexceededexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StartJobUpgradeAnalysis`

- Resumes an analysis that is waiting for upgrade consent.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartJobUpgradeAnalysis`
- CLI: `aws glue start-job-upgrade-analysis`
- boto3: `start_job_upgrade_analysis` (client `glue`)
- IAM actions: `glue:StartJobUpgradeAnalysis`

Request (`StartJobUpgradeAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job associated with the analysis to resume. |
| `analysisId` | string | no | length 39..39; pattern `^ja-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the upgrade analysis. The analysis must be in `WAITING_FOR_CONSENT` status. |
| `upgradeConsent` | [UpgradeConsent](shapes-6.md#upgradeconsent) | no |  | The customer's decision on whether to proceed with the upgrade. |

Response (`StartJobUpgradeAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `analysisId` | string | length 39..39; pattern `^ja-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the upgrade analysis. |
| `jobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job associated with this analysis. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ValidationException`](shapes-6.md#validationexception)

### `StartMLEvaluationTaskRun`

- Starts a task to estimate the quality of the transform.<br>When you provide label sets as examples of truth, Glue machine learning uses some of those examples to learn from them. The rest of the labels are used as a test to estimate quality.<br>Returns a unique identifier for the run. You can call `GetMLTaskRun` to get more information about the stats of the `EvaluationTaskRun`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartMLEvaluationTaskRun`
- CLI: `aws glue start-ml-evaluation-task-run`
- boto3: `start_ml_evaluation_task_run` (client `glue`)
- IAM actions: `glue:StartMLEvaluationTaskRun`

Request (`StartMLEvaluationTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |

Response (`StartMLEvaluationTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier associated with this run. |

Errors: [`ConcurrentRunsExceededException`](shapes-1.md#concurrentrunsexceededexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`MLTransformNotReadyException`](shapes-3.md#mltransformnotreadyexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartMLLabelingSetGenerationTaskRun`

- Starts the active learning workflow for your machine learning transform to improve the transform's quality by generating label sets and adding labels.<br>When the `StartMLLabelingSetGenerationTaskRun` finishes, Glue will have generated a "labeling set" or a set of questions for humans to answer.<br>In the case of the `FindMatches` transform, these questions are of the form, “What is the correct way to group these rows together into groups composed entirely of matching records?”<br>After the labeling process is finished, you can upload your labels with a call to `StartImportLabelsTaskRun`. After `StartImportLabelsTaskRun` finishes, all future runs of the machine learning transform will use the new and improved labels and perform a higher-quality transformation.<br>Note: The role used to write the generated labeling set to the `OutputS3Path` is the role associated with the Machine Learning Transform, specified in the `CreateMLTransform` API.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartMLLabelingSetGenerationTaskRun`
- CLI: `aws glue start-ml-labeling-set-generation-task-run`
- boto3: `start_ml_labeling_set_generation_task_run` (client `glue`)
- IAM actions: `glue:StartMLLabelingSetGenerationTaskRun`

Request (`StartMLLabelingSetGenerationTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `OutputS3Path` | string | yes |  | The Amazon Simple Storage Service (Amazon S3) path where you generate the labeling set. |

Response (`StartMLLabelingSetGenerationTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier that is associated with this task run. |

Errors: [`ConcurrentRunsExceededException`](shapes-1.md#concurrentrunsexceededexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StartMaterializedViewRefreshTaskRun`

- Starts a materialized view refresh task run for a specified materialized view.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartMaterializedViewRefreshTaskRun`
- CLI: `aws glue start-materialized-view-refresh-task-run`
- boto3: `start_materialized_view_refresh_task_run` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartMaterializedViewRefreshTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table reside. If none is supplied, the account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the materialized view to run the refresh task for. |
| `FullRefresh` | boolean | no |  | Specifies whether this is a full refresh of the task run. |

Response (`StartMaterializedViewRefreshTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaterializedViewRefreshTaskRunId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier for the materialized view refresh task run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`MaterializedViewRefreshTaskRunningException`](shapes-3.md#materializedviewrefreshtaskrunningexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StartTrigger`

- Starts an existing trigger. See [Triggering Jobs](https://docs.aws.amazon.com/glue/latest/dg/trigger-job.html) for information about how different types of trigger are started.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartTrigger`
- CLI: `aws glue start-trigger`
- boto3: `start_trigger` (client `glue`)
- IAM actions: `glue:StartTrigger`

Request (`StartTriggerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger to start. |

Response (`StartTriggerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger that was started. |

Errors: [`ConcurrentRunsExceededException`](shapes-1.md#concurrentrunsexceededexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StartWorkflowRun`

- Starts a new run of the specified workflow.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StartWorkflowRun`
- CLI: `aws glue start-workflow-run`
- boto3: `start_workflow_run` (client `glue`)
- IAM actions: `glue:StartWorkflowRun`

Request (`StartWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow to start. |
| `RunProperties` | map<string, string> | no |  | The workflow run properties for the new workflow run.<br>Run properties may be logged. Do not pass plaintext secrets as properties. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to use them within the workflow run. |

Response (`StartWorkflowRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An Id for the new run. |

Errors: [`ConcurrentRunsExceededException`](shapes-1.md#concurrentrunsexceededexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `StopColumnStatisticsTaskRun`

- Stops a task run for the specified table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopColumnStatisticsTaskRun`
- CLI: `aws glue stop-column-statistics-task-run`
- boto3: `stop_column_statistics_task_run` (client `glue`)
- IAM actions: `glue:StopColumnStatisticsTaskRun`

Request (`StopColumnStatisticsTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`StopColumnStatisticsTaskRunResponse`):

(no members)

Errors: [`ColumnStatisticsTaskNotRunningException`](shapes-1.md#columnstatisticstasknotrunningexception), [`ColumnStatisticsTaskStoppingException`](shapes-1.md#columnstatisticstaskstoppingexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StopColumnStatisticsTaskRunSchedule`

- Stops a column statistics task run schedule.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopColumnStatisticsTaskRunSchedule`
- CLI: `aws glue stop-column-statistics-task-run-schedule`
- boto3: `stop_column_statistics_task_run_schedule` (client `glue`)
- IAM actions: `glue:StopColumnStatisticsTaskRunSchedule`

Request (`StopColumnStatisticsTaskRunScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to stop a column statistic task run schedule. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`StopColumnStatisticsTaskRunScheduleResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StopCrawler`

- If the specified crawler is running, stops the crawl.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopCrawler`
- CLI: `aws glue stop-crawler`
- boto3: `stop_crawler` (client `glue`)
- IAM actions: `glue:StopCrawler`

Request (`StopCrawlerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the crawler to stop. |

Response (`StopCrawlerResponse`):

(no members)

Errors: [`CrawlerNotRunningException`](shapes-1.md#crawlernotrunningexception), [`CrawlerStoppingException`](shapes-1.md#crawlerstoppingexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StopCrawlerSchedule`

- Sets the schedule state of the specified crawler to `NOT_SCHEDULED`, but does not stop the crawler if it is already running.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopCrawlerSchedule`
- CLI: `aws glue stop-crawler-schedule`
- boto3: `stop_crawler_schedule` (client `glue`)
- IAM actions: `glue:StopCrawlerSchedule`

Request (`StopCrawlerScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the crawler whose schedule state to set. |

Response (`StopCrawlerScheduleResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`SchedulerNotRunningException`](shapes-5.md#schedulernotrunningexception), [`SchedulerTransitioningException`](shapes-5.md#schedulertransitioningexception)

### `StopJobUpgradeAnalysis`

- Stops an in-progress upgrade analysis.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopJobUpgradeAnalysis`
- CLI: `aws glue stop-job-upgrade-analysis`
- boto3: `stop_job_upgrade_analysis` (client `glue`)
- IAM actions: `glue:StopJobUpgradeAnalysis`

Request (`StopJobUpgradeAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job associated with the analysis. |
| `analysisId` | string | yes | length 39..39; pattern `^ja-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the analysis to stop. |

Response (`StopJobUpgradeAnalysisResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `StopMaterializedViewRefreshTaskRun`

- Stops a materialized view refresh task run for a specified materialized view.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopMaterializedViewRefreshTaskRun`
- CLI: `aws glue stop-materialized-view-refresh-task-run`
- boto3: `stop_materialized_view_refresh_task_run` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StopMaterializedViewRefreshTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table reside. If none is supplied, the account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the materialized view. |

Response (`StopMaterializedViewRefreshTaskRunResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`MaterializedViewRefreshTaskNotRunningException`](shapes-3.md#materializedviewrefreshtasknotrunningexception), [`MaterializedViewRefreshTaskStoppingException`](shapes-3.md#materializedviewrefreshtaskstoppingexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StopSession`

- Stops the session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopSession`
- CLI: `aws glue stop-session`
- boto3: `stop_session` (client `glue`)
- IAM actions: `glue:StopSession`

Request (`StopSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the session to be stopped. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |

Response (`StopSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Returns the Id of the stopped session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `StartJobRun`: `AllocatedCapacity` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use MaxCapacity instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glue/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 39 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glue/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
