---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/databrew/service/2017-07-25/databrew-2017-07-25.json
---

# AWS Glue DataBrew operations (databrew)

## Signature / Usage

Operations of `databrew` (sdkId `DataBrew`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchDeleteRecipeVersion`, built from the `smithy.api#http` trait; no values or body.

```http
POST /recipes/{Name}/batchDeleteRecipeVersion HTTP/1.1
```

## Options / Props

### `BatchDeleteRecipeVersion`

- Deletes one or more versions of a recipe at a time.<br>The entire request will be rejected if:<br>- The recipe does not exist.<br>- There is an invalid version identifier in the list of versions.<br>- The version list is empty.<br>- The version list size exceeds 50.<br>- The version list contains duplicate entries.<br>The request will complete successfully, but with partial failures, if:<br>- A version does not exist.<br>- A version is being used by a job.<br>- You specify `LATEST_WORKING`, but it's being used by a project.<br>- The version fails to be deleted.<br>The `LATEST_WORKING` version will only be deleted if the recipe has no other versions. If you try to delete `LATEST_WORKING` while other versions exist (or if they can't be deleted), then `LATEST_WORKING` will be listed as partial failure in the response.
- HTTP: `POST /recipes/{Name}/batchDeleteRecipeVersion` (success 200)
- CLI: `aws databrew batch-delete-recipe-version`
- boto3: `batch_delete_recipe_version` (client `databrew`)
- IAM actions: `databrew:BatchDeleteRecipeVersion`

