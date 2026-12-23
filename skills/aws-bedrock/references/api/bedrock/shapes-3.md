---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json
---

# Amazon Bedrock data types (bedrock) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json#L24717-L24727 (shape `S3InputFormat`, lines 24717-24727 of the model file, verbatim):

```json
    "com.amazonaws.bedrock#S3InputFormat": {
      "type": "enum",
      "members": {
        "JSONL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "JSONL"
          }
        }
      }
    },
```

## Options / Props

### AccountEnforcedGuardrailInferenceInputConfiguration

- Kind: structure
- Account-level enforced guardrail input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailIdentifier` | string | yes | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | Identifier for the guardrail, could be the ID or the ARN. |
| `guardrailVersion` | string | yes | pattern `^[1-9][0-9]{0,7}$` | Numerical guardrail version. |
| `selectiveContentGuarding` | [SelectiveContentGuarding](shapes-3.md#selectivecontentguarding) | no |  | Selective content guarding controls for enforced guardrails. |
| `modelEnforcement` | [ModelEnforcement](shapes-2.md#modelenforcement) | no |  | Model-specific information for the enforced guardrail configuration. If not present, the configuration is enforced on all models |

### AccountEnforcedGuardrailOutputConfiguration

- Kind: structure
- Account enforced guardrail output configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configId` | string | no | pattern `^[a-z0-9]+$` | Unique ID for the account enforced configuration. |
| `guardrailArn` | string | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$` | ARN representation for the guardrail. |
| `guardrailId` | string | no | length ..64; pattern `^[a-z0-9]+$` | Unique ID for the guardrail. |
| `inputTags` | [InputTags](shapes-2.md#inputtags) | no | deprecated: This field is being deprecated and will be removed once customers transition their existing policies to the new schema. | Whether to honor or ignore input tags at runtime. |
| `selectiveContentGuarding` | [SelectiveContentGuarding](shapes-3.md#selectivecontentguarding) | no |  | Selective content guarding controls for enforced guardrails. |
| `guardrailVersion` | string | no | pattern `^[1-9][0-9]{0,7}$` | Numerical guardrail version. |
| `createdAt` | timestamp | no |  | Timestamp. |
| `createdBy` | string | no |  | The ARN of the role used to update the configuration. |
| `updatedAt` | timestamp | no |  | Timestamp. |
| `updatedBy` | string | no |  | The ARN of the role used to update the configuration. |
| `owner` | string | no |  | Configuration owner type. |
| `modelEnforcement` | [ModelEnforcement](shapes-2.md#modelenforcement) | no |  | Model-specific information for the enforced guardrail configuration. |

### AutomatedEvaluationConfig

- Kind: structure
- The configuration details of an automated evaluation job. The `EvaluationDatasetMetricConfig` object is used to specify the prompt datasets, task type, and metric names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetMetricConfigs` | list<[EvaluationDatasetMetricConfig](shapes-2.md#evaluationdatasetmetricconfig)> | yes | length 1..5 | Configuration details of the prompt datasets and metrics you want to use for your evaluation job. |
| `evaluatorModelConfig` | [EvaluatorModelConfig](shapes-2.md#evaluatormodelconfig) | no |  | Contains the evaluator model configuration details. `EvaluatorModelConfig` is required for evaluation jobs that use a knowledge base or in model evaluation job that use a model as judge. This model computes all evaluation related metrics. |
| `customMetricConfig` | [AutomatedEvaluationCustomMetricConfig](shapes-3.md#automatedevaluationcustommetricconfig) | no |  | Defines the configuration of custom metrics to be used in an evaluation job. |

### AutomatedEvaluationCustomMetricConfig

- Kind: structure
- Defines the configuration of custom metrics to be used in an evaluation job. To learn more about using custom metrics in Amazon Bedrock evaluation jobs, see [Create a prompt for a custom metrics (LLM-as-a-judge model evaluations)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-custom-metrics-prompt-formats.html) and [Create a prompt for a custom metrics (RAG evaluations)](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-evaluation-custom-metrics-prompt-formats.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customMetrics` | list<[AutomatedEvaluationCustomMetricSource](shapes-3.md#automatedevaluationcustommetricsource)> | yes | length 1..10 | Defines a list of custom metrics to be used in an Amazon Bedrock evaluation job. |
| `evaluatorModelConfig` | [CustomMetricEvaluatorModelConfig](shapes-1.md#custommetricevaluatormodelconfig) | yes |  | Configuration of the evaluator model you want to use to evaluate custom metrics in an Amazon Bedrock evaluation job. |

### AutomatedEvaluationCustomMetricSource

- Kind: union
- An array item definining a single custom metric for use in an Amazon Bedrock evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customMetricDefinition` | [CustomMetricDefinition](shapes-3.md#custommetricdefinition) | no | sensitive | The definition of a custom metric for use in an Amazon Bedrock evaluation job. |

### CloudWatchConfig

- Kind: structure
- CloudWatch logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512 | The log group name. |
| `roleArn` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The role Amazon Resource Name (ARN). |
| `largeDataDeliveryS3Config` | [S3Config](shapes-3.md#s3config) | no |  | S3 configuration for delivering a large amount of data. |

### CustomMetricDefinition

- Kind: structure
- The definition of a custom metric for use in an Amazon Bedrock evaluation job. A custom metric definition includes a metric name, prompt (instructions) and optionally, a rating scale. Your prompt must include a task description and input variables. The required input variables are different for model-as-a-judge and RAG evaluations.<br>For more information about how to define a custom metric in Amazon Bedrock, see [Create a prompt for a custom metrics (LLM-as-a-judge model evaluations)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-custom-metrics-prompt-formats.html) and [Create a prompt for a custom metrics (RAG evaluations)](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-evaluation-custom-metrics-prompt-formats.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[0-9a-zA-Z-_.]+$`; sensitive | The name for a custom metric. Names must be unique in your Amazon Web Services region. |
| `instructions` | string | yes | length 1..5000 | The prompt for a custom metric that instructs the evaluator model how to rate the model or RAG source under evaluation. |
| `ratingScale` | list<[RatingScaleItem](shapes-3.md#ratingscaleitem)> | no | length 1..10 | Defines the rating scale to be used for a custom metric. We recommend that you always define a ratings scale when creating a custom metric. If you don't define a scale, Amazon Bedrock won't be able to visually display the results of the evaluation in the console or calculate average values of numerical scores. For more information on specifying a rating scale, see [Specifying an output schema (rating scale)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-custom-metrics-prompt-formats.html#model-evaluation-custom-metrics-prompt-formats-schema). |

### CustomizationConfig

- Kind: union
- A model customization configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distillationConfig` | [DistillationConfig](shapes-3.md#distillationconfig) | no |  | The Distillation configuration for the custom model. |
| `rftConfig` | [RFTConfig](shapes-3.md#rftconfig) | no |  | Configuration settings for reinforcement fine-tuning (RFT) model customization, including grader configuration and hyperparameters. |

### DistillationConfig

- Kind: structure
- Settings for distilling a foundation model into a smaller and more efficient model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `teacherModelConfig` | [TeacherModelConfig](shapes-3.md#teachermodelconfig) | yes |  | The teacher model configuration. |

### EndpointConfig

- Kind: union
- Specifies the configuration for the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sageMaker` | [SageMakerEndpoint](shapes-3.md#sagemakerendpoint) | no |  | The configuration specific to Amazon SageMaker for the endpoint. |

### EvaluationConfig

- Kind: union
- The configuration details of either an automated or human-based evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `automated` | [AutomatedEvaluationConfig](shapes-3.md#automatedevaluationconfig) | no |  | Contains the configuration details of an automated evaluation job that computes metrics. |
| `human` | [HumanEvaluationConfig](shapes-2.md#humanevaluationconfig) | no |  | Contains the configuration details of an evaluation job that uses human workers. |

### EvaluationInferenceConfig

- Kind: union
- The configuration details of the inference model for an evaluation job.<br>For automated model evaluation jobs, only a single model is supported.<br>For human-based model evaluation jobs, your annotator can compare the responses for up to two different models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `models` | list<[EvaluationModelConfig](shapes-2.md#evaluationmodelconfig)> | no | length 1..2 | Specifies the inference models. |
| `ragConfigs` | list<[RAGConfig](shapes-3.md#ragconfig)> | no | length 1..1 | Contains the configuration details of the inference for a knowledge base evaluation job, including either the retrieval only configuration or the retrieval with response generation configuration. |

### ExternalSource

- Kind: structure
- The unique external source of the content contained in the wrapper object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceType` | [ExternalSourceType](shapes-2.md#externalsourcetype) | yes |  | The source type of the external source wrapper object. |
| `s3Location` | [S3ObjectDoc](shapes-3.md#s3objectdoc) | no |  | The S3 location of the external source wrapper object. |
| `byteContent` | [ByteContentDoc](shapes-1.md#bytecontentdoc) | no |  | The identifier, content type, and data of the external source wrapper object. |

### ExternalSourcesGenerationConfiguration

- Kind: structure
- The response generation configuration of the external source wrapper object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptTemplate` | [PromptTemplate](shapes-2.md#prompttemplate) | no |  | Contains the template for the prompt for the external source wrapper object. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-2.md#guardrailconfiguration) | no |  | Configuration details for the guardrail. |
| `kbInferenceConfig` | [KbInferenceConfig](shapes-3.md#kbinferenceconfig) | no |  | Configuration details for inference when using `RetrieveAndGenerate` to generate responses while using an external source. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional model parameters and their corresponding values not included in the text inference configuration for an external source. Takes in custom model parameters specific to the language model being used. |

### ExternalSourcesRetrieveAndGenerateConfiguration

- Kind: structure
- The configuration of the external source wrapper object in the `retrieveAndGenerate` function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The Amazon Resource Name (ARN) of the foundation model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) used to generate responses. |
| `sources` | list<[ExternalSource](shapes-3.md#externalsource)> | yes | length 1..1 | The document for the external source wrapper object in the `retrieveAndGenerate` function. |
| `generationConfiguration` | [ExternalSourcesGenerationConfiguration](shapes-3.md#externalsourcesgenerationconfiguration) | no |  | Contains configurations details for response generation based on retrieved text chunks. |

### GenerationConfiguration

- Kind: structure
- The configuration details for response generation based on retrieved text chunks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptTemplate` | [PromptTemplate](shapes-2.md#prompttemplate) | no |  | Contains the template for the prompt that's sent to the model for response generation. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-2.md#guardrailconfiguration) | no |  | Contains configuration details for the guardrail. |
| `kbInferenceConfig` | [KbInferenceConfig](shapes-3.md#kbinferenceconfig) | no |  | Contains configuration details for inference for knowledge base retrieval and response generation. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional model parameters and corresponding values not included in the `textInferenceConfig` structure for a knowledge base. This allows you to provide custom model parameters specific to the language model being used. |

### InvocationLogsConfig

- Kind: structure
- Settings for using invocation logs to customize a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usePromptResponse` | boolean | no | model default `false` | Whether to use the model's response for training, or just the prompt. The default value is `False`. |
| `invocationLogSource` | [InvocationLogSource](shapes-2.md#invocationlogsource) | yes |  | The source of the invocation logs. |
| `requestMetadataFilters` | [RequestMetadataFilters](shapes-3.md#requestmetadatafilters) | no |  | Rules for filtering invocation logs based on request metadata. |

### KbInferenceConfig

- Kind: structure
- Contains configuration details of the inference for knowledge base retrieval and response generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textInferenceConfig` | [TextInferenceConfig](shapes-3.md#textinferenceconfig) | no |  | Contains configuration details for text generation using a language model via the `RetrieveAndGenerate` function. |

### KnowledgeBaseConfig

- Kind: union
- The configuration details for retrieving information from a knowledge base and generating responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrieveConfig` | [RetrieveConfig](shapes-3.md#retrieveconfig) | no |  | Contains configuration details for retrieving information from a knowledge base. |
| `retrieveAndGenerateConfig` | [RetrieveAndGenerateConfiguration](shapes-3.md#retrieveandgenerateconfiguration) | no |  | Contains configuration details for retrieving information from a knowledge base and generating responses. |

### KnowledgeBaseRetrievalConfiguration

- Kind: structure
- Contains configuration details for retrieving information from a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorSearchConfiguration` | [KnowledgeBaseVectorSearchConfiguration](shapes-3.md#knowledgebasevectorsearchconfiguration) | yes |  | Contains configuration details for returning the results from the vector search. |

### KnowledgeBaseRetrieveAndGenerateConfiguration

- Kind: structure
- Contains configuration details for retrieving information from a knowledge base and generating responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the knowledge base. |
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The Amazon Resource Name (ARN) of the foundation model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) used to generate responses. |
| `retrievalConfiguration` | [KnowledgeBaseRetrievalConfiguration](shapes-3.md#knowledgebaseretrievalconfiguration) | no |  | Contains configuration details for retrieving text chunks. |
| `generationConfiguration` | [GenerationConfiguration](shapes-3.md#generationconfiguration) | no |  | Contains configurations details for response generation based on retrieved text chunks. |
| `orchestrationConfiguration` | [OrchestrationConfiguration](shapes-2.md#orchestrationconfiguration) | no |  | Contains configuration details for the model to process the prompt prior to retrieval and response generation. |

### KnowledgeBaseVectorSearchConfiguration

- Kind: structure
- The configuration details for returning the results from the knowledge base vector search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfResults` | integer | no | range 1..100 | The number of text chunks to retrieve; the number of results to return. |
| `overrideSearchType` | [SearchType](shapes-3.md#searchtype) | no |  | By default, Amazon Bedrock decides a search strategy for you. If you're using an Amazon OpenSearch Serverless vector store that contains a filterable text field, you can specify whether to query the knowledge base with a `HYBRID` search using both vector embeddings and raw text, or `SEMANTIC` search using only vector embeddings. For other vector store configurations, only `SEMANTIC` search is available. |
| `filter` | [RetrievalFilter](shapes-3.md#retrievalfilter) | no | sensitive | Specifies the filters to use on the metadata fields in the knowledge base data sources before returning results. |
| `implicitFilterConfiguration` | [ImplicitFilterConfiguration](shapes-2.md#implicitfilterconfiguration) | no |  | Configuration for implicit filtering in Knowledge Base vector searches. This allows the system to automatically apply filters based on the query context without requiring explicit filter expressions. |
| `rerankingConfiguration` | [VectorSearchRerankingConfiguration](shapes-3.md#vectorsearchrerankingconfiguration) | no |  | Configuration for reranking search results in Knowledge Base vector searches. Reranking improves search relevance by reordering initial vector search results using more sophisticated relevance models. |

### LoggingConfig

- Kind: structure
- Configuration fields for invocation logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchConfig` | [CloudWatchConfig](shapes-3.md#cloudwatchconfig) | no |  | CloudWatch logging configuration. |
| `s3Config` | [S3Config](shapes-3.md#s3config) | no |  | S3 configuration for storing log data. |
| `textDataDeliveryEnabled` | boolean | no |  | Set to include text data in the log delivery. |
| `imageDataDeliveryEnabled` | boolean | no |  | Set to include image data in the log delivery. |
| `embeddingDataDeliveryEnabled` | boolean | no |  | Set to include embeddings data in the log delivery. |
| `videoDataDeliveryEnabled` | boolean | no |  | Set to include video data in the log delivery. |
| `audioDataDeliveryEnabled` | boolean | no |  | Set to include audio data in the log delivery. |

### MarketplaceModelEndpoint

- Kind: structure
- Contains details about an endpoint for a model from Amazon Bedrock Marketplace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointArn` | string | yes | length ..2048 | The Amazon Resource Name (ARN) of the endpoint. |
| `modelSourceIdentifier` | string | yes | length ..2048; pattern `arn:aws:sagemaker:.*:hub-content/SageMakerPublicHub/Model/.*` | The ARN of the model from Amazon Bedrock Marketplace that is deployed on this endpoint. |
| `status` | [Status](shapes-3.md#status) | no |  | The overall status of the endpoint in Amazon Bedrock Marketplace (e.g., ACTIVE, INACTIVE). |
| `statusMessage` | string | no |  | Additional information about the overall status, if available. |
| `createdAt` | timestamp | yes |  | The timestamp when the endpoint was registered. |
| `updatedAt` | timestamp | yes |  | The timestamp when the endpoint was last updated. |
| `endpointConfig` | [EndpointConfig](shapes-3.md#endpointconfig) | yes |  | The configuration of the endpoint, including the number and type of instances used. |
| `endpointStatus` | string | yes |  | The current status of the endpoint (e.g., Creating, InService, Updating, Failed). |
| `endpointStatusMessage` | string | no |  | Additional information about the endpoint status, if available. |

### MarketplaceModelEndpointSummary

- Kind: structure
- Provides a summary of an endpoint for a model from Amazon Bedrock Marketplace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointArn` | string | yes | length ..2048 | The Amazon Resource Name (ARN) of the endpoint. |
| `modelSourceIdentifier` | string | yes | length ..2048; pattern `arn:aws:sagemaker:.*:hub-content/SageMakerPublicHub/Model/.*` | The ARN of the model from Amazon Bedrock Marketplace that is deployed on this endpoint. |
| `status` | [Status](shapes-3.md#status) | no |  | The overall status of the endpoint in Amazon Bedrock Marketplace. |
| `statusMessage` | string | no |  | Additional information about the overall status, if available. |
| `createdAt` | timestamp | yes |  | The timestamp when the endpoint was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the endpoint was last updated. |

### MetadataConfigurationForReranking

- Kind: structure
- Configuration for how metadata should be used during the reranking process in Knowledge Base vector searches. This determines which metadata fields are included or excluded when reordering search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selectionMode` | [RerankingMetadataSelectionMode](shapes-3.md#rerankingmetadataselectionmode) | yes |  | The mode for selecting which metadata fields to include in the reranking process. Valid values are ALL (use all available metadata fields) or SELECTIVE (use only specified fields). |
| `selectiveModeConfiguration` | [RerankingMetadataSelectiveModeConfiguration](shapes-3.md#rerankingmetadataselectivemodeconfiguration) | no |  | Configuration for selective mode, which allows you to explicitly include or exclude specific metadata fields during reranking. This is only used when selectionMode is set to SELECTIVE. |

### ModelCopyJobSummary

- Kind: structure
- Contains details about each model copy job.<br>This data type is used in the following API operations:<br>- [ListModelCopyJobs response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListModelCopyJobs.html#API_ListModelCopyJobs_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-copy-job/[a-z0-9]{12}$` | The Amazon Resoource Name (ARN) of the model copy job. |
| `status` | [ModelCopyJobStatus](shapes-2.md#modelcopyjobstatus) | yes |  | The status of the model copy job. |
| `creationTime` | timestamp | yes |  | The time that the model copy job was created. |
| `targetModelArn` | string | yes | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the copied model. |
| `targetModelName` | string | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the copied model. |
| `sourceAccountId` | string | yes | pattern `^[0-9]{12}$` | The unique identifier of the account that the model being copied originated from. |
| `sourceModelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the original model being copied. |
| `targetModelKmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the copied model. |
| `targetModelTags` | list<[Tag](shapes-3.md#tag)> | no | length 0..200 | Tags associated with the copied model. |
| `failureMessage` | string | no | length ..2048 | If a model fails to be copied, a message describing why the job failed is included here. |
| `sourceModelName` | string | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the original model being copied. |

### ModelCustomizationJobSummary

- Kind: structure
- Information about one customization job

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-customization-job/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}/[a-z0-9]{12}$` | Amazon Resource Name (ARN) of the customization job. |
| `baseModelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | Amazon Resource Name (ARN) of the base model. |
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | Name of the customization job. |
| `status` | [ModelCustomizationJobStatus](shapes-2.md#modelcustomizationjobstatus) | yes |  | Status of the customization job. |
| `statusDetails` | [StatusDetails](shapes-3.md#statusdetails) | no |  | Details about the status of the data processing sub-task of the job. |
| `lastModifiedTime` | timestamp | no |  | Time that the customization job was last modified. |
| `creationTime` | timestamp | yes |  | Creation time of the custom model. |
| `endTime` | timestamp | no |  | Time that the customization job ended. |
| `customModelArn` | string | no | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | Amazon Resource Name (ARN) of the custom model. |
| `customModelName` | string | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | Name of the custom model. |
| `customizationType` | [CustomizationType](shapes-1.md#customizationtype) | no |  | Specifies whether to carry out continued pre-training of a model or whether to fine-tune it. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html). |

### ModelDataSource

- Kind: union
- The data source of the model to import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataSource` | [S3DataSource](shapes-3.md#s3datasource) | no |  | The Amazon S3 data source of the model to import. |

### ModelInvocationJobInputDataConfig

- Kind: union
- Details about the location of the input to the batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3InputDataConfig` | [ModelInvocationJobS3InputDataConfig](shapes-3.md#modelinvocationjobs3inputdataconfig) | no |  | Contains the configuration of the S3 location of the input data. |

### ModelInvocationJobS3InputDataConfig

- Kind: structure
- Contains the configuration of the S3 location of the input data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3InputFormat` | [S3InputFormat](shapes-3.md#s3inputformat) | no |  | The format of the input data. |
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 location of the input data. |
| `s3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the S3 bucket containing the input data. |

### ModelInvocationJobSummary

- Kind: structure
- A summary of a batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-invocation-job/[a-z0-9]{12})$` | The Amazon Resource Name (ARN) of the batch inference job. |
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]{1,63}(-*[a-zA-Z0-9\+\-\.]){0,63}$` | The name of the batch inference job. |
| `modelId` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-:]{1,63}/[a-z0-9]{12}$)\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$)\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$` | The unique identifier of the foundation model used for model inference. |
| `clientRequestToken` | string | no | length 1..256; pattern `^[a-zA-Z0-9]{1,256}(-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `roleArn` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the service role with permissions to carry out and manage batch inference. You can use the console to create a default service role or follow the steps at [Create a service role for batch inference](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-iam-sr.html). |
| `status` | [ModelInvocationJobStatus](shapes-2.md#modelinvocationjobstatus) | no |  | The status of the batch inference job.<br>The following statuses are possible:<br>- Submitted – This job has been submitted to a queue for validation.<br>- Validating – This job is being validated for the requirements described in [Format and upload your batch inference data](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-data.html). The criteria include the following:<br>- Your IAM service role has access to the Amazon S3 buckets containing your files.<br>- Your files are .jsonl files and each individual record is a JSON object in the correct format. Note that validation doesn't check if the `modelInput` value matches the request body for the model.<br>- Your files fulfill the requirements for file size and number of records. For more information, see [Quotas for Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html).<br>- Scheduled – This job has been validated and is now in a queue. The job will automatically start when it reaches its turn.<br>- Expired – This job timed out because it was scheduled but didn't begin before the set timeout duration. Submit a new job request.<br>- InProgress – This job has begun. You can start viewing the results in the output S3 location.<br>- Completed – This job has successfully completed. View the output files in the output S3 location.<br>- PartiallyCompleted – This job has partially completed. Not all of your records could be processed in time. View the output files in the output S3 location.<br>- Failed – This job has failed. Check the failure message for any further details. For further assistance, reach out to the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home/).<br>- Stopped – This job was stopped by a user.<br>- Stopping – This job is being stopped by a user. |
| `message` | string | no | length ..2048; sensitive | If the batch inference job failed, this field contains a message describing why the job failed. |
| `submitTime` | timestamp | yes |  | The time at which the batch inference job was submitted. |
| `lastModifiedTime` | timestamp | no |  | The time at which the batch inference job was last modified. |
| `endTime` | timestamp | no |  | The time at which the batch inference job ended. |
| `inputDataConfig` | [ModelInvocationJobInputDataConfig](shapes-3.md#modelinvocationjobinputdataconfig) | yes |  | Details about the location of the input to the batch inference job. |
| `outputDataConfig` | [ModelInvocationJobOutputDataConfig](shapes-2.md#modelinvocationjoboutputdataconfig) | yes |  | Details about the location of the output of the batch inference job. |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | no |  | The configuration of the Virtual Private Cloud (VPC) for the data in the batch inference job. For more information, see [Protect batch inference jobs using a VPC](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-vpc). |
| `timeoutDurationInHours` | integer | no | range 24..168 | The number of hours after which the batch inference job was set to time out. |
| `jobExpirationTime` | timestamp | no |  | The time at which the batch inference job times or timed out. |
| `modelInvocationType` | [ModelInvocationType](shapes-2.md#modelinvocationtype) | no |  | The invocation endpoint for ModelInvocationJob |
| `totalRecordCount` | long | no | range 0.. | The total number of records in the batch inference job. |
| `processedRecordCount` | long | no | range 0.. | The number of records that have been processed in the batch inference job. |
| `successRecordCount` | long | no | range 0.. | The number of records that were successfully processed in the batch inference job. |
| `errorRecordCount` | long | no | range 0.. | The number of records that failed to process in the batch inference job. |

### Offer

- Kind: structure
- An offer dictates usage terms for the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offerId` | string | no |  | Offer Id for a model offer. |
| `offerToken` | string | yes |  | Offer token. |
| `termDetails` | [TermDetails](shapes-3.md#termdetails) | yes |  | Details about the terms of the offer. |

### PromptRouterSummary

- Kind: structure
- Details about a prompt router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptRouterName` | string | yes | length 1..64; pattern `^([0-9a-zA-Z][ _-]?)+$` | The router's name. |
| `routingCriteria` | [RoutingCriteria](shapes-3.md#routingcriteria) | yes |  | The router's routing criteria. |
| `description` | string | no | length 1..200; pattern `^([0-9a-zA-Z:.][ _-]?)+$`; sensitive | The router's description. |
| `createdAt` | timestamp | no |  | When the router was created. |
| `updatedAt` | timestamp | no |  | When the router was updated. |
| `promptRouterArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:default-prompt-router/[a-zA-Z0-9-:.]+$` | The router's ARN. |
| `models` | list<[PromptRouterTargetModel](shapes-2.md#promptroutertargetmodel)> | yes |  | The router's models. |
| `fallbackModel` | [PromptRouterTargetModel](shapes-2.md#promptroutertargetmodel) | yes |  | The router's fallback model. |
| `status` | [PromptRouterStatus](shapes-2.md#promptrouterstatus) | yes |  | The router's status. |
| `type` | [PromptRouterType](shapes-2.md#promptroutertype) | yes |  | The summary's type. |

### RAGConfig

- Kind: union
- Contains configuration details for retrieval of information and response generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseConfig` | [KnowledgeBaseConfig](shapes-3.md#knowledgebaseconfig) | no |  | Contains configuration details for knowledge base retrieval and response generation. |
| `precomputedRagSourceConfig` | [EvaluationPrecomputedRagSourceConfig](shapes-2.md#evaluationprecomputedragsourceconfig) | no |  | Contains configuration details about the RAG source used to generate inference response data for a Knowledge Base evaluation job. |

### RFTConfig

- Kind: structure
- Configuration settings for reinforcement fine-tuning (RFT), including grader configuration and training hyperparameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `graderConfig` | [GraderConfig](shapes-2.md#graderconfig) | no |  | Configuration for the grader that evaluates model responses and provides reward signals during RFT training. |
| `hyperParameters` | [RFTHyperParameters](shapes-3.md#rfthyperparameters) | no |  | Hyperparameters that control the reinforcement fine-tuning training process, including learning rate, batch size, and epoch count. |

### RFTHyperParameters

- Kind: structure
- Hyperparameters for controlling the reinforcement fine-tuning training process, including learning settings and evaluation intervals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epochCount` | integer | no | range 1..50 | Number of training epochs to run during reinforcement fine-tuning. Higher values may improve performance but increase training time. |
| `batchSize` | integer | no | range 16..512 | Number of training samples processed in each batch during reinforcement fine-tuning (RFT) training. Larger batches may improve training stability. |
| `learningRate` | float | no | range 1e-07..0.001 | Learning rate for the reinforcement fine-tuning. Controls how quickly the model adapts to reward signals. |
| `maxPromptLength` | integer | no |  | Maximum length of input prompts during RFT training, measured in tokens. Longer prompts allow more context but increase memory usage and training-time. |
| `trainingSamplePerPrompt` | integer | no | range 2..16 | Number of response samples generated per prompt during RFT training. More samples provide better reward signal estimation. |
| `inferenceMaxTokens` | integer | no |  | Maximum number of tokens the model can generate in response to each prompt during RFT training. |
| `reasoningEffort` | [ReasoningEffort](shapes-3.md#reasoningeffort) | no |  | Level of reasoning effort applied during RFT training. Higher values may improve response quality but increase training time. |
| `evalInterval` | integer | no | range 1..100 | Interval between evaluation runs during RFT training, measured in training steps. More frequent evaluation provides better monitoring. |

### RatingScaleItem

- Kind: structure
- Defines the value and corresponding definition for one rating in a custom metric rating scale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | string | yes | length 1..100 | Defines the definition for one rating in a custom metric rating scale. |
| `value` | [RatingScaleItemValue](shapes-2.md#ratingscaleitemvalue) | yes |  | Defines the value for one rating in a custom metric rating scale. |

### ReasoningEffort

- Kind: enum

| Value | Description |
|---|---|
| `low` |  |
| `medium` |  |
| `high` |  |

### RegionAvailability

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `NOT_AVAILABLE` |  |

### RequestMetadataBaseFilters

- Kind: structure
- A mapping of a metadata key to a value that it should or should not equal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `equals` | map<string, string> | no | length 1..1; sensitive | Include results where the key equals the value. |
| `notEquals` | map<string, string> | no | length 1..1; sensitive | Include results where the key does not equal the value. |

### RequestMetadataFilters

- Kind: union
- Rules for filtering invocation logs. A filter can be a mapping of a metadata key to a value that it should or should not equal (a base filter), or a list of base filters that are all applied with `AND` or `OR` logical operators

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `equals` | map<string, string> | no | length 1..1; sensitive | Include results where the key equals the value. |
| `notEquals` | map<string, string> | no | length 1..1; sensitive | Include results where the key does not equal the value. |
| `andAll` | list<[RequestMetadataBaseFilters](shapes-3.md#requestmetadatabasefilters)> | no | length 1..16 | Include results where all of the based filters match. |
| `orAll` | list<[RequestMetadataBaseFilters](shapes-3.md#requestmetadatabasefilters)> | no | length 1..16 | Include results where any of the base filters match. |

### RerankingMetadataSelectionMode

- Kind: enum

| Value | Description |
|---|---|
| `SELECTIVE` |  |
| `ALL` |  |

### RerankingMetadataSelectiveModeConfiguration

- Kind: union
- Configuration for selectively including or excluding metadata fields during the reranking process. This allows you to control which metadata attributes are considered when reordering search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldsToInclude` | list<[FieldForReranking](shapes-2.md#fieldforreranking)> | no | length 1..100; sensitive | A list of metadata field names to explicitly include in the reranking process. Only these fields will be considered when reordering search results. This parameter cannot be used together with fieldsToExclude. |
| `fieldsToExclude` | list<[FieldForReranking](shapes-2.md#fieldforreranking)> | no | length 1..100; sensitive | A list of metadata field names to explicitly exclude from the reranking process. All metadata fields except these will be considered when reordering search results. This parameter cannot be used together with fieldsToInclude. |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- Thrown when attempting to delete or modify a resource that is currently being used by other resources or operations. For example, trying to delete an Automated Reasoning policy that is referenced by an active guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### RetrievalFilter

- Kind: union
- Specifies the filters to use on the metadata attributes/fields in the knowledge base data sources before returning results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `equals` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value matches the value in this object.<br>The following example would return data sources with an animal attribute whose value is 'cat': `"equals": { "key": "animal", "value": "cat" }` |
| `notEquals` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources that contain a metadata attribute whose name matches the key and whose value doesn't match the value in this object are returned.<br>The following example would return data sources that don't contain an animal attribute whose value is 'cat': `"notEquals": { "key": "animal", "value": "cat" }` |
| `greaterThan` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is greater than the value in this object.<br>The following example would return data sources with an year attribute whose value is greater than '1989': `"greaterThan": { "key": "year", "value": 1989 }` |
| `greaterThanOrEquals` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is greater than or equal to the value in this object.<br>The following example would return data sources with an year attribute whose value is greater than or equal to '1989': `"greaterThanOrEquals": { "key": "year", "value": 1989 }` |
| `lessThan` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is less than the value in this object.<br>The following example would return data sources with an year attribute whose value is less than to '1989': `"lessThan": { "key": "year", "value": 1989 }` |
| `lessThanOrEquals` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is less than or equal to the value in this object.<br>The following example would return data sources with an year attribute whose value is less than or equal to '1989': `"lessThanOrEquals": { "key": "year", "value": 1989 }` |
| `in` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is in the list specified in the value in this object.<br>The following example would return data sources with an animal attribute that is either 'cat' or 'dog': `"in": { "key": "animal", "value": ["cat", "dog"] }` |
| `notIn` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value isn't in the list specified in the value in this object.<br>The following example would return data sources whose animal attribute is neither 'cat' nor 'dog': `"notIn": { "key": "animal", "value": ["cat", "dog"] }` |
| `startsWith` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value starts with the value in this object. This filter is currently only supported for Amazon OpenSearch Serverless vector stores.<br>The following example would return data sources with an animal attribute starts with 'ca' (for example, 'cat' or 'camel'). `"startsWith": { "key": "animal", "value": "ca" }` |
| `listContains` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is a list that contains the value as one of its members.<br>The following example would return data sources with an animals attribute that is a list containing a cat member (for example, `["dog", "cat"]`): `"listContains": { "key": "animals", "value": "cat" }` |
| `stringContains` | [FilterAttribute](shapes-2.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the key and whose value is one of the following:<br>A string that contains the value as a substring. The following example would return data sources with an animal attribute that contains the substring at (for example, 'cat'): `"stringContains": { "key": "animal", "value": "at" }`<br>A list with a member that contains the value as a substring. The following example would return data sources with an animals attribute that is a list containing a member that contains the substring at (for example, `["dog", "cat"]`): `"stringContains": { "key": "animals", "value": "at" }` |
| `andAll` | list<[RetrievalFilter](shapes-3.md#retrievalfilter)> | no | length 2.. | Knowledge base data sources are returned if their metadata attributes fulfill all the filter conditions inside this list. |
| `orAll` | list<[RetrievalFilter](shapes-3.md#retrievalfilter)> | no | length 2.. | Knowledge base data sources are returned if their metadata attributes fulfill at least one of the filter conditions inside this list. |

### RetrieveAndGenerateConfiguration

- Kind: structure
- Contains configuration details for a knowledge base retrieval and response generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RetrieveAndGenerateType](shapes-3.md#retrieveandgeneratetype) | yes |  | The type of resource that contains your data for retrieving information and generating responses.<br>If you choose to use `EXTERNAL_SOURCES`, then currently only Claude 3 Sonnet models for knowledge bases are supported. |
| `knowledgeBaseConfiguration` | [KnowledgeBaseRetrieveAndGenerateConfiguration](shapes-3.md#knowledgebaseretrieveandgenerateconfiguration) | no |  | Contains configuration details for the knowledge base retrieval and response generation. |
| `externalSourcesConfiguration` | [ExternalSourcesRetrieveAndGenerateConfiguration](shapes-3.md#externalsourcesretrieveandgenerateconfiguration) | no |  | The configuration for the external source wrapper object in the `retrieveAndGenerate` function. |

### RetrieveAndGenerateType

- Kind: enum

| Value | Description |
|---|---|
| `KNOWLEDGE_BASE` |  |
| `EXTERNAL_SOURCES` |  |

### RetrieveConfig

- Kind: structure
- The configuration details for retrieving information from a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the knowledge base. |
| `knowledgeBaseRetrievalConfiguration` | [KnowledgeBaseRetrievalConfiguration](shapes-3.md#knowledgebaseretrievalconfiguration) | yes |  | Contains configuration details for knowledge base retrieval. |

### RoutingCriteria

- Kind: structure
- Routing criteria for a prompt router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseQualityDifference` | double | yes | range 0..100 | The criteria's response quality difference. |

### S3Config

- Kind: structure
- S3 configuration for storing log data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..63 | S3 bucket name. |
| `keyPrefix` | string | no | length ..1024 | S3 prefix. |

### S3DataSource

- Kind: structure
- The Amazon S3 data source of the model to import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The URI of the Amazon S3 data source. |

### S3InputFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSONL` |  |

### S3ObjectDoc

- Kind: structure
- The unique wrapper object of the document from the S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.{1,1024}$` | The S3 URI location for the wrapper object of the document. |

### SageMakerEndpoint

- Kind: structure
- Specifies the configuration for a Amazon SageMaker endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `initialInstanceCount` | integer | yes | range 1.. | The number of Amazon EC2 compute instances to deploy for initial endpoint creation. |
| `instanceType` | string | yes | length 1..50 | The Amazon EC2 compute instance type to deploy for hosting the model. |
| `executionRole` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The ARN of the IAM role that Amazon SageMaker can assume to access model artifacts and docker image for deployment on Amazon EC2 compute instances or for batch transform jobs. |
| `kmsEncryptionKey` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The Amazon Web Services KMS key that Amazon SageMaker uses to encrypt data on the storage volume attached to the Amazon EC2 compute instance that hosts the endpoint. |
| `vpc` | [VpcConfig](shapes-3.md#vpcconfig) | no |  | The VPC configuration for the endpoint. |

### SearchType

- Kind: enum

| Value | Description |
|---|---|
| `HYBRID` |  |
| `SEMANTIC` |  |

### SelectiveContentGuarding

- Kind: structure
- Selective content guarding controls for enforced guardrails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `system` | [SelectiveGuardingMode](shapes-3.md#selectiveguardingmode) | no |  | Selective guarding mode for system prompts." |
| `messages` | [SelectiveGuardingMode](shapes-3.md#selectiveguardingmode) | no |  | Selective guarding mode for user messages. |

### SelectiveGuardingMode

- Kind: enum

| Value | Description |
|---|---|
| `SELECTIVE` |  |
| `COMPREHENSIVE` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 400)
- The number of requests exceeds the service quota. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- Returned if the service cannot complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### SortByProvisionedModels

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### SortJobsBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### SortModelsBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `REGISTERED` |  |
| `INCOMPATIBLE_ENDPOINT` |  |

### StatusDetails

- Kind: structure
- For a Distillation job, the status details for sub-tasks of the job. Possible statuses for each sub-task include the following:<br>- NotStarted<br>- InProgress<br>- Completed<br>- Stopping<br>- Stopped<br>- Failed

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validationDetails` | [ValidationDetails](shapes-3.md#validationdetails) | no |  | The status details for the validation sub-task of the job. |
| `dataProcessingDetails` | [DataProcessingDetails](shapes-2.md#dataprocessingdetails) | no |  | The status details for the data processing sub-task of the job. |
| `trainingDetails` | [TrainingDetails](shapes-3.md#trainingdetails) | no |  | The status details for the training sub-task of the job. |

### SupportTerm

- Kind: structure
- Describes a support term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `refundPolicyDescription` | string | no |  | Describes the refund policy. |

### Tag

- Kind: structure
- Definition of the key/value pair for a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | Key for the tag. |
| `value` | string | yes | length 0..256; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | Value for the tag. |

### TeacherModelConfig

- Kind: structure
- Details about a teacher model used for model customization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `teacherModelIdentifier` | string | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:((:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$)\|([0-9]{12}:inference-profile/[a-zA-Z0-9-:.]+$)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})$` | The identifier of the teacher model. |
| `maxResponseLengthForInference` | integer | no |  | The maximum number of tokens requested when the customization job invokes the teacher model. |

### TermDetails

- Kind: structure
- Describes the usage terms of an offer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageBasedPricingTerm` | [PricingTerm](shapes-2.md#pricingterm) | yes |  |  |
| `legalTerm` | [LegalTerm](shapes-2.md#legalterm) | yes |  | Describes the legal terms. |
| `supportTerm` | [SupportTerm](shapes-3.md#supportterm) | yes |  | Describes the support terms. |
| `validityTerm` | [ValidityTerm](shapes-3.md#validityterm) | no |  | Describes the validity terms. |

### TextInferenceConfig

- Kind: structure
- The configuration details for text generation using a language model via the `RetrieveAndGenerate` function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `temperature` | float | no | range 0..1 | Controls the random-ness of text generated by the language model, influencing how much the model sticks to the most predictable next words versus exploring more surprising options. A lower temperature value (e.g. 0.2 or 0.3) makes model outputs more deterministic or predictable, while a higher temperature (e.g. 0.8 or 0.9) makes the outputs more creative or unpredictable. |
| `topP` | float | no | range 0..1 | A probability distribution threshold which controls what the model considers for the set of possible next tokens. The model will only consider the top p% of the probability distribution when generating the next token. |
| `maxTokens` | integer | no | range 0..65536 | The maximum number of tokens to generate in the output text. Do not use the minimum of 0 or the maximum of 65536. The limit values described here are arbitrary values, for actual values consult the limits defined by your specific model. |
| `stopSequences` | list<string> | no | length 0..4 | A list of sequences of characters that, if generated, will cause the model to stop generating further tokens. Do not use a minimum length of 1 or a maximum length of 1000. The limit values described here are arbitrary values, for actual values consult the limits defined by your specific model. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The number of requests exceeds the limit. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The request contains more tags than can be associated with a resource (50 tags per resource). The maximum number of tags includes both existing tags and those included in your current request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |
| `resourceName` | string | no | length 20..1011; pattern `(^[a-zA-Z0-9][a-zA-Z0-9\-]*$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported)/[a-z0-9]{12}$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:([0-9]{12}\|)((:(fine-tuning-job\|model-customization-job\|custom-model)/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12})$)\|(:guardrail/[a-z0-9]+$)\|(:automated-reasoning-policy/[a-zA-Z0-9]+(:[a-zA-Z0-9]+)?$)\|(:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)\|(:project/(proj_[a-z2-7]{20}\|default)$)\|(:(provisioned-model\|model-invocation-job\|model-evaluation-job\|evaluation-job\|model-import-job\|imported-model\|async-invoke\|provisioned-model-v2\|provisioned-model-reservation\|prompt-router\|custom-model-deployment)/[a-z0-9]{12}$)))` | The name of the resource with too many tags. |

### TrainingDataConfig

- Kind: structure
- S3 Location of the training data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | no | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 URI where the training data is stored. |
| `invocationLogsConfig` | [InvocationLogsConfig](shapes-3.md#invocationlogsconfig) | no |  | Settings for using invocation logs to customize a model. |

### TrainingDetails

- Kind: structure
- For a Distillation job, the status details for the training sub-task of the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [JobStatusDetails](shapes-2.md#jobstatusdetails) | no |  | The status of the training sub-task of the job. |
| `creationTime` | timestamp | no |  | The start time of the training sub-task of the job. |
| `lastModifiedTime` | timestamp | no |  | The latest update to the training sub-task of the job. |

### TrainingMetrics

- Kind: structure
- Metrics associated with the custom job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trainingLoss` | float | no |  | Loss metric associated with the custom job. |

### TrustedAccessProgramApplicationResult

- Kind: union
- Result of preparing an application. A provider handoff does not submit an application, grant eligibility, or change enrollment. Clients must tolerate unknown union members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerHandoff` | [TrustedAccessProgramProviderHandoff](shapes-3.md#trustedaccessprogramproviderhandoff) | no |  | Information for continuing the application with the provider. |

### TrustedAccessProgramOptIn

- Kind: enum
- Customer preference for a trusted access program. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `inherit` | Defer to a broader scope without accepting or declining the program at this scope. |
| `enabled` | Accept the program's terms and opt in at this scope. |
| `disabled` | Explicitly opt out at this scope. |

### TrustedAccessProgramProviderHandoff

- Kind: structure
- Information needed to continue an application with the provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enrollmentUrl` | string | no | length 1..4096; pattern `^https://[^\s]+$` | Provider intake URL. When present, open it and paste the complete application token into the provider's token field. Omitted when the provider receives the application token through a separate integration. |
| `applicationToken` | string | yes | length 1..; sensitive | Opaque token binding the application to the authenticated customer, requested program, and scope. |
| `applicationTokenExpiresAt` | timestamp | yes |  | Deadline for the provider to accept the application context. Start another application handoff if the token expires before acceptance. |

### TrustedAccessProgramScope

- Kind: enum
- Scope supplying a trusted access decision. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `organization` | The calling account's current organization. |
| `account` | The calling AWS account. |
| `project` | The named project addressed by the request. |
| `program_default` | Program fallback when no stored record decides the status. This is not a writable scope. |

### TrustedAccessProgramStatus

- Kind: enum
- Resolved participation status for a trusted access program. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `requestable` | No applicable approval or revocation exists. The status reason explains how to request access. |
| `eligible` | Approved with no resolved enabled or disabled preference, or qualified by a read-only automatic eligibility preview. |
| `enabled` | Approved and opted in for the evaluated context. |
| `disabled` | Approved and explicitly opted out at the deciding enrollment scope. |
| `revoked` | An applicable revocation removes eligibility. The saved opt-in preference is preserved. |

### TrustedAccessProgramSummary

- Kind: structure
- Program details and participation resolved for the calling account and optional named project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `programId` | string | yes | length 3..64; pattern `^[a-z0-9]+-[a-z0-9-]+$` | Identifier of the trusted access program. |
| `name` | string | yes | length 1..128 | Display name of the program. |
| `description` | string | yes |  | Description of the program and its effects on model access or data handling. |
| `providerName` | string | yes | length 1..20; pattern `^.*$` | Name of the model provider offering the program. |
| `detailsUrl` | string | yes | length 1..4096; pattern `^https://[^\s]+$` | URL with program details, terms, and instructions for obtaining access. |
| `enrollmentUrl` | string | no | length 1..4096; pattern `^https://[^\s]+$` | Provider application intake URL. Omitted when the program has no customer-facing intake URL. |
| `status` | [TrustedAccessProgramStatus](shapes-3.md#trustedaccessprogramstatus) | yes |  | Participation status resolved for the account and optional project context. |
| `statusReason` | string | no |  | Nonempty explanation for requestable or revoked status. Omitted for other statuses. |
| `source` | [TrustedAccessProgramScope](shapes-3.md#trustedaccessprogramscope) | yes |  | Scope deciding the status. This can differ from the scope supplying the resolved opt-in preference and enrollment timestamps. |
| `eligibilityScope` | [TrustedAccessProgramScope](shapes-3.md#trustedaccessprogramscope) | no |  | Scope supplying the applicable approval or most-specific revocation. Omitted when no approval or revocation applies. |
| `resolvedFor` | [TrustedAccessResolutionContext](shapes-3.md#trustedaccessresolutioncontext) | yes |  | Account and optional project context for which participation was resolved. |
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | yes |  | Resolved customer preference, preserved independently of eligibility, including while revoked. |
| `updatedAt` | timestamp | no |  | Last change to the enrollment supplying the resolved opt-in. Present for enabled or disabled, including while revoked; omitted for inherit. |

### TrustedAccessResolutionContext

- Kind: structure
- Account and optional project context evaluated when resolving a trusted access program's status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | AWS account for which the program status was resolved, including applicable organization settings. |
| `projectArn` | string | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | The canonical ARN of the authorized named project for which participation was resolved. Omitted when the request has no project context. |

### ValidationDataConfig

- Kind: structure
- Array of up to 10 validators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validators` | list<[Validator](shapes-3.md#validator)> | yes | length ..10 | Information about the validators. |

### ValidationDetails

- Kind: structure
- For a Distillation job, the status details for the validation sub-task of the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [JobStatusDetails](shapes-2.md#jobstatusdetails) | no |  | The status of the validation sub-task of the job. |
| `creationTime` | timestamp | no |  | The start time of the validation sub-task of the job. |
| `lastModifiedTime` | timestamp | no |  | The latest update to the validation sub-task of the job. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Input validation failed. Check your request parameters and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### Validator

- Kind: structure
- Information about a validator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 URI where the validation data is stored. |

### ValidatorMetric

- Kind: structure
- The metric for the validator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validationLoss` | float | no |  | The validation loss associated with this validator. |

### ValidityTerm

- Kind: structure
- Describes the validity terms.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agreementDuration` | string | no |  | Describes the agreement duration. |

### VectorSearchBedrockRerankingConfiguration

- Kind: structure
- Configuration for using Amazon Bedrock foundation models to rerank Knowledge Base vector search results. This enables more sophisticated relevance ranking using large language models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [VectorSearchBedrockRerankingModelConfiguration](shapes-3.md#vectorsearchbedrockrerankingmodelconfiguration) | yes |  | Configuration for the Amazon Bedrock foundation model used for reranking. This includes the model ARN and any additional request fields required by the model. |
| `numberOfRerankedResults` | integer | no | range 1..100 | The maximum number of results to rerank. This limits how many of the initial vector search results will be processed by the reranking model. A smaller number improves performance but may exclude potentially relevant results. |
| `metadataConfiguration` | [MetadataConfigurationForReranking](shapes-3.md#metadataconfigurationforreranking) | no |  | Configuration for how document metadata should be used during the reranking process. This determines which metadata fields are included when reordering search results. |

### VectorSearchBedrockRerankingModelConfiguration

- Kind: structure
- Configuration for the Amazon Bedrock foundation model used for reranking vector search results. This specifies which model to use and any additional parameters required by the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/(.*))?$` | The Amazon Resource Name (ARN) of the foundation model to use for reranking. This model processes the query and search results to determine a more relevant ordering. |
| `additionalModelRequestFields` | map<string, document> | no |  | A list of additional fields to include in the model request during reranking. These fields provide extra context or configuration options specific to the selected foundation model. |

### VectorSearchRerankingConfiguration

- Kind: structure
- Configuration for reranking vector search results to improve relevance. Reranking applies additional relevance models to reorder the initial vector search results based on more sophisticated criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [VectorSearchRerankingConfigurationType](shapes-3.md#vectorsearchrerankingconfigurationtype) | yes |  | The type of reranking to apply to vector search results. Currently, the only supported value is BEDROCK, which uses Amazon Bedrock foundation models for reranking. |
| `bedrockRerankingConfiguration` | [VectorSearchBedrockRerankingConfiguration](shapes-3.md#vectorsearchbedrockrerankingconfiguration) | no |  | Configuration for using Amazon Bedrock foundation models to rerank search results. This is required when the reranking type is set to BEDROCK. |

### VectorSearchRerankingConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `BEDROCK_RERANKING_MODEL` |  |

### VpcConfig

- Kind: structure
- The configuration of a virtual private cloud (VPC). For more information, see [Protect your data using Amazon Virtual Private Cloud and Amazon Web Services PrivateLink](https://docs.aws.amazon.com/bedrock/latest/userguide/usingVPC.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | yes | length 1..16 | An array of IDs for each subnet in the VPC to use. |
| `securityGroupIds` | list<string> | yes | length 1..5 | An array of IDs for each security group in the VPC to use. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AccountEnforcedGuardrailOutputConfiguration`: `inputTags` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is being deprecated and will be removed once customers transition their existing policies to the new schema.", since "2026-04-03").

## Related

- [README](README.md)
