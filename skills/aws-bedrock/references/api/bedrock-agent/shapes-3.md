---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json
---

# Agents for Amazon Bedrock data types (bedrock-agent) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json#L20141-L20147 (shape `UnspecifiedFlowValidationDetails`, lines 20141-20147 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagent#UnspecifiedFlowValidationDetails": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Details about an unspecified validation that doesn't fit other categories.</p>"
      }
    },
```

## Options / Props

### AgentActionGroup

- Kind: structure
- Contains details about an action group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent to which the action group belongs. |
| `agentVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent to which the action group belongs. |
| `actionGroupId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the action group. |
| `actionGroupName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the action group. |
| `clientToken` | string | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `description` | string | no | length 1..200 | The description of the action group. |
| `createdAt` | timestamp | yes |  | The time at which the action group was created. |
| `updatedAt` | timestamp | yes |  | The time at which the action group was last updated. |
| `parentActionSignature` | [ActionGroupSignature](shapes-1.md#actiongroupsignature) | no |  | If this field is set as `AMAZON.UserInput`, the agent can request the user for additional information when trying to complete a task. The `description`, `apiSchema`, and `actionGroupExecutor` fields must be blank for this action group.<br>During orchestration, if the agent determines that it needs to invoke an API in an action group, but doesn't have enough information to complete the API request, it will invoke this action group instead and return an [Observation](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Observation.html) reprompting the user for more information. |
| `parentActionGroupSignatureParams` | map<string, string> | no |  | The configuration settings for a computer use action.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html). |
| `actionGroupExecutor` | [ActionGroupExecutor](shapes-1.md#actiongroupexecutor) | no |  | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action or the custom control method for handling the information elicited from the user. |
| `apiSchema` | [APISchema](shapes-2.md#apischema) | no |  | Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). |
| `functionSchema` | [FunctionSchema](shapes-3.md#functionschema) | no |  | Defines functions that each define parameters that the agent needs to invoke from the user. Each function represents an action in an action group. |
| `actionGroupState` | [ActionGroupState](shapes-1.md#actiongroupstate) | yes |  | Specifies whether the action group is available for the agent to invoke or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |

### BedrockEmbeddingModelConfiguration

- Kind: structure
- The vector configuration details for the Bedrock embeddings model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimensions` | integer | no | range 0..4096 | The dimensions details for the vector configuration used on the Bedrock embeddings model. |
| `embeddingDataType` | [EmbeddingDataType](shapes-1.md#embeddingdatatype) | no |  | The data type for the vectors when using a model to convert text into vector embeddings. The model must support the specified data type for vector embeddings. Floating-point (float32) is the default data type, and is supported by most models for vector embeddings. See [Supported embeddings models](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-supported.html) for information on the available models and their vector data types. |
| `audio` | list<[AudioConfiguration](shapes-1.md#audioconfiguration)> | no | length 1..1; deprecated: Use Managed Knowledge Base's modelConfiguration field. https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html | Configuration settings for processing audio content in multimodal knowledge bases.<br>Important:<br>This field is deprecated. Use `modelConfiguration` instead. |
| `video` | list<[VideoConfiguration](shapes-3.md#videoconfiguration)> | no | length 1..1; deprecated: Use Managed Knowledge Base's modelConfiguration field. https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html | Configuration settings for processing video content in multimodal knowledge bases.<br>Important:<br>This field is deprecated. Use `modelConfiguration` instead. |
| `modelConfiguration` | document | no |  | Model-specific configuration for the embedding model, provided as a JSON object. Use this field to specify settings that apply to the embedding model that you selected, such as how audio and video files are divided into segments.<br>The fields that this object accepts depend on the embedding model. For the settings that each model accepts, see the documentation for that model.<br>For an example of a [CreateKnowledgeBase](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateKnowledgeBase.html) request that uses this field to configure a multimodal embedding model, see the [Examples](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateKnowledgeBase.html#API_agent_CreateKnowledgeBase_Examples) section of [CreateKnowledgeBase](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateKnowledgeBase.html). |

### ChatPromptTemplateConfiguration

- Kind: structure
- Contains configurations to use a prompt in a conversational format. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-1.md#message)> | yes |  | Contains messages in the chat for the prompt. |
| `system` | list<[SystemContentBlock](shapes-3.md#systemcontentblock)> | no |  | Contains system prompts to provide context to the model or to describe how it should behave. |
| `inputVariables` | list<[PromptInputVariable](shapes-2.md#promptinputvariable)> | no | length ..20; sensitive | An array of the variables in the prompt template. |
| `toolConfiguration` | [ToolConfiguration](shapes-3.md#toolconfiguration) | no |  | Configuration information for the tools that the model can use when generating a response. |

### CustomContent

- Kind: structure
- Contains information about the content to ingest into a knowledge base connected to a custom data source. Choose a `sourceType` and include the field that corresponds to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customDocumentIdentifier` | [CustomDocumentIdentifier](shapes-1.md#customdocumentidentifier) | yes |  | A unique identifier for the document. |
| `sourceType` | [CustomSourceType](shapes-1.md#customsourcetype) | yes |  | The source of the data to ingest. |
| `s3Location` | [CustomS3Location](shapes-1.md#customs3location) | no |  | Contains information about the Amazon S3 location of the file from which to ingest data. |
| `inlineContent` | [InlineContent](shapes-3.md#inlinecontent) | no |  | Contains information about content defined inline to ingest into a knowledge base. |

### CustomTransformationConfiguration

- Kind: structure
- Settings for customizing steps in the data source content ingestion pipeline.<br>You can configure the data source to process documents with a Lambda function after they are parsed and converted into chunks. When you add a post-chunking transformation, the service stores chunked documents in an S3 bucket and invokes a Lambda function to process them.<br>To process chunked documents with a Lambda function, define an S3 bucket path for input and output objects, and a transformation that specifies the Lambda function to invoke. You can use the Lambda function to customize how chunks are split, and the metadata for each chunk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intermediateStorage` | [IntermediateStorage](shapes-2.md#intermediatestorage) | yes |  | An S3 bucket path for input and output objects. |
| `transformations` | list<[Transformation](shapes-3.md#transformation)> | yes | length 1..1 | A Lambda function that processes documents. |

### DataSource

- Kind: structure
- Contains details about a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to which the data source belongs. |
| `dataSourceId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the data source. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes |  | The status of the data source. The following statuses are possible:<br>- Available – The data source has been created and is ready for ingestion into the knowledge base.<br>- Deleting – The data source is being deleted. |
| `description` | string | no | length 1..200 | The description of the data source. |
| `dataSourceConfiguration` | [DataSourceConfiguration](shapes-3.md#datasourceconfiguration) | yes |  | The connection configuration for the data source. |
| `serverSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | no |  | Contains details about the configuration of the server-side encryption. |
| `vectorIngestionConfiguration` | [VectorIngestionConfiguration](shapes-3.md#vectoringestionconfiguration) | no |  | Contains details about how to ingest the documents in the data source. |
| `dataDeletionPolicy` | [DataDeletionPolicy](shapes-1.md#datadeletionpolicy) | no |  | The data deletion policy for the data source. |
| `createdAt` | timestamp | yes |  | The time at which the data source was created. |
| `updatedAt` | timestamp | yes |  | The time at which the data source was last updated. |
| `failureReasons` | list<string> | no | length ..2048 | The detailed reasons on the failure to delete a data source. |

### DataSourceConfiguration

- Kind: structure
- The connection configuration for the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DataSourceType](shapes-1.md#datasourcetype) | yes |  | The type of data source. |
| `managedKnowledgeBaseConnectorConfiguration` | [ManagedKnowledgeBaseConnectorConfiguration](shapes-3.md#managedknowledgebaseconnectorconfiguration) | no |  | Contains the configuration for a data source that connects a managed knowledge base to a supported data source connector. Specify this object when the data source type is `MANAGED_KNOWLEDGE_BASE_CONNECTOR`. |
| `s3Configuration` | [S3DataSourceConfiguration](shapes-2.md#s3datasourceconfiguration) | no |  | The configuration information to connect to Amazon S3 as your data source for self-managed knowledge bases. To configure this data source for managed knowledge bases, use [managedKnowledgeBaseConnectorConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ManagedKnowledgeBaseConnectorConfiguration.html). |
| `webConfiguration` | [WebDataSourceConfiguration](shapes-3.md#webdatasourceconfiguration) | no |  | The configuration of web URLs to crawl for your data source. You should be authorized to crawl the URLs.<br>Note:<br>To configure this data source for managed knowledge bases, use [managedKnowledgeBaseConnectorConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ManagedKnowledgeBaseConnectorConfiguration.html). Web crawler data source connector for self-managed knowledge bases is in preview release and is subject to change. |
| `confluenceConfiguration` | [ConfluenceDataSourceConfiguration](shapes-2.md#confluencedatasourceconfiguration) | no |  | The configuration information to connect to Confluence as your data source for self-managed knowledge bases.<br>Note:<br>To configure this data source for managed knowledge bases, use [managedKnowledgeBaseConnectorConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ManagedKnowledgeBaseConnectorConfiguration.html). Confluence data source connector for self-managed knowledge bases is in preview release and is subject to change. |
| `salesforceConfiguration` | [SalesforceDataSourceConfiguration](shapes-2.md#salesforcedatasourceconfiguration) | no |  | The configuration information to connect to Salesforce as your data source.<br>Note:<br>Salesforce data source connector for self-managed knowledge bases is in preview release and is subject to change. |
| `sharePointConfiguration` | [SharePointDataSourceConfiguration](shapes-2.md#sharepointdatasourceconfiguration) | no |  | The configuration information to connect to SharePoint as your data source for self-managed knowledge bases.<br>Note:<br>To configure this data source for managed knowledge bases, use [managedKnowledgeBaseConnectorConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ManagedKnowledgeBaseConnectorConfiguration.html). SharePoint data source connector for self-managed knowledge bases is in preview release and is subject to change. |

### DocumentContent

- Kind: structure
- Contains information about the content of a document. Choose a `dataSourceType` and include the field that corresponds to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceType` | [ContentDataSourceType](shapes-1.md#contentdatasourcetype) | yes |  | The type of data source that is connected to the knowledge base to which to ingest this document. |
| `custom` | [CustomContent](shapes-3.md#customcontent) | no |  | Contains information about the content to ingest into a knowledge base connected to a custom data source. |
| `s3` | [S3Content](shapes-2.md#s3content) | no |  | Contains information about the content to ingest into a knowledge base connected to an Amazon S3 data source |

### EmbeddingModelConfiguration

- Kind: structure
- The configuration details for the embeddings model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockEmbeddingModelConfiguration` | [BedrockEmbeddingModelConfiguration](shapes-3.md#bedrockembeddingmodelconfiguration) | no |  | The vector configuration details on the Bedrock embeddings model. |

### FlowDefinition

- Kind: structure
- The definition of the nodes and connections between nodes in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodes` | list<[FlowNode](shapes-3.md#flownode)> | no | length ..40 | An array of node definitions in the flow. |
| `connections` | list<[FlowConnection](shapes-1.md#flowconnection)> | no | length ..20 | An array of connection definitions in the flow. |

### FlowNode

- Kind: structure
- Contains configurations about a node in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | A name for the node. |
| `type` | [FlowNodeType](shapes-1.md#flownodetype) | yes |  | The type of node. This value must match the name of the key that you provide in the configuration you provide in the `FlowNodeConfiguration` field. |
| `configuration` | [FlowNodeConfiguration](shapes-3.md#flownodeconfiguration) | no |  | Contains configurations for the node. |
| `inputs` | list<[FlowNodeInput](shapes-1.md#flownodeinput)> | no | length ..20 | An array of objects, each of which contains information about an input into the node. |
| `outputs` | list<[FlowNodeOutput](shapes-1.md#flownodeoutput)> | no | length ..5 | A list of objects, each of which contains information about an output from the node. |

### FlowNodeConfiguration

- Kind: union
- Contains configurations for a node in your flow. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | [InputFlowNodeConfiguration](shapes-1.md#inputflownodeconfiguration) | no |  | Contains configurations for an input flow node in your flow. The first node in the flow. `inputs` can't be specified for this node. |
| `output` | [OutputFlowNodeConfiguration](shapes-2.md#outputflownodeconfiguration) | no |  | Contains configurations for an output flow node in your flow. The last node in the flow. `outputs` can't be specified for this node. |
| `knowledgeBase` | [KnowledgeBaseFlowNodeConfiguration](shapes-3.md#knowledgebaseflownodeconfiguration) | no |  | Contains configurations for a knowledge base node in your flow. Queries a knowledge base and returns the retrieved results or generated response. |
| `condition` | [ConditionFlowNodeConfiguration](shapes-1.md#conditionflownodeconfiguration) | no |  | Contains configurations for a condition node in your flow. Defines conditions that lead to different branches of the flow. |
| `lex` | [LexFlowNodeConfiguration](shapes-1.md#lexflownodeconfiguration) | no |  | Contains configurations for a Lex node in your flow. Invokes an Amazon Lex bot to identify the intent of the input and return the intent as the output. |
| `prompt` | [PromptFlowNodeConfiguration](shapes-3.md#promptflownodeconfiguration) | no |  | Contains configurations for a prompt node in your flow. Runs a prompt and generates the model response as the output. You can use a prompt from Prompt management or you can configure one in this node. |
| `lambdaFunction` | [LambdaFunctionFlowNodeConfiguration](shapes-1.md#lambdafunctionflownodeconfiguration) | no |  | Contains configurations for a Lambda function node in your flow. Invokes an Lambda function. |
| `storage` | [StorageFlowNodeConfiguration](shapes-3.md#storageflownodeconfiguration) | no |  | Contains configurations for a storage node in your flow. Stores an input in an Amazon S3 location. |
| `agent` | [AgentFlowNodeConfiguration](shapes-1.md#agentflownodeconfiguration) | no |  | Contains configurations for an agent node in your flow. Invokes an alias of an agent and returns the response. |
| `retrieval` | [RetrievalFlowNodeConfiguration](shapes-2.md#retrievalflownodeconfiguration) | no |  | Contains configurations for a retrieval node in your flow. Retrieves data from an Amazon S3 location and returns it as the output. |
| `iterator` | [IteratorFlowNodeConfiguration](shapes-1.md#iteratorflownodeconfiguration) | no |  | Contains configurations for an iterator node in your flow. Takes an input that is an array and iteratively sends each item of the array as an output to the following node. The size of the array is also returned in the output.<br>The output flow node at the end of the flow iteration will return a response for each member of the array. To return only one response, you can include a collector node downstream from the iterator node. |
| `collector` | [CollectorFlowNodeConfiguration](shapes-1.md#collectorflownodeconfiguration) | no |  | Contains configurations for a collector node in your flow. Collects an iteration of inputs and consolidates them into an array of outputs. |
| `inlineCode` | [InlineCodeFlowNodeConfiguration](shapes-3.md#inlinecodeflownodeconfiguration) | no |  | Contains configurations for an inline code node in your flow. Inline code nodes let you write and execute code directly within your flow, enabling data transformations, custom logic, and integrations without needing an external Lambda function. |
| `loop` | [LoopFlowNodeConfiguration](shapes-3.md#loopflownodeconfiguration) | no |  | Contains configurations for a DoWhile loop in your flow. |
| `loopInput` | [LoopInputFlowNodeConfiguration](shapes-1.md#loopinputflownodeconfiguration) | no |  | Contains input node configurations for a DoWhile loop in your flow. |
| `loopController` | [LoopControllerFlowNodeConfiguration](shapes-1.md#loopcontrollerflownodeconfiguration) | no |  | Contains controller node configurations for a DoWhile loop in your flow. |

### FlowValidation

- Kind: structure
- Contains information about validation of the flow.<br>This data type is used in the following API operations:<br>- [GetFlow response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetFlow.html#API_agent_GetFlow_ResponseSyntax)<br>- [GetFlowVersion response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetFlowVersion.html#API_agent_GetFlowVersion_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | pattern `^[\s\S]+$` | A message describing the validation error. |
| `severity` | [FlowValidationSeverity](shapes-1.md#flowvalidationseverity) | yes |  | The severity of the issue described in the message. |
| `details` | [FlowValidationDetails](shapes-3.md#flowvalidationdetails) | no |  | Specific details about the validation issue encountered in the flow. |
| `type` | [FlowValidationType](shapes-1.md#flowvalidationtype) | no |  | The type of validation issue encountered in the flow. |

### FlowValidationDetails

- Kind: union
- A union type containing various possible validation issues in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cyclicConnection` | [CyclicConnectionFlowValidationDetails](shapes-1.md#cyclicconnectionflowvalidationdetails) | no |  | Details about a cyclic connection in the flow. |
| `duplicateConnections` | [DuplicateConnectionsFlowValidationDetails](shapes-1.md#duplicateconnectionsflowvalidationdetails) | no |  | Details about duplicate connections between nodes. |
| `duplicateConditionExpression` | [DuplicateConditionExpressionFlowValidationDetails](shapes-1.md#duplicateconditionexpressionflowvalidationdetails) | no |  | Details about duplicate condition expressions in a node. |
| `unreachableNode` | [UnreachableNodeFlowValidationDetails](shapes-3.md#unreachablenodeflowvalidationdetails) | no |  | Details about an unreachable node in the flow. |
| `unknownConnectionSource` | [UnknownConnectionSourceFlowValidationDetails](shapes-3.md#unknownconnectionsourceflowvalidationdetails) | no |  | Details about an unknown source node for a connection. |
| `unknownConnectionSourceOutput` | [UnknownConnectionSourceOutputFlowValidationDetails](shapes-3.md#unknownconnectionsourceoutputflowvalidationdetails) | no |  | Details about an unknown source output for a connection. |
| `unknownConnectionTarget` | [UnknownConnectionTargetFlowValidationDetails](shapes-3.md#unknownconnectiontargetflowvalidationdetails) | no |  | Details about an unknown target node for a connection. |
| `unknownConnectionTargetInput` | [UnknownConnectionTargetInputFlowValidationDetails](shapes-3.md#unknownconnectiontargetinputflowvalidationdetails) | no |  | Details about an unknown target input for a connection. |
| `unknownConnectionCondition` | [UnknownConnectionConditionFlowValidationDetails](shapes-3.md#unknownconnectionconditionflowvalidationdetails) | no |  | Details about an unknown condition for a connection. |
| `malformedConditionExpression` | [MalformedConditionExpressionFlowValidationDetails](shapes-1.md#malformedconditionexpressionflowvalidationdetails) | no |  | Details about a malformed condition expression in a node. |
| `malformedNodeInputExpression` | [MalformedNodeInputExpressionFlowValidationDetails](shapes-1.md#malformednodeinputexpressionflowvalidationdetails) | no |  | Details about a malformed input expression in a node. |
| `mismatchedNodeInputType` | [MismatchedNodeInputTypeFlowValidationDetails](shapes-2.md#mismatchednodeinputtypeflowvalidationdetails) | no |  | Details about mismatched input data types in a node. |
| `mismatchedNodeOutputType` | [MismatchedNodeOutputTypeFlowValidationDetails](shapes-2.md#mismatchednodeoutputtypeflowvalidationdetails) | no |  | Details about mismatched output data types in a node. |
| `incompatibleConnectionDataType` | [IncompatibleConnectionDataTypeFlowValidationDetails](shapes-1.md#incompatibleconnectiondatatypeflowvalidationdetails) | no |  | Details about incompatible data types in a connection. |
| `missingConnectionConfiguration` | [MissingConnectionConfigurationFlowValidationDetails](shapes-2.md#missingconnectionconfigurationflowvalidationdetails) | no |  | Details about missing configuration for a connection. |
| `missingDefaultCondition` | [MissingDefaultConditionFlowValidationDetails](shapes-2.md#missingdefaultconditionflowvalidationdetails) | no |  | Details about a missing default condition in a conditional node. |
| `missingEndingNodes` | [MissingEndingNodesFlowValidationDetails](shapes-2.md#missingendingnodesflowvalidationdetails) | no |  | Details about missing ending nodes in the flow. |
| `missingNodeConfiguration` | [MissingNodeConfigurationFlowValidationDetails](shapes-2.md#missingnodeconfigurationflowvalidationdetails) | no |  | Details about missing configuration for a node. |
| `missingNodeInput` | [MissingNodeInputFlowValidationDetails](shapes-2.md#missingnodeinputflowvalidationdetails) | no |  | Details about a missing required input in a node. |
| `missingNodeOutput` | [MissingNodeOutputFlowValidationDetails](shapes-2.md#missingnodeoutputflowvalidationdetails) | no |  | Details about a missing required output in a node. |
| `missingStartingNodes` | [MissingStartingNodesFlowValidationDetails](shapes-2.md#missingstartingnodesflowvalidationdetails) | no |  | Details about missing starting nodes in the flow. |
| `multipleNodeInputConnections` | [MultipleNodeInputConnectionsFlowValidationDetails](shapes-2.md#multiplenodeinputconnectionsflowvalidationdetails) | no |  | Details about multiple connections to a single node input. |
| `unfulfilledNodeInput` | [UnfulfilledNodeInputFlowValidationDetails](shapes-3.md#unfulfillednodeinputflowvalidationdetails) | no |  | Details about an unfulfilled node input with no valid connections. |
| `unsatisfiedConnectionConditions` | [UnsatisfiedConnectionConditionsFlowValidationDetails](shapes-3.md#unsatisfiedconnectionconditionsflowvalidationdetails) | no |  | Details about unsatisfied conditions for a connection. |
| `unspecified` | [UnspecifiedFlowValidationDetails](shapes-3.md#unspecifiedflowvalidationdetails) | no |  | Details about an unspecified validation. |
| `unknownNodeInput` | [UnknownNodeInputFlowValidationDetails](shapes-3.md#unknownnodeinputflowvalidationdetails) | no |  | Details about an unknown input for a node. |
| `unknownNodeOutput` | [UnknownNodeOutputFlowValidationDetails](shapes-3.md#unknownnodeoutputflowvalidationdetails) | no |  | Details about an unknown output for a node. |
| `missingLoopInputNode` | [MissingLoopInputNodeFlowValidationDetails](shapes-2.md#missingloopinputnodeflowvalidationdetails) | no |  | Details about a flow that's missing a required `LoopInput` node in a DoWhile loop. |
| `missingLoopControllerNode` | [MissingLoopControllerNodeFlowValidationDetails](shapes-2.md#missingloopcontrollernodeflowvalidationdetails) | no |  | Details about a flow that's missing a required `LoopController` node in a DoWhile loop. |
| `multipleLoopInputNodes` | [MultipleLoopInputNodesFlowValidationDetails](shapes-2.md#multipleloopinputnodesflowvalidationdetails) | no |  | Details about a flow that contains multiple `LoopInput` nodes in a DoWhile loop. |
| `multipleLoopControllerNodes` | [MultipleLoopControllerNodesFlowValidationDetails](shapes-2.md#multipleloopcontrollernodesflowvalidationdetails) | no |  | Details about a flow that contains multiple `LoopController` nodes in a DoWhile loop. |
| `loopIncompatibleNodeType` | [LoopIncompatibleNodeTypeFlowValidationDetails](shapes-1.md#loopincompatiblenodetypeflowvalidationdetails) | no |  | Details about a flow that includes incompatible node types in a DoWhile loop. |
| `invalidLoopBoundary` | [InvalidLoopBoundaryFlowValidationDetails](shapes-1.md#invalidloopboundaryflowvalidationdetails) | no |  | Details about a flow that includes connections that violate loop boundary rules. |

### Function

- Kind: structure
- Defines parameters that the agent needs to invoke from the user to complete the function. Corresponds to an action in an action group.<br>This data type is used in the following API operations:<br>- [CreateAgentActionGroup request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateAgentActionGroup.html#API_agent_CreateAgentActionGroup_RequestSyntax)<br>- [CreateAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateAgentActionGroup.html#API_agent_CreateAgentActionGroup_ResponseSyntax)<br>- [UpdateAgentActionGroup request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_UpdateAgentActionGroup.html#API_agent_UpdateAgentActionGroup_RequestSyntax)<br>- [UpdateAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_UpdateAgentActionGroup.html#API_agent_UpdateAgentActionGroup_ResponseSyntax)<br>- [GetAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetAgentActionGroup.html#API_agent_GetAgentActionGroup_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the function. |
| `description` | string | no | length 1..1200 | A description of the function and its purpose. |
| `parameters` | map<string, [ParameterDetail](shapes-3.md#parameterdetail)> | no |  | The parameters that the agent elicits from the user to fulfill the function. |
| `requireConfirmation` | [RequireConfirmation](shapes-2.md#requireconfirmation) | no |  | Contains information if user confirmation is required to invoke the function. |

### FunctionSchema

- Kind: union
- Defines functions that each define parameters that the agent needs to invoke from the user. Each function represents an action in an action group.<br>This data type is used in the following API operations:<br>- [CreateAgentActionGroup request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateAgentActionGroup.html#API_agent_CreateAgentActionGroup_RequestSyntax)<br>- [CreateAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateAgentActionGroup.html#API_agent_CreateAgentActionGroup_ResponseSyntax)<br>- [UpdateAgentActionGroup request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_UpdateAgentActionGroup.html#API_agent_UpdateAgentActionGroup_RequestSyntax)<br>- [UpdateAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_UpdateAgentActionGroup.html#API_agent_UpdateAgentActionGroup_ResponseSyntax)<br>- [GetAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetAgentActionGroup.html#API_agent_GetAgentActionGroup_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functions` | list<[Function](shapes-3.md#function)> | no |  | A list of functions that each define an action in the action group. |

### InlineCodeFlowNodeConfiguration

- Kind: structure
- Contains configurations for an inline code node in your flow. Inline code nodes let you write and execute code directly within your flow, enabling data transformations, custom logic, and integrations without needing an external Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes | length 0..5000000; model default `""`; sensitive | The code that's executed in your inline code node. The code can access input data from previous nodes in the flow, perform operations on that data, and produce output that can be used by other nodes in your flow.<br>The code must be valid in the programming `language` that you specify. |
| `language` | [SupportedLanguages](shapes-3.md#supportedlanguages) | yes | model default `"Python_3"` | The programming language used by your inline code node.<br>The code must be valid in the programming `language` that you specify. Currently, only Python 3 (`Python_3`) is supported. |

### InlineContent

- Kind: structure
- Contains information about content defined inline to ingest into a data source. Choose a `type` and include the field that corresponds to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [InlineContentType](shapes-1.md#inlinecontenttype) | yes |  | The type of inline content to define. |
| `byteContent` | [ByteContentDoc](shapes-1.md#bytecontentdoc) | no |  | Contains information about content defined inline in bytes. |
| `textContent` | [TextContentDoc](shapes-3.md#textcontentdoc) | no |  | Contains information about content defined inline in text. |

### KnowledgeBase

- Kind: structure
- Contains information about a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the knowledge base. |
| `knowledgeBaseArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `description` | string | no | length 1..200 | The description of the knowledge base. |
| `roleArn` | string | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base. |
| `knowledgeBaseConfiguration` | [KnowledgeBaseConfiguration](shapes-3.md#knowledgebaseconfiguration) | yes |  | Contains details about the embeddings configuration of the knowledge base. |
| `storageConfiguration` | [StorageConfiguration](shapes-2.md#storageconfiguration) | no |  | Contains details about the storage configuration of the knowledge base. |
| `status` | [KnowledgeBaseStatus](shapes-1.md#knowledgebasestatus) | yes |  | The status of the knowledge base. The following statuses are possible:<br>- CREATING – The knowledge base is being created.<br>- ACTIVE – The knowledge base is ready to be queried.<br>- DELETING – The knowledge base is being deleted.<br>- UPDATING – The knowledge base is being updated.<br>- FAILED – The knowledge base API operation failed. |
| `createdAt` | timestamp | yes |  | The time the knowledge base was created. |
| `updatedAt` | timestamp | yes |  | The time the knowledge base was last updated. |
| `failureReasons` | list<string> | no | length ..2048 | A list of reasons that the API operation on the knowledge base failed. |
| `metadataConfigurations` | list<[MetadataConfiguration](shapes-2.md#metadataconfiguration)> | no | length ..30 | The custom metadata field configurations of the knowledge base. Each configuration specifies whether its field is searchable (`ENABLED` or `DISABLED`).<br>If the update fails, the knowledge base status becomes `UPDATE_UNSUCCESSFUL`, the field configurations revert to their previous values, and `failureReasons` describes the cause. You can retry the update from `UPDATE_UNSUCCESSFUL`. |
| `userContextModeForRetrieval` | [UserContextModeForRetrieval](shapes-3.md#usercontextmodeforretrieval) | no |  | The end-user identity that your knowledge base uses to filter retrieval results by document access controls. |
| `trustedIdentitySources` | list<[TrustedIdentitySource](shapes-3.md#trustedidentitysource)> | no | length ..5 | The identity sources that your knowledge base trusts for identity-enhanced sessions, in addition to identity sources in your account. |

### KnowledgeBaseConfiguration

- Kind: structure
- Contains details about the vector embeddings configuration of the knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [KnowledgeBaseType](shapes-1.md#knowledgebasetype) | yes |  | The type of data that the data source is converted into for the knowledge base. Choose `MANAGED` to create a managed knowledge base. |
| `vectorKnowledgeBaseConfiguration` | [VectorKnowledgeBaseConfiguration](shapes-3.md#vectorknowledgebaseconfiguration) | no |  | Contains details about the model that's used to convert the data source into vector embeddings. |
| `managedKnowledgeBaseConfiguration` | [ManagedKnowledgeBaseConfiguration](shapes-3.md#managedknowledgebaseconfiguration) | no |  | Contains configuration details for a knowledge base that uses a vector store fully managed by Amazon Bedrock. Specify this object when the knowledge base type is MANAGED. |
| `kendraKnowledgeBaseConfiguration` | [KendraKnowledgeBaseConfiguration](shapes-1.md#kendraknowledgebaseconfiguration) | no |  | Settings for an Amazon Kendra knowledge base. |
| `sqlKnowledgeBaseConfiguration` | [SqlKnowledgeBaseConfiguration](shapes-2.md#sqlknowledgebaseconfiguration) | no |  | Specifies configurations for a knowledge base connected to an SQL database. |

### KnowledgeBaseDocument

- Kind: structure
- Contains information about a document to ingest into a knowledge base and metadata to associate with it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadata` | [DocumentMetadata](shapes-2.md#documentmetadata) | no |  | Contains the metadata to associate with the document. |
| `content` | [DocumentContent](shapes-3.md#documentcontent) | yes |  | Contains the content of the document. |

### KnowledgeBaseFlowNodeConfiguration

- Kind: structure
- Contains configurations for a knowledge base node in a flow. This node takes a query as the input and returns, as the output, the retrieved responses directly (as an array) or a response generated based on the retrieved responses. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^$\|^[0-9a-zA-Z]+$`; model default `""` | The unique identifier of the knowledge base to query. |
| `modelId` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The unique identifier of the model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) to use to generate a response from the query results. Omit this field if you want to return the retrieved results as an array. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | Contains configurations for a guardrail to apply during query and response generation for the knowledge base in this configuration. |
| `numberOfResults` | integer | no | range 1..100 | The number of results to retrieve from the knowledge base. |
| `promptTemplate` | [KnowledgeBasePromptTemplate](shapes-1.md#knowledgebaseprompttemplate) | no |  | A custom prompt template to use with the knowledge base for generating responses. |
| `inferenceConfiguration` | [PromptInferenceConfiguration](shapes-2.md#promptinferenceconfiguration) | no |  | Contains inference configurations for the prompt. |
| `rerankingConfiguration` | [VectorSearchRerankingConfiguration](shapes-3.md#vectorsearchrerankingconfiguration) | no |  | The configuration for reranking the retrieved results from the knowledge base to improve relevance. |
| `orchestrationConfiguration` | [KnowledgeBaseOrchestrationConfiguration](shapes-2.md#knowledgebaseorchestrationconfiguration) | no |  | The configuration for orchestrating the retrieval and generation process in the knowledge base node. |

### LoopFlowNodeConfiguration

- Kind: structure
- Contains configurations for the nodes of a DoWhile loop in your flow.<br>A DoWhile loop is made up of the following nodes:<br>- `Loop` - The container node that holds the loop's flow definition. This node encompasses the entire loop structure.<br>- `LoopInput` - The entry point node for the loop. This node receives inputs from nodes outside the loop and from previous loop iterations.<br>- Body nodes - The processing nodes that execute within each loop iteration. These can be nodes for handling data in your flow, such as a prompt or Lambda function nodes. Some node types aren't supported inside a DoWhile loop body. For more information, see [LoopIncompatibleNodeTypeFlowValidationDetails](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_LoopIncompatibleNodeTypeFlowValidationDetails.html).<br>- `LoopController` - The node that evaluates whether the loop should continue or exit based on a condition.<br>These nodes work together to create a loop that runs at least once and continues until a specified condition is met or a maximum number of iterations is reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | yes | sensitive | The definition of the DoWhile loop nodes and connections between nodes in the flow. |

### ManagedKnowledgeBaseConfiguration

- Kind: structure
- Configurations for a managed knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `embeddingModelType` | [EmbeddingModelType](shapes-1.md#embeddingmodeltype) | no |  | Choose CUSTOM to provide your own Bedrock embedding model ARN. Choose MANAGED to use a service-managed embedding model. |
| `embeddingModelArn` | string | no | length 20..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN for the embeddings model. |
| `embeddingModelConfiguration` | [EmbeddingModelConfiguration](shapes-3.md#embeddingmodelconfiguration) | no |  | The configuration details for the embeddings model. Not required when choosing the MANAGED embeddingModelType. |
| `serverSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | no |  | Contains the configuration for server-side encryption for your managed knowledge base. |
| `supplementalDataStorageConfiguration` | [SupplementalDataStorageConfiguration](shapes-3.md#supplementaldatastorageconfiguration) | no |  | Use this object to specify the Amazon S3 location that the knowledge base uses to process and ingest multimodal content. This field is required when you use a native multimodal embedding model. |

### ManagedKnowledgeBaseConnectorConfiguration

- Kind: structure
- Configuration for managed knowledge base connector data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deletionProtectionConfiguration` | [DeletionProtectionConfiguration](shapes-1.md#deletionprotectionconfiguration) | no |  | A safeguard against accidental bulk deletion of indexed content. |
| `mediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-3.md#mediaextractionconfiguration) | no |  | Configuration for extracting media (images, audio, video) from data source files. |
| `connectorParameters` | document | no |  | Connector-specific parameters. For more information, see [Connect a data source](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-connect-ds.html). |
| `syncSchedule` | [SyncSchedule](shapes-3.md#syncschedule) | no |  | The recurring schedule on which the connector automatically syncs this data source. If not specified, the data source is not synced automatically and you start each sync yourself. Not supported for the Custom connector. |

### MediaExtractionConfiguration

- Kind: structure
- Configuration for media extraction settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageExtractionConfiguration` | [ImageExtractionConfiguration](shapes-1.md#imageextractionconfiguration) | no |  | Configuration for image extraction. |
| `audioExtractionConfiguration` | [AudioExtractionConfiguration](shapes-1.md#audioextractionconfiguration) | no |  | Configuration for audio extraction. |
| `videoExtractionConfiguration` | [VideoExtractionConfiguration](shapes-3.md#videoextractionconfiguration) | no |  | Configuration for video extraction. |

### ParameterDetail

- Kind: structure
- Contains details about a parameter in a function for an action group.<br>This data type is used in the following API operations:<br>- [CreateAgentActionGroup request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateAgentActionGroup.html#API_agent_CreateAgentActionGroup_RequestSyntax)<br>- [CreateAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_CreateAgentActionGroup.html#API_agent_CreateAgentActionGroup_ResponseSyntax)<br>- [UpdateAgentActionGroup request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_UpdateAgentActionGroup.html#API_agent_UpdateAgentActionGroup_RequestSyntax)<br>- [UpdateAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_UpdateAgentActionGroup.html#API_agent_UpdateAgentActionGroup_ResponseSyntax)<br>- [GetAgentActionGroup response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetAgentActionGroup.html#API_agent_GetAgentActionGroup_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..500 | A description of the parameter. Helps the foundation model determine how to elicit the parameters from the user. |
| `type` | [Type](shapes-3.md#type) | yes |  | The data type of the parameter. |
| `required` | boolean | no |  | Whether the parameter is required for the agent to complete the function for action group invocation. |

### PromptFlowNodeConfiguration

- Kind: structure
- Contains configurations for a prompt node in the flow. You can use a prompt from Prompt management or you can define one in this node. If the prompt contains variables, the inputs into this node will fill in the variables. The output from this node is the response generated by the model. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [PromptFlowNodeSourceConfiguration](shapes-3.md#promptflownodesourceconfiguration) | yes |  | Specifies whether the prompt is from Prompt management or defined inline. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | Contains configurations for a guardrail to apply to the prompt in this node and the response generated from it. |

### PromptFlowNodeInlineConfiguration

- Kind: structure
- Contains configurations for a prompt defined inline in the node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateType` | [PromptTemplateType](shapes-2.md#prompttemplatetype) | yes | model default `"TEXT"` | The type of prompt template. |
| `templateConfiguration` | [PromptTemplateConfiguration](shapes-3.md#prompttemplateconfiguration) | yes |  | Contains a prompt and variables in the prompt that can be replaced with values at runtime. |
| `modelId` | string | yes | length 0..2048; pattern `^$\|^(arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$`; model default `""` | The unique identifier of the model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) to run inference with. |
| `inferenceConfiguration` | [PromptInferenceConfiguration](shapes-2.md#promptinferenceconfiguration) | no |  | Contains inference configurations for the prompt. |
| `additionalModelRequestFields` | document | no |  | Additional fields to be included in the model request for the Prompt node. |

### PromptFlowNodeSourceConfiguration

- Kind: union
- Contains configurations for a prompt and whether it is from Prompt management or defined inline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | [PromptFlowNodeResourceConfiguration](shapes-2.md#promptflownoderesourceconfiguration) | no |  | Contains configurations for a prompt from Prompt management. |
| `inline` | [PromptFlowNodeInlineConfiguration](shapes-3.md#promptflownodeinlineconfiguration) | no |  | Contains configurations for a prompt that is defined inline |

### PromptTemplateConfiguration

- Kind: union
- Contains the message for a prompt. For more information, see [Construct and store reusable prompts with Prompt management in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | [TextPromptTemplateConfiguration](shapes-3.md#textprompttemplateconfiguration) | no | sensitive | Contains configurations for the text in a message for a prompt. |
| `chat` | [ChatPromptTemplateConfiguration](shapes-3.md#chatprompttemplateconfiguration) | no | sensitive | Contains configurations to use the prompt in a conversational format. |

### PromptVariant

- Kind: structure
- Contains details about a variant of the prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the prompt variant. |
| `templateType` | [PromptTemplateType](shapes-2.md#prompttemplatetype) | yes |  | The type of prompt template to use. |
| `templateConfiguration` | [PromptTemplateConfiguration](shapes-3.md#prompttemplateconfiguration) | yes |  | Contains configurations for the prompt template. |
| `modelId` | string | no | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The unique identifier of the model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) with which to run inference on the prompt. |
| `inferenceConfiguration` | [PromptInferenceConfiguration](shapes-2.md#promptinferenceconfiguration) | no |  | Contains inference configurations for the prompt variant. |
| `metadata` | list<[PromptMetadataEntry](shapes-2.md#promptmetadataentry)> | no | length ..50; sensitive | An array of objects, each containing a key-value pair that defines a metadata tag and value to attach to a prompt variant. |
| `additionalModelRequestFields` | document | no |  | Contains model-specific inference configurations that aren't in the `inferenceConfiguration` field. To see model-specific inference parameters, see [Inference request parameters and response fields for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `genAiResource` | [PromptGenAiResource](shapes-2.md#promptgenairesource) | no | sensitive | Specifies a generative AI resource with which to use the prompt. |

### StorageFlowNodeConfiguration

- Kind: structure
- Contains configurations for a Storage node in a flow. This node stores the input in an Amazon S3 location that you specify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceConfiguration` | [StorageFlowNodeServiceConfiguration](shapes-2.md#storageflownodeserviceconfiguration) | yes |  | Contains configurations for the service to use for storing the input into the node. |

### SupplementalDataStorageConfiguration

- Kind: structure
- Specifies configurations for the storage location of multimedia content (images, audio, and video) extracted from multimodal documents in your data source. This content can be retrieved and returned to the end user with timestamp references for audio and video segments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageLocations` | list<[SupplementalDataStorageLocation](shapes-3.md#supplementaldatastoragelocation)> | yes | length 1..1 | A list of objects specifying storage locations for multimedia content (images, audio, and video) extracted from multimodal documents in your data source. |

### SupplementalDataStorageLocation

- Kind: structure
- Contains information about a storage location for multimedia content (images, audio, and video) extracted from multimodal documents in your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SupplementalDataStorageLocationType](shapes-3.md#supplementaldatastoragelocationtype) | yes |  | Specifies the storage service used for this location. |
| `s3Location` | [S3Location](shapes-2.md#s3location) | no |  | Contains information about the Amazon S3 location for the extracted multimedia content. |

### SupplementalDataStorageLocationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### SupportedLanguages

- Kind: enum

| Value | Description |
|---|---|
| `Python_3` |  |

### SyncSchedule

- Kind: union
- The recurring schedule on which a managed knowledge base connector automatically syncs its data source. Specify exactly one of `daily`, `weekly`, or `monthly`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daily` | [DailySchedule](shapes-1.md#dailyschedule) | no |  | A daily sync that runs once a day at a system-chosen off-peak time. The run time is not configurable. |
| `weekly` | [WeeklySchedule](shapes-3.md#weeklyschedule) | no |  | A weekly sync that runs once a week on the specified day of the week. |
| `monthly` | [MonthlySchedule](shapes-2.md#monthlyschedule) | no |  | A monthly sync that runs once a month on the specified day of the month. |

### SystemContentBlock

- Kind: union
- Contains a system prompt to provide context to the model or to describe how it should behave. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1.. | The text in the system prompt. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | Creates a cache checkpoint within a tool designation |

### TextContentDoc

- Kind: structure
- Contains information about content defined inline in text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | yes | length 1..5242880; sensitive | The text of the content. |

### TextPromptTemplateConfiguration

- Kind: structure
- Contains configurations for a text prompt template. To include a variable, enclose a word in double curly braces as in `{{variable}}`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..; sensitive | The message for the prompt. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | A cache checkpoint within a template configuration. |
| `inputVariables` | list<[PromptInputVariable](shapes-2.md#promptinputvariable)> | no | length ..20; sensitive | An array of the variables in the prompt template. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The number of requests exceeds the limit. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### Tool

- Kind: union
- Contains configurations for a tool that a model can use when generating a response. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolSpec` | [ToolSpecification](shapes-3.md#toolspecification) | no |  | The specification for the tool. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | Creates a cache checkpoint within a tool designation |

### ToolChoice

- Kind: union
- Defines which tools the model should request when invoked. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `auto` | [AutoToolChoice](shapes-1.md#autotoolchoice) | no |  | Defines tools. The model automatically decides whether to call a tool or to generate text instead. |
| `any` | [AnyToolChoice](shapes-1.md#anytoolchoice) | no |  | Defines tools, at least one of which must be requested by the model. No text is generated but the results of tool use are sent back to the model to help generate a response. |
| `tool` | [SpecificToolChoice](shapes-2.md#specifictoolchoice) | no |  | Defines a specific tool that the model must request. No text is generated but the results of tool use are sent back to the model to help generate a response. |

### ToolConfiguration

- Kind: structure
- Configuration information for the tools that the model can use when generating a response. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | list<[Tool](shapes-3.md#tool)> | yes | length 1..; sensitive | An array of tools to pass to a model. |
| `toolChoice` | [ToolChoice](shapes-3.md#toolchoice) | no | sensitive | Defines which tools the model should request when invoked. |

### ToolInputSchema

- Kind: union
- The input schema for the tool. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `json` | document | no |  | A JSON object defining the input schema for the tool. |

### ToolSpecification

- Kind: structure
- Contains a specification for a tool. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the tool. |
| `description` | string | no | length 1.. | The description of the tool. |
| `inputSchema` | [ToolInputSchema](shapes-3.md#toolinputschema) | yes |  | The input schema for the tool. |
| `strict` | boolean | no |  | Whether the tool schema is strictly enforced. |

### Transformation

- Kind: structure
- A custom processing step for documents moving through a data source ingestion pipeline. To process documents after they have been converted into chunks, set the step to apply to `POST_CHUNKING`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformationFunction` | [TransformationFunction](shapes-3.md#transformationfunction) | yes |  | A Lambda function that processes documents. |
| `stepToApply` | [StepType](shapes-2.md#steptype) | yes |  | When the service applies the transformation. |

### TransformationFunction

- Kind: structure
- A Lambda function that processes documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformationLambdaConfiguration` | [TransformationLambdaConfiguration](shapes-3.md#transformationlambdaconfiguration) | yes |  | The Lambda function. |

### TransformationLambdaConfiguration

- Kind: structure
- A Lambda function that processes documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaArn` | string | yes | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The function's ARN identifier. |

### TrustedIdentitySource

- Kind: union
- An identity source that you want a knowledge base to trust for identity-enhanced sessions. Specify exactly one of `identityStoreArn` or `identityProviderArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityStoreArn` | string | no | length 62..256; pattern `^arn:aws(-[a-z]{1,5}){0,3}:identitystore::[0-9]{12}:identitystore/(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of an AWS IAM Identity Center identity store. The knowledge base trusts sessions whose user comes from this identity store. |
| `identityProviderArn` | string | no | length 20..512; pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:iam::[0-9]{12}:(saml\|oidc)-provider/.+$` | The Amazon Resource Name (ARN) of an AWS Identity and Access Management (IAM) Security Assertion Markup Language (SAML) or OpenID Connect (OIDC) identity provider. The knowledge base trusts sessions that are federated through this identity provider. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `number` |  |
| `integer` |  |
| `boolean` |  |
| `array` |  |

### UnfulfilledNodeInputFlowValidationDetails

- Kind: structure
- Details about an unfulfilled node input with no valid connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the unfulfilled input. |
| `input` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the unfulfilled input. An input is unfulfilled if there are no data connections to it. |

### UnknownConnectionConditionFlowValidationDetails

- Kind: structure
- Details about an unknown condition for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with the unknown condition. |

### UnknownConnectionSourceFlowValidationDetails

- Kind: structure
- Details about an unknown source node for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with the unknown source. |

### UnknownConnectionSourceOutputFlowValidationDetails

- Kind: structure
- Details about an unknown source output for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with the unknown source output. |

### UnknownConnectionTargetFlowValidationDetails

- Kind: structure
- Details about an unknown target node for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with the unknown target. |

### UnknownConnectionTargetInputFlowValidationDetails

- Kind: structure
- Details about an unknown target input for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with the unknown target input. |

### UnknownNodeInputFlowValidationDetails

- Kind: structure
- Details about an unknown input for a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the unknown input. |
| `input` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node with the unknown input. |

### UnknownNodeOutputFlowValidationDetails

- Kind: structure
- Details about an unknown output for a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node with the unknown output. |
| `output` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the unknown output. |

### UnreachableNodeFlowValidationDetails

- Kind: structure
- Details about an unreachable node in the flow. A node is unreachable when there are no paths to it from any starting node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the unreachable node. |

### UnsatisfiedConnectionConditionsFlowValidationDetails

- Kind: structure
- Details about unsatisfied conditions for a connection. A condition is unsatisfied if it can never be true, for example two branches of condition node cannot be simultaneously true.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with unsatisfied conditions. |

### UnspecifiedFlowValidationDetails

- Kind: structure
- Details about an unspecified validation that doesn't fit other categories.

(no members)

### UrlConfiguration

- Kind: structure
- The configuration of web URLs that you want to crawl. You should be authorized to crawl the URLs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `seedUrls` | list<[SeedUrl](shapes-2.md#seedurl)> | no | length 1..100 | One or more seed or starting point URLs. |

### UserContextModeForRetrieval

- Kind: enum
- Specifies the end-user identity that a knowledge base uses to filter retrieval results by document access controls. Valid values:<br>- `API_INPUT_ONLY` – The knowledge base uses only the user context in the request. This is the default.<br>- `IDENTITY_ENHANCED_SESSION_ELSE_API_INPUT` – The knowledge base uses the user identity from a trusted identity-enhanced session. If you also include a user context in the request, it must match the session identity. Otherwise, the request fails with a validation error. If you don't make the request with an identity-enhanced session, the knowledge base uses the user context in the request.<br>- `IDENTITY_ENHANCED_SESSION` – The knowledge base uses only the user identity from a trusted identity-enhanced session and ignores any user context in the request.

| Value | Description |
|---|---|
| `API_INPUT_ONLY` |  |
| `IDENTITY_ENHANCED_SESSION_ELSE_API_INPUT` |  |
| `IDENTITY_ENHANCED_SESSION` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Input validation failed. Check your request parameters and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |
| `fieldList` | list<[ValidationExceptionField](shapes-3.md#validationexceptionfield)> | no |  | A list of objects containing fields that caused validation errors and their corresponding validation error messages. |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an validation error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[\s\S]+$` | The name of the field. |
| `message` | string | yes | pattern `^[\s\S]+$` | A message describing why this field failed validation. |

### VectorIngestionConfiguration

- Kind: structure
- Contains details about how to ingest the documents in a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunkingConfiguration` | [ChunkingConfiguration](shapes-2.md#chunkingconfiguration) | no |  | Details about how to chunk the documents in the data source. A chunk refers to an excerpt from a data source that is returned when the knowledge base that it belongs to is queried. |
| `customTransformationConfiguration` | [CustomTransformationConfiguration](shapes-3.md#customtransformationconfiguration) | no |  | A custom document transformer for parsed data source documents. |
| `parsingConfiguration` | [ParsingConfiguration](shapes-2.md#parsingconfiguration) | no |  | Configurations for a parser to use for parsing documents in your data source. If you exclude this field, the default parser will be used. |
| `contextEnrichmentConfiguration` | [ContextEnrichmentConfiguration](shapes-1.md#contextenrichmentconfiguration) | no |  | The context enrichment configuration used for ingestion of the data into the vector store. |

### VectorKnowledgeBaseConfiguration

- Kind: structure
- Contains details about the model used to create vector embeddings for the knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `embeddingModelArn` | string | yes | length 20..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The Amazon Resource Name (ARN) of the model used to create vector embeddings for the knowledge base. |
| `embeddingModelConfiguration` | [EmbeddingModelConfiguration](shapes-3.md#embeddingmodelconfiguration) | no |  | The embeddings model configuration details for the vector model used in Knowledge Base. |
| `supplementalDataStorageConfiguration` | [SupplementalDataStorageConfiguration](shapes-3.md#supplementaldatastorageconfiguration) | no |  | If you include multimodal data from your data source, use this object to specify configurations for the storage location of the images extracted from your documents. These images can be retrieved and returned to the end user. They can also be used in generation when using [RetrieveAndGenerate](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html). |

### VectorSearchBedrockRerankingConfiguration

- Kind: structure
- Configures the Amazon Bedrock reranker model to improve the relevance of retrieved results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [VectorSearchBedrockRerankingModelConfiguration](shapes-3.md#vectorsearchbedrockrerankingmodelconfiguration) | yes |  | Specifies the configuration for the Amazon Bedrock reranker model. |
| `numberOfRerankedResults` | integer | no | range 1..100 | Specifies the number of results to return after reranking. |
| `metadataConfiguration` | [MetadataConfigurationForReranking](shapes-2.md#metadataconfigurationforreranking) | no |  | Specifies how metadata fields should be handled during the reranking process. |

### VectorSearchBedrockRerankingModelConfiguration

- Kind: structure
- Configures the Amazon Bedrock model used for reranking retrieved results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/(.*))?$` | The Amazon Resource Name (ARN) of the Amazon Bedrock reranker model. |
| `additionalModelRequestFields` | map<string, document> | no |  | Specifies additional model-specific request parameters as key-value pairs that are included in the request to the Amazon Bedrock reranker model. |

### VectorSearchRerankingConfiguration

- Kind: structure
- Specifies how retrieved results from a knowledge base are reranked to improve relevance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [VectorSearchRerankingConfigurationType](shapes-3.md#vectorsearchrerankingconfigurationtype) | yes |  | Specifies the type of reranking model to use. Currently, the only supported value is `BEDROCK_RERANKING_MODEL`. |
| `bedrockRerankingConfiguration` | [VectorSearchBedrockRerankingConfiguration](shapes-3.md#vectorsearchbedrockrerankingconfiguration) | no |  | Specifies the configuration for using an Amazon Bedrock reranker model to rerank retrieved results. |

### VectorSearchRerankingConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `BEDROCK_RERANKING_MODEL` |  |

### VideoConfiguration

- Kind: structure
- Configuration settings for processing video content in multimodal knowledge bases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `segmentationConfiguration` | [VideoSegmentationConfiguration](shapes-3.md#videosegmentationconfiguration) | yes |  | Configuration for segmenting video content during processing. |

### VideoExtractionConfiguration

- Kind: structure
- Configuration for video extraction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `videoExtractionStatus` | [EnabledOrDisabledState](shapes-1.md#enabledordisabledstate) | yes |  | Whether video extraction is enabled or disabled. |

### VideoSegmentationConfiguration

- Kind: structure
- Configuration for segmenting video content during multimodal knowledge base ingestion. Determines how video files are divided into chunks for processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fixedLengthDuration` | integer | yes | range 1..30 | The duration in seconds for each video segment. Video files will be divided into chunks of this length for processing. |

### VpcConfiguration

- Kind: structure
- Contains the details of a VPC configuration, including its connection settings, resolution mode, and current lifecycle status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcConfigurationId` | string | yes | length 32..32; pattern `^[a-z0-9](?:[a-z0-9-]{30}[a-z0-9])$` | The unique identifier of the VPC configuration. |
| `status` | [VpcConfigurationStatus](shapes-3.md#vpcconfigurationstatus) | yes |  | The current lifecycle status of the VPC configuration. |
| `statusMessage` | string | no | length 1..2048 | Additional detail about the current status, such as the cause of a `CREATE_FAILED` or `DELETE_FAILED` status. |
| `vpcId` | string | yes | length 1..64; pattern `^vpc-[a-zA-Z0-9]+$` | The identifier of the VPC that the knowledge base connects through to reach the resource. |
| `subnetIds` | list<string> | yes | length 1..6 | The subnets that the knowledge base uses to connect to the resource. |
| `resourceTarget` | string | yes | length 1..255 | The private IPv4 address or DNS name of the resource. |
| `port` | integer | yes | range 1..65535 | The port on which the resource is reached. |
| `protocol` | [VpcProtocol](shapes-3.md#vpcprotocol) | yes |  | The protocol used to connect to the resource. |
| `resolutionMode` | [VpcResolutionMode](shapes-3.md#vpcresolutionmode) | yes |  | Specifies how the resource target is resolved. |
| `hostHeader` | string | no | length 1..255; pattern `^[A-Za-z0-9._:\[\]-]{1,255}$` | The HTTP `Host` header value sent when invoking the resource, if configured. |
| `tlsServerName` | string | no | length 1..253; pattern `^(\*\.)?([A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)*[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?$` | The expected TLS server name that the service matches against the Subject Alternative Names on the resource's TLS certificate. Present when `protocol` is `HTTPS`. |
| `name` | string | no | length 1..128; pattern `^[a-zA-Z0-9]([a-zA-Z0-9 _-]*[a-zA-Z0-9])?$` | The human-readable name of the VPC configuration, if provided. |
| `description` | string | no | length 0..512; pattern `^[^\p{C}]*$` | The description of the VPC configuration, if provided. |
| `createdAt` | timestamp | yes |  | The time at which the VPC configuration was created. |
| `updatedAt` | timestamp | yes |  | The time at which the VPC configuration was last updated. |

### VpcConfigurationStatus

- Kind: enum
- The lifecycle status of a VPC configuration. Valid values:<br>- `CREATING` – The configuration is being created.<br>- `CREATED` – The configuration is ready to use.<br>- `DELETING` – The configuration is being deleted.<br>- `CREATE_FAILED` – Creation failed. See `statusMessage` for the cause.<br>- `DELETE_FAILED` – Deletion failed. See `statusMessage` for the cause.

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |

### VpcConfigurationSummary

- Kind: structure
- A summary of a VPC configuration returned by `ListVpcConfigurations`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcConfigurationId` | string | yes | length 32..32; pattern `^[a-z0-9](?:[a-z0-9-]{30}[a-z0-9])$` | The unique identifier of the VPC configuration. |
| `status` | [VpcConfigurationStatus](shapes-3.md#vpcconfigurationstatus) | yes |  | The current lifecycle status of the VPC configuration. |
| `statusMessage` | string | no | length 1..2048 | Additional detail about the current status, such as the cause of a failure. |
| `vpcId` | string | yes | length 1..64; pattern `^vpc-[a-zA-Z0-9]+$` | The identifier of the VPC that the knowledge base connects through to reach the resource. |
| `resourceTarget` | string | yes | length 1..255 | The private IPv4 address or DNS name of the resource. |
| `port` | integer | yes | range 1..65535 | The port on which the resource is reached. |
| `protocol` | [VpcProtocol](shapes-3.md#vpcprotocol) | yes |  | The protocol used to connect to the resource. |
| `resolutionMode` | [VpcResolutionMode](shapes-3.md#vpcresolutionmode) | yes |  | Specifies how the resource target is resolved. |
| `hostHeader` | string | no | length 1..255; pattern `^[A-Za-z0-9._:\[\]-]{1,255}$` | The HTTP `Host` header value sent when invoking the resource, if configured. |
| `tlsServerName` | string | no | length 1..253; pattern `^(\*\.)?([A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)*[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?$` | The expected TLS server name that the service matches against the Subject Alternative Names on the resource's TLS certificate. Present when `protocol` is `HTTPS`. |
| `name` | string | no | length 1..128; pattern `^[a-zA-Z0-9]([a-zA-Z0-9 _-]*[a-zA-Z0-9])?$` | The human-readable name of the VPC configuration, if provided. |
| `description` | string | no | length 0..512; pattern `^[^\p{C}]*$` | The description of the VPC configuration, if provided. |
| `createdAt` | timestamp | yes |  | The time at which the VPC configuration was created. |

### VpcProtocol

- Kind: enum
- The protocol used to connect to the resource. Valid values:<br>- `HTTP` – Connect over plaintext HTTP.<br>- `HTTPS` – Connect over TLS.

| Value | Description |
|---|---|
| `HTTP` |  |
| `HTTPS` |  |

### VpcResolutionMode

- Kind: enum
- Controls how a domain-name resource target is resolved. This applies only when the target is a domain name; it has no effect for IP-address targets. In all cases the resolved address must be reachable from inside the VPC. Valid values:<br>- `IN_VPC` (default, recommended) – The target domain name is resolved privately, using the DNS resolvers of the VPC.<br>- `PUBLIC` – The target domain name is resolved against public DNS resolvers, for the uncommon case where the name must resolve through public DNS but the resulting address remains reachable from the VPC.

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `IN_VPC` |  |

### WebCrawlerConfiguration

- Kind: structure
- The configuration of web URLs that you want to crawl. You should be authorized to crawl the URLs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crawlerLimits` | [WebCrawlerLimits](shapes-3.md#webcrawlerlimits) | no |  | The configuration of crawl limits for the web URLs. |
| `inclusionFilters` | list<string> | no | length 1..25; sensitive | A list of one or more inclusion regular expression patterns to include certain URLs. If you specify an inclusion and exclusion filter/pattern and both match a URL, the exclusion filter takes precedence and the web content of the URL isn’t crawled. |
| `exclusionFilters` | list<string> | no | length 1..25; sensitive | A list of one or more exclusion regular expression patterns to exclude certain URLs. If you specify an inclusion and exclusion filter/pattern and both match a URL, the exclusion filter takes precedence and the web content of the URL isn’t crawled. |
| `scope` | [WebScopeType](shapes-3.md#webscopetype) | no |  | The scope of what is crawled for your URLs.<br>You can choose to crawl only web pages that belong to the same host or primary domain. For example, only web pages that contain the seed URL "https://docs.aws.amazon.com/bedrock/latest/userguide/" and no other domains. You can choose to include sub domains in addition to the host or primary domain. For example, web pages that contain "aws.amazon.com" can also include sub domain "docs.aws.amazon.com". |
| `userAgent` | string | no | length 15..40; sensitive | Returns the user agent suffix for your web crawler. |
| `userAgentHeader` | string | no | length 61..86; sensitive | A string used for identifying the crawler or bot when it accesses a web server. The user agent header value consists of the `bedrockbot`, UUID, and a user agent suffix for your crawler (if one is provided). By default, it is set to `bedrockbot_UUID`. You can optionally append a custom suffix to `bedrockbot_UUID` to allowlist a specific user agent permitted to access your source URLs. |

### WebCrawlerLimits

- Kind: structure
- The rate limits for the URLs that you want to crawl. You should be authorized to crawl the URLs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rateLimit` | integer | no | range 1..300 | The max rate at which pages are crawled, up to 300 per minute per host. |
| `maxPages` | integer | no | range 1.. | The max number of web pages crawled from your source URLs, up to 25,000 pages. If the web pages exceed this limit, the data source sync will fail and no web pages will be ingested. |

### WebDataSourceConfiguration

- Kind: structure
- The configuration details for the web data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfiguration` | [WebSourceConfiguration](shapes-3.md#websourceconfiguration) | yes |  | The source configuration details for the web data source. |
| `crawlerConfiguration` | [WebCrawlerConfiguration](shapes-3.md#webcrawlerconfiguration) | no |  | The Web Crawler configuration details for the web data source. |

### WebScopeType

- Kind: enum

| Value | Description |
|---|---|
| `HOST_ONLY` |  |
| `SUBDOMAINS` |  |

### WebSourceConfiguration

- Kind: structure
- The configuration of the URL/URLs for the web content that you want to crawl. You should be authorized to crawl the URLs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `urlConfiguration` | [UrlConfiguration](shapes-3.md#urlconfiguration) | yes |  | The configuration of the URL/URLs. |

### WeeklySchedule

- Kind: structure
- A weekly sync on a specified day of the week.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | yes |  | The day of the week on which the weekly sync runs. |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentBuildTimeLambda` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `BedrockEmbeddingModelConfiguration`: `audio` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use Managed Knowledge Base's modelConfiguration field. https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html", since "2026-09-01"); `video` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use Managed Knowledge Base's modelConfiguration field. https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html", since "2026-09-01").

## Related

- [README](README.md)