Request (`BatchDeleteRecipeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the recipe whose versions are to be deleted. |
| `RecipeVersions` | list<string> | body | yes | length 1..50 | An array of version identifiers, for the recipe versions to be deleted. You can specify numeric versions (`X.Y`) or `LATEST_WORKING`. `LATEST_PUBLISHED` is not supported. |

Response (`BatchDeleteRecipeVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the recipe that was modified. |
| `Errors` | list<[RecipeVersionErrorDetail](shapes-1.md#recipeversionerrordetail)> | body |  | Errors, if any, that occurred while attempting to delete the recipe versions. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDataset`

- Creates a new DataBrew dataset.
- HTTP: `POST /datasets` (success 200)
- CLI: `aws databrew create-dataset`
- boto3: `create_dataset` (client `databrew`)
- IAM actions: `databrew:CreateDataset`, `databrew:TagResource`

Request (`CreateDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255 | The name of the dataset to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |
| `Format` | [InputFormat](shapes-1.md#inputformat) | body | no |  | The file format of a dataset that is created from an Amazon S3 file or folder. |
| `FormatOptions` | [FormatOptions](shapes-1.md#formatoptions) | body | no |  |  |
| `Input` | [Input](shapes-1.md#input) | body | yes |  |  |
| `PathOptions` | [PathOptions](shapes-1.md#pathoptions) | body | no |  | A set of options that defines how DataBrew interprets an Amazon S3 path of the dataset. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to this dataset. |

Response (`CreateDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the dataset that you created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProfileJob`

- Creates a new job to analyze a dataset and create its data profile.
- HTTP: `POST /profileJobs` (success 200)
- CLI: `aws databrew create-profile-job`
- boto3: `create_profile_job` (client `databrew`)
- IAM actions: `databrew:CreateProfileJob`, `databrew:TagResource`, `iam:PassRole`

Request (`CreateProfileJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DatasetName` | string | body | yes | length 1..255 | The name of the dataset that this job is to act upon. |
| `EncryptionKeyArn` | string | body | no | length 20..2048 | The Amazon Resource Name (ARN) of an encryption key that is used to protect the job. |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | body | no |  | The encryption mode for the job, which can be one of the following:<br>- `SSE-KMS` - `SSE-KMS` - Server-side encryption with KMS-managed keys.<br>- `SSE-S3` - Server-side encryption with keys managed by Amazon S3. |
| `Name` | string | body | yes | length 1..240 | The name of the job to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | body | no |  | Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log stream for each job run. |
| `MaxCapacity` | integer | body | no | model default `0` | The maximum number of nodes that DataBrew can use when the job processes data. |
| `MaxRetries` | integer | body | no | range 0..; model default `0` | The maximum number of times to retry the job after a job run fails. |
| `OutputLocation` | [S3Location](shapes-1.md#s3location) | body | yes |  |  |
| `Configuration` | [ProfileConfiguration](shapes-1.md#profileconfiguration) | body | no |  | Configuration for profile jobs. Used to select columns, do evaluations, and override default parameters of evaluations. When configuration is null, the profile job will run with default settings. |
| `ValidationConfigurations` | list<[ValidationConfiguration](shapes-1.md#validationconfiguration)> | body | no | length 1.. | List of validation configurations that are applied to the profile job. |
| `RoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to this job. |
| `Timeout` | integer | body | no | range 0..; model default `0` | The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of `TIMEOUT`. |
| `JobSample` | [JobSample](shapes-1.md#jobsample) | body | no |  | Sample configuration for profile jobs only. Determines the number of rows on which the profile job will be executed. If a JobSample value is not provided, the default value will be used. The default value is CUSTOM_ROWS for the mode parameter and 20000 for the size parameter. |

Response (`CreateProfileJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..240 | The name of the job that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProject`

- Creates a new DataBrew project.
- HTTP: `POST /projects` (success 200)
- CLI: `aws databrew create-project`
- boto3: `create_project` (client `databrew`)
- IAM actions: `databrew:CreateProject`, `databrew:TagResource`, `iam:PassRole`

Request (`CreateProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DatasetName` | string | body | yes | length 1..255 | The name of an existing dataset to associate this project with. |
| `Name` | string | body | yes | length 1..255 | A unique name for the new project. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |
| `RecipeName` | string | body | yes | length 1..255 | The name of an existing recipe to associate with the project. |
| `Sample` | [Sample](shapes-1.md#sample) | body | no |  |  |
| `RoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed for this request. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to this project. |

Response (`CreateProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the project that you created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRecipe`

- Creates a new DataBrew recipe.
- HTTP: `POST /recipes` (success 200)
- CLI: `aws databrew create-recipe`
- boto3: `create_recipe` (client `databrew`)
- IAM actions: `databrew:CreateRecipe`, `databrew:TagResource`

Request (`CreateRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | A description for the recipe. |
| `Name` | string | body | yes | length 1..255 | A unique name for the recipe. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |
| `Steps` | list<[RecipeStep](shapes-1.md#recipestep)> | body | yes |  | An array containing the steps to be performed by the recipe. Each recipe step consists of one recipe action and (optionally) an array of condition expressions. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to this recipe. |

Response (`CreateRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the recipe that you created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRecipeJob`

- Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe
- HTTP: `POST /recipeJobs` (success 200)
- CLI: `aws databrew create-recipe-job`
- boto3: `create_recipe_job` (client `databrew`)
- IAM actions: `databrew:CreateRecipeJob`, `databrew:TagResource`, `iam:PassRole`

Request (`CreateRecipeJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DatasetName` | string | body | no | length 1..255 | The name of the dataset that this job processes. |
| `EncryptionKeyArn` | string | body | no | length 20..2048 | The Amazon Resource Name (ARN) of an encryption key that is used to protect the job. |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | body | no |  | The encryption mode for the job, which can be one of the following:<br>- `SSE-KMS` - Server-side encryption with keys managed by KMS.<br>- `SSE-S3` - Server-side encryption with keys managed by Amazon S3. |
| `Name` | string | body | yes | length 1..240 | A unique name for the job. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | body | no |  | Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log stream for each job run. |
| `MaxCapacity` | integer | body | no | model default `0` | The maximum number of nodes that DataBrew can consume when the job processes data. |
| `MaxRetries` | integer | body | no | range 0..; model default `0` | The maximum number of times to retry the job after a job run fails. |
| `Outputs` | list<[Output](shapes-1.md#output)> | body | no | length 1.. | One or more artifacts that represent the output from running the job. |
| `DataCatalogOutputs` | list<[DataCatalogOutput](shapes-1.md#datacatalogoutput)> | body | no | length 1.. | One or more artifacts that represent the Glue Data Catalog output from running the job. |
| `DatabaseOutputs` | list<[DatabaseOutput](shapes-1.md#databaseoutput)> | body | no | length 1.. | Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write to. |
| `ProjectName` | string | body | no | length 1..255 | Either the name of an existing project, or a combination of a recipe and a dataset to associate with the recipe. |
| `RecipeReference` | [RecipeReference](shapes-1.md#recipereference) | body | no |  |  |
| `RoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to this job. |
| `Timeout` | integer | body | no | range 0..; model default `0` | The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of `TIMEOUT`. |

Response (`CreateRecipeJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..240 | The name of the job that you created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRuleset`

- Creates a new ruleset that can be used in a profile job to validate the data quality of a dataset.
- HTTP: `POST /rulesets` (success 200)
- CLI: `aws databrew create-ruleset`
- boto3: `create_ruleset` (client `databrew`)
- IAM actions: `databrew:CreateRuleset`, `databrew:TagResource`

Request (`CreateRulesetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255 | The name of the ruleset to be created. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |
| `Description` | string | body | no | length 0..1024 | The description of the ruleset. |
| `TargetArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of a resource (dataset) that the ruleset is associated with. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | body | yes | length 1.. | A list of rules that are defined with the ruleset. A rule includes one or more checks to be validated on a DataBrew dataset. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to the ruleset. |

Response (`CreateRulesetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The unique name of the created ruleset. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSchedule`

- Creates a new schedule for one or more DataBrew jobs. Jobs can be run at a specific date and time, or at regular intervals.
- HTTP: `POST /schedules` (success 200)
- CLI: `aws databrew create-schedule`
- boto3: `create_schedule` (client `databrew`)
- IAM actions: `databrew:CreateSchedule`, `databrew:TagResource`

Request (`CreateScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobNames` | list<string> | body | no | length 0..50 | The name or names of one or more jobs to be run. |
| `CronExpression` | string | body | yes | length 1..512 | The date or dates and time or times when the jobs are to be run. For more information, see [Cron expressions](https://docs.aws.amazon.com/databrew/latest/dg/jobs.cron.html) in the Glue DataBrew Developer Guide. |
| `Tags` | map<string, string> | body | no | length 1..200 | Metadata tags to apply to this schedule. |
| `Name` | string | body | yes | length 1..255 | A unique name for the schedule. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space. |

Response (`CreateScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the schedule that was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDataset`

- Deletes a dataset from DataBrew.
- HTTP: `DELETE /datasets/{Name}` (success 200)
- CLI: `aws databrew delete-dataset`
- boto3: `delete_dataset` (client `databrew`)
- IAM actions: `databrew:DeleteDataset`

Request (`DeleteDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the dataset to be deleted. |

Response (`DeleteDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the dataset that you deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteJob`

- Deletes the specified DataBrew job.
- HTTP: `DELETE /jobs/{Name}` (success 200)
- CLI: `aws databrew delete-job`
- boto3: `delete_job` (client `databrew`)
- IAM actions: `databrew:DeleteJob`

Request (`DeleteJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..240 | The name of the job to be deleted. |

Response (`DeleteJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..240 | The name of the job that you deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteProject`

- Deletes an existing DataBrew project.
- HTTP: `DELETE /projects/{Name}` (success 200)
- CLI: `aws databrew delete-project`
- boto3: `delete_project` (client `databrew`)
- IAM actions: `databrew:DeleteProject`

Request (`DeleteProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the project to be deleted. |

Response (`DeleteProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the project that you deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRecipeVersion`

- Deletes a single version of a DataBrew recipe.
- HTTP: `DELETE /recipes/{Name}/recipeVersion/{RecipeVersion}` (success 200)
- CLI: `aws databrew delete-recipe-version`
- boto3: `delete_recipe_version` (client `databrew`)
- IAM actions: `databrew:DeleteRecipeVersion`

Request (`DeleteRecipeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the recipe. |
| `RecipeVersion` | string | uri | yes | length 1..16 | The version of the recipe to be deleted. You can specify a numeric versions (`X.Y`) or `LATEST_WORKING`. `LATEST_PUBLISHED` is not supported. |

Response (`DeleteRecipeVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the recipe that was deleted. |
| `RecipeVersion` | string | body | length 1..16 | The version of the recipe that was deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRuleset`

- Deletes a ruleset.
- HTTP: `DELETE /rulesets/{Name}` (success 200)
- CLI: `aws databrew delete-ruleset`
- boto3: `delete_ruleset` (client `databrew`)
- IAM actions: `databrew:DeleteRuleset`

Request (`DeleteRulesetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the ruleset to be deleted. |

Response (`DeleteRulesetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the deleted ruleset. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSchedule`

- Deletes the specified DataBrew schedule.
- HTTP: `DELETE /schedules/{Name}` (success 200)
- CLI: `aws databrew delete-schedule`
- boto3: `delete_schedule` (client `databrew`)
- IAM actions: `databrew:DeleteSchedule`

Request (`DeleteScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the schedule to be deleted. |

Response (`DeleteScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the schedule that was deleted. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDataset`

- Returns the definition of a specific DataBrew dataset.
- HTTP: `GET /datasets/{Name}` (success 200)
- CLI: `aws databrew describe-dataset`
- boto3: `describe_dataset` (client `databrew`)
- IAM actions: `databrew:DescribeDataset`

Request (`DescribeDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the dataset to be described. |

Response (`DescribeDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedBy` | string | body |  | The identifier (user name) of the user who created the dataset. |
| `CreateDate` | timestamp | body |  | The date and time that the dataset was created. |
| `Name` | string | body | length 1..255 | The name of the dataset. |
| `Format` | [InputFormat](shapes-1.md#inputformat) | body |  | The file format of a dataset that is created from an Amazon S3 file or folder. |
| `FormatOptions` | [FormatOptions](shapes-1.md#formatoptions) | body |  |  |
| `Input` | [Input](shapes-1.md#input) | body |  |  |
| `LastModifiedDate` | timestamp | body |  | The date and time that the dataset was last modified. |
| `LastModifiedBy` | string | body |  | The identifier (user name) of the user who last modified the dataset. |
| `Source` | [Source](shapes-1.md#source) | body |  | The location of the data for this dataset, Amazon S3 or the Glue Data Catalog. |
| `PathOptions` | [PathOptions](shapes-1.md#pathoptions) | body |  | A set of options that defines how DataBrew interprets an Amazon S3 path of the dataset. |
| `Tags` | map<string, string> | body | length 1..200 | Metadata tags associated with this dataset. |
| `ResourceArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the dataset. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeJob`

- Returns the definition of a specific DataBrew job.
- HTTP: `GET /jobs/{Name}` (success 200)
- CLI: `aws databrew describe-job`
- boto3: `describe_job` (client `databrew`)
- IAM actions: `databrew:DescribeJob`

Request (`DescribeJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..240 | The name of the job to be described. |

Response (`DescribeJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreateDate` | timestamp | body |  | The date and time that the job was created. |
| `CreatedBy` | string | body |  | The identifier (user name) of the user associated with the creation of the job. |
| `DatasetName` | string | body | length 1..255 | The dataset that the job acts upon. |
| `EncryptionKeyArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of an encryption key that is used to protect the job. |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | body |  | The encryption mode for the job, which can be one of the following:<br>- `SSE-KMS` - Server-side encryption with keys managed by KMS.<br>- `SSE-S3` - Server-side encryption with keys managed by Amazon S3. |
| `Name` | string | body | length 1..240 | The name of the job. |
| `Type` | [JobType](shapes-1.md#jobtype) | body |  | The job type, which must be one of the following:<br>- `PROFILE` - The job analyzes the dataset to determine its size, data types, data distribution, and more.<br>- `RECIPE` - The job applies one or more transformations to a dataset. |
| `LastModifiedBy` | string | body |  | The identifier (user name) of the user who last modified the job. |
| `LastModifiedDate` | timestamp | body |  | The date and time that the job was last modified. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | body |  | Indicates whether Amazon CloudWatch logging is enabled for this job. |
| `MaxCapacity` | integer | body | model default `0` | The maximum number of compute nodes that DataBrew can consume when the job processes data. |
| `MaxRetries` | integer | body | range 0..; model default `0` | The maximum number of times to retry the job after a job run fails. |
| `Outputs` | list<[Output](shapes-1.md#output)> | body | length 1.. | One or more artifacts that represent the output from running the job. |
| `DataCatalogOutputs` | list<[DataCatalogOutput](shapes-1.md#datacatalogoutput)> | body | length 1.. | One or more artifacts that represent the Glue Data Catalog output from running the job. |
| `DatabaseOutputs` | list<[DatabaseOutput](shapes-1.md#databaseoutput)> | body | length 1.. | Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write into. |
| `ProjectName` | string | body | length 1..255 | The DataBrew project associated with this job. |
| `ProfileConfiguration` | [ProfileConfiguration](shapes-1.md#profileconfiguration) | body |  | Configuration for profile jobs. Used to select columns, do evaluations, and override default parameters of evaluations. When configuration is null, the profile job will run with default settings. |
| `ValidationConfigurations` | list<[ValidationConfiguration](shapes-1.md#validationconfiguration)> | body | length 1.. | List of validation configurations that are applied to the profile job. |
| `RecipeReference` | [RecipeReference](shapes-1.md#recipereference) | body |  |  |
| `ResourceArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the job. |
| `RoleArn` | string | body | length 20..2048 | The ARN of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job. |
| `Tags` | map<string, string> | body | length 1..200 | Metadata tags associated with this job. |
| `Timeout` | integer | body | range 0..; model default `0` | The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of `TIMEOUT`. |
| `JobSample` | [JobSample](shapes-1.md#jobsample) | body |  | Sample configuration for profile jobs only. Determines the number of rows on which the profile job will be executed. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeJobRun`

- Represents one run of a DataBrew job.
- HTTP: `GET /jobs/{Name}/jobRun/{RunId}` (success 200)
- CLI: `aws databrew describe-job-run`
- boto3: `describe_job_run` (client `databrew`)
- IAM actions: `databrew:DescribeJobRun`

Request (`DescribeJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..240 | The name of the job being processed during this run. |
| `RunId` | string | uri | yes | length 1..255 | The unique identifier of the job run. |

Response (`DescribeJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attempt` | integer | body | model default `0` | The number of times that DataBrew has attempted to run the job. |
| `CompletedOn` | timestamp | body |  | The date and time when the job completed processing. |
| `DatasetName` | string | body | length 1..255 | The name of the dataset for the job to process. |
| `ErrorMessage` | string | body |  | A message indicating an error (if any) that was encountered when the job ran. |
| `ExecutionTime` | integer | body | model default `0` | The amount of time, in seconds, during which the job run consumed resources. |
| `JobName` | string | body | length 1..240 | The name of the job being processed during this run. |
| `ProfileConfiguration` | [ProfileConfiguration](shapes-1.md#profileconfiguration) | body |  | Configuration for profile jobs. Used to select columns, do evaluations, and override default parameters of evaluations. When configuration is null, the profile job will run with default settings. |
| `ValidationConfigurations` | list<[ValidationConfiguration](shapes-1.md#validationconfiguration)> | body | length 1.. | List of validation configurations that are applied to the profile job. |
| `RunId` | string | body | length 1..255 | The unique identifier of the job run. |
| `State` | [JobRunState](shapes-1.md#jobrunstate) | body |  | The current state of the job run entity itself. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | body |  | The current status of Amazon CloudWatch logging for the job run. |
| `LogGroupName` | string | body | length 1..512 | The name of an Amazon CloudWatch log group, where the job writes diagnostic messages when it runs. |
| `Outputs` | list<[Output](shapes-1.md#output)> | body | length 1.. | One or more output artifacts from a job run. |
| `DataCatalogOutputs` | list<[DataCatalogOutput](shapes-1.md#datacatalogoutput)> | body | length 1.. | One or more artifacts that represent the Glue Data Catalog output from running the job. |
| `DatabaseOutputs` | list<[DatabaseOutput](shapes-1.md#databaseoutput)> | body | length 1.. | Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write into. |
| `RecipeReference` | [RecipeReference](shapes-1.md#recipereference) | body |  |  |
| `StartedBy` | string | body |  | The Amazon Resource Name (ARN) of the user who started the job run. |
| `StartedOn` | timestamp | body |  | The date and time when the job run began. |
| `JobSample` | [JobSample](shapes-1.md#jobsample) | body |  | Sample configuration for profile jobs only. Determines the number of rows on which the profile job will be executed. If a JobSample value is not provided, the default value will be used. The default value is CUSTOM_ROWS for the mode parameter and 20000 for the size parameter. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeProject`

- Returns the definition of a specific DataBrew project.
- HTTP: `GET /projects/{Name}` (success 200)
- CLI: `aws databrew describe-project`
- boto3: `describe_project` (client `databrew`)
- IAM actions: `databrew:DescribeProject`

Request (`DescribeProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the project to be described. |

Response (`DescribeProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreateDate` | timestamp | body |  | The date and time that the project was created. |
| `CreatedBy` | string | body |  | The identifier (user name) of the user who created the project. |
| `DatasetName` | string | body | length 1..255 | The dataset associated with the project. |
| `LastModifiedDate` | timestamp | body |  | The date and time that the project was last modified. |
| `LastModifiedBy` | string | body |  | The identifier (user name) of the user who last modified the project. |
| `Name` | string | body | length 1..255 | The name of the project. |
| `RecipeName` | string | body | length 1..255 | The recipe associated with this job. |
| `ResourceArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the project. |
| `Sample` | [Sample](shapes-1.md#sample) | body |  |  |
| `RoleArn` | string | body | length 20..2048 | The ARN of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job. |
| `Tags` | map<string, string> | body | length 1..200 | Metadata tags associated with this project. |
| `SessionStatus` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | Describes the current state of the session:<br>- `PROVISIONING` - allocating resources for the session.<br>- `INITIALIZING` - getting the session ready for first use.<br>- `ASSIGNED` - the session is ready for use. |
| `OpenedBy` | string | body |  | The identifier (user name) of the user that opened the project for use. |
| `OpenDate` | timestamp | body |  | The date and time when the project was opened. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRecipe`

- Returns the definition of a specific DataBrew recipe corresponding to a particular version.
- HTTP: `GET /recipes/{Name}` (success 200)
- CLI: `aws databrew describe-recipe`
- boto3: `describe_recipe` (client `databrew`)
- IAM actions: `databrew:DescribeRecipe`

Request (`DescribeRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the recipe to be described. |
| `RecipeVersion` | string | query `recipeVersion` | no | length 1..16 | The recipe version identifier. If this parameter isn't specified, then the latest published version is returned. |

Response (`DescribeRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedBy` | string | body |  | The identifier (user name) of the user who created the recipe. |
| `CreateDate` | timestamp | body |  | The date and time that the recipe was created. |
| `LastModifiedBy` | string | body |  | The identifier (user name) of the user who last modified the recipe. |
| `LastModifiedDate` | timestamp | body |  | The date and time that the recipe was last modified. |
| `ProjectName` | string | body | length 1..255 | The name of the project associated with this recipe. |
| `PublishedBy` | string | body |  | The identifier (user name) of the user who last published the recipe. |
| `PublishedDate` | timestamp | body |  | The date and time when the recipe was last published. |
| `Description` | string | body | length 0..1024 | The description of the recipe. |
| `Name` | string | body | length 1..255 | The name of the recipe. |
| `Steps` | list<[RecipeStep](shapes-1.md#recipestep)> | body |  | One or more steps to be performed by the recipe. Each step consists of an action, and the conditions under which the action should succeed. |
| `Tags` | map<string, string> | body | length 1..200 | Metadata tags associated with this project. |
| `ResourceArn` | string | body | length 20..2048 | The ARN of the recipe. |
| `RecipeVersion` | string | body | length 1..16 | The recipe version identifier. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRuleset`

- Retrieves detailed information about the ruleset.
- HTTP: `GET /rulesets/{Name}` (success 200)
- CLI: `aws databrew describe-ruleset`
- boto3: `describe_ruleset` (client `databrew`)
- IAM actions: `databrew:DescribeRuleset`

Request (`DescribeRulesetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the ruleset to be described. |

Response (`DescribeRulesetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the ruleset. |
| `Description` | string | body | length 0..1024 | The description of the ruleset. |
| `TargetArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of a resource (dataset) that the ruleset is associated with. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | body | length 1.. | A list of rules that are defined with the ruleset. A rule includes one or more checks to be validated on a DataBrew dataset. |
| `CreateDate` | timestamp | body |  | The date and time that the ruleset was created. |
| `CreatedBy` | string | body |  | The Amazon Resource Name (ARN) of the user who created the ruleset. |
| `LastModifiedBy` | string | body |  | The Amazon Resource Name (ARN) of the user who last modified the ruleset. |
| `LastModifiedDate` | timestamp | body |  | The modification date and time of the ruleset. |
| `ResourceArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) for the ruleset. |
| `Tags` | map<string, string> | body | length 1..200 | Metadata tags that have been applied to the ruleset. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSchedule`

- Returns the definition of a specific DataBrew schedule.
- HTTP: `GET /schedules/{Name}` (success 200)
- CLI: `aws databrew describe-schedule`
- boto3: `describe_schedule` (client `databrew`)
- IAM actions: `databrew:DescribeSchedule`

Request (`DescribeScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the schedule to be described. |

Response (`DescribeScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreateDate` | timestamp | body |  | The date and time that the schedule was created. |
| `CreatedBy` | string | body |  | The identifier (user name) of the user who created the schedule. |
| `JobNames` | list<string> | body | length 0..50 | The name or names of one or more jobs to be run by using the schedule. |
| `LastModifiedBy` | string | body |  | The identifier (user name) of the user who last modified the schedule. |
| `LastModifiedDate` | timestamp | body |  | The date and time that the schedule was last modified. |
| `ResourceArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the schedule. |
| `CronExpression` | string | body | length 1..512 | The date or dates and time or times when the jobs are to be run for the schedule. For more information, see [Cron expressions](https://docs.aws.amazon.com/databrew/latest/dg/jobs.cron.html) in the Glue DataBrew Developer Guide. |
| `Tags` | map<string, string> | body | length 1..200 | Metadata tags associated with this schedule. |
| `Name` | string | body | length 1..255 | The name of the schedule. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDatasets`

- Lists all of the DataBrew datasets.
- HTTP: `GET /datasets` (success 200)
- CLI: `aws databrew list-datasets`
- boto3: `list_datasets` (client `databrew`)
- IAM actions: `databrew:ListDatasets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Datasets`, pageSize `MaxResults`

Request (`ListDatasetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The token returned by a previous call to retrieve the next set of results. |

Response (`ListDatasetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Datasets` | list<[Dataset](shapes-1.md#dataset)> | body |  | A list of datasets that are defined. |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListJobRuns`

- Lists all of the previous runs of a particular DataBrew job.
- HTTP: `GET /jobs/{Name}/jobRuns` (success 200)
- CLI: `aws databrew list-job-runs`
- boto3: `list_job_runs` (client `databrew`)
- IAM actions: `databrew:ListJobRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobRuns`, pageSize `MaxResults`

Request (`ListJobRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..240 | The name of the job. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The token returned by a previous call to retrieve the next set of results. |

Response (`ListJobRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobRuns` | list<[JobRun](shapes-1.md#jobrun)> | body |  | A list of job runs that have occurred for the specified job. |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListJobs`

- Lists all of the DataBrew jobs that are defined.
- HTTP: `GET /jobs` (success 200)
- CLI: `aws databrew list-jobs`
- boto3: `list_jobs` (client `databrew`)
- IAM actions: `databrew:ListJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Jobs`, pageSize `MaxResults`

Request (`ListJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DatasetName` | string | query `datasetName` | no | length 1..255 | The name of a dataset. Using this parameter indicates to return only those jobs that act on the specified dataset. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | A token generated by DataBrew that specifies where to continue pagination if a previous request was truncated. To get the next set of pages, pass in the NextToken value from the response object of the previous page call. |
| `ProjectName` | string | query `projectName` | no | length 1..255 | The name of a project. Using this parameter indicates to return only those jobs that are associated with the specified project. |

Response (`ListJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Jobs` | list<[Job](shapes-1.md#job)> | body |  | A list of jobs that are defined. |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListProjects`

- Lists all of the DataBrew projects that are defined.
- HTTP: `GET /projects` (success 200)
- CLI: `aws databrew list-projects`
- boto3: `list_projects` (client `databrew`)
- IAM actions: `databrew:ListProjects`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Projects`, pageSize `MaxResults`

Request (`ListProjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The token returned by a previous call to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |

Response (`ListProjectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Projects` | list<[Project](shapes-1.md#project)> | body |  | A list of projects that are defined . |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListRecipeVersions`

- Lists the versions of a particular DataBrew recipe, except for `LATEST_WORKING`.
- HTTP: `GET /recipeVersions` (success 200)
- CLI: `aws databrew list-recipe-versions`
- boto3: `list_recipe_versions` (client `databrew`)
- IAM actions: `databrew:ListRecipeVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Recipes`, pageSize `MaxResults`

Request (`ListRecipeVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The token returned by a previous call to retrieve the next set of results. |
| `Name` | string | query `name` | yes | length 1..255 | The name of the recipe for which to return version information. |

Response (`ListRecipeVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |
| `Recipes` | list<[Recipe](shapes-1.md#recipe)> | body |  | A list of versions for the specified recipe. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListRecipes`

- Lists all of the DataBrew recipes that are defined.
- HTTP: `GET /recipes` (success 200)
- CLI: `aws databrew list-recipes`
- boto3: `list_recipes` (client `databrew`)
- IAM actions: `databrew:ListRecipes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Recipes`, pageSize `MaxResults`

Request (`ListRecipesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The token returned by a previous call to retrieve the next set of results. |
| `RecipeVersion` | string | query `recipeVersion` | no | length 1..16 | Return only those recipes with a version identifier of `LATEST_WORKING` or `LATEST_PUBLISHED`. If `RecipeVersion` is omitted, `ListRecipes` returns all of the `LATEST_PUBLISHED` recipe versions.<br>Valid values: `LATEST_WORKING` \| `LATEST_PUBLISHED` |

Response (`ListRecipesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Recipes` | list<[Recipe](shapes-1.md#recipe)> | body |  | A list of recipes that are defined. |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListRulesets`

- List all rulesets available in the current account or rulesets associated with a specific resource (dataset).
- HTTP: `GET /rulesets` (success 200)
- CLI: `aws databrew list-rulesets`
- boto3: `list_rulesets` (client `databrew`)
- IAM actions: `databrew:ListRulesets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rulesets`, pageSize `MaxResults`

Request (`ListRulesetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetArn` | string | query `targetArn` | no | length 20..2048 | The Amazon Resource Name (ARN) of a resource (dataset). Using this parameter indicates to return only those rulesets that are associated with the specified resource. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | A token generated by DataBrew that specifies where to continue pagination if a previous request was truncated. To get the next set of pages, pass in the NextToken value from the response object of the previous page call. |

Response (`ListRulesetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rulesets` | list<[RulesetItem](shapes-1.md#rulesetitem)> | body |  | A list of RulesetItem. RulesetItem contains meta data of a ruleset. |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSchedules`

- Lists the DataBrew schedules that are defined.
- HTTP: `GET /schedules` (success 200)
- CLI: `aws databrew list-schedules`
- boto3: `list_schedules` (client `databrew`)
- IAM actions: `databrew:ListSchedules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Schedules`, pageSize `MaxResults`

Request (`ListSchedulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobName` | string | query `jobName` | no | length 1..240 | The name of the job that these schedules apply to. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in this request. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The token returned by a previous call to retrieve the next set of results. |

Response (`ListSchedulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Schedules` | list<[Schedule](shapes-1.md#schedule)> | body |  | A list of schedules that are defined. |
| `NextToken` | string | body | length 1..2000 | A token that you can use in a subsequent call to retrieve the next set of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all the tags for a DataBrew resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws databrew list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `databrew`)
- IAM actions: `databrew:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..2048 | The Amazon Resource Name (ARN) string that uniquely identifies the DataBrew resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..200 | A list of tags associated with the DataBrew resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PublishRecipe`

- Publishes a new version of a DataBrew recipe.
- HTTP: `POST /recipes/{Name}/publishRecipe` (success 200)
- CLI: `aws databrew publish-recipe`
- boto3: `publish_recipe` (client `databrew`)
- IAM actions: `databrew:PublishRecipe`

Request (`PublishRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | A description of the recipe to be published, for this version of the recipe. |
| `Name` | string | uri | yes | length 1..255 | The name of the recipe to be published. |

Response (`PublishRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the recipe that you published. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `SendProjectSessionAction`

- Performs a recipe step within an interactive DataBrew session that's currently open.
- HTTP: `PUT /projects/{Name}/sendProjectSessionAction` (success 200)
- CLI: `aws databrew send-project-session-action`
- boto3: `send_project_session_action` (client `databrew`)
- IAM actions: `databrew:SendProjectSessionAction`

Request (`SendProjectSessionActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Preview` | boolean | body | no | model default `false` | If true, the result of the recipe step will be returned, but not applied. |
| `Name` | string | uri | yes | length 1..255 | The name of the project to apply the action to. |
| `RecipeStep` | [RecipeStep](shapes-1.md#recipestep) | body | no |  |  |
| `StepIndex` | integer | body | no | range 0.. | The index from which to preview a step. This index is used to preview the result of steps that have already been applied, so that the resulting view frame is from earlier in the view frame stack. |
| `ClientSessionId` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$`; sensitive | A unique identifier for an interactive session that's currently open and ready for work. The action will be performed on this session. |
| `ViewFrame` | [ViewFrame](shapes-1.md#viewframe) | body | no |  |  |

Response (`SendProjectSessionActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Result` | string | body |  | A message indicating the result of performing the action. |
| `Name` | string | body | length 1..255 | The name of the project that was affected by the action. |
| `ActionId` | integer | body |  | A unique identifier for the action that was performed. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartJobRun`

- Runs a DataBrew job.
- HTTP: `POST /jobs/{Name}/startJobRun` (success 200)
- CLI: `aws databrew start-job-run`
- boto3: `start_job_run` (client `databrew`)
- IAM actions: `databrew:StartJobRun`

Request (`StartJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..240 | The name of the job to be run. |

Response (`StartJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | body | length 1..255 | A system-generated identifier for this particular job run. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartProjectSession`

- Creates an interactive session, enabling you to manipulate data in a DataBrew project.
- HTTP: `PUT /projects/{Name}/startProjectSession` (success 200)
- CLI: `aws databrew start-project-session`
- boto3: `start_project_session` (client `databrew`)
- IAM actions: `databrew:StartProjectSession`

Request (`StartProjectSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the project to act upon. |
| `AssumeControl` | boolean | body | no | model default `false` | A value that, if true, enables you to take control of a session, even if a different client is currently accessing the project. |

Response (`StartProjectSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the project to be acted upon. |
| `ClientSessionId` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$`; sensitive | A system-generated identifier for the session. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopJobRun`

- Stops a particular run of a job.
- HTTP: `POST /jobs/{Name}/jobRun/{RunId}/stopJobRun` (success 200)
- CLI: `aws databrew stop-job-run`
- boto3: `stop_job_run` (client `databrew`)
- IAM actions: `databrew:StopJobRun`

Request (`StopJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..240 | The name of the job to be stopped. |
| `RunId` | string | uri | yes | length 1..255 | The ID of the job run to be stopped. |

Response (`StopJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | body | length 1..255 | The ID of the job run that you stopped. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds metadata tags to a DataBrew resource, such as a dataset, project, recipe, job, or schedule.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws databrew tag-resource`
- boto3: `tag_resource` (client `databrew`)
- IAM actions: `databrew:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..2048 | The DataBrew resource to which tags should be added. The value for this parameter is an Amazon Resource Name (ARN). For DataBrew, you can tag a dataset, a job, a project, or a recipe. |
| `Tags` | map<string, string> | body | yes | length 1..200 | One or more tags to be assigned to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes metadata tags from a DataBrew resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws databrew untag-resource`
- boto3: `untag_resource` (client `databrew`)
- IAM actions: `databrew:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..2048 | A DataBrew resource from which you want to remove a tag or tags. The value for this parameter is an Amazon Resource Name (ARN). |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | The tag keys (names) of one or more tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDataset`

- Modifies the definition of an existing DataBrew dataset.
- HTTP: `PUT /datasets/{Name}` (success 200)
- CLI: `aws databrew update-dataset`
- boto3: `update_dataset` (client `databrew`)
- IAM actions: `databrew:UpdateDataset`

Request (`UpdateDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the dataset to be updated. |
| `Format` | [InputFormat](shapes-1.md#inputformat) | body | no |  | The file format of a dataset that is created from an Amazon S3 file or folder. |
| `FormatOptions` | [FormatOptions](shapes-1.md#formatoptions) | body | no |  |  |
| `Input` | [Input](shapes-1.md#input) | body | yes |  |  |
| `PathOptions` | [PathOptions](shapes-1.md#pathoptions) | body | no |  | A set of options that defines how DataBrew interprets an Amazon S3 path of the dataset. |

Response (`UpdateDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the dataset that you updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProfileJob`

- Modifies the definition of an existing profile job.
- HTTP: `PUT /profileJobs/{Name}` (success 200)
- CLI: `aws databrew update-profile-job`
- boto3: `update_profile_job` (client `databrew`)
- IAM actions: `databrew:UpdateProfileJob`, `iam:PassRole`

Request (`UpdateProfileJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Configuration` | [ProfileConfiguration](shapes-1.md#profileconfiguration) | body | no |  | Configuration for profile jobs. Used to select columns, do evaluations, and override default parameters of evaluations. When configuration is null, the profile job will run with default settings. |
| `EncryptionKeyArn` | string | body | no | length 20..2048 | The Amazon Resource Name (ARN) of an encryption key that is used to protect the job. |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | body | no |  | The encryption mode for the job, which can be one of the following:<br>- `SSE-KMS` - Server-side encryption with keys managed by KMS.<br>- `SSE-S3` - Server-side encryption with keys managed by Amazon S3. |
| `Name` | string | uri | yes | length 1..240 | The name of the job to be updated. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | body | no |  | Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log stream for each job run. |
| `MaxCapacity` | integer | body | no | model default `0` | The maximum number of compute nodes that DataBrew can use when the job processes data. |
| `MaxRetries` | integer | body | no | range 0..; model default `0` | The maximum number of times to retry the job after a job run fails. |
| `OutputLocation` | [S3Location](shapes-1.md#s3location) | body | yes |  |  |
| `ValidationConfigurations` | list<[ValidationConfiguration](shapes-1.md#validationconfiguration)> | body | no | length 1.. | List of validation configurations that are applied to the profile job. |
| `RoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job. |
| `Timeout` | integer | body | no | range 0..; model default `0` | The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of `TIMEOUT`. |
| `JobSample` | [JobSample](shapes-1.md#jobsample) | body | no |  | Sample configuration for Profile Jobs only. Determines the number of rows on which the Profile job will be executed. If a JobSample value is not provided for profile jobs, the default value will be used. The default value is CUSTOM_ROWS for the mode parameter and 20000 for the size parameter. |

Response (`UpdateProfileJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..240 | The name of the job that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProject`

- Modifies the definition of an existing DataBrew project.
- HTTP: `PUT /projects/{Name}` (success 200)
- CLI: `aws databrew update-project`
- boto3: `update_project` (client `databrew`)
- IAM actions: `databrew:UpdateProject`, `iam:PassRole`

Request (`UpdateProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Sample` | [Sample](shapes-1.md#sample) | body | no |  |  |
| `RoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role to be assumed for this request. |
| `Name` | string | uri | yes | length 1..255 | The name of the project to be updated. |

Response (`UpdateProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LastModifiedDate` | timestamp | body |  | The date and time that the project was last modified. |
| `Name` | string | body | length 1..255 | The name of the project that you updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRecipe`

- Modifies the definition of the `LATEST_WORKING` version of a DataBrew recipe.
- HTTP: `PUT /recipes/{Name}` (success 200)
- CLI: `aws databrew update-recipe`
- boto3: `update_recipe` (client `databrew`)
- IAM actions: `databrew:UpdateRecipe`

Request (`UpdateRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | A description of the recipe. |
| `Name` | string | uri | yes | length 1..255 | The name of the recipe to be updated. |
| `Steps` | list<[RecipeStep](shapes-1.md#recipestep)> | body | no |  | One or more steps to be performed by the recipe. Each step consists of an action, and the conditions under which the action should succeed. |

Response (`UpdateRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the recipe that was updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRecipeJob`

- Modifies the definition of an existing DataBrew recipe job.
- HTTP: `PUT /recipeJobs/{Name}` (success 200)
- CLI: `aws databrew update-recipe-job`
- boto3: `update_recipe_job` (client `databrew`)
- IAM actions: `databrew:UpdateRecipeJob`, `iam:PassRole`

Request (`UpdateRecipeJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EncryptionKeyArn` | string | body | no | length 20..2048 | The Amazon Resource Name (ARN) of an encryption key that is used to protect the job. |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | body | no |  | The encryption mode for the job, which can be one of the following:<br>- `SSE-KMS` - Server-side encryption with keys managed by KMS.<br>- `SSE-S3` - Server-side encryption with keys managed by Amazon S3. |
| `Name` | string | uri | yes | length 1..240 | The name of the job to update. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | body | no |  | Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log stream for each job run. |
| `MaxCapacity` | integer | body | no | model default `0` | The maximum number of nodes that DataBrew can consume when the job processes data. |
| `MaxRetries` | integer | body | no | range 0..; model default `0` | The maximum number of times to retry the job after a job run fails. |
| `Outputs` | list<[Output](shapes-1.md#output)> | body | no | length 1.. | One or more artifacts that represent the output from running the job. |
| `DataCatalogOutputs` | list<[DataCatalogOutput](shapes-1.md#datacatalogoutput)> | body | no | length 1.. | One or more artifacts that represent the Glue Data Catalog output from running the job. |
| `DatabaseOutputs` | list<[DatabaseOutput](shapes-1.md#databaseoutput)> | body | no | length 1.. | Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write into. |
| `RoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job. |
| `Timeout` | integer | body | no | range 0..; model default `0` | The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of `TIMEOUT`. |

Response (`UpdateRecipeJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..240 | The name of the job that you updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRuleset`

- Updates specified ruleset.
- HTTP: `PUT /rulesets/{Name}` (success 200)
- CLI: `aws databrew update-ruleset`
- boto3: `update_ruleset` (client `databrew`)
- IAM actions: `databrew:UpdateRuleset`

Request (`UpdateRulesetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255 | The name of the ruleset to be updated. |
| `Description` | string | body | no | length 0..1024 | The description of the ruleset. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | body | yes | length 1.. | A list of rules that are defined with the ruleset. A rule includes one or more checks to be validated on a DataBrew dataset. |

Response (`UpdateRulesetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the updated ruleset. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSchedule`

- Modifies the definition of an existing DataBrew schedule.
- HTTP: `PUT /schedules/{Name}` (success 200)
- CLI: `aws databrew update-schedule`
- boto3: `update_schedule` (client `databrew`)
- IAM actions: `databrew:UpdateSchedule`

Request (`UpdateScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobNames` | list<string> | body | no | length 0..50 | The name or names of one or more jobs to be run for this schedule. |
| `CronExpression` | string | body | yes | length 1..512 | The date or dates and time or times when the jobs are to be run. For more information, see [Cron expressions](https://docs.aws.amazon.com/databrew/latest/dg/jobs.cron.html) in the Glue DataBrew Developer Guide. |
| `Name` | string | uri | yes | length 1..255 | The name of the schedule to update. |

Response (`UpdateScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255 | The name of the schedule that was updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/databrew/service/2017-07-25/databrew-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_databrew.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/databrew/2017-07-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/databrew/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
