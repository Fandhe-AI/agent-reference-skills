---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json
---

# Agents for Amazon Bedrock data types (bedrock-agent) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json#L15253-L15259 (shape `MissingEndingNodesFlowValidationDetails`, lines 15253-15259 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagent#MissingEndingNodesFlowValidationDetails": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Details about missing ending nodes (such as FlowOutputNode) in the flow.</p>"
      }
    },
```

## Options / Props

### APISchema

- Kind: union
- Contains details about the OpenAPI schema for the action group. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). You can either include the schema directly in the `payload` field or you can upload it to an S3 bucket and specify the S3 bucket location in the `s3` field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Identifier](shapes-2.md#s3identifier) | no |  | Contains details about the S3 object containing the OpenAPI schema for the action group. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). |
| `payload` | string | no | sensitive | The JSON or YAML-formatted payload defining the OpenAPI schema for the action group. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). |

### Agent

- Kind: structure
- Contains details about an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the agent. |
| `agentArn` | string | yes | length ..2048; pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the agent. |
| `agentVersion` | string | yes | length 5..5; pattern `^DRAFT$` | The version of the agent. |
| `clientToken` | string | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `instruction` | string | no | length 40..4000; sensitive | Instructions that tell the agent what it should do and how it should interact with users. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | yes |  | The status of the agent and whether it is ready for use. The following statuses are possible:<br>- CREATING – The agent is being created.<br>- PREPARING – The agent is being prepared.<br>- PREPARED – The agent is prepared and ready to be invoked.<br>- NOT_PREPARED – The agent has been created but not yet prepared.<br>- FAILED – The agent API operation failed.<br>- UPDATING – The agent is being updated.<br>- DELETING – The agent is being deleted. |
| `foundationModel` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The foundation model used for orchestration by the agent. |
| `description` | string | no | length 1..200 | The description of the agent. |
| `orchestrationType` | [OrchestrationType](shapes-2.md#orchestrationtype) | no |  | Specifies the orchestration strategy for the agent. |
| `customOrchestration` | [CustomOrchestration](shapes-2.md#customorchestration) | no |  | Contains custom orchestration configurations for the agent. |
| `idleSessionTTLInSeconds` | integer | yes | range 60..5400 | The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout. |
| `agentResourceRoleArn` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent. |
| `customerEncryptionKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that encrypts the agent. |
| `createdAt` | timestamp | yes |  | The time at which the agent was created. |
| `updatedAt` | timestamp | yes |  | The time at which the agent was last updated. |
| `preparedAt` | timestamp | no |  | The time at which the agent was last prepared. |
| `failureReasons` | list<string> | no | length ..2048 | Contains reasons that the agent-related API that you invoked failed. |
| `recommendedActions` | list<string> | no | length ..2048 | Contains recommended actions to take for the agent-related API that you invoked to succeed. |
| `promptOverrideConfiguration` | [PromptOverrideConfiguration](shapes-2.md#promptoverrideconfiguration) | no | sensitive | Contains configurations to override prompt templates in different parts of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html). |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | Details about the guardrail associated with the agent. |
| `memoryConfiguration` | [MemoryConfiguration](shapes-2.md#memoryconfiguration) | no |  | Contains memory configuration for the agent. |
| `agentCollaboration` | [AgentCollaboration](shapes-1.md#agentcollaboration) | no |  | The agent's collaboration settings. |

### AgentCollaborator

- Kind: structure
- An agent collaborator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's agent ID. |
| `agentVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The collaborator's agent version. |
| `agentDescriptor` | [AgentDescriptor](shapes-1.md#agentdescriptor) | yes |  | The collaborator's agent descriptor. |
| `collaboratorId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's collaborator ID. |
| `collaborationInstruction` | string | yes | length 1..4000; sensitive | The collaborator's instructions. |
| `collaboratorName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The collaborator's collaborator name. |
| `createdAt` | timestamp | yes |  | When the collaborator was created. |
| `lastUpdatedAt` | timestamp | yes |  | When the collaborator was updated. |
| `relayConversationHistory` | [RelayConversationHistory](shapes-2.md#relayconversationhistory) | no |  | The collaborator's relay conversation history. |
| `clientToken` | string | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | The collaborator's client token. |

### AgentCollaboratorSummary

- Kind: structure
- An agent collaborator summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's agent ID. |
| `agentVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The collaborator's agent version. |
| `collaboratorId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's ID. |
| `agentDescriptor` | [AgentDescriptor](shapes-1.md#agentdescriptor) | yes |  | The collaborator's agent descriptor. |
| `collaborationInstruction` | string | yes | length 1..4000; sensitive | The collaborator's collaboration instruction. |
| `relayConversationHistory` | [RelayConversationHistory](shapes-2.md#relayconversationhistory) | yes |  | The collaborator's relay conversation history. |
| `collaboratorName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The collaborator's name. |
| `createdAt` | timestamp | yes |  | When the collaborator was created. |
| `lastUpdatedAt` | timestamp | yes |  | When the collaborator was last updated. |

### AgentVersion

- Kind: structure
- Contains details about a version of an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the version belongs to. |
| `agentName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the agent that the version belongs to. |
| `agentArn` | string | yes | length ..2048; pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the agent that the version belongs to. |
| `version` | string | yes | pattern `^[0-9]{1,5}$` | The version number. |
| `instruction` | string | no | length 40..4000; sensitive | The instructions provided to the agent. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | yes |  | The status of the agent that the version belongs to. |
| `foundationModel` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The foundation model that the version invokes. |
| `description` | string | no | length 1..200 | The description of the version. |
| `idleSessionTTLInSeconds` | integer | yes | range 60..5400 | The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout. |
| `agentResourceRoleArn` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent. |
| `customerEncryptionKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that encrypts the agent. |
| `createdAt` | timestamp | yes |  | The time at which the version was created. |
| `updatedAt` | timestamp | yes |  | The time at which the version was last updated. |
| `failureReasons` | list<string> | no | length ..2048 | A list of reasons that the API operation on the version failed. |
| `recommendedActions` | list<string> | no | length ..2048 | A list of recommended actions to take for the failed API operation on the version to succeed. |
| `promptOverrideConfiguration` | [PromptOverrideConfiguration](shapes-2.md#promptoverrideconfiguration) | no | sensitive | Contains configurations to override prompt templates in different parts of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html). |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | Details about the guardrail associated with the agent. |
| `memoryConfiguration` | [MemoryConfiguration](shapes-2.md#memoryconfiguration) | no |  | Contains details of the memory configuration on the version of the agent. |
| `agentCollaboration` | [AgentCollaboration](shapes-1.md#agentcollaboration) | no |  | The agent's collaboration settings. |

### BedrockDataAutomationConfiguration

- Kind: structure
- Contains configurations for using Amazon Bedrock Data Automation as the parser for ingesting your data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parsingModality` | [ParsingModality](shapes-2.md#parsingmodality) | no |  | Specifies whether to enable parsing of multimodal data, including both text and/or images. |

### BedrockFoundationModelConfiguration

- Kind: structure
- Settings for a foundation model used to parse documents for a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN of the foundation model to use for parsing. |
| `parsingPrompt` | [ParsingPrompt](shapes-2.md#parsingprompt) | no |  | Instructions for interpreting the contents of a document. |
| `parsingModality` | [ParsingModality](shapes-2.md#parsingmodality) | no |  | Specifies whether to enable parsing of multimodal data, including both text and/or images. |

### ChunkingConfiguration

- Kind: structure
- Details about how to chunk the documents in the data source. A chunk refers to an excerpt from a data source that is returned when the knowledge base that it belongs to is queried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunkingStrategy` | [ChunkingStrategy](shapes-1.md#chunkingstrategy) | yes |  | Knowledge base can split your source data into chunks. A chunk refers to an excerpt from a data source that is returned when the knowledge base that it belongs to is queried. You have the following options for chunking your data. If you opt for `NONE`, then you may want to pre-process your files by splitting them up such that each file corresponds to a chunk.<br>- `FIXED_SIZE` – Amazon Bedrock splits your source data into chunks of the approximate size that you set in the `fixedSizeChunkingConfiguration`.<br>- `HIERARCHICAL` – Split documents into layers of chunks where the first layer contains large chunks, and the second layer contains smaller chunks derived from the first layer.<br>- `SEMANTIC` – Split documents into chunks based on groups of similar content derived with natural language processing.<br>- `NONE` – Amazon Bedrock treats each file as one chunk. If you choose this option, you may want to pre-process your documents by splitting them into separate files. |
| `fixedSizeChunkingConfiguration` | [FixedSizeChunkingConfiguration](shapes-1.md#fixedsizechunkingconfiguration) | no |  | Configurations for when you choose fixed-size chunking. If you set the `chunkingStrategy` as `NONE`, exclude this field. |
| `hierarchicalChunkingConfiguration` | [HierarchicalChunkingConfiguration](shapes-1.md#hierarchicalchunkingconfiguration) | no |  | Settings for hierarchical document chunking for a data source. Hierarchical chunking splits documents into layers of chunks where the first layer contains large chunks, and the second layer contains smaller chunks derived from the first layer. |
| `semanticChunkingConfiguration` | [SemanticChunkingConfiguration](shapes-2.md#semanticchunkingconfiguration) | no |  | Settings for semantic document chunking for a data source. Semantic chunking splits a document into into smaller documents based on groups of similar content derived from the text with natural language processing. |

### ConfluenceCrawlerConfiguration

- Kind: structure
- The configuration of the Confluence content. For example, configuring specific types of Confluence content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterConfiguration` | [CrawlFilterConfiguration](shapes-2.md#crawlfilterconfiguration) | no |  | The configuration of filtering the Confluence content. For example, configuring regular expression patterns to include or exclude certain content. |

### ConfluenceDataSourceConfiguration

- Kind: structure
- The configuration information to connect to Confluence as your data source for self-managed knowledge bases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [ConfluenceSourceConfiguration](shapes-1.md#confluencesourceconfiguration) | yes |  | The endpoint information to connect to your Confluence data source. |
| `crawlerConfiguration` | [ConfluenceCrawlerConfiguration](shapes-2.md#confluencecrawlerconfiguration) | no |  | The configuration of the Confluence content. For example, configuring specific types of Confluence content. |

### CrawlFilterConfiguration

- Kind: structure
- The configuration of filtering the data source content. For example, configuring regular expression patterns to include or exclude certain content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CrawlFilterConfigurationType](shapes-1.md#crawlfilterconfigurationtype) | yes |  | The type of filtering that you want to apply to certain objects or content of the data source. For example, the `PATTERN` type is regular expression patterns you can apply to filter your content. |
| `patternObjectFilter` | [PatternObjectFilterConfiguration](shapes-2.md#patternobjectfilterconfiguration) | no |  | The configuration of filtering certain objects or content types of the data source. |

### CustomOrchestration

- Kind: structure
- Details of custom orchestration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executor` | [OrchestrationExecutor](shapes-2.md#orchestrationexecutor) | no |  | The structure of the executor invoking the actions in custom orchestration. |

### DocumentIdentifier

- Kind: structure
- Contains information that identifies the document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceType` | [ContentDataSourceType](shapes-1.md#contentdatasourcetype) | yes |  | The type of data source connected to the knowledge base that contains the document. |
| `s3` | [S3Location](shapes-2.md#s3location) | no |  | Contains information that identifies the document in an S3 data source. |
| `custom` | [CustomDocumentIdentifier](shapes-1.md#customdocumentidentifier) | no |  | Contains information that identifies the document in a custom data source. |

### DocumentMetadata

- Kind: structure
- Contains information about the metadata associate with the content to ingest into a knowledge base. Choose a `type` and include the field that corresponds to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MetadataSourceType](shapes-1.md#metadatasourcetype) | yes |  | The type of the source source from which to add metadata. |
| `inlineAttributes` | list<[MetadataAttribute](shapes-2.md#metadataattribute)> | no | length 1..50 | An array of objects, each of which defines a metadata attribute to associate with the content to ingest. You define the attributes inline. |
| `s3Location` | [CustomS3Location](shapes-1.md#customs3location) | no |  | The Amazon S3 location of the file containing metadata to associate with the content to ingest. |
| `accessControlList` | list<[DocumentAccessControlEntry](shapes-1.md#documentaccesscontrolentry)> | no | length 1.. | Access control list for the document. Used when metadata type is IN_LINE_ATTRIBUTE. |

### IngestionJobSortBy

- Kind: structure
- The parameters of sorting the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [IngestionJobSortByAttribute](shapes-1.md#ingestionjobsortbyattribute) | yes |  | The name of field or attribute to apply sorting of data. |
| `order` | [SortOrder](shapes-2.md#sortorder) | yes |  | The order for sorting the data. |

### IntermediateStorage

- Kind: structure
- A location for storing content from data sources temporarily as it is processed by custom components in the ingestion pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | [S3Location](shapes-2.md#s3location) | yes |  | An S3 bucket path. |

### KnowledgeBaseDocumentDetail

- Kind: structure
- Contains the details for a document that was ingested or deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The identifier of the knowledge base that the document was ingested into or deleted from. |
| `dataSourceId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The identifier of the data source connected to the knowledge base that the document was ingested into or deleted from. |
| `status` | [DocumentStatus](shapes-1.md#documentstatus) | yes |  | The ingestion status of the document. The following statuses are possible:<br>- STARTING – You submitted the ingestion job containing the document.<br>- PENDING – The document is waiting to be ingested.<br>- IN_PROGRESS – The document is being ingested.<br>- INDEXED – The document was successfully indexed.<br>- PARTIALLY_INDEXED – The document was partially indexed.<br>- METADATA_PARTIALLY_INDEXED – You submitted metadata for an existing document and it was partially indexed.<br>- METADATA_UPDATE_FAILED – You submitted a metadata update for an existing document but it failed.<br>- FAILED – The document failed to be ingested.<br>- NOT_FOUND – The document wasn't found.<br>- IGNORED – The document was ignored during ingestion.<br>- DELETING – You submitted the delete job containing the document.<br>- DELETE_IN_PROGRESS – The document is being deleted. |
| `identifier` | [DocumentIdentifier](shapes-2.md#documentidentifier) | yes |  | Contains information that identifies the document. |
| `statusReason` | string | no |  | The reason for the status. Appears alongside the status `IGNORED`. |
| `updatedAt` | timestamp | no |  | The date and time at which the document was last updated. |

### KnowledgeBaseOrchestrationConfiguration

- Kind: structure
- Configures how the knowledge base orchestrates the retrieval and generation process, allowing for customization of prompts, inference parameters, and performance settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptTemplate` | [KnowledgeBasePromptTemplate](shapes-1.md#knowledgebaseprompttemplate) | no |  | A custom prompt template for orchestrating the retrieval and generation process. |
| `inferenceConfig` | [PromptInferenceConfiguration](shapes-2.md#promptinferenceconfiguration) | no |  | Contains inference configurations for the prompt. |
| `additionalModelRequestFields` | map<string, document> | no |  | The additional model-specific request parameters as key-value pairs to be included in the request to the foundation model. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The performance configuration options for the knowledge base retrieval and generation process. |

### MemoryConfiguration

- Kind: structure
- Details of the memory configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabledMemoryTypes` | list<[MemoryType](shapes-1.md#memorytype)> | yes | length 1..1 | The type of memory that is stored. |
| `storageDays` | integer | no | range 0..365; model default `30` | The number of days the agent is configured to retain the conversational context. |
| `sessionSummaryConfiguration` | [SessionSummaryConfiguration](shapes-2.md#sessionsummaryconfiguration) | no |  | Contains the configuration for SESSION_SUMMARY memory type enabled for the agent. |

### MetadataAttribute

- Kind: structure
- Contains information about a metadata attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..200; sensitive | The key of the metadata attribute. |
| `value` | [MetadataAttributeValue](shapes-1.md#metadataattributevalue) | yes |  | Contains the value of the metadata attribute. |

### MetadataConfiguration

- Kind: structure
- Contains the configuration of a single custom metadata field in a knowledge base, including its name, data type, and whether the field is searchable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$`; sensitive | The name of the custom metadata field. |
| `type` | [FieldType](shapes-1.md#fieldtype) | yes |  | The data type of the custom metadata field. Valid values are `STRING` and `STRING_LIST`. |
| `searchability` | [SearchableStatus](shapes-2.md#searchablestatus) | yes |  | Specifies whether the custom metadata field is searchable. Valid values:<br>- `ENABLED` – The field is searchable.<br>- `DISABLED` – The field is not searchable. |

### MetadataConfigurationForReranking

- Kind: structure
- Specifies how metadata fields should be handled during the reranking process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selectionMode` | [RerankingMetadataSelectionMode](shapes-2.md#rerankingmetadataselectionmode) | yes |  | The mode for selecting metadata fields for reranking. |
| `selectiveModeConfiguration` | [RerankingMetadataSelectiveModeConfiguration](shapes-2.md#rerankingmetadataselectivemodeconfiguration) | no |  | The configuration for selective metadata field inclusion or exclusion during reranking. |

### MismatchedNodeInputTypeFlowValidationDetails

- Kind: structure
- Details about mismatched input data types in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the input with the mismatched data type. |
| `input` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the input with the mismatched data type. |
| `expectedType` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | yes |  | The expected data type for the node input. |

### MismatchedNodeOutputTypeFlowValidationDetails

- Kind: structure
- Details about mismatched output data types in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the output with the mismatched data type. |
| `output` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the output with the mismatched data type. |
| `expectedType` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | yes |  | The expected data type for the node output. |

### MissingConnectionConfigurationFlowValidationDetails

- Kind: structure
- Details about a connection missing required configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection missing configuration. |

### MissingDefaultConditionFlowValidationDetails

- Kind: structure
- Details about a missing default condition in a conditional node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node missing the default condition. |

### MissingEndingNodesFlowValidationDetails

- Kind: structure
- Details about missing ending nodes (such as FlowOutputNode) in the flow.

(no members)

### MissingLoopControllerNodeFlowValidationDetails

- Kind: structure
- Details about a flow that's missing a required `LoopController` node in a DoWhile loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loopNode` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The DoWhile loop in a flow that's missing a required `LoopController` node. |

### MissingLoopInputNodeFlowValidationDetails

- Kind: structure
- Details about a flow that's missing a required `LoopInput` node in a DoWhile loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loopNode` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The DoWhile loop in a flow that's missing a required `LoopInput` node. |

### MissingNodeConfigurationFlowValidationDetails

- Kind: structure
- Details about a node missing a required configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node missing a required configuration. |

### MissingNodeInputFlowValidationDetails

- Kind: structure
- Details about a missing required input in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node missing the required input. |
| `input` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the missing input. |

### MissingNodeOutputFlowValidationDetails

- Kind: structure
- Details about a missing required output in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node missing the required output. |
| `output` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the missing output. |

### MissingStartingNodesFlowValidationDetails

- Kind: structure
- Details about missing starting nodes (such as FlowInputNode) in the flow.

(no members)

### MongoDbAtlasConfiguration

- Kind: structure
- Contains details about the storage configuration of the knowledge base in MongoDB Atlas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | length ..2048; pattern `^.*$` | The endpoint URL of your MongoDB Atlas cluster for your knowledge base. |
| `databaseName` | string | yes | length ..63; pattern `^.*$` | The database name in your MongoDB Atlas cluster for your knowledge base. |
| `collectionName` | string | yes | length ..63; pattern `^.*$` | The collection name of the knowledge base in MongoDB Atlas. |
| `vectorIndexName` | string | yes | length ..2048; pattern `^.*$` | The name of the MongoDB Atlas vector search index. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that contains user credentials for your MongoDB Atlas cluster. |
| `fieldMapping` | [MongoDbAtlasFieldMapping](shapes-2.md#mongodbatlasfieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |
| `endpointServiceName` | string | no | length 1..255; pattern `^(?:arn:aws(?:-us-gov\|-cn\|-iso\|-iso-[a-z])*:.+:.*:\d+:.+/.+$\|[a-zA-Z0-9*]+[a-zA-Z0-9._-]*)$` | The name of the VPC endpoint service in your account that is connected to your MongoDB Atlas cluster. |
| `textIndexName` | string | no | length ..2048; pattern `^.*$` | The name of the text search index in the MongoDB collection. This is required for using the hybrid search feature. |

### MongoDbAtlasFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources. |
| `textField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |

### MonthlySchedule

- Kind: structure
- A monthly sync on a specified day of the month.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfMonth` | [DayOfMonth](shapes-1.md#dayofmonth) | yes |  | The day of the month on which the monthly sync runs. |

### MultipleLoopControllerNodesFlowValidationDetails

- Kind: structure
- Details about a flow that contains multiple `LoopController` nodes in a DoWhile loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loopNode` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The DoWhile loop in a flow that contains multiple `LoopController` nodes. |

### MultipleLoopInputNodesFlowValidationDetails

- Kind: structure
- Details about a flow that contains multiple `LoopInput` nodes in a DoWhile loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loopNode` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The DoWhile loop in a flow that contains multiple `LoopInput` nodes. |

### MultipleNodeInputConnectionsFlowValidationDetails

- Kind: structure
- Details about multiple connections to a single node input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the input with multiple connections. |
| `input` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the input with multiple connections to it. |

### NeptuneAnalyticsConfiguration

- Kind: structure
- Contains details about the storage configuration of the knowledge base in Amazon Neptune Analytics. For more information, see [Create a vector index in Amazon Neptune Analytics](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-neptune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `graphArn` | string | yes | length 1..255; pattern `^arn:aws(\|-cn\|-us-gov):neptune-graph:[a-zA-Z0-9-]*:[0-9]{12}:graph/g-[a-zA-Z0-9]{10}$`; sensitive | The Amazon Resource Name (ARN) of the Neptune Analytics vector store. |
| `fieldMapping` | [NeptuneAnalyticsFieldMapping](shapes-2.md#neptuneanalyticsfieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |

### NeptuneAnalyticsFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |

### OpenSearchManagedClusterConfiguration

- Kind: structure
- Contains details about the Managed Cluster configuration of the knowledge base in Amazon OpenSearch Service. For more information, see [Create a vector index in OpenSearch Managed Cluster](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-osm.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainEndpoint` | string | yes | length ..2048; pattern `^https://.*$` | The endpoint URL the OpenSearch domain. |
| `domainArn` | string | yes | length ..2048; pattern `^arn:aws(\|-cn\|-us-gov\|-iso):es:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:domain/[a-z][a-z0-9-]{3,28}$` | The Amazon Resource Name (ARN) of the OpenSearch domain. |
| `vectorIndexName` | string | yes | length 1..2048; pattern `^(?![\-_+.])[a-z0-9][a-z0-9\-_\.]*$`; sensitive | The name of the vector store. |
| `fieldMapping` | [OpenSearchManagedClusterFieldMapping](shapes-2.md#opensearchmanagedclusterfieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |

### OpenSearchManagedClusterFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources. |
| `textField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |

### OpenSearchServerlessConfiguration

- Kind: structure
- Contains details about the storage configuration of the knowledge base in Amazon OpenSearch Service. For more information, see [Create a vector index in Amazon OpenSearch Service](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-oss.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionArn` | string | yes | length ..2048; pattern `^arn:aws:aoss:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:collection/[a-z0-9-]{3,32}$` | The Amazon Resource Name (ARN) of the OpenSearch Service vector store. |
| `vectorIndexName` | string | yes | length ..2048; pattern `^.*$` | The name of the vector store. |
| `fieldMapping` | [OpenSearchServerlessFieldMapping](shapes-2.md#opensearchserverlessfieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |

### OpenSearchServerlessFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources. |
| `textField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |

### OrchestrationExecutor

- Kind: union
- Contains details about the Lambda function containing the orchestration logic carried out upon invoking the custom orchestration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | string | no | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action. |

### OrchestrationType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `CUSTOM_ORCHESTRATION` |  |

### OutputFlowNodeConfiguration

- Kind: structure
- Contains configurations for an output flow node in the flow. You specify the data type expected for the input into the node in the `type` field and how to return the final output in the `expression` field.

(no members)

### ParsingConfiguration

- Kind: structure
- Settings for parsing document contents. If you exclude this field, the default parser converts the contents of each document into text before splitting it into chunks. Specify the parsing strategy to use in the `parsingStrategy` field and include the relevant configuration, or omit it to use the Amazon Bedrock default parser. For more information, see [Parsing options for your data source](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-advanced-parsing.html).<br>Note:<br>If you specify `BEDROCK_DATA_AUTOMATION` or `BEDROCK_FOUNDATION_MODEL` and it fails to parse a file, the Amazon Bedrock default parser will be used instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parsingStrategy` | [ParsingStrategy](shapes-2.md#parsingstrategy) | yes |  | The parsing strategy for the data source.<br>For managed knowledge bases, the strategy that you can select depends on the embedding model that your knowledge base uses:<br>- If your knowledge base uses a native multimodal embedding model, specify `MULTI_MODAL_EMBEDDINGS`. With this strategy, files are sent directly to the embedding model instead of being parsed into text. This is the only strategy that is supported for these knowledge bases.<br>- Otherwise, specify `SMART_PARSING`.<br>For more information, see [Customize ingestion for managed knowledge bases](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-customize-ingestion.html). |
| `bedrockFoundationModelConfiguration` | [BedrockFoundationModelConfiguration](shapes-2.md#bedrockfoundationmodelconfiguration) | no |  | If you specify `BEDROCK_FOUNDATION_MODEL` as the parsing strategy for ingesting your data source, use this object to modify configurations for using a foundation model to parse documents. |
| `bedrockDataAutomationConfiguration` | [BedrockDataAutomationConfiguration](shapes-2.md#bedrockdataautomationconfiguration) | no |  | If you specify `BEDROCK_DATA_AUTOMATION` as the parsing strategy for ingesting your data source, use this object to modify configurations for using the Amazon Bedrock Data Automation parser. |

### ParsingModality

- Kind: enum

| Value | Description |
|---|---|
| `MULTIMODAL` |  |

### ParsingPrompt

- Kind: structure
- Instructions for interpreting the contents of a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parsingPromptText` | string | yes | length 1..10000 | Instructions for interpreting the contents of a document. |

### ParsingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `BEDROCK_FOUNDATION_MODEL` |  |
| `BEDROCK_DATA_AUTOMATION` |  |
| `SMART_PARSING` |  |
| `MULTI_MODAL_EMBEDDINGS` |  |

### PatternObjectFilter

- Kind: structure
- The specific filters applied to your data source content. You can filter out or include certain content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectType` | string | yes | length 1..50; sensitive | The supported object type or content type of the data source. |
| `inclusionFilters` | list<string> | no | length 1..25; sensitive | A list of one or more inclusion regular expression patterns to include certain object types that adhere to the pattern. If you specify an inclusion and exclusion filter/pattern and both match a document, the exclusion filter takes precedence and the document isn’t crawled. |
| `exclusionFilters` | list<string> | no | length 1..25; sensitive | A list of one or more exclusion regular expression patterns to exclude certain object types that adhere to the pattern. If you specify an inclusion and exclusion filter/pattern and both match a document, the exclusion filter takes precedence and the document isn’t crawled. |

### PatternObjectFilterConfiguration

- Kind: structure
- The configuration of filtering certain objects or content types of the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[PatternObjectFilter](shapes-2.md#patternobjectfilter)> | yes | length 1..25; sensitive | The configuration of specific filters applied to your data source content. You can filter out or include certain content. |

### PerformanceConfigLatency

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `optimized` |  |

### PerformanceConfiguration

- Kind: structure
- The performance-related configuration options for the knowledge base retrieval and generation process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | no | model default `"standard"` | The latency optimization setting. |

### PineconeConfiguration

- Kind: structure
- Contains details about the storage configuration of the knowledge base in Pinecone. For more information, see [Create a vector index in Pinecone](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-pinecone.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionString` | string | yes | length ..2048; pattern `^.*$` | The endpoint URL for your index management page. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that is linked to your Pinecone API key. |
| `namespace` | string | no | length ..2048; pattern `^.*$` | The namespace to be used to write new data to your database. |
| `fieldMapping` | [PineconeFieldMapping](shapes-2.md#pineconefieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |

### PineconeFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |

### PromptAgentResource

- Kind: structure
- Contains specifications for an Amazon Bedrock agent with which to use the prompt. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html) and [Automate tasks in your application using conversational agents](https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentIdentifier` | string | yes | length ..2048; pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The ARN of the agent with which to use the prompt. |

### PromptConfiguration

- Kind: structure
- Contains configurations to override a prompt template in one part of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptType` | [PromptType](shapes-2.md#prompttype) | no |  | The step in the agent sequence that this prompt configuration applies to. |
| `promptCreationMode` | [CreationMode](shapes-1.md#creationmode) | no |  | Specifies whether to override the default prompt template for this `promptType`. Set this value to `OVERRIDDEN` to use the prompt that you provide in the `basePromptTemplate`. If you leave it as `DEFAULT`, the agent uses a default prompt template. |
| `promptState` | [PromptState](shapes-2.md#promptstate) | no |  | Specifies whether to allow the agent to carry out the step specified in the `promptType`. If you set this value to `DISABLED`, the agent skips that step. The default state for each `promptType` is as follows.<br>- `PRE_PROCESSING` – `DISABLED`<br>- `ORCHESTRATION` – `ENABLED`<br>- `KNOWLEDGE_BASE_RESPONSE_GENERATION` – `ENABLED`<br>- `POST_PROCESSING` – `DISABLED` |
| `basePromptTemplate` | string | no | length 1..100000; sensitive | Defines the prompt template with which to replace the default prompt template. You can use placeholder variables in the base prompt template to customize the prompt. For more information, see [Prompt template placeholder variables](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-placeholders.html). For more information, see [Configure the prompt templates](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts-configure.html). |
| `inferenceConfiguration` | [InferenceConfiguration](shapes-1.md#inferenceconfiguration) | no |  | Contains inference parameters to use when the agent invokes a foundation model in the part of the agent sequence defined by the `promptType`. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `parserMode` | [CreationMode](shapes-1.md#creationmode) | no |  | Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in the part of the agent sequence defined by the `promptType`. If you set the field as `OVERRIDDEN`, the `overrideLambda` field in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) must be specified with the ARN of a Lambda function. |
| `foundationModel` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The agent's foundation model. |
| `additionalModelRequestFields` | document | no |  | If the Converse or ConverseStream operations support the model, `additionalModelRequestFields` contains additional inference parameters, beyond the base set of inference parameters in the `inferenceConfiguration` field.<br>For more information, see Inference request parameters and response fields for foundation models in the Amazon Bedrock user guide. |

### PromptFlowNodeResourceConfiguration

- Kind: structure
- Contains configurations for a prompt from Prompt management to use in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptArn` | string | yes | pattern `^$\|^(arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?)$`; model default `""` | The Amazon Resource Name (ARN) of the prompt from Prompt management. |

### PromptGenAiResource

- Kind: union
- Contains specifications for a generative AI resource with which to use the prompt. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agent` | [PromptAgentResource](shapes-2.md#promptagentresource) | no | sensitive | Specifies an Amazon Bedrock agent with which to use the prompt. |

### PromptInferenceConfiguration

- Kind: union
- Contains inference configurations for the prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | [PromptModelInferenceConfiguration](shapes-2.md#promptmodelinferenceconfiguration) | no |  | Contains inference configurations for a text prompt. |

### PromptInputVariable

- Kind: structure
- Contains information about a variable in the prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the variable. |

### PromptMetadataEntry

- Kind: structure
- Contains a key-value pair that defines a metadata tag and value to attach to a prompt variant. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$`; sensitive | The key of a metadata tag for a prompt variant. |
| `value` | string | yes | length 0..1024; pattern `^[a-zA-Z0-9\s._:/=+@-]*$`; sensitive | The value of a metadata tag for a prompt variant. |

### PromptModelInferenceConfiguration

- Kind: structure
- Contains inference configurations related to model inference for a prompt. For more information, see [Inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-parameters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `temperature` | float | no | range 0..1 | Controls the randomness of the response. Choose a lower value for more predictable outputs and a higher value for more surprising outputs. |
| `topP` | float | no | range 0..1 | The percentage of most-likely candidates that the model considers for the next token. |
| `maxTokens` | integer | no | range 0.. | The maximum number of tokens to return in the response. |
| `stopSequences` | list<string> | no | length 0..4 | A list of strings that define sequences after which the model will stop generating. |

### PromptOverrideConfiguration

- Kind: structure
- Contains configurations to override prompts in different parts of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptConfigurations` | list<[PromptConfiguration](shapes-2.md#promptconfiguration)> | yes | length ..10 | Contains configurations to override a prompt template in one part of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html). |
| `overrideLambda` | string | no | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function to use when parsing the raw foundation model output in parts of the agent sequence. If you specify this field, at least one of the `promptConfigurations` must contain a `parserMode` value that is set to `OVERRIDDEN`. For more information, see [Parser Lambda function in Amazon Bedrock Agents](https://docs.aws.amazon.com/bedrock/latest/userguide/lambda-parser.html). |

### PromptState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PromptSummary

- Kind: structure
- Contains information about a prompt in your Prompt management tool.<br>This data type is used in the following API operations:<br>- [ListPrompts response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ListPrompts.html#API_agent_ListPrompts_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the prompt. |
| `description` | string | no | length 1..200 | The description of the prompt. |
| `id` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the prompt. |
| `arn` | string | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?)$` | The Amazon Resource Name (ARN) of the prompt or the prompt version (if you specified a version in the request). |
| `version` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the prompt that this summary applies to. |
| `createdAt` | timestamp | yes |  | The time at which the prompt was created. |
| `updatedAt` | timestamp | yes |  | The time at which the prompt was last updated. |

### PromptTemplateType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `CHAT` |  |

### PromptType

- Kind: enum

| Value | Description |
|---|---|
| `PRE_PROCESSING` |  |
| `ORCHESTRATION` |  |
| `POST_PROCESSING` |  |
| `KNOWLEDGE_BASE_RESPONSE_GENERATION` |  |
| `MEMORY_SUMMARIZATION` |  |

### QueryEngineType

- Kind: enum

| Value | Description |
|---|---|
| `REDSHIFT` |  |

### QueryGenerationColumn

- Kind: structure
- Contains information about a column in the current table for the query engine to consider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..127 | The name of the column for which the other fields in this object apply. |
| `description` | string | no | length 1..200 | A description of the column that helps the query engine understand the contents of the column. |
| `inclusion` | [IncludeExclude](shapes-1.md#includeexclude) | no |  | Specifies whether to include or exclude the column during query generation. If you specify `EXCLUDE`, the column will be ignored. If you specify `INCLUDE`, all other columns in the table will be ignored. |

### QueryGenerationConfiguration

- Kind: structure
- Contains configurations for query generation. For more information, see [Build a knowledge base by connecting to a structured data source](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-build-structured.html) in the Amazon Bedrock User Guide..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionTimeoutSeconds` | integer | no | range 1..200 | The time after which query generation will time out. |
| `generationContext` | [QueryGenerationContext](shapes-2.md#querygenerationcontext) | no | sensitive | Specifies configurations for context to use during query generation. |

### QueryGenerationContext

- Kind: structure
- >Contains configurations for context to use during query generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tables` | list<[QueryGenerationTable](shapes-2.md#querygenerationtable)> | no | length ..50 | An array of objects, each of which defines information about a table in the database. |
| `curatedQueries` | list<[CuratedQuery](shapes-1.md#curatedquery)> | no | length ..10 | An array of objects, each of which defines information about example queries to help the query engine generate appropriate SQL queries. |

### QueryGenerationTable

- Kind: structure
- Contains information about a table for the query engine to consider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^.*\..*\..*$` | The name of the table for which the other fields in this object apply. |
| `description` | string | no | length 1..200 | A description of the table that helps the query engine understand the contents of the table. |
| `inclusion` | [IncludeExclude](shapes-1.md#includeexclude) | no |  | Specifies whether to include or exclude the table during query generation. If you specify `EXCLUDE`, the table will be ignored. If you specify `INCLUDE`, all other tables will be ignored. |
| `columns` | list<[QueryGenerationColumn](shapes-2.md#querygenerationcolumn)> | no |  | An array of objects, each of which defines information about a column in the table. |

### RdsConfiguration

- Kind: structure
- Contains details about the storage configuration of the knowledge base in Amazon RDS. For more information, see [Create a vector index in Amazon RDS](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-rds.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):rds:[a-zA-Z0-9-]*:[0-9]{12}:cluster:[a-zA-Z0-9-]{1,63}$` | The Amazon Resource Name (ARN) of the vector store. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that is linked to your Amazon RDS database. |
| `databaseName` | string | yes | length ..63; pattern `^[a-zA-Z0-9_\-]+$` | The name of your Amazon RDS database. |
| `tableName` | string | yes | length ..63; pattern `^[a-zA-Z0-9_\.\-]+$` | The name of the table in the database. |
| `fieldMapping` | [RdsFieldMapping](shapes-2.md#rdsfieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |

### RdsFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `primaryKeyField` | string | yes | length ..63; pattern `^[a-zA-Z0-9_\-]+$` | The name of the field in which Amazon Bedrock stores the ID for each entry. |
| `vectorField` | string | yes | length ..63; pattern `^[a-zA-Z0-9_\-]+$` | The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources. |
| `textField` | string | yes | length ..63; pattern `^[a-zA-Z0-9_\-]+$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..63; pattern `^[a-zA-Z0-9_\-]+$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |
| `customMetadataField` | string | no | length ..63; pattern `^[a-zA-Z0-9_\-]+$` | Provide a name for the universal metadata field where Amazon Bedrock will store any custom metadata from your data source. |

### RedisEnterpriseCloudConfiguration

- Kind: structure
- Contains details about the storage configuration of the knowledge base in Redis Enterprise Cloud. For more information, see [Create a vector index in Redis Enterprise Cloud](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-oss.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | length ..2048; pattern `^.*$` | The endpoint URL of the Redis Enterprise Cloud database. |
| `vectorIndexName` | string | yes | length ..2048; pattern `^.*$` | The name of the vector index. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the secret that you created in Secrets Manager that is linked to your Redis Enterprise Cloud database. |
| `fieldMapping` | [RedisEnterpriseCloudFieldMapping](shapes-2.md#redisenterprisecloudfieldmapping) | yes |  | Contains the names of the fields to which to map information about the vector store. |

### RedisEnterpriseCloudFieldMapping

- Kind: structure
- Contains the names of the fields to which to map information about the vector store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the vector embeddings for your data sources. |
| `textField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores the raw text from your data. The text is split according to the chunking strategy you choose. |
| `metadataField` | string | yes | length ..2048; pattern `^.*$` | The name of the field in which Amazon Bedrock stores metadata about the vector store. |

### RedshiftConfiguration

- Kind: structure
- Contains configurations for an Amazon Redshift database. For more information, see [Build a knowledge base by connecting to a structured data source](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-build-structured.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageConfigurations` | list<[RedshiftQueryEngineStorageConfiguration](shapes-2.md#redshiftqueryenginestorageconfiguration)> | yes | length 1..1 | Specifies configurations for Amazon Redshift database storage. |
| `queryEngineConfiguration` | [RedshiftQueryEngineConfiguration](shapes-2.md#redshiftqueryengineconfiguration) | yes |  | Specifies configurations for an Amazon Redshift query engine. |
| `queryGenerationConfiguration` | [QueryGenerationConfiguration](shapes-2.md#querygenerationconfiguration) | no |  | Specifies configurations for generating queries. |

### RedshiftProvisionedAuthConfiguration

- Kind: structure
- Contains configurations for authentication to an Amazon Redshift provisioned data warehouse. Specify the type of authentication to use in the `type` field and include the corresponding field. If you specify IAM authentication, you don't need to include another field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RedshiftProvisionedAuthType](shapes-2.md#redshiftprovisionedauthtype) | yes |  | The type of authentication to use. |
| `databaseUser` | string | no |  | The database username for authentication to an Amazon Redshift provisioned data warehouse. |
| `usernamePasswordSecretArn` | string | no | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The ARN of an Secrets Manager secret for authentication. |

### RedshiftProvisionedAuthType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `USERNAME_PASSWORD` |  |
| `USERNAME` |  |

### RedshiftProvisionedConfiguration

- Kind: structure
- Contains configurations for a provisioned Amazon Redshift query engine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | length 1..63 | The ID of the Amazon Redshift cluster. |
| `authConfiguration` | [RedshiftProvisionedAuthConfiguration](shapes-2.md#redshiftprovisionedauthconfiguration) | yes |  | Specifies configurations for authentication to Amazon Redshift. |

### RedshiftQueryEngineAwsDataCatalogStorageConfiguration

- Kind: structure
- Contains configurations for storage in Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableNames` | list<string> | yes | length 1..1000 | A list of names of the tables to use. |

### RedshiftQueryEngineConfiguration

- Kind: structure
- Contains configurations for an Amazon Redshift query engine. Specify the type of query engine in `type` and include the corresponding field. For more information, see [Build a knowledge base by connecting to a structured data source](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-build-structured.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RedshiftQueryEngineType](shapes-2.md#redshiftqueryenginetype) | yes |  | The type of query engine. |
| `serverlessConfiguration` | [RedshiftServerlessConfiguration](shapes-2.md#redshiftserverlessconfiguration) | no |  | Specifies configurations for a serverless Amazon Redshift query engine. |
| `provisionedConfiguration` | [RedshiftProvisionedConfiguration](shapes-2.md#redshiftprovisionedconfiguration) | no |  | Specifies configurations for a provisioned Amazon Redshift query engine. |

### RedshiftQueryEngineRedshiftStorageConfiguration

- Kind: structure
- Contains configurations for storage in Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `databaseName` | string | yes | length 1..200 | The name of the Amazon Redshift database. |

### RedshiftQueryEngineStorageConfiguration

- Kind: structure
- Contains configurations for Amazon Redshift data storage. Specify the data storage service to use in the `type` field and include the corresponding field. For more information, see [Build a knowledge base by connecting to a structured data source](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-build-structured.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RedshiftQueryEngineStorageType](shapes-2.md#redshiftqueryenginestoragetype) | yes |  | The data storage service to use. |
| `awsDataCatalogConfiguration` | [RedshiftQueryEngineAwsDataCatalogStorageConfiguration](shapes-2.md#redshiftqueryengineawsdatacatalogstorageconfiguration) | no |  | Specifies configurations for storage in Glue Data Catalog. |
| `redshiftConfiguration` | [RedshiftQueryEngineRedshiftStorageConfiguration](shapes-2.md#redshiftqueryengineredshiftstorageconfiguration) | no |  | Specifies configurations for storage in Amazon Redshift. |

### RedshiftQueryEngineStorageType

- Kind: enum

| Value | Description |
|---|---|
| `REDSHIFT` |  |
| `AWS_DATA_CATALOG` |  |

### RedshiftQueryEngineType

- Kind: enum

| Value | Description |
|---|---|
| `SERVERLESS` |  |
| `PROVISIONED` |  |

### RedshiftServerlessAuthConfiguration

- Kind: structure
- Specifies configurations for authentication to a Redshift Serverless. Specify the type of authentication to use in the `type` field and include the corresponding field. If you specify IAM authentication, you don't need to include another field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RedshiftServerlessAuthType](shapes-2.md#redshiftserverlessauthtype) | yes |  | The type of authentication to use. |
| `usernamePasswordSecretArn` | string | no | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The ARN of an Secrets Manager secret for authentication. |

### RedshiftServerlessAuthType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `USERNAME_PASSWORD` |  |

### RedshiftServerlessConfiguration

- Kind: structure
- Contains configurations for authentication to Amazon Redshift Serverless.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupArn` | string | yes | pattern `^(arn:(aws(-[a-z]+)*):redshift-serverless:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:workgroup/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The ARN of the Amazon Redshift workgroup. |
| `authConfiguration` | [RedshiftServerlessAuthConfiguration](shapes-2.md#redshiftserverlessauthconfiguration) | yes |  | Specifies configurations for authentication to an Amazon Redshift provisioned data warehouse. |

### RelayConversationHistory

- Kind: enum

| Value | Description |
|---|---|
| `TO_COLLABORATOR` |  |
| `DISABLED` |  |

### RequireConfirmation

- Kind: enum
- Whether the action requires user confirmation.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RerankingMetadataSelectionMode

- Kind: enum

| Value | Description |
|---|---|
| `SELECTIVE` |  |
| `ALL` |  |

### RerankingMetadataSelectiveModeConfiguration

- Kind: union
- Configures the metadata fields to include or exclude during the reranking process when using selective mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldsToInclude` | list<[FieldForReranking](shapes-1.md#fieldforreranking)> | no | length 1..100; sensitive | Specifies the metadata fields to include in the reranking process. |
| `fieldsToExclude` | list<[FieldForReranking](shapes-1.md#fieldforreranking)> | no | length 1..100; sensitive | Specifies the metadata fields to exclude from the reranking process. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### RetrievalFlowNodeConfiguration

- Kind: structure
- Contains configurations for a Retrieval node in a flow. This node retrieves data from the Amazon S3 location that you specify and returns it as the output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceConfiguration` | [RetrievalFlowNodeServiceConfiguration](shapes-2.md#retrievalflownodeserviceconfiguration) | yes |  | Contains configurations for the service to use for retrieving data to return as the output from the node. |

### RetrievalFlowNodeS3Configuration

- Kind: structure
- Contains configurations for the Amazon S3 location from which to retrieve data to return as the output from the node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 0..63; pattern `^$\|^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$`; model default `""` | The name of the Amazon S3 bucket from which to retrieve data. |

### RetrievalFlowNodeServiceConfiguration

- Kind: union
- Contains configurations for the service to use for retrieving data to return as the output from the node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [RetrievalFlowNodeS3Configuration](shapes-2.md#retrievalflownodes3configuration) | no |  | Contains configurations for the Amazon S3 location from which to retrieve data to return as the output from the node. |

### RetrievalInstructionContent

- Kind: structure
- The instruction content, as a set of named fields. Every field is optional; at least one must be present. Service-side validation enforces per-field and aggregate size limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrievalGuidance` | string | no | length 1..; sensitive | How to interpret and decompose the question, and what to prioritise when searching. |
| `persona` | string | no | length 1..; sensitive | Who the assistant is: identity, tone and language. |
| `answerFormat` | string | no | length 1..; sensitive | How the answer is structured, including how sources are cited. |
| `answerPolicy` | string | no | length 1..; sensitive | Whether and how to answer: how strongly an answer must be supported, and what to do with questions outside scope. |

### RetrievalInstructionFailureReason

- Kind: structure
- One reason the most recent create or update did not succeed. code drives programmatic branching (fix the text, fix the configuration, or retry); message carries the specific cause.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | [RetrievalInstructionFieldName](shapes-2.md#retrievalinstructionfieldname) | no |  | The instruction field this entry is about. Present on review rejections of a specific field; absent when the failure applies to the whole review, because a client-side execution failure or a service fault has no single field. |
| `code` | [RetrievalInstructionFailureReasonCode](shapes-2.md#retrievalinstructionfailurereasoncode) | yes |  | Stable, machine-readable classification by fault attribution. Valid values:<br>- CONTENT_REJECTED – The review rejected the named field's content; revise the text and resubmit.<br>- CLIENT_ERROR – The review could not run for a customer-side reason, for example the customer managed AWS KMS key could not be used; fix the configuration and resubmit.<br>- INTERNAL_ERROR – The review could not complete due to a service fault; retry the create or update.<br>New values may be added over time; your client should tolerate values it does not recognize and treat them as a failure. |
| `message` | string | yes |  | Human-readable explanation of the specific cause. Never contains the customer's own text. |

### RetrievalInstructionFailureReasonCode

- Kind: enum
- A machine-readable failure classification. See RetrievalInstructionFailureReason.code for the value semantics.

| Value | Description |
|---|---|
| `CONTENT_REJECTED` |  |
| `CLIENT_ERROR` |  |
| `INTERNAL_ERROR` |  |

### RetrievalInstructionFieldName

- Kind: enum
- Identifies one field of RetrievalInstructionContent:<br>- RETRIEVAL_GUIDANCE – retrievalGuidance<br>- PERSONA – persona<br>- ANSWER_FORMAT – answerFormat<br>- ANSWER_POLICY – answerPolicy

| Value | Description |
|---|---|
| `RETRIEVAL_GUIDANCE` |  |
| `PERSONA` |  |
| `ANSWER_FORMAT` |  |
| `ANSWER_POLICY` |  |

### RetrievalInstructionLastTransitionStatus

- Kind: enum
- The outcome or in-progress state of the most recent create or update of a retrieval instruction. Delete is synchronous and has no representation here. Independent of RetrievalInstructionStatus.

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `CREATE_SUCCESSFUL` |  |
| `CREATE_FAILED` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_FAILED` |  |

### RetrievalInstructionStatus

- Kind: enum
- Specifies whether you can use a retrieval instruction. You can resolve only an ACTIVE retrieval instruction at retrieval time. Monotone: INACTIVE to ACTIVE once, never back.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### RetrievalInstructionSummary

- Kind: structure
- A summary of a retrieval instruction, without the content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction. |
| `retrievalInstructionArn` | string | yes | pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$` | The ARN of the retrieval instruction. |
| `name` | string | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The name of the retrieval instruction. |
| `status` | [RetrievalInstructionStatus](shapes-2.md#retrievalinstructionstatus) | yes |  | Whether the instruction can be used. Only ACTIVE is resolvable at retrieval time. |
| `lastTransitionStatus` | [RetrievalInstructionLastTransitionStatus](shapes-2.md#retrievalinstructionlasttransitionstatus) | yes |  | The outcome or in-progress state of the most recent create or update of the retrieval instruction. |
| `createdAt` | timestamp | yes |  | When you created the retrieval instruction. |
| `updatedAt` | timestamp | yes |  | When the retrieval instruction was last updated. |
| `description` | string | no | length 1..200; sensitive | A description of the retrieval instruction. |

### RetrievalInstructionVersionSummary

- Kind: structure
- A summary of one numbered version of a retrieval instruction, without the content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | pattern `^[1-9][0-9]{0,8}$` | The version number. |
| `createdAt` | timestamp | yes |  | When this version was created. |

### S3Content

- Kind: structure
- Contains information about the content to ingest into a knowledge base connected to an Amazon S3 data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | [S3Location](shapes-2.md#s3location) | yes |  | The S3 location of the file containing the content to ingest. |

### S3DataSourceConfiguration

- Kind: structure
- The configuration information to connect to Amazon S3 as your data source for self-managed knowledge bases. To configure this data source for managed knowledge bases, use [managedKnowledgeBaseConnectorConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ManagedKnowledgeBaseConnectorConfiguration.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketArn` | string | yes | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):s3:::[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the S3 bucket that contains your data. |
| `inclusionPrefixes` | list<string> | no | length 1..1 | A list of S3 prefixes to include certain files or content. For more information, see [Organizing objects using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html). |
| `bucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID for the owner of the S3 bucket. |

### S3Identifier

- Kind: structure
- The identifier information for an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the S3 bucket. |
| `s3ObjectKey` | string | no | length 1..1024; pattern `^[\.\-\!\*\_\'\(\)a-zA-Z0-9][\.\-\!\*\_\'\(\)\/a-zA-Z0-9]*$` | The S3 object key for the S3 resource. |

### S3Location

- Kind: structure
- An Amazon S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..2048; pattern `^s3://.{1,128}$` | The location's URI. For example, `s3://my-bucket/chunk-processor/`. |

### S3VectorsConfiguration

- Kind: structure
- Contains the storage configuration of the knowledge base for S3 vectors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketArn` | string | no | sensitive | The Amazon Resource Name (ARN) of the S3 bucket where vector embeddings are stored. This bucket contains the vector data used by the knowledge base. |
| `indexArn` | string | no | sensitive | The Amazon Resource Name (ARN) of the vector index used for the knowledge base. This ARN identifies the specific vector index resource within Amazon Bedrock. |
| `indexName` | string | no | length 3..63; sensitive | The name of the vector index used for the knowledge base. This name identifies the vector index within the Amazon Bedrock service. |

### SalesforceAuthType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH2_CLIENT_CREDENTIALS` |  |

### SalesforceCrawlerConfiguration

- Kind: structure
- The configuration of the Salesforce content. For example, configuring specific types of Salesforce content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterConfiguration` | [CrawlFilterConfiguration](shapes-2.md#crawlfilterconfiguration) | no |  | The configuration of filtering the Salesforce content. For example, configuring regular expression patterns to include or exclude certain content. |

### SalesforceDataSourceConfiguration

- Kind: structure
- The configuration information to connect to Salesforce as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [SalesforceSourceConfiguration](shapes-2.md#salesforcesourceconfiguration) | yes |  | The endpoint information to connect to your Salesforce data source. |
| `crawlerConfiguration` | [SalesforceCrawlerConfiguration](shapes-2.md#salesforcecrawlerconfiguration) | no |  | The configuration of the Salesforce content. For example, configuring specific types of Salesforce content. |

### SalesforceSourceConfiguration

- Kind: structure
- The endpoint information to connect to your Salesforce data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostUrl` | string | yes | pattern `^https://[A-Za-z0-9][^\s]*$` | The Salesforce host URL or instance URL. |
| `authType` | [SalesforceAuthType](shapes-2.md#salesforceauthtype) | yes |  | The supported authentication type to authenticate and connect to your Salesforce instance. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name of an Secrets Manager secret that stores your authentication credentials for your Salesforce instance URL. For more information on the key-value pairs that must be included in your secret, depending on your authentication type, see [Salesforce connection configuration](https://docs.aws.amazon.com/bedrock/latest/userguide/salesforce-data-source-connector.html#configuration-salesforce-connector). |

### SearchableStatus

- Kind: enum
- Specifies whether a custom metadata field is searchable. The knowledge base matches query text against the values of searchable fields.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SeedUrl

- Kind: structure
- The seed or starting point URL. You should be authorized to crawl the URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no | pattern `^https?://[A-Za-z0-9][^\s]*$` | A seed or starting point URL. |

### SemanticChunkingConfiguration

- Kind: structure
- Settings for semantic document chunking for a data source. Semantic chunking splits a document into into smaller documents based on groups of similar content derived from the text with natural language processing.<br>With semantic chunking, each sentence is compared to the next to determine how similar they are. You specify a threshold in the form of a percentile, where adjacent sentences that are less similar than that percentage of sentence pairs are divided into separate chunks. For example, if you set the threshold to 90, then the 10 percent of sentence pairs that are least similar are split. So if you have 101 sentences, 100 sentence pairs are compared, and the 10 with the least similarity are split, creating 11 chunks. These chunks are further split if they exceed the max token size.<br>You must also specify a buffer size, which determines whether sentences are compared in isolation, or within a moving context window that includes the previous and following sentence. For example, if you set the buffer size to `1`, the embedding for sentence 10 is derived from sentences 9, 10, and 11 combined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | yes | range 1..8192 | The maximum number of tokens that a chunk can contain. |
| `bufferSize` | integer | yes | range 0..1 | The buffer size. |
| `breakpointPercentileThreshold` | integer | yes | range 50..99 | The dissimilarity threshold for splitting chunks. |

### ServerSideEncryptionConfiguration

- Kind: structure
- Contains the configuration for server-side encryption for your managed knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the resource. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The number of requests exceeds the service quota. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### SessionSummaryConfiguration

- Kind: structure
- Configuration for SESSION_SUMMARY memory type enabled for the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxRecentSessions` | integer | no | range 1.. | Maximum number of recent session summaries to include in the agent's prompt context. |

### SharePointAuthType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH2_CLIENT_CREDENTIALS` |  |
| `OAUTH2_SHAREPOINT_APP_ONLY_CLIENT_CREDENTIALS` |  |

### SharePointCrawlerConfiguration

- Kind: structure
- The configuration of the SharePoint content. For example, configuring specific types of SharePoint content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterConfiguration` | [CrawlFilterConfiguration](shapes-2.md#crawlfilterconfiguration) | no |  | The configuration of filtering the SharePoint content. For example, configuring regular expression patterns to include or exclude certain content. |

### SharePointDataSourceConfiguration

- Kind: structure
- The configuration information to connect to SharePoint as your data source for self-managed knowledge bases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [SharePointSourceConfiguration](shapes-2.md#sharepointsourceconfiguration) | yes |  | The endpoint information to connect to your SharePoint data source. |
| `crawlerConfiguration` | [SharePointCrawlerConfiguration](shapes-2.md#sharepointcrawlerconfiguration) | no |  | The configuration of the SharePoint content. For example, configuring specific types of SharePoint content. |

### SharePointHostType

- Kind: enum

| Value | Description |
|---|---|
| `ONLINE` |  |

### SharePointSourceConfiguration

- Kind: structure
- The endpoint information to connect to your SharePoint data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tenantId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of your Microsoft 365 tenant. |
| `domain` | string | yes | length 1..50 | The domain of your SharePoint instance or site URL/URLs. |
| `siteUrls` | list<string> | yes | length 1..100 | A list of one or more SharePoint site URLs. |
| `hostType` | [SharePointHostType](shapes-2.md#sharepointhosttype) | yes |  | The supported host type, whether online/cloud or server/on-premises. |
| `authType` | [SharePointAuthType](shapes-2.md#sharepointauthtype) | yes |  | The supported authentication type to authenticate and connect to your SharePoint site/sites. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name of an Secrets Manager secret that stores your authentication credentials for your SharePoint site/sites. For more information on the key-value pairs that must be included in your secret, depending on your authentication type, see [SharePoint connection configuration](https://docs.aws.amazon.com/bedrock/latest/userguide/sharepoint-data-source-connector.html#configuration-sharepoint-connector). |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SpecificToolChoice

- Kind: structure
- Defines a specific tool that the model must request. No text is generated but the results of tool use are sent back to the model to help generate a response. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the tool. |

### SqlKnowledgeBaseConfiguration

- Kind: structure
- Contains configurations for a knowledge base connected to an SQL database. Specify the SQL database type in the `type` field and include the corresponding field. For more information, see [Build a knowledge base by connecting to a structured data source](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-build-structured.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [QueryEngineType](shapes-2.md#queryenginetype) | yes |  | The type of SQL database to connect to the knowledge base. |
| `redshiftConfiguration` | [RedshiftConfiguration](shapes-2.md#redshiftconfiguration) | no |  | Specifies configurations for a knowledge base connected to an Amazon Redshift database. |

### StepType

- Kind: enum

| Value | Description |
|---|---|
| `POST_CHUNKING` |  |

### StorageConfiguration

- Kind: structure
- Contains the storage configuration of the knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [KnowledgeBaseStorageType](shapes-1.md#knowledgebasestoragetype) | yes |  | The vector store service in which the knowledge base is stored. |
| `opensearchServerlessConfiguration` | [OpenSearchServerlessConfiguration](shapes-2.md#opensearchserverlessconfiguration) | no |  | Contains the storage configuration of the knowledge base in Amazon OpenSearch Service. |
| `opensearchManagedClusterConfiguration` | [OpenSearchManagedClusterConfiguration](shapes-2.md#opensearchmanagedclusterconfiguration) | no |  | Contains details about the storage configuration of the knowledge base in OpenSearch Managed Cluster. For more information, see [Create a vector index in Amazon OpenSearch Service](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-osm.html). |
| `pineconeConfiguration` | [PineconeConfiguration](shapes-2.md#pineconeconfiguration) | no |  | Contains the storage configuration of the knowledge base in Pinecone. |
| `redisEnterpriseCloudConfiguration` | [RedisEnterpriseCloudConfiguration](shapes-2.md#redisenterprisecloudconfiguration) | no |  | Contains the storage configuration of the knowledge base in Redis Enterprise Cloud. |
| `rdsConfiguration` | [RdsConfiguration](shapes-2.md#rdsconfiguration) | no |  | Contains details about the storage configuration of the knowledge base in Amazon RDS. For more information, see [Create a vector index in Amazon RDS](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-rds.html). |
| `mongoDbAtlasConfiguration` | [MongoDbAtlasConfiguration](shapes-2.md#mongodbatlasconfiguration) | no |  | Contains the storage configuration of the knowledge base in MongoDB Atlas. |
| `neptuneAnalyticsConfiguration` | [NeptuneAnalyticsConfiguration](shapes-2.md#neptuneanalyticsconfiguration) | no |  | Contains details about the Neptune Analytics configuration of the knowledge base in Amazon Neptune. For more information, see [Create a vector index in Amazon Neptune Analytics.](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-neptune.html). |
| `s3VectorsConfiguration` | [S3VectorsConfiguration](shapes-2.md#s3vectorsconfiguration) | no |  | The configuration settings for storing knowledge base data using S3 vectors. This includes vector index information and S3 bucket details for vector storage. |

### StorageFlowNodeS3Configuration

- Kind: structure
- Contains configurations for the Amazon S3 location in which to store the input into the node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 0..63; pattern `^$\|^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$`; model default `""` | The name of the Amazon S3 bucket in which to store the input into the node. |

### StorageFlowNodeServiceConfiguration

- Kind: union
- Contains configurations for the service to use for storing the input into the node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [StorageFlowNodeS3Configuration](shapes-2.md#storageflownodes3configuration) | no |  | Contains configurations for the Amazon S3 location in which to store the input into the node. |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentBuildTimeLambda` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
