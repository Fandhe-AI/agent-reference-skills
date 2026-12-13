---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json
---

# Agents for Amazon Bedrock Runtime operations (bedrock-agent-runtime)

## Signature / Usage

Operations of `bedrock-agent-runtime` (sdkId `Bedrock Agent Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AgenticRetrieveStream`, built from the `smithy.api#http` trait; no values or body.

```http
POST /agenticRetrieveStream HTTP/1.1
```

## Options / Props

### `AgenticRetrieveStream`

- Retrieves information from one or more knowledge bases using an agentic approach. Agentic retrieval uses a foundation model to intelligently decompose complex queries into sub-queries and iteratively retrieve relevant information from your knowledge bases. This approach improves retrieval accuracy for complex, multi-step questions that a single retrieval pass might not fully address.<br>The operation returns results through a stream that includes retrieval results, trace events for visibility into the process, and a generated response synthesized from the results by default, which can be turned off.
- HTTP: `POST /agenticRetrieveStream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `agentic_retrieve_stream` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:AgenticRetrieveStream`, `bedrock:Retrieve`

Request (`AgenticRetrieveStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `messages` | list<[AgenticRetrieveMessage](shapes-1.md#agenticretrievemessage)> | body | yes | length 1.. | The list of messages for the agentic retrieval conversation. |
| `retrievers` | list<[AgenticRetriever](shapes-3.md#agenticretriever)> | body | yes | length 1.. | The list of retrievers to use for agentic retrieval. |
| `agenticRetrieveConfiguration` | [AgenticRetrieveConfiguration](shapes-2.md#agenticretrieveconfiguration) | body | yes |  | Configuration settings for the agentic retrieval operation. |
| `policyConfiguration` | [AgenticRetrievePolicyConfiguration](shapes-1.md#agenticretrievepolicyconfiguration) | body | no |  | Policy configuration for guardrails and content filtering. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Opaque continuation token for paginated results. |
| `userContext` | [UserContext](shapes-3.md#usercontext) | body | no | sensitive | Contains information about the user making the request. This is used for access control filtering to ensure that retrieval results only include documents the user is authorized to access. |
| `memoryConfiguration` | [AgenticRetrieveMemoryConfiguration](shapes-1.md#agenticretrievememoryconfiguration) | body | no |  | The configuration for using an Amazon Bedrock AgentCore Memory resource with this retrieval. |
| `retrievalInstructionConfiguration` | [AgenticRetrieveInstructionConfiguration](shapes-1.md#agenticretrieveinstructionconfiguration) | body | no |  | A retrieval instruction to apply to this request. |
| `generateResponse` | boolean | body | no | default `true` | Whether to generate a response based on the retrieved results. |

Response (`AgenticRetrieveStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `stream` | [AgenticRetrieveStreamResponseOutput](shapes-3.md#agenticretrievestreamresponseoutput) | payload |  | The output stream containing retrieval results and trace events. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CheckIngestedDocumentAcl`

- Checks whether a user has access to a specific document by verifying against the ingested access control list (ACL) in a knowledge base. Use this operation to validate that document-level access control is working as expected after ingestion. To use this operation, you must have the `bedrock:CheckIngestedDocumentAcl` permission.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/check-ingested-document-acl` (success 200)
- CLI: `aws bedrock-agent-runtime check-ingested-document-acl`
- boto3: `check_ingested_document_acl` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:CheckIngestedDocumentAcl`
- Read-only

Request (`CheckIngestedDocumentAclRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | length 10..2048; pattern `^[0-9a-zA-Z]{10}$\|^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that contains the document. |
| `dataSourceId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the data source that contains the document. |
| `documentId` | string | body | yes | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document to check access for. |
| `userContext` | [UserContext](shapes-3.md#usercontext) | body | yes | sensitive | The context object containing identity information for access control filtering, including user ID and optional group memberships used to evaluate the document access control list (ACL). |

Response (`CheckIngestedDocumentAclResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `hasAccess` | boolean | body |  | Specifies whether the user has access to the document based on the ingested access control list (ACL). Returns `true` if the user is allowed access, and `false` otherwise. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateInvocation`

- Creates a new invocation within a session. An invocation groups the related invocation steps that store the content from a conversation. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).<br>Related APIs<br>- [ListInvocations](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_ListInvocations.html)<br>- [ListSessions](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_ListSessions.html)<br>- [GetSession](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_GetSession.html)
- HTTP: `PUT /sessions/{sessionIdentifier}/invocations/` (success 201)
- CLI: `aws bedrock-agent-runtime create-invocation`
- boto3: `create_invocation` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:CreateInvocation`
- Idempotent

Request (`CreateInvocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `invocationId` | string | body | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the invocation in UUID format. |
| `description` | string | body | no | length 1..200 | A description for the interactions in the invocation. For example, "User asking about weather in Seattle". |
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the associated session for the invocation. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`CreateInvocationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the session associated with the invocation. |
| `invocationId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the invocation. |
| `createdAt` | timestamp | body |  | The timestamp for when the invocation was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateSession`

- Creates a session to temporarily store conversations for generative AI (GenAI) applications built with open-source frameworks such as LangGraph and LlamaIndex. Sessions enable you to save the state of conversations at checkpoints, with the added security and infrastructure of Amazon Web Services. For more information, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).<br>By default, Amazon Bedrock uses Amazon Web Services-managed keys for session encryption, including session metadata, or you can use your own KMS key. For more information, see [Amazon Bedrock session encryption](https://docs.aws.amazon.com/bedrock/latest/userguide/session-encryption.html).<br>Note:<br>You use a session to store state and conversation history for generative AI applications built with open-source frameworks. For Amazon Bedrock Agents, the service automatically manages conversation context and associates them with the agent-specific sessionId you specify in the [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) API operation.<br>Related APIs:<br>- [ListSessions](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_ListSessions.html)<br>- [GetSession](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_GetSession.html)<br>- [EndSession](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_EndSession.html)<br>- [DeleteSession](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_DeleteSession.html)
- HTTP: `PUT /sessions/` (success 201)
- CLI: `aws bedrock-agent-runtime create-session`
- boto3: `create_session` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:CreateSession`, `bedrock:TagResource`
- Idempotent

Request (`CreateSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionMetadata` | map<string, string> | body | no | length 0..50 | A map of key-value pairs containing attributes to be persisted across the session. For example, the user's ID, their language preference, and the type of device they are using. |
| `encryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to use to encrypt the session data. The user or role creating the session must have permission to use the key. For more information, see [Amazon Bedrock session encryption](https://docs.aws.amazon.com/bedrock/latest/userguide/session-encryption.html). |
| `tags` | map<string, string> | body | no | length 1..200 | Specify the key-value pairs for the tags that you want to attach to the session. |

Response (`CreateSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the session. |
| `sessionArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the created session. |
| `sessionStatus` | [SessionStatus](shapes-3.md#sessionstatus) | body |  | The current status of the session. |
| `createdAt` | timestamp | body |  | The timestamp for when the session was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAgentMemory`

- Deletes memory from the specified memory identifier.
- HTTP: `DELETE /agents/{agentId}/agentAliases/{agentAliasId}/memories` (success 202)
- CLI: `aws bedrock-agent-runtime delete-agent-memory`
- boto3: `delete_agent_memory` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:DeleteAgentMemory`
- Idempotent

Request (`DeleteAgentMemoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the agent to which the alias belongs. |
| `agentAliasId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of an alias of an agent. |
| `memoryId` | string | query `memoryId` | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the memory. |
| `sessionId` | string | query `sessionId` | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique session identifier of the memory. |

Response (`DeleteAgentMemoryResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteSession`

- Deletes a session that you ended. You can't delete a session with an `ACTIVE` status. To delete an active session, you must first end it with the [EndSession](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_EndSession.html) API operation. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `DELETE /sessions/{sessionIdentifier}/` (success 200)
- CLI: `aws bedrock-agent-runtime delete-session`
- boto3: `delete_session` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:DeleteSession`
- Idempotent

Request (`DeleteSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the session to be deleted. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`DeleteSessionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `EndSession`

- Ends the session. After you end a session, you can still access its content but you can’t add to it. To delete the session and it's content, you use the DeleteSession API operation. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `PATCH /sessions/{sessionIdentifier}` (success 200)
- CLI: `aws bedrock-agent-runtime end-session`
- boto3: `end_session` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:EndSession`
- Idempotent

Request (`EndSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the session to end. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`EndSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the session you ended. |
| `sessionArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the session you ended. |
| `sessionStatus` | [SessionStatus](shapes-3.md#sessionstatus) | body |  | The current status of the session you ended. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GenerateQuery`

- Generates an SQL query from a natural language query. For more information, see [Generate a query for structured data](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-generate-query.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /generateQuery` (success 200)
- CLI: `aws bedrock-agent-runtime generate-query`
- boto3: `generate_query` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GenerateQuery`, `bedrock:GetKnowledgeBase`
- Read-only

Request (`GenerateQueryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `queryGenerationInput` | [QueryGenerationInput](shapes-2.md#querygenerationinput) | body | yes | sensitive | Specifies information about a natural language query to transform into SQL. |
| `transformationConfiguration` | [TransformationConfiguration](shapes-3.md#transformationconfiguration) | body | yes |  | Specifies configurations for transforming the natural language query into SQL. |

Response (`GenerateQueryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queries` | list<[GeneratedQuery](shapes-1.md#generatedquery)> | body | length 0.. | A list of objects, each of which defines a generated query that can correspond to the natural language queries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgentMemory`

- Gets the sessions stored in the memory of the agent.
- HTTP: `GET /agents/{agentId}/agentAliases/{agentAliasId}/memories` (success 200)
- CLI: `aws bedrock-agent-runtime get-agent-memory`
- boto3: `get_agent_memory` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetAgentMemory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxItems`, items `memoryContents`
- Read-only

Request (`GetAgentMemoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the maxItems value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `maxItems` | integer | query `maxItems` | no | range 1..1000 | The maximum number of items to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `agentId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the agent to which the alias belongs. |
| `agentAliasId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of an alias of an agent. |
| `memoryType` | [MemoryType](shapes-2.md#memorytype) | query `memoryType` | yes |  | The type of memory. |
| `memoryId` | string | query `memoryId` | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the memory. |

Response (`GetAgentMemoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the maxItems value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |
| `memoryContents` | list<[Memory](shapes-2.md#memory)> | body |  | Contains details of the sessions stored in the memory |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDocumentContent`

- Retrieves the content of an ingested document from a knowledge base, or of an image embedded in the document. Returns a pre-signed URL for downloading the content. Use this operation to display the source of a `Retrieve` result.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/{documentId}/content` (success 200)
- CLI: `aws bedrock-agent-runtime get-document-content`
- boto3: `get_document_content` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetDocumentContent`, `bedrock:Retrieve`
- Read-only

Request (`GetDocumentContentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | length 10..2048; pattern `^[0-9a-zA-Z]{10}$\|^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that contains the document. |
| `dataSourceId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the data source that contains the document. |
| `documentId` | string | uri | yes | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document to retrieve content for. |
| `mediaId` | string | body | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier (in UUID format) of an image embedded in the specified document. Set this parameter to the `_media_id` value in the metadata of the corresponding `Retrieve` result. If you specify this parameter, the response contains a pre-signed URL for the image instead of the document, and you must omit `outputFormat` or set it to `RAW`. |
| `outputFormat` | [DocumentOutputFormat](shapes-1.md#documentoutputformat) | body | no |  | The output format for the content. You can specify one of the following values:<br>RAW<br>Returns the original document, or the selected image if you specify `mediaId`.<br>EXTRACTED<br>Returns parsed document text as JSON.<br>If you omit this parameter, the default is `RAW`. You can't use `EXTRACTED` with `mediaId`. |
| `userContext` | [UserContext](shapes-3.md#usercontext) | body | no | sensitive | Contains information about the user making the request. This is used for access control filtering to ensure that results only include documents the user is authorized to access. |

Response (`GetDocumentContentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mimeType` | string | body |  | The MIME type of the returned content. For `RAW` format, this is the original file type (for example, `application/pdf`), or the image type (for example, `image/png`) if you specify `mediaId`. For `EXTRACTED` format, this is always `application/json`. |
| `presignedUrl` | string | body | sensitive | A pre-signed URL for downloading the document content, or the selected image if you specify `mediaId`. The URL expires after 5 minutes. |
| `documentContentLength` | long | body |  | The size, in bytes, of the content available at the pre-signed URL. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetExecutionFlowSnapshot`

- Retrieves the flow definition snapshot used for a flow execution. The snapshot represents the flow metadata and definition as it existed at the time the execution was started. Note that even if the flow is edited after an execution starts, the snapshot connected to the execution remains unchanged.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.
- HTTP: `GET /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/flowsnapshot` (success 200)
- CLI: `aws bedrock-agent-runtime get-execution-flow-snapshot`
- boto3: `get_execution_flow_snapshot` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetExecutionFlowSnapshot`
- Read-only

Request (`GetExecutionFlowSnapshotRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowAliasIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the flow execution. |
| `executionIdentifier` | string | uri | yes | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The unique identifier of the flow execution. |

Response (`GetExecutionFlowSnapshotResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowIdentifier` | string | body | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowAliasIdentifier` | string | body | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the flow execution. |
| `flowVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the flow used for the flow execution. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the IAM service role that's used by the flow execution. |
| `definition` | string | body |  | The flow definition used for the flow execution, including the nodes, connections, and configuration at the time when the execution started.<br>The definition returns as a string that follows the structure of a [FlowDefinition](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_FlowDefinition.html) object. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer managed KMS key that's used to encrypt the flow snapshot. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFlowExecution`

- Retrieves details about a specific flow execution, including its status, start and end times, and any errors that occurred during execution.
- HTTP: `GET /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}` (success 200)
- CLI: `aws bedrock-agent-runtime get-flow-execution`
- boto3: `get_flow_execution` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetFlowExecution`
- Read-only

Request (`GetFlowExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowAliasIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the execution. |
| `executionIdentifier` | string | uri | yes | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The unique identifier of the flow execution to retrieve. |

Response (`GetFlowExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | body | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The Amazon Resource Name (ARN) that uniquely identifies the flow execution. |
| `status` | [FlowExecutionStatus](shapes-1.md#flowexecutionstatus) | body |  | The current status of the flow execution.<br>Flow executions time out after 24 hours. |
| `startedAt` | timestamp | body |  | The timestamp when the flow execution started. |
| `endedAt` | timestamp | body |  | The timestamp when the flow execution ended. This field is only populated when the execution has completed, failed, timed out, or been aborted. |
| `errors` | list<[FlowExecutionError](shapes-1.md#flowexecutionerror)> | body |  | A list of errors that occurred during the flow execution. Each error includes an error code, message, and the node where the error occurred, if applicable. |
| `flowAliasIdentifier` | string | body | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the execution. |
| `flowIdentifier` | string | body | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the flow used for the execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIngestedDocumentAcl`

- Retrieves the ingested access control list (ACL) for a specific document in a knowledge base. Use this operation to inspect the allow and deny lists that were ingested for a document to troubleshoot access control issues. To use this operation, you must have the `bedrock:GetIngestedDocumentAcl` permission.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/get-ingested-document-acl` (success 200)
- CLI: `aws bedrock-agent-runtime get-ingested-document-acl`
- boto3: `get_ingested_document_acl` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetIngestedDocumentAcl`
- Read-only

Request (`GetIngestedDocumentAclRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | length 10..2048; pattern `^[0-9a-zA-Z]{10}$\|^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that contains the document. |
| `dataSourceId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the data source that contains the document. |
| `documentId` | string | body | yes | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document to retrieve the ingested access control list (ACL) for. |

Response (`GetIngestedDocumentAclResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentAcl` | [DocumentAcl](shapes-1.md#documentacl) | body | sensitive | The ingested document access control list (ACL) containing allow and deny membership information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetInvocationStep`

- Retrieves the details of a specific invocation step within an invocation in a session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `POST /sessions/{sessionIdentifier}/invocationSteps/{invocationStepId}` (success 200)
- CLI: `aws bedrock-agent-runtime get-invocation-step`
- boto3: `get_invocation_step` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetInvocationStep`
- Read-only

Request (`GetInvocationStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `invocationIdentifier` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the invocation in UUID format. |
| `invocationStepId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (in UUID format) for the specific invocation step to retrieve. |
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the invocation step's associated session. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`GetInvocationStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationStep` | [InvocationStep](shapes-3.md#invocationstep) | body |  | The complete details of the requested invocation step. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetSession`

- Retrieves details about a specific session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `GET /sessions/{sessionIdentifier}/` (success 200)
- CLI: `aws bedrock-agent-runtime get-session`
- boto3: `get_session` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:GetSession`
- Read-only

Request (`GetSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | A unique identifier for the session to retrieve. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`GetSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the session in UUID format. |
| `sessionArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the session. |
| `sessionStatus` | [SessionStatus](shapes-3.md#sessionstatus) | body |  | The current status of the session. |
| `createdAt` | timestamp | body |  | The timestamp for when the session was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp for when the session was last modified. |
| `sessionMetadata` | map<string, string> | body | length 0..50 | A map of key-value pairs containing attributes persisted across the session. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the Key Management Service key used to encrypt the session data. For more information, see [Amazon Bedrock session encryption](https://docs.aws.amazon.com/bedrock/latest/userguide/session-encryption.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `InvokeAgent`

- Note:<br>Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).<br>Note:<br>Sends a prompt for the agent to process and respond to. Note the following fields for the request:<br>- To continue the same conversation with an agent, use the same `sessionId` value in the request.<br>- To activate trace enablement, turn `enableTrace` to `true`. Trace enablement helps you follow the agent's reasoning process that led it to the information it processed, the actions it took, and the final result it yielded. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-events).<br>- End a conversation by setting `endSession` to `true`.<br>- In the `sessionState` object, you can include attributes for the session or prompt or, if you configured an action group to return control, results from invocation of the action group.<br>The response contains both chunk and trace attributes.<br>The final response is returned in the `bytes` field of the `chunk` object. The `InvokeAgent` returns one chunk for the entire interaction.<br>- The `attribution` object contains citations for parts of the response.<br>- If you set `enableTrace` to `true` in the request, you can trace the agent's steps and reasoning process that led it to the response.<br>- If the action predicted was configured to return control, the response returns parameters for the action, elicited from the user, in the `returnControl` field.<br>- Errors are also surfaced in the response.
- HTTP: `POST /agents/{agentId}/agentAliases/{agentAliasId}/sessions/{sessionId}/text` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `invoke_agent` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:InvokeAgent`

Request (`InvokeAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionState` | [SessionState](shapes-3.md#sessionstate) | body | no |  | Contains parameters that specify various attributes of the session. For more information, see [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html).<br>Note:<br>If you include `returnControlInvocationResults` in the `sessionState` field, the `inputText` field will be ignored. |
| `agentId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier of the agent to use. |
| `agentAliasId` | string | uri | yes | length ..10; pattern `^[0-9a-zA-Z]+$` | The alias of the agent to use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session. Use the same value across requests to continue the same conversation. |
| `endSession` | boolean | body | no |  | Specifies whether to end the session with the agent or not. |
| `enableTrace` | boolean | body | no |  | Specifies whether to turn on the trace or not to track the agent's reasoning process. For more information, see [Trace enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-test.html#trace-events). |
| `inputText` | string | body | no | length ..25000000; sensitive | The prompt text to send the agent.<br>Note:<br>If you include `returnControlInvocationResults` in the `sessionState` field, the `inputText` field will be ignored. |
| `memoryId` | string | body | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the agent memory. |
| `bedrockModelConfigurations` | [BedrockModelConfigurations](shapes-2.md#bedrockmodelconfigurations) | body | no |  | Model performance settings for the request. |
| `streamingConfigurations` | [StreamingConfigurations](shapes-3.md#streamingconfigurations) | body | no |  | Specifies the configurations for streaming.<br>Note:<br>To use agent streaming, you need permissions to perform the `bedrock:InvokeModelWithResponseStream` action. |
| `promptCreationConfigurations` | [PromptCreationConfigurations](shapes-2.md#promptcreationconfigurations) | body | no |  | Specifies parameters that control how the service populates the agent prompt for an `InvokeAgent` request. You can control which aspects of previous invocations in the same agent session the service uses to populate the agent prompt. This gives you more granular control over the contextual history that is used to process the current request. |
| `sourceArn` | string | header `x-amz-source-arn` | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent/[0-9a-zA-Z]{10}$` | The ARN of the resource making the request. |

Response (`InvokeAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `completion` | [ResponseStream](shapes-3.md#responsestream) | payload |  | The agent's response to the user prompt. |
| `contentType` | string | header `x-amzn-bedrock-agent-content-type` |  | The MIME type of the input data in the request. The default value is `application/json`. |
| `sessionId` | string | header `x-amz-bedrock-agent-session-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session with the agent. |
| `memoryId` | string | header `x-amz-bedrock-agent-memory-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the agent memory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ModelNotReadyException`](shapes-2.md#modelnotreadyexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `InvokeFlow`

- Invokes an alias of a flow to run the inputs that you specify and return the output of each node as a stream. If there's an error, the error is returned. For more information, see [Test a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-test.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).<br>Note:<br>The CLI doesn't support streaming operations in Amazon Bedrock, including `InvokeFlow`.
- HTTP: `POST /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `invoke_flow` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:InvokeFlow`

Request (`InvokeFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowAliasIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias. |
| `inputs` | list<[FlowInput](shapes-1.md#flowinput)> | body | yes | length 1..1 | A list of objects, each containing information about an input into the flow. |
| `enableTrace` | boolean | body | no |  | Specifies whether to return the trace for the flow or not. Traces track inputs and outputs for nodes in the flow. For more information, see [Track each step in your prompt flow by viewing its trace in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-trace.html). |
| `modelPerformanceConfiguration` | [ModelPerformanceConfiguration](shapes-2.md#modelperformanceconfiguration) | body | no |  | Model performance settings for the request. |
| `executionId` | string | body | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier for the current flow execution. If you don't provide a value, Amazon Bedrock creates the identifier for you. |

Response (`InvokeFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responseStream` | [FlowResponseStream](shapes-3.md#flowresponsestream) | payload |  | The output of the flow, returned as a stream. If there's an error, the error is returned. |
| `executionId` | string | header `x-amz-bedrock-flow-execution-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier for the current flow execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `InvokeInlineAgent`

- Invokes an inline Amazon Bedrock agent using the configurations you provide with the request.<br>- Specify the following fields for security purposes.<br>- (Optional) `customerEncryptionKeyArn` – The Amazon Resource Name (ARN) of a KMS key to encrypt the creation of the agent.<br>- (Optional) `idleSessionTTLinSeconds` – Specify the number of seconds for which the agent should maintain session information. After this time expires, the subsequent `InvokeInlineAgent` request begins a new session.<br>- To override the default prompt behavior for agent orchestration and to use advanced prompts, include a `promptOverrideConfiguration` object. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html).<br>- The agent instructions will not be honored if your agent has only one knowledge base, uses default prompts, has no action group, and user input is disabled.<br>Note:
- HTTP: `POST /agents/{sessionId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `invoke_inline_agent` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:InvokeInlineAgent`

Request (`InvokeInlineAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the Amazon Web Services KMS key to use to encrypt your inline agent. |
| `foundationModel` | string | body | yes | length 1..2048; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+))$\|(^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{1,20}):(\|[0-9]{12}):inference-profile/[a-zA-Z0-9-:.]+)$` | The [model identifier (ID)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) of the model to use for orchestration by the inline agent. For example, `meta.llama3-1-70b-instruct-v1:0`. |
| `instruction` | string | body | yes | length 40..; sensitive | The instructions that tell the inline agent what it should do and how it should interact with users. |
| `idleSessionTTLInSeconds` | integer | body | no | range 60..3600 | The number of seconds for which the inline agent should maintain session information. After this time expires, the subsequent `InvokeInlineAgent` request begins a new session.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and the data provided before the timeout is deleted. |
| `actionGroups` | list<[AgentActionGroup](shapes-3.md#agentactiongroup)> | body | no |  | A list of action groups with each action group defining the action the inline agent needs to carry out. |
| `knowledgeBases` | list<[KnowledgeBase](shapes-3.md#knowledgebase)> | body | no |  | Contains information of the knowledge bases to associate with. |
| `guardrailConfiguration` | [GuardrailConfigurationWithArn](shapes-1.md#guardrailconfigurationwitharn) | body | no |  | The [guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) to assign to the inline agent. |
| `promptOverrideConfiguration` | [PromptOverrideConfiguration](shapes-2.md#promptoverrideconfiguration) | body | no | sensitive | Configurations for advanced prompts used to override the default prompts to enhance the accuracy of the inline agent. |
| `agentCollaboration` | [AgentCollaboration](shapes-1.md#agentcollaboration) | body | no |  | Defines how the inline collaborator agent handles information across multiple collaborator agents to coordinate a final response. The inline collaborator agent can also be the supervisor. |
| `collaboratorConfigurations` | list<[CollaboratorConfiguration](shapes-2.md#collaboratorconfiguration)> | body | no |  | Settings for an inline agent collaborator called with [InvokeInlineAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeInlineAgent.html). |
| `agentName` | string | body | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The name for the agent. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session. Use the same value across requests to continue the same conversation. |
| `endSession` | boolean | body | no |  | Specifies whether to end the session with the inline agent or not. |
| `enableTrace` | boolean | body | no |  | Specifies whether to turn on the trace or not to track the agent's reasoning process. For more information, see [Using trace](https://docs.aws.amazon.com/bedrock/latest/userguide/trace-events.html). |
| `inputText` | string | body | no | length ..25000000; sensitive | The prompt text to send to the agent.<br>Note:<br>If you include `returnControlInvocationResults` in the `sessionState` field, the `inputText` field will be ignored. |
| `streamingConfigurations` | [StreamingConfigurations](shapes-3.md#streamingconfigurations) | body | no |  | Specifies the configurations for streaming.<br>Note:<br>To use agent streaming, you need permissions to perform the `bedrock:InvokeModelWithResponseStream` action. |
| `promptCreationConfigurations` | [PromptCreationConfigurations](shapes-2.md#promptcreationconfigurations) | body | no |  | Specifies parameters that control how the service populates the agent prompt for an `InvokeInlineAgent` request. You can control which aspects of previous invocations in the same agent session the service uses to populate the agent prompt. This gives you more granular control over the contextual history that is used to process the current request. |
| `inlineSessionState` | [InlineSessionState](shapes-3.md#inlinesessionstate) | body | no |  | Parameters that specify the various attributes of a sessions. You can include attributes for the session or prompt or, if you configured an action group to return control, results from invocation of the action group. For more information, see [Control session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html).<br>Note:<br>If you include `returnControlInvocationResults` in the `sessionState` field, the `inputText` field will be ignored. |
| `collaborators` | list<[Collaborator](shapes-3.md#collaborator)> | body | no |  | List of collaborator inline agents. |
| `bedrockModelConfigurations` | [InlineBedrockModelConfigurations](shapes-2.md#inlinebedrockmodelconfigurations) | body | no |  | Model settings for the request. |
| `orchestrationType` | [OrchestrationType](shapes-2.md#orchestrationtype) | body | no |  | Specifies the type of orchestration strategy for the agent. This is set to DEFAULT orchestration type, by default. |
| `customOrchestration` | [CustomOrchestration](shapes-2.md#customorchestration) | body | no |  | Contains details of the custom orchestration configured for the agent. |

Response (`InvokeInlineAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `completion` | [InlineAgentResponseStream](shapes-3.md#inlineagentresponsestream) | payload |  | The inline agent's response to the user prompt. |
| `contentType` | string | header `x-amzn-bedrock-agent-content-type` |  | The MIME type of the input data in the request. The default value is application/json. |
| `sessionId` | string | header `x-amz-bedrock-agent-session-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session with the agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFlowExecutionEvents`

- Lists events that occurred during a flow execution. Events provide detailed information about the execution progress, including node inputs and outputs, flow inputs and outputs, condition results, and failure events.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.
- HTTP: `GET /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/events` (success 200)
- CLI: `aws bedrock-agent-runtime list-flow-execution-events`
- boto3: `list_flow_execution_events` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:ListFlowExecutionEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `flowExecutionEvents`
- Read-only

Request (`ListFlowExecutionEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowAliasIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the execution. |
| `executionIdentifier` | string | uri | yes | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The unique identifier of the flow execution. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of events to return in a single response. If more events exist than the specified maxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next set of results. This value is returned in the response if more results are available. |
| `eventType` | [FlowExecutionEventType](shapes-1.md#flowexecutioneventtype) | query `eventType` | yes |  | The type of events to retrieve. Specify `Node` for node-level events or `Flow` for flow-level events. |

Response (`ListFlowExecutionEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowExecutionEvents` | list<[FlowExecutionEvent](shapes-3.md#flowexecutionevent)> | body | length ..10 | A list of events that occurred during the flow execution. Events can include node inputs and outputs, flow inputs and outputs, condition results, and failure events. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next set of results. This value is returned if more results are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFlowExecutions`

- Lists all executions of a flow. Results can be paginated and include summary information about each execution, such as status, start and end times, and the execution's Amazon Resource Name (ARN).<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.
- HTTP: `GET /flows/{flowIdentifier}/executions` (success 200)
- CLI: `aws bedrock-agent-runtime list-flow-executions`
- boto3: `list_flow_executions` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:ListFlowExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `flowExecutionSummaries`
- Read-only

Request (`ListFlowExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow to list executions for. |
| `flowAliasIdentifier` | string | query `flowAliasIdentifier` | no | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias to list executions for. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of flow executions to return in a single response. If more executions exist than the specified `maxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next set of results. This value is returned in the response if more results are available. |

Response (`ListFlowExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowExecutionSummaries` | list<[FlowExecutionSummary](shapes-1.md#flowexecutionsummary)> | body | length ..10 | A list of flow execution summaries. Each summary includes the execution ARN, flow identifier, flow alias identifier, flow version, status, and timestamps. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next set of results. This value is returned if more results are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListInvocationSteps`

- Lists all invocation steps associated with a session and optionally, an invocation within the session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `POST /sessions/{sessionIdentifier}/invocationSteps/` (success 200)
- CLI: `aws bedrock-agent-runtime list-invocation-steps`
- boto3: `list_invocation_steps` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:ListInvocations`, `bedrock:ListInvocationSteps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `invocationStepSummaries`
- Read-only

Request (`ListInvocationStepsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `invocationIdentifier` | string | body | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (in UUID format) for the invocation to list invocation steps for. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; default `10` | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the session associated with the invocation steps. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`ListInvocationStepsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationStepSummaries` | list<[InvocationStepSummary](shapes-2.md#invocationstepsummary)> | body |  | A list of summaries for each invocation step associated with a session and if you specified it, an invocation within the session. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListInvocations`

- Lists all invocations associated with a specific session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `POST /sessions/{sessionIdentifier}/invocations/` (success 200)
- CLI: `aws bedrock-agent-runtime list-invocations`
- boto3: `list_invocations` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:ListInvocations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `invocationSummaries`
- Read-only

Request (`ListInvocationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; default `10` | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the session to list invocations for. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`ListInvocationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationSummaries` | list<[InvocationSummary](shapes-2.md#invocationsummary)> | body |  | A list of invocation summaries associated with the session. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListSessions`

- Lists all sessions in your Amazon Web Services account. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `POST /sessions/` (success 200)
- CLI: `aws bedrock-agent-runtime list-sessions`
- boto3: `list_sessions` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:ListSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sessionSummaries`
- Read-only

Request (`ListSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000; default `10` | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionSummaries` | list<[SessionSummary](shapes-3.md#sessionsummary)> | body |  | A list of summaries for each session in your Amazon Web Services account. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- List all the tags for the resource you specify.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent-runtime list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-zA-Z0-9-]+:[0-9]{12}:(session)/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$)` | The Amazon Resource Name (ARN) of the resource for which to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..200 | The key-value pairs for the tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `OptimizePrompt`

- Optimizes a prompt for the task that you specify. For more information, see [Optimize a prompt](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-optimize.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /optimize-prompt` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `optimize_prompt` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:OptimizePrompt`

Request (`OptimizePromptRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `input` | [InputPrompt](shapes-3.md#inputprompt) | body | yes |  | Contains the prompt to optimize. |
| `targetModelId` | string | body | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:provisioned-model/[a-z0-9]{12})))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|(([0-9a-zA-Z][_-]?)+)$` | The unique identifier of the model that you want to optimize the prompt for. |

Response (`OptimizePromptResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optimizedPrompt` | [OptimizedPromptStream](shapes-3.md#optimizedpromptstream) | payload |  | The prompt after being optimized for the task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutInvocationStep`

- Add an invocation step to an invocation in a session. An invocation step stores fine-grained state checkpoints, including text and images, for each interaction. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).<br>Related APIs:<br>- [GetInvocationStep](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_GetInvocationStep.html)<br>- [ListInvocationSteps](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_ListInvocationSteps.html)<br>- [ListInvocations](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_ListInvocations.html)<br>- [ListSessions](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_ListInvocations.html)
- HTTP: `PUT /sessions/{sessionIdentifier}/invocationSteps/` (success 201)
- CLI: `aws bedrock-agent-runtime put-invocation-step`
- boto3: `put_invocation_step` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:PutInvocationStep`
- Idempotent

Request (`PutInvocationStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier for the session to add the invocation step to. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |
| `invocationIdentifier` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (in UUID format) of the invocation to add the invocation step to. |
| `invocationStepTime` | timestamp | body | yes |  | The timestamp for when the invocation step occurred. |
| `payload` | [InvocationStepPayload](shapes-3.md#invocationsteppayload) | body | yes |  | The payload for the invocation step, including text and images for the interaction. |
| `invocationStepId` | string | body | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the invocation step in UUID format. |

Response (`PutInvocationStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationStepId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the invocation step in UUID format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `Rerank`

- Reranks the relevance of sources based on queries. For more information, see [Improve the relevance of query responses with a reranker model](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank.html).
- HTTP: `POST /rerank` (success 200)
- CLI: `aws bedrock-agent-runtime rerank`
- boto3: `rerank` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:Rerank`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `results`

Request (`RerankRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `queries` | list<[RerankQuery](shapes-2.md#rerankquery)> | body | yes | length 1..1; sensitive | An array of objects, each of which contains information about a query to submit to the reranker model. |
| `sources` | list<[RerankSource](shapes-2.md#reranksource)> | body | yes | length 1..1000; sensitive | An array of objects, each of which contains information about the sources to rerank. |
| `rerankingConfiguration` | [RerankingConfiguration](shapes-2.md#rerankingconfiguration) | body | yes |  | Contains configurations for reranking. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results was greater than could fit in a response, a token is returned in the `nextToken` field. You can enter that token in this field to return the next batch of results. |

Response (`RerankResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[RerankResult](shapes-2.md#rerankresult)> | body |  | An array of objects, each of which contains information about the results of reranking. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than can fit in the response, use this token in the `nextToken` field when making another request to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `Retrieve`

- Queries a knowledge base and retrieves information from it.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/retrieve` (success 200)
- CLI: `aws bedrock-agent-runtime retrieve`
- boto3: `retrieve` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:Retrieve`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `retrievalResults`
- Read-only

Request (`RetrieveRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | length 10..2048; pattern `^[0-9a-zA-Z]{10}$\|^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to query. |
| `retrievalQuery` | [KnowledgeBaseQuery](shapes-2.md#knowledgebasequery) | body | yes | sensitive | Contains the query to send the knowledge base. |
| `retrievalConfiguration` | [KnowledgeBaseRetrievalConfiguration](shapes-3.md#knowledgebaseretrievalconfiguration) | body | no |  | Contains configurations for the knowledge base query and retrieval process. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | body | no |  | Guardrail settings. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If there are more results than can fit in the response, the response returns a `nextToken`. Use this token in the `nextToken` field of another request to retrieve the next batch of results. |
| `userContext` | [UserContext](shapes-3.md#usercontext) | body | no | sensitive | Contains information about the user making the request. This is used for access control filtering to ensure that retrieval results only include documents the user is authorized to access. |

Response (`RetrieveResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalResults` | list<[KnowledgeBaseRetrievalResult](shapes-3.md#knowledgebaseretrievalresult)> | body | sensitive | A list of results from querying the knowledge base. |
| `guardrailAction` | [GuadrailAction](shapes-1.md#guadrailaction) | body |  | Specifies if there is a guardrail intervention in the response. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If there are more results than can fit in the response, the response returns a `nextToken`. Use this token in the `nextToken` field of another request to retrieve the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `RetrieveAndGenerate`

- Queries a knowledge base and generates responses based on the retrieved results and using the specified foundation model or [inference profile](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html). The response only cites sources that are relevant to the query.<br>Note:<br>This API cannot be used with managed knowledge bases. Use [AgenticRetrieveStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_AgenticRetrieveStream.html) or [Retrieve](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html) with managed knowledge bases.
- HTTP: `POST /retrieveAndGenerate` (success 200)
- CLI: `aws bedrock-agent-runtime retrieve-and-generate`
- boto3: `retrieve_and_generate` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:RetrieveAndGenerate`

Request (`RetrieveAndGenerateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionId` | string | body | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session. When you first make a `RetrieveAndGenerate` request, Amazon Bedrock automatically generates this value. You must reuse this value for all subsequent requests in the same conversational session. This value allows Amazon Bedrock to maintain context and knowledge from previous interactions. You can't explicitly set the `sessionId` yourself. |
| `input` | [RetrieveAndGenerateInput](shapes-3.md#retrieveandgenerateinput) | body | yes | sensitive | Contains the query to be made to the knowledge base. |
| `retrieveAndGenerateConfiguration` | [RetrieveAndGenerateConfiguration](shapes-3.md#retrieveandgenerateconfiguration) | body | no |  | Contains configurations for the knowledge base query and retrieval process. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |
| `sessionConfiguration` | [RetrieveAndGenerateSessionConfiguration](shapes-3.md#retrieveandgeneratesessionconfiguration) | body | no |  | Contains details about the session with the knowledge base. |
| `userContext` | [UserContext](shapes-3.md#usercontext) | body | no | sensitive | Contains information about the user making the request. This is used for access control filtering to ensure that retrieval results only include documents the user is authorized to access. |

Response (`RetrieveAndGenerateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session. When you first make a `RetrieveAndGenerate` request, Amazon Bedrock automatically generates this value. You must reuse this value for all subsequent requests in the same conversational session. This value allows Amazon Bedrock to maintain context and knowledge from previous interactions. You can't explicitly set the `sessionId` yourself. |
| `output` | [RetrieveAndGenerateOutput](shapes-3.md#retrieveandgenerateoutput) | body | sensitive | Contains the response generated from querying the knowledge base. |
| `citations` | list<[Citation](shapes-3.md#citation)> | body |  | A list of segments of the generated response that are based on sources in the knowledge base, alongside information about the sources. |
| `guardrailAction` | [GuadrailAction](shapes-1.md#guadrailaction) | body |  | Specifies if there is a guardrail intervention in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `RetrieveAndGenerateStream`

- Queries a knowledge base and generates responses based on the retrieved results, with output in streaming format.<br>Note:<br>This API cannot be used with managed knowledge bases. Use [AgenticRetrieveStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_AgenticRetrieveStream.html) or [Retrieve](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html) with managed knowledge bases.<br>Note:<br>The CLI doesn't support streaming operations in Amazon Bedrock, including `InvokeModelWithResponseStream`.<br>This operation requires permission for the `bedrock:RetrieveAndGenerate` action.
- HTTP: `POST /retrieveAndGenerateStream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `retrieve_and_generate_stream` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:RetrieveAndGenerate`

Request (`RetrieveAndGenerateStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionId` | string | body | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The unique identifier of the session. When you first make a `RetrieveAndGenerate` request, Amazon Bedrock automatically generates this value. You must reuse this value for all subsequent requests in the same conversational session. This value allows Amazon Bedrock to maintain context and knowledge from previous interactions. You can't explicitly set the `sessionId` yourself. |
| `input` | [RetrieveAndGenerateInput](shapes-3.md#retrieveandgenerateinput) | body | yes | sensitive | Contains the query to be made to the knowledge base. |
| `retrieveAndGenerateConfiguration` | [RetrieveAndGenerateConfiguration](shapes-3.md#retrieveandgenerateconfiguration) | body | no |  | Contains configurations for the knowledge base query and retrieval process. For more information, see [Query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html). |
| `sessionConfiguration` | [RetrieveAndGenerateSessionConfiguration](shapes-3.md#retrieveandgeneratesessionconfiguration) | body | no |  | Contains details about the session with the knowledge base. |
| `userContext` | [UserContext](shapes-3.md#usercontext) | body | no | sensitive | Contains information about the user making the request. This is used for access control filtering to ensure that retrieval results only include documents the user is authorized to access. |

Response (`RetrieveAndGenerateStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `stream` | [RetrieveAndGenerateStreamResponseOutput](shapes-3.md#retrieveandgeneratestreamresponseoutput) | payload |  | A stream of events from the model. |
| `sessionId` | string | header `x-amzn-bedrock-knowledge-base-session-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The session ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartFlowExecution`

- Starts an execution of an Amazon Bedrock flow. Unlike flows that run until completion or time out after five minutes, flow executions let you run flows asynchronously for longer durations. Flow executions also yield control so that your application can perform other tasks.<br>This operation returns an Amazon Resource Name (ARN) that you can use to track and manage your flow execution.<br>Note:<br>Flow executions is in preview release for Amazon Bedrock and is subject to change.
- HTTP: `POST /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions` (success 200)
- CLI: `aws bedrock-agent-runtime start-flow-execution`
- boto3: `start_flow_execution` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:StartFlowExecution`

Request (`StartFlowExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow to execute. |
| `flowAliasIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias to use for the flow execution. |
| `flowExecutionName` | string | body | no | length ..36; pattern `^[a-zA-Z0-9-]{1,36}$` | The unique name for the flow execution. If you don't provide one, a system-generated name is used. |
| `inputs` | list<[FlowInput](shapes-1.md#flowinput)> | body | yes | length 1..1 | The input data required for the flow execution. This must match the input schema defined in the flow. |
| `modelPerformanceConfiguration` | [ModelPerformanceConfiguration](shapes-2.md#modelperformanceconfiguration) | body | no |  | The performance settings for the foundation model used in the flow execution. |

Response (`StartFlowExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | body | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The Amazon Resource Name (ARN) that uniquely identifies the flow execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopFlowExecution`

- Stops an Amazon Bedrock flow's execution. This operation prevents further processing of the flow and changes the execution status to `Aborted`.
- HTTP: `POST /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/stop` (success 200)
- CLI: `aws bedrock-agent-runtime stop-flow-execution`
- boto3: `stop_flow_execution` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:StopFlowExecution`

Request (`StopFlowExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `flowAliasIdentifier` | string | uri | yes | length ..2048; pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the flow alias used for the execution. |
| `executionIdentifier` | string | uri | yes | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The unique identifier of the flow execution to stop. |

Response (`StopFlowExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | body | length ..2048; pattern `^[a-zA-Z0-9-]{1,36}$\|^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10}/execution/[a-zA-Z0-9-]{1,36})$` | The Amazon Resource Name (ARN) that uniquely identifies the flow execution that was stopped. |
| `status` | [FlowExecutionStatus](shapes-1.md#flowexecutionstatus) | body |  | The updated status of the flow execution after the stop request. This will typically be ABORTED if the execution was successfully stopped. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `TagResource`

- Associate tags with a resource. For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent-runtime tag-resource`
- boto3: `tag_resource` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-zA-Z0-9-]+:[0-9]{12}:(session)/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$)` | The Amazon Resource Name (ARN) of the resource to tag. |
| `tags` | map<string, string> | body | yes | length 1..200 | An object containing key-value pairs that define the tags to attach to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Remove tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent-runtime untag-resource`
- boto3: `untag_resource` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `(^arn:aws(-[^:]+)?:bedrock:[a-zA-Z0-9-]+:[0-9]{12}:(session)/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$)` | The Amazon Resource Name (ARN) of the resource from which to remove tags. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | A list of keys of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateSession`

- Updates the metadata or encryption settings of a session. For more information about sessions, see [Store and retrieve conversation history and context with Amazon Bedrock sessions](https://docs.aws.amazon.com/bedrock/latest/userguide/sessions.html).
- HTTP: `PUT /sessions/{sessionIdentifier}/` (success 200)
- CLI: `aws bedrock-agent-runtime update-session`
- boto3: `update_session` (client `bedrock-agent-runtime`)
- IAM actions: `bedrock:UpdateSession`
- Idempotent

Request (`UpdateSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionMetadata` | map<string, string> | body | no | length 0..50 | A map of key-value pairs containing attributes to be persisted across the session. For example the user's ID, their language preference, and the type of device they are using. |
| `sessionIdentifier` | string | uri | yes | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The unique identifier of the session to modify. You can specify either the session's `sessionId` or its Amazon Resource Name (ARN). |

Response (`UpdateSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the session you updated. |
| `sessionArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]+:[0-9]{12}:session/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the session that was updated. |
| `sessionStatus` | [SessionStatus](shapes-3.md#sessionstatus) | body |  | The status of the session you updated. |
| `createdAt` | timestamp | body |  | The timestamp for when the session was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp for when the session was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agent-runtime/service/2023-07-26/bedrock-agent-runtime-2023-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `ListTagsForResource`: the entry lists `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource`; the actions table links `bedrock:ListTagsForResource` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListTagsForResource.html, so that action is not shown; kept: `bedrock:CallWithBearerToken` | `TagResource`: the entry lists `bedrock:CallWithBearerToken`, `bedrock:TagResource`; the actions table links `bedrock:TagResource` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_TagResource.html, so that action is not shown; kept: `bedrock:CallWithBearerToken` | `UntagResource`: the entry lists `bedrock:CallWithBearerToken`, `bedrock:UntagResource`; the actions table links `bedrock:UntagResource` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_UntagResource.html, so that action is not shown; kept: `bedrock:CallWithBearerToken`.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bedrock-agent-runtime/2023-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agent-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
