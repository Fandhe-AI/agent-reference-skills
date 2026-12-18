---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/entityresolution/service/2018-05-10/entityresolution-2018-05-10.json
---

# AWS EntityResolution operations (entityresolution)

## Signature / Usage

Operations of `entityresolution` (sdkId `EntityResolution`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddPolicyStatement`, built from the `smithy.api#http` trait; no values or body.

```http
POST /policies/{arn}/{statementId} HTTP/1.1
```

## Options / Props

### `AddPolicyStatement`

- Adds a policy statement object. To retrieve a list of existing policy statements, use the `GetPolicy` API.
- HTTP: `POST /policies/{arn}/{statementId}` (success 200)
- CLI: `aws entityresolution add-policy-statement`
- boto3: `add_policy_statement` (client `entityresolution`)
- IAM actions: `entityresolution:AddPolicyStatement`
- Idempotent

Request (`AddPolicyStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the resource that will be accessed by the principal. |
| `statementId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z]+$` | A statement identifier that differentiates the statement from others in the same policy. |
| `effect` | [StatementEffect](shapes-1.md#statementeffect) | body | yes |  | Determines whether the permissions specified in the policy are to be allowed (`Allow`) or denied (`Deny`).<br>Important:<br>If you set the value of the `effect` parameter to `Deny` for the `AddPolicyStatement` operation, you must also set the value of the `effect` parameter in the `policy` to `Deny` for the `PutPolicy` operation. |
| `action` | list<string> | body | yes | length 1.. | The action that the principal can use on the resource.<br>For example, `entityresolution:GetIdMappingJob`, `entityresolution:GetMatchingJob`. |
| `principal` | list<string> | body | yes | length 1.. | The Amazon Web Services service or Amazon Web Services account that can access the resource defined as ARN. |
| `condition` | string | body | no | length 1..40960 | A set of condition keys that you can use in key policies. |

Response (`AddPolicyStatementOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the resource that will be accessed by the principal. |
| `token` | string | body | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique identifier for the current revision of the policy. |
| `policy` | string | body | length 1..40960 | The resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDeleteUniqueId`

- Deletes multiple unique IDs in a matching workflow.
- HTTP: `DELETE /matchingworkflows/{workflowName}/uniqueids` (success 200)
- CLI: `aws entityresolution batch-delete-unique-id`
- boto3: `batch_delete_unique_id` (client `entityresolution`)
- IAM actions: `entityresolution:BatchDeleteUniqueId`

Request (`BatchDeleteUniqueIdInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `inputSource` | string | header `inputSource` | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | The input source for the batch delete unique ID operation. |
| `uniqueIds` | list<string> | header `uniqueIds` | yes |  | The unique IDs to delete. |

Response (`BatchDeleteUniqueIdOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [DeleteUniqueIdStatus](shapes-1.md#deleteuniqueidstatus) | body |  | The status of the batch delete unique ID operation. |
| `errors` | list<[DeleteUniqueIdError](shapes-1.md#deleteuniqueiderror)> | body |  | The errors from deleting multiple unique IDs. |
| `deleted` | list<[DeletedUniqueId](shapes-1.md#deleteduniqueid)> | body |  | The unique IDs that were deleted. |
| `disconnectedUniqueIds` | list<string> | body |  | The unique IDs that were disconnected. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIdMappingWorkflow`

- Creates an `IdMappingWorkflow` object which stores the configuration of the data processing job to be run. Each `IdMappingWorkflow` must have a unique workflow name. To modify an existing workflow, use the UpdateIdMappingWorkflow API.<br>Important:<br>Incremental processing is not supported for ID mapping workflows.
- HTTP: `POST /idmappingworkflows` (success 200)
- CLI: `aws entityresolution create-id-mapping-workflow`
- boto3: `create_id_mapping_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:CreateIdMappingWorkflow`, `entityresolution:TagResource`, `iam:PassRole`

Request (`CreateIdMappingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | body | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. There can't be multiple `IdMappingWorkflows` with the same name. |
| `description` | string | body | no | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[IdMappingWorkflowInputSource](shapes-1.md#idmappingworkflowinputsource)> | body | yes | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[IdMappingWorkflowOutputSource](shapes-1.md#idmappingworkflowoutputsource)> | body | no | length 1..1 | A list of `IdMappingWorkflowOutputSource` objects, each of which contains fields `outputS3Path` and `KMSArn`. |
| `idMappingTechniques` | [IdMappingTechniques](shapes-1.md#idmappingtechniques) | body | yes |  | An object which defines the ID mapping technique and any additional configurations. |
| `incrementalRunConfig` | [IdMappingIncrementalRunConfig](shapes-1.md#idmappingincrementalrunconfig) | body | no |  | The incremental run configuration for the ID mapping workflow. |
| `roleArn` | string | body | no | length 0..512; pattern `^$\|^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`; model default `""` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your behalf as part of workflow execution. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags used to organize, track, or control access for this resource. |

Response (`CreateIdMappingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `IDMappingWorkflow`. |
| `description` | string | body | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[IdMappingWorkflowInputSource](shapes-1.md#idmappingworkflowinputsource)> | body | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[IdMappingWorkflowOutputSource](shapes-1.md#idmappingworkflowoutputsource)> | body | length 1..1 | A list of `IdMappingWorkflowOutputSource` objects, each of which contains fields `outputS3Path` and `KMSArn`. |
| `idMappingTechniques` | [IdMappingTechniques](shapes-1.md#idmappingtechniques) | body |  | An object which defines the ID mapping technique and any additional configurations. |
| `incrementalRunConfig` | [IdMappingIncrementalRunConfig](shapes-1.md#idmappingincrementalrunconfig) | body |  | The incremental run configuration for the ID mapping workflow. |
| `roleArn` | string | body | length 0..512; pattern `^$\|^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`; model default `""` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your behalf as part of workflow execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExceedsLimitException`](shapes-1.md#exceedslimitexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIdNamespace`

- Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to use it. Each ID namespace must have a unique name. To modify an existing ID namespace, use the UpdateIdNamespace API.
- HTTP: `POST /idnamespaces` (success 200)
- CLI: `aws entityresolution create-id-namespace`
- boto3: `create_id_namespace` (client `entityresolution`)
- IAM actions: `entityresolution:CreateIdNamespace`, `entityresolution:TagResource`, `iam:PassRole`

Request (`CreateIdNamespaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceName` | string | body | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |
| `description` | string | body | no | length ..255 | The description of the ID namespace. |
| `inputSourceConfig` | list<[IdNamespaceInputSource](shapes-1.md#idnamespaceinputsource)> | body | no | length 0..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `idMappingWorkflowProperties` | list<[IdNamespaceIdMappingWorkflowProperties](shapes-1.md#idnamespaceidmappingworkflowproperties)> | body | no | length 1..1 | Determines the properties of `IdMappingWorflow` where this `IdNamespace` can be used as a `Source` or a `Target`. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | body | yes |  | The type of ID namespace. There are two types: `SOURCE` and `TARGET`.<br>The `SOURCE` contains configurations for `sourceId` data that will be processed in an ID mapping workflow.<br>The `TARGET` contains a configuration of `targetId` to which all `sourceIds` will resolve to. |
| `roleArn` | string | body | no | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources defined in this `IdNamespace` on your behalf as part of the workflow run. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags used to organize, track, or control access for this resource. |

Response (`CreateIdNamespaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |
| `idNamespaceArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the ID namespace. |
| `description` | string | body | length ..255 | The description of the ID namespace. |
| `inputSourceConfig` | list<[IdNamespaceInputSource](shapes-1.md#idnamespaceinputsource)> | body | length 0..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `idMappingWorkflowProperties` | list<[IdNamespaceIdMappingWorkflowProperties](shapes-1.md#idnamespaceidmappingworkflowproperties)> | body | length 1..1 | Determines the properties of `IdMappingWorkflow` where this `IdNamespace` can be used as a `Source` or a `Target`. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | body |  | The type of ID namespace. There are two types: `SOURCE` and `TARGET`.<br>The `SOURCE` contains configurations for `sourceId` data that will be processed in an ID mapping workflow.<br>The `TARGET` contains a configuration of `targetId` to which all `sourceIds` will resolve to. |
| `roleArn` | string | body | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources defined in `inputSourceConfig` on your behalf as part of the workflow run. |
| `createdAt` | timestamp | body |  | The timestamp of when the ID namespace was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the ID namespace was last updated. |
| `tags` | map<string, string> | body | length 0..200 | The tags used to organize, track, or control access for this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExceedsLimitException`](shapes-1.md#exceedslimitexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMatchingWorkflow`

- Creates a matching workflow that defines the configuration for a data processing job. The workflow name must be unique. To modify an existing workflow, use `UpdateMatchingWorkflow`.<br>Important:<br>For workflows where `resolutionType` is `PROVIDER`, incremental processing is not supported.
- HTTP: `POST /matchingworkflows` (success 200)
- CLI: `aws entityresolution create-matching-workflow`
- boto3: `create_matching_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:CreateMatchingWorkflow`, `entityresolution:TagResource`, `iam:PassRole`

Request (`CreateMatchingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | body | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. There can't be multiple `MatchingWorkflows` with the same name. |
| `description` | string | body | no | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[InputSource](shapes-1.md#inputsource)> | body | yes | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[OutputSource](shapes-1.md#outputsource)> | body | yes | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path`, `applyNormalization`, `KMSArn`, and `output`. |
| `resolutionTechniques` | [ResolutionTechniques](shapes-1.md#resolutiontechniques) | body | yes |  | An object which defines the `resolutionType` and the `ruleBasedProperties`. |
| `incrementalRunConfig` | [IncrementalRunConfig](shapes-1.md#incrementalrunconfig) | body | no |  | Optional. An object that defines the incremental run type. This object contains only the `incrementalRunType` field, which appears as "Automatic" in the console.<br>Important:<br>For workflows where `resolutionType` is `PROVIDER`, incremental processing is not supported. |
| `roleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your behalf as part of workflow execution. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags used to organize, track, or control access for this resource. |

Response (`CreateMatchingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `MatchingWorkflow`. |
| `description` | string | body | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[InputSource](shapes-1.md#inputsource)> | body | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[OutputSource](shapes-1.md#outputsource)> | body | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path`, `applyNormalization`, `KMSArn`, and `output`. |
| `resolutionTechniques` | [ResolutionTechniques](shapes-1.md#resolutiontechniques) | body |  | An object which defines the `resolutionType` and the `ruleBasedProperties`. |
| `incrementalRunConfig` | [IncrementalRunConfig](shapes-1.md#incrementalrunconfig) | body |  | An object which defines an incremental run type and has only `incrementalRunType` as a field. |
| `roleArn` | string | body |  | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your behalf as part of workflow execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExceedsLimitException`](shapes-1.md#exceedslimitexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSchemaMapping`

- Creates a schema mapping, which defines the schema of the input customer records table. The `SchemaMapping` also provides Entity Resolution with some metadata about the table, such as the attribute types of the columns and which columns to match on.
- HTTP: `POST /schemas` (success 200)
- CLI: `aws entityresolution create-schema-mapping`
- boto3: `create_schema_mapping` (client `entityresolution`)
- IAM actions: `entityresolution:CreateSchemaMapping`, `entityresolution:TagResource`

Request (`CreateSchemaMappingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `schemaName` | string | body | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. There can't be multiple `SchemaMappings` with the same name. |
| `description` | string | body | no | length ..255 | A description of the schema. |
| `mappedInputFields` | list<[SchemaInputAttribute](shapes-1.md#schemainputattribute)> | body | yes | length 2..60 | A list of `MappedInputFields`. Each `MappedInputField` corresponds to a column the source data table, and contains column name plus additional information that Entity Resolution uses for matching. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags used to organize, track, or control access for this resource. |

Response (`CreateSchemaMappingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schemaName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. |
| `schemaArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(schemamapping/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `SchemaMapping`. |
| `description` | string | body | length ..255 | A description of the schema. |
| `mappedInputFields` | list<[SchemaInputAttribute](shapes-1.md#schemainputattribute)> | body | length 2..60 | A list of `MappedInputFields`. Each `MappedInputField` corresponds to a column the source data table, and contains column name plus additional information that Entity Resolution uses for matching. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExceedsLimitException`](shapes-1.md#exceedslimitexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIdMappingWorkflow`

- Deletes the `IdMappingWorkflow` with a given name. This operation returns a `ResourceNotFoundException` if a workflow with the given name does not exist.
- HTTP: `DELETE /idmappingworkflows/{workflowName}` (success 200)
- CLI: `aws entityresolution delete-id-mapping-workflow`
- boto3: `delete_id_mapping_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:DeleteIdMappingWorkflow`
- Idempotent

Request (`DeleteIdMappingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow to be deleted. |

Response (`DeleteIdMappingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `message` | string | body |  | A successful operation message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIdNamespace`

- Deletes the `IdNamespace` with a given name. This operation returns a `ResourceNotFoundException` if an ID namespace with the given name does not exist.
- HTTP: `DELETE /idnamespaces/{idNamespaceName}` (success 200)
- CLI: `aws entityresolution delete-id-namespace`
- boto3: `delete_id_namespace` (client `entityresolution`)
- IAM actions: `entityresolution:DeleteIdNamespace`
- Idempotent

Request (`DeleteIdNamespaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |

Response (`DeleteIdNamespaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `message` | string | body |  | A successful operation message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMatchingWorkflow`

- Deletes the `MatchingWorkflow` with a given name. This operation returns a `ResourceNotFoundException` if a workflow with the given name does not exist.
- HTTP: `DELETE /matchingworkflows/{workflowName}` (success 200)
- CLI: `aws entityresolution delete-matching-workflow`
- boto3: `delete_matching_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:DeleteMatchingWorkflow`
- Idempotent

Request (`DeleteMatchingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow to be retrieved. |

Response (`DeleteMatchingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `message` | string | body |  | A successful operation message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePolicyStatement`

- Deletes the policy statement.
- HTTP: `DELETE /policies/{arn}/{statementId}` (success 200)
- CLI: `aws entityresolution delete-policy-statement`
- boto3: `delete_policy_statement` (client `entityresolution`)
- IAM actions: `entityresolution:DeletePolicyStatement`
- Idempotent

Request (`DeletePolicyStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The ARN of the resource for which the policy need to be deleted. |
| `statementId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z]+$` | A statement identifier that differentiates the statement from others in the same policy. |

Response (`DeletePolicyStatementOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The ARN of the resource for which the policy need to be deleted. |
| `token` | string | body | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique identifier for the deleted policy. |
| `policy` | string | body | length 1..40960 | The resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSchemaMapping`

- Deletes the `SchemaMapping` with a given name. This operation returns a `ResourceNotFoundException` if a schema with the given name does not exist. This operation will fail if there is a `MatchingWorkflow` object that references the `SchemaMapping` in the workflow's `InputSourceConfig`.
- HTTP: `DELETE /schemas/{schemaName}` (success 200)
- CLI: `aws entityresolution delete-schema-mapping`
- boto3: `delete_schema_mapping` (client `entityresolution`)
- IAM actions: `entityresolution:DeleteSchemaMapping`
- Idempotent

Request (`DeleteSchemaMappingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `schemaName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema to delete. |

Response (`DeleteSchemaMappingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `message` | string | body |  | A successful operation message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateMatchId`

- Generates or retrieves Match IDs for records using a rule-based matching workflow. When you call this operation, it processes your records against the workflow's matching rules to identify potential matches. For existing records, it retrieves their Match IDs and associated rules. For records without matches, it generates new Match IDs. The operation saves results to Amazon S3.<br>The processing type (`processingType`) you choose affects both the accuracy and response time of the operation. Additional charges apply for each API call, whether made through the Entity Resolution console or directly via the API. The rule-based matching workflow must exist and be active before calling this operation.
- HTTP: `POST /matchingworkflows/{workflowName}/generateMatches` (success 200)
- CLI: `aws entityresolution generate-match-id`
- boto3: `generate_match_id` (client `entityresolution`)
- IAM actions: `entityresolution:GenerateMatchId`

Request (`GenerateMatchIdInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the rule-based matching workflow. |
| `records` | list<[Record](shapes-1.md#record)> | body | yes | length 1..1 | The records to match. |
| `processingType` | [ProcessingType](shapes-1.md#processingtype) | body | no |  | The processing mode that determines how Match IDs are generated and results are saved. Each mode provides different levels of accuracy, response time, and completeness of results.<br>If not specified, defaults to `CONSISTENT`.<br>`CONSISTENT`: Performs immediate lookup and matching against all existing records, with results saved synchronously. Provides highest accuracy but slower response time.<br>`EVENTUAL` (shown as Background in the console): Performs initial match ID lookup or generation immediately, with record updates processed asynchronously in the background. Offers faster initial response time, with complete matching results available later in S3.<br>`EVENTUAL_NO_LOOKUP` (shown as Quick ID generation in the console): Generates new match IDs without checking existing matches, with updates processed asynchronously. Provides fastest response time but should only be used for records known to be unique.<br>Note:<br>Advanced matching workflows don't support the `processingType` field. |

Response (`GenerateMatchIdOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `matchGroups` | list<[MatchGroup](shapes-1.md#matchgroup)> | body |  | The match groups from the generated match ID. |
| `failedRecords` | list<[FailedRecord](shapes-1.md#failedrecord)> | body |  | The records that didn't receive a generated Match ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIdMappingJob`

- Returns the status, metrics, and errors (if there are any) that are associated with a job.
- HTTP: `GET /idmappingworkflows/{workflowName}/jobs/{jobId}` (success 200)
- CLI: `aws entityresolution get-id-mapping-job`
- boto3: `get_id_mapping_job` (client `entityresolution`)
- IAM actions: `entityresolution:GetIdMappingJob`
- Read-only

Request (`GetIdMappingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | pattern `^[a-zA-Z_0-9-=+/]*$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The name of the workflow. |
| `jobId` | string | uri | yes | pattern `^[a-f0-9]{32}$` | The ID of the job. |

Response (`GetIdMappingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body | pattern `^[a-f0-9]{32}$` | The ID of the job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the job. |
| `startTime` | timestamp | body |  | The time at which the job was started. |
| `endTime` | timestamp | body |  | The time at which the job has finished. |
| `metrics` | [IdMappingJobMetrics](shapes-1.md#idmappingjobmetrics) | body |  | Metrics associated with the execution, specifically total records processed, unique IDs generated, and records the execution skipped. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | body |  |  |
| `outputSourceConfig` | list<[IdMappingJobOutputSource](shapes-1.md#idmappingjoboutputsource)> | body | length 1..1 | A list of `OutputSource` objects. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body |  | The job type of the ID mapping job.<br>A value of `INCREMENTAL` indicates that only new or changed data was processed since the last job run. This is the default job type if the workflow was created with an `incrementalRunConfig`.<br>A value of `BATCH` indicates that all data was processed from the input source, regardless of previous job runs. This is the default job type if the workflow wasn't created with an `incrementalRunConfig`.<br>A value of `DELETE_ONLY` indicates that only deletion requests from `BatchDeleteUniqueIds` were processed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIdMappingWorkflow`

- Returns the `IdMappingWorkflow` with a given name, if it exists.
- HTTP: `GET /idmappingworkflows/{workflowName}` (success 200)
- CLI: `aws entityresolution get-id-mapping-workflow`
- boto3: `get_id_mapping_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:GetIdMappingWorkflow`
- Read-only

Request (`GetIdMappingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |

Response (`GetIdMappingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `IdMappingWorkflow` . |
| `description` | string | body | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[IdMappingWorkflowInputSource](shapes-1.md#idmappingworkflowinputsource)> | body | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[IdMappingWorkflowOutputSource](shapes-1.md#idmappingworkflowoutputsource)> | body | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path` and `KMSArn`. |
| `idMappingTechniques` | [IdMappingTechniques](shapes-1.md#idmappingtechniques) | body |  | An object which defines the ID mapping technique and any additional configurations. |
| `createdAt` | timestamp | body |  | The timestamp of when the workflow was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the workflow was last updated. |
| `incrementalRunConfig` | [IdMappingIncrementalRunConfig](shapes-1.md#idmappingincrementalrunconfig) | body |  | The incremental run configuration for the ID mapping workflow. |
| `roleArn` | string | body | length 0..512; pattern `^$\|^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`; model default `""` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf. |
| `tags` | map<string, string> | body | length 0..200 | The tags used to organize, track, or control access for this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIdNamespace`

- Returns the `IdNamespace` with a given name, if it exists.
- HTTP: `GET /idnamespaces/{idNamespaceName}` (success 200)
- CLI: `aws entityresolution get-id-namespace`
- boto3: `get_id_namespace` (client `entityresolution`)
- IAM actions: `entityresolution:GetIdNamespace`
- Read-only

Request (`GetIdNamespaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceName` | string | uri | yes | pattern `^[a-zA-Z_0-9-=+/]*$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$` | The name of the ID namespace. |

Response (`GetIdNamespaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |
| `idNamespaceArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the ID namespace. |
| `description` | string | body | length ..255 | The description of the ID namespace. |
| `inputSourceConfig` | list<[IdNamespaceInputSource](shapes-1.md#idnamespaceinputsource)> | body | length 0..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `idMappingWorkflowProperties` | list<[IdNamespaceIdMappingWorkflowProperties](shapes-1.md#idnamespaceidmappingworkflowproperties)> | body | length 1..1 | Determines the properties of `IdMappingWorkflow` where this `IdNamespace` can be used as a `Source` or a `Target`. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | body |  | The type of ID namespace. There are two types: `SOURCE` and `TARGET`.<br>The `SOURCE` contains configurations for `sourceId` data that will be processed in an ID mapping workflow.<br>The `TARGET` contains a configuration of `targetId` to which all `sourceIds` will resolve to. |
| `roleArn` | string | body | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources defined in this `IdNamespace` on your behalf as part of a workflow run. |
| `createdAt` | timestamp | body |  | The timestamp of when the ID namespace was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the ID namespace was last updated. |
| `tags` | map<string, string> | body | length 0..200 | The tags used to organize, track, or control access for this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMatchId`

- Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based matching workflow.<br>You can call this API as a dry run of an incremental load on the rule-based matching workflow.
- HTTP: `POST /matchingworkflows/{workflowName}/matches` (success 200)
- CLI: `aws entityresolution get-match-id`
- boto3: `get_match_id` (client `entityresolution`)
- IAM actions: `entityresolution:GetMatchId`
- Read-only

Request (`GetMatchIdInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `record` | map<string, string> | body | yes | sensitive | The record to fetch the Match ID for. |
| `applyNormalization` | boolean | body | no | model default `true` | Normalizes the attributes defined in the schema in the input data. For example, if an attribute has an `AttributeType` of `PHONE_NUMBER`, and the data in the input table is in a format of 1234567890, Entity Resolution will normalize this field in the output to (123)-456-7890. |

Response (`GetMatchIdOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `matchId` | string | body |  | The unique identifiers for this group of match records. |
| `matchRule` | string | body |  | The rule the record matched on. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMatchingJob`

- Returns the status, metrics, and errors (if there are any) that are associated with a job.
- HTTP: `GET /matchingworkflows/{workflowName}/jobs/{jobId}` (success 200)
- CLI: `aws entityresolution get-matching-job`
- boto3: `get_matching_job` (client `entityresolution`)
- IAM actions: `entityresolution:GetMatchingJob`
- Read-only

Request (`GetMatchingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `jobId` | string | uri | yes | pattern `^[a-f0-9]{32}$` | The ID of the job. |

Response (`GetMatchingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body | pattern `^[a-f0-9]{32}$` | The unique identifier of the matching job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status of the job. |
| `startTime` | timestamp | body |  | The time at which the job was started. |
| `endTime` | timestamp | body |  | The time at which the job has finished. |
| `metrics` | [JobMetrics](shapes-1.md#jobmetrics) | body |  | Metrics associated with the execution, specifically total records processed, unique IDs generated, and records the execution skipped. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | body |  | An object containing an error message, if there was an error. |
| `outputSourceConfig` | list<[JobOutputSource](shapes-1.md#joboutputsource)> | body | length 1..1 | A list of `OutputSource` objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMatchingWorkflow`

- Returns the `MatchingWorkflow` with a given name, if it exists.
- HTTP: `GET /matchingworkflows/{workflowName}` (success 200)
- CLI: `aws entityresolution get-matching-workflow`
- boto3: `get_matching_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:GetMatchingWorkflow`
- Read-only

Request (`GetMatchingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |

Response (`GetMatchingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `MatchingWorkflow`. |
| `description` | string | body | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[InputSource](shapes-1.md#inputsource)> | body | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[OutputSource](shapes-1.md#outputsource)> | body | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path`, `applyNormalization`, `KMSArn`, and `output`. |
| `resolutionTechniques` | [ResolutionTechniques](shapes-1.md#resolutiontechniques) | body |  | An object which defines the `resolutionType` and the `ruleBasedProperties`. |
| `createdAt` | timestamp | body |  | The timestamp of when the workflow was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the workflow was last updated. |
| `incrementalRunConfig` | [IncrementalRunConfig](shapes-1.md#incrementalrunconfig) | body |  | An object which defines an incremental run type and has only `incrementalRunType` as a field. |
| `roleArn` | string | body |  | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf. |
| `tags` | map<string, string> | body | length 0..200 | The tags used to organize, track, or control access for this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPolicy`

- Returns the resource-based policy.
- HTTP: `GET /policies/{arn}` (success 200)
- CLI: `aws entityresolution get-policy`
- boto3: `get_policy` (client `entityresolution`)
- IAM actions: `entityresolution:GetPolicy`
- Read-only

Request (`GetPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the resource for which the policy need to be returned. |

Response (`GetPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The Entity Resolution resource ARN. |
| `token` | string | body | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique identifier for the current revision of the policy. |
| `policy` | string | body | length 1..40960 | The resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetProviderService`

- Returns the `ProviderService` of a given name.
- HTTP: `GET /providerservices/{providerName}/{providerServiceName}` (success 200)
- CLI: `aws entityresolution get-provider-service`
- boto3: `get_provider_service` (client `entityresolution`)
- IAM actions: `entityresolution:GetProviderService`
- Read-only

Request (`GetProviderServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `providerName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the provider. This name is typically the company name. |
| `providerServiceName` | string | uri | yes | length 20..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn):(entityresolution):([a-z]{2}-[a-z]{1,10}-[0-9])::providerservice/([a-zA-Z0-9_-]{1,255})/([a-zA-Z0-9_-]{1,255})$` | The ARN (Amazon Resource Name) of the product that the provider service provides. |

Response (`GetProviderServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `providerName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the provider. This name is typically the company name. |
| `providerServiceName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the product that the provider service provides. |
| `providerServiceDisplayName` | string | body | length ..255 | The display name of the provider service. |
| `providerServiceType` | [ServiceType](shapes-1.md#servicetype) | body |  | The type of provider service. |
| `providerServiceArn` | string | body | length 20..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn):(entityresolution):([a-z]{2}-[a-z]{1,10}-[0-9])::providerservice/([a-zA-Z0-9_-]{1,255})/([a-zA-Z0-9_-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the provider service. |
| `providerConfigurationDefinition` | document | body |  | The definition of the provider configuration. |
| `providerIdNameSpaceConfiguration` | [ProviderIdNameSpaceConfiguration](shapes-1.md#provideridnamespaceconfiguration) | body |  | The provider configuration required for different ID namespace types. |
| `providerJobConfiguration` | document | body |  | Provider service job configurations. |
| `providerEndpointConfiguration` | [ProviderEndpointConfiguration](shapes-1.md#providerendpointconfiguration) | body |  | The required configuration fields to use with the provider service. |
| `anonymizedOutput` | boolean | body |  | Specifies whether output data from the provider is anonymized. A value of `TRUE` means the output will be anonymized and you can't relate the data that comes back from the provider to the identifying input. A value of `FALSE` means the output won't be anonymized and you can relate the data that comes back from the provider to your source data. |
| `providerEntityOutputDefinition` | document | body |  | The definition of the provider entity output. |
| `providerIntermediateDataAccessConfiguration` | [ProviderIntermediateDataAccessConfiguration](shapes-1.md#providerintermediatedataaccessconfiguration) | body |  | The Amazon Web Services accounts and the S3 permissions that are required by some providers to create an S3 bucket for intermediate data storage. |
| `providerComponentSchema` | [ProviderComponentSchema](shapes-1.md#providercomponentschema) | body |  | Input schema for the provider service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSchemaMapping`

- Returns the SchemaMapping of a given name.
- HTTP: `GET /schemas/{schemaName}` (success 200)
- CLI: `aws entityresolution get-schema-mapping`
- boto3: `get_schema_mapping` (client `entityresolution`)
- IAM actions: `entityresolution:GetSchemaMapping`
- Read-only

Request (`GetSchemaMappingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `schemaName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema to be retrieved. |

Response (`GetSchemaMappingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schemaName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. |
| `schemaArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(schemamapping/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the SchemaMapping. |
| `description` | string | body | length ..255 | A description of the schema. |
| `mappedInputFields` | list<[SchemaInputAttribute](shapes-1.md#schemainputattribute)> | body | length 2..60 | A list of `MappedInputFields`. Each `MappedInputField` corresponds to a column the source data table, and contains column name plus additional information Entity Resolution uses for matching. |
| `createdAt` | timestamp | body |  | The timestamp of when the `SchemaMapping` was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the `SchemaMapping` was last updated. |
| `tags` | map<string, string> | body | length 0..200 | The tags used to organize, track, or control access for this resource. |
| `hasWorkflows` | boolean | body |  | Specifies whether the schema mapping has been applied to a workflow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIdMappingJobs`

- Lists all ID mapping jobs for a given workflow.
- HTTP: `GET /idmappingworkflows/{workflowName}/jobs` (success 200)
- CLI: `aws entityresolution list-id-mapping-jobs`
- boto3: `list_id_mapping_jobs` (client `entityresolution`)
- IAM actions: `entityresolution:ListIdMappingJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobs`
- Read-only

Request (`ListIdMappingJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | pattern `^[a-zA-Z_0-9-=+/]*$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The name of the workflow to be retrieved. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of objects returned per page. |

Response (`ListIdMappingJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[JobSummary](shapes-1.md#jobsummary)> | body |  | A list of `JobSummary` objects. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIdMappingWorkflows`

- Returns a list of all the `IdMappingWorkflows` that have been created for an Amazon Web Services account.
- HTTP: `GET /idmappingworkflows` (success 200)
- CLI: `aws entityresolution list-id-mapping-workflows`
- boto3: `list_id_mapping_workflows` (client `entityresolution`)
- IAM actions: `entityresolution:ListIdMappingWorkflows`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workflowSummaries`
- Read-only

Request (`ListIdMappingWorkflowsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range ..25 | The maximum number of objects returned per page. |

Response (`ListIdMappingWorkflowsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowSummaries` | list<[IdMappingWorkflowSummary](shapes-1.md#idmappingworkflowsummary)> | body |  | A list of `IdMappingWorkflowSummary` objects. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIdNamespaces`

- Returns a list of all ID namespaces.
- HTTP: `GET /idnamespaces` (success 200)
- CLI: `aws entityresolution list-id-namespaces`
- boto3: `list_id_namespaces` (client `entityresolution`)
- IAM actions: `entityresolution:ListIdNamespaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `idNamespaceSummaries`
- Read-only

Request (`ListIdNamespacesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range ..25 | The maximum number of `IdNamespace` objects returned per page. |

Response (`ListIdNamespacesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceSummaries` | list<[IdNamespaceSummary](shapes-1.md#idnamespacesummary)> | body |  | A list of `IdNamespaceSummaries` objects. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMatchingJobs`

- Lists all jobs for a given workflow.
- HTTP: `GET /matchingworkflows/{workflowName}/jobs` (success 200)
- CLI: `aws entityresolution list-matching-jobs`
- boto3: `list_matching_jobs` (client `entityresolution`)
- IAM actions: `entityresolution:ListMatchingJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobs`
- Read-only

Request (`ListMatchingJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow to be retrieved. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of objects returned per page. |

Response (`ListMatchingJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[JobSummary](shapes-1.md#jobsummary)> | body |  | A list of `JobSummary` objects, each of which contain the ID, status, start time, and end time of a job. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMatchingWorkflows`

- Returns a list of all the `MatchingWorkflows` that have been created for an Amazon Web Services account.
- HTTP: `GET /matchingworkflows` (success 200)
- CLI: `aws entityresolution list-matching-workflows`
- boto3: `list_matching_workflows` (client `entityresolution`)
- IAM actions: `entityresolution:ListMatchingWorkflows`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workflowSummaries`
- Read-only

Request (`ListMatchingWorkflowsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range ..25 | The maximum number of objects returned per page. |

Response (`ListMatchingWorkflowsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowSummaries` | list<[MatchingWorkflowSummary](shapes-1.md#matchingworkflowsummary)> | body |  | A list of `MatchingWorkflowSummary` objects, each of which contain the fields `workflowName`, `workflowArn`, `resolutionType`, `createdAt`, and `updatedAt`. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProviderServices`

- Returns a list of all the `ProviderServices` that are available in this Amazon Web Services Region.
- HTTP: `GET /providerservices` (success 200)
- CLI: `aws entityresolution list-provider-services`
- boto3: `list_provider_services` (client `entityresolution`)
- IAM actions: `entityresolution:ListProviderServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `providerServiceSummaries`
- Read-only

Request (`ListProviderServicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 15..25 | The maximum number of objects returned per page. |
| `providerName` | string | query `providerName` | no | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the provider. This name is typically the company name. |

Response (`ListProviderServicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `providerServiceSummaries` | list<[ProviderServiceSummary](shapes-1.md#providerservicesummary)> | body |  | A list of `ProviderServices` objects. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSchemaMappings`

- Returns a list of all the `SchemaMappings` that have been created for an Amazon Web Services account.
- HTTP: `GET /schemas` (success 200)
- CLI: `aws entityresolution list-schema-mappings`
- boto3: `list_schema_mappings` (client `entityresolution`)
- IAM actions: `entityresolution:ListSchemaMappings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `schemaList`
- Read-only

Request (`ListSchemaMappingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |
| `maxResults` | integer | query `maxResults` | no | range ..25 | The maximum number of objects returned per page. |

Response (`ListSchemaMappingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schemaList` | list<[SchemaMappingSummary](shapes-1.md#schemamappingsummary)> | body |  | A list of `SchemaMappingSummary` objects, each of which contain the fields `SchemaName`, `SchemaArn`, `CreatedAt`, `UpdatedAt`. |
| `nextToken` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9-=+/]*$` | The pagination token from the previous API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Displays the tags associated with an Entity Resolution resource. In Entity Resolution, `SchemaMapping`, and `MatchingWorkflow` can be tagged.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws entityresolution list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `entityresolution`)
- IAM actions: `entityresolution:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The ARN of the resource for which you want to view tags. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | The tags used to organize, track, or control access for this resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutPolicy`

- Updates the resource-based policy.
- HTTP: `PUT /policies/{arn}` (success 200)
- CLI: `aws entityresolution put-policy`
- boto3: `put_policy` (client `entityresolution`)
- IAM actions: `entityresolution:PutPolicy`
- Idempotent

Request (`PutPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the resource for which the policy needs to be updated. |
| `token` | string | body | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique identifier for the current revision of the policy. |
| `policy` | string | body | yes | length 1..40960 | The resource-based policy.<br>Important:<br>If you set the value of the `effect` parameter in the `policy` to `Deny` for the `PutPolicy` operation, you must also set the value of the `effect` parameter to `Deny` for the `AddPolicyStatement` operation. |

Response (`PutPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The Entity Resolution resource ARN. |
| `token` | string | body | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique identifier for the current revision of the policy. |
| `policy` | string | body | length 1..40960 | The resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartIdMappingJob`

- Starts the `IdMappingJob` of a workflow. The workflow must have previously been created using the `CreateIdMappingWorkflow` endpoint.
- HTTP: `POST /idmappingworkflows/{workflowName}/jobs` (success 200)
- CLI: `aws entityresolution start-id-mapping-job`
- boto3: `start_id_mapping_job` (client `entityresolution`)
- IAM actions: `entityresolution:StartIdMappingJob`, `entityresolution:UseIdNamespace`, `iam:PassRole`

Request (`StartIdMappingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | pattern `^[a-zA-Z_0-9-=+/]*$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The name of the ID mapping job to be retrieved. |
| `outputSourceConfig` | list<[IdMappingJobOutputSource](shapes-1.md#idmappingjoboutputsource)> | body | no | length 1..1 | A list of `OutputSource` objects. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body | no |  | The job type for the ID mapping job.<br>If the `jobType` value is set to `INCREMENTAL`, only new or changed data is processed since the last job run. This is the default value if the `CreateIdMappingWorkflow` API is configured with an `incrementalRunConfig`.<br>If the `jobType` value is set to `BATCH`, all data is processed from the input source, regardless of previous job runs. This is the default value if the `CreateIdMappingWorkflow` API isn't configured with an `incrementalRunConfig`.<br>If the `jobType` value is set to `DELETE_ONLY`, only deletion requests from `BatchDeleteUniqueIds` are processed. |

Response (`StartIdMappingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body | pattern `^[a-f0-9]{32}$` | The ID of the job. |
| `outputSourceConfig` | list<[IdMappingJobOutputSource](shapes-1.md#idmappingjoboutputsource)> | body | length 1..1 | A list of `OutputSource` objects. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body |  | The job type for the started ID mapping job.<br>A value of `INCREMENTAL` indicates that only new or changed data was processed since the last job run. This is the default job type if the workflow was created with an `incrementalRunConfig`.<br>A value of `BATCH` indicates that all data was processed from the input source, regardless of previous job runs. This is the default job type if the workflow wasn't created with an `incrementalRunConfig`.<br>A value of `DELETE_ONLY` indicates that only deletion requests from `BatchDeleteUniqueIds` were processed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExceedsLimitException`](shapes-1.md#exceedslimitexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartMatchingJob`

- Starts the `MatchingJob` of a workflow. The workflow must have previously been created using the `CreateMatchingWorkflow` endpoint.
- HTTP: `POST /matchingworkflows/{workflowName}/jobs` (success 200)
- CLI: `aws entityresolution start-matching-job`
- boto3: `start_matching_job` (client `entityresolution`)
- IAM actions: `entityresolution:StartMatchingJob`

Request (`StartMatchingJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the matching job to be retrieved. |

Response (`StartMatchingJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body | pattern `^[a-f0-9]{32}$` | The ID of the job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExceedsLimitException`](shapes-1.md#exceedslimitexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. In Entity Resolution, `SchemaMapping` and `MatchingWorkflow` can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the `TagResource` action with a resource that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws entityresolution tag-resource`
- boto3: `tag_resource` (client `entityresolution`)
- IAM actions: `entityresolution:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The ARN of the resource for which you want to view tags. |
| `tags` | map<string, string> | body | yes | length 0..200 | The tags used to organize, track, or control access for this resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified Entity Resolution resource. In Entity Resolution, `SchemaMapping`, and `MatchingWorkflow` can be tagged.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws entityresolution untag-resource`
- boto3: `untag_resource` (client `entityresolution`)
- IAM actions: `entityresolution:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:((schemamapping\|matchingworkflow\|idmappingworkflow\|idnamespace)/[a-zA-Z_0-9-]{1,255})$` | The ARN of the resource for which you want to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The list of tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateIdMappingWorkflow`

- Updates an existing `IdMappingWorkflow`. This method is identical to CreateIdMappingWorkflow, except it uses an HTTP `PUT` request instead of a `POST` request, and the `IdMappingWorkflow` must already exist for the method to succeed.<br>Important:<br>Incremental processing is not supported for ID mapping workflows.
- HTTP: `PUT /idmappingworkflows/{workflowName}` (success 200)
- CLI: `aws entityresolution update-id-mapping-workflow`
- boto3: `update_id_mapping_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:UpdateIdMappingWorkflow`, `iam:PassRole`
- Idempotent

Request (`UpdateIdMappingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `description` | string | body | no | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[IdMappingWorkflowInputSource](shapes-1.md#idmappingworkflowinputsource)> | body | yes | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[IdMappingWorkflowOutputSource](shapes-1.md#idmappingworkflowoutputsource)> | body | no | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path` and `KMSArn`. |
| `idMappingTechniques` | [IdMappingTechniques](shapes-1.md#idmappingtechniques) | body | yes |  | An object which defines the ID mapping technique and any additional configurations. |
| `incrementalRunConfig` | [IdMappingIncrementalRunConfig](shapes-1.md#idmappingincrementalrunconfig) | body | no |  | The incremental run configuration for the update ID mapping workflow. |
| `roleArn` | string | body | no | length 0..512; pattern `^$\|^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`; model default `""` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf. |

Response (`UpdateIdMappingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the workflow role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf. |
| `description` | string | body | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[IdMappingWorkflowInputSource](shapes-1.md#idmappingworkflowinputsource)> | body | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[IdMappingWorkflowOutputSource](shapes-1.md#idmappingworkflowoutputsource)> | body | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path` and `KMSArn`. |
| `idMappingTechniques` | [IdMappingTechniques](shapes-1.md#idmappingtechniques) | body |  | An object which defines the ID mapping technique and any additional configurations. |
| `incrementalRunConfig` | [IdMappingIncrementalRunConfig](shapes-1.md#idmappingincrementalrunconfig) | body |  | The incremental run configuration for the update ID mapping workflow output. |
| `roleArn` | string | body | length 0..512; pattern `^$\|^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`; model default `""` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateIdNamespace`

- Updates an existing ID namespace.
- HTTP: `PUT /idnamespaces/{idNamespaceName}` (success 200)
- CLI: `aws entityresolution update-id-namespace`
- boto3: `update_id_namespace` (client `entityresolution`)
- IAM actions: `entityresolution:UpdateIdNamespace`, `iam:PassRole`
- Idempotent

Request (`UpdateIdNamespaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |
| `description` | string | body | no | length ..255 | The description of the ID namespace. |
| `inputSourceConfig` | list<[IdNamespaceInputSource](shapes-1.md#idnamespaceinputsource)> | body | no | length 0..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `idMappingWorkflowProperties` | list<[IdNamespaceIdMappingWorkflowProperties](shapes-1.md#idnamespaceidmappingworkflowproperties)> | body | no | length 1..1 | Determines the properties of `IdMappingWorkflow` where this `IdNamespace` can be used as a `Source` or a `Target`. |
| `roleArn` | string | body | no | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources defined in this `IdNamespace` on your behalf as part of a workflow run. |

Response (`UpdateIdNamespaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |
| `idNamespaceArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the ID namespace. |
| `description` | string | body | length ..255 | The description of the ID namespace. |
| `inputSourceConfig` | list<[IdNamespaceInputSource](shapes-1.md#idnamespaceinputsource)> | body | length 0..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `idMappingWorkflowProperties` | list<[IdNamespaceIdMappingWorkflowProperties](shapes-1.md#idnamespaceidmappingworkflowproperties)> | body | length 1..1 | Determines the properties of `IdMappingWorkflow` where this `IdNamespace` can be used as a `Source` or a `Target`. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | body |  | The type of ID namespace. There are two types: `SOURCE` and `TARGET`.<br>The `SOURCE` contains configurations for `sourceId` data that will be processed in an ID mapping workflow.<br>The `TARGET` contains a configuration of `targetId` to which all `sourceIds` will resolve to. |
| `roleArn` | string | body | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources defined in this `IdNamespace` on your behalf as part of a workflow run. |
| `createdAt` | timestamp | body |  | The timestamp of when the ID namespace was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the ID namespace was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateMatchingWorkflow`

- Updates an existing matching workflow. The workflow must already exist for this operation to succeed.<br>Important:<br>For workflows where `resolutionType` is `PROVIDER`, incremental processing is not supported.
- HTTP: `PUT /matchingworkflows/{workflowName}` (success 200)
- CLI: `aws entityresolution update-matching-workflow`
- boto3: `update_matching_workflow` (client `entityresolution`)
- IAM actions: `entityresolution:UpdateMatchingWorkflow`, `iam:PassRole`
- Idempotent

Request (`UpdateMatchingWorkflowInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow to be retrieved. |
| `description` | string | body | no | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[InputSource](shapes-1.md#inputsource)> | body | yes | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[OutputSource](shapes-1.md#outputsource)> | body | yes | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path`, `applyNormalization`, `KMSArn`, and `output`. |
| `resolutionTechniques` | [ResolutionTechniques](shapes-1.md#resolutiontechniques) | body | yes |  | An object which defines the `resolutionType` and the `ruleBasedProperties`. |
| `incrementalRunConfig` | [IncrementalRunConfig](shapes-1.md#incrementalrunconfig) | body | no |  | Optional. An object that defines the incremental run type. This object contains only the `incrementalRunType` field, which appears as "Automatic" in the console.<br>Important:<br>For workflows where `resolutionType` is `PROVIDER`, incremental processing is not supported. |
| `roleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your behalf as part of workflow execution. |

Response (`UpdateMatchingWorkflowOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `description` | string | body | length ..255 | A description of the workflow. |
| `inputSourceConfig` | list<[InputSource](shapes-1.md#inputsource)> | body | length 1..20 | A list of `InputSource` objects, which have the fields `InputSourceARN` and `SchemaName`. |
| `outputSourceConfig` | list<[OutputSource](shapes-1.md#outputsource)> | body | length 1..1 | A list of `OutputSource` objects, each of which contains fields `outputS3Path`, `applyNormalization`, `KMSArn`, and `output`. |
| `resolutionTechniques` | [ResolutionTechniques](shapes-1.md#resolutiontechniques) | body |  | An object which defines the `resolutionType` and the `ruleBasedProperties`. |
| `incrementalRunConfig` | [IncrementalRunConfig](shapes-1.md#incrementalrunconfig) | body |  | An object which defines an incremental run type and has only `incrementalRunType` as a field. |
| `roleArn` | string | body |  | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your behalf as part of workflow execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSchemaMapping`

- Updates a schema mapping.<br>Note:<br>A schema is immutable if it is being used by a workflow. Therefore, you can't update a schema mapping if it's associated with a workflow.
- HTTP: `PUT /schemas/{schemaName}` (success 200)
- CLI: `aws entityresolution update-schema-mapping`
- boto3: `update_schema_mapping` (client `entityresolution`)
- IAM actions: `entityresolution:UpdateSchemaMapping`
- Idempotent

Request (`UpdateSchemaMappingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `schemaName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. There can't be multiple `SchemaMappings` with the same name. |
| `description` | string | body | no | length ..255 | A description of the schema. |
| `mappedInputFields` | list<[SchemaInputAttribute](shapes-1.md#schemainputattribute)> | body | yes | length 2..60 | A list of `MappedInputFields`. Each `MappedInputField` corresponds to a column the source data table, and contains column name plus additional information that Entity Resolution uses for matching. |

Response (`UpdateSchemaMappingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schemaName` | string | body | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. |
| `schemaArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(schemamapping/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `SchemaMapping`. |
| `description` | string | body | length ..255 | A description of the schema. |
| `mappedInputFields` | list<[SchemaInputAttribute](shapes-1.md#schemainputattribute)> | body | length 2..60 | A list of `MappedInputFields`. Each `MappedInputField` corresponds to a column the source data table, and contains column name plus additional information that Entity Resolution uses for matching. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/entityresolution/service/2018-05-10/entityresolution-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_entityresolution.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/entityresolution/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/entityresolution/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
