---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json
---

# Agents for Amazon Bedrock Runtime data types (bedrock-agent-runtime) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agent-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json#L16271-L16281 (shape `TextToSqlConfigurationType`, lines 16271-16281 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentruntime#TextToSqlConfigurationType": {
      "type": "enum",
      "members": {
        "KNOWLEDGE_BASE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "KNOWLEDGE_BASE"
          }
        }
      }
    },
```

## Options / Props

### APISchema

- Kind: union
- Contains details about the OpenAPI schema for the action group. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). You can either include the schema directly in the payload field or you can upload it to an S3 bucket and specify the S3 bucket location in the s3 field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Identifier](shapes-3.md#s3identifier) | no |  | Contains details about the S3 object containing the OpenAPI schema for the action group. |
| `payload` | string | no | sensitive | The JSON or YAML-formatted payload defining the OpenAPI schema for the action group. |

### ActionGroupInvocationOutput

- Kind: structure
- Contains the JSON-formatted string returned by the API invoked by the action group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | sensitive | The JSON-formatted string returned by the API invoked by the action group. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the action group output. |

### AgentActionGroup

- Kind: structure
- Contains details of the inline agent's action group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroupName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The name of the action group. |
| `description` | string | no | length 1..200; sensitive | A description of the action group. |
| `parentActionGroupSignature` | [ActionGroupSignature](shapes-1.md#actiongroupsignature) | no |  | Specify a built-in or computer use action for this action group. If you specify a value, you must leave the `description`, `apiSchema`, and `actionGroupExecutor` fields empty for this action group.<br>- To allow your agent to request the user for additional information when trying to complete a task, set this field to `AMAZON.UserInput`.<br>- To allow your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to `AMAZON.CodeInterpreter`.<br>- To allow your agent to use an Anthropic computer use tool, specify one of the following values.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. When operating computer use functionality, we recommend taking additional security precautions, such as executing computer actions in virtual environments with restricted data access and limited internet connectivity. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agent-computer-use.html).<br>- `ANTHROPIC.Computer` - Gives the agent permission to use the mouse and keyboard and take screenshots.<br>- `ANTHROPIC.TextEditor` - Gives the agent permission to view, create and edit files.<br>- `ANTHROPIC.Bash` - Gives the agent permission to run commands in a bash shell. |
| `actionGroupExecutor` | [ActionGroupExecutor](shapes-1.md#actiongroupexecutor) | no |  | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action or the custom control method for handling the information elicited from the user. |
| `apiSchema` | [APISchema](shapes-3.md#apischema) | no |  | Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). |
| `functionSchema` | [FunctionSchema](shapes-2.md#functionschema) | no |  | Contains details about the function schema for the action group or the JSON or YAML-formatted payload defining the schema. |
| `parentActionGroupSignatureParams` | map<string, string> | no |  | The configuration settings for a computer use action.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agent-computer-use.html). |

### AgentCollaboratorInputPayload

- Kind: structure
- Input for an agent collaborator. The input can be text or an action invocation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PayloadType](shapes-2.md#payloadtype) | no |  | The input type. |
| `text` | string | no | sensitive | Input text. |
| `returnControlResults` | [ReturnControlResults](shapes-3.md#returncontrolresults) | no |  | An action invocation result. |

### AgentCollaboratorInvocationInput

- Kind: structure
- An agent collaborator invocation input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCollaboratorName` | string | no |  | The collaborator's name. |
| `agentCollaboratorAliasArn` | string | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The collaborator's alias ARN. |
| `input` | [AgentCollaboratorInputPayload](shapes-3.md#agentcollaboratorinputpayload) | no |  | Text or action invocation result input for the collaborator. |

### AgentCollaboratorInvocationOutput

- Kind: structure
- Output from an agent collaborator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCollaboratorName` | string | no |  | The output's agent collaborator name. |
| `agentCollaboratorAliasArn` | string | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The output's agent collaborator alias ARN. |
| `output` | [AgentCollaboratorOutputPayload](shapes-3.md#agentcollaboratoroutputpayload) | no |  | The output's output. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the output from the agent collaborator. |

### AgentCollaboratorOutputPayload

- Kind: structure
- Output from an agent collaborator. The output can be text or an action invocation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PayloadType](shapes-2.md#payloadtype) | no |  | The type of output. |
| `text` | string | no | sensitive | Text output. |
| `returnControlPayload` | [ReturnControlPayload](shapes-3.md#returncontrolpayload) | no | sensitive | An action invocation result. |

### AgenticRetrieveStreamResponseOutput

- Kind: union
- The streaming output for agentic retrieval, containing results, traces, and errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | [AgenticRetrieveResultEvent](shapes-2.md#agenticretrieveresultevent) | no |  | A retrieval result event containing the retrieved items. |
| `traceEvent` | [AgenticRetrieveTraceEvent](shapes-2.md#agenticretrievetraceevent) | no |  | A trace event providing visibility into the retrieval process. |
| `responseEvent` | [AgenticRetrieveResponseEvent](shapes-1.md#agenticretrieveresponseevent) | no |  | A chunk of the generated answer. Emitted only when generateResponse is true. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  | An internal server error occurred. |
| `validationException` | [ValidationException](shapes-3.md#validationexception) | no |  | The request validation failed. |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-2.md#resourcenotfoundexception) | no |  | The specified resource was not found. |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  | The service quota has been exceeded. |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  | The request was throttled. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | Access to the resource was denied. |
| `conflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | A conflict occurred with the current state of the resource. |
| `dependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  | A dependency failed during the operation. |
| `badGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  | A bad gateway error occurred. |

### AgenticRetriever

- Kind: structure
- A retriever used in agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | A description of the retriever's purpose. |
| `configuration` | [RetrieverConfiguration](shapes-3.md#retrieverconfiguration) | yes |  | The configuration for this retriever. |

### Attribution

- Kind: structure
- Contains citations for a part of an agent response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `citations` | list<[Citation](shapes-3.md#citation)> | no |  | A list of citations and related information for a part of an agent response. |

### BedrockSessionContentBlock

- Kind: union
- A block of content that you pass to, or receive from, a Amazon Bedrock session in an invocation step. You pass the content to a session in the `payLoad` of the [PutInvocationStep](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_PutInvocationStep.html) API operation. You retrieve the content with the [GetInvocationStep](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_GetInvocationStep.html) API operation.<br>For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1.. | The text in the invocation step. |
| `image` | [ImageBlock](shapes-3.md#imageblock) | no |  | The image in the invocation step. |

### Citation

- Kind: structure
- An object containing a segment of the generated response that is based on a source in the knowledge base, alongside information about the source.<br>This data type is used in the following API operations:<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `citations` field<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `citations` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `generatedResponsePart` | [GeneratedResponsePart](shapes-3.md#generatedresponsepart) | no |  | Contains the generated response and metadata |
| `retrievedReferences` | list<[RetrievedReference](shapes-3.md#retrievedreference)> | no |  | Contains metadata about the sources cited for the generated response. |

### CitationEvent

- Kind: structure
- A citation event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `citation` | [Citation](shapes-3.md#citation) | no | deprecated: Citation is deprecated. Please use GeneratedResponsePart and RetrievedReferences for citation event. | The citation. |
| `generatedResponsePart` | [GeneratedResponsePart](shapes-3.md#generatedresponsepart) | no |  | The generated response to the citation event. |
| `retrievedReferences` | list<[RetrievedReference](shapes-3.md#retrievedreference)> | no |  | The retrieved references of the citation event. |

### CodeInterpreterInvocationOutput

- Kind: structure
- Contains the JSON-formatted string returned by the API invoked by the code interpreter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionOutput` | string | no |  | Contains the successful output returned from code execution |
| `executionError` | string | no |  | Contains the error returned from code execution. |
| `files` | list<string> | no |  | Contains output files, if generated by code execution. |
| `executionTimeout` | boolean | no |  | Indicates if the execution of the code timed out. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the output from the code interpreter. |

### Collaborator

- Kind: structure
- List of inline collaborators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerEncryptionKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the AWS KMS key that encrypts the inline collaborator. |
| `foundationModel` | string | yes | length 1..2048; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+))$\|(^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{1,20}):(\|[0-9]{12}):inference-profile/[a-zA-Z0-9-:.]+)$` | The foundation model used by the inline collaborator agent. |
| `instruction` | string | yes | length 40..; sensitive | Instruction that tell the inline collaborator agent what it should do and how it should interact with users. |
| `idleSessionTTLInSeconds` | integer | no | range 60..3600 | The number of seconds for which the Amazon Bedrock keeps information about the user's conversation with the inline collaborator agent.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout. |
| `actionGroups` | list<[AgentActionGroup](shapes-3.md#agentactiongroup)> | no |  | List of action groups with each action group defining tasks the inline collaborator agent needs to carry out. |
| `knowledgeBases` | list<[KnowledgeBase](shapes-3.md#knowledgebase)> | no |  | Knowledge base associated with the inline collaborator agent. |
| `guardrailConfiguration` | [GuardrailConfigurationWithArn](shapes-1.md#guardrailconfigurationwitharn) | no |  | Details of the guardwrail associated with the inline collaborator. |
| `promptOverrideConfiguration` | [PromptOverrideConfiguration](shapes-2.md#promptoverrideconfiguration) | no | sensitive | Contains configurations to override prompt templates in different parts of an inline collaborator sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html). |
| `agentCollaboration` | [AgentCollaboration](shapes-1.md#agentcollaboration) | no |  | Defines how the inline supervisor agent handles information across multiple collaborator agents to coordinate a final response. |
| `collaboratorConfigurations` | list<[CollaboratorConfiguration](shapes-2.md#collaboratorconfiguration)> | no |  | Settings of the collaborator agent. |
| `agentName` | string | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | Name of the inline collaborator agent which must be the same name as specified for `collaboratorName`. |

### ConditionResultEvent

- Kind: structure
- Contains information about a condition evaluation result during a flow execution. This event is generated when a condition node in the flow evaluates its conditions.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the condition node that evaluated the conditions. |
| `timestamp` | timestamp | yes |  | The timestamp when the condition evaluation occurred. |
| `satisfiedConditions` | list<[SatisfiedCondition](shapes-3.md#satisfiedcondition)> | yes | length 1..5 | A list of conditions that were satisfied during the evaluation. |

### ExternalSource

- Kind: structure
- The unique external source of the content contained in the wrapper object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceType` | [ExternalSourceType](shapes-1.md#externalsourcetype) | yes |  | The source type of the external source wrapper object. |
| `s3Location` | [S3ObjectDoc](shapes-3.md#s3objectdoc) | no |  | The S3 location of the external source wrapper object. |
| `byteContent` | [ByteContentDoc](shapes-1.md#bytecontentdoc) | no |  | The identifier, contentType, and data of the external source wrapper object. |

### ExternalSourcesGenerationConfiguration

- Kind: structure
- Contains the generation configuration of the external source wrapper object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptTemplate` | [PromptTemplate](shapes-2.md#prompttemplate) | no |  | Contain the textPromptTemplate string for the external source wrapper object. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | The configuration details for the guardrail. |
| `inferenceConfig` | [InferenceConfig](shapes-3.md#inferenceconfig) | no |  | Configuration settings for inference when using RetrieveAndGenerate to generate responses while using an external source. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional model parameters and their corresponding values not included in the textInferenceConfig structure for an external source. Takes in custom model parameters specific to the language model being used. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The latency configuration for the model. |

### ExternalSourcesRetrieveAndGenerateConfiguration

- Kind: structure
- The configurations of the external source wrapper object in the `retrieveAndGenerate` function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The model Amazon Resource Name (ARN) for the external source wrapper object in the `retrieveAndGenerate` function. |
| `sources` | list<[ExternalSource](shapes-3.md#externalsource)> | yes | length 1..1 | The document for the external source wrapper object in the `retrieveAndGenerate` function. |
| `generationConfiguration` | [ExternalSourcesGenerationConfiguration](shapes-3.md#externalsourcesgenerationconfiguration) | no |  | The prompt used with the external source wrapper object with the `retrieveAndGenerate` function. |

### FailureTrace

- Kind: structure
- Contains information about the failure of the interaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `failureReason` | string | no | sensitive | The reason the interaction failed. |
| `failureCode` | integer | no |  | The failure code for the trace. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Information about the failure that occurred. |

### FileSource

- Kind: structure
- The source file of the content contained in the wrapper object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceType` | [FileSourceType](shapes-1.md#filesourcetype) | yes |  | The source type of the files to attach. |
| `s3Location` | [S3ObjectFile](shapes-3.md#s3objectfile) | no |  | The s3 location of the files to attach. |
| `byteContent` | [ByteContentFile](shapes-1.md#bytecontentfile) | no |  | The data and the text of the attached files. |

### FinalResponse

- Kind: structure
- Contains details about the response to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | sensitive | The text in the response to the user. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the invoke agent operation. |

### FlowExecutionEvent

- Kind: union
- Represents an event that occurred during an flow execution. This is a union type that can contain one of several event types, such as node input and output events; flow input and output events; condition node result events, or failure events.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowInputEvent` | [FlowExecutionInputEvent](shapes-1.md#flowexecutioninputevent) | no | sensitive | Contains information about the inputs provided to the flow at the start of execution. |
| `flowOutputEvent` | [FlowExecutionOutputEvent](shapes-1.md#flowexecutionoutputevent) | no | sensitive | Contains information about the outputs produced by the flow at the end of execution. |
| `nodeInputEvent` | [NodeInputEvent](shapes-2.md#nodeinputevent) | no | sensitive | Contains information about the inputs provided to a specific node during execution. |
| `nodeOutputEvent` | [NodeOutputEvent](shapes-2.md#nodeoutputevent) | no | sensitive | Contains information about the outputs produced by a specific node during execution. |
| `conditionResultEvent` | [ConditionResultEvent](shapes-3.md#conditionresultevent) | no | sensitive | Contains information about a condition evaluation result during the flow execution. This event is generated when a condition node in the flow evaluates its conditions. |
| `nodeFailureEvent` | [NodeFailureEvent](shapes-2.md#nodefailureevent) | no | sensitive | Contains information about a failure that occurred at a specific node during execution. |
| `flowFailureEvent` | [FlowFailureEvent](shapes-1.md#flowfailureevent) | no | sensitive | Contains information about a failure that occurred at the flow level during execution. |
| `nodeActionEvent` | [NodeActionEvent](shapes-2.md#nodeactionevent) | no | sensitive | Contains information about an action (operation) called by a node during execution. |
| `nodeDependencyEvent` | [NodeDependencyEvent](shapes-3.md#nodedependencyevent) | no | sensitive | Contains information about an internal trace of a specific node during execution. |

### FlowResponseStream

- Kind: union
- The output of the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowOutputEvent` | [FlowOutputEvent](shapes-2.md#flowoutputevent) | no | sensitive | Contains information about an output from flow invocation. |
| `flowCompletionEvent` | [FlowCompletionEvent](shapes-1.md#flowcompletionevent) | no | sensitive | Contains information about why the flow completed. |
| `flowTraceEvent` | [FlowTraceEvent](shapes-3.md#flowtraceevent) | no |  | Contains information about a trace, which tracks an input or output for a node in the flow. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `validationException` | [ValidationException](shapes-3.md#validationexception) | no |  | Input validation failed. Check your request parameters and retry the request. |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-2.md#resourcenotfoundexception) | no |  | The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again. |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  | The number of requests exceeds the service quota. Resubmit your request later. |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  | The number of requests exceeds the limit. Resubmit your request later. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | The request is denied because of missing access permissions. Check your permissions and retry your request. |
| `conflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | There was a conflict performing an operation. Resolve the conflict and retry your request. |
| `dependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  | There was an issue with a dependency. Check the resource configurations and retry the request. |
| `badGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  | There was an issue with a dependency due to a server issue. Retry your request. |
| `flowMultiTurnInputRequestEvent` | [FlowMultiTurnInputRequestEvent](shapes-2.md#flowmultiturninputrequestevent) | no | sensitive | The event stream containing the multi-turn input request information from the flow. |

### FlowTrace

- Kind: union
- Contains information about an input or output for a node in the flow. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeInputTrace` | [FlowTraceNodeInputEvent](shapes-1.md#flowtracenodeinputevent) | no | sensitive | Contains information about the input into a node. |
| `nodeOutputTrace` | [FlowTraceNodeOutputEvent](shapes-1.md#flowtracenodeoutputevent) | no | sensitive | Contains information about the output from a node. |
| `conditionNodeResultTrace` | [FlowTraceConditionNodeResultEvent](shapes-1.md#flowtraceconditionnoderesultevent) | no | sensitive | Contains information about an output from a condition node. |
| `nodeActionTrace` | [FlowTraceNodeActionEvent](shapes-1.md#flowtracenodeactionevent) | no | sensitive | Contains information about an action (operation) called by a node. |
| `nodeDependencyTrace` | [FlowTraceDependencyEvent](shapes-3.md#flowtracedependencyevent) | no | sensitive | Contains information about an internal trace of a node. |

### FlowTraceDependencyEvent

- Kind: structure
- Contains information about a dependency trace event in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that generated the dependency trace. |
| `timestamp` | timestamp | yes |  | The date and time that the dependency trace was generated. |
| `traceElements` | [TraceElements](shapes-3.md#traceelements) | yes | sensitive | The trace elements containing detailed information about the dependency. |

### FlowTraceEvent

- Kind: structure
- Contains information about a trace, which tracks an input or output for a node in the flow. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trace` | [FlowTrace](shapes-3.md#flowtrace) | yes | sensitive | The trace object containing information about an input or output for a node in the flow. |

### GeneratedResponsePart

- Kind: structure
- Contains metadata about a part of the generated response that is accompanied by a citation.<br>This data type is used in the following API operations:<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `generatedResponsePart` field<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `generatedResponsePart` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textResponsePart` | [TextResponsePart](shapes-3.md#textresponsepart) | no | sensitive | Contains metadata about a textual part of the generated response that is accompanied by a citation. |

### GenerationConfiguration

- Kind: structure
- Contains configurations for response generation based on the knowledge base query results.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptTemplate` | [PromptTemplate](shapes-2.md#prompttemplate) | no |  | Contains the template for the prompt that's sent to the model for response generation. Generation prompts must include the `$search_results$` variable. For more information, see [Use placeholder variables](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-placeholders.html) in the user guide. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | The configuration details for the guardrail. |
| `inferenceConfig` | [InferenceConfig](shapes-3.md#inferenceconfig) | no |  | Configuration settings for inference when using RetrieveAndGenerate to generate responses while using a knowledge base as a source. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional model parameters and corresponding values not included in the textInferenceConfig structure for a knowledge base. This allows users to provide custom model parameters specific to the language model being used. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The latency configuration for the model. |

### GuardrailTrace

- Kind: structure
- The trace details used in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [GuardrailAction](shapes-1.md#guardrailaction) | no |  | The trace action details used with the Guardrail. |
| `traceId` | string | no | length 2..16 | The details of the trace Id used in the Guardrail Trace. |
| `inputAssessments` | list<[GuardrailAssessment](shapes-2.md#guardrailassessment)> | no |  | The details of the input assessments used in the Guardrail Trace. |
| `outputAssessments` | list<[GuardrailAssessment](shapes-2.md#guardrailassessment)> | no |  | The details of the output assessments used in the Guardrail Trace. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the Guardrail output. |

### ImageBlock

- Kind: structure
- Image content for an invocation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ImageFormat](shapes-2.md#imageformat) | yes |  | The format of the image. |
| `source` | [ImageSource](shapes-3.md#imagesource) | yes |  | The source for the image. |

### ImageSource

- Kind: union
- The source for an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | The raw image bytes for the image. If you use an Amazon Web Services SDK, you don't need to encode the image bytes in base64. |
| `s3Location` | [S3Location](shapes-3.md#s3location) | no |  | The path to the Amazon S3 bucket where the image is stored. |

### InferenceConfig

- Kind: structure
- The configuration for inference settings when generating responses using RetrieveAndGenerate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textInferenceConfig` | [TextInferenceConfig](shapes-3.md#textinferenceconfig) | no |  | Configuration settings specific to text generation while generating responses using RetrieveAndGenerate. |

### InlineAgentPayloadPart

- Kind: structure
- Contains a part of an agent response and citations for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length ..1000000; sensitive | A part of the agent response in bytes. |
| `attribution` | [Attribution](shapes-3.md#attribution) | no |  | Contains citations for a part of an agent response. |

### InlineAgentResponseStream

- Kind: union
- The response from invoking the agent and associated citations and trace information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunk` | [InlineAgentPayloadPart](shapes-3.md#inlineagentpayloadpart) | no | sensitive | Contains a part of an agent response and citations for it. |
| `trace` | [InlineAgentTracePart](shapes-3.md#inlineagenttracepart) | no | sensitive | Contains information about the agent and session, alongside the agent's reasoning process and results from calling actions and querying knowledge bases and metadata about the trace. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace events](https://docs.aws.amazon.com/bedrock/latest/userguide/trace-events.html). |
| `returnControl` | [InlineAgentReturnControlPayload](shapes-2.md#inlineagentreturncontrolpayload) | no | sensitive | Contains the parameters and information that the agent elicited from the customer to carry out an action. This information is returned to the system and can be used in your own setup for fulfilling the action. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `validationException` | [ValidationException](shapes-3.md#validationexception) | no |  | Input validation failed. Check your request parameters and retry the request. |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-2.md#resourcenotfoundexception) | no |  | The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again. |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  | The number of requests exceeds the service quota. Resubmit your request later. |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  | The number of requests exceeds the limit. Resubmit your request later. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | The request is denied because of missing access permissions. Check your permissions and retry your request. |
| `conflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | There was a conflict performing an operation. Resolve the conflict and retry your request. |
| `dependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  | There was an issue with a dependency. Check the resource configurations and retry the request. |
| `badGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  | There was an issue with a dependency due to a server issue. Retry your request. |
| `files` | [InlineAgentFilePart](shapes-2.md#inlineagentfilepart) | no |  | Contains intermediate response for code interpreter if any files have been generated. |

### InlineAgentTracePart

- Kind: structure
- Contains information about the agent and session, alongside the agent's reasoning process and results from calling API actions and querying knowledge bases and metadata about the trace. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-enablement).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session with the agent. |
| `trace` | [Trace](shapes-3.md#trace) | no | sensitive | Contains one part of the agent's reasoning process and results from calling API actions and querying knowledge bases. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-enablement). |
| `callerChain` | list<[Caller](shapes-1.md#caller)> | no |  | The caller chain for the trace part. |
| `eventTime` | timestamp | no |  | The time that trace occurred. |
| `collaboratorName` | string | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The collaborator name for the trace part. |

### InlineSessionState

- Kind: structure
- Contains parameters that specify various attributes that persist across a session or prompt. You can define session state attributes as key-value pairs when writing a [Lambda function](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-lambda.html) for an action group or pass them when making an `InvokeInlineAgent` request. Use session state attributes to control and provide conversational context for your inline agent and to help customize your agent's behavior. For more information, see [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionAttributes` | map<string, string> | no |  | Contains attributes that persist across a session and the values of those attributes. |
| `promptSessionAttributes` | map<string, string> | no |  | Contains attributes that persist across a session and the values of those attributes. |
| `returnControlInvocationResults` | list<[InvocationResultMember](shapes-2.md#invocationresultmember)> | no | length 1..5 | Contains information about the results from the action group invocation. For more information, see [Return control to the agent developer](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html).<br>Note:<br>If you include this field in the `sessionState` field, the `inputText` field will be ignored. |
| `invocationId` | string | no |  | The identifier of the invocation of an action. This value must match the `invocationId` returned in the `InvokeInlineAgent` response for the action whose results are provided in the `returnControlInvocationResults` field. For more information, see [Return control to the agent developer](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html). |
| `files` | list<[InputFile](shapes-3.md#inputfile)> | no |  | Contains information about the files used by code interpreter. |
| `conversationHistory` | [ConversationHistory](shapes-2.md#conversationhistory) | no |  | Contains the conversation history that persist across sessions. |

### InputFile

- Kind: structure
- Contains details of the source files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the source file. |
| `source` | [FileSource](shapes-3.md#filesource) | yes |  | Specifies where the files are located. |
| `useCase` | [FileUseCase](shapes-1.md#fileusecase) | yes |  | Specifies how the source files will be used by the code interpreter. |

### InputPrompt

- Kind: union
- Contains information about the prompt to optimize.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textPrompt` | [TextPrompt](shapes-3.md#textprompt) | no | sensitive | Contains information about the text prompt to optimize. |

### InvocationInput

- Kind: structure
- Contains information pertaining to the action group or knowledge base that is being invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `invocationType` | [InvocationType](shapes-2.md#invocationtype) | no |  | Specifies whether the agent is invoking an action group or a knowledge base. |
| `actionGroupInvocationInput` | [ActionGroupInvocationInput](shapes-2.md#actiongroupinvocationinput) | no |  | Contains information about the action group to be invoked. |
| `knowledgeBaseLookupInput` | [KnowledgeBaseLookupInput](shapes-2.md#knowledgebaselookupinput) | no |  | Contains details about the knowledge base to look up and the query to be made. |
| `codeInterpreterInvocationInput` | [CodeInterpreterInvocationInput](shapes-1.md#codeinterpreterinvocationinput) | no |  | Contains information about the code interpreter to be invoked. |
| `agentCollaboratorInvocationInput` | [AgentCollaboratorInvocationInput](shapes-3.md#agentcollaboratorinvocationinput) | no |  | The collaborator's invocation input. |

### InvocationStep

- Kind: structure
- Stores fine-grained state checkpoints, including text and images, for each interaction in an invocation in a session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the session containing the invocation step. |
| `invocationId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (in UUID format) for the invocation that includes the invocation step. |
| `invocationStepId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (in UUID format) for the invocation step. |
| `invocationStepTime` | timestamp | yes |  | The timestamp for when the invocation step was created. |
| `payload` | [InvocationStepPayload](shapes-3.md#invocationsteppayload) | yes |  | Payload content, such as text and images, for the invocation step. |

### InvocationStepPayload

- Kind: union
- Payload content, such as text and images, for the invocation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentBlocks` | list<[BedrockSessionContentBlock](shapes-3.md#bedrocksessioncontentblock)> | no | length 1.. | The content for the invocation step. |

### KnowledgeBase

- Kind: structure
- Details of the knowledge base associated withe inline agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for a knowledge base associated with the inline agent. |
| `description` | string | yes | length 1..200; sensitive | The description of the knowledge base associated with the inline agent. |
| `retrievalConfiguration` | [KnowledgeBaseRetrievalConfiguration](shapes-3.md#knowledgebaseretrievalconfiguration) | no |  | The configurations to apply to the knowledge base during query. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |

### KnowledgeBaseConfiguration

- Kind: structure
- Configurations to apply to a knowledge base attached to the agent during query. For more information, see [Knowledge base retrieval configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html#session-state-kb).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for a knowledge base attached to the agent. |
| `retrievalConfiguration` | [KnowledgeBaseRetrievalConfiguration](shapes-3.md#knowledgebaseretrievalconfiguration) | yes |  | The configurations to apply to the knowledge base during query. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |

### KnowledgeBaseLookupOutput

- Kind: structure
- Contains details about the results from looking up the knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrievedReferences` | list<[RetrievedReference](shapes-3.md#retrievedreference)> | no |  | Contains metadata about the sources cited for the generated response. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the knowledge base output. |

### KnowledgeBaseRetrievalConfiguration

- Kind: structure
- Contains configurations for knowledge base query. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html).<br>This data type is used in the following API operations:<br>- [Retrieve request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_RequestSyntax) – in the `retrievalConfiguration` field<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `retrievalConfiguration` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorSearchConfiguration` | [KnowledgeBaseVectorSearchConfiguration](shapes-3.md#knowledgebasevectorsearchconfiguration) | no |  | Contains details about how the results from the vector search should be returned. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |
| `managedSearchConfiguration` | [ManagedSearchConfiguration](shapes-2.md#managedsearchconfiguration) | no |  | Contains configurations for managed search. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |

### KnowledgeBaseRetrievalResult

- Kind: structure
- Details about a result from querying the knowledge base.<br>This data type is used in the following API operations:<br>- [Retrieve response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_ResponseSyntax) – in the `retrievalResults` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | [RetrievalResultContent](shapes-3.md#retrievalresultcontent) | yes | sensitive | Contains information about the content of the chunk. |
| `location` | [RetrievalResultLocation](shapes-3.md#retrievalresultlocation) | no | sensitive | Contains information about the location of the data source. |
| `score` | double | no |  | The level of relevance of the result to the query. |
| `metadata` | map<string, document> | no | length 1..; sensitive | Contains metadata attributes and their values for the file in the data source. For more information, see [Metadata and filtering](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-ds.html#kb-ds-metadata). |
| `documentId` | string | no | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document. Use with `GetDocumentContent` to retrieve the full document. |

### KnowledgeBaseRetrieveAndGenerateConfiguration

- Kind: structure
- Contains details about the resource being queried.<br>This data type is used in the following API operations:<br>- [Retrieve request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_RequestSyntax) – in the `knowledgeBaseConfiguration` field<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `knowledgeBaseConfiguration` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the knowledge base that is queried. |
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN of the foundation model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) used to generate a response. |
| `retrievalConfiguration` | [KnowledgeBaseRetrievalConfiguration](shapes-3.md#knowledgebaseretrievalconfiguration) | no |  | Contains configurations for how to retrieve and return the knowledge base query. |
| `generationConfiguration` | [GenerationConfiguration](shapes-3.md#generationconfiguration) | no |  | Contains configurations for response generation based on the knowledge base query results. |
| `orchestrationConfiguration` | [OrchestrationConfiguration](shapes-3.md#orchestrationconfiguration) | no |  | Settings for how the model processes the prompt prior to retrieval and generation. |

### KnowledgeBaseVectorSearchConfiguration

- Kind: structure
- Configurations for how to perform the search query and return results. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html).<br>This data type is used in the following API operations:<br>- [Retrieve request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_RequestSyntax) – in the `vectorSearchConfiguration` field<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `vectorSearchConfiguration` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfResults` | integer | no | range 1..100; model default `5` | The number of source chunks to retrieve. |
| `overrideSearchType` | [SearchType](shapes-3.md#searchtype) | no |  | By default, Amazon Bedrock decides a search strategy for you. If you're using an Amazon OpenSearch Serverless vector store that contains a filterable text field, you can specify whether to query the knowledge base with a `HYBRID` search using both vector embeddings and raw text, or `SEMANTIC` search using only vector embeddings. For other vector store configurations, only `SEMANTIC` search is available. For more information, see [Test a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-test.html). |
| `filter` | [RetrievalFilter](shapes-2.md#retrievalfilter) | no | sensitive | Specifies the filters to use on the metadata in the knowledge base data sources before returning results. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |
| `rerankingConfiguration` | [VectorSearchRerankingConfiguration](shapes-3.md#vectorsearchrerankingconfiguration) | no |  | Contains configurations for reranking the retrieved results. For more information, see [Improve the relevance of query responses with a reranker model](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank.html). |
| `implicitFilterConfiguration` | [ImplicitFilterConfiguration](shapes-2.md#implicitfilterconfiguration) | no |  | Settings for implicit filtering. |

### Metadata

- Kind: structure
- Provides information about the execution process for different types of invocations, such as model invocation, knowledge base invocation, agent collaborator invocation, guardrail invocation, and code interpreter Invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | no |  | In the final response, `startTime` is the start time of the agent invocation operation. |
| `endTime` | timestamp | no |  | In the final response, `endTime` is the end time of the agent invocation operation. |
| `totalTimeMs` | long | no |  | The total execution time for the specific invocation being processed (model, knowledge base, guardrail, agent collaborator, or code interpreter). It represents how long the individual invocation took. |
| `operationTotalTimeMs` | long | no |  | The total time it took for the agent to complete execution. This field is only set for the final response. |
| `clientRequestId` | string | no |  | A unique identifier associated with the downstream invocation. This ID can be used for tracing, debugging, and identifying specific invocations in customer logs or systems. |
| `usage` | [Usage](shapes-3.md#usage) | no | sensitive | Specific to model invocation and contains details about the usage of a foundation model. |

### NodeDependencyEvent

- Kind: structure
- Contains information about an internal trace of a specific node during execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that generated the dependency trace. |
| `timestamp` | timestamp | yes |  | The date and time that the dependency trace was generated. |
| `traceElements` | [NodeTraceElements](shapes-3.md#nodetraceelements) | yes | sensitive | The trace elements containing detailed information about the node execution. |

### NodeTraceElements

- Kind: union
- Contains trace elements for node execution tracking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentTraces` | list<[TracePart](shapes-3.md#tracepart)> | no |  | Agent trace information for the node execution. |

### Observation

- Kind: structure
- Contains the result or output of an action group or knowledge base, or the response to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `type` | [Type](shapes-3.md#type) | no |  | Specifies what kind of information the agent returns in the observation. The following values are possible.<br>- `ACTION_GROUP` – The agent returns the result of an action group.<br>- `KNOWLEDGE_BASE` – The agent returns information from a knowledge base.<br>- `FINISH` – The agent returns a final response to the user with no follow-up.<br>- `ASK_USER` – The agent asks the user a question.<br>- `REPROMPT` – The agent prompts the user again for the same information. |
| `actionGroupInvocationOutput` | [ActionGroupInvocationOutput](shapes-3.md#actiongroupinvocationoutput) | no |  | Contains the JSON-formatted string returned by the API invoked by the action group. |
| `agentCollaboratorInvocationOutput` | [AgentCollaboratorInvocationOutput](shapes-3.md#agentcollaboratorinvocationoutput) | no |  | A collaborator's invocation output. |
| `knowledgeBaseLookupOutput` | [KnowledgeBaseLookupOutput](shapes-3.md#knowledgebaselookupoutput) | no |  | Contains details about the results from looking up the knowledge base. |
| `finalResponse` | [FinalResponse](shapes-3.md#finalresponse) | no |  | Contains details about the response to the user. |
| `repromptResponse` | [RepromptResponse](shapes-3.md#repromptresponse) | no | sensitive | Contains details about the response to reprompt the input. |
| `codeInterpreterInvocationOutput` | [CodeInterpreterInvocationOutput](shapes-3.md#codeinterpreterinvocationoutput) | no |  | Contains the JSON-formatted string returned by the API invoked by the code interpreter. |

### OptimizedPrompt

- Kind: union
- Contains information about the optimized prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textPrompt` | [TextPrompt](shapes-3.md#textprompt) | no | sensitive | Contains information about the text in the prompt that was optimized. |

### OptimizedPromptEvent

- Kind: structure
- An event in which the prompt was optimized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optimizedPrompt` | [OptimizedPrompt](shapes-3.md#optimizedprompt) | no |  | Contains information about the optimized prompt. |

### OptimizedPromptStream

- Kind: union
- The stream containing events in the prompt optimization process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `optimizedPromptEvent` | [OptimizedPromptEvent](shapes-3.md#optimizedpromptevent) | no | sensitive | An event in which the prompt was optimized. |
| `analyzePromptEvent` | [AnalyzePromptEvent](shapes-1.md#analyzepromptevent) | no | sensitive | An event in which the prompt was analyzed in preparation for optimization. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  | Your request was throttled because of service-wide limitations. Resubmit your request later or in a different region. You can also purchase [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) to increase the rate or number of tokens you can process. |
| `validationException` | [ValidationException](shapes-3.md#validationexception) | no |  | Input validation failed. Check your request parameters and retry the request. |
| `dependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  | There was an issue with a dependency. Check the resource configurations and retry the request. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | The request is denied because of missing access permissions. Check your permissions and retry your request. |
| `badGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  | There was an issue with a dependency due to a server issue. Retry your request. |

### OrchestrationConfiguration

- Kind: structure
- Settings for how the model processes the prompt prior to retrieval and generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptTemplate` | [PromptTemplate](shapes-2.md#prompttemplate) | no |  | Contains the template for the prompt that's sent to the model. Orchestration prompts must include the `$conversation_history$` and `$output_format_instructions$` variables. For more information, see [Use placeholder variables](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-placeholders.html) in the user guide. |
| `inferenceConfig` | [InferenceConfig](shapes-3.md#inferenceconfig) | no |  | Configuration settings for inference when using RetrieveAndGenerate to generate responses while using a knowledge base as a source. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional model parameters and corresponding values not included in the textInferenceConfig structure for a knowledge base. This allows users to provide custom model parameters specific to the language model being used. |
| `queryTransformationConfiguration` | [QueryTransformationConfiguration](shapes-2.md#querytransformationconfiguration) | no |  | To split up the prompt and retrieve multiple sources, set the transformation type to `QUERY_DECOMPOSITION`. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The latency configuration for the model. |

### OrchestrationModelInvocationOutput

- Kind: structure
- The foundation model output from the orchestration step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `rawResponse` | [RawResponse](shapes-2.md#rawresponse) | no | sensitive | Contains details of the raw response from the foundation model output. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the foundation model output from the orchestration step. |
| `reasoningContent` | [ReasoningContentBlock](shapes-2.md#reasoningcontentblock) | no | sensitive | Contains content about the reasoning that the model made during the orchestration step. |

### OrchestrationTrace

- Kind: union
- Details about the orchestration step, in which the agent determines the order in which actions are executed and which knowledge bases are retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rationale` | [Rationale](shapes-2.md#rationale) | no | sensitive | Details about the reasoning, based on the input, that the agent uses to justify carrying out an action group or getting information from a knowledge base. |
| `invocationInput` | [InvocationInput](shapes-3.md#invocationinput) | no | sensitive | Contains information pertaining to the action group or knowledge base that is being invoked. |
| `observation` | [Observation](shapes-3.md#observation) | no | sensitive | Details about the observation (the output of the action group Lambda or knowledge base) made by the agent. |
| `modelInvocationInput` | [ModelInvocationInput](shapes-2.md#modelinvocationinput) | no | sensitive | The input for the orchestration step.<br>- The `type` is `ORCHESTRATION`.<br>- The `text` contains the prompt.<br>- The `inferenceConfiguration`, `parserMode`, and `overrideLambda` values are set in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object that was set when the agent was created or updated. |
| `modelInvocationOutput` | [OrchestrationModelInvocationOutput](shapes-3.md#orchestrationmodelinvocationoutput) | no | sensitive | Contains information pertaining to the output from the foundation model that is being invoked. |

### PayloadPart

- Kind: structure
- Contains a part of an agent response and citations for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length ..1000000; sensitive | A part of the agent response in bytes. |
| `attribution` | [Attribution](shapes-3.md#attribution) | no |  | Contains citations for a part of an agent response. |

### PostProcessingModelInvocationOutput

- Kind: structure
- The foundation model output from the post-processing step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `parsedResponse` | [PostProcessingParsedResponse](shapes-2.md#postprocessingparsedresponse) | no | sensitive | Details about the response from the Lambda parsing of the output of the post-processing step. |
| `rawResponse` | [RawResponse](shapes-2.md#rawresponse) | no | sensitive | Details of the raw response from the foundation model output. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the foundation model output from the post-processing step. |
| `reasoningContent` | [ReasoningContentBlock](shapes-2.md#reasoningcontentblock) | no | sensitive | Contains content about the reasoning that the model made during the post-processing step. |

### PostProcessingTrace

- Kind: union
- Details about the post-processing step, in which the agent shapes the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelInvocationInput` | [ModelInvocationInput](shapes-2.md#modelinvocationinput) | no | sensitive | The input for the post-processing step.<br>- The `type` is `POST_PROCESSING`.<br>- The `text` contains the prompt.<br>- The `inferenceConfiguration`, `parserMode`, and `overrideLambda` values are set in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object that was set when the agent was created or updated. |
| `modelInvocationOutput` | [PostProcessingModelInvocationOutput](shapes-3.md#postprocessingmodelinvocationoutput) | no | sensitive | The foundation model output from the post-processing step. |

### PreProcessingModelInvocationOutput

- Kind: structure
- The foundation model output from the pre-processing step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `parsedResponse` | [PreProcessingParsedResponse](shapes-2.md#preprocessingparsedresponse) | no | sensitive | Details about the response from the Lambda parsing of the output of the pre-processing step. |
| `rawResponse` | [RawResponse](shapes-2.md#rawresponse) | no | sensitive | Details of the raw response from the foundation model output. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | Contains information about the foundation model output from the pre-processing step. |
| `reasoningContent` | [ReasoningContentBlock](shapes-2.md#reasoningcontentblock) | no | sensitive | Contains content about the reasoning that the model made during the pre-processing step. |

### PreProcessingTrace

- Kind: union
- Details about the pre-processing step, in which the agent contextualizes and categorizes user inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelInvocationInput` | [ModelInvocationInput](shapes-2.md#modelinvocationinput) | no | sensitive | The input for the pre-processing step.<br>- The `type` is `PRE_PROCESSING`.<br>- The `text` contains the prompt.<br>- The `inferenceConfiguration`, `parserMode`, and `overrideLambda` values are set in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object that was set when the agent was created or updated. |
| `modelInvocationOutput` | [PreProcessingModelInvocationOutput](shapes-3.md#preprocessingmodelinvocationoutput) | no | sensitive | The foundation model output from the pre-processing step. |

### RepromptResponse

- Kind: structure
- Contains details about the agent's response to reprompt the input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text reprompting the input. |
| `source` | [Source](shapes-3.md#source) | no | sensitive | Specifies what output is prompting the agent to reprompt the input. |

### ResponseStream

- Kind: union
- The response from invoking the agent and associated citations and trace information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunk` | [PayloadPart](shapes-3.md#payloadpart) | no | sensitive | Contains a part of an agent response and citations for it. |
| `trace` | [TracePart](shapes-3.md#tracepart) | no | sensitive | Contains information about the agent and session, alongside the agent's reasoning process and results from calling actions and querying knowledge bases and metadata about the trace. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace events](https://docs.aws.amazon.com/bedrock/latest/userguide/trace-events.html). |
| `returnControl` | [ReturnControlPayload](shapes-3.md#returncontrolpayload) | no | sensitive | Contains the parameters and information that the agent elicited from the customer to carry out an action. This information is returned to the system and can be used in your own setup for fulfilling the action. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `validationException` | [ValidationException](shapes-3.md#validationexception) | no |  | Input validation failed. Check your request parameters and retry the request. |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-2.md#resourcenotfoundexception) | no |  | The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again. |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  | The number of requests exceeds the service quota. Resubmit your request later. |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  | The number of requests exceeds the limit. Resubmit your request later. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | The request is denied because of missing access permissions. Check your permissions and retry your request. |
| `conflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | There was a conflict performing an operation. Resolve the conflict and retry your request. |
| `dependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  | There was an issue with a dependency. Check the resource configurations and retry the request. |
| `badGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  | There was an issue with a dependency due to a server issue. Retry your request. |
| `modelNotReadyException` | [ModelNotReadyException](shapes-2.md#modelnotreadyexception) | no |  | The model specified in the request is not ready to serve Inference requests. The AWS SDK will automatically retry the operation up to 5 times. For information about configuring automatic retries, see [Retry behavior](https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html) in the AWS SDKs and Tools reference guide. |
| `files` | [FilePart](shapes-2.md#filepart) | no |  | Contains intermediate response for code interpreter if any files have been generated. |

### RetrievalResultContent

- Kind: structure
- Contains information about a chunk of text from a data source in the knowledge base. If the result is from a structured data source, the cell in the database and the type of the value is also identified.<br>This data type is used in the following API operations:<br>- [Retrieve response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_ResponseSyntax) – in the `content` field<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `content` field<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `content` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RetrievalResultContentType](shapes-2.md#retrievalresultcontenttype) | no |  | The type of content in the retrieval result. |
| `text` | string | no | model default `""` | The cited text from the data source. |
| `byteContent` | string | no |  | A data URI with base64-encoded content from the data source. The URI is in the following format: returned in the following format: `data:image/jpeg;base64,${base64-encoded string}`. |
| `video` | [VideoSegment](shapes-3.md#videosegment) | no |  | Video segment information when the retrieval result contains video content. |
| `audio` | [AudioSegment](shapes-1.md#audiosegment) | no |  | Audio segment information when the retrieval result contains audio content. |
| `row` | list<[RetrievalResultContentColumn](shapes-2.md#retrievalresultcontentcolumn)> | no | sensitive | Specifies information about the rows with the cells to return in retrieval. |

### RetrievalResultLocation

- Kind: structure
- Contains information about the data source location.<br>This data type is used in the following API operations:<br>- [Retrieve response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_ResponseSyntax) – in the `location` field<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `location` field<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `location` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RetrievalResultLocationType](shapes-2.md#retrievalresultlocationtype) | yes |  | The type of data source location. |
| `s3Location` | [RetrievalResultS3Location](shapes-2.md#retrievalresults3location) | no |  | The S3 data source location. |
| `webLocation` | [RetrievalResultWebLocation](shapes-3.md#retrievalresultweblocation) | no |  | The web URL/URLs data source location. |
| `confluenceLocation` | [RetrievalResultConfluenceLocation](shapes-2.md#retrievalresultconfluencelocation) | no |  | The Confluence data source location. |
| `salesforceLocation` | [RetrievalResultSalesforceLocation](shapes-2.md#retrievalresultsalesforcelocation) | no |  | The Salesforce data source location. |
| `sharePointLocation` | [RetrievalResultSharePointLocation](shapes-2.md#retrievalresultsharepointlocation) | no |  | The SharePoint data source location. |
| `customDocumentLocation` | [RetrievalResultCustomDocumentLocation](shapes-2.md#retrievalresultcustomdocumentlocation) | no |  | Specifies the location of a document in a custom data source. |
| `kendraDocumentLocation` | [RetrievalResultKendraDocumentLocation](shapes-2.md#retrievalresultkendradocumentlocation) | no |  | The location of a document in Amazon Kendra. |
| `sqlLocation` | [RetrievalResultSqlLocation](shapes-3.md#retrievalresultsqllocation) | no |  | Specifies information about the SQL query used to retrieve the result. |
| `oneDriveLocation` | [RetrievalResultOneDriveLocation](shapes-2.md#retrievalresultonedrivelocation) | no |  | The Microsoft OneDrive data source location. |
| `googleDriveLocation` | [RetrievalResultGoogleDriveLocation](shapes-2.md#retrievalresultgoogledrivelocation) | no |  | The Google Drive data source location. |

### RetrievalResultSqlLocation

- Kind: structure
- Contains information about the SQL query used to retrieve the result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `query` | string | no |  | The SQL query used to retrieve the result. |

### RetrievalResultWebLocation

- Kind: structure
- The web URL/URLs data source location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The web URL/URLs for the data source location. |

### RetrieveAndGenerateConfiguration

- Kind: structure
- Contains details about the resource being queried.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `retrieveAndGenerateConfiguration` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RetrieveAndGenerateType](shapes-3.md#retrieveandgeneratetype) | yes |  | The type of resource that contains your data for retrieving information and generating responses.<br>Note:<br>If you choose to use `EXTERNAL_SOURCES`, then currently only Anthropic Claude 3 Sonnet models for knowledge bases are supported. |
| `knowledgeBaseConfiguration` | [KnowledgeBaseRetrieveAndGenerateConfiguration](shapes-3.md#knowledgebaseretrieveandgenerateconfiguration) | no |  | Contains details about the knowledge base for retrieving information and generating responses. |
| `externalSourcesConfiguration` | [ExternalSourcesRetrieveAndGenerateConfiguration](shapes-3.md#externalsourcesretrieveandgenerateconfiguration) | no |  | The configuration for the external source wrapper object in the `retrieveAndGenerate` function. |

### RetrieveAndGenerateInput

- Kind: structure
- Contains the query made to the knowledge base.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `input` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length ..1000 | The query made to the knowledge base, in characters. |

### RetrieveAndGenerateOutput

- Kind: structure
- Contains the response generated from querying the knowledge base.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `output` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The response generated from querying the knowledge base. |

### RetrieveAndGenerateOutputEvent

- Kind: structure
- A retrieve and generate output event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | A text response. |

### RetrieveAndGenerateSessionConfiguration

- Kind: structure
- Contains configuration about the session with the knowledge base.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `sessionConfiguration` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | yes | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key encrypting the session. |

### RetrieveAndGenerateStreamResponseOutput

- Kind: union
- A retrieve and generate stream response output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `output` | [RetrieveAndGenerateOutputEvent](shapes-3.md#retrieveandgenerateoutputevent) | no | sensitive | An output event. |
| `citation` | [CitationEvent](shapes-3.md#citationevent) | no |  | A citation event. |
| `guardrail` | [GuardrailEvent](shapes-1.md#guardrailevent) | no |  | A guardrail event. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `validationException` | [ValidationException](shapes-3.md#validationexception) | no |  | The input fails to satisfy the constraints specified by Amazon Bedrock. For troubleshooting this error, see [ValidationError](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-validation-error) in the Amazon Bedrock User Guide. |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-2.md#resourcenotfoundexception) | no |  | The specified resource ARN was not found. For troubleshooting this error, see [ResourceNotFound](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-resource-not-found) in the Amazon Bedrock User Guide. |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  | Your request exceeds the service quota for your account. You can view your quotas at [Viewing service quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/gs-request-quota.html). You can resubmit your request later. |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  | Your request was denied due to exceeding the account quotas for Amazon Bedrock. For troubleshooting this error, see [ThrottlingException](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-throttling-exception) in the Amazon Bedrock User Guide. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | The request is denied because you do not have sufficient permissions to perform the requested action. For troubleshooting this error, see [AccessDeniedException](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-access-denied) in the Amazon Bedrock User Guide. |
| `conflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | Error occurred because of a conflict while performing an operation. |
| `dependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  | The request failed due to a dependency error. |
| `badGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  | The request failed due to a bad gateway error. |

### RetrieveAndGenerateType

- Kind: enum

| Value | Description |
|---|---|
| `KNOWLEDGE_BASE` |  |
| `EXTERNAL_SOURCES` |  |

### RetrievedReference

- Kind: structure
- Contains metadata about a source cited for the generated response.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `retrievedReferences` field<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `retrievedReferences` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | [RetrievalResultContent](shapes-3.md#retrievalresultcontent) | no | sensitive | Contains the cited text from the data source. |
| `location` | [RetrievalResultLocation](shapes-3.md#retrievalresultlocation) | no | sensitive | Contains information about the location of the data source. |
| `metadata` | map<string, document> | no | length 1..; sensitive | Contains metadata attributes and their values for the file in the data source. For more information, see [Metadata and filtering](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-ds.html#kb-ds-metadata). |

### RetrieverConfiguration

- Kind: union
- Configuration for a retriever, specified as a union of retriever types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBase` | [KnowledgeBaseRetrieverConfiguration](shapes-2.md#knowledgebaseretrieverconfiguration) | no |  | Configuration for a knowledge base retriever. |

### ReturnControlPayload

- Kind: structure
- Contains information to return from the action group that the agent has predicted to invoke.<br>This data type is used in the following API operations:<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationInputs` | list<[InvocationInputMember](shapes-2.md#invocationinputmember)> | no | length 1..5 | A list of objects that contain information about the parameters and inputs that need to be sent into the API operation or function, based on what the agent determines from its session with the user. |
| `invocationId` | string | no |  | The identifier of the action group invocation. |

### ReturnControlResults

- Kind: structure
- An action invocation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationId` | string | no |  | The action's invocation ID. |
| `returnControlInvocationResults` | list<[InvocationResultMember](shapes-2.md#invocationresultmember)> | no | length 1..5 | The action invocation result. |

### RoutingClassifierModelInvocationOutput

- Kind: structure
- Invocation output from a routing classifier model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The invocation's trace ID. |
| `rawResponse` | [RawResponse](shapes-2.md#rawresponse) | no | sensitive | The invocation's raw response. |
| `metadata` | [Metadata](shapes-3.md#metadata) | no | sensitive | The invocation's metadata. |

### RoutingClassifierTrace

- Kind: union
- A trace for a routing classifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationInput` | [InvocationInput](shapes-3.md#invocationinput) | no | sensitive | The classifier's invocation input. |
| `observation` | [Observation](shapes-3.md#observation) | no | sensitive | The classifier's observation. |
| `modelInvocationInput` | [ModelInvocationInput](shapes-2.md#modelinvocationinput) | no | sensitive | The classifier's model invocation input. |
| `modelInvocationOutput` | [RoutingClassifierModelInvocationOutput](shapes-3.md#routingclassifiermodelinvocationoutput) | no | sensitive | The classifier's model invocation output. |

### S3Identifier

- Kind: structure
- The identifier information for an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the S3 bucket. |
| `s3ObjectKey` | string | no | length 1..1024; pattern `^[\.\-\!\*\_\'\(\)a-zA-Z0-9][\.\-\!\*\_\'\(\)\/a-zA-Z0-9]*$` | The S3 object key for the S3 resource. |

### S3Location

- Kind: structure
- Information about the Amazon S3 bucket where the image is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.{1,1024}$` | The path to the Amazon S3 bucket where the image is stored. |

### S3ObjectDoc

- Kind: structure
- The unique wrapper object of the document from the S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.{1,1024}$` | The file location of the S3 wrapper object. |

### S3ObjectFile

- Kind: structure
- Contains details of the s3 object where the source file is located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.{1,1024}$` | The uri of the s3 object. |

### SatisfiedCondition

- Kind: structure
- Represents a condition that was satisfied during a condition node evaluation in a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditionName` | string | yes |  | The name of the condition that was satisfied. |

### SearchType

- Kind: enum

| Value | Description |
|---|---|
| `HYBRID` |  |
| `SEMANTIC` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 400)
- The number of requests exceeds the service quota. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### SessionState

- Kind: structure
- Contains parameters that specify various attributes that persist across a session or prompt. You can define session state attributes as key-value pairs when writing a [Lambda function](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-lambda.html) for an action group or pass them when making an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. Use session state attributes to control and provide conversational context for your agent and to help customize your agent's behavior. For more information, see [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionAttributes` | map<string, string> | no |  | Contains attributes that persist across a session and the values of those attributes. If `sessionAttributes` are passed to a supervisor agent in [multi-agent collaboration](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html), it will be forwarded to all agent collaborators. |
| `promptSessionAttributes` | map<string, string> | no |  | Contains attributes that persist across a prompt and the values of those attributes.<br>- In orchestration prompt template, these attributes replace the $prompt_session_attributes$ placeholder variable. For more information, see [Prompt template placeholder variables](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-placeholders.html).<br>- In [multi-agent collaboration](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html), the `promptSessionAttributes` will only be used by supervisor agent when $prompt_session_attributes$ is present in prompt template. |
| `returnControlInvocationResults` | list<[InvocationResultMember](shapes-2.md#invocationresultmember)> | no | length 1..5 | Contains information about the results from the action group invocation. For more information, see [Return control to the agent developer](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html) and [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html).<br>Note:<br>If you include this field, the `inputText` field will be ignored. |
| `invocationId` | string | no |  | The identifier of the invocation of an action. This value must match the `invocationId` returned in the `InvokeAgent` response for the action whose results are provided in the `returnControlInvocationResults` field. For more information, see [Return control to the agent developer](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html) and [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html). |
| `files` | list<[InputFile](shapes-3.md#inputfile)> | no |  | Contains information about the files used by code interpreter. |
| `knowledgeBaseConfigurations` | list<[KnowledgeBaseConfiguration](shapes-3.md#knowledgebaseconfiguration)> | no | length 1.. | An array of configurations, each of which applies to a knowledge base attached to the agent. |
| `conversationHistory` | [ConversationHistory](shapes-2.md#conversationhistory) | no |  | The state's conversation history. |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `EXPIRED` |  |
| `ENDED` |  |

### SessionSummary

- Kind: structure
- Contains details about a session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the session. |
| `sessionArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the session. |
| `sessionStatus` | [SessionStatus](shapes-3.md#sessionstatus) | yes |  | The current status of the session. |
| `createdAt` | timestamp | yes |  | The timestamp for when the session was created. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp for when the session was last modified. |

### Source

- Kind: enum

| Value | Description |
|---|---|
| `ACTION_GROUP` |  |
| `KNOWLEDGE_BASE` |  |
| `PARSER` |  |

### Span

- Kind: structure
- Contains information about where the text with a citation begins and ends in the generated output.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `span` field<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `span` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | integer | no | range 0.. | Where the text with a citation starts in the generated output. |
| `end` | integer | no | range 0.. | Where the text with a citation ends in the generated output. |

### StreamingConfigurations

- Kind: structure
- Configurations for streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamFinalResponse` | boolean | no | model default `false` | Specifies whether to enable streaming for the final response. This is set to `false` by default. |
| `applyGuardrailInterval` | integer | no | range 1.. | The guardrail interval to apply as response is generated. By default, the guardrail interval is set to 50 characters. If a larger interval is specified, the response will be generated in larger chunks with fewer `ApplyGuardrail` calls. The following examples show the response generated for Hello, I am an agent input string.<br>Example response in chunks: Interval set to 3 characters<br>`'Hel', 'lo, ','I am', ' an', ' Age', 'nt'`<br>Each chunk has at least 3 characters except for the last chunk<br>Example response in chunks: Interval set to 20 or more characters<br>`Hello, I am an Agent` |

### TextInferenceConfig

- Kind: structure
- Configuration settings for text generation using a language model via the RetrieveAndGenerate operation. Includes parameters like temperature, top-p, maximum token count, and stop sequences.<br>Note:<br>The valid range of `maxTokens` depends on the accepted values for your chosen model's inference parameters. To see the inference parameters for your model, see [Inference parameters for foundation models.](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `temperature` | float | no | range 0..1 | Controls the random-ness of text generated by the language model, influencing how much the model sticks to the most predictable next words versus exploring more surprising options. A lower temperature value (e.g. 0.2 or 0.3) makes model outputs more deterministic or predictable, while a higher temperature (e.g. 0.8 or 0.9) makes the outputs more creative or unpredictable. |
| `topP` | float | no | range 0..1 | A probability distribution threshold which controls what the model considers for the set of possible next tokens. The model will only consider the top p% of the probability distribution when generating the next token. |
| `maxTokens` | integer | no | range 0..65536 | The maximum number of tokens to generate in the output text. Do not use the minimum of 0 or the maximum of 65536. The limit values described here are arbitary values, for actual values consult the limits defined by your specific model. |
| `stopSequences` | list<string> | no | length 0..4 | A list of sequences of characters that, if generated, will cause the model to stop generating further tokens. Do not use a minimum length of 1 or a maximum length of 1000. The limit values described here are arbitary values, for actual values consult the limits defined by your specific model. |

### TextPrompt

- Kind: structure
- Contains information about the text prompt to optimize.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..200000 | The text in the text prompt to optimize. |

### TextResponsePart

- Kind: structure
- Contains the part of the generated text that contains a citation, alongside where it begins and ends.<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `textResponsePart` field<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `textResponsePart` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The part of the generated text that contains a citation. |
| `span` | [Span](shapes-3.md#span) | no |  | Contains information about where the text with a citation begins and ends in the generated output. |

### TextToSqlConfiguration

- Kind: structure
- Contains configurations for transforming text to SQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TextToSqlConfigurationType](shapes-3.md#texttosqlconfigurationtype) | yes |  | The type of resource to use in transformation. |
| `knowledgeBaseConfiguration` | [TextToSqlKnowledgeBaseConfiguration](shapes-3.md#texttosqlknowledgebaseconfiguration) | no |  | Specifies configurations for a knowledge base to use in transformation. |

### TextToSqlConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `KNOWLEDGE_BASE` |  |

### TextToSqlKnowledgeBaseConfiguration

- Kind: structure
- Contains configurations for a knowledge base to use in transformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The ARN of the knowledge base |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The number of requests exceeds the limit. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### Trace

- Kind: union
- Contains one part of the agent's reasoning process and results from calling API actions and querying knowledge bases. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-enablement).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailTrace` | [GuardrailTrace](shapes-3.md#guardrailtrace) | no | sensitive | The trace details for a trace defined in the Guardrail filter. |
| `preProcessingTrace` | [PreProcessingTrace](shapes-3.md#preprocessingtrace) | no | sensitive | Details about the pre-processing step, in which the agent contextualizes and categorizes user inputs. |
| `orchestrationTrace` | [OrchestrationTrace](shapes-3.md#orchestrationtrace) | no | sensitive | Details about the orchestration step, in which the agent determines the order in which actions are executed and which knowledge bases are retrieved. |
| `postProcessingTrace` | [PostProcessingTrace](shapes-3.md#postprocessingtrace) | no | sensitive | Details about the post-processing step, in which the agent shapes the response.. |
| `routingClassifierTrace` | [RoutingClassifierTrace](shapes-3.md#routingclassifiertrace) | no | sensitive | A routing classifier's trace. |
| `failureTrace` | [FailureTrace](shapes-3.md#failuretrace) | no | sensitive | Contains information about the failure of the interaction. |
| `customOrchestrationTrace` | [CustomOrchestrationTrace](shapes-1.md#customorchestrationtrace) | no | sensitive | Details about the custom orchestration step in which the agent determines the order in which actions are executed. |

### TraceElements

- Kind: union
- Contains trace elements for flow execution tracking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentTraces` | list<[TracePart](shapes-3.md#tracepart)> | no |  | Agent trace information for the flow execution. |

### TracePart

- Kind: structure
- Contains information about the agent and session, alongside the agent's reasoning process and results from calling API actions and querying knowledge bases and metadata about the trace. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-enablement).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session with the agent. |
| `trace` | [Trace](shapes-3.md#trace) | no | sensitive | Contains one part of the agent's reasoning process and results from calling API actions and querying knowledge bases. You can use the trace to understand how the agent arrived at the response it provided the customer. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-enablement). |
| `callerChain` | list<[Caller](shapes-1.md#caller)> | no |  | The part's caller chain. |
| `eventTime` | timestamp | no |  | The time of the trace. |
| `collaboratorName` | string | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The part's collaborator name. |
| `agentId` | string | no | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the agent. |
| `agentAliasId` | string | no | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the alias of the agent. |
| `agentVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent. |

### TransformationConfiguration

- Kind: structure
- Contains configurations for transforming the natural language query into SQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [QueryTransformationMode](shapes-2.md#querytransformationmode) | yes |  | The mode of the transformation. |
| `textToSqlConfiguration` | [TextToSqlConfiguration](shapes-3.md#texttosqlconfiguration) | no |  | Specifies configurations for transforming text to SQL. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `ACTION_GROUP` |  |
| `AGENT_COLLABORATOR` |  |
| `KNOWLEDGE_BASE` |  |
| `FINISH` |  |
| `ASK_USER` |  |
| `REPROMPT` |  |

### Usage

- Kind: structure
- Contains information of the usage of the foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputTokens` | integer | no |  | Contains information about the input tokens from the foundation model usage. |
| `outputTokens` | integer | no |  | Contains information about the output tokens from the foundation model usage. |

### UserContext

- Kind: structure
- Contains information about the user making the request. Use this to pass user identity information for access control filtering, so that retrieval results only include documents the user is authorized to access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | yes |  | The identifier of the user making the retrieval request. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Input validation failed. Check your request parameters and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### VectorSearchBedrockRerankingConfiguration

- Kind: structure
- Contains configurations for reranking with an Amazon Bedrock reranker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [VectorSearchBedrockRerankingModelConfiguration](shapes-3.md#vectorsearchbedrockrerankingmodelconfiguration) | yes |  | Contains configurations for the reranker model. |
| `numberOfRerankedResults` | integer | no | range 1..100 | The number of results to return after reranking. |
| `metadataConfiguration` | [MetadataConfigurationForReranking](shapes-2.md#metadataconfigurationforreranking) | no |  | Contains configurations for the metadata to use in reranking. |

### VectorSearchBedrockRerankingModelConfiguration

- Kind: structure
- Contains configurations for an Amazon Bedrock reranker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/(.*))?$` | The ARN of the reranker model to use. |
| `additionalModelRequestFields` | map<string, document> | no |  | A JSON object whose keys are request fields for the model and whose values are values for those fields. |

### VectorSearchRerankingConfiguration

- Kind: structure
- Contains configurations for reranking the retrieved results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [VectorSearchRerankingConfigurationType](shapes-3.md#vectorsearchrerankingconfigurationtype) | yes |  | The type of reranker model. |
| `bedrockRerankingConfiguration` | [VectorSearchBedrockRerankingConfiguration](shapes-3.md#vectorsearchbedrockrerankingconfiguration) | no |  | Contains configurations for an Amazon Bedrock reranker model. |

### VectorSearchRerankingConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `BEDROCK_RERANKING_MODEL` |  |

### VideoSegment

- Kind: structure
- Contains information about a video segment retrieved from a knowledge base, including its location and summary.<br>This data type is used in the following API operations:<br>- [Retrieve response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_ResponseSyntax) – in the `video` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1.. | The S3 URI where this specific video segment is stored in the multimodal storage destination. |
| `summary` | string | no |  | A text summary describing the content of the video segment. |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentRunTimeService` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `CitationEvent`: `citation` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Citation is deprecated. Please use GeneratedResponsePart and RetrievedReferences for citation event.", since "2024-12-17").

## Related

- [README](README.md)
