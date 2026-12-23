---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json
---

# Agents for Amazon Bedrock data types (bedrock-agent) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agent`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json#L2470-L2476 (shape `AnyToolChoice`, lines 2470-2476 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagent#AnyToolChoice": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Defines tools, at least one of which must be requested by the model. No text is generated but the results of tool use are sent back to the model to help generate a response. For more information, see <a href=\"https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html\">Use a tool to complete an Amazon Bedrock model response</a>.</p>"
      }
    },
```

## Options / Props

### AccessControlAccess

- Kind: enum
- The access level for an access control entry.

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### AccessControlPrincipalType

- Kind: enum
- The type of principal in an access control entry.

| Value | Description |
|---|---|
| `USER` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request is denied because of missing access permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ActionGroupExecutor

- Kind: union
- Contains details about the Lambda function containing the business logic that is carried out upon invoking the action or the custom control method for handling the information elicited from the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | string | no | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action. |
| `customControl` | [CustomControlMethod](shapes-1.md#customcontrolmethod) | no |  | To return the action group invocation results directly in the `InvokeAgent` response, specify `RETURN_CONTROL`. |

### ActionGroupSignature

- Kind: enum

| Value | Description |
|---|---|
| `AMAZON.UserInput` |  |
| `AMAZON.CodeInterpreter` |  |
| `ANTHROPIC.Computer` |  |
| `ANTHROPIC.Bash` |  |
| `ANTHROPIC.TextEditor` |  |

### ActionGroupState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ActionGroupSummary

- Kind: structure
- Contains details about an action group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionGroupId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the action group. |
| `actionGroupName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the action group. |
| `actionGroupState` | [ActionGroupState](shapes-1.md#actiongroupstate) | yes |  | Specifies whether the action group is available for the agent to invoke or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |
| `description` | string | no | length 1..200 | The description of the action group. |
| `updatedAt` | timestamp | yes |  | The time at which the action group was last updated. |

### AgentAlias

- Kind: structure
- Contains details about an alias of an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentAliasId` | string | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the alias of the agent. |
| `agentAliasName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias of the agent. |
| `agentAliasArn` | string | yes | length ..2048; pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the alias of the agent. |
| `clientToken` | string | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `description` | string | no | length 1..200 | The description of the alias of the agent. |
| `routingConfiguration` | list<[AgentAliasRoutingConfigurationListItem](shapes-1.md#agentaliasroutingconfigurationlistitem)> | yes | length ..1 | Contains details about the routing configuration of the alias. |
| `createdAt` | timestamp | yes |  | The time at which the alias of the agent was created. |
| `updatedAt` | timestamp | yes |  | The time at which the alias was last updated. |
| `agentAliasHistoryEvents` | list<[AgentAliasHistoryEvent](shapes-1.md#agentaliashistoryevent)> | no | length ..10 | Contains details about the history of the alias. |
| `agentAliasStatus` | [AgentAliasStatus](shapes-1.md#agentaliasstatus) | yes |  | The status of the alias of the agent and whether it is ready for use. The following statuses are possible:<br>- CREATING – The agent alias is being created.<br>- PREPARED – The agent alias is finished being created or updated and is ready to be invoked.<br>- FAILED – The agent alias API operation failed.<br>- UPDATING – The agent alias is being updated.<br>- DELETING – The agent alias is being deleted.<br>- DISSOCIATED - The agent alias has no version associated with it. |
| `failureReasons` | list<string> | no | length ..2048 | Information on the failure of Provisioned Throughput assigned to an agent alias. |
| `aliasInvocationState` | [AliasInvocationState](shapes-1.md#aliasinvocationstate) | no |  | The invocation state for the agent alias. If the agent alias is running, the value is `ACCEPT_INVOCATIONS`. If the agent alias is paused, the value is `REJECT_INVOCATIONS`. Use the `UpdateAgentAlias` operation to change the invocation state. |

### AgentAliasHistoryEvent

- Kind: structure
- Contains details about the history of the alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `routingConfiguration` | list<[AgentAliasRoutingConfigurationListItem](shapes-1.md#agentaliasroutingconfigurationlistitem)> | no | length ..1 | Contains details about the version of the agent with which the alias is associated. |
| `endDate` | timestamp | no |  | The date that the alias stopped being associated to the version in the `routingConfiguration` object |
| `startDate` | timestamp | no |  | The date that the alias began being associated to the version in the `routingConfiguration` object. |

### AgentAliasRoutingConfigurationListItem

- Kind: structure
- Contains details about the routing configuration of the alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent with which the alias is associated. |
| `provisionedThroughput` | string | no | length 1..2048; pattern `^((([0-9a-zA-Z][_-]?){1,63})\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}))$` | Information on the Provisioned Throughput assigned to an agent alias. |

### AgentAliasStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `PREPARED` |  |
| `FAILED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DISSOCIATED` |  |

### AgentAliasSummary

- Kind: structure
- Contains details about an alias of an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentAliasId` | string | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | Contains details about |
| `agentAliasName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `description` | string | no | length 1..200 | The description of the alias. |
| `routingConfiguration` | list<[AgentAliasRoutingConfigurationListItem](shapes-1.md#agentaliasroutingconfigurationlistitem)> | no | length ..1 | Contains details about the version of the agent with which the alias is associated. |
| `agentAliasStatus` | [AgentAliasStatus](shapes-1.md#agentaliasstatus) | yes |  | The status of the alias. |
| `createdAt` | timestamp | yes |  | The time at which the alias of the agent was created. |
| `updatedAt` | timestamp | yes |  | The time at which the alias was last updated. |
| `aliasInvocationState` | [AliasInvocationState](shapes-1.md#aliasinvocationstate) | no |  | The invocation state for the agent alias. If the agent alias is running, the value is `ACCEPT_INVOCATIONS`. If the agent alias is paused, the value is `REJECT_INVOCATIONS`. Use the `UpdateAgentAlias` operation to change the invocation state. |

### AgentCollaboration

- Kind: enum

| Value | Description |
|---|---|
| `SUPERVISOR` |  |
| `SUPERVISOR_ROUTER` |  |
| `DISABLED` |  |

### AgentDescriptor

- Kind: structure
- An agent descriptor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aliasArn` | string | no | length ..2048; pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$` | The agent's alias ARN. |

### AgentFlowNodeConfiguration

- Kind: structure
- Defines an agent node in your flow. You specify the agent to invoke at this point in the flow. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentAliasArn` | string | yes | length ..2048; pattern `^$\|^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:agent-alias/[0-9a-zA-Z]{10}/[0-9a-zA-Z]{10}$`; model default `""` | The Amazon Resource Name (ARN) of the alias of the agent to invoke. |

### AgentKnowledgeBase

- Kind: structure
- Contains details about a knowledge base that is associated with an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent with which the knowledge base is associated. |
| `agentVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent with which the knowledge base is associated. |
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the association between the agent and the knowledge base. |
| `description` | string | yes | length 1..200 | The description of the association between the agent and the knowledge base. |
| `createdAt` | timestamp | yes |  | The time at which the association between the agent and the knowledge base was created. |
| `updatedAt` | timestamp | yes |  | The time at which the association between the agent and the knowledge base was last updated. |
| `knowledgeBaseState` | [KnowledgeBaseState](shapes-1.md#knowledgebasestate) | yes |  | Specifies whether to use the knowledge base or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |

### AgentKnowledgeBaseSummary

- Kind: structure
- Contains details about a knowledge base associated with an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base associated with an agent. |
| `description` | string | no | length 1..200 | The description of the knowledge base associated with an agent. |
| `knowledgeBaseState` | [KnowledgeBaseState](shapes-1.md#knowledgebasestate) | yes |  | Specifies whether the agent uses the knowledge base or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |
| `updatedAt` | timestamp | yes |  | The time at which the knowledge base associated with an agent was last updated. |

### AgentStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `PREPARING` |  |
| `PREPARED` |  |
| `NOT_PREPARED` |  |
| `DELETING` |  |
| `FAILED` |  |
| `VERSIONING` |  |
| `UPDATING` |  |

### AgentSummary

- Kind: structure
- Contains details about an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the agent. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | yes |  | The status of the agent. |
| `description` | string | no | length 1..200 | The description of the agent. |
| `updatedAt` | timestamp | yes |  | The time at which the agent was last updated. |
| `latestAgentVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The latest version of the agent. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | Details about the guardrail associated with the agent. |

### AgentVersionSummary

- Kind: structure
- Contains details about a version of an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentName` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the agent to which the version belongs. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | yes |  | The status of the agent to which the version belongs. |
| `agentVersion` | string | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent. |
| `createdAt` | timestamp | yes |  | The time at which the version was created. |
| `updatedAt` | timestamp | yes |  | The time at which the version was last updated. |
| `description` | string | no | length 1..200 | The description of the version of the agent. |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | no |  | Details about the guardrail associated with the agent. |

### AliasInvocationState

- Kind: enum
- Enum representing the invocation state of an agent alias

| Value | Description |
|---|---|
| `ACCEPT_INVOCATIONS` | Agent is actively processing requests |
| `REJECT_INVOCATIONS` | Agent is paused and will not accept new requests |

### AnyToolChoice

- Kind: structure
- Defines tools, at least one of which must be requested by the model. No text is generated but the results of tool use are sent back to the model to help generate a response. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

(no members)

### AudioConfiguration

- Kind: structure
- Configuration settings for processing audio content in multimodal knowledge bases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `segmentationConfiguration` | [AudioSegmentationConfiguration](shapes-1.md#audiosegmentationconfiguration) | yes |  | Configuration for segmenting audio content during processing. |

### AudioExtractionConfiguration

- Kind: structure
- Configuration for audio extraction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioExtractionStatus` | [EnabledOrDisabledState](shapes-1.md#enabledordisabledstate) | yes |  | Whether audio extraction is enabled or disabled. |

### AudioSegmentationConfiguration

- Kind: structure
- Configuration for segmenting audio content during multimodal knowledge base ingestion. Determines how audio files are divided into chunks for processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fixedLengthDuration` | integer | yes | range 1..30 | The duration in seconds for each audio segment. Audio files will be divided into chunks of this length for processing. |

### AutoToolChoice

- Kind: structure
- Defines tools. The model automatically decides whether to call a tool or to generate text instead. For more information, see [Use a tool to complete an Amazon Bedrock model response](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html).

(no members)

### BedrockFoundationModelContextEnrichmentConfiguration

- Kind: structure
- Context enrichment configuration is used to provide additional context to the RAG application using Amazon Bedrock foundation models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enrichmentStrategyConfiguration` | [EnrichmentStrategyConfiguration](shapes-1.md#enrichmentstrategyconfiguration) | yes |  | The enrichment stategy used to provide additional context. For example, Neptune GraphRAG uses Amazon Bedrock foundation models to perform chunk entity extraction. |
| `modelArn` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The Amazon Resource Name (ARN) of the model used to create vector embeddings for the knowledge base. |

### ByteContentDoc

- Kind: structure
- Contains information about content defined inline in bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mimeType` | string | yes | pattern `[a-z]{1,20}/.{1,20}` | The MIME type of the content. For a list of MIME types, see [Media Types](https://www.iana.org/assignments/media-types/media-types.xhtml). The following MIME types are supported:<br>- text/plain<br>- text/html<br>- text/csv<br>- text/vtt<br>- message/rfc822<br>- application/xhtml+xml<br>- application/pdf<br>- application/msword<br>- application/vnd.ms-word.document.macroenabled.12<br>- application/vnd.ms-word.template.macroenabled.12<br>- application/vnd.ms-excel<br>- application/vnd.ms-excel.addin.macroenabled.12<br>- application/vnd.ms-excel.sheet.macroenabled.12<br>- application/vnd.ms-excel.template.macroenabled.12<br>- application/vnd.ms-excel.sheet.binary.macroenabled.12<br>- application/vnd.ms-spreadsheetml<br>- application/vnd.openxmlformats-officedocument.spreadsheetml.sheet<br>- application/vnd.openxmlformats-officedocument.spreadsheetml.template<br>- application/vnd.openxmlformats-officedocument.wordprocessingml.document<br>- application/vnd.openxmlformats-officedocument.wordprocessingml.template |
| `data` | blob | yes | length 1..5242880; sensitive | The base64-encoded string of the content. |

### CachePointBlock

- Kind: structure
- Indicates where a cache checkpoint is located. All information before this checkpoint is cached to be accessed on subsequent requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CachePointType](shapes-1.md#cachepointtype) | yes |  | Indicates that the CachePointBlock is of the default type |

### CachePointType

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |

### ChunkingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `FIXED_SIZE` |  |
| `NONE` |  |
| `HIERARCHICAL` |  |
| `SEMANTIC` |  |

### CollectorFlowNodeConfiguration

- Kind: structure
- Defines a collector node in your flow. This node takes an iteration of inputs and consolidates them into an array in the output. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

(no members)

### ConcurrencyType

- Kind: enum

| Value | Description |
|---|---|
| `Automatic` |  |
| `Manual` |  |

### ConditionFlowNodeConfiguration

- Kind: structure
- Defines a condition node in your flow. You can specify conditions that determine which node comes next in the flow. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditions` | list<[FlowCondition](shapes-1.md#flowcondition)> | yes | length 1..5 | An array of conditions. Each member contains the name of a condition and an expression that defines the condition. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict performing an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ConfluenceAuthType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `OAUTH2_CLIENT_CREDENTIALS` |  |

### ConfluenceHostType

- Kind: enum

| Value | Description |
|---|---|
| `SAAS` |  |

### ConfluenceSourceConfiguration

- Kind: structure
- The endpoint information to connect to your Confluence data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostUrl` | string | yes | pattern `^https://[A-Za-z0-9][^\s]*$` | The Confluence host URL or instance URL. |
| `hostType` | [ConfluenceHostType](shapes-1.md#confluencehosttype) | yes |  | The supported host type, whether online/cloud or server/on-premises. |
| `authType` | [ConfluenceAuthType](shapes-1.md#confluenceauthtype) | yes |  | The supported authentication type to authenticate and connect to your Confluence instance. |
| `credentialsSecretArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):secretsmanager:[a-z0-9-]{1,20}:([0-9]{12}\|):secret:[a-zA-Z0-9!/_+=.@-]{1,512}$` | The Amazon Resource Name of an Secrets Manager secret that stores your authentication credentials for your Confluence instance URL. For more information on the key-value pairs that must be included in your secret, depending on your authentication type, see [Confluence connection configuration](https://docs.aws.amazon.com/bedrock/latest/userguide/confluence-data-source-connector.html#configuration-confluence-connector). |

### ContentBlock

- Kind: union
- Contains the content for the message you pass to, or receive from a model. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text in the message. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | Creates a cache checkpoint within a message. |

### ContentDataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `S3` |  |

### ContextEnrichmentConfiguration

- Kind: structure
- Context enrichment configuration is used to provide additional context to the RAG application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ContextEnrichmentType](shapes-1.md#contextenrichmenttype) | yes |  | The method used for context enrichment. It must be Amazon Bedrock foundation models. |
| `bedrockFoundationModelConfiguration` | [BedrockFoundationModelContextEnrichmentConfiguration](shapes-1.md#bedrockfoundationmodelcontextenrichmentconfiguration) | no |  | The configuration of the Amazon Bedrock foundation model used for context enrichment. |

### ContextEnrichmentType

- Kind: enum

| Value | Description |
|---|---|
| `BEDROCK_FOUNDATION_MODEL` |  |

### ConversationRole

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `assistant` |  |

### CrawlFilterConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `PATTERN` |  |

### CreationMode

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `OVERRIDDEN` |  |

### CuratedQuery

- Kind: structure
- Contains configurations for a query, each of which defines information about example queries to help the query engine generate appropriate SQL queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `naturalLanguage` | string | yes | length 1..1000 | An example natural language query. |
| `sql` | string | yes | length 1..1000 | The SQL equivalent of the natural language query. |

### CustomControlMethod

- Kind: enum

| Value | Description |
|---|---|
| `RETURN_CONTROL` |  |

### CustomDocumentIdentifier

- Kind: structure
- Contains information about the identifier of the document to ingest into a custom data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..2048 | The identifier of the document to ingest into a custom data source. |

### CustomS3Location

- Kind: structure
- Contains information about the Amazon S3 location of the file containing the content to ingest into a knowledge base connected to a custom data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.{1,1024}$` | The S3 URI of the file containing the content to ingest. |
| `bucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The identifier of the Amazon Web Services account that owns the S3 bucket containing the content to ingest. |

### CustomSourceType

- Kind: enum

| Value | Description |
|---|---|
| `IN_LINE` |  |
| `S3_LOCATION` |  |

### CyclicConnectionFlowValidationDetails

- Kind: structure
- Details about a cyclic connection detected in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection that causes the cycle in the flow. |

### DailySchedule

- Kind: structure
- A daily sync. The run time is system-chosen (off-peak) and not configurable.

(no members)

### DataDeletionPolicy

- Kind: enum

| Value | Description |
|---|---|
| `RETAIN` |  |
| `DELETE` |  |

### DataSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETE_UNSUCCESSFUL` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `FAILED` |  |

### DataSourceSummary

- Kind: structure
- Contains details about a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to which the data source belongs. |
| `dataSourceId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the data source. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes |  | The status of the data source. |
| `description` | string | no | length 1..200 | The description of the data source. |
| `updatedAt` | timestamp | yes |  | The time at which the data source was last updated. |

### DataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `WEB` |  |
| `CONFLUENCE` |  |
| `SALESFORCE` |  |
| `SHAREPOINT` |  |
| `CUSTOM` |  |
| `REDSHIFT_METADATA` |  |
| `MANAGED_KNOWLEDGE_BASE_CONNECTOR` |  |

### DayOfMonth

- Kind: union
- The day of the month on which a monthly sync runs. Specify exactly one of `dayNumber` or `lastDayOfMonth`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayNumber` | integer | no | range 1..28 | A specific day of the month, from 1 to 28. Values are capped at 28, so a monthly sync runs in every month, including February. |
| `lastDayOfMonth` | [LastDayOfMonth](shapes-1.md#lastdayofmonth) | no |  | Set this option to run the monthly sync on the last calendar day of each month. |

### DayOfWeek

- Kind: enum
- The day of the week on which a weekly sync runs. Valid values are the standard English day names, for example, MONDAY or TUESDAY.

| Value | Description |
|---|---|
| `SUNDAY` |  |
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |

### DeletionProtectionConfiguration

- Kind: structure
- Configuration for deletion protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deletionProtectionStatus` | [EnabledOrDisabledState](shapes-1.md#enabledordisabledstate) | yes |  | Enable or disable deletion protection for the connector. |
| `deletionProtectionThreshold` | integer | no | range 0..100; model default `15` | The threshold is the maximum percentage of documents that a sync job can delete from your index. If a sync would delete more than this percentage, the sync skips its delete phase, leaving your indexed documents in place. Not supported for the Custom connector. |

### DocumentAccessControlEntry

- Kind: structure
- An access control entry specifying a principal and their access level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The user identifier. |
| `type` | [AccessControlPrincipalType](shapes-1.md#accesscontrolprincipaltype) | yes |  | The type of principal. |
| `access` | [AccessControlAccess](shapes-1.md#accesscontrolaccess) | yes |  | Whether to allow or deny access. |

### DocumentStatus

- Kind: enum

| Value | Description |
|---|---|
| `INDEXED` |  |
| `PARTIALLY_INDEXED` |  |
| `PENDING` |  |
| `FAILED` |  |
| `METADATA_PARTIALLY_INDEXED` |  |
| `METADATA_UPDATE_FAILED` |  |
| `IGNORED` |  |
| `NOT_FOUND` |  |
| `STARTING` |  |
| `IN_PROGRESS` |  |
| `DELETING` |  |
| `DELETE_IN_PROGRESS` |  |

### DuplicateConditionExpressionFlowValidationDetails

- Kind: structure
- Details about duplicate condition expressions found in a condition node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the duplicate condition expressions. |
| `expression` | string | yes | length 1..64; sensitive | The duplicated condition expression. |

### DuplicateConnectionsFlowValidationDetails

- Kind: structure
- Details about duplicate connections found between two nodes in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the source node where the duplicate connection starts. |
| `target` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the target node where the duplicate connection ends. |

### EmbeddingDataType

- Kind: enum
- Bedrock models embedding data type. Can be either float32 or binary.

| Value | Description |
|---|---|
| `FLOAT32` |  |
| `BINARY` |  |

### EmbeddingModelType

- Kind: enum
- Choose `CUSTOM` to provide your own Bedrock embedding model ARN. Choose `MANAGED` to use a service-managed embedding model. For more information, see [Embedding model options](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-create.html#kb-managed-embedding-models).

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |

### EnabledOrDisabledState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EnrichmentStrategyConfiguration

- Kind: structure
- The strategy used for performing context enrichment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `method` | [EnrichmentStrategyMethod](shapes-1.md#enrichmentstrategymethod) | yes |  | The method used for the context enrichment strategy. |

### EnrichmentStrategyMethod

- Kind: enum

| Value | Description |
|---|---|
| `CHUNK_ENTITY_EXTRACTION` |  |

### FieldForReranking

- Kind: structure
- Specifies a metadata field to include or exclude during the reranking process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | yes | length 1..2000 | The name of the metadata field to include or exclude during reranking. |

### FieldType

- Kind: enum
- The data type of a custom metadata field. Valid values:<br>- `STRING` – The field holds a single string value.<br>- `STRING_LIST` – The field holds a list of string values.

| Value | Description |
|---|---|
| `STRING` |  |
| `STRING_LIST` |  |

### FixedSizeChunkingConfiguration

- Kind: structure
- Configurations for when you choose fixed-size chunking. If you set the `chunkingStrategy` as `NONE`, exclude this field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | yes | range 1..8192 | The maximum number of tokens to include in a chunk. |
| `overlapPercentage` | integer | yes | range 1..99 | The percentage of overlap between adjacent chunks of a data source. |

### FlowAliasConcurrencyConfiguration

- Kind: structure
- Determines how multiple nodes in a flow can run in parallel. Running nodes concurrently can improve your flow's performance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ConcurrencyType](shapes-1.md#concurrencytype) | yes |  | The type of concurrency to use for parallel node execution. Specify one of the following options:<br>- `Automatic` - Amazon Bedrock determines which nodes can be executed in parallel based on the flow definition and its dependencies.<br>- `Manual` - You specify which nodes can be executed in parallel. |
| `maxConcurrency` | integer | no | range 1..100 | The maximum number of nodes that can be executed concurrently in the flow. |

### FlowAliasRoutingConfigurationListItem

- Kind: structure
- Contains information about a version that the alias maps to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowVersion` | string | no | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version that the alias maps to. |

### FlowAliasSummary

- Kind: structure
- Contains information about an alias of a flow.<br>This data type is used in the following API operations:<br>- [ListFlowAliases response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ListFlowAliases.html#API_agent_ListFlowAliases_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `description` | string | no | length 1..200 | A description of the alias. |
| `routingConfiguration` | list<[FlowAliasRoutingConfigurationListItem](shapes-1.md#flowaliasroutingconfigurationlistitem)> | yes | length 1..1 | A list of configurations about the versions that the alias maps to. Currently, you can only specify one. |
| `concurrencyConfiguration` | [FlowAliasConcurrencyConfiguration](shapes-1.md#flowaliasconcurrencyconfiguration) | no |  | The configuration that specifies how nodes in the flow are executed concurrently. |
| `flowId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `id` | string | yes | pattern `^(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias of the flow. |
| `arn` | string | yes | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/(TSTALIASID\|[0-9a-zA-Z]{10})$` | The Amazon Resource Name (ARN) of the alias. |
| `createdAt` | timestamp | yes |  | The time at which the alias was created. |
| `updatedAt` | timestamp | yes |  | The time at which the alias was last updated. |

### FlowCondition

- Kind: structure
- Defines a condition in the condition node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | A name for the condition that you can reference. |
| `expression` | string | no | length 1..64; sensitive | Defines the condition. You must refer to at least one of the inputs in the condition. For more information, expand the Condition node section in [Node types in prompt flows](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-how-it-works.html#flows-nodes). |

### FlowConditionalConnectionConfiguration

- Kind: structure
- The configuration of a connection between a condition node and another node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `condition` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The condition that triggers this connection. For more information about how to write conditions, see the Condition node type in the [Node types](https://docs.aws.amazon.com/bedrock/latest/userguide/node-types.html) topic in the Amazon Bedrock User Guide. |

### FlowConnection

- Kind: structure
- Contains information about a connection between two nodes in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FlowConnectionType](shapes-1.md#flowconnectiontype) | yes |  | Whether the source node that the connection begins from is a condition node (`Conditional`) or not (`Data`). |
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | A name for the connection that you can reference. |
| `source` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The node that the connection starts at. |
| `target` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The node that the connection ends at. |
| `configuration` | [FlowConnectionConfiguration](shapes-1.md#flowconnectionconfiguration) | no |  | The configuration of the connection. |

### FlowConnectionConfiguration

- Kind: union
- The configuration of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | [FlowDataConnectionConfiguration](shapes-1.md#flowdataconnectionconfiguration) | no |  | The configuration of a connection originating from a node that isn't a Condition node. |
| `conditional` | [FlowConditionalConnectionConfiguration](shapes-1.md#flowconditionalconnectionconfiguration) | no |  | The configuration of a connection originating from a Condition node. |

### FlowConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `Data` |  |
| `Conditional` |  |

### FlowDataConnectionConfiguration

- Kind: structure
- The configuration of a connection originating from a node that isn't a Condition node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceOutput` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the output in the source node that the connection begins from. |
| `targetInput` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the input in the target node that the connection ends at. |

### FlowNodeIODataType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `Number` |  |
| `Boolean` |  |
| `Object` |  |
| `Array` |  |

### FlowNodeInput

- Kind: structure
- Contains configurations for an input in an Amazon Bedrock Flows node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | Specifies a name for the input that you can reference. |
| `type` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | yes |  | Specifies the data type of the input. If the input doesn't match this type at runtime, a validation error will be thrown. |
| `expression` | string | yes | length 1..64; sensitive | An expression that formats the input for the node. For an explanation of how to create expressions, see [Expressions in Prompt flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-expressions.html). |
| `category` | [FlowNodeInputCategory](shapes-1.md#flownodeinputcategory) | no |  | Specifies how input data flows between iterations in a DoWhile loop.<br>- `LoopCondition` - Controls whether the loop continues by evaluating condition expressions against the input data. Use this category to define the condition that determines if the loop should continue.<br>- `ReturnValueToLoopStart` - Defines data to pass back to the start of the loop's next iteration. Use this category for variables that you want to update for each loop iteration.<br>- `ExitLoop` - Defines the value that's available once the loop ends. Use this category to expose loop results to nodes outside the loop. |

### FlowNodeInputCategory

- Kind: enum

| Value | Description |
|---|---|
| `LoopCondition` |  |
| `ReturnValueToLoopStart` |  |
| `ExitLoop` |  |

### FlowNodeOutput

- Kind: structure
- Contains configurations for an output from a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | A name for the output that you can reference. |
| `type` | [FlowNodeIODataType](shapes-1.md#flownodeiodatatype) | yes |  | The data type of the output. If the output doesn't match this type at runtime, a validation error will be thrown. |

### FlowNodeType

- Kind: enum

| Value | Description |
|---|---|
| `Input` |  |
| `Output` |  |
| `KnowledgeBase` |  |
| `Condition` |  |
| `Lex` |  |
| `Prompt` |  |
| `LambdaFunction` |  |
| `Storage` |  |
| `Agent` |  |
| `Retrieval` |  |
| `Iterator` |  |
| `Collector` |  |
| `InlineCode` |  |
| `Loop` |  |
| `LoopInput` |  |
| `LoopController` |  |

### FlowStatus

- Kind: enum

| Value | Description |
|---|---|
| `Failed` |  |
| `Prepared` |  |
| `Preparing` |  |
| `NotPrepared` |  |

### FlowSummary

- Kind: structure
- Contains the definition of a flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the flow. |
| `description` | string | no | length 1..200 | A description of the flow. |
| `id` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | yes | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | yes |  | The status of the flow. The following statuses are possible:<br>- NotPrepared – The flow has been created or updated, but hasn't been prepared. If you just created the flow, you can't test it. If you updated the flow, the `DRAFT` version won't contain the latest changes for testing. Send a [PrepareFlow](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PrepareFlow.html) request to package the latest changes into the `DRAFT` version.<br>- Preparing – The flow is being prepared so that the `DRAFT` version contains the latest changes for testing.<br>- Prepared – The flow is prepared and the `DRAFT` version contains the latest changes for testing.<br>- Failed – The last API operation that you invoked on the flow failed. Send a [GetFlow](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetFlow.html) request and check the error message in the `validations` field. |
| `createdAt` | timestamp | yes |  | The time at which the flow was created. |
| `updatedAt` | timestamp | yes |  | The time at which the flow was last updated. |
| `version` | string | yes | length 5..5; pattern `^DRAFT$` | The latest version of the flow. |

### FlowValidationSeverity

- Kind: enum

| Value | Description |
|---|---|
| `Warning` |  |
| `Error` |  |

### FlowValidationType

- Kind: enum

| Value | Description |
|---|---|
| `CyclicConnection` |  |
| `DuplicateConnections` |  |
| `DuplicateConditionExpression` |  |
| `UnreachableNode` |  |
| `UnknownConnectionSource` |  |
| `UnknownConnectionSourceOutput` |  |
| `UnknownConnectionTarget` |  |
| `UnknownConnectionTargetInput` |  |
| `UnknownConnectionCondition` |  |
| `MalformedConditionExpression` |  |
| `MalformedNodeInputExpression` |  |
| `MismatchedNodeInputType` |  |
| `MismatchedNodeOutputType` |  |
| `IncompatibleConnectionDataType` |  |
| `MissingConnectionConfiguration` |  |
| `MissingDefaultCondition` |  |
| `MissingEndingNodes` |  |
| `MissingNodeConfiguration` |  |
| `MissingNodeInput` |  |
| `MissingNodeOutput` |  |
| `MissingStartingNodes` |  |
| `MultipleNodeInputConnections` |  |
| `UnfulfilledNodeInput` |  |
| `UnsatisfiedConnectionConditions` |  |
| `Unspecified` |  |
| `UnknownNodeInput` |  |
| `UnknownNodeOutput` |  |
| `MissingLoopInputNode` |  |
| `MissingLoopControllerNode` |  |
| `MultipleLoopInputNodes` |  |
| `MultipleLoopControllerNodes` |  |
| `LoopIncompatibleNodeType` |  |
| `InvalidLoopBoundary` |  |

### FlowVersionSummary

- Kind: structure
- Contains information about a version of a flow.<br>This data type is used in the following API operations:<br>- [ListFlowVersions response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ListFlowVersions.html#API_agent_ListFlowVersions_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | yes | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow that the version belongs to. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | yes |  | The status of the flow. |
| `createdAt` | timestamp | yes |  | The time at the version was created. |
| `version` | string | yes | pattern `^[0-9]{1,5}$` | The version of the flow. |

### GuardrailConfiguration

- Kind: structure
- Details about a guardrail associated with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailIdentifier` | string | no | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail. |
| `guardrailVersion` | string | no | pattern `^(([0-9]{1,8})\|(DRAFT))$` | The version of the guardrail. |

### HierarchicalChunkingConfiguration

- Kind: structure
- Settings for hierarchical document chunking for a data source. Hierarchical chunking splits documents into layers of chunks where the first layer contains large chunks, and the second layer contains smaller chunks derived from the first layer.<br>You configure the number of tokens to overlap, or repeat across adjacent chunks. For example, if you set overlap tokens to 60, the last 60 tokens in the first chunk are also included at the beginning of the second chunk. For each layer, you must also configure the maximum number of tokens in a chunk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `levelConfigurations` | list<[HierarchicalChunkingLevelConfiguration](shapes-1.md#hierarchicalchunkinglevelconfiguration)> | yes | length 2..2 | Token settings for each layer. |
| `overlapTokens` | integer | yes | range 1.. | The number of tokens to repeat across chunks in the same layer. |

### HierarchicalChunkingLevelConfiguration

- Kind: structure
- Token settings for a layer in a hierarchical chunking configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | yes | range 1..8192 | The maximum number of tokens that a chunk can contain in this layer. |

### ImageExtractionConfiguration

- Kind: structure
- Configuration for image extraction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageExtractionStatus` | [EnabledOrDisabledState](shapes-1.md#enabledordisabledstate) | yes |  | Whether image extraction is enabled or disabled. |

### IncludeExclude

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### IncludedData

- Kind: enum

| Value | Description |
|---|---|
| `ALL_DATA` |  |
| `METADATA_ONLY` |  |

### IncompatibleConnectionDataTypeFlowValidationDetails

- Kind: structure
- Details about incompatible data types in a connection between nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection with incompatible data types. |

### IncompatibleLoopNodeType

- Kind: enum

| Value | Description |
|---|---|
| `Input` |  |
| `Condition` |  |
| `Iterator` |  |
| `Collector` |  |

### InferenceConfiguration

- Kind: structure
- Contains inference parameters to use when the agent invokes a foundation model in the part of the agent sequence defined by the `promptType`. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `temperature` | float | no | range 0..1 | The likelihood of the model selecting higher-probability options while generating a response. A lower value makes the model more likely to choose higher-probability options, while a higher value makes the model more likely to choose lower-probability options. |
| `topP` | float | no | range 0..1 | While generating a response, the model determines the probability of the following token at each point of generation. The value that you set for `Top P` determines the number of most-likely candidates from which the model chooses the next token in the sequence. For example, if you set `topP` to 0.8, the model only selects the next token from the top 80% of the probability distribution of next tokens. |
| `topK` | integer | no | range 0..500 | While generating a response, the model determines the probability of the following token at each point of generation. The value that you set for `topK` is the number of most-likely candidates from which the model chooses the next token in the sequence. For example, if you set `topK` to 50, the model selects the next token from among the top 50 most likely choices. |
| `maximumLength` | integer | no | range 0.. | The maximum number of tokens to allow in the generated response. |
| `stopSequences` | list<string> | no | length 0..4 | A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating the response. |

### IngestionJob

- Kind: structure
- Contains details about a data ingestion job. Data sources are ingested into a knowledge base so that Large Language Models (LLMs) can use your data.<br>This data type is used in the following API operations:<br>- [StartIngestionJob response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_StartIngestionJob.html#API_agent_StartIngestionJob_ResponseSyntax)<br>- [GetIngestionJob response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetIngestionJob.html#API_agent_GetIngestionJob_ResponseSyntax)<br>- [ListIngestionJob response](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_ListIngestionJobs.html#API_agent_ListIngestionJobs_ResponseSyntax)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge for the data ingestion job. |
| `dataSourceId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source for the data ingestion job. |
| `ingestionJobId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data ingestion job. |
| `description` | string | no | length 1..200 | The description of the data ingestion job. |
| `status` | [IngestionJobStatus](shapes-1.md#ingestionjobstatus) | yes |  | The status of the data ingestion job. |
| `statistics` | [IngestionJobStatistics](shapes-1.md#ingestionjobstatistics) | no |  | Contains statistics about the data ingestion job. |
| `failureReasons` | list<string> | no | length ..2048 | A list of reasons that the data ingestion job failed. |
| `startedAt` | timestamp | yes |  | The time the data ingestion job started.<br>If you stop a data ingestion job, the `startedAt` time is the time the job was started before the job was stopped. |
| `updatedAt` | timestamp | yes |  | The time the data ingestion job was last updated.<br>If you stop a data ingestion job, the `updatedAt` time is the time the job was stopped. |
| `textReadyAt` | timestamp | no |  | The time at which all text content in the data ingestion job finished extraction and became available to query.<br>This time isn't returned until text extraction is complete for all the documents in the job. |

### IngestionJobFilter

- Kind: structure
- The definition of a filter to filter the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | [IngestionJobFilterAttribute](shapes-1.md#ingestionjobfilterattribute) | yes |  | The name of field or attribute to apply the filter. |
| `operator` | [IngestionJobFilterOperator](shapes-1.md#ingestionjobfilteroperator) | yes |  | The operation to apply to the field or attribute. |
| `values` | list<string> | yes | length 0..10 | A list of values that belong to the field or attribute. |

### IngestionJobFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `STATUS` |  |

### IngestionJobFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |

### IngestionJobSortByAttribute

- Kind: enum

| Value | Description |
|---|---|
| `STATUS` |  |
| `STARTED_AT` |  |

### IngestionJobStatistics

- Kind: structure
- Contains the statistics for the data ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfDocumentsScanned` | primitivelong | no | model default `0` | The total number of source documents that were scanned. Includes new, updated, and unchanged documents. |
| `numberOfMetadataDocumentsScanned` | primitivelong | no | model default `0` | The total number of metadata files that were scanned. Includes new, updated, and unchanged files. |
| `numberOfNewDocumentsIndexed` | primitivelong | no | model default `0` | The number of new source documents in the data source that were successfully indexed. |
| `numberOfModifiedDocumentsIndexed` | primitivelong | no | model default `0` | The number of modified source documents in the data source that were successfully indexed. |
| `numberOfMetadataDocumentsModified` | primitivelong | no | model default `0` | The number of metadata files that were updated or deleted. |
| `numberOfDocumentsDeleted` | primitivelong | no | model default `0` | The number of source documents that were deleted. |
| `numberOfDocumentsFailed` | primitivelong | no | model default `0` | The number of source documents that failed to be ingested. |
| `numberOfDocumentsSkipped` | primitivelong | no | model default `0` | The number of source documents that were skipped during ingestion. |

### IngestionJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### IngestionJobSummary

- Kind: structure
- Contains details about a data ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the data ingestion job. |
| `dataSourceId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source for the data ingestion job. |
| `ingestionJobId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data ingestion job. |
| `description` | string | no | length 1..200 | The description of the data ingestion job. |
| `status` | [IngestionJobStatus](shapes-1.md#ingestionjobstatus) | yes |  | The status of the data ingestion job. |
| `startedAt` | timestamp | yes |  | The time the data ingestion job started. |
| `updatedAt` | timestamp | yes |  | The time the data ingestion job was last updated. |
| `textReadyAt` | timestamp | no |  | The time at which all text content in the data ingestion job finished extraction and became available to query.<br>This time isn't returned until text extraction is complete for all the documents in the job. |
| `statistics` | [IngestionJobStatistics](shapes-1.md#ingestionjobstatistics) | no |  | Contains statistics for the data ingestion job. |

### InlineContentType

- Kind: enum

| Value | Description |
|---|---|
| `BYTE` |  |
| `TEXT` |  |

### InputFlowNodeConfiguration

- Kind: structure
- Contains configurations for the input flow node for a flow. This node takes the input from flow invocation and passes it to the next node in the data type that you specify.

(no members)

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### InvalidLoopBoundaryFlowValidationDetails

- Kind: structure
- Details about a flow that contains connections that violate loop boundary rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,100}$` | The name of the connection that violates loop boundary rules. |
| `source` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The source node of the connection that violates DoWhile loop boundary rules. |
| `target` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The target node of the connection that violates DoWhile loop boundary rules. |

### IteratorFlowNodeConfiguration

- Kind: structure
- Contains configurations for an iterator node in a flow. Takes an input that is an array and iteratively sends each item of the array as an output to the following node. The size of the array is also returned in the output.<br>The output flow node at the end of the flow iteration will return a response for each member of the array. To return only one response, you can include a collector node downstream from the iterator node.

(no members)

### KendraKnowledgeBaseConfiguration

- Kind: structure
- Settings for an Amazon Kendra knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kendraIndexArn` | string | yes | pattern `^arn:aws(\|-cn\|-us-gov):kendra:[a-z0-9-]{1,20}:([0-9]{12}\|):index/([a-zA-Z0-9][a-zA-Z0-9-]{35}\|[a-zA-Z0-9][a-zA-Z0-9-]{35}-[a-zA-Z0-9][a-zA-Z0-9-]{35})$` | The ARN of the Amazon Kendra index. |

### KnowledgeBasePromptTemplate

- Kind: structure
- Defines a custom prompt template for orchestrating the retrieval and generation process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textPromptTemplate` | string | no | length 1..100000; sensitive | The text of the prompt template. |

### KnowledgeBaseState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### KnowledgeBaseStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `DELETE_UNSUCCESSFUL` |  |
| `UPDATE_UNSUCCESSFUL` |  |

### KnowledgeBaseStorageType

- Kind: enum
- The storage type of a knowledge base.

| Value | Description |
|---|---|
| `OPENSEARCH_SERVERLESS` |  |
| `PINECONE` |  |
| `REDIS_ENTERPRISE_CLOUD` |  |
| `RDS` |  |
| `MONGO_DB_ATLAS` |  |
| `NEPTUNE_ANALYTICS` |  |
| `OPENSEARCH_MANAGED_CLUSTER` |  |
| `S3_VECTORS` |  |

### KnowledgeBaseSummary

- Kind: structure
- Contains details about a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base. |
| `name` | string | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the knowledge base. |
| `description` | string | no | length 1..200 | The description of the knowledge base. |
| `status` | [KnowledgeBaseStatus](shapes-1.md#knowledgebasestatus) | yes |  | The status of the knowledge base. |
| `updatedAt` | timestamp | yes |  | The time the knowledge base was last updated. |

### KnowledgeBaseType

- Kind: enum
- The type of a knowledge base.

| Value | Description |
|---|---|
| `VECTOR` |  |
| `KENDRA` |  |
| `SQL` |  |
| `MANAGED` |  |

### LambdaFunctionFlowNodeConfiguration

- Kind: structure
- Contains configurations for a Lambda function node in the flow. You specify the Lambda function to invoke and the inputs into the function. The output is the response that is defined in the Lambda function. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaArn` | string | yes | length ..2048; pattern `^$\|^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:lambda:([a-z]{2,}-){2,}\d:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$`; model default `""` | The Amazon Resource Name (ARN) of the Lambda function to invoke. |

### LastDayOfMonth

- Kind: structure
- The option to run the monthly sync on the last calendar day of each month.

(no members)

### LexFlowNodeConfiguration

- Kind: structure
- Contains configurations for a Lex node in the flow. You specify a Amazon Lex bot to invoke. This node takes an utterance as the input and returns as the output the intent identified by the Amazon Lex bot. For more information, see [Node types in a flow](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-nodes.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botAliasArn` | string | yes | length ..78; pattern `^$\|^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:lex:([a-z]{2,}-){2,}\d:\d{12}:bot-alias/[0-9a-zA-Z]+/[0-9a-zA-Z]+$`; model default `""` | The Amazon Resource Name (ARN) of the Amazon Lex bot alias to invoke. |
| `localeId` | string | yes | length 0..10; model default `""` | The Region to invoke the Amazon Lex bot in. |

### LoopControllerFlowNodeConfiguration

- Kind: structure
- Contains configurations for the controller node of a DoWhile loop in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `continueCondition` | [FlowCondition](shapes-1.md#flowcondition) | yes |  | Specifies the condition that determines when the flow exits the DoWhile loop. The loop executes until this condition evaluates to true. |
| `maxIterations` | integer | no | range 1..1000; model default `10` | Specifies the maximum number of times the DoWhile loop can iterate before the flow exits the loop. |

### LoopIncompatibleNodeTypeFlowValidationDetails

- Kind: structure
- Details about a flow that contains an incompatible node in a DoWhile loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The `Loop` container node that contains an incompatible node. |
| `incompatibleNodeType` | [IncompatibleLoopNodeType](shapes-1.md#incompatibleloopnodetype) | yes |  | The node type of the incompatible node in the DoWhile loop. Some node types, like a condition node, aren't allowed in a DoWhile loop. |
| `incompatibleNodeName` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The node that's incompatible in the DoWhile loop. |

### LoopInputFlowNodeConfiguration

- Kind: structure
- Contains configurations for the input node of a DoWhile loop in the flow.

(no members)

### MalformedConditionExpressionFlowValidationDetails

- Kind: structure
- Details about a malformed condition expression in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the malformed condition expression. |
| `condition` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the malformed condition. |
| `cause` | string | yes | length ..2048 | The error message describing why the condition expression is malformed. |

### MalformedNodeInputExpressionFlowValidationDetails

- Kind: structure
- Details about a malformed input expression in a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `node` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the node containing the malformed input expression. |
| `input` | string | yes | pattern `^[a-zA-Z]([_]?[0-9a-zA-Z]){1,50}$` | The name of the input with the malformed expression. |
| `cause` | string | yes | length ..2048 | The error message describing why the input expression is malformed. |

### MemoryType

- Kind: enum

| Value | Description |
|---|---|
| `SESSION_SUMMARY` |  |

### Message

- Kind: structure
- A message input or response from a model. For more information, see [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [ConversationRole](shapes-1.md#conversationrole) | yes |  | The role that the message belongs to. |
| `content` | list<[ContentBlock](shapes-1.md#contentblock)> | yes |  | The content in the message. |

### MetadataAttributeValue

- Kind: structure
- Contains the value of the metadata attribute. Choose a `type` and include the field that corresponds to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MetadataValueType](shapes-1.md#metadatavaluetype) | yes |  | The type of the metadata attribute. |
| `numberValue` | double | no | sensitive | The value of the numeric metadata attribute. |
| `booleanValue` | boolean | no |  | The value of the Boolean metadata attribute. |
| `stringValue` | string | no | length 1..2048; sensitive | The value of the string metadata attribute. |
| `stringListValue` | list<string> | no | length 1..10 | An array of strings that define the value of the metadata attribute. |

### MetadataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `IN_LINE_ATTRIBUTE` |  |
| `S3_LOCATION` |  |

### MetadataValueType

- Kind: enum

| Value | Description |
|---|---|
| `BOOLEAN` |  |
| `NUMBER` |  |
| `STRING` |  |
| `STRING_LIST` |  |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentBuildTimeLambda` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
