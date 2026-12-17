---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json
---

# Agents for Amazon Bedrock Runtime data types (bedrock-agent-runtime) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agent-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json#L8543-L8553 (shape `GuardrailWordPolicyAction`, lines 8543-8553 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentruntime#GuardrailWordPolicyAction": {
      "type": "enum",
      "members": {
        "BLOCKED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "BLOCKED"
          }
        }
      }
    },
```

## Options / Props

### ActionGroupInvocationInput

- Kind: structure
- Contains information about the action group being invoked. For more information about the possible structures, see the InvocationInput tab in [OrchestrationTrace](https://docs.aws.amazon.com/bedrock/latest/userguide/trace-orchestration.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroupName` | string | no | sensitive | The name of the action group. |
| `verb` | string | no | sensitive | The API method being used, based off the action group. |
| `apiPath` | string | no | sensitive | The path to the API to call, based off the action group. |
| `parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | The parameters in the Lambda input event. |
| `requestBody` | [RequestBody](shapes-2.md#requestbody) | no |  | The parameters in the request body for the Lambda input event. |
| `function` | string | no | sensitive | The function in the action group to call. |
| `executionType` | [ExecutionType](shapes-1.md#executiontype) | no |  | How fulfillment of the action is handled. For more information, see [Handling fulfillment of the action](https://docs.aws.amazon.com/bedrock/latest/userguide/action-handle.html). |
| `invocationId` | string | no |  | The unique identifier of the invocation. Only returned if the `executionType` is `RETURN_CONTROL`. |

### AgenticRetrieveConfiguration

- Kind: structure
- Configuration settings for the agentic retrieval operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `foundationModelType` | [FoundationModelType](shapes-1.md#foundationmodeltype) | no | model default `"MANAGED"` | The type of foundation model to use. CUSTOM uses a specified model, MANAGED uses the service default. |
| `foundationModelConfiguration` | [FoundationModelConfiguration](shapes-2.md#foundationmodelconfiguration) | no |  | The foundation model configuration. Required when foundationModelType is CUSTOM. |
| `rerankingModelType` | [AgenticRetrieveRerankingModelType](shapes-1.md#agenticretrievererankingmodeltype) | no |  | The type of reranking model to use. CUSTOM uses a specified model, MANAGED uses the service default. If not specified, defaults to MANAGED for managed embedding knowledge bases and NONE for custom embedding knowledge bases. |
| `rerankingConfiguration` | [AgenticRetrieveRerankingConfiguration](shapes-1.md#agenticretrievererankingconfiguration) | no |  | The reranking model configuration. Required when rerankingModelType is CUSTOM. |
| `maxAgentIteration` | integer | no | range 0..; model default `5` | The maximum number of agent iterations for retrieval. |

### AgenticRetrieveResultEvent

- Kind: structure
- An event containing agentic retrieval results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[AgenticRetrieveResultItem](shapes-2.md#agenticretrieveresultitem)> | yes |  | The list of retrieved result items. |
| `generatedResponse` | [AgenticRetrieveGeneratedResponse](shapes-1.md#agenticretrievegeneratedresponse) | no |  | The generated response. Present only when generateResponse is true. |
| `nextToken` | string | no | length 1..2048; pattern `^\S*$` | Opaque continuation token for paginated results. |

### AgenticRetrieveResultItem

- Kind: structure
- A single item from the agentic retrieval results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | [RetrievalContent](shapes-2.md#retrievalcontent) | yes |  | The retrieved content. |
| `metadata` | map<string, document> | no |  | Metadata associated with the retrieved item. |
| `sourceRetriever` | [AgenticRetrieveSourceRetriever](shapes-1.md#agenticretrievesourceretriever) | yes |  | The source retriever that produced this result. |

### AgenticRetrieveTraceEvent

- Kind: structure
- A trace event providing visibility into the agentic retrieval process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique identifier of the trace event. |
| `timestamp` | long | yes |  | The timestamp when the trace event occurred. |
| `attributes` | [AgenticRetrieveTraceEventAttributes](shapes-2.md#agenticretrievetraceeventattributes) | yes |  | The attributes describing the trace event details. |

### AgenticRetrieveTraceEventAttributes

- Kind: structure
- Attributes describing the details of an agentic retrieval trace event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `step` | [AgenticRetrieveStep](shapes-1.md#agenticretrievestep) | yes |  | The current step in the retrieval process. |
| `status` | [AgenticRetrieveStatus](shapes-1.md#agenticretrievestatus) | yes |  | The status of the current step. |
| `message` | string | yes |  | A human-readable message describing the trace event. |
| `actions` | list<[AgenticRetrieveAction](shapes-1.md#agenticretrieveaction)> | no |  | The list of actions taken during this step. |
| `warnings` | list<[AgenticRetrieveWarning](shapes-1.md#agenticretrievewarning)> | no | length 1.. | Warnings generated during this step. |
| `failures` | list<[AgenticRetrieveFailure](shapes-1.md#agenticretrievefailure)> | no | length 1.. | Failures that occurred during this step. |
| `retrievalMetadata` | list<[AgenticRetrieveSourceMetadata](shapes-1.md#agenticretrievesourcemetadata)> | no |  | Metadata about the retrieval sources used. |
| `retrievalResponse` | list<[AgenticRetrieveTraceResultItem](shapes-2.md#agenticretrievetraceresultitem)> | no |  | The retrieval results from this step. |
| `appliedInstruction` | [AgenticRetrieveAppliedInstruction](shapes-1.md#agenticretrieveappliedinstruction) | no |  | The agent reports the retrieval instruction applied to this request on the first planning step. |

### AgenticRetrieveTraceResultItem

- Kind: structure
- A result item from an agentic retrieval trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | [RetrievalContent](shapes-2.md#retrievalcontent) | no |  | The retrieved content. |
| `metadata` | map<string, document> | no |  | Metadata associated with the retrieved item. |
| `sourceRetriever` | [AgenticRetrieveSourceRetriever](shapes-1.md#agenticretrievesourceretriever) | no |  | The source retriever that produced this result. |

### ApiInvocationInput

- Kind: structure
- Contains information about the API operation that the agent predicts should be called.<br>This data type is used in the following API operations:<br>- In the `returnControl` field of the [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroup` | string | yes |  | The action group that the API operation belongs to. |
| `httpMethod` | string | no |  | The HTTP method of the API operation. |
| `apiPath` | string | no | sensitive | The path to the API operation. |
| `parameters` | list<[ApiParameter](shapes-1.md#apiparameter)> | no |  | The parameters to provide for the API request, as the agent elicited from the user. |
| `requestBody` | [ApiRequestBody](shapes-2.md#apirequestbody) | no |  | The request body to provide for the API request, as the agent elicited from the user. |
| `actionInvocationType` | [ActionInvocationType](shapes-1.md#actioninvocationtype) | no |  | Contains information about the API operation to invoke. |
| `agentId` | string | no |  | The agent's ID. |
| `collaboratorName` | string | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The agent collaborator's name. |

### ApiRequestBody

- Kind: structure
- The request body to provide for the API request, as the agent elicited from the user.<br>This data type is used in the following API operations:<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | map<string, [PropertyParameters](shapes-2.md#propertyparameters)> | no |  | The content of the request body. The key of the object in this field is a media type defining the format of the request body. |

### ApiResult

- Kind: structure
- Contains information about the API operation that was called from the action group and the response body that was returned.<br>This data type is used in the following API operations:<br>- In the `returnControlInvocationResults` of the [InvokeAgent request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_RequestSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroup` | string | yes |  | The action group that the API operation belongs to. |
| `httpMethod` | string | no |  | The HTTP method for the API operation. |
| `apiPath` | string | no | sensitive | The path to the API operation. |
| `confirmationState` | [ConfirmationState](shapes-1.md#confirmationstate) | no |  | Controls the API operations or functions to invoke based on the user confirmation. |
| `responseState` | [ResponseState](shapes-2.md#responsestate) | no |  | Controls the final response state returned to end user when API/Function execution failed. When this state is FAILURE, the request would fail with dependency failure exception. When this state is REPROMPT, the API/function response will be sent to model for re-prompt |
| `httpStatusCode` | integer | no |  | http status code from API execution response (for example: 200, 400, 500). |
| `responseBody` | map<string, [ContentBody](shapes-2.md#contentbody)> | no |  | The response body from the API operation. The key of the object is the content type (currently, only `TEXT` is supported). The response may be returned directly or from the Lambda function. |
| `agentId` | string | no |  | The agent's ID. |

### BedrockModelConfigurations

- Kind: structure
- Settings for a model called with InvokeAgent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The performance configuration for the model. |

### CollaboratorConfiguration

- Kind: structure
- Settings of an inline collaborator agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collaboratorName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | Name of the inline collaborator agent which must be the same name as specified for `agentName`. |
| `collaboratorInstruction` | string | yes | length 1..4000; sensitive | Instructions that tell the inline collaborator agent what it should do and how it should interact with users. |
| `agentAliasArn` | string | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the inline collaborator agent. |
| `relayConversationHistory` | [RelayConversationHistory](shapes-2.md#relayconversationhistory) | no |  | A relay conversation history for the inline collaborator agent. |

### ContentBody

- Kind: structure
- Contains the body of the API response.<br>This data type is used in the following API operations:<br>- In the `returnControlInvocationResults` field of the [InvokeAgent request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_RequestSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `body` | string | no |  | The body of the API response. |
| `images` | list<[ImageInput](shapes-2.md#imageinput)> | no |  | Lists details, including format and source, for the image in the response from the function call. You can specify only one image and the function in the `returnControlInvocationResults` must be a computer use action. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agent-computer-use.html). |

### ConversationHistory

- Kind: structure
- A conversation history.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-2.md#message)> | no |  | The conversation's messages. |

### CustomOrchestration

- Kind: structure
- Contains details of the custom orchestration configured for the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executor` | [OrchestrationExecutor](shapes-2.md#orchestrationexecutor) | no |  | The structure of the executor invoking the actions in custom orchestration. |

### FilePart

- Kind: structure
- Contains intermediate response for code interpreter if any files have been generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `files` | list<[OutputFile](shapes-2.md#outputfile)> | no | length 0..5 | Files containing intermediate response for the user. |

### FlowMultiTurnInputRequestEvent

- Kind: structure
- Response object from the flow multi-turn node requesting additional information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node in the flow that is requesting the input. |
| `nodeType` | [NodeType](shapes-2.md#nodetype) | yes |  | The type of the node in the flow that is requesting the input. |
| `content` | [FlowMultiTurnInputContent](shapes-1.md#flowmultiturninputcontent) | yes |  | The content payload containing the input request details for the multi-turn interaction. |

### FlowOutputEvent

- Kind: structure
- Contains information about an output from prompt flow invoction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the flow output node that the output is from. |
| `nodeType` | [NodeType](shapes-2.md#nodetype) | yes |  | The type of the node that the output is from. |
| `content` | [FlowOutputContent](shapes-1.md#flowoutputcontent) | yes |  | The content in the output. |

### FoundationModelConfiguration

- Kind: structure
- Configuration for the foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FoundationModelConfigurationType](shapes-1.md#foundationmodelconfigurationtype) | yes |  | The type of foundation model configuration. |
| `bedrockFoundationModelConfiguration` | [BedrockFoundationModelConfiguration](shapes-1.md#bedrockfoundationmodelconfiguration) | no |  | The Bedrock foundation model configuration. |
| `mantleFoundationModelConfiguration` | [MantleFoundationModelConfiguration](shapes-2.md#mantlefoundationmodelconfiguration) | no |  | The Mantle foundation model configuration. |

### FunctionDefinition

- Kind: structure
- Defines parameters that the agent needs to invoke from the user to complete the function. Corresponds to an action in an action group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | A name for the function. |
| `description` | string | no | length 1..1200 | A description of the function and its purpose. |
| `parameters` | map<string, [ParameterDetail](shapes-2.md#parameterdetail)> | no |  | The parameters that the agent elicits from the user to fulfill the function. |
| `requireConfirmation` | [RequireConfirmation](shapes-2.md#requireconfirmation) | no |  | Contains information if user confirmation is required to invoke the function. |

### FunctionResult

- Kind: structure
- Contains information about the function that was called from the action group and the response that was returned.<br>This data type is used in the following API operations:<br>- In the `returnControlInvocationResults` of the [InvokeAgent request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_RequestSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroup` | string | yes |  | The action group that the function belongs to. |
| `confirmationState` | [ConfirmationState](shapes-1.md#confirmationstate) | no |  | Contains the user confirmation information about the function that was called. |
| `function` | string | no |  | The name of the function that was called. |
| `responseBody` | map<string, [ContentBody](shapes-2.md#contentbody)> | no |  | The response from the function call using the parameters. The response might be returned directly or from the Lambda function. Specify `TEXT` or `IMAGES`. The key of the object is the content type. You can only specify one type. If you specify `IMAGES`, you can specify only one image. You can specify images only when the function in the `returnControlInvocationResults` is a computer use action. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agent-computer-use.html). |
| `responseState` | [ResponseState](shapes-2.md#responsestate) | no |  | Controls the final response state returned to end user when API/Function execution failed. When this state is FAILURE, the request would fail with dependency failure exception. When this state is REPROMPT, the API/function response will be sent to model for re-prompt |
| `agentId` | string | no |  | The agent's ID. |

### FunctionSchema

- Kind: union
- Contains details about the function schema for the action group or the JSON or YAML-formatted payload defining the schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functions` | list<[FunctionDefinition](shapes-2.md#functiondefinition)> | no |  | A list of functions that each define an action in the action group. |

### GuardrailAssessment

- Kind: structure
- Assessment details of the content analyzed by Guardrails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicPolicy` | [GuardrailTopicPolicyAssessment](shapes-1.md#guardrailtopicpolicyassessment) | no | sensitive | Topic policy details of the Guardrail. |
| `contentPolicy` | [GuardrailContentPolicyAssessment](shapes-1.md#guardrailcontentpolicyassessment) | no | sensitive | Content policy details of the Guardrail. |
| `wordPolicy` | [GuardrailWordPolicyAssessment](shapes-2.md#guardrailwordpolicyassessment) | no | sensitive | Word policy details of the Guardrail. |
| `sensitiveInformationPolicy` | [GuardrailSensitiveInformationPolicyAssessment](shapes-1.md#guardrailsensitiveinformationpolicyassessment) | no | sensitive | Sensitive Information policy details of Guardrail. |

### GuardrailCustomWord

- Kind: structure
- The custom word details for the filter in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | string | no |  | The match details for the custom word filter in the Guardrail. |
| `action` | [GuardrailWordPolicyAction](shapes-2.md#guardrailwordpolicyaction) | no |  | The action details for the custom word filter in the Guardrail. |

### GuardrailManagedWord

- Kind: structure
- The managed word details for the filter in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | string | no |  | The match details for the managed word filter in the Guardrail. |
| `type` | [GuardrailManagedWordType](shapes-1.md#guardrailmanagedwordtype) | no |  | The type details for the managed word filter in the Guardrail. |
| `action` | [GuardrailWordPolicyAction](shapes-2.md#guardrailwordpolicyaction) | no |  | The action details for the managed word filter in the Guardrail. |

### GuardrailWordPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |

### GuardrailWordPolicyAssessment

- Kind: structure
- The assessment details for words defined in the Guardrail filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customWords` | list<[GuardrailCustomWord](shapes-2.md#guardrailcustomword)> | no | sensitive | The custom word details for words defined in the Guardrail filter. |
| `managedWordLists` | list<[GuardrailManagedWord](shapes-2.md#guardrailmanagedword)> | no | sensitive | The managed word lists for words defined in the Guardrail filter. |

### ImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `png` |  |
| `jpeg` |  |
| `gif` |  |
| `webp` |  |

### ImageInput

- Kind: structure
- Details about an image in the result from a function in the action group invocation. You can specify images only when the function is a computer use action. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agent-computer-use.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ImageInputFormat](shapes-2.md#imageinputformat) | yes |  | The type of image in the result. |
| `source` | [ImageInputSource](shapes-2.md#imageinputsource) | yes |  | The source of the image in the result. |

### ImageInputFormat

- Kind: enum

| Value | Description |
|---|---|
| `png` |  |
| `jpeg` |  |
| `gif` |  |
| `webp` |  |

### ImageInputSource

- Kind: union
- Details about the source of an input image in the result from a function in the action group invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | The raw image bytes for the image. If you use an Amazon Web Services SDK, you don't need to encode the image bytes in base64. |

### ImplicitFilterConfiguration

- Kind: structure
- Settings for implicit filtering, where a model generates a metadata filter based on the prompt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataAttributes` | list<[MetadataAttributeSchema](shapes-2.md#metadataattributeschema)> | yes | length 1..25 | Metadata that can be used in a filter. |
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The model that generates the filter. |

### InferenceConfiguration

- Kind: structure
- Specifications about the inference parameters that were provided alongside the prompt. These are specified in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object that was set when the agent was created or updated. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `temperature` | float | no | range 0..1 | The likelihood of the model selecting higher-probability options while generating a response. A lower value makes the model more likely to choose higher-probability options, while a higher value makes the model more likely to choose lower-probability options. |
| `topP` | float | no | range 0..1 | While generating a response, the model determines the probability of the following token at each point of generation. The value that you set for `Top P` determines the number of most-likely candidates from which the model chooses the next token in the sequence. For example, if you set `topP` to 0.8, the model only selects the next token from the top 80% of the probability distribution of next tokens. |
| `topK` | integer | no | range 0..500 | While generating a response, the model determines the probability of the following token at each point of generation. The value that you set for `topK` is the number of most-likely candidates from which the model chooses the next token in the sequence. For example, if you set `topK` to 50, the model selects the next token from among the top 50 most likely choices. |
| `maximumLength` | integer | no | range 0..8192 | The maximum number of tokens allowed in the generated response. |
| `stopSequences` | list<string> | no | length 0..4 | A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating the response. |

### InlineAgentFilePart

- Kind: structure
- Contains intermediate response for code interpreter if any files have been generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `files` | list<[OutputFile](shapes-2.md#outputfile)> | no | length 0..5 | Files containing intermediate response for the user. |

### InlineAgentReturnControlPayload

- Kind: structure
- Contains information to return from the action group that the agent has predicted to invoke.<br>This data type is used in the [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationInputs` | list<[InvocationInputMember](shapes-2.md#invocationinputmember)> | no | length 1..5 | A list of objects that contain information about the parameters and inputs that need to be sent into the API operation or function, based on what the agent determines from its session with the user. |
| `invocationId` | string | no |  | The identifier of the action group invocation. |

### InlineBedrockModelConfigurations

- Kind: structure
- Settings for a model called with InvokeInlineAgent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The latency configuration for the model. |

### InputImage

- Kind: structure
- Contains the image data for multimodal knowledge base queries, including format and content.<br>This data type is used in the following API operations:<br>- [Retrieve request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_RequestSyntax) – in the `image` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [InputImageFormat](shapes-2.md#inputimageformat) | yes |  | The format of the input image. Supported formats include png, gif, jpeg, and webp. |
| `inlineContent` | blob | yes | length 1..5242880; length 1..10485760; sensitive | The base64-encoded image data for inline image content. Maximum size is 5MB. |

### InputImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `png` |  |
| `jpeg` |  |
| `gif` |  |
| `webp` |  |

### InputQueryType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |
| `reason` | string | no |  | The reason for the exception. If the reason is `BEDROCK_MODEL_INVOCATION_SERVICE_UNAVAILABLE`, the model invocation service is unavailable. Retry your request. |

### InvocationInputMember

- Kind: union
- Contains details about the API operation or function that the agent predicts should be called.<br>This data type is used in the following API operations:<br>- In the `returnControl` field of the [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiInvocationInput` | [ApiInvocationInput](shapes-2.md#apiinvocationinput) | no |  | Contains information about the API operation that the agent predicts should be called. |
| `functionInvocationInput` | [FunctionInvocationInput](shapes-1.md#functioninvocationinput) | no |  | Contains information about the function that the agent predicts should be called. |

### InvocationResultMember

- Kind: union
- A result from the invocation of an action. For more information, see [Return control to the agent developer](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html) and [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html).<br>This data type is used in the following API operations:<br>- [InvokeAgent request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_RequestSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiResult` | [ApiResult](shapes-2.md#apiresult) | no |  | The result from the API response from the action group invocation. |
| `functionResult` | [FunctionResult](shapes-2.md#functionresult) | no |  | The result from the function from the action group invocation. |

### InvocationStepSummary

- Kind: structure
- Contains details about an invocation step within an invocation in a session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the session associated with the invocation step. |
| `invocationId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the invocation in UUID format. |
| `invocationStepId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (in UUID format) for the invocation step. |
| `invocationStepTime` | timestamp | yes |  | The timestamp for when the invocation step was created. |

### InvocationSummary

- Kind: structure
- Contains details about an invocation in a session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the session associated with the invocation. |
| `invocationId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the invocation in UUID format. |
| `createdAt` | timestamp | yes |  | The timestamp for when the invocation was created. |

### InvocationType

- Kind: enum

| Value | Description |
|---|---|
| `ACTION_GROUP` |  |
| `KNOWLEDGE_BASE` |  |
| `FINISH` |  |
| `ACTION_GROUP_CODE_INTERPRETER` |  |
| `AGENT_COLLABORATOR` |  |

### KnowledgeBaseLookupInput

- Kind: structure
- Contains details about the knowledge base to look up and the query to be made.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | sensitive | The query made to the knowledge base. |
| `knowledgeBaseId` | string | no | sensitive | The unique identifier of the knowledge base to look up. |

### KnowledgeBaseQuery

- Kind: structure
- Contains the query made to the knowledge base.<br>This data type is used in the following API operations:<br>- [Retrieve request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_RequestSyntax) – in the `retrievalQuery` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [KnowledgeBaseQueryType](shapes-2.md#knowledgebasequerytype) | no | model default `"TEXT"` | The type of query being performed. |
| `text` | string | no | length ..20000; model default `""` | The text of the query made to the knowledge base. |
| `image` | [InputImage](shapes-2.md#inputimage) | no |  | An image to include in the knowledge base query for multimodal retrieval. |

### KnowledgeBaseQueryType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `IMAGE` |  |

### KnowledgeBaseRetrieverConfiguration

- Kind: structure
- Configuration for retrieving from a Bedrock knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the knowledge base. |
| `retrievalOverrides` | [RetrievalOverrides](shapes-2.md#retrievaloverrides) | no |  | Overrides for retrieval behavior such as filters and result limits. |

### ManagedSearchBedrockRerankingConfiguration

- Kind: structure
- Configuration for a Bedrock reranking model used in managed search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [ManagedSearchBedrockRerankingModelConfiguration](shapes-2.md#managedsearchbedrockrerankingmodelconfiguration) | yes |  | The model configuration containing the model ARN for reranking. |
| `numberOfRerankedResults` | integer | no | range 1..100 | The number of results to return after reranking. |
| `metadataConfiguration` | [MetadataConfigurationForReranking](shapes-2.md#metadataconfigurationforreranking) | no |  | The metadata configuration for reranking. |

### ManagedSearchBedrockRerankingModelConfiguration

- Kind: structure
- Model configuration for a Bedrock reranking model used in managed search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/(.*))?$` | The ARN of the Bedrock reranking model. |
| `additionalModelRequestFields` | map<string, document> | no |  | Additional request fields to pass to the reranking model. |

### ManagedSearchConfiguration

- Kind: structure
- Configuration for managed search in a knowledge base. Managed search automatically determines the best search strategy based on your data store configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfResults` | integer | no | range 1..100 | The number of results to retrieve. |
| `filter` | [RetrievalFilter](shapes-2.md#retrievalfilter) | no | sensitive | Filters the metadata of the retrieved results so that Amazon Bedrock returns only results that match the filter. |
| `rerankingModelType` | [RerankingModelType](shapes-2.md#rerankingmodeltype) | no |  | The type of reranking model to use when reranking results retrieved from the managed search. Use `CUSTOM` to specify a model, `MANAGED` to use the service default, or `NONE` to disable reranking. |
| `rerankingConfiguration` | [ManagedSearchRerankingConfiguration](shapes-2.md#managedsearchrerankingconfiguration) | no |  | Contains configurations for reranking the results retrieved from the managed search. |

### ManagedSearchRerankingConfiguration

- Kind: structure
- Configuration for the reranking model used in managed search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ManagedSearchRerankingConfigurationType](shapes-2.md#managedsearchrerankingconfigurationtype) | yes |  | The type of reranking configuration. |
| `bedrockRerankingConfiguration` | [ManagedSearchBedrockRerankingConfiguration](shapes-2.md#managedsearchbedrockrerankingconfiguration) | no |  | The Bedrock reranking model configuration for managed search. |

### ManagedSearchRerankingConfigurationType

- Kind: enum
- The type of reranking configuration for managed search.

| Value | Description |
|---|---|
| `BEDROCK_RERANKING_MODEL` |  |

### MantleFoundationModelConfiguration

- Kind: structure
- Configuration for a Mantle foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [MantleFoundationModelModelConfiguration](shapes-2.md#mantlefoundationmodelmodelconfiguration) | yes |  | The model configuration containing the model ARN and project ID. |

### MantleFoundationModelModelConfiguration

- Kind: structure
- Model configuration for a Mantle foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN of the Mantle foundation model. |
| `projectId` | string | no | length ..128; pattern `^(proj_[a-zA-Z0-9]+\|default)$` | The Amazon Bedrock project ID used for billing and usage attribution. If you don't specify a value, the service uses the default project. |

### Memory

- Kind: union
- Contains sessions summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionSummary` | [MemorySessionSummary](shapes-2.md#memorysessionsummary) | no |  | Contains summary of a session. |

### MemorySessionSummary

- Kind: structure
- Contains details of a session summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the memory where the session summary is stored. |
| `sessionId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier for this session. |
| `sessionStartTime` | timestamp | no |  | The start time for this session. |
| `sessionExpiryTime` | timestamp | no |  | The time when the memory duration for the session is set to end. |
| `summaryText` | string | no | length 0..25000000 | The summarized text for this session. |

### MemoryType

- Kind: enum

| Value | Description |
|---|---|
| `SESSION_SUMMARY` |  |

### Message

- Kind: structure
- Details about a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [ConversationRole](shapes-1.md#conversationrole) | yes |  | The message's role. |
| `content` | list<[ContentBlock](shapes-1.md#contentblock)> | yes |  | The message's content. |

### MetadataAttributeSchema

- Kind: structure
- Details about a metadata attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[\s\S]+$` | The attribute's key. |
| `type` | [AttributeType](shapes-1.md#attributetype) | yes |  | The attribute's type. |
| `description` | string | yes | length 1..1024; pattern `^[\s\S]+$` | The attribute's description. |

### MetadataConfigurationForReranking

- Kind: structure
- Contains configurations for the metadata to use in reranking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selectionMode` | [RerankingMetadataSelectionMode](shapes-2.md#rerankingmetadataselectionmode) | yes |  | Specifies whether to consider all metadata when reranking, or only the metadata that you select. If you specify `SELECTIVE`, include the `selectiveModeConfiguration` field. |
| `selectiveModeConfiguration` | [RerankingMetadataSelectiveModeConfiguration](shapes-2.md#rerankingmetadataselectivemodeconfiguration) | no |  | Contains configurations for the metadata fields to include or exclude when considering reranking. |

### ModelInvocationInput

- Kind: structure
- The input for the pre-processing step.<br>- The `type` matches the agent step.<br>- The `text` contains the prompt.<br>- The `inferenceConfiguration`, `parserMode`, and `overrideLambda` values are set in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object that was set when the agent was created or updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `text` | string | no | sensitive | The text that prompted the agent at this step. |
| `type` | [PromptType](shapes-2.md#prompttype) | no |  | The step in the agent sequence. |
| `overrideLambda` | string | no |  | The ARN of the Lambda function to use when parsing the raw foundation model output in parts of the agent sequence. |
| `promptCreationMode` | [CreationMode](shapes-1.md#creationmode) | no |  | Specifies whether the default prompt template was `OVERRIDDEN`. If it was, the `basePromptTemplate` that was set in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object when the agent was created or updated is used instead. |
| `inferenceConfiguration` | [InferenceConfiguration](shapes-2.md#inferenceconfiguration) | no |  | Specifications about the inference parameters that were provided alongside the prompt. These are specified in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) object that was set when the agent was created or updated. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `parserMode` | [CreationMode](shapes-1.md#creationmode) | no |  | Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in the part of the agent sequence defined by the `promptType`. |
| `foundationModel` | string | no | length 1..2048; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+))$\|(^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{1,20}):(\|[0-9]{12}):inference-profile/[a-zA-Z0-9-:.]+)$` | The identifier of a foundation model. |

### ModelNotReadyException

- Kind: structure (error, client, HTTP 424)
- The model specified in the request is not ready to serve inference requests. The AWS SDK will automatically retry the operation up to 5 times. For information about configuring automatic retries, see [Retry behavior](https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html) in the AWS SDKs and Tools reference guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ModelPerformanceConfiguration

- Kind: structure
- The performance configuration for a model called with InvokeFlow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | The latency configuration for the model. |

### NodeActionEvent

- Kind: structure
- Contains information about an action (operation) called by a node during execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that called the operation. |
| `timestamp` | timestamp | yes |  | The date and time that the operation was called. |
| `requestId` | string | yes |  | The ID of the request that the node made to the operation. |
| `serviceName` | string | yes |  | The name of the service that the node called. |
| `operationName` | string | yes |  | The name of the operation that the node called. |
| `operationRequest` | document | no |  | The request payload sent to the downstream service. |
| `operationResponse` | document | no |  | The response payload received from the downstream service. |

### NodeErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `VALIDATION` |  |
| `DEPENDENCY_FAILED` |  |
| `BAD_GATEWAY` |  |
| `INTERNAL_SERVER` |  |

### NodeExecutionContent

- Kind: union
- Contains the content of a flow node's input or output field for a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The document content of the field, which can contain text or structured data. |

### NodeFailureEvent

- Kind: structure
- Contains information about a failure that occurred at a specific node during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node where the failure occurred. |
| `timestamp` | timestamp | yes |  | The timestamp when the node failure occurred. |
| `errorCode` | [NodeErrorCode](shapes-2.md#nodeerrorcode) | yes |  | The error code that identifies the type of failure that occurred at the node. |
| `errorMessage` | string | yes |  | A descriptive message that provides details about the node failure. |

### NodeInputEvent

- Kind: structure
- Contains information about the inputs provided to a specific node during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that received the inputs. |
| `timestamp` | timestamp | yes |  | The timestamp when the inputs were provided to the node. |
| `fields` | list<[NodeInputField](shapes-2.md#nodeinputfield)> | yes | length 1..5 | A list of input fields provided to the node. |

### NodeInputExecutionChainItem

- Kind: structure
- Represents an item in the execution chain for node input tracking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node in the execution chain. |
| `index` | integer | no |  | The index position of this item in the execution chain. |
| `type` | [FlowControlNodeType](shapes-1.md#flowcontrolnodetype) | yes |  | The type of execution chain item. Supported values are Iterator and Loop. |

### NodeInputField

- Kind: structure
- Represents an input field provided to a node during a flow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the input field as defined in the node's input schema. |
| `content` | [NodeExecutionContent](shapes-2.md#nodeexecutioncontent) | yes | sensitive | The content of the input field, which can contain text or structured data. |
| `source` | [NodeInputSource](shapes-2.md#nodeinputsource) | no |  | The source node that provides input data to this field. |
| `type` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | no |  | The data type of the input field for compatibility validation. |
| `category` | [FlowNodeInputCategory](shapes-1.md#flownodeinputcategory) | no |  | The category of the input field. |
| `executionChain` | list<[NodeInputExecutionChainItem](shapes-2.md#nodeinputexecutionchainitem)> | no |  | The execution path through nested nodes like iterators and loops. |

### NodeInputSource

- Kind: structure
- Represents the source of input data for a node field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the source node that provides the input data. |
| `outputFieldName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the output field from the source node. |
| `expression` | string | yes | length 1..64; sensitive | The expression used to extract data from the source. |

### NodeOutputEvent

- Kind: structure
- Contains information about the outputs produced by a specific node during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that produced the outputs. |
| `timestamp` | timestamp | yes |  | The timestamp when the outputs were produced by the node. |
| `fields` | list<[NodeOutputField](shapes-2.md#nodeoutputfield)> | yes | length 1..2 | A list of output fields produced by the node. |

### NodeOutputField

- Kind: structure
- Represents an output field produced by a node during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the output field as defined in the node's output schema. |
| `content` | [NodeExecutionContent](shapes-2.md#nodeexecutioncontent) | yes | sensitive | The content of the output field, which can contain text or structured data. |
| `next` | list<[NodeOutputNext](shapes-2.md#nodeoutputnext)> | no |  | The next node that receives output data from this field. |
| `type` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | no |  | The data type of the output field for compatibility validation. |

### NodeOutputNext

- Kind: structure
- Represents the next node that receives output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the next node that receives the output data. |
| `inputFieldName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the input field in the next node that receives the data. |

### NodeType

- Kind: enum

| Value | Description |
|---|---|
| `FlowInputNode` |  |
| `FlowOutputNode` |  |
| `LambdaFunctionNode` |  |
| `KnowledgeBaseNode` |  |
| `PromptNode` |  |
| `ConditionNode` |  |
| `LexNode` |  |

### OrchestrationExecutor

- Kind: union
- The structure of the executor invoking the actions in custom orchestration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | string | no |  | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action. |

### OrchestrationType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `CUSTOM_ORCHESTRATION` |  |

### OutputFile

- Kind: structure
- Contains details of the response from code interpreter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the file containing response from code interpreter. |
| `type` | string | no |  | The type of file that contains response from the code interpreter. |
| `bytes` | blob | no | length ..1000000; sensitive | The byte count of files that contains response from code interpreter. |

### Parameter

- Kind: structure
- A parameter for the API request or function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the parameter. |
| `type` | string | no |  | The type of the parameter. |
| `value` | string | no |  | The value of the parameter. |

### ParameterDetail

- Kind: structure
- Contains details about a parameter in a function for an action group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..500 | A description of the parameter. Helps the foundation model determine how to elicit the parameters from the user. |
| `type` | [ParameterType](shapes-2.md#parametertype) | yes |  | The data type of the parameter. |
| `required` | boolean | no |  | Whether the parameter is required for the agent to complete the function for action group invocation. |

### ParameterType

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `number` |  |
| `integer` |  |
| `boolean` |  |
| `array` |  |

### PayloadType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `RETURN_CONTROL` |  |

### PerformanceConfigLatency

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `optimized` |  |

### PerformanceConfiguration

- Kind: structure
- Performance settings for a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | no | model default `"standard"` | To use a latency-optimized version of the model, set to `optimized`. |

### PostProcessingParsedResponse

- Kind: structure
- Details about the response from the Lambda parsing of the output from the post-processing step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | sensitive | The text returned by the parser. |

### PreProcessingParsedResponse

- Kind: structure
- Details about the response from the Lambda parsing of the output from the pre-processing step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rationale` | string | no | sensitive | The text returned by the parsing of the pre-processing step, explaining the steps that the agent plans to take in orchestration, if the user input is valid. |
| `isValid` | boolean | no |  | Whether the user input is valid or not. If `false`, the agent doesn't proceed to orchestration. |

### PromptConfiguration

- Kind: structure
- Contains configurations to override a prompt template in one part of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promptType` | [PromptType](shapes-2.md#prompttype) | no |  | The step in the agent sequence that this prompt configuration applies to. |
| `promptCreationMode` | [CreationMode](shapes-1.md#creationmode) | no |  | Specifies whether to override the default prompt template for this `promptType`. Set this value to `OVERRIDDEN` to use the prompt that you provide in the `basePromptTemplate`. If you leave it as `DEFAULT`, the agent uses a default prompt template. |
| `promptState` | [PromptState](shapes-2.md#promptstate) | no |  | Specifies whether to allow the inline agent to carry out the step specified in the `promptType`. If you set this value to `DISABLED`, the agent skips that step. The default state for each `promptType` is as follows.<br>- `PRE_PROCESSING` – `ENABLED`<br>- `ORCHESTRATION` – `ENABLED`<br>- `KNOWLEDGE_BASE_RESPONSE_GENERATION` – `ENABLED`<br>- `POST_PROCESSING` – `DISABLED` |
| `basePromptTemplate` | string | no | length 1..100000; sensitive | Defines the prompt template with which to replace the default prompt template. You can use placeholder variables in the base prompt template to customize the prompt. For more information, see [Prompt template placeholder variables](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-placeholders.html). For more information, see [Configure the prompt templates](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts-configure.html). |
| `inferenceConfiguration` | [InferenceConfiguration](shapes-2.md#inferenceconfiguration) | no |  | Contains inference parameters to use when the agent invokes a foundation model in the part of the agent sequence defined by the `promptType`. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `parserMode` | [CreationMode](shapes-1.md#creationmode) | no |  | Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in the part of the agent sequence defined by the `promptType`. If you set the field as `OVERRIDDEN`, the `overrideLambda` field in the [PromptOverrideConfiguration](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptOverrideConfiguration.html) must be specified with the ARN of a Lambda function. |
| `foundationModel` | string | no | length 1..2048; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+))$\|(^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{1,20}):(\|[0-9]{12}):inference-profile/[a-zA-Z0-9-:.]+)$` | The foundation model to use. |
| `additionalModelRequestFields` | document | no |  | If the Converse or ConverseStream operations support the model, `additionalModelRequestFields` contains additional inference parameters, beyond the base set of inference parameters in the `inferenceConfiguration` field.<br>For more information, see Inference request parameters and response fields for foundation models in the Amazon Bedrock user guide. |

### PromptCreationConfigurations

- Kind: structure
- Specifies parameters that control how the service populates the agent prompt for an `InvokeAgent` or `InvokeInlineAgent` request. You can control which aspects of previous invocations in the same agent session the service uses to populate the agent prompt. This gives you more granular control over the contextual history that is used to process the current request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `previousConversationTurnsToInclude` | integer | no | range 0.. | The number of previous conversations from the ongoing agent session to include in the conversation history of the agent prompt, during the current invocation. This gives you more granular control over the context that the model is made aware of, and helps the model remove older context which is no longer useful during the ongoing agent session. |
| `excludePreviousThinkingSteps` | boolean | no | model default `false` | If `true`, the service removes any content between `<thinking>` tags from previous conversations in an agent session. The service will only remove content from already processed turns. This helps you remove content which might not be useful for current and subsequent invocations. This can reduce the input token count and potentially save costs. The default value is `false`. |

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

### PromptTemplate

- Kind: structure
- Contains the template for the prompt that's sent to the model for response generation. For more information, see [Knowledge base prompt templates](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html#kb-test-config-sysprompt).<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `filter` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textPromptTemplate` | string | no | length 1..4000; sensitive | The template for the prompt that's sent to the model for response generation. You can include prompt placeholders, which become replaced before the prompt is sent to the model to provide instructions and context to the model. In addition, you can include XML tags to delineate meaningful sections of the prompt template.<br>For more information, see the following resources:<br>- [Knowledge base prompt templates](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html#kb-test-config-sysprompt)<br>- [Use XML tags with Anthropic Claude models](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/use-xml-tags) |

### PromptType

- Kind: enum

| Value | Description |
|---|---|
| `PRE_PROCESSING` |  |
| `ORCHESTRATION` |  |
| `KNOWLEDGE_BASE_RESPONSE_GENERATION` |  |
| `POST_PROCESSING` |  |
| `ROUTING_CLASSIFIER` |  |

### PropertyParameters

- Kind: structure
- Contains the parameters in the request body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `properties` | list<[Parameter](shapes-2.md#parameter)> | no |  | A list of parameters in the request body. |

### QueryGenerationInput

- Kind: structure
- Contains information about a natural language query to transform into SQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [InputQueryType](shapes-2.md#inputquerytype) | yes |  | The type of the query. |
| `text` | string | yes | length 1..20000; pattern `^(?!\s*$).+` | The text of the query. |

### QueryTransformationConfiguration

- Kind: structure
- To split up the prompt and retrieve multiple sources, set the transformation type to `QUERY_DECOMPOSITION`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [QueryTransformationType](shapes-2.md#querytransformationtype) | yes |  | The type of transformation to apply to the prompt. |

### QueryTransformationMode

- Kind: enum

| Value | Description |
|---|---|
| `TEXT_TO_SQL` |  |

### QueryTransformationType

- Kind: enum

| Value | Description |
|---|---|
| `QUERY_DECOMPOSITION` |  |

### Rationale

- Kind: structure
- Contains the reasoning, based on the input, that the agent uses to justify carrying out an action group or getting information from a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace step. |
| `text` | string | no | sensitive | The reasoning or thought process of the agent, based on the input. |

### RawResponse

- Kind: structure
- Contains the raw output from the foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no |  | The foundation model's raw output content. |

### ReasoningContentBlock

- Kind: union
- Contains content regarding the reasoning that the foundation model made with respect to the content in the content block. Reasoning refers to a Chain of Thought (CoT) that the model generates to enhance the accuracy of its final response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reasoningText` | [ReasoningTextBlock](shapes-2.md#reasoningtextblock) | no | sensitive | Contains information about the reasoning that the model used to return the content in the content block. |
| `redactedContent` | blob | no |  | The content in the reasoning that was encrypted by the model provider for trust and safety reasons. |

### ReasoningTextBlock

- Kind: structure
- Contains information about the reasoning that the model used to return the content in the content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | Text describing the reasoning that the model used to return the content in the content block. |
| `signature` | string | no |  | A hash of all the messages in the conversation to ensure that the content in the reasoning text block isn't tampered with. You must submit the signature in subsequent `Converse` requests, in addition to the previous messages. If the previous messages are tampered with, the response throws an error. |

### RelayConversationHistory

- Kind: enum

| Value | Description |
|---|---|
| `TO_COLLABORATOR` |  |
| `DISABLED` |  |

### RequestBody

- Kind: structure
- The parameters in the API request body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | map<string, list<[Parameter](shapes-2.md#parameter)>> | no |  | The content in the request body. |

### RequireConfirmation

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RerankDocument

- Kind: structure
- Contains information about a document to rerank. Choose the `type` to define and include the field that corresponds to the type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RerankDocumentType](shapes-2.md#rerankdocumenttype) | yes |  | The type of document to rerank. |
| `textDocument` | [RerankTextDocument](shapes-2.md#reranktextdocument) | no | sensitive | Contains information about a text document to rerank. |
| `jsonDocument` | document | no |  | Contains a JSON document to rerank. |

### RerankDocumentType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `JSON` |  |

### RerankQuery

- Kind: structure
- Contains information about a query to submit to the reranker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RerankQueryContentType](shapes-2.md#rerankquerycontenttype) | yes |  | The type of the query. |
| `textQuery` | [RerankTextDocument](shapes-2.md#reranktextdocument) | yes | sensitive | Contains information about a text query. |

### RerankQueryContentType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |

### RerankResult

- Kind: structure
- Contains information about a document that was reranked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `index` | integer | yes | range 0..1000 | The original index of the document from the input sources array. |
| `relevanceScore` | float | yes |  | The relevance score of the document. |
| `document` | [RerankDocument](shapes-2.md#rerankdocument) | no | sensitive | Contains information about the document. |

### RerankSource

- Kind: structure
- Contains information about a source for reranking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RerankSourceType](shapes-2.md#reranksourcetype) | yes |  | The type of the source. |
| `inlineDocumentSource` | [RerankDocument](shapes-2.md#rerankdocument) | yes | sensitive | Contains an inline definition of a source for reranking. |

### RerankSourceType

- Kind: enum

| Value | Description |
|---|---|
| `INLINE` |  |

### RerankTextDocument

- Kind: structure
- Contains information about a text document to rerank.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..32000 | The text of the document. |

### RerankingConfiguration

- Kind: structure
- Contains configurations for reranking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [RerankingConfigurationType](shapes-2.md#rerankingconfigurationtype) | yes |  | The type of reranker that the configurations apply to. |
| `bedrockRerankingConfiguration` | [BedrockRerankingConfiguration](shapes-1.md#bedrockrerankingconfiguration) | yes |  | Contains configurations for an Amazon Bedrock reranker. |

### RerankingConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `BEDROCK_RERANKING_MODEL` |  |

### RerankingMetadataSelectionMode

- Kind: enum

| Value | Description |
|---|---|
| `SELECTIVE` |  |
| `ALL` |  |

### RerankingMetadataSelectiveModeConfiguration

- Kind: union
- Contains configurations for the metadata fields to include or exclude when considering reranking. If you include the `fieldsToExclude` field, the reranker ignores all the metadata fields that you specify. If you include the `fieldsToInclude` field, the reranker uses only the metadata fields that you specify and ignores all others. You can include only one of these fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldsToInclude` | list<[FieldForReranking](shapes-1.md#fieldforreranking)> | no | length 1..100; sensitive | An array of objects, each of which specifies a metadata field to include in consideration when reranking. The remaining metadata fields are ignored. |
| `fieldsToExclude` | list<[FieldForReranking](shapes-1.md#fieldforreranking)> | no | length 1..100; sensitive | An array of objects, each of which specifies a metadata field to exclude from consideration when reranking. |

### RerankingModelType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |
| `NONE` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ResponseState

- Kind: enum

| Value | Description |
|---|---|
| `FAILURE` |  |
| `REPROMPT` |  |

### RetrievalContent

- Kind: structure
- The content retrieved from a knowledge source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `byteContent` | blob | no |  | The binary content of the retrieved item. |
| `text` | string | no |  | The text content of the retrieved item. |
| `mimeType` | string | yes |  | The MIME type of the retrieved content. |

### RetrievalFilter

- Kind: union
- Specifies the filters to use on the metadata attributes in the knowledge base data sources before returning results. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). See the examples below to see how to use these filters.<br>This data type is used in the following API operations:<br>- [Retrieve request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_RequestSyntax) – in the `filter` field<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax) – in the `filter` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `equals` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value matches the `value` in this object.<br>The following example would return data sources with an `animal` attribute whose value is `cat`:<br>`"equals": { "key": "animal", "value": "cat" }` |
| `notEquals` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned when:<br>- It contains a metadata attribute whose name matches the `key` and whose value doesn't match the `value` in this object.<br>- The key is not present in the document.<br>The following example would return data sources that don't contain an `animal` attribute whose value is `cat`.<br>`"notEquals": { "key": "animal", "value": "cat" }` |
| `greaterThan` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is greater than the `value` in this object.<br>The following example would return data sources with an `year` attribute whose value is greater than `1989`:<br>`"greaterThan": { "key": "year", "value": 1989 }` |
| `greaterThanOrEquals` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is greater than or equal to the `value` in this object.<br>The following example would return data sources with an `year` attribute whose value is greater than or equal to `1989`:<br>`"greaterThanOrEquals": { "key": "year", "value": 1989 }` |
| `lessThan` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is less than the `value` in this object.<br>The following example would return data sources with an `year` attribute whose value is less than to `1989`.<br>`"lessThan": { "key": "year", "value": 1989 }` |
| `lessThanOrEquals` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is less than or equal to the `value` in this object.<br>The following example would return data sources with an `year` attribute whose value is less than or equal to `1989`.<br>`"lessThanOrEquals": { "key": "year", "value": 1989 }` |
| `in` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is in the list specified in the `value` in this object.<br>The following example would return data sources with an `animal` attribute that is either `cat` or `dog`:<br>`"in": { "key": "animal", "value": ["cat", "dog"] }` |
| `notIn` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value isn't in the list specified in the `value` in this object.<br>The following example would return data sources whose `animal` attribute is neither `cat` nor `dog`.<br>`"notIn": { "key": "animal", "value": ["cat", "dog"] }` |
| `startsWith` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value starts with the `value` in this object. This filter is currently only supported for Amazon OpenSearch Serverless vector stores.<br>The following example would return data sources with an `animal` attribute starts with `ca` (for example, `cat` or `camel`).<br>`"startsWith": { "key": "animal", "value": "ca" }` |
| `listContains` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is a list that contains the `value` as one of its members.<br>The following example would return data sources with an `animals` attribute that is a list containing a `cat` member (for example `["dog", "cat"]`).<br>`"listContains": { "key": "animals", "value": "cat" }` |
| `stringContains` | [FilterAttribute](shapes-1.md#filterattribute) | no |  | Knowledge base data sources are returned if they contain a metadata attribute whose name matches the `key` and whose value is one of the following:<br>- A string that contains the `value` as a substring. The following example would return data sources with an `animal` attribute that contains the substring `at` (for example `cat`).<br>`"stringContains": { "key": "animal", "value": "at" }`<br>- A list with a member that contains the `value` as a substring. The following example would return data sources with an `animals` attribute that is a list containing a member that contains the substring `at` (for example `["dog", "cat"]`).<br>`"stringContains": { "key": "animals", "value": "at" }` |
| `andAll` | list<[RetrievalFilter](shapes-2.md#retrievalfilter)> | no | length 2.. | Knowledge base data sources are returned if their metadata attributes fulfill all the filter conditions inside this list. |
| `orAll` | list<[RetrievalFilter](shapes-2.md#retrievalfilter)> | no | length 2.. | Knowledge base data sources are returned if their metadata attributes fulfill at least one of the filter conditions inside this list. |

### RetrievalOverrides

- Kind: structure
- Overrides for retrieval behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [RetrievalFilter](shapes-2.md#retrievalfilter) | no | sensitive | A filter to apply to the retrieval results. |
| `maxNumberOfResults` | integer | no | range 1.. | The maximum number of results to return. |

### RetrievalResultConfluenceLocation

- Kind: structure
- The Confluence data source location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The Confluence host URL for the data source location. |

### RetrievalResultContentColumn

- Kind: structure
- Contains information about a column with a cell to return in retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | no |  | The name of the column. |
| `columnValue` | string | no |  | The value in the column. |
| `type` | [RetrievalResultContentColumnType](shapes-2.md#retrievalresultcontentcolumntype) | no |  | The data type of the value. |

### RetrievalResultContentColumnType

- Kind: enum

| Value | Description |
|---|---|
| `BLOB` |  |
| `BOOLEAN` |  |
| `DOUBLE` |  |
| `NULL` |  |
| `LONG` |  |
| `STRING` |  |

### RetrievalResultContentType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT` |  |
| `IMAGE` |  |
| `ROW` |  |
| `AUDIO` |  |
| `VIDEO` |  |

### RetrievalResultCustomDocumentLocation

- Kind: structure
- Contains information about the location of a document in a custom data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the document. |

### RetrievalResultGoogleDriveLocation

- Kind: structure
- The Google Drive location of a retrieval result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The Google Drive URL for the data source location. |

### RetrievalResultKendraDocumentLocation

- Kind: structure
- The location of a result in Amazon Kendra.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no |  | The document's uri. |

### RetrievalResultLocationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `WEB` |  |
| `CONFLUENCE` |  |
| `SALESFORCE` |  |
| `SHAREPOINT` |  |
| `CUSTOM` |  |
| `KENDRA` |  |
| `SQL` |  |
| `ONEDRIVE` |  |
| `GOOGLEDRIVE` |  |

### RetrievalResultOneDriveLocation

- Kind: structure
- The Microsoft OneDrive location of a retrieval result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The OneDrive URL for the data source location. |

### RetrievalResultS3Location

- Kind: structure
- The S3 data source location.<br>This data type is used in the following API operations:<br>- [Retrieve response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_ResponseSyntax) – in the `s3Location` field<br>- [RetrieveAndGenerate response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_ResponseSyntax) – in the `s3Location` field<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax) – in the `s3Location` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no |  | The S3 URI for the data source location. |

### RetrievalResultSalesforceLocation

- Kind: structure
- The Salesforce data source location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The Salesforce host URL for the data source location. |

### RetrievalResultSharePointLocation

- Kind: structure
- The SharePoint data source location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The SharePoint site URL for the data source location. |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentRunTimeService` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
