---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json
---

# Agents for Amazon Bedrock operations (bedrock-agent) (part 1/2)

## Signature / Usage

Operations of `bedrock-agent` (sdkId `Bedrock Agent`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAgentCollaborator`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/ HTTP/1.1
```

## Options / Props

### `AssociateAgentCollaborator`

- Makes an agent a collaborator for another agent.
- HTTP: `PUT /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/` (success 200)
- CLI: `aws bedrock-agent associate-agent-collaborator`
- boto3: `associate_agent_collaborator` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateAgentCollaborator`
- Idempotent

Request (`AssociateAgentCollaboratorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The agent's ID. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | An agent version. |
| `agentDescriptor` | [AgentDescriptor](shapes-1.md#agentdescriptor) | body | yes |  | The alias of the collaborator agent. |
| `collaboratorName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the collaborator. |
| `collaborationInstruction` | string | body | yes | length 1..4000; sensitive | Instruction for the collaborator. |
| `relayConversationHistory` | [RelayConversationHistory](shapes-2.md#relayconversationhistory) | body | no |  | A relay conversation history for the collaborator. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A client token. |

Response (`AssociateAgentCollaboratorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentCollaborator` | [AgentCollaborator](shapes-2.md#agentcollaborator) | body |  | Details about the collaborator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `AssociateAgentKnowledgeBase`

- Associates a knowledge base with an agent. If a knowledge base is associated and its `indexState` is set to `Enabled`, the agent queries the knowledge base for information to augment its response to the user.
- HTTP: `PUT /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/` (success 200)
- CLI: `aws bedrock-agent associate-agent-knowledge-base`
- boto3: `associate_agent_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateAgentKnowledgeBase`
- Idempotent

Request (`AssociateAgentKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent with which you want to associate the knowledge base. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the agent with which you want to associate the knowledge base. |
| `knowledgeBaseId` | string | body | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to associate with the agent. |
| `description` | string | body | yes | length 1..200 | A description of what the agent should use the knowledge base for. |
| `knowledgeBaseState` | [KnowledgeBaseState](shapes-1.md#knowledgebasestate) | body | no |  | Specifies whether to use the knowledge base or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |

Response (`AssociateAgentKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentKnowledgeBase` | [AgentKnowledgeBase](shapes-1.md#agentknowledgebase) | body |  | Contains details about the knowledge base that has been associated with the agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAgent`

- Note:<br>Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).<br>Creates an agent that orchestrates interactions between foundation models, data sources, software applications, user conversations, and APIs to carry out tasks to help customers.<br>- Specify the following fields for security purposes.<br>- `agentResourceRoleArn` – The Amazon Resource Name (ARN) of the role with permissions to invoke API operations on an agent.<br>- (Optional) `customerEncryptionKeyArn` – The Amazon Resource Name (ARN) of a KMS key to encrypt the creation of the agent.<br>- (Optional) `idleSessionTTLinSeconds` – Specify the number of seconds for which the agent should maintain session information. After this time expires, the subsequent `InvokeAgent` request begins a new session.<br>- To enable your agent to retain conversational context across multiple sessions, include a `memoryConfiguration` object. For more information, see [Configure memory](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-configure-memory.html).<br>- To override the default prompt behavior for agent orchestration and to use advanced prompts, include a `promptOverrideConfiguration` object. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html).<br>- If your agent fails to be created, the response returns a list of `failureReasons` alongside a list of `recommendedActions` for you to troubleshoot.<br>- The agent instructions will not be honored if your agent has only one knowledge base, uses default prompts, has no action group, and user input is disabled.
- HTTP: `PUT /agents/` (success 202)
- CLI: `aws bedrock-agent create-agent`
- boto3: `create_agent` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateAgent`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the agent that you create. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `instruction` | string | body | no | length 40..4000; sensitive | Instructions that tell the agent what it should do and how it should interact with users. |
| `foundationModel` | string | body | no | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The identifier for the model that you want to be used for orchestration by the agent you create.<br>The `modelId` to provide depends on the type of model or throughput that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see [Amazon Bedrock base model IDs (on-demand throughput)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) in the Amazon Bedrock User Guide.<br>- If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see [Run inference using a Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html) in the Amazon Bedrock User Guide.<br>- If you use a custom model, first purchase Provisioned Throughput for it. Then specify the ARN of the resulting provisioned model. For more information, see [Use a custom model in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) in the Amazon Bedrock User Guide.<br>- If you use an [imported model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html), specify the ARN of the imported model. You can get the model ARN from a successful call to [CreateModelImportJob](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateModelImportJob.html) or from the Imported models page in the Amazon Bedrock console. |
| `description` | string | body | no | length 1..200 | A description of the agent. |
| `orchestrationType` | [OrchestrationType](shapes-2.md#orchestrationtype) | body | no |  | Specifies the type of orchestration strategy for the agent. This is set to `DEFAULT` orchestration type, by default. |
| `customOrchestration` | [CustomOrchestration](shapes-2.md#customorchestration) | body | no |  | Contains details of the custom orchestration configured for the agent. |
| `idleSessionTTLInSeconds` | integer | body | no | range 60..5400 | The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout. |
| `agentResourceRoleArn` | string | body | no | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key with which to encrypt the agent. |
| `tags` | map<string, string> | body | no |  | Any tags that you want to attach to the agent. |
| `promptOverrideConfiguration` | [PromptOverrideConfiguration](shapes-2.md#promptoverrideconfiguration) | body | no | sensitive | Contains configurations to override prompts in different parts of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html). |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | body | no |  | The unique Guardrail configuration assigned to the agent when it is created. |
| `memoryConfiguration` | [MemoryConfiguration](shapes-2.md#memoryconfiguration) | body | no |  | Contains the details of the memory configured for the agent. |
| `agentCollaboration` | [AgentCollaboration](shapes-1.md#agentcollaboration) | body | no |  | The agent's collaboration role. |

Response (`CreateAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agent` | [Agent](shapes-2.md#agent) | body |  | Contains details about the agent created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAgentActionGroup`

- Creates an action group for an agent. An action group represents the actions that an agent can carry out for the customer by defining the APIs that an agent can call and the logic for calling them.<br>To allow your agent to request the user for additional information when trying to complete a task, add an action group with the `parentActionGroupSignature` field set to `AMAZON.UserInput`.<br>To allow your agent to generate, run, and troubleshoot code when trying to complete a task, add an action group with the `parentActionGroupSignature` field set to `AMAZON.CodeInterpreter`.<br>You must leave the `description`, `apiSchema`, and `actionGroupExecutor` fields blank for this action group. During orchestration, if your agent determines that it needs to invoke an API in an action group, but doesn't have enough information to complete the API request, it will invoke this action group instead and return an [Observation](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Observation.html) reprompting the user for more information.
- HTTP: `PUT /agents/{agentId}/agentversions/{agentVersion}/actiongroups/` (success 200)
- CLI: `aws bedrock-agent create-agent-action-group`
- boto3: `create_agent_action_group` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateAgentActionGroup`
- Idempotent

Request (`CreateAgentActionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent for which to create the action group. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the agent for which to create the action group. |
| `actionGroupName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name to give the action group. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `description` | string | body | no | length 1..200 | A description of the action group. |
| `parentActionGroupSignature` | [ActionGroupSignature](shapes-1.md#actiongroupsignature) | body | no |  | Specify a built-in or computer use action for this action group. If you specify a value, you must leave the `description`, `apiSchema`, and `actionGroupExecutor` fields empty for this action group.<br>- To allow your agent to request the user for additional information when trying to complete a task, set this field to `AMAZON.UserInput`.<br>- To allow your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to `AMAZON.CodeInterpreter`.<br>- To allow your agent to use an Anthropic computer use tool, specify one of the following values.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. When operating computer use functionality, we recommend taking additional security precautions, such as executing computer actions in virtual environments with restricted data access and limited internet connectivity. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html).<br>- `ANTHROPIC.Computer` - Gives the agent permission to use the mouse and keyboard and take screenshots.<br>- `ANTHROPIC.TextEditor` - Gives the agent permission to view, create and edit files.<br>- `ANTHROPIC.Bash` - Gives the agent permission to run commands in a bash shell. |
| `parentActionGroupSignatureParams` | map<string, string> | body | no |  | The configuration settings for a computer use action.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html). |
| `actionGroupExecutor` | [ActionGroupExecutor](shapes-1.md#actiongroupexecutor) | body | no |  | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action or the custom control method for handling the information elicited from the user. |
| `apiSchema` | [APISchema](shapes-2.md#apischema) | body | no |  | Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). |
| `actionGroupState` | [ActionGroupState](shapes-1.md#actiongroupstate) | body | no |  | Specifies whether the action group is available for the agent to invoke or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |
| `functionSchema` | [FunctionSchema](shapes-3.md#functionschema) | body | no |  | Contains details about the function schema for the action group or the JSON or YAML-formatted payload defining the schema. |

Response (`CreateAgentActionGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentActionGroup` | [AgentActionGroup](shapes-3.md#agentactiongroup) | body |  | Contains details about the action group that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateAgentAlias`

- Creates an alias of an agent that can be used to deploy the agent.
- HTTP: `PUT /agents/{agentId}/agentaliases/` (success 202)
- CLI: `aws bedrock-agent create-agent-alias`
- boto3: `create_agent_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateAgentAlias`, `bedrock:TagResource`
- Idempotent

Request (`CreateAgentAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentAliasName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `description` | string | body | no | length 1..200 | A description of the alias of the agent. |
| `routingConfiguration` | list<[AgentAliasRoutingConfigurationListItem](shapes-1.md#agentaliasroutingconfigurationlistitem)> | body | no | length ..1 | Contains details about the routing configuration of the alias. |
| `tags` | map<string, string> | body | no |  | Any tags that you want to attach to the alias of the agent. |

Response (`CreateAgentAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentAlias` | [AgentAlias](shapes-1.md#agentalias) | body |  | Contains details about the alias that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateDataSource`

- Connects a knowledge base to a data source. You specify the configuration for the specific data source service in the `dataSourceConfiguration` field.<br>Important:<br>You can't change the `chunkingConfiguration` after you create the data source connector.
- HTTP: `PUT /knowledgebases/{knowledgeBaseId}/datasources/` (success 200)
- CLI: `aws bedrock-agent create-data-source`
- boto3: `create_data_source` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateDataSource`
- Idempotent

Request (`CreateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to which to add the data source. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the data source. |
| `description` | string | body | no | length 1..200 | A description of the data source. |
| `dataSourceConfiguration` | [DataSourceConfiguration](shapes-3.md#datasourceconfiguration) | body | yes |  | The connection configuration for the data source. |
| `dataDeletionPolicy` | [DataDeletionPolicy](shapes-1.md#datadeletionpolicy) | body | no |  | The data deletion policy for the data source.<br>You can set the data deletion policy to:<br>- DELETE: Deletes all data from your data source that’s converted into vector embeddings upon deletion of a knowledge base or data source resource. Note that the vector store itself is not deleted, only the data. This flag is ignored if an Amazon Web Services account is deleted.<br>- RETAIN: Retains all data from your data source that’s converted into vector embeddings upon deletion of a knowledge base or data source resource. Note that the vector store itself is not deleted if you delete a knowledge base or data source resource.<br>Note:<br>For managed knowledge bases, the only supported option is `DELETE`, which is also the default. |
| `serverSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | body | no |  | Contains details about the server-side encryption for the data source. |
| `vectorIngestionConfiguration` | [VectorIngestionConfiguration](shapes-3.md#vectoringestionconfiguration) | body | no |  | Contains details about how to ingest the documents in the data source. |

Response (`CreateDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | [DataSource](shapes-3.md#datasource) | body |  | Contains details about the data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateFlow`

- Creates a prompt flow that you can use to send an input through various steps to yield an output. Configure nodes, each of which corresponds to a step of the flow, and create connections between the nodes to create paths to different outputs. For more information, see [How it works](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-how-it-works.html) and [Create a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-create.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /flows/` (success 201)
- CLI: `aws bedrock-agent create-flow`
- boto3: `create_flow` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateFlow`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the flow. |
| `description` | string | body | no | length 1..200 | A description for the flow. |
| `executionRoleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create and manage a flow. For more information, see [Create a service role for flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to encrypt the flow. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | no | sensitive | A definition of the nodes and connections between nodes in the flow. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `tags` | map<string, string> | body | no |  | Any tags that you want to attach to the flow. For more information, see [Tagging resources in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html). |

Response (`CreateFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the flow. |
| `description` | string | body | length 1..200 | The description of the flow. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see [Create a service role for flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that you encrypted the flow with. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | body |  | The status of the flow. When you submit this request, the status will be `NotPrepared`. If creation fails, the status becomes `Failed`. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `updatedAt` | timestamp | body |  | The time at which the flow was last updated. |
| `version` | string | body | length 5..5; pattern `^DRAFT$` | The version of the flow. When you create a flow, the version created is the `DRAFT` version. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | sensitive | A definition of the nodes and connections between nodes in the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateFlowAlias`

- Creates an alias of a flow for deployment. For more information, see [Deploy a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /flows/{flowIdentifier}/aliases` (success 201)
- CLI: `aws bedrock-agent create-flow-alias`
- boto3: `create_flow_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateFlowAlias`, `bedrock:TagResource`
- Idempotent

Request (`CreateFlowAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the alias. |
| `description` | string | body | no | length 1..200 | A description for the alias. |
| `routingConfiguration` | list<[FlowAliasRoutingConfigurationListItem](shapes-1.md#flowaliasroutingconfigurationlistitem)> | body | yes | length 1..1 | Contains information about the version to which to map the alias. |
| `concurrencyConfiguration` | [FlowAliasConcurrencyConfiguration](shapes-1.md#flowaliasconcurrencyconfiguration) | body | no |  | The configuration that specifies how nodes in the flow are executed in parallel. |
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow for which to create an alias. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `tags` | map<string, string> | body | no |  | Any tags that you want to attach to the alias of the flow. For more information, see [Tagging resources in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html). |

Response (`CreateFlowAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `description` | string | body | length 1..200 | The description of the alias. |
| `routingConfiguration` | list<[FlowAliasRoutingConfigurationListItem](shapes-1.md#flowaliasroutingconfigurationlistitem)> | body | length 1..1 | Contains information about the version that the alias is mapped to. |
| `concurrencyConfiguration` | [FlowAliasConcurrencyConfiguration](shapes-1.md#flowaliasconcurrencyconfiguration) | body |  | The configuration that specifies how nodes in the flow are executed in parallel. |
| `flowId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow that the alias belongs to. |
| `id` | string | body | pattern `^(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/(TSTALIASID\|[0-9a-zA-Z]{10})$` | The Amazon Resource Name (ARN) of the alias. |
| `createdAt` | timestamp | body |  | The time at which the alias was created. |
| `updatedAt` | timestamp | body |  | The time at which the alias of the flow was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateFlowVersion`

- Creates a version of the flow that you can deploy. For more information, see [Deploy a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /flows/{flowIdentifier}/versions` (success 201)
- CLI: `aws bedrock-agent create-flow-version`
- boto3: `create_flow_version` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateFlowVersion`
- Idempotent

Request (`CreateFlowVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow that you want to create a version of. |
| `description` | string | body | no | length 1..200 | A description of the version of the flow. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreateFlowVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the version. |
| `description` | string | body | length 1..200 | The description of the version. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see [Create a service role for flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The KMS key that the flow is encrypted with. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | body |  | The status of the flow. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `version` | string | body | pattern `^[0-9]{1,5}$` | The version of the flow that was created. Versions are numbered incrementally, starting from 1. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | sensitive | A definition of the nodes and connections in the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateKnowledgeBase`

- Creates a knowledge base. A knowledge base contains your data sources so that Large Language Models (LLMs) can use your data. To create a knowledge base, you must first set up your data sources and configure a supported vector store. For more information, see [Set up a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowlege-base-prereq.html).<br>Note:<br>To create a managed knowledge base, provide a `managedKnowledgeBaseConfiguration` during creation. For more information, see [Build a managed knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html).<br>- Provide the `name` and an optional `description`.<br>- Provide the Amazon Resource Name (ARN) with permissions to create a knowledge base in the `roleArn` field.<br>- For managed knowledge bases, set `embeddingModelType` to `MANAGED` to use the service-managed embedding model, or `CUSTOM` with an `embeddingModelArn` to use your own. To use your own KMS key for encryption, provide the ARN in `serverSideEncryptionConfiguration`. No vector store configuration is required for managed knowledge bases.<br>- For self-managed knowledge bases, provide the embedding model to use in the `embeddingModelArn` field in the `knowledgeBaseConfiguration` object.<br>- For self-managed knowledge bases, provide the configuration for your vector store in the `storageConfiguration` object.<br>- For an Amazon OpenSearch Service database, use the `opensearchServerlessConfiguration` object. For more information, see [Create a vector store in Amazon OpenSearch Service](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-oss.html).<br>- For an Amazon Aurora database, use the `RdsConfiguration` object. For more information, see [Create a vector store in Amazon Aurora](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-rds.html).<br>- For a Pinecone database, use the `pineconeConfiguration` object. For more information, see [Create a vector store in Pinecone](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-pinecone.html).<br>- For a Redis Enterprise Cloud database, use the `redisEnterpriseCloudConfiguration` object. For more information, see [Create a vector store in Redis Enterprise Cloud](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-redis.html).
- HTTP: `PUT /knowledgebases/` (success 202)
- CLI: `aws bedrock-agent create-knowledge-base`
- boto3: `create_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:CreateKnowledgeBase`, `bedrock:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the knowledge base. |
| `description` | string | body | no | length 1..200 | A description of the knowledge base. |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base. |
| `knowledgeBaseConfiguration` | [KnowledgeBaseConfiguration](shapes-3.md#knowledgebaseconfiguration) | body | yes |  | Contains details about the embeddings model used for the knowledge base. |
| `storageConfiguration` | [StorageConfiguration](shapes-2.md#storageconfiguration) | body | no |  | Contains details about the configuration of the vector database used for the knowledge base. |
| `userContextModeForRetrieval` | [UserContextModeForRetrieval](shapes-3.md#usercontextmodeforretrieval) | body | no |  | Specifies the end-user identity that you want the knowledge base to use to filter retrieval results by document access controls. If you don't specify a value, the knowledge base uses `API_INPUT_ONLY`. |
| `trustedIdentitySources` | list<[TrustedIdentitySource](shapes-3.md#trustedidentitysource)> | body | no | length ..5 | Specifies up to 5 identity sources that you want the knowledge base to trust for identity-enhanced sessions. An identity source is an AWS IAM Identity Center identity store or an AWS Identity and Access Management (IAM) identity provider.<br>By default, the knowledge base trusts sessions from an identity store or identity provider in your account. Use this list to also trust identity sources in other accounts. The list applies only when `userContextModeForRetrieval` isn't `API_INPUT_ONLY`. |
| `tags` | map<string, string> | body | no |  | Specify the key-value pairs for the tags that you want to attach to your knowledge base in this object. |

Response (`CreateKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBase` | [KnowledgeBase](shapes-3.md#knowledgebase) | body |  | Contains details about the knowledge base. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreatePrompt`

- Creates a prompt in your prompt library that you can add to a flow. For more information, see [Prompt management in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html), [Create a prompt using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html) and [Prompt flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /prompts/` (success 201)
- CLI: `aws bedrock-agent create-prompt`
- boto3: `create_prompt` (client `bedrock-agent`)
- IAM actions: `bedrock:CreatePrompt`, `bedrock:TagResource`
- Idempotent

Request (`CreatePromptRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the prompt. |
| `description` | string | body | no | length 1..200 | A description for the prompt. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to encrypt the prompt. |
| `defaultVariant` | string | body | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the default variant for the prompt. This value must match the `name` field in the relevant [PromptVariant](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html) object. |
| `variants` | list<[PromptVariant](shapes-3.md#promptvariant)> | body | no | length ..1; sensitive | A list of objects, each containing details about a variant of the prompt. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `tags` | map<string, string> | body | no |  | Any tags that you want to attach to the prompt. For more information, see [Tagging resources in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html). |

Response (`CreatePromptResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the prompt. |
| `description` | string | body | length 1..200 | The description of the prompt. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that you encrypted the prompt with. |
| `defaultVariant` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the default variant for your prompt. |
| `variants` | list<[PromptVariant](shapes-3.md#promptvariant)> | body | length ..1; sensitive | A list of objects, each containing details about a variant of the prompt. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the prompt. |
| `arn` | string | body | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?)$` | The Amazon Resource Name (ARN) of the prompt. |
| `version` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the prompt. When you create a prompt, the version created is the `DRAFT` version. |
| `createdAt` | timestamp | body |  | The time at which the prompt was created. |
| `updatedAt` | timestamp | body |  | The time at which the prompt was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreatePromptVersion`

- Creates a static snapshot of your prompt that can be deployed to production. For more information, see [Deploy prompts using Prompt management by creating versions](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /prompts/{promptIdentifier}/versions` (success 201)
- CLI: `aws bedrock-agent create-prompt-version`
- boto3: `create_prompt_version` (client `bedrock-agent`)
- IAM actions: `bedrock:CreatePromptVersion`, `bedrock:TagResource`
- Idempotent

Request (`CreatePromptVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `promptIdentifier` | string | uri | yes | pattern `^([0-9a-zA-Z]{10})\|(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10})(?::[0-9]{1,5})?$` | The unique identifier of the prompt that you want to create a version of. |
| `description` | string | body | no | length 1..200 | A description for the version of the prompt. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `tags` | map<string, string> | body | no |  | Any tags that you want to attach to the version of the prompt. For more information, see [Tagging resources in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html). |

Response (`CreatePromptVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the prompt. |
| `description` | string | body | length 1..200 | A description for the version. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to encrypt the version of the prompt. |
| `defaultVariant` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the default variant for the prompt. This value must match the `name` field in the relevant [PromptVariant](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html) object. |
| `variants` | list<[PromptVariant](shapes-3.md#promptvariant)> | body | length ..1; sensitive | A list of objects, each containing details about a variant of the prompt. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the prompt. |
| `arn` | string | body | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?)$` | The Amazon Resource Name (ARN) of the version of the prompt. |
| `version` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the prompt that was created. Versions are numbered incrementally, starting from 1. |
| `createdAt` | timestamp | body |  | The time at which the prompt was created. |
| `updatedAt` | timestamp | body |  | The time at which the prompt was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateRetrievalInstruction`

- Creates a new retrieval instruction. The retrieval instruction is usable once its status becomes ACTIVE. Use GetRetrievalInstruction to check whether it is ready.
- HTTP: `POST /retrievalinstructions/` (success 202)
- CLI: `aws bedrock-agent create-retrieval-instruction`
- boto3: `create_retrieval_instruction` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateRetrievalInstruction`, `bedrock:TagResource`
- Idempotent

Request (`CreateRetrievalInstructionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A caller-supplied token that makes a retried create return the existing resource rather than a second one. The window is 8 hours. |
| `name` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | Specifies the name of the retrieval instruction. |
| `instruction` | [RetrievalInstructionContent](shapes-2.md#retrievalinstructioncontent) | body | yes | sensitive | The instruction content, as a set of named fields. Get does not return this field until the create review passes. |
| `description` | string | body | no | length 1..200; sensitive | Specifies a description of the retrieval instruction. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of a customer managed AWS Key Management Service (AWS KMS) key used to encrypt the instruction content at rest. If you omit it, the service uses an AWS owned key. You fix the key at create and cannot change it later. |
| `tags` | map<string, string> | body | no |  | Tags for the retrieval instruction. |

Response (`CreateRetrievalInstructionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the newly created retrieval instruction. |
| `retrievalInstructionArn` | string | body | pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$` | The ARN of the newly created retrieval instruction. |
| `name` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The name of the retrieval instruction. |
| `status` | [RetrievalInstructionStatus](shapes-2.md#retrievalinstructionstatus) | body |  | Always INACTIVE on this response. The content review has not run when this call returns, so the resource is not yet usable. |
| `lastTransitionStatus` | [RetrievalInstructionLastTransitionStatus](shapes-2.md#retrievalinstructionlasttransitionstatus) | body |  | Always CREATING on this response. Poll GetRetrievalInstruction until this member is neither CREATING nor UPDATING, then read the outcome from it. |
| `createdAt` | timestamp | body |  | When you created the retrieval instruction. |
| `updatedAt` | timestamp | body |  | When the retrieval instruction was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateRetrievalInstructionVersion`

- Creates an immutable numbered version from the retrieval instruction's current reviewed content. The service creates the version synchronously.<br>The service numbers versions from 1 and assigns them in order, never reusing a number.
- HTTP: `POST /retrievalinstructions/{retrievalInstructionId}/versions` (success 201)
- CLI: `aws bedrock-agent create-retrieval-instruction-version`
- boto3: `create_retrieval_instruction_version` (client `bedrock-agent`)
- IAM actions: `bedrock:CreateRetrievalInstructionVersion`
- Idempotent

Request (`CreateRetrievalInstructionVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `retrievalInstructionId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction to version. |
| `description` | string | body | no | length 1..200; sensitive | A description of this version. Independent of the retrieval instruction's own description. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A caller-supplied token that makes a retried call return the version created by the first call rather than a second version. The window is 8 hours. |

Response (`CreateRetrievalInstructionVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction. |
| `retrievalInstructionArn` | string | body | pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$` | The ARN of the retrieval instruction. Versions do not have their own ARN. |
| `version` | string | body | pattern `^[1-9][0-9]{0,8}$` | The number of the version created. Versions are numbered from 1 and allocated monotonically; a number is never reused, even after the version is deleted. |
| `createdAt` | timestamp | body |  | When this version was created. |
| `description` | string | body | length 1..200; sensitive | The description of this version, when one was supplied. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateVpcConfiguration`

- Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. This operation is asynchronous: it returns a `vpcConfigurationId` with status `CREATING`. Poll `GetVpcConfiguration` until the status becomes `CREATED` or `CREATE_FAILED`.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/vpcconfigurations/` (success 202)
- CLI: `aws bedrock-agent create-vpc-configuration`
- boto3: `create_vpc_configuration` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateVpcConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to associate this VPC configuration with. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error. |
| `vpcId` | string | body | yes | length 1..64; pattern `^vpc-[a-zA-Z0-9]+$` | The identifier of the VPC that the knowledge base connects through to reach the resource. |
| `subnetIds` | list<string> | body | yes | length 1..6 | The subnets, in the VPC identified by `vpcId`, that the knowledge base uses to connect to the resource. |
| `resourceTarget` | string | body | yes | length 1..255 | The private IPv4 address or DNS name of the resource you want the knowledge base to reach. The target must be privately reachable from inside your VPC, such as an internal load balancer or a private IP. The following are not supported:<br>- Internet-facing endpoints<br>- Loopback addresses<br>- Link-local addresses<br>- Wildcard addresses<br>- Multicast addresses<br>- IPv6 literals |
| `port` | integer | body | yes | range 1..65535 | The port on which to reach the resource. |
| `protocol` | [VpcProtocol](shapes-3.md#vpcprotocol) | body | yes |  | The protocol used to connect to the resource. Specify `HTTP` for plaintext or `HTTPS` for TLS. When you specify `HTTPS`, you must also provide `tlsServerName`. |
| `resolutionMode` | [VpcResolutionMode](shapes-3.md#vpcresolutionmode) | body | yes |  | Controls how a domain-name `resourceTarget` is resolved. This applies only when the target is a domain name; it has no effect for IP-address targets, which have no name to resolve. In all cases the resolved address must be reachable from inside your VPC. Valid values:<br>- `IN_VPC` (default, recommended) – The target domain name is resolved privately, using the DNS resolvers of the VPC, such as private Route 53 hosted zones or on-premises DNS reachable from the VPC. Use this for targets that are private to your VPC, such as internal load balancers, private hosted-zone names, or on-premises hosts.<br>- `PUBLIC` – The target domain name is resolved against public DNS resolvers. Select this only when the target's domain name must be resolved through public DNS and the resulting address is still reachable from the VPC, an uncommon split-horizon configuration. If you are unsure, use `IN_VPC`. |
| `hostHeader` | string | body | no | length 1..255; pattern `^[A-Za-z0-9._:\[\]-]{1,255}$` | An optional HTTP `Host` header value to send when invoking the resource. Set this only if your resource (or an upstream router or ingress) routes by the `Host` header and that host differs from the target. This setting is independent of `tlsServerName`. |
| `tlsServerName` | string | body | no | length 1..253; pattern `^(\*\.)?([A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)*[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?$` | The expected TLS server name. The service matches this value against the Subject Alternative Names on your resource's TLS certificate during invocation. This field is required when `protocol` is `HTTPS`. Set it to a hostname on your certificate, such as `app.internal.example.com`. You can use a single leftmost wildcard, such as `*.example.com`. The value must be a hostname without a port. |
| `name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9]([a-zA-Z0-9 _-]*[a-zA-Z0-9])?$` | An optional human-readable name for the VPC configuration. If you don't specify a name, the VPC configuration has no name. |
| `description` | string | body | no | length 0..512; pattern `^[^\p{C}]*$` | An optional description of the VPC configuration. If you don't specify a description, the VPC configuration has no description. |

Response (`CreateVpcConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vpcConfigurationId` | string | body | length 32..32; pattern `^[a-z0-9](?:[a-z0-9-]{30}[a-z0-9])$` | The unique identifier of the VPC configuration that was created. |
| `status` | [VpcConfigurationStatus](shapes-3.md#vpcconfigurationstatus) | body |  | The current status of the VPC configuration. Immediately after creation this is `CREATING`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAgent`

- Deletes an agent.
- HTTP: `DELETE /agents/{agentId}/` (success 202)
- CLI: `aws bedrock-agent delete-agent`
- boto3: `delete_agent` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteAgent`
- Idempotent

Request (`DeleteAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, this value is `false` and deletion is stopped if the resource is in use. If you set it to `true`, the resource will be deleted even if the resource is in use. |

Response (`DeleteAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that was deleted. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | body |  | The status of the agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAgentActionGroup`

- Deletes an action group in an agent.
- HTTP: `DELETE /agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/` (success 204)
- CLI: `aws bedrock-agent delete-agent-action-group`
- boto3: `delete_agent_action_group` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteAgentActionGroup`
- Idempotent

Request (`DeleteAgentActionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the action group belongs to. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the agent that the action group belongs to. |
| `actionGroupId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the action group to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, this value is `false` and deletion is stopped if the resource is in use. If you set it to `true`, the resource will be deleted even if the resource is in use. |

Response (`DeleteAgentActionGroupResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAgentAlias`

- Deletes an alias of an agent.
- HTTP: `DELETE /agents/{agentId}/agentaliases/{agentAliasId}/` (success 202)
- CLI: `aws bedrock-agent delete-agent-alias`
- boto3: `delete_agent_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteAgentAlias`
- Idempotent

Request (`DeleteAgentAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the alias belongs to. |
| `agentAliasId` | string | uri | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the alias to delete. |

Response (`DeleteAgentAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the alias belongs to. |
| `agentAliasId` | string | body | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the alias that was deleted. |
| `agentAliasStatus` | [AgentAliasStatus](shapes-1.md#agentaliasstatus) | body |  | The status of the alias. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAgentVersion`

- Deletes a version of an agent.
- HTTP: `DELETE /agents/{agentId}/agentversions/{agentVersion}/` (success 202)
- CLI: `aws bedrock-agent delete-agent-version`
- boto3: `delete_agent_version` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteAgentVersion`
- Idempotent

Request (`DeleteAgentVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the version belongs to. |
| `agentVersion` | string | uri | yes | pattern `^[0-9]{1,5}$` | The version of the agent to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, this value is `false` and deletion is stopped if the resource is in use. If you set it to `true`, the resource will be deleted even if the resource is in use. |

Response (`DeleteAgentVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the version belongs to. |
| `agentVersion` | string | body | pattern `^[0-9]{1,5}$` | The version that was deleted. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | body |  | The status of the agent version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteDataSource`

- Deletes a data source from a knowledge base.
- HTTP: `DELETE /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}` (success 202)
- CLI: `aws bedrock-agent delete-data-source`
- boto3: `delete_data_source` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteDataSource`
- Idempotent

Request (`DeleteDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base from which to delete the data source. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source to delete. |

Response (`DeleteDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to which the data source that was deleted belonged. |
| `dataSourceId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source that was deleted. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The status of the data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteFlow`

- Deletes a flow.
- HTTP: `DELETE /flows/{flowIdentifier}/` (success 200)
- CLI: `aws bedrock-agent delete-flow`
- boto3: `delete_flow` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteFlow`
- Idempotent

Request (`DeleteFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, this value is `false` and deletion is stopped if the resource is in use. If you set it to `true`, the resource will be deleted even if the resource is in use. |

Response (`DeleteFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteFlowAlias`

- Deletes an alias of a flow.
- HTTP: `DELETE /flows/{flowIdentifier}/aliases/{aliasIdentifier}` (success 200)
- CLI: `aws bedrock-agent delete-flow-alias`
- boto3: `delete_flow_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteFlowAlias`
- Idempotent

Request (`DeleteFlowAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow that the alias belongs to. |
| `aliasIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias to be deleted. |

Response (`DeleteFlowAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow that the alias belongs to. |
| `id` | string | body | pattern `^(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteFlowVersion`

- Deletes a version of a flow.
- HTTP: `DELETE /flows/{flowIdentifier}/versions/{flowVersion}/` (success 200)
- CLI: `aws bedrock-agent delete-flow-version`
- boto3: `delete_flow_version` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteFlowVersion`
- Idempotent

Request (`DeleteFlowVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow whose version that you want to delete |
| `flowVersion` | string | uri | yes | pattern `^[0-9]{1,5}$` | The version of the flow that you want to delete. |
| `skipResourceInUseCheck` | boolean | query `skipResourceInUseCheck` | no | model default `false` | By default, this value is `false` and deletion is stopped if the resource is in use. If you set it to `true`, the resource will be deleted even if the resource is in use. |

Response (`DeleteFlowVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `version` | string | body | pattern `^[0-9]{1,5}$` | The version of the flow being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteKnowledgeBase`

- Deletes a knowledge base. Before deleting a knowledge base, you should disassociate the knowledge base from any agents that it is associated with by making a [DisassociateAgentKnowledgeBase](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_DisassociateAgentKnowledgeBase.html) request.
- HTTP: `DELETE /knowledgebases/{knowledgeBaseId}` (success 202)
- CLI: `aws bedrock-agent delete-knowledge-base`
- boto3: `delete_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteKnowledgeBase`
- Idempotent

Request (`DeleteKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to delete. |

Response (`DeleteKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that was deleted. |
| `status` | [KnowledgeBaseStatus](shapes-1.md#knowledgebasestatus) | body |  | The status of the knowledge base and whether it has been successfully deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteKnowledgeBaseDocuments`

- Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. For more information, see [Ingest changes directly into a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/deleteDocuments` (success 202)
- CLI: `aws bedrock-agent delete-knowledge-base-documents`
- boto3: `delete_knowledge_base_documents` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:DeleteKnowledgeBaseDocuments`, `bedrock:StartIngestionJob`
- Idempotent

Request (`DeleteKnowledgeBaseDocumentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that is connected to the data source. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source that contains the documents. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `documentIdentifiers` | list<[DocumentIdentifier](shapes-2.md#documentidentifier)> | body | yes | length 1..10 | A list of objects, each of which contains information to identify a document to delete. |

Response (`DeleteKnowledgeBaseDocumentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentDetails` | list<[KnowledgeBaseDocumentDetail](shapes-2.md#knowledgebasedocumentdetail)> | body |  | A list of objects, each of which contains information about the documents that were deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeletePrompt`

- Deletes a prompt or a version of it, depending on whether you include the `promptVersion` field or not. For more information, see [Delete prompts from the Prompt management tool](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-delete.html) and [Delete a version of a prompt from the Prompt management tool](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html#prompt-management-versions-delete.html) in the Amazon Bedrock User Guide.
- HTTP: `DELETE /prompts/{promptIdentifier}/` (success 200)
- CLI: `aws bedrock-agent delete-prompt`
- boto3: `delete_prompt` (client `bedrock-agent`)
- IAM actions: `bedrock:DeletePrompt`
- Idempotent

Request (`DeletePromptRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `promptIdentifier` | string | uri | yes | pattern `^([0-9a-zA-Z]{10})\|(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10})(?::[0-9]{1,5})?$` | The unique identifier of the prompt. |
| `promptVersion` | string | query `promptVersion` | no | pattern `^[0-9]{1,5}$` | The version of the prompt to delete. To delete the prompt, omit this field. |

Response (`DeletePromptResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the prompt that was deleted. |
| `version` | string | body | pattern `^[0-9]{1,5}$` | The version of the prompt that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteResourcePolicy`

- Removes the resource policy associated with a knowledge base. After deletion, other AWS accounts can no longer access the knowledge base using cross-account permissions.
- HTTP: `DELETE /resourcepolicy/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent delete-resource-policy`
- boto3: `delete_resource_policy` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the knowledge base to remove the resource policy from. |
| `expectedRevisionId` | string | query `expectedRevisionId` | no | length 1..255 | The expected revision identifier of the resource policy. Use this to prevent conflicts when multiple users update the same policy concurrently. |

Response (`DeleteResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The ARN of the knowledge base that the resource policy was removed from. |
| `revisionId` | string | body | length 1..255 | The revision identifier after the resource policy was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteRetrievalInstruction`

- Deletes a retrieval instruction or a single version of it. Omit retrievalInstructionVersion to delete the retrieval instruction itself; the service rejects that request with ConflictException while the retrieval instruction has versions or while lastTransitionStatus is CREATING or UPDATING. Specify retrievalInstructionVersion to delete only that version; the retrieval instruction and its other versions are unaffected.
- HTTP: `DELETE /retrievalinstructions/{retrievalInstructionId}` (success 200)
- CLI: `aws bedrock-agent delete-retrieval-instruction`
- boto3: `delete_retrieval_instruction` (client `bedrock-agent`)
- IAM actions: `bedrock:DeleteRetrievalInstruction`
- Idempotent

Request (`DeleteRetrievalInstructionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `retrievalInstructionId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction to delete. |
| `retrievalInstructionVersion` | string | query `retrievalInstructionVersion` | no | pattern `^[1-9][0-9]{0,8}$` | The version to delete. Omit this field to delete the retrieval instruction itself, which you can do only when it has no versions; while any version exists the service rejects the request with ConflictException. You cannot delete DRAFT on its own; deleting the retrieval instruction removes it. |

Response (`DeleteRetrievalInstructionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the deleted retrieval instruction. |
| `retrievalInstructionArn` | string | body | pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$` | The ARN of the retrieval instruction. |
| `version` | string | body | pattern `^[1-9][0-9]{0,8}$` | The version that you deleted. Absent when you deleted the whole retrieval instruction. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteVpcConfiguration`

- Deletes a VPC configuration. This operation is asynchronous: it returns status `DELETING`. Poll `GetVpcConfiguration` until it returns a `ResourceNotFoundException`, indicating the configuration is deleted. Delete requests are idempotent and safe to retry.
- HTTP: `DELETE /knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}` (success 202)
- CLI: `aws bedrock-agent delete-vpc-configuration`
- boto3: `delete_vpc_configuration` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteVpcConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that owns the VPC configuration. |
| `vpcConfigurationId` | string | uri | yes | length 32..32; pattern `^[a-z0-9](?:[a-z0-9-]{30}[a-z0-9])$` | The unique identifier of the VPC configuration to delete. |

Response (`DeleteVpcConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vpcConfigurationId` | string | body | length 32..32; pattern `^[a-z0-9](?:[a-z0-9-]{30}[a-z0-9])$` | The unique identifier of the VPC configuration being deleted. |
| `status` | [VpcConfigurationStatus](shapes-3.md#vpcconfigurationstatus) | body |  | The current status of the VPC configuration. Immediately after a delete request this is `DELETING`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DisassociateAgentCollaborator`

- Disassociates an agent collaborator.
- HTTP: `DELETE /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/` (success 204)
- CLI: `aws bedrock-agent disassociate-agent-collaborator`
- boto3: `disassociate_agent_collaborator` (client `bedrock-agent`)
- IAM actions: `bedrock:DisassociateAgentCollaborator`
- Idempotent

Request (`DisassociateAgentCollaboratorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | An agent ID. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The agent's version. |
| `collaboratorId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's ID. |

Response (`DisassociateAgentCollaboratorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DisassociateAgentKnowledgeBase`

- Disassociates a knowledge base from an agent.
- HTTP: `DELETE /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/` (success 204)
- CLI: `aws bedrock-agent disassociate-agent-knowledge-base`
- boto3: `disassociate_agent_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:DisassociateAgentKnowledgeBase`
- Idempotent

Request (`DisassociateAgentKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent from which to disassociate the knowledge base. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the agent from which to disassociate the knowledge base. |
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to disassociate. |

Response (`DisassociateAgentKnowledgeBaseResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgent`

- Gets information about an agent.
- HTTP: `GET /agents/{agentId}/` (success 200)
- CLI: `aws bedrock-agent get-agent`
- boto3: `get_agent` (client `bedrock-agent`)
- IAM actions: `bedrock:GetAgent`
- Read-only

Request (`GetAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |

Response (`GetAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agent` | [Agent](shapes-2.md#agent) | body |  | Contains details about the agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgentActionGroup`

- Gets information about an action group for an agent.
- HTTP: `GET /agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/` (success 200)
- CLI: `aws bedrock-agent get-agent-action-group`
- boto3: `get_agent_action_group` (client `bedrock-agent`)
- IAM actions: `bedrock:GetAgentActionGroup`
- Read-only

Request (`GetAgentActionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent that the action group belongs to. |
| `agentVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent that the action group belongs to. |
| `actionGroupId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the action group for which to get information. |

Response (`GetAgentActionGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentActionGroup` | [AgentActionGroup](shapes-3.md#agentactiongroup) | body |  | Contains details about the action group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgentAlias`

- Gets information about an alias of an agent.
- HTTP: `GET /agents/{agentId}/agentaliases/{agentAliasId}/` (success 200)
- CLI: `aws bedrock-agent get-agent-alias`
- boto3: `get_agent_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:GetAgentAlias`
- Read-only

Request (`GetAgentAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent to which the alias to get information belongs. |
| `agentAliasId` | string | uri | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the alias for which to get information. |

Response (`GetAgentAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentAlias` | [AgentAlias](shapes-1.md#agentalias) | body |  | Contains information about the alias. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgentCollaborator`

- Retrieves information about an agent's collaborator.
- HTTP: `GET /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/` (success 200)
- CLI: `aws bedrock-agent get-agent-collaborator`
- boto3: `get_agent_collaborator` (client `bedrock-agent`)
- IAM actions: `bedrock:GetAgentCollaborator`
- Read-only

Request (`GetAgentCollaboratorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The agent's ID. |
| `agentVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The agent's version. |
| `collaboratorId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's ID. |

Response (`GetAgentCollaboratorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentCollaborator` | [AgentCollaborator](shapes-2.md#agentcollaborator) | body |  | Details about the collaborator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgentKnowledgeBase`

- Gets information about a knowledge base associated with an agent.
- HTTP: `GET /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/` (success 200)
- CLI: `aws bedrock-agent get-agent-knowledge-base`
- boto3: `get_agent_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:GetAgentKnowledgeBase`
- Read-only

Request (`GetAgentKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent with which the knowledge base is associated. |
| `agentVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent with which the knowledge base is associated. |
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base associated with the agent. |

Response (`GetAgentKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentKnowledgeBase` | [AgentKnowledgeBase](shapes-1.md#agentknowledgebase) | body |  | Contains details about a knowledge base attached to an agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAgentVersion`

- Gets details about a version of an agent.
- HTTP: `GET /agents/{agentId}/agentversions/{agentVersion}/` (success 200)
- CLI: `aws bedrock-agent get-agent-version`
- boto3: `get_agent_version` (client `bedrock-agent`)
- IAM actions: `bedrock:GetAgentVersion`
- Read-only

Request (`GetAgentVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentVersion` | string | uri | yes | pattern `^[0-9]{1,5}$` | The version of the agent. |

Response (`GetAgentVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentVersion` | [AgentVersion](shapes-2.md#agentversion) | body |  | Contains details about the version of the agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDataSource`

- Gets information about a data source.
- HTTP: `GET /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}` (success 200)
- CLI: `aws bedrock-agent get-data-source`
- boto3: `get_data_source` (client `bedrock-agent`)
- IAM actions: `bedrock:GetDataSource`
- Read-only

Request (`GetDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the data source. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source. |

Response (`GetDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | [DataSource](shapes-3.md#datasource) | body |  | Contains details about the data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFlow`

- Retrieves information about a flow. For more information, see [Manage a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-manage.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /flows/{flowIdentifier}/` (success 200)
- CLI: `aws bedrock-agent get-flow`
- boto3: `get_flow` (client `bedrock-agent`)
- IAM actions: `bedrock:GetFlow`
- Read-only

Request (`GetFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | query `includedData` | no |  | Controls the scope of data returned. Set to `METADATA_ONLY` to return only resource metadata. Set to `ALL_DATA` or omit this field to return the full response. |

Response (`GetFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the flow. |
| `description` | string | body | length 1..200 | The description of the flow. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see [Create a service row for flows](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that the flow is encrypted with. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | body |  | The status of the flow. The following statuses are possible:<br>- NotPrepared – The flow has been created or updated, but hasn't been prepared. If you just created the flow, you can't test it. If you updated the flow, the `DRAFT` version won't contain the latest changes for testing. Send a [PrepareFlow](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PrepareFlow.html) request to package the latest changes into the `DRAFT` version.<br>- Preparing – The flow is being prepared so that the `DRAFT` version contains the latest changes for testing.<br>- Prepared – The flow is prepared and the `DRAFT` version contains the latest changes for testing.<br>- Failed – The last API operation that you invoked on the flow failed. Send a [GetFlow](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetFlow.html) request and check the error message in the `validations` field. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `updatedAt` | timestamp | body |  | The time at which the flow was last updated. |
| `version` | string | body | length 5..5; pattern `^DRAFT$` | The version of the flow for which information was retrieved. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | sensitive | The definition of the nodes and connections between the nodes in the flow. |
| `validations` | list<[FlowValidation](shapes-3.md#flowvalidation)> | body | length ..100 | A list of validation error messages related to the last failed operation on the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFlowAlias`

- Retrieves information about a flow. For more information, see [Deploy a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /flows/{flowIdentifier}/aliases/{aliasIdentifier}` (success 200)
- CLI: `aws bedrock-agent get-flow-alias`
- boto3: `get_flow_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:GetFlowAlias`
- Read-only

Request (`GetFlowAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow that the alias belongs to. |
| `aliasIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias for which to retrieve information. |

Response (`GetFlowAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `description` | string | body | length 1..200 | The description of the flow. |
| `routingConfiguration` | list<[FlowAliasRoutingConfigurationListItem](shapes-1.md#flowaliasroutingconfigurationlistitem)> | body | length 1..1 | Contains information about the version that the alias is mapped to. |
| `concurrencyConfiguration` | [FlowAliasConcurrencyConfiguration](shapes-1.md#flowaliasconcurrencyconfiguration) | body |  | The configuration that specifies how nodes in the flow are executed in parallel. |
| `flowId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow that the alias belongs to. |
| `id` | string | body | pattern `^(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias of the flow. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/(TSTALIASID\|[0-9a-zA-Z]{10})$` | The Amazon Resource Name (ARN) of the flow. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `updatedAt` | timestamp | body |  | The time at which the alias was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFlowVersion`

- Retrieves information about a version of a flow. For more information, see [Deploy a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /flows/{flowIdentifier}/versions/{flowVersion}/` (success 200)
- CLI: `aws bedrock-agent get-flow-version`
- boto3: `get_flow_version` (client `bedrock-agent`)
- IAM actions: `bedrock:GetFlowVersion`
- Read-only

Request (`GetFlowVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow for which to get information. |
| `flowVersion` | string | uri | yes | pattern `^[0-9]{1,5}$` | The version of the flow for which to get information. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | query `includedData` | no |  | Controls the scope of data returned. Set to `METADATA_ONLY` to return only resource metadata. Set to `ALL_DATA` or omit this field to return the full response. |

Response (`GetFlowVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the version. |
| `description` | string | body | length 1..200 | The description of the flow. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see [Create a service role for flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that the version of the flow is encrypted with. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | body |  | The status of the flow. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `version` | string | body | pattern `^[0-9]{1,5}$` | The version of the flow for which information was retrieved. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | sensitive | The definition of the nodes and connections between nodes in the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIngestionJob`

- Gets information about a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models (LLMs) can use your data.
- HTTP: `GET /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}` (success 200)
- CLI: `aws bedrock-agent get-ingestion-job`
- boto3: `get_ingestion_job` (client `bedrock-agent`)
- IAM actions: `bedrock:GetIngestionJob`
- Read-only

Request (`GetIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the data ingestion job you want to get information on. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source for the data ingestion job you want to get information on. |
| `ingestionJobId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data ingestion job you want to get information on. |

Response (`GetIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ingestionJob` | [IngestionJob](shapes-1.md#ingestionjob) | body |  | Contains details about the data ingestion job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetKnowledgeBase`

- Gets information about a knowledge base.
- HTTP: `GET /knowledgebases/{knowledgeBaseId}` (success 200)
- CLI: `aws bedrock-agent get-knowledge-base`
- boto3: `get_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:GetKnowledgeBase`
- Read-only

Request (`GetKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base you want to get information on. |

Response (`GetKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBase` | [KnowledgeBase](shapes-3.md#knowledgebase) | body |  | Contains details about the knowledge base. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetKnowledgeBaseDocuments`

- Retrieves specific documents from a data source that is connected to a knowledge base. For more information, see [Ingest changes directly into a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/getDocuments` (success 200)
- CLI: `aws bedrock-agent get-knowledge-base-documents`
- boto3: `get_knowledge_base_documents` (client `bedrock-agent`)
- IAM actions: `bedrock:GetKnowledgeBaseDocuments`
- Read-only

Request (`GetKnowledgeBaseDocumentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that is connected to the data source. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source that contains the documents. |
| `documentIdentifiers` | list<[DocumentIdentifier](shapes-2.md#documentidentifier)> | body | yes | length 1..10 | A list of objects, each of which contains information to identify a document for which to retrieve information. |

Response (`GetKnowledgeBaseDocumentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentDetails` | list<[KnowledgeBaseDocumentDetail](shapes-2.md#knowledgebasedocumentdetail)> | body |  | A list of objects, each of which contains information about the documents that were retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetPrompt`

- Retrieves information about the working draft (`DRAFT` version) of a prompt or a version of it, depending on whether you include the `promptVersion` field or not. For more information, see [View information about prompts using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-view.html) and [View information about a version of your prompt](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html#prompt-management-versions-view.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /prompts/{promptIdentifier}/` (success 200)
- CLI: `aws bedrock-agent get-prompt`
- boto3: `get_prompt` (client `bedrock-agent`)
- IAM actions: `bedrock:GetPrompt`
- Read-only

Request (`GetPromptRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `promptIdentifier` | string | uri | yes | pattern `^([0-9a-zA-Z]{10})\|(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10})(?::[0-9]{1,5})?$` | The unique identifier of the prompt. |
| `promptVersion` | string | query `promptVersion` | no | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the prompt about which you want to retrieve information. Omit this field to return information about the working draft of the prompt. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | query `includedData` | no |  | Controls the scope of data returned. Set to `METADATA_ONLY` to return only resource metadata. Set to `ALL_DATA` or omit this field to return the full response. |

Response (`GetPromptResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the prompt. |
| `description` | string | body | length 1..200 | The descriptino of the prompt. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that the prompt is encrypted with. |
| `defaultVariant` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the default variant for the prompt. This value must match the `name` field in the relevant [PromptVariant](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html) object. |
| `variants` | list<[PromptVariant](shapes-3.md#promptvariant)> | body | length ..1; sensitive | A list of objects, each containing details about a variant of the prompt. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the prompt. |
| `arn` | string | body | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?)$` | The Amazon Resource Name (ARN) of the prompt or the prompt version (if you specified a version in the request). |
| `version` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the prompt. |
| `createdAt` | timestamp | body |  | The time at which the prompt was created. |
| `updatedAt` | timestamp | body |  | The time at which the prompt was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetResourcePolicy`

- Retrieves the resource policy associated with a knowledge base.
- HTTP: `GET /resourcepolicy/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent get-resource-policy`
- boto3: `get_resource_policy` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the knowledge base to retrieve the resource policy for. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The ARN of the knowledge base that the resource policy is associated with. |
| `policy` | string | body | length 1..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON-formatted resource policy associated with the knowledge base. |
| `revisionId` | string | body | length 1..255 | The revision identifier of the resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetRetrievalInstruction`

- Gets a retrieval instruction. Also used to poll the terminal reporting of an asynchronous create or update.
- HTTP: `GET /retrievalinstructions/{retrievalInstructionId}` (success 200)
- CLI: `aws bedrock-agent get-retrieval-instruction`
- boto3: `get_retrieval_instruction` (client `bedrock-agent`)
- IAM actions: `bedrock:GetRetrievalInstruction`
- Read-only

Request (`GetRetrievalInstructionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `retrievalInstructionId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction to get. |
| `retrievalInstructionVersion` | string | query `retrievalInstructionVersion` | no | length 1..9; pattern `^(DRAFT\|[1-9][0-9]{0,8})$` | The version to return: a version number, or DRAFT for the retrieval instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent: omitting retrievalInstructionVersion will never resolve to a numbered version. |

Response (`GetRetrievalInstructionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction. |
| `retrievalInstructionArn` | string | body | pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$` | The ARN of the retrieval instruction. |
| `name` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The name of the retrieval instruction. |
| `status` | [RetrievalInstructionStatus](shapes-2.md#retrievalinstructionstatus) | body |  | Specifies whether you can use the instruction. You can resolve only an ACTIVE instruction at retrieval time. Monotone: INACTIVE to ACTIVE once, never back. Numbered versions are always ACTIVE. |
| `lastTransitionStatus` | [RetrievalInstructionLastTransitionStatus](shapes-2.md#retrievalinstructionlasttransitionstatus) | body |  | The outcome or in-progress state of the most recent create or update. CREATING or UPDATING means the operation is still running. Independent of status. Always has a value from the create 202 onward. On a numbered version this is always CREATE_SUCCESSFUL: a version is created once, from reviewed content, and is immutable. |
| `instruction` | [RetrievalInstructionContent](shapes-2.md#retrievalinstructioncontent) | body | sensitive | The reviewed content this instruction serves — what AgenticRetrieveStream resolves while status is ACTIVE. Absent until the first create review passes. Always present on a numbered version. |
| `createdAt` | timestamp | body |  | When the retrieval instruction was created. On a numbered version, when that version was created. |
| `updatedAt` | timestamp | body |  | When the retrieval instruction was last updated. Equal to createdAt on a numbered version, which is immutable. |
| `description` | string | body | length 1..200; sensitive | A description of the retrieval instruction. On a numbered version, the description of that version. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the customer managed KMS key protecting this content, when one was supplied at create. |
| `lastTransitionStatusReasons` | list<[RetrievalInstructionFailureReason](shapes-2.md#retrievalinstructionfailurereason)> | body |  | Why the most recent create or update was rejected. One entry for each rejected field, or a single entry when the review itself failed. Each entry has a machine-readable code and a message, and names the field when it applies to one. The service includes this field only when lastTransitionStatus is CREATE_FAILED or UPDATE_FAILED. Never present on a numbered version. |
| `version` | string | body | length 1..9; pattern `^(DRAFT\|[1-9][0-9]{0,8})$` | The version this response describes: a version number, or DRAFT. |
| `latestVersion` | string | body | pattern `^[1-9][0-9]{0,8}$` | The largest version number that currently exists for this retrieval instruction, that is, the newest version you can retrieve. Present only on a DRAFT read, and only when at least one version exists. Because version numbers are never reused, deleting versions can leave gaps: this is the newest existing version, not a count and not the highest number ever created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetVpcConfiguration`

- Returns the details and current status of a single VPC configuration. Use this operation to poll for the outcome of an asynchronous create or delete.
- HTTP: `GET /knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}` (success 200)
- CLI: `aws bedrock-agent get-vpc-configuration`
- boto3: `get_vpc_configuration` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetVpcConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that owns the VPC configuration. |
| `vpcConfigurationId` | string | uri | yes | length 32..32; pattern `^[a-z0-9](?:[a-z0-9-]{30}[a-z0-9])$` | The unique identifier of the VPC configuration to retrieve. |

Response (`GetVpcConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vpcConfiguration` | [VpcConfiguration](shapes-3.md#vpcconfiguration) | body |  | The VPC configuration, including its connection settings, resolution mode, and current lifecycle status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `IngestKnowledgeBaseDocuments`

- Ingests documents directly into the knowledge base that is connected to the data source. The `dataSourceType` specified in the content for each document must match the type of the data source that you specify in the header. For more information, see [Ingest changes directly into a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html) in the Amazon Bedrock User Guide.
- HTTP: `PUT /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents` (success 202)
- CLI: `aws bedrock-agent ingest-knowledge-base-documents`
- boto3: `ingest_knowledge_base_documents` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:IngestKnowledgeBaseDocuments`, `bedrock:StartIngestionJob`
- Idempotent

Request (`IngestKnowledgeBaseDocumentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to ingest the documents into. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source connected to the knowledge base that you're adding documents to. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `documents` | list<[KnowledgeBaseDocument](shapes-3.md#knowledgebasedocument)> | body | yes | length 1..10 | A list of objects, each of which contains information about the documents to add. |

Response (`IngestKnowledgeBaseDocumentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentDetails` | list<[KnowledgeBaseDocumentDetail](shapes-2.md#knowledgebasedocumentdetail)> | body |  | A list of objects, each of which contains information about the documents that were ingested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAgentActionGroups`

- Lists the action groups for an agent and information about each one.
- HTTP: `POST /agents/{agentId}/agentversions/{agentVersion}/actiongroups/` (success 200)
- CLI: `aws bedrock-agent list-agent-action-groups`
- boto3: `list_agent_action_groups` (client `bedrock-agent`)
- IAM actions: `bedrock:ListAgentActionGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `actionGroupSummaries`
- Read-only

Request (`ListAgentActionGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListAgentActionGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actionGroupSummaries` | list<[ActionGroupSummary](shapes-1.md#actiongroupsummary)> | body | length ..10 | A list of objects, each of which contains information about an action group. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAgentAliases`

- Lists the aliases of an agent and information about each one.
- HTTP: `POST /agents/{agentId}/agentaliases/` (success 200)
- CLI: `aws bedrock-agent list-agent-aliases`
- boto3: `list_agent_aliases` (client `bedrock-agent`)
- IAM actions: `bedrock:ListAgentAliases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentAliasSummaries`
- Read-only

Request (`ListAgentAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListAgentAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentAliasSummaries` | list<[AgentAliasSummary](shapes-1.md#agentaliassummary)> | body | length ..10 | A list of objects, each of which contains information about an alias of the agent. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Availability: the model description of the service `AmazonBedrockAgentBuildTimeLambda` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `DeleteResourcePolicy`: the entry lists `bedrock:DeleteResourcePolicy`, `bedrock:PutResourcePolicy`; the actions table links `bedrock:DeleteResourcePolicy` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteResourcePolicy.html; `bedrock:PutResourcePolicy` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_PutResourcePolicy.html, so those actions are not shown; shown as "not listed" because no other action is documented for this operation | `GetResourcePolicy`: the entry lists `bedrock:GetResourcePolicy`; the actions table links `bedrock:GetResourcePolicy` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetResourePolicy.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agent/2023-06-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agent/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
