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
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `bedrock-agent`. | [shapes-3.md](shapes-3.md) |
