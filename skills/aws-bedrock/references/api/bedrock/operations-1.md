---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json
---

# Amazon Bedrock operations (bedrock) (part 1/3)

## Signature / Usage

Operations of `bedrock` (sdkId `Bedrock`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ArchiveProject`

- Archives a project. Archiving is terminal; there is no delete. Archiving an already-archived project succeeds without effect. The default project cannot be archived.
- HTTP: `POST /projects/{projectIdentifier}/archive` (success 200)
- CLI: `aws bedrock archive-project`
- boto3: `archive_project` (client `bedrock`)
- IAM actions: `bedrock:ArchiveProject`
- Idempotent

Request (`ArchiveProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The id or ARN of the project to archive. |

Response (`ArchiveProjectResponse`):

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

### `BatchDeleteAdvancedPromptOptimizationJob`

- Deletes one or more advanced prompt optimization jobs.
- HTTP: `POST /advanced-prompt-optimization-job/batch-delete` (success 202)
- CLI: `aws bedrock batch-delete-advanced-prompt-optimization-job`
- boto3: `batch_delete_advanced_prompt_optimization_job` (client `bedrock`)
- IAM actions: `bedrock:BatchDeleteAdvancedPromptOptimizationJob`

Request (`BatchDeleteAdvancedPromptOptimizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifiers` | list<string> | body | yes | length 1..25 | A list of advanced prompt optimization job identifiers (ARNs or IDs) to delete. |

Response (`BatchDeleteAdvancedPromptOptimizationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[BatchDeleteAdvancedPromptOptimizationJobError](shapes-1.md#batchdeleteadvancedpromptoptimizationjoberror)> | body | length 0..25 | A list of errors encountered during batch deletion. |
| `advancedPromptOptimizationJobs` | list<[BatchDeleteAdvancedPromptOptimizationJobItem](shapes-1.md#batchdeleteadvancedpromptoptimizationjobitem)> | body | length 0..25 | A list of successfully deleted advanced prompt optimization jobs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchDeleteEvaluationJob`

- Deletes a batch of evaluation jobs. An evaluation job can only be deleted if it has following status `FAILED`, `COMPLETED`, and `STOPPED`. You can request up to 25 model evaluation jobs be deleted in a single request.
- HTTP: `POST /evaluation-jobs/batch-delete` (success 202)
- CLI: `aws bedrock batch-delete-evaluation-job`
- boto3: `batch_delete_evaluation_job` (client `bedrock`)
- IAM actions: `bedrock:BatchDeleteEvaluationJob`

Request (`BatchDeleteEvaluationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifiers` | list<string> | body | yes | length 1..25 | A list of one or more evaluation job Amazon Resource Names (ARNs) you want to delete. |

Response (`BatchDeleteEvaluationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[BatchDeleteEvaluationJobError](shapes-1.md#batchdeleteevaluationjoberror)> | body | length 0..25 | A JSON object containing the HTTP status codes and the ARNs of evaluation jobs that failed to be deleted. |
| `evaluationJobs` | list<[BatchDeleteEvaluationJobItem](shapes-1.md#batchdeleteevaluationjobitem)> | body |  | The list of evaluation jobs for deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchDeleteEvaluationJob`, lines 5307-5331 of the model file, verbatim): Delete evaluation jobs

```json
          {
            "title": "Delete evaluation jobs",
            "documentation": "The following example shows a request to delete two model evaluation jobs, where one of the jobs is not found.",
            "input": {
              "jobIdentifiers": [
                "arn:aws:bedrock:us-east-2:123456789012:evaluation-job/12rnxmplqv0v",
                "arn:aws:bedrock:us-east-2:123456789012:evaluation-job/rispxmpl12rn"
              ]
            },
            "output": {
              "evaluationJobs": [
                {
                  "jobIdentifier": "arn:aws:bedrock:us-east-2:123456789012:evaluation-job/12rnxmplqv0v",
                  "jobStatus": "Deleting"
                }
              ],
              "errors": [
                {
                  "message": "Unable to locate this job to delete.",
                  "code": "404",
                  "jobIdentifier": "arn:aws:bedrock:us-east-2:123456789012:evaluation-job/rispxmpl12rn"
                }
              ]
            }
          }
```

### `CancelAutomatedReasoningPolicyBuildWorkflow`

- Cancels a running Automated Reasoning policy build workflow. This stops the policy generation process and prevents further processing of the source documents.
- HTTP: `POST /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/cancel` (success 202)
- CLI: `aws bedrock cancel-automated-reasoning-policy-build-workflow`
- boto3: `cancel_automated_reasoning_policy_build_workflow` (client `bedrock`)
- IAM actions: `bedrock:CancelAutomatedReasoningPolicyBuildWorkflow`
- Idempotent

Request (`CancelAutomatedReasoningPolicyBuildWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want to cancel. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow to cancel. You can get this ID from the StartAutomatedReasoningPolicyBuildWorkflow response or by listing build workflows. |

Response (`CancelAutomatedReasoningPolicyBuildWorkflowResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAdvancedPromptOptimizationJob`

- Creates an advanced prompt optimization job. The job optimizes your prompt templates for specific models using your evaluation dataset and criteria.
- HTTP: `POST /advanced-prompt-optimization-jobs` (success 200)
- CLI: `aws bedrock create-advanced-prompt-optimization-job`
- boto3: `create_advanced_prompt_optimization_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateAdvancedPromptOptimizationJob`, `bedrock:TagResource`
- Idempotent

Request (`CreateAdvancedPromptOptimizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9.+-]*$` | A name for the advanced prompt optimization job. |
| `jobDescription` | string | body | no | length 1..500 | A description of the advanced prompt optimization job. |
| `clientToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request but does not return an error. |
| `inputConfig` | [AdvancedPromptOptimizationInputConfig](shapes-1.md#advancedpromptoptimizationinputconfig) | body | yes |  | Specifies the S3 location of your JSONL input file containing prompt templates and evaluation samples. |
| `outputConfig` | [AdvancedPromptOptimizationOutputConfig](shapes-1.md#advancedpromptoptimizationoutputconfig) | body | yes |  | Specifies the S3 location where optimization results will be stored. |
| `encryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used for encrypting the output data. If not specified, the output is encrypted with an Amazon-owned KMS key. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to associate with the advanced prompt optimization job. |
| `modelConfigurations` | list<[ModelConfiguration](shapes-2.md#modelconfiguration)> | body | yes | length 1..5 | A list of model configurations specifying the target models for prompt optimization. You can specify up to 5 models. |

Response (`CreateAdvancedPromptOptimizationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the created advanced prompt optimization job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAutomatedReasoningPolicy`

- Creates an Automated Reasoning policy for Amazon Bedrock Guardrails. Automated Reasoning policies use mathematical techniques to detect hallucinations, suggest corrections, and highlight unstated assumptions in the responses of your GenAI application.<br>To create a policy, you upload a source document that describes the rules that you're encoding. Automated Reasoning extracts important concepts from the source document that will become variables in the policy and infers policy rules.
- HTTP: `POST /automated-reasoning-policies` (success 200)
- CLI: `aws bedrock create-automated-reasoning-policy`
- boto3: `create_automated_reasoning_policy` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateAutomatedReasoningPolicy`, `bedrock:TagResource`
- Idempotent

Request (`CreateAutomatedReasoningPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | A unique name for the Automated Reasoning policy. The name must be between 1 and 63 characters and can contain letters, numbers, hyphens, and underscores. |
| `description` | string | body | no | length ..1024; pattern `^[\s\S]+$`; sensitive | A description of the Automated Reasoning policy. Use this to provide context about the policy's purpose and the types of validations it performs. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than once. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an error. |
| `policyDefinition` | [AutomatedReasoningPolicyDefinition](shapes-1.md#automatedreasoningpolicydefinition) | body | no |  | The policy definition that contains the formal logic rules, variables, and custom variable types used to validate foundation model responses in your application. |
| `kmsKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The identifier of the KMS key to use for encrypting the automated reasoning policy and its associated artifacts. If you don't specify a KMS key, Amazon Bedrock uses an KMS managed key for encryption. For enhanced security and control, you can specify a customer managed KMS key. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | A list of tags to associate with the Automated Reasoning policy. Tags help you organize and manage your policies. |

Response (`CreateAutomatedReasoningPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy that you created. |
| `version` | string | body | length ..12; pattern `^([1-9][0-9]{0,11})$` | The version number of the newly created Automated Reasoning policy. The initial version is always DRAFT. |
| `name` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The name of the Automated Reasoning policy. |
| `description` | string | body | length ..1024; pattern `^[\s\S]+$`; sensitive | The description of the Automated Reasoning policy. |
| `definitionHash` | string | body | length 128..128; pattern `^[0-9a-z]{128}$` | The hash of the policy definition. This is used as a concurrency token for creating policy versions that you can use in your application. |
| `createdAt` | timestamp | body |  | The timestamp when the policy was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAutomatedReasoningPolicyTestCase`

- Creates a test for an Automated Reasoning policy. Tests validate that your policy works as expected by providing sample inputs and expected outcomes. Use tests to verify policy behavior before deploying to production.
- HTTP: `POST /automated-reasoning-policies/{policyArn}/test-cases` (success 200)
- CLI: `aws bedrock create-automated-reasoning-policy-test-case`
- boto3: `create_automated_reasoning_policy_test_case` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateAutomatedReasoningPolicyTestCase`
- Idempotent

Request (`CreateAutomatedReasoningPolicyTestCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create the test. |
| `guardContent` | string | body | yes | length ..2048; sensitive | The output content that's validated by the Automated Reasoning policy. This represents the foundation model response that will be checked for accuracy. |
| `queryContent` | string | body | no | length ..1024; sensitive | The input query or prompt that generated the content. This provides context for the validation. |
| `expectedAggregatedFindingsResult` | [AutomatedReasoningCheckResult](shapes-1.md#automatedreasoningcheckresult) | body | yes |  | The expected result of the Automated Reasoning check. Valid values include: , TOO_COMPLEX, and NO_TRANSLATIONS.<br>- `VALID` - The claims are true. The claims are implied by the premises and the Automated Reasoning policy. Given the Automated Reasoning policy and premises, it is not possible for these claims to be false. In other words, there are no alternative answers that are true that contradict the claims.<br>- `INVALID` - The claims are false. The claims are not implied by the premises and Automated Reasoning policy. Furthermore, there exists different claims that are consistent with the premises and Automated Reasoning policy.<br>- `SATISFIABLE` - The claims can be true or false. It depends on what assumptions are made for the claim to be implied from the premises and Automated Reasoning policy rules. In this situation, different assumptions can make input claims false and alternative claims true.<br>- `IMPOSSIBLE` - Automated Reasoning can’t make a statement about the claims. This can happen if the premises are logically incorrect, or if there is a conflict within the Automated Reasoning policy itself.<br>- `TRANSLATION_AMBIGUOUS` - Detected an ambiguity in the translation meant it would be unsound to continue with validity checking. Additional context or follow-up questions might be needed to get translation to succeed.<br>- `TOO_COMPLEX` - The input contains too much information for Automated Reasoning to process within its latency limits.<br>- `NO_TRANSLATIONS` - Identifies that some or all of the input prompt wasn't translated into logic. This can happen if the input isn't relevant to the Automated Reasoning policy, or if the policy doesn't have variables to model relevant input. If Automated Reasoning can't translate anything, you get a single `NO_TRANSLATIONS` finding. You might also see a `NO_TRANSLATIONS` (along with other findings) if some part of the validation isn't translated. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. |
| `confidenceThreshold` | double | body | no | range 0..1 | The minimum confidence level for logic validation. Content that meets the threshold is considered a high-confidence finding that can be validated. |

Response (`CreateAutomatedReasoningPolicyTestCaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the policy for which the test was created. |
| `testCaseId` | string | body | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the created test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAutomatedReasoningPolicyVersion`

- Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy rules while maintaining previous versions for rollback or comparison purposes.
- HTTP: `POST /automated-reasoning-policies/{policyArn}/versions` (success 200)
- CLI: `aws bedrock create-automated-reasoning-policy-version`
- boto3: `create_automated_reasoning_policy_version` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateAutomatedReasoningPolicyVersion`, `bedrock:TagResource`
- Idempotent

Request (`CreateAutomatedReasoningPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. |
| `lastUpdatedDefinitionHash` | string | body | yes | length 128..128; pattern `^[0-9a-z]{128}$` | The hash of the current policy definition used as a concurrency token to ensure the policy hasn't been modified since you last retrieved it. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | A list of tags to associate with the policy version. |

Response (`CreateAutomatedReasoningPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The versioned Amazon Resource Name (ARN) of the policy version. |
| `version` | string | body | length ..12; pattern `^([1-9][0-9]{0,11})$` | The version number of the policy version. |
| `name` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The name of the policy version. |
| `description` | string | body | length ..1024; pattern `^[\s\S]+$`; sensitive | The description of the policy version. |
| `definitionHash` | string | body | length 128..128; pattern `^[0-9a-z]{128}$` | The hash of the policy definition for this version. |
| `createdAt` | timestamp | body |  | The timestamp when the policy version was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateCustomModel`

- Creates a new custom model in Amazon Bedrock. After the model is active, you can use it for inference.<br>You can provide the model data source in one of the following ways:<br>- `customModelDataSource` — Specify a SageMaker AI model package ARN. Amazon Bedrock resolves the model package to retrieve the model artifacts. This is the preferred method for new SageMaker AI training outputs.<br>- `modelSourceConfig` — Specify an Amazon S3 URI pointing to the Amazon-managed Amazon S3 bucket containing your model artifacts.<br>To use the model for inference, you must purchase Provisioned Throughput for it. You can't use On-demand inference with these custom models. For more information about Provisioned Throughput, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html).<br>The model appears in `ListCustomModels` with a `customizationType` of `imported`. To track the status of the new model, you use the `GetCustomModel` API operation. The model can be in the following states:<br>- `Creating` - Initial state during validation and registration<br>- `Active` - Model is ready for use in inference<br>- `Failed` - Creation process encountered an error<br>Related APIs<br>- [GetCustomModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetCustomModel.html)<br>- [ListCustomModels](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListCustomModels.html)<br>- [DeleteCustomModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteCustomModel.html)
- HTTP: `POST /custom-models/create-custom-model` (success 202)
- CLI: `aws bedrock create-custom-model`
- boto3: `create_custom_model` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateCustomModel`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateCustomModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelName` | string | body | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | A unique name for the custom model. |
| `modelSourceConfig` | [ModelDataSource](shapes-3.md#modeldatasource) | body | no |  | The data source for the model. The Amazon S3 URI in the model source must be for the Amazon-managed Amazon S3 bucket containing your model artifacts. |
| `customModelDataSource` | [CustomModelDataSource](shapes-2.md#custommodeldatasource) | body | no |  | The data source for the custom model. Use this field to specify a SageMaker AI model package ARN as the source for your custom model. Amazon Bedrock resolves the model package to retrieve the model artifacts.<br>You can specify either `customModelDataSource` or `modelSourceConfig`, but not both. |
| `modelKmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer managed KMS key to encrypt the custom model. If you don't provide a KMS key, Amazon Bedrock uses an Amazon Web Services-managed KMS key to encrypt the model.<br>If you provide a customer managed KMS key, your Amazon Bedrock service role must have permissions to use it. For more information see [Encryption of imported models](https://docs.aws.amazon.com/bedrock/latest/userguide/encryption-import-model.html). |
| `roleArn` | string | body | no | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of an IAM service role that Amazon Bedrock assumes to perform tasks on your behalf. This role must have permissions to access the Amazon S3 bucket containing your model artifacts and the KMS key (if specified). For more information, see [Setting up an IAM service role for importing models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-import-iam-role.html) in the Amazon Bedrock User Guide.<br>This field is required when you use `modelSourceConfig` with an Amazon S3 data source. It is not required when you use `customModelDataSource` with a model package ARN, because Amazon Bedrock uses its own credentials to access the model artifacts. |
| `modelTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | A list of key-value pairs to associate with the custom model resource. You can use these tags to organize and identify your resources.<br>For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html). |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreateCustomModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the new custom model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateCustomModel`, lines 6277-6303 of the model file, verbatim): Successful CreateCustomModel API call

```json
          {
            "title": "Successful CreateCustomModel API call",
            "input": {
              "modelName": "SampleModel",
              "modelSourceConfig": {
                "s3DataSource": {
                  "s3Uri": "s3://my-bucket/folder"
                }
              },
              "roleArn": "arn:aws:iam::123456789012:role/SampleRole",
              "modelKmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "modelTags": [
                {
                  "key": "foo",
                  "value": "foo"
                },
                {
                  "key": "foo",
                  "value": "foo"
                }
              ],
              "clientRequestToken": "foo"
            },
            "output": {
              "modelArn": "arn:aws:bedrock:us-east-1:123456789012:custom-model/imported/abcdef123456"
            }
          }
```

### `CreateCustomModelDeployment`

- Deploys a custom model for on-demand inference in Amazon Bedrock. After you deploy your custom model, you use the deployment's Amazon Resource Name (ARN) as the `modelId` parameter when you submit prompts and generate responses with model inference.<br>For more information about setting up on-demand inference for custom models, see [Set up inference for a custom model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html).<br>The following actions are related to the `CreateCustomModelDeployment` operation:<br>- [GetCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetCustomModelDeployment.html)<br>- [ListCustomModelDeployments](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListCustomModelDeployments.html)<br>- [DeleteCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteCustomModelDeployment.html)
- HTTP: `POST /model-customization/custom-model-deployments` (success 202)
- CLI: `aws bedrock create-custom-model-deployment`
- boto3: `create_custom_model_deployment` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateCustomModelDeployment`, `bedrock:TagResource`
- Idempotent

Request (`CreateCustomModelDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelDeploymentName` | string | body | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name for the custom model deployment. The name must be unique within your Amazon Web Services account and Region. |
| `modelArn` | string | body | yes | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the custom model to deploy for on-demand inference. The custom model must be in the `Active` state. |
| `description` | string | body | no | length 1..2048; pattern `^.*$` | A description for the custom model deployment to help you identify its purpose. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to assign to the custom model deployment. You can use tags to organize and track your Amazon Web Services resources for cost allocation and management purposes. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-idempotency.html). |

Response (`CreateCustomModelDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customModelDeploymentArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the custom model deployment. Use this ARN as the `modelId` parameter when invoking the model with the `InvokeModel` or `Converse` operations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateEvaluationJob`

- Creates an evaluation job.
- HTTP: `POST /evaluation-jobs` (success 202)
- CLI: `aws bedrock create-evaluation-job`
- boto3: `create_evaluation_job` (client `bedrock`)
- IAM actions: `bedrock:CreateEvaluationJob`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateEvaluationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | A name for the evaluation job. Names must unique with your Amazon Web Services account, and your account's Amazon Web Services region. |
| `jobDescription` | string | body | no | length 1..200; pattern `^.+$`; sensitive | A description of the evaluation job. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of an IAM service role that Amazon Bedrock can assume to perform tasks on your behalf. To learn more about the required permissions, see [Required permissions for model evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-security.html). |
| `customerEncryptionKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | Specify your customer managed encryption key Amazon Resource Name (ARN) that will be used to encrypt your evaluation job. |
| `jobTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to attach to the model evaluation job. |
| `applicationType` | [ApplicationType](shapes-1.md#applicationtype) | body | no |  | Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and response generation). |
| `evaluationConfig` | [EvaluationConfig](shapes-3.md#evaluationconfig) | body | yes |  | Contains the configuration details of either an automated or human-based evaluation job. |
| `inferenceConfig` | [EvaluationInferenceConfig](shapes-3.md#evaluationinferenceconfig) | body | yes |  | Contains the configuration details of the inference model for the evaluation job.<br>For model evaluation jobs, automated jobs support a single model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html), and jobs that use human workers support two models or inference profiles. |
| `outputDataConfig` | [EvaluationOutputDataConfig](shapes-2.md#evaluationoutputdataconfig) | body | yes |  | Contains the configuration details of the Amazon S3 bucket for storing the results of the evaluation job. |

Response (`CreateEvaluationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the evaluation job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateFoundationModelAgreement`

- Request a model access agreement for the specified model.
- HTTP: `POST /create-foundation-model-agreement` (success 202)
- CLI: `aws bedrock create-foundation-model-agreement`
- boto3: `create_foundation_model_agreement` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateFoundationModelAgreement`

Request (`CreateFoundationModelAgreementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `offerToken` | string | body | yes |  | An offer token encapsulates the information for an offer. |
| `modelId` | string | body | yes | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | Model Id of the model for the access request. |

Response (`CreateFoundationModelAgreementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | body | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | Model Id of the model for the access request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateGuardrail`

- Creates a guardrail to block topics and to implement safeguards for your generative AI applications.<br>You can configure the following policies in a guardrail to avoid undesirable and harmful content, filter out denied topics and words, and remove sensitive information for privacy protection.<br>- Content filters - Adjust filter strengths to block input prompts or model responses containing harmful content.<br>- Denied topics - Define a set of topics that are undesirable in the context of your application. These topics will be blocked if detected in user queries or model responses.<br>- Word filters - Configure filters to block undesirable words, phrases, and profanity. Such words can include offensive terms, competitor names etc.<br>- Sensitive information filters - Block or mask sensitive information such as personally identifiable information (PII) or custom regex in user inputs and model responses.<br>In addition to the above policies, you can also configure the messages to be returned to the user if a user input or model response is in violation of the policies defined in the guardrail.<br>For more information, see [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /guardrails` (success 202)
- CLI: `aws bedrock create-guardrail`
- boto3: `create_guardrail` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateGuardrail`, `bedrock:TagResource`

Request (`CreateGuardrailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..50; pattern `^[0-9a-zA-Z-_]+$`; sensitive | The name to give the guardrail. |
| `description` | string | body | no | length 1..200; sensitive | A description of the guardrail. |
| `topicPolicyConfig` | [GuardrailTopicPolicyConfig](shapes-2.md#guardrailtopicpolicyconfig) | body | no |  | The topic policies to configure for the guardrail. |
| `contentPolicyConfig` | [GuardrailContentPolicyConfig](shapes-2.md#guardrailcontentpolicyconfig) | body | no |  | The content filter policies to configure for the guardrail. |
| `wordPolicyConfig` | [GuardrailWordPolicyConfig](shapes-2.md#guardrailwordpolicyconfig) | body | no |  | The word policy you configure for the guardrail. |
| `sensitiveInformationPolicyConfig` | [GuardrailSensitiveInformationPolicyConfig](shapes-2.md#guardrailsensitiveinformationpolicyconfig) | body | no |  | The sensitive information policy to configure for the guardrail. |
| `contextualGroundingPolicyConfig` | [GuardrailContextualGroundingPolicyConfig](shapes-2.md#guardrailcontextualgroundingpolicyconfig) | body | no |  | The contextual grounding policy configuration used to create a guardrail. |
| `automatedReasoningPolicyConfig` | [GuardrailAutomatedReasoningPolicyConfig](shapes-2.md#guardrailautomatedreasoningpolicyconfig) | body | no |  | Optional configuration for integrating Automated Reasoning policies with the new guardrail. |
| `crossRegionConfig` | [GuardrailCrossRegionConfig](shapes-2.md#guardrailcrossregionconfig) | body | no |  | The system-defined guardrail profile that you're using with your guardrail. Guardrail profiles define the destination Amazon Web Services Regions where guardrail inference requests can be automatically routed.<br>For more information, see the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |
| `blockedInputMessaging` | string | body | yes | length 1..500; sensitive | The message to return when the guardrail blocks a prompt. |
| `blockedOutputsMessaging` | string | body | yes | length 1..500; sensitive | The message to return when the guardrail blocks a model response. |
| `kmsKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The ARN of the KMS key that you use to encrypt the guardrail. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | The tags that you want to attach to the guardrail. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than once. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon S3 User Guide. |

Response (`CreateGuardrailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | body | length ..64; pattern `^[a-z0-9]+$` | The unique identifier of the guardrail that was created. |
| `guardrailArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$` | The ARN of the guardrail. |
| `version` | string | body | length 5..5; pattern `^DRAFT$` | The version of the guardrail that was created. This value will always be `DRAFT`. |
| `createdAt` | timestamp | body |  | The time at which the guardrail was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateGuardrailVersion`

- Creates a version of the guardrail. Use this API to create a snapshot of the guardrail when you are satisfied with a configuration, or to compare the configuration with another version.
- HTTP: `POST /guardrails/{guardrailIdentifier}` (success 202)
- CLI: `aws bedrock create-guardrail-version`
- boto3: `create_guardrail_version` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateGuardrailVersion`

Request (`CreateGuardrailVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `guardrailIdentifier` | string | uri | yes | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail. This can be an ID or the ARN. |
| `description` | string | body | no | length 1..200; sensitive | A description of the guardrail version. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than once. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon S3 User Guide. |

Response (`CreateGuardrailVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | body | length ..64; pattern `^[a-z0-9]+$` | The unique identifier of the guardrail. |
| `version` | string | body | pattern `^[1-9][0-9]{0,7}$` | The number of the version of the guardrail. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateInferenceProfile`

- Creates an application inference profile to track metrics and costs when invoking a model. To create an application inference profile for a foundation model in one region, specify the ARN of the model in that region. To create an application inference profile for a foundation model across multiple regions, specify the ARN of the system-defined inference profile that contains the regions that you want to route requests to. For more information, see [Increase throughput and resilience with cross-region inference in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html). in the Amazon Bedrock User Guide.
- HTTP: `POST /inference-profiles` (success 201)
- CLI: `aws bedrock create-inference-profile`
- boto3: `create_inference_profile` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateInferenceProfile`, `bedrock:TagResource`
- Idempotent

Request (`CreateInferenceProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `inferenceProfileName` | string | body | yes | length 1..64; pattern `^([0-9a-zA-Z][ _-]?)+$` | A name for the inference profile. |
| `description` | string | body | no | length 1..200; pattern `^([0-9a-zA-Z:.][ _-]?)+$`; sensitive | A description for the inference profile. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `modelSource` | [InferenceProfileModelSource](shapes-2.md#inferenceprofilemodelsource) | body | yes |  | The foundation model or system-defined inference profile that the inference profile will track metrics and costs for. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | An array of objects, each of which contains a tag and its value. For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html). |

Response (`CreateInferenceProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `inferenceProfileArn` | string | body | length 1..2048; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$` | The ARN of the inference profile that you created. |
| `status` | [InferenceProfileStatus](shapes-2.md#inferenceprofilestatus) | body |  | The status of the inference profile. `ACTIVE` means that the inference profile is ready to be used. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateMarketplaceModelEndpoint`

- Creates an endpoint for a model from Amazon Bedrock Marketplace. The endpoint is hosted by Amazon SageMaker.
- HTTP: `POST /marketplace-model/endpoints` (success 200)
- CLI: `aws bedrock create-marketplace-model-endpoint`
- boto3: `create_marketplace_model_endpoint` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateMarketplaceModelEndpoint`, `iam:PassRole`

Request (`CreateMarketplaceModelEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelSourceIdentifier` | string | body | yes | length ..2048; pattern `arn:aws:sagemaker:.*:hub-content/SageMakerPublicHub/Model/.*` | The ARN of the model from Amazon Bedrock Marketplace that you want to deploy to the endpoint. |
| `endpointConfig` | [EndpointConfig](shapes-3.md#endpointconfig) | body | yes |  | The configuration for the endpoint, including the number and type of instances to use. |
| `acceptEula` | boolean | body | no | model default `false` | Indicates whether you accept the end-user license agreement (EULA) for the model. Set to `true` to accept the EULA. |
| `endpointName` | string | body | yes | length 1..30 | The name of the endpoint. This name must be unique within your Amazon Web Services account and region. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is listed as not required because Amazon Web Services SDKs automatically generate it for you and set this parameter. If you're not using the Amazon Web Services SDK or the CLI, you must provide this token or the action will fail. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | An array of key-value pairs to apply to the underlying Amazon SageMaker endpoint. You can use these tags to organize and identify your Amazon Web Services resources. |

Response (`CreateMarketplaceModelEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `marketplaceModelEndpoint` | [MarketplaceModelEndpoint](shapes-3.md#marketplacemodelendpoint) | body |  | Details about the created endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateModelCopyJob`

- Copies a model to another region so that it can be used there. For more information, see [Copy models to be used in other regions](https://docs.aws.amazon.com/bedrock/latest/userguide/copy-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /model-copy-jobs` (success 201)
- CLI: `aws bedrock create-model-copy-job`
- boto3: `create_model_copy_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateModelCopyJob`, `bedrock:TagResource`
- Idempotent

Request (`CreateModelCopyJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceModelArn` | string | body | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the model to be copied. |
| `targetModelName` | string | body | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | A name for the copied model. |
| `modelKmsKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The ARN of the KMS key that you use to encrypt the model copy. |
| `targetModelTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to associate with the target model. For more information, see [Tag resources](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html). |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreateModelCopyJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-copy-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the model copy job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception)

### `CreateModelCustomizationJob`

- Creates a fine-tuning job to customize a base model.<br>You specify the base foundation model and the location of the training data. After the model-customization job completes successfully, your custom model resource will be ready to use. Amazon Bedrock returns validation loss metrics and output generations after the job completes.<br>For information on the format of training and validation data, see [Prepare the datasets](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-prepare.html).<br>Model-customization jobs are asynchronous and the completion time depends on the base model and the training/validation data size. To monitor a job, use the `GetModelCustomizationJob` operation to retrieve the job status.<br>For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /model-customization-jobs` (success 201)
- CLI: `aws bedrock create-model-customization-job`
- boto3: `create_model_customization_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateModelCustomizationJob`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateModelCustomizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | A name for the fine-tuning job. |
| `customModelName` | string | body | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | A name for the resulting custom model. |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of an IAM service role that Amazon Bedrock can assume to perform tasks on your behalf. For example, during model training, Amazon Bedrock needs your permission to read input data from an S3 bucket, write model artifacts to an S3 bucket. To pass this role to Amazon Bedrock, the caller of this API must have the `iam:PassRole` permission. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `baseModelIdentifier` | string | body | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$` | Name of the base model. |
| `customizationType` | [CustomizationType](shapes-1.md#customizationtype) | body | no |  | The customization type. |
| `customModelKmsKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The custom model is encrypted at rest using this key. |
| `jobTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to attach to the job. |
| `customModelTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to attach to the resulting custom model. |
| `trainingDataConfig` | [TrainingDataConfig](shapes-3.md#trainingdataconfig) | body | yes |  | Information about the training dataset. |
| `validationDataConfig` | [ValidationDataConfig](shapes-3.md#validationdataconfig) | body | no |  | Information about the validation dataset. |
| `outputDataConfig` | [OutputDataConfig](shapes-2.md#outputdataconfig) | body | yes |  | S3 location for the output data. |
| `hyperParameters` | map<string, string> | body | no |  | Parameters related to tuning the model. For details on the format for different models, see [Custom model hyperparameters](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models-hp.html). |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | body | no |  | The configuration of the Virtual Private Cloud (VPC) that contains the resources that you're using for this job. For more information, see [Protect your model customization jobs using a VPC](https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-model-customization.html). |
| `customizationConfig` | [CustomizationConfig](shapes-3.md#customizationconfig) | body | no |  | The customization configuration for the model customization job. |

Response (`CreateModelCustomizationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-customization-job/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}/[a-z0-9]{12}$` | Amazon Resource Name (ARN) of the fine tuning job |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateModelImportJob`

- Creates a model import job to import model that you have customized in other environments, such as Amazon SageMaker. For more information, see [Import a customized model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html)
- HTTP: `POST /model-import-jobs` (success 201)
- CLI: `aws bedrock create-model-import-job`
- boto3: `create_model_import_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateModelImportJob`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateModelImportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | The name of the import job. |
| `importedModelName` | string | body | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the imported model. |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the model import job. |
| `modelDataSource` | [ModelDataSource](shapes-3.md#modeldatasource) | body | yes |  | The data source for the imported model. |
| `jobTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to attach to this import job. |
| `importedModelTags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to attach to the imported model. |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | body | no |  | VPC configuration parameters for the private Virtual Private Cloud (VPC) that contains the resources you are using for the import job. |
| `importedModelKmsKeyId` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The imported model is encrypted at rest using this key. |

Response (`CreateModelImportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-import-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the model import job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateModelInvocationJob`

- Creates a batch inference job to invoke a model on multiple prompts. Format your data according to [Format your inference data](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-data) and upload it to an Amazon S3 bucket. For more information, see [Process multiple prompts with batch inference](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html).<br>The response returns a `jobArn` that you can use to stop or get details about the job.
- HTTP: `POST /model-invocation-job` (success 200)
- CLI: `aws bedrock create-model-invocation-job`
- boto3: `create_model_invocation_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateModelInvocationJob`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateModelInvocationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9]{1,63}(-*[a-zA-Z0-9\+\-\.]){0,63}$` | A name to give the batch inference job. |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the service role with permissions to carry out and manage batch inference. You can use the console to create a default service role or follow the steps at [Create a service role for batch inference](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-iam-sr.html). |
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]{1,256}(-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `modelId` | string | body | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-:]{1,63}/[a-z0-9]{12}$)\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$)\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$` | The unique identifier of the foundation model to use for the batch inference job. |
| `inputDataConfig` | [ModelInvocationJobInputDataConfig](shapes-3.md#modelinvocationjobinputdataconfig) | body | yes |  | Details about the location of the input to the batch inference job. |
| `outputDataConfig` | [ModelInvocationJobOutputDataConfig](shapes-2.md#modelinvocationjoboutputdataconfig) | body | yes |  | Details about the location of the output of the batch inference job. |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | body | no |  | The configuration of the Virtual Private Cloud (VPC) for the data in the batch inference job. For more information, see [Protect batch inference jobs using a VPC](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-vpc). |
| `timeoutDurationInHours` | integer | body | no | range 24..168 | The number of hours after which to force the batch inference job to time out. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Any tags to associate with the batch inference job. For more information, see [Tagging Amazon Bedrock resources](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html). |
| `modelInvocationType` | [ModelInvocationType](shapes-2.md#modelinvocationtype) | body | no | model default `"InvokeModel"` | The invocation endpoint for ModelInvocationJob |

Response (`CreateModelInvocationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-invocation-job/[a-z0-9]{12})$` | The Amazon Resource Name (ARN) of the batch inference job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateProject`

- Creates a project: a workload boundary within the account that inference requests can be associated with.
- HTTP: `POST /projects` (success 200)
- CLI: `aws bedrock create-project`
- boto3: `create_project` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateProject`, `bedrock:TagResource`

Request (`CreateProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..127; pattern `\S`; sensitive | The display name for the project. Project names do not have to be unique. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | The tags to associate with the project. |
| `dataRetention` | [ProjectDataRetention](shapes-2.md#projectdataretention) | body | no |  | The project's data-retention mode. If you omit this field, Amazon Bedrock sets the mode to `inherit`. The project then uses the account setting or the model default. |

Response (`CreateProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The project ID. The account's default project uses `default`; a named project's generated ID starts with `proj_`. |
| `arn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the project. |
| `name` | string | body | length 1..127; pattern `\S`; sensitive | The project's display name. Project names do not have to be unique. |
| `status` | [ProjectStatus](shapes-2.md#projectstatus) | body |  | The project's lifecycle status. |
| `createdAt` | timestamp | body |  | The time the project was created. |
| `archivedAt` | timestamp | body |  | The time the project was archived. |
| `dataRetention` | [ProjectDataRetention](shapes-2.md#projectdataretention) | body |  | The project's data retention setting. A mode of `inherit` defers to the account setting or model default. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreatePromptRouter`

- Creates a prompt router that manages the routing of requests between multiple foundation models based on the routing criteria.
- HTTP: `POST /prompt-routers` (success 200)
- CLI: `aws bedrock create-prompt-router`
- boto3: `create_prompt_router` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreatePromptRouter`, `bedrock:TagResource`
- Idempotent

Request (`CreatePromptRouterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier that you provide to ensure idempotency of your requests. If not specified, the Amazon Web Services SDK automatically generates one for you. |
| `promptRouterName` | string | body | yes | length 1..64; pattern `^([0-9a-zA-Z][ _-]?)+$` | The name of the prompt router. The name must be unique within your Amazon Web Services account in the current region. |
| `models` | list<[PromptRouterTargetModel](shapes-2.md#promptroutertargetmodel)> | body | yes |  | A list of foundation models that the prompt router can route requests to. At least one model must be specified. |
| `description` | string | body | no | length 1..200; pattern `^([0-9a-zA-Z:.][ _-]?)+$`; sensitive | An optional description of the prompt router to help identify its purpose. |
| `routingCriteria` | [RoutingCriteria](shapes-3.md#routingcriteria) | body | yes |  | The criteria, which is the response quality difference, used to determine how incoming requests are routed to different models. |
| `fallbackModel` | [PromptRouterTargetModel](shapes-2.md#promptroutertargetmodel) | body | yes |  | The default model to use when the routing criteria is not met. |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | An array of key-value pairs to apply to this resource as tags. You can use tags to categorize and manage your Amazon Web Services resources. |

Response (`CreatePromptRouterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `promptRouterArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:default-prompt-router/[a-zA-Z0-9-:.]+$` | The Amazon Resource Name (ARN) that uniquely identifies the prompt router. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateProvisionedModelThroughput`

- Creates dedicated throughput for a base or custom model with the model units and for the duration that you specify. For pricing details, see [Amazon Bedrock Pricing](http://aws.amazon.com/bedrock/pricing/). For more information, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /provisioned-model-throughput` (success 201)
- CLI: `aws bedrock create-provisioned-model-throughput`
- boto3: `create_provisioned_model_throughput` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CreateProvisionedModelThroughput`, `bedrock:TagResource`
- Idempotent

Request (`CreateProvisionedModelThroughputRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon S3 User Guide. |
| `modelUnits` | integer | body | yes | range 1.. | Number of model units to allocate. A model unit delivers a specific throughput level for the specified model. The throughput level of a model unit specifies the total number of input and output tokens that it can process and generate within a span of one minute. By default, your account has no model units for purchasing Provisioned Throughputs with commitment. You must first visit the [Amazon Web Services support center](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase) to request MUs.<br>For model unit quotas, see [Provisioned Throughput quotas](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html#prov-thru-quotas) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).<br>For more information about what an MU specifies, contact your Amazon Web Services account manager. |
| `provisionedModelName` | string | body | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name for this Provisioned Throughput. |
| `modelId` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+)$` | The Amazon Resource Name (ARN) or name of the model to associate with this Provisioned Throughput. For a list of models for which you can purchase Provisioned Throughput, see [Amazon Bedrock model IDs for purchasing Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#prov-throughput-models) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html). |
| `commitmentDuration` | [CommitmentDuration](shapes-1.md#commitmentduration) | body | no |  | The commitment duration requested for the Provisioned Throughput. Billing occurs hourly and is discounted for longer commitment terms. To request a no-commit Provisioned Throughput, omit this field.<br>Custom models support all levels of commitment. To see which base models support no commitment, see [Supported regions and models for Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/pt-supported.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) |
| `tags` | list<[Tag](shapes-3.md#tag)> | body | no | length 0..200 | Tags to associate with this Provisioned Throughput. |

Response (`CreateProvisionedModelThroughputResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `provisionedModelArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) for this Provisioned Throughput. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAccountDataRetentionStorage`

- Deletes your account's retention storage configuration for a model provider. Deleting an absent configuration succeeds. You do not need to participate in the program to delete the configuration. You can delete it even if your account is ineligible or its eligibility is revoked.
- HTTP: `DELETE /v1/data_retention/storage/{modelProvider}` (success 200)
- CLI: `aws bedrock delete-account-data-retention-storage`
- boto3: `delete_account_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:DeleteAccountDataRetentionStorage`
- Idempotent

Request (`DeleteAccountDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |

Response (`DeleteAccountDataRetentionStorageResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAutomatedReasoningPolicy`

- Deletes an Automated Reasoning policy or policy version. This operation is idempotent. If you delete a policy more than once, each call succeeds. Deleting a policy removes it permanently and cannot be undone.
- HTTP: `DELETE /automated-reasoning-policies/{policyArn}` (success 202)
- CLI: `aws bedrock delete-automated-reasoning-policy`
- boto3: `delete_automated_reasoning_policy` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteAutomatedReasoningPolicy`
- Idempotent

Request (`DeleteAutomatedReasoningPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy to delete. |
| `force` | boolean | query `force` | no | model default `false` | Specifies whether to force delete the automated reasoning policy even if it has active resources. When `false`, Amazon Bedrock validates if all artifacts have been deleted (e.g. policy version, test case, test result) for a policy before deletion. When `true`, Amazon Bedrock will delete the policy and all its artifacts without validation. Default is `false`. |

Response (`DeleteAutomatedReasoningPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAutomatedReasoningPolicyBuildWorkflow`

- Deletes an Automated Reasoning policy build workflow and its associated artifacts. This permanently removes the workflow history and any generated assets.
- HTTP: `DELETE /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}` (success 202)
- CLI: `aws bedrock delete-automated-reasoning-policy-build-workflow`
- boto3: `delete_automated_reasoning_policy_build_workflow` (client `bedrock`)
- IAM actions: `bedrock:DeleteAutomatedReasoningPolicyBuildWorkflow`
- Idempotent

Request (`DeleteAutomatedReasoningPolicyBuildWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want to delete. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow to delete. |
| `lastUpdatedAt` | timestamp | query `updatedAt` | yes |  | The timestamp when the build workflow was last updated. This is used for optimistic concurrency control to prevent accidental deletion of workflows that have been modified. |

Response (`DeleteAutomatedReasoningPolicyBuildWorkflowResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAutomatedReasoningPolicyTestCase`

- Deletes an Automated Reasoning policy test. This operation is idempotent; if you delete a test more than once, each call succeeds.
- HTTP: `DELETE /automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}` (success 202)
- CLI: `aws bedrock delete-automated-reasoning-policy-test-case`
- boto3: `delete_automated_reasoning_policy_test_case` (client `bedrock`)
- IAM actions: `bedrock:DeleteAutomatedReasoningPolicyTestCase`
- Idempotent

Request (`DeleteAutomatedReasoningPolicyTestCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test. |
| `testCaseId` | string | uri | yes | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the test to delete. |
| `lastUpdatedAt` | timestamp | query `updatedAt` | yes |  | The timestamp when the test was last updated. This is used as a concurrency token to prevent conflicting modifications. |

Response (`DeleteAutomatedReasoningPolicyTestCaseResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteCustomModel`

- Deletes a custom model that you created earlier. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `DELETE /custom-models/{modelIdentifier}` (success 200)
- CLI: `aws bedrock delete-custom-model`
- boto3: `delete_custom_model` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteCustomModel`
- Idempotent

Request (`DeleteCustomModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelIdentifier` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+)$` | Name of the model to delete. |

Response (`DeleteCustomModelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteCustomModelDeployment`

- Deletes a custom model deployment. This operation stops the deployment and removes it from your account. After deletion, the deployment ARN can no longer be used for inference requests.<br>The following actions are related to the `DeleteCustomModelDeployment` operation:<br>- [CreateCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateCustomModelDeployment.html)<br>- [GetCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetCustomModelDeployment.html)<br>- [ListCustomModelDeployments](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListCustomModelDeployments.html)
- HTTP: `DELETE /model-customization/custom-model-deployments/{customModelDeploymentIdentifier}` (success 200)
- CLI: `aws bedrock delete-custom-model-deployment`
- boto3: `delete_custom_model_deployment` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteCustomModelDeployment`
- Idempotent

Request (`DeleteCustomModelDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `customModelDeploymentIdentifier` | string | uri | yes | length 1..93; pattern `^(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|^([0-9a-zA-Z][_-]?){1,63}$` | The Amazon Resource Name (ARN) or name of the custom model deployment to delete. |

Response (`DeleteCustomModelDeploymentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteEnforcedGuardrailConfiguration`

- Deletes the account-level enforced guardrail configuration.
- HTTP: `DELETE /enforcedGuardrailsConfiguration/{configId}` (success 200)
- CLI: `aws bedrock delete-enforced-guardrail-configuration`
- boto3: `delete_enforced_guardrail_configuration` (client `bedrock`)
- IAM actions: `bedrock:DeleteEnforcedGuardrailConfiguration`
- Idempotent

Request (`DeleteEnforcedGuardrailConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configId` | string | uri | yes | pattern `^[a-z0-9]+$` | Unique ID for the account enforced configuration. |

Response (`DeleteEnforcedGuardrailConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteFoundationModelAgreement`

- Delete the model access agreement for the specified model.
- HTTP: `POST /delete-foundation-model-agreement` (success 202)
- CLI: `aws bedrock delete-foundation-model-agreement`
- boto3: `delete_foundation_model_agreement` (client `bedrock`)
- IAM actions: `bedrock:DeleteFoundationModelAgreement`

Request (`DeleteFoundationModelAgreementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | body | yes | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | Model Id of the model access to delete. |

Response (`DeleteFoundationModelAgreementResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteGuardrail`

- Deletes a guardrail.<br>- To delete a guardrail, only specify the ARN of the guardrail in the `guardrailIdentifier` field. If you delete a guardrail, all of its versions will be deleted.<br>- To delete a version of a guardrail, specify the ARN of the guardrail in the `guardrailIdentifier` field and the version in the `guardrailVersion` field.
- HTTP: `DELETE /guardrails/{guardrailIdentifier}` (success 202)
- CLI: `aws bedrock delete-guardrail`
- boto3: `delete_guardrail` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteGuardrail`
- Idempotent

Request (`DeleteGuardrailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `guardrailIdentifier` | string | uri | yes | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail. This can be an ID or the ARN. |
| `guardrailVersion` | string | query `guardrailVersion` | no | pattern `^[1-9][0-9]{0,7}$` | The version of the guardrail. |

Response (`DeleteGuardrailResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceInUseException`](shapes-3.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteImportedModel`

- Deletes a custom model that you imported earlier. For more information, see [Import a customized model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `DELETE /imported-models/{modelIdentifier}` (success 200)
- CLI: `aws bedrock delete-imported-model`
- boto3: `delete_imported_model` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteImportedModel`
- Idempotent

Request (`DeleteImportedModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelIdentifier` | string | uri | yes | length 1..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:imported-model/[a-z0-9]{12})\|(([0-9a-zA-Z][_-]?)+)$` | Name of the imported model to delete. |

Response (`DeleteImportedModelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteInferenceProfile`

- Deletes an application inference profile. For more information, see [Increase throughput and resilience with cross-region inference in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html). in the Amazon Bedrock User Guide.
- HTTP: `DELETE /inference-profiles/{inferenceProfileIdentifier}` (success 200)
- CLI: `aws bedrock delete-inference-profile`
- boto3: `delete_inference_profile` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteInferenceProfile`
- Idempotent

Request (`DeleteInferenceProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `inferenceProfileIdentifier` | string | uri | yes | length 1..2048; pattern `^(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|application-inference-profile)/)?[a-zA-Z0-9-:.]+$` | The Amazon Resource Name (ARN) or ID of the application inference profile to delete. |

Response (`DeleteInferenceProfileResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteMarketplaceModelEndpoint`

- Deletes an endpoint for a model from Amazon Bedrock Marketplace.
- HTTP: `DELETE /marketplace-model/endpoints/{endpointArn}` (success 200)
- CLI: `aws bedrock delete-marketplace-model-endpoint`
- boto3: `delete_marketplace_model_endpoint` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteMarketplaceModelEndpoint`
- Idempotent

Request (`DeleteMarketplaceModelEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `endpointArn` | string | uri | yes | length ..2048 | The Amazon Resource Name (ARN) of the endpoint you want to delete. |

Response (`DeleteMarketplaceModelEndpointResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteModelInvocationLoggingConfiguration`

- Delete the invocation logging.
- HTTP: `DELETE /logging/modelinvocations` (success 200)
- CLI: `aws bedrock delete-model-invocation-logging-configuration`
- boto3: `delete_model_invocation_logging_configuration` (client `bedrock`)
- IAM actions: `bedrock:DeleteModelInvocationLoggingConfiguration`
- Idempotent

Request (`DeleteModelInvocationLoggingConfigurationRequest`):

(no members)

Response (`DeleteModelInvocationLoggingConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception)

### `DeleteOrganizationDataRetentionStorage`

- Deletes the organization's retention storage configuration for a model provider. The caller must be the organization's management account or a delegated administrator. Deleting an absent configuration succeeds; no program participation is required to delete.
- HTTP: `DELETE /v1/data_retention/organization-storage/{modelProvider}` (success 200)
- CLI: `aws bedrock delete-organization-data-retention-storage`
- boto3: `delete_organization_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:DeleteOrganizationDataRetentionStorage`
- Idempotent

Request (`DeleteOrganizationDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |

Response (`DeleteOrganizationDataRetentionStorageResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteProjectDataRetentionStorage`

- Deletes a project's retention storage configuration for a model provider. Deleting an absent configuration on an active project succeeds. If the project does not exist or your account does not own it, the operation returns `ResourceNotFoundException`. For an archived project, the operation returns `ValidationException`. You can read the archived project's stored configuration until Amazon Bedrock purges the project. You do not need to participate in the program to delete the configuration.
- HTTP: `DELETE /v1/projects/{projectIdentifier}/data_retention/storage/{modelProvider}` (success 200)
- CLI: `aws bedrock delete-project-data-retention-storage`
- boto3: `delete_project_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:DeleteProjectDataRetentionStorage`
- Idempotent

Request (`DeleteProjectDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |

Response (`DeleteProjectDataRetentionStorageResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeletePromptRouter`

- Deletes a specified prompt router. This action cannot be undone.
- HTTP: `DELETE /prompt-routers/{promptRouterArn}` (success 200)
- CLI: `aws bedrock delete-prompt-router`
- boto3: `delete_prompt_router` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeletePromptRouter`
- Idempotent

Request (`DeletePromptRouterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `promptRouterArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:default-prompt-router/[a-zA-Z0-9-:.]+$` | The Amazon Resource Name (ARN) of the prompt router to delete. |

Response (`DeletePromptRouterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteProvisionedModelThroughput`

- Deletes a Provisioned Throughput. You can't delete a Provisioned Throughput before the commitment term is over. For more information, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `DELETE /provisioned-model-throughput/{provisionedModelId}` (success 200)
- CLI: `aws bedrock delete-provisioned-model-throughput`
- boto3: `delete_provisioned_model_throughput` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeleteProvisionedModelThroughput`
- Idempotent

Request (`DeleteProvisionedModelThroughputRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provisionedModelId` | string | uri | yes | pattern `^((([0-9a-zA-Z][_-]?)+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}))$` | The Amazon Resource Name (ARN) or name of the Provisioned Throughput. |

Response (`DeleteProvisionedModelThroughputResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteResourcePolicy`

- Deletes a previously created Bedrock resource policy.
- HTTP: `DELETE /resource-policy/{resourceArn}` (success 200)
- CLI: `aws bedrock delete-resource-policy`
- boto3: `delete_resource_policy` (client `bedrock`)
- IAM actions: `bedrock:DeleteResourcePolicy`, `bedrock:PutResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..255 | The ARN of the Bedrock resource to which this resource policy applies. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeregisterMarketplaceModelEndpoint`

- Deregisters an endpoint for a model from Amazon Bedrock Marketplace. This operation removes the endpoint's association with Amazon Bedrock but does not delete the underlying Amazon SageMaker endpoint.
- HTTP: `DELETE /marketplace-model/endpoints/{endpointArn}/registration` (success 200)
- CLI: `aws bedrock deregister-marketplace-model-endpoint`
- boto3: `deregister_marketplace_model_endpoint` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:DeregisterMarketplaceModelEndpoint`

Request (`DeregisterMarketplaceModelEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `endpointArn` | string | uri | yes | length ..2048 | The Amazon Resource Name (ARN) of the endpoint you want to deregister. |

Response (`DeregisterMarketplaceModelEndpointResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-3.md#serviceunavailableexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ExportAutomatedReasoningPolicyVersion`

- Exports the policy definition for an Automated Reasoning policy version. Returns the complete policy definition including rules, variables, and custom variable types in a structured format.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/export` (success 200)
- CLI: `aws bedrock export-automated-reasoning-policy-version`
- boto3: `export_automated_reasoning_policy_version` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ExportAutomatedReasoningPolicyVersion`
- Read-only

Request (`ExportAutomatedReasoningPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy to export. Can be either the unversioned ARN for the draft policy or a versioned ARN for a specific policy version. |

Response (`ExportAutomatedReasoningPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyDefinition` | [AutomatedReasoningPolicyDefinition](shapes-1.md#automatedreasoningpolicydefinition) | payload |  | The exported policy definition containing the formal logic rules, variables, and custom variable types. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAccountDataRetention`

- Returns the account-wide data retention mode for Amazon Bedrock.
- HTTP: `GET /data-retention` (success 200)
- CLI: `aws bedrock get-account-data-retention`
- boto3: `get_account_data_retention` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetAccountDataRetention`
- Read-only

Request (`GetAccountDataRetentionRequest`):

(no members)

Response (`GetAccountDataRetentionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mode` | [DataRetentionMode](shapes-1.md#dataretentionmode) | body |  | The data retention mode configured for the account. |
| `updatedAt` | timestamp | body |  | The time at which the data retention mode was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAccountDataRetentionStorage`

- Returns your account's stored retention storage configuration for a model provider. Amazon Bedrock determines whether the configuration applies when processing an inference request. Returns `ResourceNotFoundException` when no configuration exists.
- HTTP: `GET /v1/data_retention/storage/{modelProvider}` (success 200)
- CLI: `aws bedrock get-account-data-retention-storage`
- boto3: `get_account_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetAccountDataRetentionStorage`
- Read-only

Request (`GetAccountDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |

Response (`GetAccountDataRetentionStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scope` | [DataRetentionStorageScope](shapes-1.md#dataretentionstoragescope) | body |  | Scope addressed by the operation that returned this record. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | body |  | Model provider this configuration applies to. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body |  | Where this record delivers retained data. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body |  | The stored destination and key. Present only when storageDestination is customer_managed. |
| `updatedAt` | timestamp | body |  | Time the stored record last changed. |
| `kmsKeyStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the KMS key. Present only when storageDestination is customer_managed. |
| `s3BucketStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the bucket. Present only when storageDestination is customer_managed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAdvancedPromptOptimizationJob`

- Gets information about an advanced prompt optimization job.
- HTTP: `GET /advanced-prompt-optimization-jobs/{jobIdentifier}` (success 200)
- CLI: `aws bedrock get-advanced-prompt-optimization-job`
- boto3: `get_advanced_prompt_optimization_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetAdvancedPromptOptimizationJob`
- Read-only

Request (`GetAdvancedPromptOptimizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^((arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/)?[a-z0-9]{12})$` | The ARN or ID of the advanced prompt optimization job. |

Response (`GetAdvancedPromptOptimizationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the advanced prompt optimization job. |
| `jobName` | string | body | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9.+-]*$` | The name of the advanced prompt optimization job. |
| `jobDescription` | string | body | length 1..500 | The description of the advanced prompt optimization job. |
| `jobStatus` | [AdvancedPromptOptimizationJobStatus](shapes-1.md#advancedpromptoptimizationjobstatus) | body |  | The status of the advanced prompt optimization job. |
| `inputConfig` | [AdvancedPromptOptimizationInputConfig](shapes-1.md#advancedpromptoptimizationinputconfig) | body |  | The input data configuration for the optimization job. |
| `outputConfig` | [AdvancedPromptOptimizationOutputConfig](shapes-1.md#advancedpromptoptimizationoutputconfig) | body |  | The output data configuration for the optimization job. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the output data. |
| `creationTime` | timestamp | body |  | The time at which the advanced prompt optimization job was created. |
| `lastModifiedTime` | timestamp | body |  | The time at which the advanced prompt optimization job was last modified. |
| `failureMessage` | string | body | length ..2048 | If the job failed, a message describing the reason for the failure. |
| `modelConfigurations` | list<[ModelConfiguration](shapes-2.md#modelconfiguration)> | body | length 1..5 | The model configurations used in the optimization job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicy`

- Retrieves details about an Automated Reasoning policy or policy version. Returns information including the policy definition, metadata, and timestamps.
- HTTP: `GET /automated-reasoning-policies/{policyArn}` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy`
- boto3: `get_automated_reasoning_policy` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetAutomatedReasoningPolicy`
- Read-only

Request (`GetAutomatedReasoningPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy to retrieve. Can be either the unversioned ARN for the draft policy or an ARN for a specific policy version. |

Response (`GetAutomatedReasoningPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the policy. |
| `name` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The name of the policy. |
| `version` | string | body | length ..12; pattern `^([1-9][0-9]{0,11})$` | The version of the policy. |
| `policyId` | string | body | length 1..2048; pattern `^[a-z0-9]{12}$` | The unique identifier of the policy. |
| `description` | string | body | length ..1024; pattern `^[\s\S]+$`; sensitive | The description of the policy. |
| `definitionHash` | string | body | length 128..128; pattern `^[0-9a-z]{128}$` | The hash of the policy definition used as a concurrency token. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the automated reasoning policy and its associated artifacts. If a KMS key is not provided during the initial CreateAutomatedReasoningPolicyRequest, the kmsKeyArn won't be included in the GetAutomatedReasoningPolicyResponse. |
| `createdAt` | timestamp | body |  | The timestamp when the policy was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicyAnnotations`

- Retrieves the current annotations for an Automated Reasoning policy build workflow. Annotations contain corrections to the rules, variables and types to be applied to the policy.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy-annotations`
- boto3: `get_automated_reasoning_policy_annotations` (client `bedrock`)
- IAM actions: `bedrock:GetAutomatedReasoningPolicyAnnotations`
- Read-only

Request (`GetAutomatedReasoningPolicyAnnotationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to retrieve. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow whose annotations you want to retrieve. |

Response (`GetAutomatedReasoningPolicyAnnotationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `name` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The name of the Automated Reasoning policy. |
| `buildWorkflowId` | string | body | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow. |
| `annotations` | list<[AutomatedReasoningPolicyAnnotation](shapes-1.md#automatedreasoningpolicyannotation)> | body | length 0..10 | The current set of annotations containing rules, variables, and types extracted from the source documents. These can be modified before finalizing the policy. |
| `annotationSetHash` | string | body | length 128..128; pattern `^[0-9a-z]{128}$` | A hash value representing the current state of the annotations. This is used for optimistic concurrency control when updating annotations. |
| `updatedAt` | timestamp | body |  | The timestamp when the annotations were last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicyBuildWorkflow`

- Retrieves detailed information about an Automated Reasoning policy build workflow, including its status, configuration, and metadata.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy-build-workflow`
- boto3: `get_automated_reasoning_policy_build_workflow` (client `bedrock`)
- IAM actions: `bedrock:GetAutomatedReasoningPolicyBuildWorkflow`
- Read-only

Request (`GetAutomatedReasoningPolicyBuildWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want to retrieve. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow to retrieve. |

Response (`GetAutomatedReasoningPolicyBuildWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `buildWorkflowId` | string | body | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow. |
| `status` | [AutomatedReasoningPolicyBuildWorkflowStatus](shapes-1.md#automatedreasoningpolicybuildworkflowstatus) | body |  | The current status of the build workflow (e.g., RUNNING, COMPLETED, FAILED, CANCELLED). |
| `buildWorkflowType` | [AutomatedReasoningPolicyBuildWorkflowType](shapes-1.md#automatedreasoningpolicybuildworkflowtype) | body |  | The type of build workflow being executed (e.g., DOCUMENT_INGESTION, POLICY_REPAIR). |
| `documentName` | string | body | length ..256; sensitive | The name of the source document used in the build workflow. |
| `documentContentType` | [AutomatedReasoningPolicyBuildDocumentContentType](shapes-1.md#automatedreasoningpolicybuilddocumentcontenttype) | body |  | The content type of the source document (e.g., text/plain, application/pdf). |
| `documentDescription` | string | body | length ..4000; sensitive | A detailed description of the document's content and how it should be used in the policy generation process. |
| `createdAt` | timestamp | body |  | The timestamp when the build workflow was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the build workflow was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicyBuildWorkflowResultAssets`

- Retrieves the resulting assets from a completed Automated Reasoning policy build workflow, including build logs, quality reports, and generated policy artifacts.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/result-assets` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy-build-workflow-result-assets`
- boto3: `get_automated_reasoning_policy_build_workflow_result_assets` (client `bedrock`)
- IAM actions: `bedrock:GetAutomatedReasoningPolicyBuildWorkflowResultAssets`
- Read-only

Request (`GetAutomatedReasoningPolicyBuildWorkflowResultAssetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow assets you want to retrieve. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow whose result assets you want to retrieve. |
| `assetType` | [AutomatedReasoningPolicyBuildResultAssetType](shapes-1.md#automatedreasoningpolicybuildresultassettype) | query `assetType` | yes |  | The type of asset to retrieve (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION, GENERATED_TEST_CASES, POLICY_SCENARIOS, FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT). |
| `assetId` | string | query `assetId` | no | length ..36; pattern `^[0-9a-fA-F\-]+$` | The unique identifier of the specific asset to retrieve when multiple assets of the same type exist. This is required when retrieving SOURCE_DOCUMENT assets, as multiple source documents may have been used in the workflow. The asset ID can be obtained from the asset manifest. |

Response (`GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `buildWorkflowId` | string | body | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow. |
| `buildWorkflowAssets` | [AutomatedReasoningPolicyBuildResultAssets](shapes-1.md#automatedreasoningpolicybuildresultassets) | body |  | The requested build workflow asset. This is a union type that returns only one of the available asset types (logs, reports, or generated artifacts) based on the specific asset type requested in the API call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicyNextScenario`

- Retrieves the next test scenario for validating an Automated Reasoning policy. This is used during the interactive policy refinement process to test policy behavior.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/scenarios` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy-next-scenario`
- boto3: `get_automated_reasoning_policy_next_scenario` (client `bedrock`)
- IAM actions: `bedrock:GetAutomatedReasoningPolicyNextScenario`
- Read-only

Request (`GetAutomatedReasoningPolicyNextScenarioRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy for which you want to get the next test scenario. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow associated with the test scenarios. |

Response (`GetAutomatedReasoningPolicyNextScenarioResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `scenario` | [AutomatedReasoningPolicyScenario](shapes-1.md#automatedreasoningpolicyscenario) | body |  | The next test scenario to validate, including the test expression and expected results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicyTestCase`

- Retrieves details about a specific Automated Reasoning policy test.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy-test-case`
- boto3: `get_automated_reasoning_policy_test_case` (client `bedrock`)
- IAM actions: `bedrock:GetAutomatedReasoningPolicyTestCase`
- Read-only

Request (`GetAutomatedReasoningPolicyTestCaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test. |
| `testCaseId` | string | uri | yes | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the test to retrieve. |

Response (`GetAutomatedReasoningPolicyTestCaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the policy that contains the test. |
| `testCase` | [AutomatedReasoningPolicyTestCase](shapes-1.md#automatedreasoningpolicytestcase) | body |  | The test details including the content, query, expected result, and metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAutomatedReasoningPolicyTestResult`

- Retrieves the test result for a specific Automated Reasoning policy test. Returns detailed validation findings and execution status.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-cases/{testCaseId}/test-results` (success 200)
- CLI: `aws bedrock get-automated-reasoning-policy-test-result`
- boto3: `get_automated_reasoning_policy_test_result` (client `bedrock`)
- IAM actions: `bedrock:GetAutomatedReasoningPolicyTestResult`
- Read-only

Request (`GetAutomatedReasoningPolicyTestResultRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The build workflow identifier. The build workflow must display a `COMPLETED` status to get results. |
| `testCaseId` | string | uri | yes | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the test for which to retrieve results. |

Response (`GetAutomatedReasoningPolicyTestResultResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testResult` | [AutomatedReasoningPolicyTestResult](shapes-1.md#automatedreasoningpolicytestresult) | body |  | The test result containing validation findings, execution status, and detailed analysis. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock/2023-04-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
