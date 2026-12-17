---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json
---

# Agents for Amazon Bedrock Runtime data types (bedrock-agent-runtime) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agent-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json#L4262-L4272 (shape `CustomControlMethod`, lines 4262-4272 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentruntime#CustomControlMethod": {
      "type": "enum",
      "members": {
        "RETURN_CONTROL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RETURN_CONTROL"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request is denied because of missing access permissions. Check your permissions and retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ActionGroupExecutor

- Kind: union
- Contains details about the Lambda function containing the business logic that is carried out upon invoking the action or the custom control method for handling the information elicited from the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | string | no | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action. |
| `customControl` | [CustomControlMethod](shapes-1.md#customcontrolmethod) | no |  | To return the action group invocation results directly in the `InvokeInlineAgent` response, specify `RETURN_CONTROL`. |

### ActionGroupSignature

- Kind: enum

| Value | Description |
|---|---|
| `AMAZON.UserInput` |  |
| `AMAZON.CodeInterpreter` |  |
| `ANTHROPIC.Computer` |  |
| `ANTHROPIC.Bash` |  |
| `ANTHROPIC.TextEditor` |  |

### ActionInvocationType

- Kind: enum

| Value | Description |
|---|---|
| `RESULT` |  |
| `USER_CONFIRMATION` |  |
| `USER_CONFIRMATION_AND_RESULT` |  |

### AgentCollaboration

- Kind: enum

| Value | Description |
|---|---|
| `SUPERVISOR` |  |
| `SUPERVISOR_ROUTER` |  |
| `DISABLED` |  |

### AgenticRetrieveAction

- Kind: structure
- An action taken during agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrieve` | [AgenticRetrieveActionDetails](shapes-1.md#agenticretrieveactiondetails) | no |  | Details of the retrieve action. |
| `fullDocumentExpansion` | [AgenticRetrieveFullDocExpansionDetails](shapes-1.md#agenticretrievefulldocexpansiondetails) | no |  | Details of a full document expansion action. |
| `memoryRetrieve` | [AgenticRetrieveMemoryRetrieveDetails](shapes-1.md#agenticretrievememoryretrievedetails) | no |  | The details of a long-term memory retrieval that the agent chose to perform. |
| `codeExecution` | [AgenticRetrieveCodeExecutionDetails](shapes-1.md#agenticretrievecodeexecutiondetails) | no |  | The details of code that the agent chose to run. |

### AgenticRetrieveActionDetails

- Kind: structure
- Details of a retrieve action including the query and target retrievers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputQuery` | [AgenticRetrieveMessageContent](shapes-1.md#agenticretrievemessagecontent) | yes | sensitive | The input query used for retrieval. |
| `sourceRetrievers` | list<[AgenticRetrieveSourceRetriever](shapes-1.md#agenticretrievesourceretriever)> | yes |  | The list of source retrievers targeted by this action. |

### AgenticRetrieveAppliedInstruction

- Kind: structure
- The retrieval instruction, identified by its ID and version, that was applied to the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the retrieval instruction applied. |
| `version` | string | no | length 1..9; pattern `^(DRAFT\|[1-9][0-9]{0,8})$` | The version that was applied: a version number, or DRAFT. The service reports this version whenever it reports appliedInstruction, including DRAFT when the request did not specify a version. |

### AgenticRetrieveBedrockGuardrailConfiguration

- Kind: structure
- Configuration for a Bedrock guardrail applied during agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | yes | length ..64; pattern `^[a-z0-9]+$` | The unique identifier of the guardrail. |
| `guardrailVersion` | string | yes | length 1..5; pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail to use. |

### AgenticRetrieveBedrockRerankingConfiguration

- Kind: structure
- Configuration for a Bedrock reranking model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [AgenticRetrieveBedrockRerankingModelConfiguration](shapes-1.md#agenticretrievebedrockrerankingmodelconfiguration) | yes |  | The model configuration containing the model ARN. |

### AgenticRetrieveBedrockRerankingModelConfiguration

- Kind: structure
- Model configuration for a Bedrock reranking model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN of the Bedrock reranking model. |

### AgenticRetrieveCitation

- Kind: structure
- A citation mapping a span of the generated answer to supporting results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startIndex` | integer | yes |  | Character offset start in the answer text. |
| `endIndex` | integer | yes |  | Character offset end (exclusive) in the answer text. |
| `references` | list<[AgenticRetrieveCitationReference](shapes-1.md#agenticretrievecitationreference)> | yes |  | References to results that support this span. |

### AgenticRetrieveCitationReference

- Kind: structure
- A reference to a specific result item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resultIndex` | integer | yes |  | Index into the results array on the same event. |

### AgenticRetrieveCodeExecutionDetails

- Kind: structure
- The details of code that the agent chose to run in an isolated sandbox. The record includes the documents that the code reads. The corresponding CodeExecution step reports the outcome.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documents` | list<[AgenticRetrieveCodeExecutionDocument](shapes-1.md#agenticretrievecodeexecutiondocument)> | no |  | The documents that the code reads. This field is present when the code reads documents. |

### AgenticRetrieveCodeExecutionDocument

- Kind: structure
- A document that a code execution action reads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentId` | string | no |  | The identifier of the document. |
| `sourceRetriever` | [AgenticRetrieveSourceRetriever](shapes-1.md#agenticretrievesourceretriever) | no |  | The source retriever associated with the document. |

### AgenticRetrieveFailure

- Kind: structure
- A failure that occurred during agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the failure. |

### AgenticRetrieveFullDocExpansionDetails

- Kind: structure
- Details of a full document expansion action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentId` | string | no |  | The identifier of the document to expand. |
| `sourceRetriever` | [AgenticRetrieveSourceRetriever](shapes-1.md#agenticretrievesourceretriever) | no |  | The source retriever associated with the document. |

### AgenticRetrieveGeneratedResponse

- Kind: structure
- The generated response synthesized from retrieved results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `answer` | string | yes |  | The generated answer text. |
| `citations` | list<[AgenticRetrieveCitation](shapes-1.md#agenticretrievecitation)> | no |  | Citations mapping spans of the answer to supporting results. |

### AgenticRetrieveGuardrailWarning

- Kind: structure
- A warning generated by a guardrail during agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique identifier of the guardrail. |
| `version` | string | yes |  | The version of the guardrail. |
| `action` | [GuardrailAction](shapes-1.md#guardrailaction) | yes |  | The action taken by the guardrail. |
| `message` | string | no |  | A message describing the guardrail evaluation result. |

### AgenticRetrieveInstructionConfiguration

- Kind: structure
- The retrieval instruction, identified by its ID and optional version, to apply to this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The identifier of the retrieval instruction. The instruction must exist in the caller's account and its status must be ACTIVE. |
| `version` | string | no | length 1..9; pattern `^(DRAFT\|[1-9][0-9]{0,8})$` | The version of the retrieval instruction to apply: a version number, or DRAFT for the instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent. |

### AgenticRetrieveMemoryConfiguration

- Kind: structure
- Specifies an AgentCore Memory resource and how this retrieval uses it. Set sessionBinding to restore and continue a session. Set retrievalConfigs to let the agent retrieve from long-term memory. You must specify at least one of the two.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryId` | string | yes | length 12..111; pattern `^[a-zA-Z][a-zA-Z0-9\-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource to use. The resource must exist in your account and be in the ACTIVE state. |
| `sessionBinding` | [AgenticRetrieveMemorySessionBinding](shapes-1.md#agenticretrievememorysessionbinding) | no |  | The short-term memory session whose history is restored for this retrieval. To persist the agent-generated answer to the session, omit persistenceMode or set it to DEFAULT. To leave the session unchanged, set persistenceMode to NONE. Supply session history through the existing messages parameter or through short-term memory, but not both. |
| `retrievalConfigs` | list<[AgenticRetrieveMemoryRetrievalConfig](shapes-1.md#agenticretrievememoryretrievalconfig)> | no |  | Specifies the long-term memory configuration the agent can retrieve from. The agent decides whether to retrieve and composes its own query. This field currently accepts at most one entry. |
| `persistenceMode` | [AgenticRetrieveMemoryPersistenceMode](shapes-1.md#agenticretrievememorypersistencemode) | no |  | Specifies whether the agent-generated answer is written back to the given short-term memory session, and applies only when sessionBinding is set. Valid values:<br>- `DEFAULT` (default) – Specifies that the question and the agent-generated answer are persisted to the session as a single event. This value requires generateResponse to be true.<br>- `NONE` – Specifies that the session is left unchanged. |

### AgenticRetrieveMemoryMetadataFilter

- Kind: structure
- A metadata filter expression, in the form accepted by the AgentCore Memory RetrieveMemoryRecords operation. The expression has a left operand that names the metadata key, an operator, and a right operand. For the EXISTS and NOT_EXISTS operators, omit the right operand.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `left` | [AgenticRetrieveMemoryMetadataFilterLeft](shapes-1.md#agenticretrievememorymetadatafilterleft) | yes |  | The metadata key that the expression evaluates. |
| `operator` | [AgenticRetrieveMemoryMetadataFilterOperator](shapes-1.md#agenticretrievememorymetadatafilteroperator) | yes |  | The relationship that the metadata key and value must have for a memory record to match. |
| `right` | [AgenticRetrieveMemoryMetadataFilterRight](shapes-1.md#agenticretrievememorymetadatafilterright) | no |  | The value that the expression compares the metadata key against. Supply this value for every operator except EXISTS and NOT_EXISTS. |

### AgenticRetrieveMemoryMetadataFilterLeft

- Kind: union
- The left operand of a metadata filter expression. Set exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataKey` | string | no | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | The metadata key to filter on. |

### AgenticRetrieveMemoryMetadataFilterOperator

- Kind: enum
- Specifies the relationship that a metadata key and value must have for a memory record to match a filter expression.

| Value | Description |
|---|---|
| `EQUALS_TO` | The EQUALS_TO operator matches memory records whose metadata value equals the supplied value. |
| `EXISTS` | The EXISTS operator matches memory records that carry the metadata key, whatever its value. This operator takes no right operand. |
| `NOT_EXISTS` | The NOT_EXISTS operator matches memory records that do not carry the metadata key. This operator takes no right operand. |
| `BEFORE` | The BEFORE operator matches memory records whose timestamp metadata value falls before the supplied value. |
| `AFTER` | The AFTER operator matches memory records whose timestamp metadata value falls after the supplied value. |
| `CONTAINS` | The CONTAINS operator matches memory records whose metadata value contains the supplied value. |
| `GREATER_THAN` | The GREATER_THAN operator matches memory records whose numeric metadata value is greater than the supplied value. |
| `GREATER_THAN_OR_EQUALS` | The GREATER_THAN_OR_EQUALS operator matches memory records whose numeric metadata value is greater than or equal to the supplied value. |
| `LESS_THAN` | The LESS_THAN operator matches memory records whose numeric metadata value is less than the supplied value. |
| `LESS_THAN_OR_EQUALS` | The LESS_THAN_OR_EQUALS operator matches memory records whose numeric metadata value is less than or equal to the supplied value. |

### AgenticRetrieveMemoryMetadataFilterRight

- Kind: union
- The right operand of a metadata filter expression. Set exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataValue` | [AgenticRetrieveMemoryMetadataValue](shapes-1.md#agenticretrievememorymetadatavalue) | no |  | The value to compare the metadata key against. |

### AgenticRetrieveMemoryMetadataValue

- Kind: union
- A metadata value that a filter expression compares against. Set exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length 1..256; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | A string value. |
| `numberValue` | double | no |  | A numeric value. |
| `stringListValue` | list<string> | no |  | A list of string values. |
| `dateTimeValue` | timestamp | no |  | A timestamp value in ISO 8601 UTC format. |

### AgenticRetrieveMemoryPersistenceMode

- Kind: enum
- Specifies whether the agent-generated answer is written back to a short-term memory session.

| Value | Description |
|---|---|
| `DEFAULT` | Specifies that the question and the agent-generated answer are persisted to the session. This is the default when persistenceMode is omitted. |
| `NONE` | Specifies that the session is left unchanged. |

### AgenticRetrieveMemoryRetrievalConfig

- Kind: structure
- The long-term memory namespace that the agent might retrieve memory records from, and the filters applied to that retrieval. You must specify either namespace or namespacePath.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9\-_/*]*(?::[a-zA-Z0-9\-_/*]+)*[a-zA-Z0-9\-_/*]*$` | The namespace prefix to filter memory records by. The agent retrieves memory records in namespaces that start with the provided prefix. You must specify either namespace or namespacePath. |
| `namespacePath` | string | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9\-_/*]*(?::[a-zA-Z0-9\-_/*]+)*[a-zA-Z0-9\-_/*]*$` | The parent namespace to use for hierarchical retrievals. The agent retrieves all memory records whose namespace falls under the same parent hierarchy. You must specify either namespace or namespacePath. |
| `strategyId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The extraction strategy ID that restricts retrieval to memory records produced by a single strategy. Omit this parameter to retrieve records from every strategy on the memory resource. |
| `metadataFilters` | list<[AgenticRetrieveMemoryMetadataFilter](shapes-1.md#agenticretrievememorymetadatafilter)> | no |  | The metadata filter expressions that restrict retrieval to matching memory records. You can specify a maximum of 5 expressions. |

### AgenticRetrieveMemoryRetrieveDetails

- Kind: structure
- A long-term memory retrieval that the agent chose to perform. The record reports the query and the namespace. The corresponding Retrieval step reports the results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputQuery` | [AgenticRetrieveMessageContent](shapes-1.md#agenticretrievemessagecontent) | yes | sensitive | The query that the agent composed. |
| `memoryId` | string | yes |  | The identifier of the AgentCore Memory resource retrieved from. |
| `namespace` | string | no |  | The namespace prefix retrieved from, as supplied in the request. This field is present when the request specified namespace. |
| `namespacePath` | string | no |  | The parent namespace retrieved from hierarchically, as supplied in the request. This field is present when the request specified namespacePath. |
| `strategyId` | string | no |  | The extraction strategy that restricted retrieval, if the request specified one. |

### AgenticRetrieveMemorySessionBinding

- Kind: structure
- The short-term memory session that this retrieval reads from and writes to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actorId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_/]*(?::[a-zA-Z0-9\-_/]+)*[a-zA-Z0-9\-_/]*$` | The identifier of the end user or agent that the session belongs to. This identifier scopes session history so that one actor's history is never returned for another. You are responsible for sending the correct actor value. |
| `sessionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The identifier of the session to restore and continue. You are responsible for sending the correct session value. |

### AgenticRetrieveMessage

- Kind: structure
- A message in the agentic retrieval conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | [AgenticRetrieveMessageContent](shapes-1.md#agenticretrievemessagecontent) | yes | sensitive | The content of the message. |
| `role` | [ConversationRole](shapes-1.md#conversationrole) | yes |  | The role of the message sender (e.g., user or assistant). |

### AgenticRetrieveMessageContent

- Kind: structure
- The content of an agentic retrieval message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text content of the message. |

### AgenticRetrievePolicyConfiguration

- Kind: structure
- Policy configuration for agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockGuardrailConfiguration` | [AgenticRetrieveBedrockGuardrailConfiguration](shapes-1.md#agenticretrievebedrockguardrailconfiguration) | no |  | Configuration for Bedrock guardrails to apply during retrieval. |

### AgenticRetrieveRerankingConfiguration

- Kind: structure
- Configuration for the reranking model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AgenticRetrieveRerankingConfigurationType](shapes-1.md#agenticretrievererankingconfigurationtype) | yes |  | The type of reranking configuration. |
| `bedrockRerankingConfiguration` | [AgenticRetrieveBedrockRerankingConfiguration](shapes-1.md#agenticretrievebedrockrerankingconfiguration) | no |  | The Bedrock reranking model configuration. |

### AgenticRetrieveRerankingConfigurationType

- Kind: enum
- The type of reranking configuration.

| Value | Description |
|---|---|
| `BEDROCK_RERANKING_MODEL` |  |

### AgenticRetrieveRerankingModelType

- Kind: enum
- The type of reranking model.

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |
| `NONE` |  |

### AgenticRetrieveResponseEvent

- Kind: structure
- A chunk of the generated answer text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The generated text chunk. |

### AgenticRetrieveSourceMetadata

- Kind: structure
- Metadata about a retrieval source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no |  | The identifier of the retrieval source. |
| `retrievalType` | [AgenticRetrieveType](shapes-1.md#agenticretrievetype) | no |  | The type of retrieval source. |

### AgenticRetrieveSourceRetriever

- Kind: structure
- A source retriever that produced retrieval results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | The unique identifier of the source retriever. |

### AgenticRetrieveStatus

- Kind: enum
- The status of an agentic retrieval step.

| Value | Description |
|---|---|
| `IN_PROGRESS` | The step is currently in progress. |
| `SUCCEEDED` | The step completed successfully. |
| `FAILED` | The step failed. |

### AgenticRetrieveStep

- Kind: enum
- The step in the agentic retrieval process.

| Value | Description |
|---|---|
| `Planning` | The planning phase of retrieval. |
| `Retrieval` | The retrieval phase where data is fetched. |
| `SpeculativeRetrieval` | A speculative retrieval phase for optimization. |
| `FullDocumentExpansion` | The full document expansion phase. |
| `SessionHistoryLoad` | The phase that restores prior session history from AgentCore Memory short-term memory, before the agent begins work. |
| `CodeExecution` | The phase that runs agent-generated code in an isolated sandbox. The code can read documents retrieved earlier in the same request. |

### AgenticRetrieveType

- Kind: enum
- The type of retrieval source.

| Value | Description |
|---|---|
| `BedrockKnowledgeBase` | A Bedrock knowledge base retrieval source. |
| `BedrockAgentCoreMemory` | An AgentCore Memory resource. Long-term memory retrievals report under the Retrieval step with this source type. |

### AgenticRetrieveWarning

- Kind: union
- A warning generated during agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | [AgenticRetrieveWarningMessage](shapes-1.md#agenticretrievewarningmessage) | no |  | A general warning message. |
| `guardrail` | [AgenticRetrieveGuardrailWarning](shapes-1.md#agenticretrieveguardrailwarning) | no |  | A warning from a guardrail evaluation. |

### AgenticRetrieveWarningMessage

- Kind: structure
- A general warning message from agentic retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The warning message text. |

### AnalyzePromptEvent

- Kind: structure
- An event in which the prompt was analyzed in preparation for optimization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the analysis of the prompt. |

### ApiParameter

- Kind: structure
- Information about a parameter to provide to the API request.<br>This data type is used in the following API operations:<br>- [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the parameter. |
| `type` | string | no |  | The data type for the parameter. |
| `value` | string | no |  | The value of the parameter. |

### AttributeType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `NUMBER` |  |
| `BOOLEAN` |  |
| `STRING_LIST` |  |

### AudioSegment

- Kind: structure
- Contains information about an audio segment retrieved from a knowledge base, including its location and transcription.<br>This data type is used in the following API operations:<br>- [Retrieve response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html#API_agent-runtime_Retrieve_ResponseSyntax) – in the `audio` field

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1.. | The S3 URI where this specific audio segment is stored in the multimodal storage destination. |
| `transcription` | string | no |  | The text transcription of the audio segment content. |

### BadGatewayException

- Kind: structure (error, server, HTTP 502)
- There was an issue with a dependency due to a server issue. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |
| `resourceName` | string | no | pattern `^[\s\S]*$` | The name of the dependency that caused the issue, such as Amazon Bedrock, Lambda, or STS. |

### BedrockFoundationModelConfiguration

- Kind: structure
- Configuration for a Bedrock foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelConfiguration` | [BedrockFoundationModelModelConfiguration](shapes-1.md#bedrockfoundationmodelmodelconfiguration) | yes |  | The model configuration containing the model ARN. |

### BedrockFoundationModelModelConfiguration

- Kind: structure
- Model configuration for a Bedrock foundation model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN of the Bedrock foundation model. |

### BedrockRerankingConfiguration

- Kind: structure
- Contains configurations for an Amazon Bedrock reranker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfResults` | integer | no | range 1..1000 | The number of results to return after reranking. |
| `modelConfiguration` | [BedrockRerankingModelConfiguration](shapes-1.md#bedrockrerankingmodelconfiguration) | yes |  | Contains configurations for a reranker model. |

### BedrockRerankingModelConfiguration

- Kind: structure
- Contains configurations for a reranker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The ARN of the reranker model. |
| `additionalModelRequestFields` | map<string, document> | no |  | A JSON object whose keys are request fields for the model and whose values are values for those fields. |

### ByteContentDoc

- Kind: structure
- This property contains the document to chat with, along with its attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..1024; sensitive | The file name of the document contained in the wrapper object. |
| `contentType` | string | yes | pattern `[a-z]{1,20}/.{1,20}` | The MIME type of the document contained in the wrapper object. |
| `data` | blob | yes | length 1..10485760; sensitive | The byte value of the file to upload, encoded as a Base-64 string. |

### ByteContentFile

- Kind: structure
- The property contains the file to chat with, along with its attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mediaType` | string | yes |  | The MIME type of data contained in the file used for chat. |
| `data` | blob | yes | length 1..10485760; sensitive | The raw bytes of the file to attach. The maximum size of all files that is attached is 10MB. You can attach a maximum of 5 files. |

### Caller

- Kind: union
- Details about a caller.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentAliasArn` | string | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The caller's agent alias ARN. |

### CodeInterpreterInvocationInput

- Kind: structure
- Contains information about the code interpreter being invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The code for the code interpreter to use. |
| `files` | list<string> | no |  | Files that are uploaded for code interpreter to use. |

### ConfirmationState

- Kind: enum

| Value | Description |
|---|---|
| `CONFIRM` |  |
| `DENY` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict performing an operation. Resolve the conflict and retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ContentBlock

- Kind: union
- A content block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The block's text. |

### ConversationRole

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `assistant` |  |

### CreationMode

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `OVERRIDDEN` |  |

### CustomControlMethod

- Kind: enum

| Value | Description |
|---|---|
| `RETURN_CONTROL` |  |

### CustomOrchestrationTrace

- Kind: structure
- The trace behavior for the custom orchestration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | length 2..16 | The unique identifier of the trace. |
| `event` | [CustomOrchestrationTraceEvent](shapes-1.md#customorchestrationtraceevent) | no | sensitive | The event details used with the custom orchestration. |

### CustomOrchestrationTraceEvent

- Kind: structure
- The event in the custom orchestration sequence. Events are the responses which the custom orchestration Lambda function sends as response to the agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text that prompted the event at this step. |

### DependencyFailedException

- Kind: structure (error, client, HTTP 424)
- There was an issue with a dependency. Check the resource configurations and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |
| `resourceName` | string | no | pattern `^[\s\S]*$` | The name of the dependency that caused the issue, such as Amazon Bedrock, Lambda, or STS. |

### DocumentAcl

- Kind: structure
- The access control list for a document, containing allow and deny membership lists. Each list specifies conditions that determine which users and groups are granted or denied access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowList` | [DocumentAclMembership](shapes-1.md#documentaclmembership) | no |  | The list of principals allowed access to the document. |
| `denyList` | [DocumentAclMembership](shapes-1.md#documentaclmembership) | no |  | The list of principals denied access to the document. |

### DocumentAclCondition

- Kind: structure
- A condition within a document access control list (ACL) membership, specifying users and groups that are evaluated together.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditionOperator` | [DocumentAclMemberRelation](shapes-1.md#documentaclmemberrelation) | no |  | The logical operator for combining users and groups within this condition. Valid values: `AND` – Both a user match and a group match are required. `OR` – Either a user match or a group match is sufficient. |
| `users` | list<[DocumentAclUser](shapes-1.md#documentacluser)> | no | length ..3000 | The list of user entries in this condition. |
| `groups` | list<[DocumentAclGroup](shapes-1.md#documentaclgroup)> | no | length ..3000 | The list of group entries in this condition. |

### DocumentAclGroup

- Kind: structure
- A group entry within a document access control list (ACL) condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the group. |
| `type` | [DocumentAclMembershipType](shapes-1.md#documentaclmembershiptype) | yes |  | The membership type indicating the scope of the group entry. |

### DocumentAclMemberRelation

- Kind: enum
- The logical relation for combining access control list (ACL) membership conditions.

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### DocumentAclMembership

- Kind: structure
- The membership entry for a document access control list (ACL), containing conditions and their logical relation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memberRelation` | [DocumentAclMemberRelation](shapes-1.md#documentaclmemberrelation) | no |  | The logical relation between conditions. Valid values: `AND` – All conditions must match. `OR` – At least one condition must match. |
| `conditions` | list<[DocumentAclCondition](shapes-1.md#documentaclcondition)> | no | length ..100 | The list of conditions that determine membership. |

### DocumentAclMembershipType

- Kind: enum
- The scope type for a document access control list (ACL) membership condition. Valid values: `KNOWLEDGE_BASE` – The entry applies at the knowledge base level. `DATA_SOURCE` – The entry applies at the data source level.

| Value | Description |
|---|---|
| `KNOWLEDGE_BASE` |  |
| `DATA_SOURCE` |  |

### DocumentAclUser

- Kind: structure
- A user entry within a document access control list (ACL) condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the user. |
| `type` | [DocumentAclMembershipType](shapes-1.md#documentaclmembershiptype) | yes |  | The membership type indicating the scope of the user entry. |

### DocumentOutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `RAW` |  |
| `EXTRACTED` |  |

### ExecutionType

- Kind: enum

| Value | Description |
|---|---|
| `LAMBDA` |  |
| `RETURN_CONTROL` |  |

### ExternalSourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `BYTE_CONTENT` |  |

### FieldForReranking

- Kind: structure
- Contains information for a metadata field to include in or exclude from consideration when reranking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | yes | length 1..2000 | The name of a metadata field to include in or exclude from consideration when reranking. |

### FileSourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `BYTE_CONTENT` |  |

### FileUseCase

- Kind: enum

| Value | Description |
|---|---|
| `CODE_INTERPRETER` |  |
| `CHAT` |  |

### FilterAttribute

- Kind: structure
- Specifies the name that the metadata attribute must match and the value to which to compare the value of the metadata attribute. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html).<br>This data type is used in the following API operations:<br>- [RetrieveAndGenerate request](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrieveAndGenerate.html#API_agent-runtime_RetrieveAndGenerate_RequestSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..100 | The name that the metadata attribute must match. |
| `value` | document | yes |  | The value to which to compare the value of the metadata attribute. |

### FlowCompletionEvent

- Kind: structure
- Contains information about why a flow completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `completionReason` | [FlowCompletionReason](shapes-1.md#flowcompletionreason) | yes |  | The reason that the flow completed. |

### FlowCompletionReason

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `INPUT_REQUIRED` |  |

### FlowControlNodeType

- Kind: enum

| Value | Description |
|---|---|
| `Iterator` |  |
| `Loop` |  |

### FlowErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `VALIDATION` |  |
| `INTERNAL_SERVER` |  |
| `NODE_EXECUTION_FAILED` |  |

### FlowExecutionContent

- Kind: union
- Contains the content of an flow execution input or output field.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The document content of the field, which can contain text or structured data. |

### FlowExecutionError

- Kind: structure
- Contains information about an error that occurred during an flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | no | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node in the flow where the error occurred (if applicable). |
| `error` | [FlowExecutionErrorType](shapes-1.md#flowexecutionerrortype) | no |  | The error code for the type of error that occurred. |
| `message` | string | no |  | A descriptive message that provides details about the error. |

### FlowExecutionErrorType

- Kind: enum

| Value | Description |
|---|---|
| `ExecutionTimedOut` |  |

### FlowExecutionEventType

- Kind: enum

| Value | Description |
|---|---|
| `Node` |  |
| `Flow` |  |

### FlowExecutionInputEvent

- Kind: structure
- Contains information about the inputs provided to the flow at the start of a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that receives the inputs. |
| `timestamp` | timestamp | yes |  | The timestamp when the inputs are provided. |
| `fields` | list<[FlowInputField](shapes-1.md#flowinputfield)> | yes | length 1..5 | A list of input fields provided to the flow. |

### FlowExecutionOutputEvent

- Kind: structure
- Contains information about the outputs produced by the flow during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that produces the outputs. |
| `timestamp` | timestamp | yes |  | The timestamp when the outputs are produced. |
| `fields` | list<[FlowOutputField](shapes-1.md#flowoutputfield)> | yes | length 1..5 | A list of output fields produced by the flow. |

### FlowExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Running` |  |
| `Succeeded` |  |
| `Failed` |  |
| `TimedOut` |  |
| `Aborted` |  |

### FlowExecutionSummary

- Kind: structure
- Contains summary information about a flow execution, including its status, timestamps, and identifiers.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The Amazon Resource Name (ARN) that uniquely identifies the flow execution. |
| `flowAliasIdentifier` | string | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the execution. |
| `flowIdentifier` | string | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the flow used for the execution. |
| `status` | [FlowExecutionStatus](shapes-1.md#flowexecutionstatus) | yes |  | The current status of the flow execution.<br>Flow executions time out after 24 hours. |
| `createdAt` | timestamp | yes |  | The timestamp when the flow execution was created. |
| `endedAt` | timestamp | no |  | The timestamp when the flow execution ended. This field is only populated when the execution has completed, failed, timed out, or been aborted. |

### FlowFailureEvent

- Kind: structure
- Contains information about a failure that occurred at the flow level during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | timestamp | yes |  | The timestamp when the failure occurred. |
| `errorCode` | [FlowErrorCode](shapes-1.md#flowerrorcode) | yes |  | The error code that identifies the type of failure that occurred. |
| `errorMessage` | string | yes |  | A descriptive message that provides details about the failure. |

### FlowInput

- Kind: structure
- Contains information about an input into the prompt flow and where to send it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the flow input node that begins the prompt flow. |
| `nodeOutputName` | string | no | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the output from the flow input node that begins the prompt flow. |
| `content` | [FlowInputContent](shapes-1.md#flowinputcontent) | yes | sensitive | Contains information about an input into the prompt flow. |
| `nodeInputName` | string | no | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the input from the flow input node. |

### FlowInputContent

- Kind: union
- Contains information about an input into the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The input to send to the prompt flow input node. |

### FlowInputField

- Kind: structure
- Represents an input field provided to a flow during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the input field as defined in the flow's input schema. |
| `content` | [FlowExecutionContent](shapes-1.md#flowexecutioncontent) | yes | sensitive | The content of the input field, which can contain text or structured data. |

### FlowMultiTurnInputContent

- Kind: union
- The content structure containing input information for multi-turn flow interactions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The requested additional input to send back to the multi-turn flow node. |

### FlowNodeIODataType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `Number` |  |
| `Boolean` |  |
| `Object` |  |
| `Array` |  |

### FlowNodeInputCategory

- Kind: enum

| Value | Description |
|---|---|
| `LoopCondition` |  |
| `ReturnValueToLoopStart` |  |
| `ExitLoop` |  |

### FlowOutputContent

- Kind: union
- Contains information about the content in an output from prompt flow invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The content in the output. |

### FlowOutputField

- Kind: structure
- Represents an output field produced by a flow during a flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the output field as defined in the flow's output schema. |
| `content` | [FlowExecutionContent](shapes-1.md#flowexecutioncontent) | yes | sensitive | The content of the output field, which can contain text or structured data. |

### FlowTraceCondition

- Kind: structure
- Contains information about a condition that was satisfied. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditionName` | string | yes |  | The name of the condition. |

### FlowTraceConditionNodeResultEvent

- Kind: structure
- Contains information about an output from a condition node. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the condition node. |
| `timestamp` | timestamp | yes |  | The date and time that the trace was returned. |
| `satisfiedConditions` | list<[FlowTraceCondition](shapes-1.md#flowtracecondition)> | yes | length 1..5 | An array of objects containing information about the conditions that were satisfied. |

### FlowTraceNodeActionEvent

- Kind: structure
- Contains information about an action (operation) called by a node in an Amazon Bedrock flow. The service generates action events for calls made by prompt nodes, agent nodes, and Amazon Web Services Lambda nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that called the operation. |
| `timestamp` | timestamp | yes |  | The date and time that the operation was called. |
| `requestId` | string | yes |  | The ID of the request that the node made to the operation. |
| `serviceName` | string | yes |  | The name of the service that the node called. |
| `operationName` | string | yes |  | The name of the operation that the node called. |
| `operationRequest` | document | no |  | The request payload sent to the downstream service. |
| `operationResponse` | document | no |  | The response payload received from the downstream service. |

### FlowTraceNodeInputContent

- Kind: union
- Contains the content of the node input. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The content of the node input. |

### FlowTraceNodeInputEvent

- Kind: structure
- Contains information about the input into a node. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that received the input. |
| `timestamp` | timestamp | yes |  | The date and time that the trace was returned. |
| `fields` | list<[FlowTraceNodeInputField](shapes-1.md#flowtracenodeinputfield)> | yes | length 1..5 | An array of objects containing information about each field in the input. |

### FlowTraceNodeInputExecutionChainItem

- Kind: structure
- Represents an item in the execution chain for flow trace node input tracking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node in the execution chain. |
| `index` | integer | no |  | The index position of this item in the execution chain. |
| `type` | [FlowControlNodeType](shapes-1.md#flowcontrolnodetype) | yes |  | The type of execution chain item. Supported values are Iterator and Loop. |

### FlowTraceNodeInputField

- Kind: structure
- Contains information about a field in the input into a node. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeInputName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node input. |
| `content` | [FlowTraceNodeInputContent](shapes-1.md#flowtracenodeinputcontent) | yes | sensitive | The content of the node input. |
| `source` | [FlowTraceNodeInputSource](shapes-1.md#flowtracenodeinputsource) | no | sensitive | The source node that provides input data to this field. |
| `type` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | no |  | The data type of the input field for compatibility validation. |
| `category` | [FlowNodeInputCategory](shapes-1.md#flownodeinputcategory) | no |  | The category of the input field. |
| `executionChain` | list<[FlowTraceNodeInputExecutionChainItem](shapes-1.md#flowtracenodeinputexecutionchainitem)> | no | sensitive | The execution path through nested nodes like iterators and loops. |

### FlowTraceNodeInputSource

- Kind: structure
- Represents the source of input data for a flow trace node field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the source node that provides the input data. |
| `outputFieldName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the output field from the source node. |
| `expression` | string | yes | length 1..64; sensitive | The expression used to extract data from the source. |

### FlowTraceNodeOutputContent

- Kind: union
- Contains the content of the node output. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | document | no |  | The content of the node output. |

### FlowTraceNodeOutputEvent

- Kind: structure
- Contains information about the output from a node. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node that yielded the output. |
| `timestamp` | timestamp | yes |  | The date and time that the trace was returned. |
| `fields` | list<[FlowTraceNodeOutputField](shapes-1.md#flowtracenodeoutputfield)> | yes | length 1..2 | An array of objects containing information about each field in the output. |

### FlowTraceNodeOutputField

- Kind: structure
- Contains information about a field in the output from a node. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeOutputName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the node output. |
| `content` | [FlowTraceNodeOutputContent](shapes-1.md#flowtracenodeoutputcontent) | yes |  | The content of the node output. |
| `next` | list<[FlowTraceNodeOutputNext](shapes-1.md#flowtracenodeoutputnext)> | no |  | The next node that receives output data from this field. |
| `type` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | no |  | The data type of the output field for compatibility validation. |

### FlowTraceNodeOutputNext

- Kind: structure
- Represents the next node that receives output data from a flow trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){0,99}$` | The name of the next node that receives the output data. |
| `inputFieldName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the input field in the next node that receives the data. |

### FoundationModelConfigurationType

- Kind: enum
- The type of foundation model configuration.

| Value | Description |
|---|---|
| `BEDROCK_FOUNDATION_MODEL` |  |
| `MANTLE_FOUNDATION_MODEL` |  |

### FoundationModelType

- Kind: enum
- The type of foundation model.

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |

### FunctionInvocationInput

- Kind: structure
- Contains information about the function that the agent predicts should be called.<br>This data type is used in the following API operations:<br>- In the `returnControl` field of the [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroup` | string | yes |  | The action group that the function belongs to. |
| `parameters` | list<[FunctionParameter](shapes-1.md#functionparameter)> | no |  | A list of parameters of the function. |
| `function` | string | no |  | The name of the function. |
| `actionInvocationType` | [ActionInvocationType](shapes-1.md#actioninvocationtype) | no |  | Contains information about the function to invoke, |
| `agentId` | string | no |  | The agent's ID. |
| `collaboratorName` | string | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The collaborator's name. |

### FunctionParameter

- Kind: structure
- Contains information about a parameter of the function.<br>This data type is used in the following API operations:<br>- In the `returnControl` field of the [InvokeAgent response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html#API_agent-runtime_InvokeAgent_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the parameter. |
| `type` | string | no |  | The data type of the parameter. |
| `value` | string | no |  | The value of the parameter. |

### GeneratedQuery

- Kind: structure
- Contains information about a query generated for a natural language query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GeneratedQueryType](shapes-1.md#generatedquerytype) | no |  | The type of transformed query. |
| `sql` | string | no |  | An SQL query that corresponds to the natural language query. |

### GeneratedQueryType

- Kind: enum

| Value | Description |
|---|---|
| `REDSHIFT_SQL` |  |

### GuadrailAction

- Kind: enum

| Value | Description |
|---|---|
| `INTERVENED` |  |
| `NONE` |  |

### GuardrailAction

- Kind: enum

| Value | Description |
|---|---|
| `INTERVENED` |  |
| `NONE` |  |

### GuardrailConfiguration

- Kind: structure
- The configuration details for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | yes | length ..64; pattern `^[a-z0-9]+$` | The unique identifier for the guardrail. |
| `guardrailVersion` | string | yes | length 1..5; pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail. |

### GuardrailConfigurationWithArn

- Kind: structure
- The configuration details for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailIdentifier` | string | yes | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier for the guardrail. |
| `guardrailVersion` | string | yes | length 1..5; pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail. |

### GuardrailContentFilter

- Kind: structure
- Details of the content filter used in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContentFilterType](shapes-1.md#guardrailcontentfiltertype) | no |  | The type of content detected in the filter by the Guardrail. |
| `confidence` | [GuardrailContentFilterConfidence](shapes-1.md#guardrailcontentfilterconfidence) | no |  | The confidence level regarding the content detected in the filter by the Guardrail. |
| `action` | [GuardrailContentPolicyAction](shapes-1.md#guardrailcontentpolicyaction) | no |  | The action placed on the content by the Guardrail filter. |

### GuardrailContentFilterConfidence

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### GuardrailContentFilterType

- Kind: enum

| Value | Description |
|---|---|
| `INSULTS` |  |
| `HATE` |  |
| `SEXUAL` |  |
| `VIOLENCE` |  |
| `MISCONDUCT` |  |
| `PROMPT_ATTACK` |  |

### GuardrailContentPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |

### GuardrailContentPolicyAssessment

- Kind: structure
- The details of the policy assessment in the Guardrails filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[GuardrailContentFilter](shapes-1.md#guardrailcontentfilter)> | no | sensitive | The filter details of the policy assessment used in the Guardrails filter. |

### GuardrailEvent

- Kind: structure
- A guardrail event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [GuadrailAction](shapes-1.md#guadrailaction) | no |  | The guardrail action. |

### GuardrailManagedWordType

- Kind: enum

| Value | Description |
|---|---|
| `PROFANITY` |  |

### GuardrailPiiEntityFilter

- Kind: structure
- The Guardrail filter to identify and remove personally identifiable information (PII).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailPiiEntityType](shapes-1.md#guardrailpiientitytype) | no |  | The type of PII the Guardrail filter has identified and removed. |
| `match` | string | no |  | The match to settings in the Guardrail filter to identify and remove PII. |
| `action` | [GuardrailSensitiveInformationPolicyAction](shapes-1.md#guardrailsensitiveinformationpolicyaction) | no |  | The action of the Guardrail filter to identify and remove PII. |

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

### GuardrailRegexFilter

- Kind: structure
- The details for the regex filter used in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name details for the regex filter used in the Guardrail. |
| `regex` | string | no |  | The regex details for the regex filter used in the Guardrail. |
| `match` | string | no |  | The match details for the regex filter used in the Guardrail. |
| `action` | [GuardrailSensitiveInformationPolicyAction](shapes-1.md#guardrailsensitiveinformationpolicyaction) | no |  | The action details for the regex filter used in the Guardrail. |

### GuardrailSensitiveInformationPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `ANONYMIZED` |  |

### GuardrailSensitiveInformationPolicyAssessment

- Kind: structure
- The details of the sensitive policy assessment used in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `piiEntities` | list<[GuardrailPiiEntityFilter](shapes-1.md#guardrailpiientityfilter)> | no | sensitive | The details of the PII entities used in the sensitive policy assessment for the Guardrail. |
| `regexes` | list<[GuardrailRegexFilter](shapes-1.md#guardrailregexfilter)> | no | sensitive | The details of the regexes used in the sensitive policy assessment for the Guardrail. |

### GuardrailTopic

- Kind: structure
- The details for a specific topic defined in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name details on a specific topic in the Guardrail. |
| `type` | [GuardrailTopicType](shapes-1.md#guardrailtopictype) | no |  | The type details on a specific topic in the Guardrail. |
| `action` | [GuardrailTopicPolicyAction](shapes-1.md#guardrailtopicpolicyaction) | no |  | The action details on a specific topic in the Guardrail. |

### GuardrailTopicPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |

### GuardrailTopicPolicyAssessment

- Kind: structure
- The details of the policy assessment used in the Guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topics` | list<[GuardrailTopic](shapes-1.md#guardrailtopic)> | no | sensitive | The topic details of the policy assessment used in the Guardrail. |

### GuardrailTopicType

- Kind: enum

| Value | Description |
|---|---|
| `DENY` |  |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentRunTimeService` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
