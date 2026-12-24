# Agents for Amazon Bedrock API (bedrock-agent)

| Name | Description | Path |
|---|---|---|
| `AssociateAgentCollaborator` | Makes an agent a collaborator for another agent. | [operations-1.md](operations-1.md#associateagentcollaborator) |
| `AssociateAgentKnowledgeBase` | Associates a knowledge base with an agent. | [operations-1.md](operations-1.md#associateagentknowledgebase) |
| `CreateAgent` | Creates an agent that orchestrates interactions between foundation models, data sources, software applications, user ... | [operations-1.md](operations-1.md#createagent) |
| `CreateAgentActionGroup` | Creates an action group for an agent. | [operations-1.md](operations-1.md#createagentactiongroup) |
| `CreateAgentAlias` | Creates an alias of an agent that can be used to deploy the agent. | [operations-1.md](operations-1.md#createagentalias) |
| `CreateDataSource` | Connects a knowledge base to a data source. | [operations-1.md](operations-1.md#createdatasource) |
| `CreateFlow` | Creates a prompt flow that you can use to send an input through various steps to yield an output. | [operations-1.md](operations-1.md#createflow) |
| `CreateFlowAlias` | Creates an alias of a flow for deployment. | [operations-1.md](operations-1.md#createflowalias) |
| `CreateFlowVersion` | Creates a version of the flow that you can deploy. | [operations-1.md](operations-1.md#createflowversion) |
| `CreateKnowledgeBase` | Creates a knowledge base. | [operations-1.md](operations-1.md#createknowledgebase) |
| `CreatePrompt` | Creates a prompt in your prompt library that you can add to a flow. | [operations-1.md](operations-1.md#createprompt) |
| `CreatePromptVersion` | Creates a static snapshot of your prompt that can be deployed to production. | [operations-1.md](operations-1.md#createpromptversion) |
| `CreateRetrievalInstruction` | Creates a new retrieval instruction. | [operations-1.md](operations-1.md#createretrievalinstruction) |
| `CreateRetrievalInstructionVersion` | Creates an immutable numbered version from the retrieval instruction's current reviewed content. | [operations-1.md](operations-1.md#createretrievalinstructionversion) |
| `CreateVpcConfiguration` | Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. | [operations-1.md](operations-1.md#createvpcconfiguration) |
| `DeleteAgent` | Deletes an agent. | [operations-1.md](operations-1.md#deleteagent) |
| `DeleteAgentActionGroup` | Deletes an action group in an agent. | [operations-1.md](operations-1.md#deleteagentactiongroup) |
| `DeleteAgentAlias` | Deletes an alias of an agent. | [operations-1.md](operations-1.md#deleteagentalias) |
| `DeleteAgentVersion` | Deletes a version of an agent. | [operations-1.md](operations-1.md#deleteagentversion) |
| `DeleteDataSource` | Deletes a data source from a knowledge base. | [operations-1.md](operations-1.md#deletedatasource) |
| `DeleteFlow` | Deletes a flow. | [operations-1.md](operations-1.md#deleteflow) |
| `DeleteFlowAlias` | Deletes an alias of a flow. | [operations-1.md](operations-1.md#deleteflowalias) |
| `DeleteFlowVersion` | Deletes a version of a flow. | [operations-1.md](operations-1.md#deleteflowversion) |
| `DeleteKnowledgeBase` | Deletes a knowledge base. | [operations-1.md](operations-1.md#deleteknowledgebase) |
| `DeleteKnowledgeBaseDocuments` | Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. | [operations-1.md](operations-1.md#deleteknowledgebasedocuments) |
| `DeletePrompt` | Deletes a prompt or a version of it, depending on whether you include the `promptVersion` field or not. | [operations-1.md](operations-1.md#deleteprompt) |
| `DeleteResourcePolicy` | Removes the resource policy associated with a knowledge base. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteRetrievalInstruction` | Deletes a retrieval instruction or a single version of it. | [operations-1.md](operations-1.md#deleteretrievalinstruction) |
| `DeleteVpcConfiguration` | Deletes a VPC configuration. | [operations-1.md](operations-1.md#deletevpcconfiguration) |
| `DisassociateAgentCollaborator` | Disassociates an agent collaborator. | [operations-1.md](operations-1.md#disassociateagentcollaborator) |
| `DisassociateAgentKnowledgeBase` | Disassociates a knowledge base from an agent. | [operations-1.md](operations-1.md#disassociateagentknowledgebase) |
| `GetAgent` | Gets information about an agent. | [operations-1.md](operations-1.md#getagent) |
| `GetAgentActionGroup` | Gets information about an action group for an agent. | [operations-1.md](operations-1.md#getagentactiongroup) |
| `GetAgentAlias` | Gets information about an alias of an agent. | [operations-1.md](operations-1.md#getagentalias) |
| `GetAgentCollaborator` | Retrieves information about an agent's collaborator. | [operations-1.md](operations-1.md#getagentcollaborator) |
| `GetAgentKnowledgeBase` | Gets information about a knowledge base associated with an agent. | [operations-1.md](operations-1.md#getagentknowledgebase) |
| `GetAgentVersion` | Gets details about a version of an agent. | [operations-1.md](operations-1.md#getagentversion) |
| `GetDataSource` | Gets information about a data source. | [operations-1.md](operations-1.md#getdatasource) |
| `GetFlow` | Retrieves information about a flow. | [operations-1.md](operations-1.md#getflow) |
| `GetFlowAlias` | Retrieves information about a flow. | [operations-1.md](operations-1.md#getflowalias) |
| `GetFlowVersion` | Retrieves information about a version of a flow. | [operations-1.md](operations-1.md#getflowversion) |
| `GetIngestionJob` | Gets information about a data ingestion job. | [operations-1.md](operations-1.md#getingestionjob) |
| `GetKnowledgeBase` | Gets information about a knowledge base. | [operations-1.md](operations-1.md#getknowledgebase) |
| `GetKnowledgeBaseDocuments` | Retrieves specific documents from a data source that is connected to a knowledge base. | [operations-1.md](operations-1.md#getknowledgebasedocuments) |
| `GetPrompt` | Retrieves information about the working draft (`DRAFT` version) of a prompt or a version of it, depending on whether ... | [operations-1.md](operations-1.md#getprompt) |
| `GetResourcePolicy` | Retrieves the resource policy associated with a knowledge base. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `GetRetrievalInstruction` | Gets a retrieval instruction. | [operations-1.md](operations-1.md#getretrievalinstruction) |
| `GetVpcConfiguration` | Returns the details and current status of a single VPC configuration. | [operations-1.md](operations-1.md#getvpcconfiguration) |
| `IngestKnowledgeBaseDocuments` | Ingests documents directly into the knowledge base that is connected to the data source. | [operations-1.md](operations-1.md#ingestknowledgebasedocuments) |
| `ListAgentActionGroups` | Lists the action groups for an agent and information about each one. | [operations-1.md](operations-1.md#listagentactiongroups) |
| `ListAgentAliases` | Lists the aliases of an agent and information about each one. | [operations-1.md](operations-1.md#listagentaliases) |
| `ListAgentCollaborators` | Retrieve a list of an agent's collaborators. | [operations-2.md](operations-2.md#listagentcollaborators) |
| `ListAgentKnowledgeBases` | Lists knowledge bases associated with an agent and information about each one. | [operations-2.md](operations-2.md#listagentknowledgebases) |
| `ListAgentVersions` | Lists the versions of an agent and information about each version. | [operations-2.md](operations-2.md#listagentversions) |
| `ListAgents` | Lists the agents belonging to an account and information about each agent. | [operations-2.md](operations-2.md#listagents) |
| `ListDataSources` | Lists the data sources in a knowledge base and information about each one. | [operations-2.md](operations-2.md#listdatasources) |
| `ListFlowAliases` | Returns a list of aliases for a flow. | [operations-2.md](operations-2.md#listflowaliases) |
| `ListFlowVersions` | Returns a list of information about each flow. | [operations-2.md](operations-2.md#listflowversions) |
| `ListFlows` | Returns a list of flows and information about each flow. | [operations-2.md](operations-2.md#listflows) |
| `ListIngestionJobs` | Lists the data ingestion jobs for a data source. | [operations-2.md](operations-2.md#listingestionjobs) |
| `ListKnowledgeBaseDocuments` | Retrieves all the documents contained in a data source that is connected to a knowledge base. | [operations-2.md](operations-2.md#listknowledgebasedocuments) |
| `ListKnowledgeBases` | Lists the knowledge bases in an account. | [operations-2.md](operations-2.md#listknowledgebases) |
| `ListPrompts` | Returns either information about the working draft (`DRAFT` version) of each prompt in an account, or information about ... | [operations-2.md](operations-2.md#listprompts) |
| `ListRetrievalInstructionVersions` | Lists the numbered versions of a retrieval instruction, newest first. | [operations-2.md](operations-2.md#listretrievalinstructionversions) |
| `ListRetrievalInstructions` | Lists the retrieval instructions in the caller's account. | [operations-2.md](operations-2.md#listretrievalinstructions) |
| `ListTagsForResource` | List all the tags for the resource you specify. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListVpcConfigurations` | Returns a paginated list of the VPC configurations for a knowledge base. | [operations-2.md](operations-2.md#listvpcconfigurations) |
| `PrepareAgent` | Creates a `DRAFT` version of the agent that can be used for internal testing. | [operations-2.md](operations-2.md#prepareagent) |
| `PrepareFlow` | Prepares the `DRAFT` version of a flow so that it can be invoked. | [operations-2.md](operations-2.md#prepareflow) |
| `PutResourcePolicy` | Associates a resource policy with a knowledge base. | [operations-2.md](operations-2.md#putresourcepolicy) |
| `StartIngestionJob` | Begins a data ingestion job. | [operations-2.md](operations-2.md#startingestionjob) |
| `StopIngestionJob` | Stops a currently running data ingestion job. | [operations-2.md](operations-2.md#stopingestionjob) |
| `TagResource` | Associate tags with a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Remove tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAgent` | Updates the configuration of an agent. | [operations-2.md](operations-2.md#updateagent) |
| `UpdateAgentActionGroup` | Updates the configuration for an action group for an agent. | [operations-2.md](operations-2.md#updateagentactiongroup) |
| `UpdateAgentAlias` | Updates configurations for an alias of an agent. | [operations-2.md](operations-2.md#updateagentalias) |
| `UpdateAgentCollaborator` | Updates an agent's collaborator. | [operations-2.md](operations-2.md#updateagentcollaborator) |
| `UpdateAgentKnowledgeBase` | Updates the configuration for a knowledge base that has been associated with an agent. | [operations-2.md](operations-2.md#updateagentknowledgebase) |
| `UpdateDataSource` | Updates the configurations for a data source connector. | [operations-2.md](operations-2.md#updatedatasource) |
| `UpdateFlow` | Modifies a flow. | [operations-2.md](operations-2.md#updateflow) |
| `UpdateFlowAlias` | Modifies the alias of a flow. | [operations-2.md](operations-2.md#updateflowalias) |
| `UpdateKnowledgeBase` | Updates the configuration of a knowledge base with the fields that you specify. | [operations-2.md](operations-2.md#updateknowledgebase) |
| `UpdatePrompt` | Modifies a prompt in your prompt library. | [operations-2.md](operations-2.md#updateprompt) |
| `UpdateRetrievalInstruction` | Updates the content of a retrieval instruction. | [operations-2.md](operations-2.md#updateretrievalinstruction) |
| `ValidateFlowDefinition` | Validates the definition of a flow. | [operations-2.md](operations-2.md#validateflowdefinition) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent`. | [shapes-3.md](shapes-3.md) |

## Notes

- Availability: the model description of the service `AmazonBedrockAgentBuildTimeLambda` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html)." (Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json).
