---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation/service/2023-07-26/bedrock-data-automation-2023-07-26.json
---

# Data Automation for Amazon Bedrock operations (bedrock-data-automation)

## Signature / Usage

Operations of `bedrock-data-automation` (sdkId `Bedrock Data Automation`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CopyBlueprintStage`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /blueprints/{blueprintArn}/copy-stage HTTP/1.1
```

## Options / Props

### `CopyBlueprintStage`

- Copies a Blueprint from one stage to another
- HTTP: `PUT /blueprints/{blueprintArn}/copy-stage` (success 200)
- CLI: `aws bedrock-data-automation copy-blueprint-stage`
- boto3: `copy_blueprint_stage` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CopyBlueprintStage`
- Idempotent

Request (`CopyBlueprintStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | Blueprint to be copied |
| `sourceStage` | [BlueprintStage](shapes-1.md#blueprintstage) | body | yes |  | Source stage to copy from |
| `targetStage` | [BlueprintStage](shapes-1.md#blueprintstage) | body | yes |  | Target stage to copy to |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | Client token for idempotency |

Response (`CopyBlueprintStageResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBlueprint`

- Creates an Amazon Bedrock Data Automation Blueprint
- HTTP: `PUT /blueprints/` (success 201)
- CLI: `aws bedrock-data-automation create-blueprint`
- boto3: `create_blueprint` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CreateBlueprint`, `bedrock:TagResource`
- Idempotent

Request (`CreateBlueprintRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `type` | [Type](shapes-1.md#type) | body | yes |  |  |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | body | no |  |  |
| `schema` | string | body | yes | length 1..100000; sensitive |  |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` |  |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  |  |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 |  |

Response (`CreateBlueprintResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `blueprint` | [Blueprint](shapes-1.md#blueprint) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBlueprintVersion`

- Creates a new version of an existing Amazon Bedrock Data Automation Blueprint
- HTTP: `POST /blueprints/{blueprintArn}/versions/` (success 201)
- CLI: `aws bedrock-data-automation create-blueprint-version`
- boto3: `create_blueprint_version` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CreateBlueprintVersion`
- Idempotent

Request (`CreateBlueprintVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | ARN generated at the server side when a Blueprint is created |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` |  |

Response (`CreateBlueprintVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `blueprint` | [Blueprint](shapes-1.md#blueprint) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDataAutomationLibrary`

- Creates an Amazon Bedrock Data Automation Library
- HTTP: `PUT /data-automation-libraries/` (success 201)
- CLI: `aws bedrock-data-automation create-data-automation-library`
- boto3: `create_data_automation_library` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CreateDataAutomationLibrary`, `bedrock:TagResource`
- Idempotent

Request (`CreateDataAutomationLibraryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `libraryDescription` | string | body | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ ``; sensitive |  |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` |  |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  |  |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 |  |

Response (`CreateDataAutomationLibraryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |
| `status` | [DataAutomationLibraryStatus](shapes-1.md#dataautomationlibrarystatus) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDataAutomationProject`

- Creates an Amazon Bedrock Data Automation Project
- HTTP: `PUT /data-automation-projects/` (success 201)
- CLI: `aws bedrock-data-automation create-data-automation-project`
- boto3: `create_data_automation_project` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CreateDataAutomationProject`, `bedrock:TagResource`
- Idempotent

Request (`CreateDataAutomationProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `projectDescription` | string | body | no | length 0..300; sensitive |  |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | body | no |  |  |
| `projectType` | [DataAutomationProjectType](shapes-1.md#dataautomationprojecttype) | body | no | model default `"ASYNC"` |  |
| `standardOutputConfiguration` | [StandardOutputConfiguration](shapes-1.md#standardoutputconfiguration) | body | yes |  |  |
| `customOutputConfiguration` | [CustomOutputConfiguration](shapes-1.md#customoutputconfiguration) | body | no |  |  |
| `overrideConfiguration` | [OverrideConfiguration](shapes-1.md#overrideconfiguration) | body | no |  |  |
| `dataAutomationLibraryConfiguration` | [DataAutomationLibraryConfiguration](shapes-1.md#dataautomationlibraryconfiguration) | body | no |  |  |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` |  |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  |  |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 |  |

Response (`CreateDataAutomationProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` |  |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | body |  |  |
| `status` | [DataAutomationProjectStatus](shapes-1.md#dataautomationprojectstatus) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteBlueprint`

- Deletes an existing Amazon Bedrock Data Automation Blueprint
- HTTP: `DELETE /blueprints/{blueprintArn}/` (success 200)
- CLI: `aws bedrock-data-automation delete-blueprint`
- boto3: `delete_blueprint` (client `bedrock-data-automation`)
- IAM actions: `bedrock:DeleteBlueprint`
- Idempotent

Request (`DeleteBlueprintRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | ARN generated at the server side when a Blueprint is created |
| `blueprintVersion` | string | query `blueprintVersion` | no | length 1..128; pattern `^[0-9]*$` | Optional field to delete a specific Blueprint version |

Response (`DeleteBlueprintResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDataAutomationLibrary`

- Deletes an existing Amazon Bedrock Data Automation Library
- HTTP: `DELETE /data-automation-libraries/{libraryArn}/` (success 200)
- CLI: `aws bedrock-data-automation delete-data-automation-library`
- boto3: `delete_data_automation_library` (client `bedrock-data-automation`)
- IAM actions: `bedrock:DeleteDataAutomationLibrary`
- Idempotent

Request (`DeleteDataAutomationLibraryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |

Response (`DeleteDataAutomationLibraryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |
| `status` | [DataAutomationLibraryStatus](shapes-1.md#dataautomationlibrarystatus) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDataAutomationProject`

- Deletes an existing Amazon Bedrock Data Automation Project
- HTTP: `DELETE /data-automation-projects/{projectArn}/` (success 200)
- CLI: `aws bedrock-data-automation delete-data-automation-project`
- boto3: `delete_data_automation_project` (client `bedrock-data-automation`)
- IAM actions: `bedrock:DeleteDataAutomationProject`
- Idempotent

Request (`DeleteDataAutomationProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationProject is created |

Response (`DeleteDataAutomationProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` |  |
| `status` | [DataAutomationProjectStatus](shapes-1.md#dataautomationprojectstatus) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBlueprint`

- Gets an existing Amazon Bedrock Data Automation Blueprint
- HTTP: `POST /blueprints/{blueprintArn}/` (success 200)
- CLI: `aws bedrock-data-automation get-blueprint`
- boto3: `get_blueprint` (client `bedrock-data-automation`)
- IAM actions: `bedrock:GetBlueprint`
- Read-only

Request (`GetBlueprintRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | ARN generated at the server side when a Blueprint is created |
| `blueprintVersion` | string | body | no | length 1..128; pattern `^[0-9]*$` | Optional field to get a specific Blueprint version |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | body | no |  | Optional field to get a specific Blueprint stage |

Response (`GetBlueprintResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `blueprint` | [Blueprint](shapes-1.md#blueprint) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBlueprintOptimizationStatus`

- API used to get blueprint optimization status.
- HTTP: `POST /getBlueprintOptimizationStatus/{invocationArn}` (success 200)
- CLI: `aws bedrock-data-automation get-blueprint-optimization-status`
- boto3: `get_blueprint_optimization_status` (client `bedrock-data-automation`)
- IAM actions: `bedrock:GetBlueprintOptimizationStatus`
- Read-only

Request (`GetBlueprintOptimizationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `invocationArn` | string | uri | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:blueprint-optimization-invocation/[a-zA-Z0-9-_]+$` | Invocation arn. |

Response (`GetBlueprintOptimizationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [BlueprintOptimizationJobStatus](shapes-1.md#blueprintoptimizationjobstatus) | body |  | Job Status. |
| `errorType` | string | body |  | Error Type. |
| `errorMessage` | string | body |  | Error Message. |
| `outputConfiguration` | [BlueprintOptimizationOutputConfiguration](shapes-1.md#blueprintoptimizationoutputconfiguration) | body |  | Output configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDataAutomationLibrary`

- Gets an existing Amazon Bedrock Data Automation Library
- HTTP: `POST /data-automation-libraries/{libraryArn}/` (success 200)
- CLI: `aws bedrock-data-automation get-data-automation-library`
- boto3: `get_data_automation_library` (client `bedrock-data-automation`)
- IAM actions: `bedrock:GetDataAutomationLibrary`
- Read-only

Request (`GetDataAutomationLibraryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |

Response (`GetDataAutomationLibraryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `library` | [DataAutomationLibrary](shapes-1.md#dataautomationlibrary) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDataAutomationLibraryEntity`

- Gets an existing entity based on entity type from the library
- HTTP: `POST /data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/{entityId}` (success 200)
- CLI: `aws bedrock-data-automation get-data-automation-library-entity`
- boto3: `get_data_automation_library_entity` (client `bedrock-data-automation`)
- IAM actions: `bedrock:GetDataAutomationLibraryEntity`
- Read-only

Request (`GetDataAutomationLibraryEntityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |
| `entityType` | [EntityType](shapes-1.md#entitytype) | uri | yes |  | The entity type for which the entity is requested |
| `entityId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | Unique identifier for the entity |

Response (`GetDataAutomationLibraryEntityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [EntityDetails](shapes-1.md#entitydetails) | body |  | Detailed information about the entity |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDataAutomationLibraryIngestionJob`

- API used to get status of data automation library ingestion job
- HTTP: `POST /data-automation-libraries/{libraryArn}/library-ingestion-jobs/{jobArn}` (success 200)
- CLI: `aws bedrock-data-automation get-data-automation-library-ingestion-job`
- boto3: `get_data_automation_library_ingestion_job` (client `bedrock-data-automation`)
- IAM actions: `bedrock:GetDataAutomationLibraryIngestionJob`
- Read-only

Request (`GetDataAutomationLibraryIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |
| `jobArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library-ingestion-job/[a-zA-Z0-9-]{12,36}$` | ARN of the DataAutomationLibraryIngestionJob |

Response (`GetDataAutomationLibraryIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [DataAutomationLibraryIngestionJob](shapes-1.md#dataautomationlibraryingestionjob) | body |  | Contains the information of a library ingestion job |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDataAutomationProject`

- Gets an existing Amazon Bedrock Data Automation Project
- HTTP: `POST /data-automation-projects/{projectArn}/` (success 200)
- CLI: `aws bedrock-data-automation get-data-automation-project`
- boto3: `get_data_automation_project` (client `bedrock-data-automation`)
- IAM actions: `bedrock:GetDataAutomationProject`
- Read-only

Request (`GetDataAutomationProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationProject is created |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | body | no |  | Optional field to delete a specific DataAutomationProject stage |

Response (`GetDataAutomationProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `project` | [DataAutomationProject](shapes-1.md#dataautomationproject) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `InvokeBlueprintOptimizationAsync`

- Invoke an async job to perform Blueprint Optimization
- HTTP: `POST /invokeBlueprintOptimizationAsync` (success 200)
- CLI: `aws bedrock-data-automation invoke-blueprint-optimization-async`
- boto3: `invoke_blueprint_optimization_async` (client `bedrock-data-automation`)
- IAM actions: `bedrock:InvokeBlueprintOptimizationAsync`, `bedrock:TagResource`
- Idempotent

Request (`InvokeBlueprintOptimizationAsyncRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprint` | [BlueprintOptimizationObject](shapes-1.md#blueprintoptimizationobject) | body | yes |  | Blueprint to be optimized |
| `samples` | list<[BlueprintOptimizationSample](shapes-1.md#blueprintoptimizationsample)> | body | yes |  | List of Blueprint Optimization Samples |
| `outputConfiguration` | [BlueprintOptimizationOutputConfiguration](shapes-1.md#blueprintoptimizationoutputconfiguration) | body | yes |  | Output configuration where the results should be placed |
| `dataAutomationProfileArn` | string | body | yes | length 1..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-profile/[a-zA-Z0-9-_.]+$` | Data automation profile ARN |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | Encryption configuration. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | List of tags. |

Response (`InvokeBlueprintOptimizationAsyncResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationArn` | string | body | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:blueprint-optimization-invocation/[a-zA-Z0-9-_]+$` | ARN of the blueprint optimization job |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `InvokeDataAutomationLibraryIngestionJob`

- Async API: Invoke data automation library ingestion job
- HTTP: `PUT /data-automation-libraries/{libraryArn}/library-ingestion-jobs/` (success 201)
- CLI: `aws bedrock-data-automation invoke-data-automation-library-ingestion-job`
- boto3: `invoke_data_automation_library_ingestion_job` (client `bedrock-data-automation`)
- IAM actions: `bedrock:InvokeDataAutomationLibraryIngestionJob`, `bedrock:TagResource`
- Idempotent

Request (`InvokeDataAutomationLibraryIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | Idempotency token |
| `inputConfiguration` | [InputConfiguration](shapes-1.md#inputconfiguration) | body | yes |  | Input configuration of DataAutomationLibraryIngestionJob request |
| `entityType` | [EntityType](shapes-1.md#entitytype) | body | yes |  | The entity type for which DataAutomationLibraryIngestionJob is being run |
| `operationType` | [LibraryIngestionJobOperationType](shapes-1.md#libraryingestionjoboperationtype) | body | yes |  | The operation to be performed by DataAutomationLibraryIngestionJob |
| `outputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) | body | yes |  | Output configuration of DataAutomationLibraryIngestionJob |
| `notificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | body | no |  | Notification configuration. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | List of tags |

Response (`InvokeDataAutomationLibraryIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library-ingestion-job/[a-zA-Z0-9-]{12,36}$` | ARN of the DataAutomationLibraryIngestionJob |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBlueprints`

- Lists all existing Amazon Bedrock Data Automation Blueprints
- HTTP: `POST /blueprints/` (success 200)
- CLI: `aws bedrock-data-automation list-blueprints`
- boto3: `list_blueprints` (client `bedrock-data-automation`)
- IAM actions: `bedrock:ListBlueprints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `blueprints`
- Read-only

Request (`ListBlueprintsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintArn` | string | body | no | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` |  |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | no |  |  |
| `blueprintStageFilter` | [BlueprintStageFilter](shapes-1.md#blueprintstagefilter) | body | no |  |  |
| `maxResults` | integer | body | no | range 1..1000 |  |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` |  |
| `projectFilter` | [DataAutomationProjectFilter](shapes-1.md#dataautomationprojectfilter) | body | no |  |  |

Response (`ListBlueprintsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `blueprints` | list<[BlueprintSummary](shapes-1.md#blueprintsummary)> | body |  |  |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataAutomationLibraries`

- Lists all existing Amazon Bedrock Data Automation Libraries
- HTTP: `POST /data-automation-libraries/` (success 200)
- CLI: `aws bedrock-data-automation list-data-automation-libraries`
- boto3: `list_data_automation_libraries` (client `bedrock-data-automation`)
- IAM actions: `bedrock:ListDataAutomationLibraries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `libraries`
- Read-only

Request (`ListDataAutomationLibrariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 |  |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` |  |
| `projectFilter` | [DataAutomationProjectFilter](shapes-1.md#dataautomationprojectfilter) | body | no |  |  |

Response (`ListDataAutomationLibrariesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraries` | list<[DataAutomationLibrarySummary](shapes-1.md#dataautomationlibrarysummary)> | body |  |  |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataAutomationLibraryEntities`

- Lists all stored entities in the library
- HTTP: `POST /data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/` (success 200)
- CLI: `aws bedrock-data-automation list-data-automation-library-entities`
- boto3: `list_data_automation_library_entities` (client `bedrock-data-automation`)
- IAM actions: `bedrock:ListDataAutomationLibraryEntities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `entities`
- Read-only

Request (`ListDataAutomationLibraryEntitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |
| `entityType` | [EntityType](shapes-1.md#entitytype) | uri | yes |  | The entity type for which the entity list is requested |
| `maxResults` | integer | body | no | range 1..1000 |  |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Pagination token for retrieving the next set of results |

Response (`ListDataAutomationLibraryEntitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[DataAutomationLibraryEntitySummary](shapes-1.md#dataautomationlibraryentitysummary)> | body |  | List of entities |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Pagination token for retrieving the next set of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataAutomationLibraryIngestionJobs`

- Lists all data automation library ingestion jobs
- HTTP: `POST /data-automation-libraries/{libraryArn}/library-ingestion-jobs/` (success 200)
- CLI: `aws bedrock-data-automation list-data-automation-library-ingestion-jobs`
- boto3: `list_data_automation_library_ingestion_jobs` (client `bedrock-data-automation`)
- IAM actions: `bedrock:ListDataAutomationLibraryIngestionJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobs`
- Read-only

Request (`ListDataAutomationLibraryIngestionJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |
| `maxResults` | integer | body | no | range 1..1000 |  |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Pagination token for retrieving the next set of results |

Response (`ListDataAutomationLibraryIngestionJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[DataAutomationLibraryIngestionJobSummary](shapes-1.md#dataautomationlibraryingestionjobsummary)> | body |  | List of data automation library ingestion jobs |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Pagination token for retrieving the next set of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataAutomationProjects`

- Lists all existing Amazon Bedrock Data Automation Projects
- HTTP: `POST /data-automation-projects/` (success 200)
- CLI: `aws bedrock-data-automation list-data-automation-projects`
- boto3: `list_data_automation_projects` (client `bedrock-data-automation`)
- IAM actions: `bedrock:ListDataAutomationProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `projects`
- Read-only

Request (`ListDataAutomationProjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 |  |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` |  |
| `projectStageFilter` | [DataAutomationProjectStageFilter](shapes-1.md#dataautomationprojectstagefilter) | body | no |  |  |
| `blueprintFilter` | [BlueprintFilter](shapes-1.md#blueprintfilter) | body | no |  |  |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | no |  |  |
| `libraryFilter` | [DataAutomationLibraryFilter](shapes-1.md#dataautomationlibraryfilter) | body | no |  |  |

Response (`ListDataAutomationProjectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projects` | list<[DataAutomationProjectSummary](shapes-1.md#dataautomationprojectsummary)> | body |  |  |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List tags for an Amazon Bedrock Data Automation resource
- HTTP: `POST /listTagsForResource` (success 200)
- CLI: `aws bedrock-data-automation list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | body | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-z0-9-]*:[0-9]{12}:(blueprint\|data-automation-project\|blueprint-optimization-invocation\|data-automation-library\|data-automation-library-ingestion-job)/[a-zA-Z0-9-]{12,36}$` |  |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tag an Amazon Bedrock Data Automation resource
- HTTP: `POST /tagResource` (success 200)
- CLI: `aws bedrock-data-automation tag-resource`
- boto3: `tag_resource` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | body | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-z0-9-]*:[0-9]{12}:(blueprint\|data-automation-project\|blueprint-optimization-invocation\|data-automation-library\|data-automation-library-ingestion-job)/[a-zA-Z0-9-]{12,36}$` |  |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Untag an Amazon Bedrock Data Automation resource
- HTTP: `POST /untagResource` (success 200)
- CLI: `aws bedrock-data-automation untag-resource`
- boto3: `untag_resource` (client `bedrock-data-automation`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | body | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-z0-9-]*:[0-9]{12}:(blueprint\|data-automation-project\|blueprint-optimization-invocation\|data-automation-library\|data-automation-library-ingestion-job)/[a-zA-Z0-9-]{12,36}$` |  |
| `tagKeys` | list<string> | body | yes | length 0..200 |  |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateBlueprint`

- Updates an existing Amazon Bedrock Data Automation Blueprint
- HTTP: `PUT /blueprints/{blueprintArn}/` (success 200)
- CLI: `aws bedrock-data-automation update-blueprint`
- boto3: `update_blueprint` (client `bedrock-data-automation`)
- IAM actions: `bedrock:UpdateBlueprint`
- Idempotent

Request (`UpdateBlueprintRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `blueprintArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | ARN generated at the server side when a Blueprint is created |
| `schema` | string | body | yes | length 1..100000; sensitive |  |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | body | no |  |  |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  |  |

Response (`UpdateBlueprintResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `blueprint` | [Blueprint](shapes-1.md#blueprint) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDataAutomationLibrary`

- Updates an existing Amazon Bedrock Data Automation Library
- HTTP: `PUT /data-automation-libraries/{libraryArn}/` (success 200)
- CLI: `aws bedrock-data-automation update-data-automation-library`
- boto3: `update_data_automation_library` (client `bedrock-data-automation`)
- IAM actions: `bedrock:UpdateDataAutomationLibrary`
- Idempotent

Request (`UpdateDataAutomationLibraryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `libraryArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationLibrary is created |
| `libraryDescription` | string | body | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ ``; sensitive |  |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` |  |

Response (`UpdateDataAutomationLibraryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |
| `status` | [DataAutomationLibraryStatus](shapes-1.md#dataautomationlibrarystatus) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDataAutomationProject`

- Updates an existing Amazon Bedrock Data Automation Project
- HTTP: `PUT /data-automation-projects/{projectArn}/` (success 200)
- CLI: `aws bedrock-data-automation update-data-automation-project`
- boto3: `update_data_automation_project` (client `bedrock-data-automation`)
- IAM actions: `bedrock:UpdateDataAutomationProject`
- Idempotent

Request (`UpdateDataAutomationProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectArn` | string | uri | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` | ARN generated at the server side when a DataAutomationProject is created |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | body | no |  |  |
| `projectDescription` | string | body | no | length 0..300; sensitive |  |
| `standardOutputConfiguration` | [StandardOutputConfiguration](shapes-1.md#standardoutputconfiguration) | body | yes |  |  |
| `customOutputConfiguration` | [CustomOutputConfiguration](shapes-1.md#customoutputconfiguration) | body | no |  |  |
| `overrideConfiguration` | [OverrideConfiguration](shapes-1.md#overrideconfiguration) | body | no |  |  |
| `dataAutomationLibraryConfiguration` | [DataAutomationLibraryConfiguration](shapes-1.md#dataautomationlibraryconfiguration) | body | no |  |  |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  |  |

Response (`UpdateDataAutomationProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | body | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` |  |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | body |  |  |
| `status` | [DataAutomationProjectStatus](shapes-1.md#dataautomationprojectstatus) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation/service/2023-07-26/bedrock-data-automation-2023-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bedrock-data-automation/2023-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-data-automation/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
