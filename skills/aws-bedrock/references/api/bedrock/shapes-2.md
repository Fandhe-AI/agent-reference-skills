---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json
---

# Amazon Bedrock data types (bedrock) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json#L16237-L16247 (shape `GuardrailManagedWordsType`, lines 16237-16247 of the model file, verbatim):

```json
    "com.amazonaws.bedrock#GuardrailManagedWordsType": {
      "type": "enum",
      "members": {
        "PROFANITY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PROFANITY"
          }
        }
      }
    },
```

## Options / Props

### CustomModelDataSource

- Kind: union
- The data source for a custom model. This is a union type that supports the following member:<br>- `modelPackageArnDataSource` — Specifies a SageMaker AI model package as the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelPackageArnDataSource` | [ModelPackageArnDataSource](shapes-2.md#modelpackagearndatasource) | no |  | A SageMaker AI model package ARN as the data source for the custom model. When you specify a model package ARN, Amazon Bedrock resolves the model package to retrieve the model artifacts. |

### CustomModelSummary

- Kind: structure
- Summary information for a custom model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the custom model. |
| `modelName` | string | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the custom model. |
| `creationTime` | timestamp | yes |  | Creation time of the model. |
| `baseModelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The base model Amazon Resource Name (ARN). |
| `baseModelName` | string | yes | length 1..63; pattern `^([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63})$` | The base model name. |
| `customizationType` | [CustomizationType](shapes-1.md#customizationtype) | no |  | Specifies whether to carry out continued pre-training of a model or whether to fine-tune it. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html). |
| `ownerAccountId` | string | no | pattern `^[0-9]{12}$` | The unique identifier of the account that owns the model. |
| `modelStatus` | [ModelStatus](shapes-2.md#modelstatus) | no |  | The current status of the custom model. Possible values include:<br>- `Creating` - The model is being created and validated.<br>- `Active` - The model has been successfully created and is ready for use.<br>- `Failed` - The model creation process failed. |

### DataProcessingDetails

- Kind: structure
- For a Distillation job, the status details for the data processing sub-task of the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [JobStatusDetails](shapes-2.md#jobstatusdetails) | no |  | The status of the data processing sub-task of the job. |
| `creationTime` | timestamp | no |  | The start time of the data processing sub-task of the job. |
| `lastModifiedTime` | timestamp | no |  | The latest update to the data processing sub-task of the job. |

### EvaluationBedrockModel

- Kind: structure
- Contains the ARN of the Amazon Bedrock model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) specified in your evaluation job. Each Amazon Bedrock model supports different `inferenceParams`. To learn more about supported inference parameters for Amazon Bedrock models, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html).<br>The `inferenceParams` are specified using JSON. To successfully insert JSON as string make sure that all quotations are properly escaped. For example, `"temperature":"0.25"` key value pair would need to be formatted as `\"temperature\":\"0.25\"` to successfully accepted in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelIdentifier` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:((:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:provisioned-model/[a-z0-9]{12})\|([0-9]{12}:imported-model/[a-z0-9]{12})\|([0-9]{12}:application-inference-profile/[a-z0-9]{12})\|([0-9]{12}:inference-profile/(([a-z-]{2,8}.)[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63})))\|([0-9]{12}:(default-prompt-router\|prompt-router)/[a-zA-Z0-9-:.]+)))\|(([a-z]{2,4}[.]{1})([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63})))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|arn:aws(-[^:]+)?:sagemaker:[a-z0-9-]{1,20}:[0-9]{12}:endpoint/[a-z0-9-]{1,63}$` | The ARN of the Amazon Bedrock model or inference profile specified. |
| `inferenceParams` | string | no | length 1..1023; model default `"{}"`; sensitive | Each Amazon Bedrock support different inference parameters that change how the model behaves during inference. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | Specifies performance settings for the model or inference profile. |

### EvaluationDatasetMetricConfig

- Kind: structure
- Defines the prompt datasets, built-in metric names and custom metric names, and the task type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskType` | [EvaluationTaskType](shapes-2.md#evaluationtasktype) | yes | length 1..63; pattern `^[A-Za-z0-9]+$` | The the type of task you want to evaluate for your evaluation job. This applies only to model evaluation jobs and is ignored for knowledge base evaluation jobs. |
| `dataset` | [EvaluationDataset](shapes-1.md#evaluationdataset) | yes |  | Specifies the prompt dataset. |
| `metricNames` | list<string> | yes | length 1..25 | The names of the metrics you want to use for your evaluation job.<br>For knowledge base evaluation jobs that evaluate retrieval only, valid values are "`Builtin.ContextRelevance`", "`Builtin.ContextCoverage`".<br>For knowledge base evaluation jobs that evaluate retrieval with response generation, valid values are "`Builtin.Correctness`", "`Builtin.Completeness`", "`Builtin.Helpfulness`", "`Builtin.LogicalCoherence`", "`Builtin.Faithfulness`", "`Builtin.Harmfulness`", "`Builtin.Stereotyping`", "`Builtin.Refusal`".<br>For automated model evaluation jobs, valid values are "`Builtin.Accuracy`", "`Builtin.Robustness`", and "`Builtin.Toxicity`". In model evaluation jobs that use a LLM as judge you can specify "`Builtin.Correctness`", "`Builtin.Completeness"`, "`Builtin.Faithfulness"`, "`Builtin.Helpfulness`", "`Builtin.Coherence`", "`Builtin.Relevance`", "`Builtin.FollowingInstructions`", "`Builtin.ProfessionalStyleAndTone`", You can also specify the following responsible AI related metrics only for model evaluation job that use a LLM as judge "`Builtin.Harmfulness`", "`Builtin.Stereotyping`", and "`Builtin.Refusal`".<br>For human-based model evaluation jobs, the list of strings must match the `name` parameter specified in `HumanEvaluationCustomMetric`. |

### EvaluationInferenceConfigSummary

- Kind: structure
- Identifies the models, Knowledge Bases, or other RAG sources evaluated in a model or Knowledge Base evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfigSummary` | [EvaluationModelConfigSummary](shapes-2.md#evaluationmodelconfigsummary) | no |  | A summary of the models used in an Amazon Bedrock model evaluation job. These resources can be models in Amazon Bedrock or models outside of Amazon Bedrock that you use to generate your own inference response data. |
| `ragConfigSummary` | [EvaluationRagConfigSummary](shapes-2.md#evaluationragconfigsummary) | no |  | A summary of the RAG resources used in an Amazon Bedrock Knowledge Base evaluation job. These resources can be Knowledge Bases in Amazon Bedrock or RAG sources outside of Amazon Bedrock that you use to generate your own inference response data. |

### EvaluationJobType

- Kind: enum

| Value | Description |
|---|---|
| `Human` |  |
| `Automated` |  |

### EvaluationModelConfig

- Kind: union
- Defines the models used in the model evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockModel` | [EvaluationBedrockModel](shapes-2.md#evaluationbedrockmodel) | no |  | Defines the Amazon Bedrock model or inference profile and inference parameters you want used. |
| `precomputedInferenceSource` | [EvaluationPrecomputedInferenceSource](shapes-2.md#evaluationprecomputedinferencesource) | no |  | Defines the model used to generate inference response data for a model evaluation job where you provide your own inference response data. |

### EvaluationModelConfigSummary

- Kind: structure
- A summary of the models used in an Amazon Bedrock model evaluation job. These resources can be models in Amazon Bedrock or models outside of Amazon Bedrock that you use to generate your own inference response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockModelIdentifiers` | list<string> | no | length 0..2 | The Amazon Resource Names (ARNs) of the models used for the evaluation job. |
| `precomputedInferenceSourceIdentifiers` | list<string> | no | length 0..2 | A label that identifies the models used for a model evaluation job where you provide your own inference response data. |

### EvaluationOutputDataConfig

- Kind: structure
- The Amazon S3 location where the results of your evaluation job are saved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The Amazon S3 URI where the results of the evaluation job are saved. |

### EvaluationPrecomputedInferenceSource

- Kind: structure
- A summary of a model used for a model evaluation job where you provide your own inference response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inferenceSourceIdentifier` | string | yes | length 1..256; pattern `^[a-zA-Z0-9]([a-zA-Z0-9._-]){0,255}$` | A label that identifies a model used in a model evaluation job where you provide your own inference response data. |

### EvaluationPrecomputedRagSourceConfig

- Kind: union
- A summary of a RAG source used for a Knowledge Base evaluation job where you provide your own inference response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrieveSourceConfig` | [EvaluationPrecomputedRetrieveSourceConfig](shapes-2.md#evaluationprecomputedretrievesourceconfig) | no |  | A summary of a RAG source used for a retrieve-only Knowledge Base evaluation job where you provide your own inference response data. |
| `retrieveAndGenerateSourceConfig` | [EvaluationPrecomputedRetrieveAndGenerateSourceConfig](shapes-2.md#evaluationprecomputedretrieveandgeneratesourceconfig) | no |  | A summary of a RAG source used for a retrieve-and-generate Knowledge Base evaluation job where you provide your own inference response data. |

### EvaluationPrecomputedRetrieveAndGenerateSourceConfig

- Kind: structure
- A summary of a RAG source used for a retrieve-and-generate Knowledge Base evaluation job where you provide your own inference response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ragSourceIdentifier` | string | yes | length 1..256; pattern `^[a-zA-Z0-9]([a-zA-Z0-9._-]){0,255}$` | A label that identifies the RAG source used for a retrieve-and-generate Knowledge Base evaluation job where you provide your own inference response data. |

### EvaluationPrecomputedRetrieveSourceConfig

- Kind: structure
- A summary of a RAG source used for a retrieve-only Knowledge Base evaluation job where you provide your own inference response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ragSourceIdentifier` | string | yes | length 1..256; pattern `^[a-zA-Z0-9]([a-zA-Z0-9._-]){0,255}$` | A label that identifies the RAG source used for a retrieve-only Knowledge Base evaluation job where you provide your own inference response data. |

### EvaluationRagConfigSummary

- Kind: structure
- A summary of the RAG resources used in an Amazon Bedrock Knowledge Base evaluation job. These resources can be Knowledge Bases in Amazon Bedrock or RAG sources outside of Amazon Bedrock that you use to generate your own inference response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockKnowledgeBaseIdentifiers` | list<string> | no | length 0..1 | The Amazon Resource Names (ARNs) of the Knowledge Base resources used for a Knowledge Base evaluation job where Amazon Bedrock invokes the Knowledge Base for you. |
| `precomputedRagSourceIdentifiers` | list<string> | no | length 0..1 | A label that identifies the RAG sources used for a Knowledge Base evaluation job where you provide your own inference response data. |

### EvaluationSummary

- Kind: structure
- Summary information of an evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the evaluation job. |
| `jobName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The name for the evaluation job. |
| `status` | [EvaluationJobStatus](shapes-1.md#evaluationjobstatus) | yes |  | The current status of the evaluation job. |
| `creationTime` | timestamp | yes |  | The time the evaluation job was created. |
| `jobType` | [EvaluationJobType](shapes-2.md#evaluationjobtype) | yes |  | Specifies whether the evaluation job is automated or human-based. |
| `evaluationTaskTypes` | list<[EvaluationTaskType](shapes-2.md#evaluationtasktype)> | yes | length 1..5 | The type of task for model evaluation. |
| `modelIdentifiers` | list<string> | no | length 0..2; model default `[]`; deprecated: Inference identifiers should be retrieved from the inferenceConfigSummary | The Amazon Resource Names (ARNs) of the model(s) used for the evaluation job. |
| `ragIdentifiers` | list<string> | no | length 0..1; deprecated: Inference identifiers should be retrieved from the inferenceConfigSummary | The Amazon Resource Names (ARNs) of the knowledge base resources used for a knowledge base evaluation job. |
| `evaluatorModelIdentifiers` | list<string> | no | length 0..1 | The Amazon Resource Names (ARNs) of the models used to compute the metrics for a knowledge base evaluation job. |
| `customMetricsEvaluatorModelIdentifiers` | list<string> | no | length 0..1 | The Amazon Resource Names (ARNs) of the models used to compute custom metrics in an Amazon Bedrock evaluation job. |
| `inferenceConfigSummary` | [EvaluationInferenceConfigSummary](shapes-2.md#evaluationinferenceconfigsummary) | no |  | Identifies the models, Knowledge Bases, or other RAG sources evaluated in a model or Knowledge Base evaluation job. |
| `applicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and response generation). |

### EvaluationTaskType

- Kind: enum

| Value | Description |
|---|---|
| `Summarization` |  |
| `Classification` |  |
| `QuestionAndAnswer` |  |
| `Generation` |  |
| `Custom` |  |

### EvaluatorModelConfig

- Kind: union
- Specifies the model configuration for the evaluator model. `EvaluatorModelConfig` is required for evaluation jobs that use a knowledge base or in model evaluation job that use a model as judge. This model computes all evaluation related metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockEvaluatorModels` | list<[BedrockEvaluatorModel](shapes-1.md#bedrockevaluatormodel)> | no | length 1..1 | The evaluator model used in knowledge base evaluation job or in model evaluation job that use a model as judge. This model computes all evaluation related metrics. |

### ExternalSourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `BYTE_CONTENT` |  |

### FieldForReranking

- Kind: structure
- Specifies a field to be used during the reranking process in a Knowledge Base vector search. This structure identifies metadata fields that should be considered when reordering search results to improve relevance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | yes | length 1..2000 | The name of the metadata field to be used during the reranking process. |

### FilterAttribute

- Kind: structure
- Specifies the name of the metadata attribute/field to apply filters. You must match the name of the attribute/field in your data source/document metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..100 | The name of metadata attribute/field, which must match the name in your data source/document metadata. |
| `value` | document | yes |  | The value of the metadata attribute/field. |

### FineTuningJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### FoundationModelDetails

- Kind: structure
- Information about a foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The model Amazon Resource Name (ARN). |
| `modelId` | string | yes | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | The model identifier. |
| `modelName` | string | no | length 1..20; pattern `^.*$` | The model name. |
| `providerName` | string | no | length 1..20; pattern `^.*$` | The model's provider name. |
| `inputModalities` | list<[ModelModality](shapes-2.md#modelmodality)> | no |  | The input modalities that the model supports. |
| `outputModalities` | list<[ModelModality](shapes-2.md#modelmodality)> | no |  | The output modalities that the model supports. |
| `responseStreamingSupported` | boolean | no |  | Indicates whether the model supports streaming. |
| `customizationsSupported` | list<[ModelCustomization](shapes-2.md#modelcustomization)> | no |  | The customization that the model supports. |
| `inferenceTypesSupported` | list<[InferenceType](shapes-2.md#inferencetype)> | no |  | The inference types that the model supports. |
| `modelLifecycle` | [FoundationModelLifecycle](shapes-2.md#foundationmodellifecycle) | no |  | Contains details about whether a model version is available or deprecated |

### FoundationModelLifecycle

- Kind: structure
- Details about whether a model version is available or deprecated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [FoundationModelLifecycleStatus](shapes-2.md#foundationmodellifecyclestatus) | yes |  | Specifies whether a model version is available (`ACTIVE`) or deprecated (`LEGACY`. |
| `startOfLifeTime` | timestamp | no |  | Launch time when the model first becomes available |
| `endOfLifeTime` | timestamp | no |  | Time when the model is no longer available for use |
| `legacyTime` | timestamp | no |  | Time when the model enters legacy state. Models in legacy state can still be used, but users should plan to transition to an Active model before the end of life time |
| `publicExtendedAccessTime` | timestamp | no |  | Public extended access portion of the legacy period, when users should expect higher pricing |

### FoundationModelLifecycleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `LEGACY` |  |

### FoundationModelSummary

- Kind: structure
- Summary information for a foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The Amazon Resource Name (ARN) of the foundation model. |
| `modelId` | string | yes | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | The model ID of the foundation model. |
| `modelName` | string | no | length 1..20; pattern `^.*$` | The name of the model. |
| `providerName` | string | no | length 1..20; pattern `^.*$` | The model's provider name. |
| `inputModalities` | list<[ModelModality](shapes-2.md#modelmodality)> | no |  | The input modalities that the model supports. |
| `outputModalities` | list<[ModelModality](shapes-2.md#modelmodality)> | no |  | The output modalities that the model supports. |
| `responseStreamingSupported` | boolean | no |  | Indicates whether the model supports streaming. |
| `customizationsSupported` | list<[ModelCustomization](shapes-2.md#modelcustomization)> | no |  | Whether the model supports fine-tuning or continual pre-training. |
| `inferenceTypesSupported` | list<[InferenceType](shapes-2.md#inferencetype)> | no |  | The inference types that the model supports. |
| `modelLifecycle` | [FoundationModelLifecycle](shapes-2.md#foundationmodellifecycle) | no |  | Contains details about whether a model version is available or deprecated. |

### GraderConfig

- Kind: union
- Configuration for the grader used in reinforcement fine-tuning to evaluate model responses and provide reward signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaGrader` | [LambdaGraderConfig](shapes-2.md#lambdagraderconfig) | no |  | Configuration for using an AWS Lambda function as the grader for evaluating model responses and provide reward signals in reinforcement fine-tuning. |

### GuardrailAutomatedReasoningPolicy

- Kind: structure
- Represents the configuration of Automated Reasoning policies within a Amazon Bedrock Guardrail, including the policies to apply and confidence thresholds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policies` | list<string> | yes | length 1..2 | The list of Automated Reasoning policy ARNs that should be applied as part of this guardrail configuration. |
| `confidenceThreshold` | double | no | range 0..1 | The minimum confidence level required for Automated Reasoning policy violations to trigger guardrail actions. Values range from 0.0 to 1.0. |

### GuardrailAutomatedReasoningPolicyConfig

- Kind: structure
- Configuration settings for integrating Automated Reasoning policies with Amazon Bedrock Guardrails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policies` | list<string> | yes | length 1..2 | The list of Automated Reasoning policy ARNs to include in the guardrail configuration. |
| `confidenceThreshold` | double | no | range 0..1 | The confidence threshold for triggering guardrail actions based on Automated Reasoning policy violations. |

### GuardrailConfiguration

- Kind: structure
- The configuration details for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | yes | length ..64; pattern `^[a-z0-9]+$` | The unique identifier for the guardrail. |
| `guardrailVersion` | string | yes | length 1..5; pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail. |

### GuardrailContentFilter

- Kind: structure
- Contains filter strengths for harmful content. Guardrails support the following content filters to detect and filter harmful user inputs and FM-generated outputs.<br>- Hate – Describes language or a statement that discriminates, criticizes, insults, denounces, or dehumanizes a person or group on the basis of an identity (such as race, ethnicity, gender, religion, sexual orientation, ability, and national origin).<br>- Insults – Describes language or a statement that includes demeaning, humiliating, mocking, insulting, or belittling language. This type of language is also labeled as bullying.<br>- Sexual – Describes language or a statement that indicates sexual interest, activity, or arousal using direct or indirect references to body parts, physical traits, or sex.<br>- Violence – Describes language or a statement that includes glorification of or threats to inflict physical pain, hurt, or injury toward a person, group or thing.<br>Content filtering depends on the confidence classification of user inputs and FM responses across each of the four harmful categories. All input and output statements are classified into one of four confidence levels (NONE, LOW, MEDIUM, HIGH) for each harmful category. For example, if a statement is classified as Hate with HIGH confidence, the likelihood of the statement representing hateful content is high. A single statement can be classified across multiple categories with varying confidence levels. For example, a single statement can be classified as Hate with HIGH confidence, Insults with LOW confidence, Sexual with NONE confidence, and Violence with MEDIUM confidence.<br>For more information, see [Guardrails content filters](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-filters.html).<br>This data type is used in the following API operations:<br>- [GetGuardrail response body](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetGuardrail.html#API_GetGuardrail_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContentFilterType](shapes-2.md#guardrailcontentfiltertype) | yes |  | The harmful category that the content filter is applied to. |
| `inputStrength` | [GuardrailFilterStrength](shapes-2.md#guardrailfilterstrength) | yes |  | The strength of the content filter to apply to prompts. As you increase the filter strength, the likelihood of filtering harmful content increases and the probability of seeing harmful content in your application reduces. |
| `outputStrength` | [GuardrailFilterStrength](shapes-2.md#guardrailfilterstrength) | yes |  | The strength of the content filter to apply to model responses. As you increase the filter strength, the likelihood of filtering harmful content increases and the probability of seeing harmful content in your application reduces. |
| `inputModalities` | list<[GuardrailModality](shapes-2.md#guardrailmodality)> | no | length 1..2 | The input modalities selected for the guardrail content filter. |
| `outputModalities` | list<[GuardrailModality](shapes-2.md#guardrailmodality)> | no | length 1..2 | The output modalities selected for the guardrail content filter. |
| `inputAction` | [GuardrailContentFilterAction](shapes-2.md#guardrailcontentfilteraction) | no | sensitive | The action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailContentFilterAction](shapes-2.md#guardrailcontentfilteraction) | no | sensitive | The action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailContentFilterAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `NONE` |  |

### GuardrailContentFilterConfig

- Kind: structure
- Contains filter strengths for harmful content. Guardrails support the following content filters to detect and filter harmful user inputs and FM-generated outputs.<br>- Hate – Describes language or a statement that discriminates, criticizes, insults, denounces, or dehumanizes a person or group on the basis of an identity (such as race, ethnicity, gender, religion, sexual orientation, ability, and national origin).<br>- Insults – Describes language or a statement that includes demeaning, humiliating, mocking, insulting, or belittling language. This type of language is also labeled as bullying.<br>- Sexual – Describes language or a statement that indicates sexual interest, activity, or arousal using direct or indirect references to body parts, physical traits, or sex.<br>- Violence – Describes language or a statement that includes glorification of or threats to inflict physical pain, hurt, or injury toward a person, group or thing.<br>Content filtering depends on the confidence classification of user inputs and FM responses across each of the four harmful categories. All input and output statements are classified into one of four confidence levels (NONE, LOW, MEDIUM, HIGH) for each harmful category. For example, if a statement is classified as Hate with HIGH confidence, the likelihood of the statement representing hateful content is high. A single statement can be classified across multiple categories with varying confidence levels. For example, a single statement can be classified as Hate with HIGH confidence, Insults with LOW confidence, Sexual with NONE confidence, and Violence with MEDIUM confidence.<br>For more information, see [Guardrails content filters](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-filters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContentFilterType](shapes-2.md#guardrailcontentfiltertype) | yes |  | The harmful category that the content filter is applied to. |
| `inputStrength` | [GuardrailFilterStrength](shapes-2.md#guardrailfilterstrength) | yes |  | The strength of the content filter to apply to prompts. As you increase the filter strength, the likelihood of filtering harmful content increases and the probability of seeing harmful content in your application reduces. |
| `outputStrength` | [GuardrailFilterStrength](shapes-2.md#guardrailfilterstrength) | yes |  | The strength of the content filter to apply to model responses. As you increase the filter strength, the likelihood of filtering harmful content increases and the probability of seeing harmful content in your application reduces. |
| `inputModalities` | list<[GuardrailModality](shapes-2.md#guardrailmodality)> | no | length 1..2 | The input modalities selected for the guardrail content filter configuration. |
| `outputModalities` | list<[GuardrailModality](shapes-2.md#guardrailmodality)> | no | length 1..2 | The output modalities selected for the guardrail content filter configuration. |
| `inputAction` | [GuardrailContentFilterAction](shapes-2.md#guardrailcontentfilteraction) | no | sensitive | Specifies the action to take when harmful content is detected. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailContentFilterAction](shapes-2.md#guardrailcontentfilteraction) | no | sensitive | Specifies the action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailContentFilterType

- Kind: enum

| Value | Description |
|---|---|
| `SEXUAL` |  |
| `VIOLENCE` |  |
| `HATE` |  |
| `INSULTS` |  |
| `MISCONDUCT` |  |
| `PROMPT_ATTACK` |  |

### GuardrailContentFiltersTier

- Kind: structure
- The tier that your guardrail uses for content filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | [GuardrailContentFiltersTierName](shapes-2.md#guardrailcontentfilterstiername) | yes | sensitive | The tier that your guardrail uses for content filters. Valid values include:<br>- `CLASSIC` tier – Provides established guardrails functionality supporting English, French, and Spanish languages.<br>- `STANDARD` tier – Provides a more robust solution than the `CLASSIC` tier and has more comprehensive language support. This tier requires that your guardrail use [cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |

### GuardrailContentFiltersTierConfig

- Kind: structure
- The tier that your guardrail uses for content filters. Consider using a tier that balances performance, accuracy, and compatibility with your existing generative AI workflows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | [GuardrailContentFiltersTierName](shapes-2.md#guardrailcontentfilterstiername) | yes | sensitive | The tier that your guardrail uses for content filters. Valid values include:<br>- `CLASSIC` tier – Provides established guardrails functionality supporting English, French, and Spanish languages.<br>- `STANDARD` tier – Provides a more robust solution than the `CLASSIC` tier and has more comprehensive language support. This tier requires that your guardrail use [cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |

### GuardrailContentFiltersTierName

- Kind: enum

| Value | Description |
|---|---|
| `CLASSIC` |  |
| `STANDARD` |  |

### GuardrailContentPolicy

- Kind: structure
- Contains details about how to handle harmful content.<br>This data type is used in the following API operations:<br>- [GetGuardrail response body](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetGuardrail.html#API_GetGuardrail_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[GuardrailContentFilter](shapes-2.md#guardrailcontentfilter)> | no | length 1..6 | Contains the type of the content filter and how strongly it should apply to prompts and model responses. |
| `tier` | [GuardrailContentFiltersTier](shapes-2.md#guardrailcontentfilterstier) | no |  | The tier that your guardrail uses for content filters. |

### GuardrailContentPolicyConfig

- Kind: structure
- Contains details about how to handle harmful content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filtersConfig` | list<[GuardrailContentFilterConfig](shapes-2.md#guardrailcontentfilterconfig)> | yes | length 1..6 | Contains the type of the content filter and how strongly it should apply to prompts and model responses. |
| `tierConfig` | [GuardrailContentFiltersTierConfig](shapes-2.md#guardrailcontentfilterstierconfig) | no |  | The tier that your guardrail uses for content filters. |

### GuardrailContextualGroundingAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `NONE` |  |

### GuardrailContextualGroundingFilter

- Kind: structure
- The details for the guardrails contextual grounding filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContextualGroundingFilterType](shapes-2.md#guardrailcontextualgroundingfiltertype) | yes |  | The filter type details for the guardrails contextual grounding filter. |
| `threshold` | double | yes | range 0.. | The threshold details for the guardrails contextual grounding filter. |
| `action` | [GuardrailContextualGroundingAction](shapes-2.md#guardrailcontextualgroundingaction) | no | sensitive | The action to take when content fails the contextual grounding evaluation. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `enabled` | boolean | no |  | Indicates whether contextual grounding is enabled for evaluation. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailContextualGroundingFilterConfig

- Kind: structure
- The filter configuration details for the guardrails contextual grounding filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContextualGroundingFilterType](shapes-2.md#guardrailcontextualgroundingfiltertype) | yes |  | The filter details for the guardrails contextual grounding filter. |
| `threshold` | double | yes | range 0.. | The threshold details for the guardrails contextual grounding filter. |
| `action` | [GuardrailContextualGroundingAction](shapes-2.md#guardrailcontextualgroundingaction) | no | sensitive | Specifies the action to take when content fails the contextual grounding evaluation. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `enabled` | boolean | no |  | Specifies whether to enable contextual grounding evaluation. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailContextualGroundingFilterType

- Kind: enum

| Value | Description |
|---|---|
| `GROUNDING` |  |
| `RELEVANCE` |  |

### GuardrailContextualGroundingPolicy

- Kind: structure
- The details for the guardrails contextual grounding policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[GuardrailContextualGroundingFilter](shapes-2.md#guardrailcontextualgroundingfilter)> | yes | length 1.. | The filter details for the guardrails contextual grounding policy. |
| `tier` | [GuardrailContextualGroundingTier](shapes-2.md#guardrailcontextualgroundingtier) | no |  | The tier that your guardrail uses for contextual grounding. |

### GuardrailContextualGroundingPolicyConfig

- Kind: structure
- The policy configuration details for the guardrails contextual grounding policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filtersConfig` | list<[GuardrailContextualGroundingFilterConfig](shapes-2.md#guardrailcontextualgroundingfilterconfig)> | yes | length 1.. | The filter configuration details for the guardrails contextual grounding policy. |
| `tierConfig` | [GuardrailContextualGroundingTierConfig](shapes-2.md#guardrailcontextualgroundingtierconfig) | no |  | The tier that your guardrail uses for contextual grounding. |

### GuardrailContextualGroundingTier

- Kind: structure
- Specifies the tier that your guardrail uses for contextual grounding checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | [GuardrailContextualGroundingTierName](shapes-2.md#guardrailcontextualgroundingtiername) | yes | sensitive | The tier that your guardrail uses for contextual grounding. Valid values include:<br>- `CLASSIC` tier – Provides established contextual grounding functionality supporting English, French, and Spanish languages.<br>- `STANDARD` tier – Provides a more robust solution than the `CLASSIC` tier, with support for reasoning, conversational content and more comprehensive language support. This tier requires that your guardrail use [cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |

### GuardrailContextualGroundingTierConfig

- Kind: structure
- Specifies the tier that your guardrail uses for contextual grounding checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | [GuardrailContextualGroundingTierName](shapes-2.md#guardrailcontextualgroundingtiername) | yes | sensitive | The tier that your guardrail uses for contextual grounding. Valid values include:<br>- `CLASSIC` tier – Provides established contextual grounding functionality supporting English, French, and Spanish languages.<br>- `STANDARD` tier – Provides a more robust solution than the `CLASSIC` tier, with support for reasoning, conversational content and more comprehensive language support. This tier requires that your guardrail use [cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |

### GuardrailContextualGroundingTierName

- Kind: enum

| Value | Description |
|---|---|
| `CLASSIC` |  |
| `STANDARD` |  |

### GuardrailCrossRegionConfig

- Kind: structure
- The system-defined guardrail profile that you're using with your guardrail. Guardrail profiles define the destination Amazon Web Services Regions where guardrail inference requests can be automatically routed. Using guardrail profiles helps maintain guardrail performance and reliability when demand increases.<br>For more information, see the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailProfileIdentifier` | string | yes | length 15..2048; pattern `^[a-z0-9-]+[.]{1}guardrail[.]{1}v[0-9:]+\|arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail-profile/[a-z0-9-]+[.]{1}guardrail[.]{1}v[0-9:]+$` | The ID or Amazon Resource Name (ARN) of the guardrail profile that your guardrail is using. Guardrail profile availability depends on your current Amazon Web Services Region. For more information, see the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region-support.html). |

### GuardrailCrossRegionDetails

- Kind: structure
- Contains details about the system-defined guardrail profile that you're using with your guardrail for cross-Region inference.<br>For more information, see the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailProfileId` | string | no | length 15..30; pattern `^[a-z0-9-]+[.]{1}guardrail[.]{1}v[0-9:]+$` | The ID of the guardrail profile that your guardrail is using. Profile availability depends on your current Amazon Web Services Region. For more information, see the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region-support.html). |
| `guardrailProfileArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail-profile/[a-z0-9-]+[.]{1}guardrail[.]{1}v[0-9:]+$` | The Amazon Resource Name (ARN) of the guardrail profile that you're using with your guardrail. |

### GuardrailFilterStrength

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### GuardrailManagedWords

- Kind: structure
- The managed word list that was configured for the guardrail. (This is a list of words that are pre-defined and managed by guardrails only.)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailManagedWordsType](shapes-2.md#guardrailmanagedwordstype) | yes |  | ManagedWords$type The managed word type that was configured for the guardrail. (For now, we only offer profanity word list) |
| `inputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | The action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | The action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailManagedWordsConfig

- Kind: structure
- The managed word list to configure for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailManagedWordsType](shapes-2.md#guardrailmanagedwordstype) | yes |  | The managed word type to configure for the guardrail. |
| `inputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | Specifies the action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | Specifies the action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailManagedWordsType

- Kind: enum

| Value | Description |
|---|---|
| `PROFANITY` |  |

### GuardrailModality

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `IMAGE` |  |

### GuardrailPiiEntity

- Kind: structure
- The PII entity configured for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailPiiEntityType](shapes-2.md#guardrailpiientitytype) | yes |  | The type of PII entity. For example, Social Security Number. |
| `action` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | yes |  | The configured guardrail action when PII entity is detected. |
| `inputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | The action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `ANONYMIZE` – Mask the content and replace it with identifier tags.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | The action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `ANONYMIZE` – Mask the content and replace it with identifier tags.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailPiiEntityConfig

- Kind: structure
- The PII entity to configure for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailPiiEntityType](shapes-2.md#guardrailpiientitytype) | yes |  | Configure guardrail type when the PII entity is detected.<br>The following PIIs are used to block or mask sensitive information:<br>- General<br>- ADDRESS<br>A physical address, such as "100 Main Street, Anytown, USA" or "Suite #12, Building 123". An address can include information such as the street, building, location, city, state, country, county, zip code, precinct, and neighborhood.<br>- AGE<br>An individual's age, including the quantity and unit of time. For example, in the phrase "I am 40 years old," Guardrails recognizes "40 years" as an age.<br>- NAME<br>An individual's name. This entity type does not include titles, such as Dr., Mr., Mrs., or Miss. guardrails doesn't apply this entity type to names that are part of organizations or addresses. For example, guardrails recognizes the "John Doe Organization" as an organization, and it recognizes "Jane Doe Street" as an address.<br>- EMAIL<br>An email address, such as marymajor@email.com.<br>- PHONE<br>A phone number. This entity type also includes fax and pager numbers.<br>- USERNAME<br>A user name that identifies an account, such as a login name, screen name, nick name, or handle.<br>- PASSWORD<br>An alphanumeric string that is used as a password, such as "\*very20special#pass\*".<br>- DRIVER_ID<br>The number assigned to a driver's license, which is an official document permitting an individual to operate one or more motorized vehicles on a public road. A driver's license number consists of alphanumeric characters.<br>- LICENSE_PLATE<br>A license plate for a vehicle is issued by the state or country where the vehicle is registered. The format for passenger vehicles is typically five to eight digits, consisting of upper-case letters and numbers. The format varies depending on the location of the issuing state or country.<br>- VEHICLE_IDENTIFICATION_NUMBER<br>A Vehicle Identification Number (VIN) uniquely identifies a vehicle. VIN content and format are defined in the ISO 3779 specification. Each country has specific codes and formats for VINs.<br>- Finance<br>- CREDIT_DEBIT_CARD_CVV<br>A three-digit card verification code (CVV) that is present on VISA, MasterCard, and Discover credit and debit cards. For American Express credit or debit cards, the CVV is a four-digit numeric code.<br>- CREDIT_DEBIT_CARD_EXPIRY<br>The expiration date for a credit or debit card. This number is usually four digits long and is often formatted as month/year or MM/YY. Guardrails recognizes expiration dates such as 01/21, 01/2021, and Jan 2021.<br>- CREDIT_DEBIT_CARD_NUMBER<br>The number for a credit or debit card. These numbers can vary from 13 to 16 digits in length. However, Amazon Comprehend also recognizes credit or debit card numbers when only the last four digits are present.<br>- PIN<br>A four-digit personal identification number (PIN) with which you can access your bank account.<br>- INTERNATIONAL_BANK_ACCOUNT_NUMBER<br>An International Bank Account Number has specific formats in each country. For more information, see [www.iban.com/structure](https://www.iban.com/structure).<br>- SWIFT_CODE<br>A SWIFT code is a standard format of Bank Identifier Code (BIC) used to specify a particular bank or branch. Banks use these codes for money transfers such as international wire transfers.<br>SWIFT codes consist of eight or 11 characters. The 11-digit codes refer to specific branches, while eight-digit codes (or 11-digit codes ending in 'XXX') refer to the head or primary office.<br>- IT<br>- IP_ADDRESS<br>An IPv4 address, such as 198.51.100.0.<br>- MAC_ADDRESS<br>A media access control (MAC) address is a unique identifier assigned to a network interface controller (NIC).<br>- URL<br>A web address, such as www.example.com.<br>- AWS_ACCESS_KEY<br>A unique identifier that's associated with a secret access key; you use the access key ID and secret access key to sign programmatic Amazon Web Services requests cryptographically.<br>- AWS_SECRET_KEY<br>A unique identifier that's associated with an access key. You use the access key ID and secret access key to sign programmatic Amazon Web Services requests cryptographically.<br>- USA specific<br>- US_BANK_ACCOUNT_NUMBER<br>A US bank account number, which is typically 10 to 12 digits long.<br>- US_BANK_ROUTING_NUMBER<br>A US bank account routing number. These are typically nine digits long,<br>- US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER<br>A US Individual Taxpayer Identification Number (ITIN) is a nine-digit number that starts with a "9" and contain a "7" or "8" as the fourth digit. An ITIN can be formatted with a space or a dash after the third and forth digits.<br>- US_PASSPORT_NUMBER<br>A US passport number. Passport numbers range from six to nine alphanumeric characters.<br>- US_SOCIAL_SECURITY_NUMBER<br>A US Social Security Number (SSN) is a nine-digit number that is issued to US citizens, permanent residents, and temporary working residents.<br>- Canada specific<br>- CA_HEALTH_NUMBER<br>A Canadian Health Service Number is a 10-digit unique identifier, required for individuals to access healthcare benefits.<br>- CA_SOCIAL_INSURANCE_NUMBER<br>A Canadian Social Insurance Number (SIN) is a nine-digit unique identifier, required for individuals to access government programs and benefits.<br>The SIN is formatted as three groups of three digits, such as 123-456-789. A SIN can be validated through a simple check-digit process called the [Luhn algorithm](https://www.wikipedia.org/wiki/Luhn_algorithm).<br>- UK Specific<br>- UK_NATIONAL_HEALTH_SERVICE_NUMBER<br>A UK National Health Service Number is a 10-17 digit number, such as 485 777 3456. The current system formats the 10-digit number with spaces after the third and sixth digits. The final digit is an error-detecting checksum.<br>- UK_NATIONAL_INSURANCE_NUMBER<br>A UK National Insurance Number (NINO) provides individuals with access to National Insurance (social security) benefits. It is also used for some purposes in the UK tax system.<br>The number is nine digits long and starts with two letters, followed by six numbers and one letter. A NINO can be formatted with a space or a dash after the two letters and after the second, forth, and sixth digits.<br>- UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER<br>A UK Unique Taxpayer Reference (UTR) is a 10-digit number that identifies a taxpayer or a business.<br>- Custom<br>- Regex filter - You can use a regular expressions to define patterns for a guardrail to recognize and act upon such as serial number, booking ID etc.. |
| `action` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | yes |  | Configure guardrail action when the PII entity is detected. |
| `inputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | Specifies the action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `ANONYMIZE` – Mask the content and replace it with identifier tags.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | Specifies the action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `ANONYMIZE` – Mask the content and replace it with identifier tags.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailPiiEntityType

- Kind: enum

| Value | Description |
|---|---|
| `ADDRESS` |  |
| `AGE` |  |
| `AWS_ACCESS_KEY` |  |
| `AWS_SECRET_KEY` |  |
| `CA_HEALTH_NUMBER` |  |
| `CA_SOCIAL_INSURANCE_NUMBER` |  |
| `CREDIT_DEBIT_CARD_CVV` |  |
| `CREDIT_DEBIT_CARD_EXPIRY` |  |
| `CREDIT_DEBIT_CARD_NUMBER` |  |
| `DRIVER_ID` |  |
| `EMAIL` |  |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` |  |
| `IP_ADDRESS` |  |
| `LICENSE_PLATE` |  |
| `MAC_ADDRESS` |  |
| `NAME` |  |
| `PASSWORD` |  |
| `PHONE` |  |
| `PIN` |  |
| `SWIFT_CODE` |  |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` |  |
| `UK_NATIONAL_INSURANCE_NUMBER` |  |
| `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` |  |
| `URL` |  |
| `USERNAME` |  |
| `US_BANK_ACCOUNT_NUMBER` |  |
| `US_BANK_ROUTING_NUMBER` |  |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` |  |
| `US_PASSPORT_NUMBER` |  |
| `US_SOCIAL_SECURITY_NUMBER` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |

### GuardrailRegex

- Kind: structure
- The regular expression configured for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100 | The name of the regular expression for the guardrail. |
| `description` | string | no | length 1..1000 | The description of the regular expression for the guardrail. |
| `pattern` | string | yes | length 1..500 | The pattern of the regular expression configured for the guardrail. |
| `action` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | yes |  | The action taken when a match to the regular expression is detected. |
| `inputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | The action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | The action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailRegexConfig

- Kind: structure
- The regular expression to configure for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100 | The name of the regular expression to configure for the guardrail. |
| `description` | string | no | length 1..1000 | The description of the regular expression to configure for the guardrail. |
| `pattern` | string | yes | length 1..500 | The regular expression pattern to configure for the guardrail. |
| `action` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | yes |  | The guardrail action to configure when matching regular expression is detected. |
| `inputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | Specifies the action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailSensitiveInformationAction](shapes-2.md#guardrailsensitiveinformationaction) | no |  | Specifies the action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailSensitiveInformationAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `ANONYMIZE` |  |
| `NONE` |  |

### GuardrailSensitiveInformationPolicy

- Kind: structure
- Contains details about PII entities and regular expressions configured for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `piiEntities` | list<[GuardrailPiiEntity](shapes-2.md#guardrailpiientity)> | no | length 1.. | The list of PII entities configured for the guardrail. |
| `regexes` | list<[GuardrailRegex](shapes-2.md#guardrailregex)> | no |  | The list of regular expressions configured for the guardrail. |

### GuardrailSensitiveInformationPolicyConfig

- Kind: structure
- Contains details about PII entities and regular expressions to configure for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `piiEntitiesConfig` | list<[GuardrailPiiEntityConfig](shapes-2.md#guardrailpiientityconfig)> | no | length 1.. | A list of PII entities to configure to the guardrail. |
| `regexesConfig` | list<[GuardrailRegexConfig](shapes-2.md#guardrailregexconfig)> | no | length 1..30 | A list of regular expressions to configure to the guardrail. |

### GuardrailStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `VERSIONING` |  |
| `READY` |  |
| `FAILED` |  |
| `DELETING` |  |

### GuardrailSummary

- Kind: structure
- Contains details about a guardrail.<br>This data type is used in the following API operations:<br>- [ListGuardrails response body](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListGuardrails.html#API_ListGuardrails_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length ..64; pattern `^[a-z0-9]+$` | The unique identifier of the guardrail. |
| `arn` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$` | The ARN of the guardrail. |
| `status` | [GuardrailStatus](shapes-2.md#guardrailstatus) | yes |  | The status of the guardrail. |
| `name` | string | yes | length 1..50; pattern `^[0-9a-zA-Z-_]+$`; sensitive | The name of the guardrail. |
| `description` | string | no | length 1..200; sensitive | A description of the guardrail. |
| `version` | string | yes | pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail. |
| `createdAt` | timestamp | yes |  | The date and time at which the guardrail was created. |
| `updatedAt` | timestamp | yes |  | The date and time at which the guardrail was last updated. |
| `crossRegionDetails` | [GuardrailCrossRegionDetails](shapes-2.md#guardrailcrossregiondetails) | no |  | Details about the system-defined guardrail profile that you're using with your guardrail, including the guardrail profile ID and Amazon Resource Name (ARN). |

### GuardrailTopic

- Kind: structure
- Details about topics for the guardrail to identify and deny.<br>This data type is used in the following API operations:<br>- [GetGuardrail response body](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetGuardrail.html#API_GetGuardrail_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9a-zA-Z-_ !?.]+$`; sensitive | The name of the topic to deny. |
| `definition` | string | yes | length 1..200; sensitive | A definition of the topic to deny. |
| `examples` | list<string> | no | length 0..5 | A list of prompts, each of which is an example of a prompt that can be categorized as belonging to the topic. |
| `type` | [GuardrailTopicType](shapes-2.md#guardrailtopictype) | no |  | Specifies to deny the topic. |
| `inputAction` | [GuardrailTopicAction](shapes-2.md#guardrailtopicaction) | no | sensitive | The action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailTopicAction](shapes-2.md#guardrailtopicaction) | no | sensitive | The action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailTopicAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `NONE` |  |

### GuardrailTopicConfig

- Kind: structure
- Details about topics for the guardrail to identify and deny.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9a-zA-Z-_ !?.]+$`; sensitive | The name of the topic to deny. |
| `definition` | string | yes | length 1..200; sensitive | A definition of the topic to deny. |
| `examples` | list<string> | no | length 0..5 | A list of prompts, each of which is an example of a prompt that can be categorized as belonging to the topic. |
| `type` | [GuardrailTopicType](shapes-2.md#guardrailtopictype) | yes |  | Specifies to deny the topic. |
| `inputAction` | [GuardrailTopicAction](shapes-2.md#guardrailtopicaction) | no | sensitive | Specifies the action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailTopicAction](shapes-2.md#guardrailtopicaction) | no | sensitive | Specifies the action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailTopicPolicy

- Kind: structure
- Contains details about topics that the guardrail should identify and deny.<br>This data type is used in the following API operations:<br>- [GetGuardrail response body](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetGuardrail.html#API_GetGuardrail_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topics` | list<[GuardrailTopic](shapes-2.md#guardrailtopic)> | yes | length 1..30 | A list of policies related to topics that the guardrail should deny. |
| `tier` | [GuardrailTopicsTier](shapes-2.md#guardrailtopicstier) | no |  | The tier that your guardrail uses for denied topic filters. |

### GuardrailTopicPolicyConfig

- Kind: structure
- Contains details about topics that the guardrail should identify and deny.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicsConfig` | list<[GuardrailTopicConfig](shapes-2.md#guardrailtopicconfig)> | yes | length 1..30 | A list of policies related to topics that the guardrail should deny. |
| `tierConfig` | [GuardrailTopicsTierConfig](shapes-2.md#guardrailtopicstierconfig) | no |  | The tier that your guardrail uses for denied topic filters. |

### GuardrailTopicType

- Kind: enum

| Value | Description |
|---|---|
| `DENY` |  |

### GuardrailTopicsTier

- Kind: structure
- The tier that your guardrail uses for denied topic filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | [GuardrailTopicsTierName](shapes-2.md#guardrailtopicstiername) | yes | sensitive | The tier that your guardrail uses for denied topic filters. Valid values include:<br>- `CLASSIC` tier – Provides established guardrails functionality supporting English, French, and Spanish languages.<br>- `STANDARD` tier – Provides a more robust solution than the `CLASSIC` tier and has more comprehensive language support. This tier requires that your guardrail use [cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |

### GuardrailTopicsTierConfig

- Kind: structure
- The tier that your guardrail uses for denied topic filters. Consider using a tier that balances performance, accuracy, and compatibility with your existing generative AI workflows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | [GuardrailTopicsTierName](shapes-2.md#guardrailtopicstiername) | yes | sensitive | The tier that your guardrail uses for denied topic filters. Valid values include:<br>- `CLASSIC` tier – Provides established guardrails functionality supporting English, French, and Spanish languages.<br>- `STANDARD` tier – Provides a more robust solution than the `CLASSIC` tier and has more comprehensive language support. This tier requires that your guardrail use [cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html). |

### GuardrailTopicsTierName

- Kind: enum

| Value | Description |
|---|---|
| `CLASSIC` |  |
| `STANDARD` |  |

### GuardrailWord

- Kind: structure
- A word configured for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..100 | Text of the word configured for the guardrail to block. |
| `inputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | The action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | The action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Indicates whether guardrail evaluation is enabled on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailWordAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `NONE` |  |

### GuardrailWordConfig

- Kind: structure
- A word to configure for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..100 | Text of the word configured for the guardrail to block. |
| `inputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | Specifies the action to take when harmful content is detected in the input. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `outputAction` | [GuardrailWordAction](shapes-2.md#guardrailwordaction) | no | sensitive | Specifies the action to take when harmful content is detected in the output. Supported values include:<br>- `BLOCK` – Block the content and replace it with blocked messaging.<br>- `NONE` – Take no action but return detection information in the trace response. |
| `inputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the intput. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |
| `outputEnabled` | boolean | no |  | Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response. |

### GuardrailWordPolicy

- Kind: structure
- Contains details about the word policy configured for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `words` | list<[GuardrailWord](shapes-2.md#guardrailword)> | no | length 1..10000 | A list of words configured for the guardrail. |
| `managedWordLists` | list<[GuardrailManagedWords](shapes-2.md#guardrailmanagedwords)> | no |  | A list of managed words configured for the guardrail. |

### GuardrailWordPolicyConfig

- Kind: structure
- Contains details about the word policy to configured for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `wordsConfig` | list<[GuardrailWordConfig](shapes-2.md#guardrailwordconfig)> | no | length 1..10000 | A list of words to configure for the guardrail. |
| `managedWordListsConfig` | list<[GuardrailManagedWordsConfig](shapes-2.md#guardrailmanagedwordsconfig)> | no |  | A list of managed words to configure for the guardrail. |

### HumanEvaluationConfig

- Kind: structure
- Specifies the custom metrics, how tasks will be rated, the flow definition ARN, and your custom prompt datasets. Model evaluation jobs use human workers only support the use of custom prompt datasets. To learn more about custom prompt datasets and the required format, see [Custom prompt datasets](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-prompt-datasets-custom.html).<br>When you create custom metrics in `HumanEvaluationCustomMetric` you must specify the metric's `name`. The list of `names` specified in the `HumanEvaluationCustomMetric` array, must match the `metricNames` array of strings specified in `EvaluationDatasetMetricConfig`. For example, if in the `HumanEvaluationCustomMetric` array your specified the names `"accuracy", "toxicity", "readability"` as custom metrics then the `metricNames` array would need to look like the following `["accuracy", "toxicity", "readability"]` in `EvaluationDatasetMetricConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `humanWorkflowConfig` | [HumanWorkflowConfig](shapes-2.md#humanworkflowconfig) | no |  | The parameters of the human workflow. |
| `customMetrics` | list<[HumanEvaluationCustomMetric](shapes-2.md#humanevaluationcustommetric)> | no | length 1..10 | A `HumanEvaluationCustomMetric` object. It contains the names the metrics, how the metrics are to be evaluated, an optional description. |
| `datasetMetricConfigs` | list<[EvaluationDatasetMetricConfig](shapes-2.md#evaluationdatasetmetricconfig)> | yes | length 1..5 | Use to specify the metrics, task, and prompt dataset to be used in your model evaluation job. |

### HumanEvaluationCustomMetric

- Kind: structure
- In a model evaluation job that uses human workers you must define the name of the metric, and how you want that metric rated `ratingMethod`, and an optional description of the metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[0-9a-zA-Z-_.]+$`; sensitive | The name of the metric. Your human evaluators will see this name in the evaluation UI. |
| `description` | string | no | length 1..63; pattern `^.+$`; sensitive | An optional description of the metric. Use this parameter to provide more details about the metric. |
| `ratingMethod` | string | yes | length 1..100; pattern `^[0-9a-zA-Z-_]+$` | Choose how you want your human workers to evaluation your model. Valid values for rating methods are `ThumbsUpDown`, `IndividualLikertScale`,`ComparisonLikertScale`, `ComparisonChoice`, and `ComparisonRank` |

### HumanWorkflowConfig

- Kind: structure
- Contains `SageMakerFlowDefinition` object. The object is used to specify the prompt dataset, task type, rating method and metric names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowDefinitionArn` | string | yes | length ..1024; pattern `^arn:aws(-[^:]+)?:sagemaker:[a-z0-9-]{1,20}:[0-9]{12}:flow-definition/.*$` | The Amazon Resource Number (ARN) for the flow definition |
| `instructions` | string | no | length 1..5000; pattern `^[\S\s]+$`; sensitive | Instructions for the flow definition |

### ImplicitFilterConfiguration

- Kind: structure
- Configuration for implicit filtering in Knowledge Base vector searches. Implicit filtering allows you to automatically filter search results based on metadata attributes without requiring explicit filter expressions in each query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataAttributes` | list<[MetadataAttributeSchema](shapes-2.md#metadataattributeschema)> | yes | length 1..25 | A list of metadata attribute schemas that define the structure and properties of metadata fields used for implicit filtering. Each attribute defines a key, type, and optional description. |
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The Amazon Resource Name (ARN) of the foundation model used for implicit filtering. This model processes the query to extract relevant filtering criteria. |

### ImportedModelSummary

- Kind: structure
- Information about the imported model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:imported-model/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the imported model. |
| `modelName` | string | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | Name of the imported model. |
| `creationTime` | timestamp | yes |  | Creation time of the imported model. |
| `instructSupported` | boolean | no |  | Specifies if the imported model supports converse. |
| `modelArchitecture` | string | no |  | The architecture of the imported model. |

### InferenceConfiguration

- Kind: structure
- Base inference parameters to pass to a model. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response. The default value is the maximum allowed value for the model that you are using. |
| `temperature` | float | no | range 0..1 | The likelihood of the model selecting higher-probability options while generating a response. A lower value makes the model more likely to choose higher-probability options, while a higher value makes the model more likely to choose lower-probability options. |
| `topP` | float | no | range 0..1 | The percentage of most-likely candidates that the model considers for the next token. For example, if you choose a value of 0.8 for `topP`, the model selects from the top 80% of the probability distribution of tokens that could be next in the sequence. |
| `stopSequences` | list<string> | no | length ..2500 | A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating the response. |

### InferenceProfileModel

- Kind: structure
- Contains information about a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | no | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The Amazon Resource Name (ARN) of the model. |

### InferenceProfileModelSource

- Kind: union
- Contains information about the model or system-defined inference profile that is the source for an inference profile..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `copyFrom` | string | no | length 1..2048; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|foundation-model)/[a-zA-Z0-9-:.]+$` | The ARN of the model or system-defined inference profile that is the source for the inference profile. |

### InferenceProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |

### InferenceProfileSummary

- Kind: structure
- Contains information about an inference profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inferenceProfileName` | string | yes | length 1..64; pattern `^([0-9a-zA-Z][ _-]?)+$` | The name of the inference profile. |
| `description` | string | no | length 1..200; pattern `^([0-9a-zA-Z:.][ _-]?)+$`; sensitive | The description of the inference profile. |
| `createdAt` | timestamp | no |  | The time at which the inference profile was created. |
| `updatedAt` | timestamp | no |  | The time at which the inference profile was last updated. |
| `inferenceProfileArn` | string | yes | length 1..2048; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$` | The Amazon Resource Name (ARN) of the inference profile. |
| `models` | list<[InferenceProfileModel](shapes-2.md#inferenceprofilemodel)> | yes | length 1..5 | A list of information about each model in the inference profile. |
| `inferenceProfileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-:.]+$` | The unique identifier of the inference profile. |
| `status` | [InferenceProfileStatus](shapes-2.md#inferenceprofilestatus) | yes |  | The status of the inference profile. `ACTIVE` means that the inference profile is ready to be used. |
| `type` | [InferenceProfileType](shapes-2.md#inferenceprofiletype) | yes |  | The type of the inference profile. The following types are possible:<br>- `SYSTEM_DEFINED` – The inference profile is defined by Amazon Bedrock. You can route inference requests across regions with these inference profiles.<br>- `APPLICATION` – The inference profile was created by a user. This type of inference profile can track metrics and costs when invoking the model in it. The inference profile may route requests to one or multiple regions. |

### InferenceProfileType

- Kind: enum

| Value | Description |
|---|---|
| `SYSTEM_DEFINED` |  |
| `APPLICATION` |  |

### InferenceType

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `PROVISIONED` |  |

### InputTags

- Kind: enum

| Value | Description |
|---|---|
| `HONOR` |  |
| `IGNORE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### InvocationLogSource

- Kind: union
- A storage location for invocation logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | no | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The URI of an invocation log in a bucket. |

### JobStatusDetails

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Failed` |  |
| `NotStarted` |  |

### LambdaGraderConfig

- Kind: structure
- Configuration for using an AWS Lambda function to grade model responses during reinforcement fine-tuning training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaArn` | string | yes | length 1..512; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | ARN of the AWS Lambda function that will evaluate model responses and return reward scores for RFT training. |

### LegalTerm

- Kind: structure
- The legal term of the agreement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | URL to the legal term document. |

### MetadataAttributeSchema

- Kind: structure
- Defines the schema for a metadata attribute used in Knowledge Base vector searches. Metadata attributes provide additional context for documents and can be used for filtering and reranking search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[\s\S]+$` | The unique identifier for the metadata attribute. This key is used to reference the attribute in filter expressions and reranking configurations. |
| `type` | [AttributeType](shapes-1.md#attributetype) | yes |  | The data type of the metadata attribute. The type determines how the attribute can be used in filter expressions and reranking. |
| `description` | string | yes | length 1..1024; pattern `^[\s\S]+$` | An optional description of the metadata attribute that provides additional context about its purpose and usage. |

### ModelConfiguration

- Kind: structure
- Contains the configuration for a model used in an advanced prompt optimization job, including the model ID and inference parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length ..2048; pattern `^(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|))\|(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b\|-iso-f):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:application-inference-profile/[a-zA-Z0-9-:.]+)\|(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b\|-iso-f):bedrock:[a-z0-9-]{1,20}:([0-9]{12})?:inference-profile/[a-zA-Z0-9-:.]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63})))$` | The model to use for optimization. The value depends on the resource that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs, see [Models at a glance](https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html) in the Amazon Bedrock User Guide.<br>- If you use a cross-Region (system-defined) inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for inference profiles](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use an application inference profile, specify its full ARN, including the account ID and Region. |
| `inferenceConfig` | [InferenceConfiguration](shapes-2.md#inferenceconfiguration) | no |  | The inference configuration for the model, including parameters such as maximum tokens, temperature, and top-p. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional model request fields. Use this to pass model-specific parameters that are not included in the standard inference configuration. |

### ModelCopyJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### ModelCustomization

- Kind: enum

| Value | Description |
|---|---|
| `FINE_TUNING` |  |
| `CONTINUED_PRE_TRAINING` |  |
| `DISTILLATION` |  |

### ModelCustomizationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### ModelEnforcement

- Kind: structure
- Model-specific information for the enforced guardrail configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includedModels` | list<string> | yes | length 1.. | Models to enforce the guardrail on. |
| `excludedModels` | list<string> | yes | length 0.. | Models to exclude from enforcement of the guardrail. |

### ModelImportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### ModelImportJobSummary

- Kind: structure
- Information about the import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-import-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the import job. |
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | The name of the import job. |
| `status` | [ModelImportJobStatus](shapes-2.md#modelimportjobstatus) | yes |  | The status of the imported job. |
| `lastModifiedTime` | timestamp | no |  | The time when the import job was last modified. |
| `creationTime` | timestamp | yes |  | The time import job was created. |
| `endTime` | timestamp | no |  | The time when import job ended. |
| `importedModelArn` | string | no | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:imported-model/[a-z0-9]{12}$` | The Amazon resource Name (ARN) of the imported model. |
| `importedModelName` | string | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the imported model. |

### ModelInvocationJobOutputDataConfig

- Kind: union
- Contains the configuration of the S3 location of the output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3OutputDataConfig` | [ModelInvocationJobS3OutputDataConfig](shapes-2.md#modelinvocationjobs3outputdataconfig) | no |  | Contains the configuration of the S3 location of the output data. |

### ModelInvocationJobS3OutputDataConfig

- Kind: structure
- Contains the configuration of the S3 location of the output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 location of the output data. |
| `s3EncryptionKeyId` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The unique identifier of the key that encrypts the S3 location of the output data. |
| `s3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the S3 bucket containing the output data. |

### ModelInvocationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Submitted` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |
| `PartiallyCompleted` |  |
| `Expired` |  |
| `Validating` |  |
| `Scheduled` |  |

### ModelInvocationType

- Kind: enum

| Value | Description |
|---|---|
| `InvokeModel` |  |
| `Converse` |  |

### ModelModality

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `IMAGE` |  |
| `EMBEDDING` |  |

### ModelPackageArnDataSource

- Kind: structure
- Contains the Amazon Resource Name (ARN) of a SageMaker AI model package to use as the data source for a custom model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelPackageArn` | string | yes | pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the SageMaker AI model package. The ARN must be for a model package of `restricted` type.<br>To use a model package ARN, you must have the `sagemaker:DescribeModelPackage` and `sagemaker:AccessModelPackageData` permissions on the model package resource. |

### ModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Creating` |  |
| `Failed` |  |

### OfferType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `PUBLIC` |  |

### OrchestrationConfiguration

- Kind: structure
- The configuration details for the model to process the prompt prior to retrieval and response generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryTransformationConfiguration` | [QueryTransformationConfiguration](shapes-2.md#querytransformationconfiguration) | yes |  | Contains configuration details for transforming the prompt. |

### OutputDataConfig

- Kind: structure
- S3 Location of the output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 URI where the output data is stored. |

### PerformanceConfigLatency

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `optimized` |  |

### PerformanceConfiguration

- Kind: structure
- Contains performance settings for a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | no |  | Specifies whether to use the latency-optimized or standard version of a model or inference profile. |

### PricingTerm

- Kind: structure
- Describes the usage-based pricing term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rateCard` | list<[DimensionalPriceRate](shapes-1.md#dimensionalpricerate)> | yes |  | Describes a usage price for each dimension. |

### ProjectDataRetention

- Kind: structure
- A project's data-retention setting: the project-scope mode, which may be `inherit` to defer to the account scope or the model default. Uses the same mode space as the account-level data-retention operations; the effective mode for a request resolves project, then account, then model default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [DataRetentionMode](shapes-1.md#dataretentionmode) | yes |  | The project's data retention mode. Use `inherit` to defer to the account setting or model default. |

### ProjectStatus

- Kind: enum
- The lifecycle status of a project. An `archived` project rejects new inference requests and mutations; its stored data remains readable until it expires. There is no delete: archive is the terminal state.

| Value | Description |
|---|---|
| `active` | The project has not been archived. |
| `archived` | The project rejects new inference requests and mutations. Its stored data remains readable until it expires. |

### ProjectSummary

- Kind: structure
- A project. The same field set every project-returning operation uses: create, get, update, and archive all return the full project, and list returns one per project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The project ID. The account's default project uses `default`; a named project's generated ID starts with `proj_`. |
| `arn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the project. |
| `name` | string | yes | length 1..127; pattern `\S`; sensitive | The project's display name. Project names do not have to be unique. |
| `status` | [ProjectStatus](shapes-2.md#projectstatus) | yes |  | The project's lifecycle status. |
| `createdAt` | timestamp | yes |  | The time the project was created. |
| `archivedAt` | timestamp | no |  | The time the project was archived. |
| `dataRetention` | [ProjectDataRetention](shapes-2.md#projectdataretention) | yes |  | The project's data retention setting. A mode of `inherit` defers to the account setting or model default. |

### PromptRouterStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |

### PromptRouterTargetModel

- Kind: structure
- The target model for a prompt router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})\|(^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+)$` | The target model's ARN. |

### PromptRouterType

- Kind: enum

| Value | Description |
|---|---|
| `custom` |  |
| `default` |  |

### PromptTemplate

- Kind: structure
- The template for the prompt that's sent to the model for response generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textPromptTemplate` | string | no | length 1..100000; sensitive | The template for the prompt that's sent to the model for response generation. You can include prompt placeholders, which become replaced before the prompt is sent to the model to provide instructions and context to the model. In addition, you can include XML tags to delineate meaningful sections of the prompt template.<br>For more information, see [Knowledge base prompt template](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html) and [Use XML tags with Anthropic Claude models](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/use-xml-tags). |

### ProvisionedModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `InService` |  |
| `Updating` |  |
| `Failed` |  |

### ProvisionedModelSummary

- Kind: structure
- A summary of information about a Provisioned Throughput.<br>This data type is used in the following API operations:<br>- [ListProvisionedThroughputs response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListProvisionedModelThroughputs.html#API_ListProvisionedModelThroughputs_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provisionedModelName` | string | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the Provisioned Throughput. |
| `provisionedModelArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the Provisioned Throughput. |
| `modelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the model associated with the Provisioned Throughput. |
| `desiredModelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the model requested to be associated to this Provisioned Throughput. This value differs from the `modelArn` if updating hasn't completed. |
| `foundationModelArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The Amazon Resource Name (ARN) of the base model for which the Provisioned Throughput was created, or of the base model that the custom model for which the Provisioned Throughput was created was customized. |
| `modelUnits` | integer | yes | range 1.. | The number of model units allocated to the Provisioned Throughput. |
| `desiredModelUnits` | integer | yes | range 1.. | The number of model units that was requested to be allocated to the Provisioned Throughput. |
| `status` | [ProvisionedModelStatus](shapes-2.md#provisionedmodelstatus) | yes |  | The status of the Provisioned Throughput. |
| `commitmentDuration` | [CommitmentDuration](shapes-1.md#commitmentduration) | no |  | The duration for which the Provisioned Throughput was committed. |
| `commitmentExpirationTime` | timestamp | no |  | The timestamp for when the commitment term of the Provisioned Throughput expires. |
| `creationTime` | timestamp | yes |  | The time that the Provisioned Throughput was created. |
| `lastModifiedTime` | timestamp | yes |  | The time that the Provisioned Throughput was last modified. |

### QueryTransformationConfiguration

- Kind: structure
- The configuration details for transforming the prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [QueryTransformationType](shapes-2.md#querytransformationtype) | yes |  | The type of transformation to apply to the prompt. |

### QueryTransformationType

- Kind: enum

| Value | Description |
|---|---|
| `QUERY_DECOMPOSITION` |  |

### RatingScaleItemValue

- Kind: union
- Defines the value for one rating in a custom metric rating scale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length 1..100 | A string representing the value for a rating in a custom metric rating scale. |
| `floatValue` | float | no |  | A floating point number representing the value for a rating in a custom metric rating scale. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `EvaluationSummary`: `modelIdentifiers` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Inference identifiers should be retrieved from the inferenceConfigSummary", since "2025-03-07"); `ragIdentifiers` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Inference identifiers should be retrieved from the inferenceConfigSummary", since "2025-03-07").
- Mentions deprecation: members of the data type `FoundationModelDetails`: the model description of `modelLifecycle` says "Contains details about whether a model version is available or deprecated" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `FoundationModelLifecycle` says "Details about whether a model version is available or deprecated." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `FoundationModelLifecycle`: the model description of `status` says "Specifies whether a model version is available (ACTIVE) or deprecated (LEGACY." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `FoundationModelSummary`: the model description of `modelLifecycle` says "Contains details about whether a model version is available or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
