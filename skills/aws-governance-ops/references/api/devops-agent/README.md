# AWS DevOps Agent Service API (devops-agent)

| Name | Description | Path |
|---|---|---|
| `AssociateService` | Adds a specific service association to an AgentSpace. | [operations-1.md](operations-1.md#associateservice) |
| `CreateAgentSpace` | Creates a new AgentSpace with the specified name and description. | [operations-1.md](operations-1.md#createagentspace) |
| `CreateAsset` | Creates a new asset in the specified agent space | [operations-1.md](operations-1.md#createasset) |
| `CreateAssetFile` | Creates a file in an asset | [operations-1.md](operations-1.md#createassetfile) |
| `CreateBacklogTask` | Creates a new backlog task in the specified agent space | [operations-1.md](operations-1.md#createbacklogtask) |
| `CreateChat` | Creates a new chat execution in the specified agent space | [operations-1.md](operations-1.md#createchat) |
| `CreatePrivateConnection` | Creates a Private Connection to a target resource. | [operations-1.md](operations-1.md#createprivateconnection) |
| `CreateTrigger` | Creates a new Trigger in the specified agent space | [operations-1.md](operations-1.md#createtrigger) |
| `DeleteAgentSpace` | Deletes an AgentSpace. | [operations-1.md](operations-1.md#deleteagentspace) |
| `DeleteAsset` | Deletes an asset and all its files from the specified agent space | [operations-1.md](operations-1.md#deleteasset) |
| `DeleteAssetFile` | Deletes a file from an asset | [operations-1.md](operations-1.md#deleteassetfile) |
| `DeletePrivateConnection` | Deletes a Private Connection. | [operations-1.md](operations-1.md#deleteprivateconnection) |
| `DeleteTrigger` | Deletes a Trigger from the specified agent space | [operations-1.md](operations-1.md#deletetrigger) |
| `DeregisterService` | Deregister a service | [operations-1.md](operations-1.md#deregisterservice) |
| `DescribePrivateConnection` | Retrieves details of an existing Private Connection. | [operations-1.md](operations-1.md#describeprivateconnection) |
| `DisableOperatorApp` | Disable the Operator App for the specified AgentSpace | [operations-1.md](operations-1.md#disableoperatorapp) |
| `DisassociateService` | Deletes a specific service association from an AgentSpace. | [operations-1.md](operations-1.md#disassociateservice) |
| `EnableOperatorApp` | Enable the Operator App to access the given AgentSpace | [operations-1.md](operations-1.md#enableoperatorapp) |
| `GetAccountUsage` | Retrieves monthly account usage metrics and limits for the AWS account. | [operations-1.md](operations-1.md#getaccountusage) |
| `GetAgentSpace` | Retrieves detailed information about a specific AgentSpace. | [operations-1.md](operations-1.md#getagentspace) |
| `GetAsset` | Gets an asset from the specified agent space | [operations-1.md](operations-1.md#getasset) |
| `GetAssetContent` | Gets an asset's content as a zip bundle | [operations-1.md](operations-1.md#getassetcontent) |
| `GetAssetFile` | Gets a file from an asset | [operations-1.md](operations-1.md#getassetfile) |
| `GetAssociation` | Retrieves given associations configured for a specific AgentSpace. | [operations-1.md](operations-1.md#getassociation) |
| `GetBacklogTask` | Gets a backlog task for the specified agent space and task id | [operations-1.md](operations-1.md#getbacklogtask) |
| `GetChat` | Retrieves the details of a chat execution, including its execution ID, summary, timestamps, and archive status. | [operations-1.md](operations-1.md#getchat) |
| `GetOperatorApp` | Get the full auth configuration of operator including any enabled auth flow | [operations-1.md](operations-1.md#getoperatorapp) |
| `GetRecommendation` | Retrieves a specific recommendation by its ID | [operations-1.md](operations-1.md#getrecommendation) |
| `GetService` | Retrieves given service by it's unique identifier | [operations-1.md](operations-1.md#getservice) |
| `GetTrigger` | Gets a Trigger from the specified agent space | [operations-1.md](operations-1.md#gettrigger) |
| `ListAgentSpaces` | Lists all AgentSpaces with optional pagination. | [operations-1.md](operations-1.md#listagentspaces) |
| `ListAssetFiles` | Lists files in an asset | [operations-1.md](operations-1.md#listassetfiles) |
| `ListAssetTypes` | Lists the supported asset types | [operations-1.md](operations-1.md#listassettypes) |
| `ListAssetVersions` | Lists versions of an asset in the specified agent space | [operations-1.md](operations-1.md#listassetversions) |
| `ListAssets` | Lists assets in the specified agent space | [operations-1.md](operations-1.md#listassets) |
| `ListAssociations` | List all associations for given AgentSpace | [operations-1.md](operations-1.md#listassociations) |
| `ListBacklogTasks` | Lists backlog tasks in the specified agent space with optional filtering and sorting | [operations-1.md](operations-1.md#listbacklogtasks) |
| `ListChats` | Retrieves a paginated list of the user's recent chat executions | [operations-1.md](operations-1.md#listchats) |
| `ListExecutions` | List executions | [operations-1.md](operations-1.md#listexecutions) |
| `ListGoals` | Lists goals in the specified agent space with optional filtering | [operations-1.md](operations-1.md#listgoals) |
| `ListJournalRecords` | List journal records for a specific execution | [operations-1.md](operations-1.md#listjournalrecords) |
| `ListPendingMessages` | List pending messages for a specific execution. | [operations-1.md](operations-1.md#listpendingmessages) |
| `ListPrivateConnections` | Lists all Private Connections in the caller's account. | [operations-1.md](operations-1.md#listprivateconnections) |
| `ListRecommendations` | Lists recommendations for the specified agent space | [operations-1.md](operations-1.md#listrecommendations) |
| `ListServices` | List a list of registered service on the account level. | [operations-1.md](operations-1.md#listservices) |
| `ListTagsForResource` | Lists tags for the specified AWS DevOps Agent resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTriggers` | Lists Triggers in the specified agent space | [operations-1.md](operations-1.md#listtriggers) |
| `ListWebhooks` | List all webhooks for given Association | [operations-1.md](operations-1.md#listwebhooks) |
| `RegisterService` | This operation registers the specified service | [operations-1.md](operations-1.md#registerservice) |
| `SendMessage` | Sends a chat message and streams the response for the specified agent space execution | [operations-1.md](operations-1.md#sendmessage) |
| `TagResource` | Adds or overwrites tags for the specified AWS DevOps Agent resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from the specified AWS DevOps Agent resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAgentSpace` | Updates the information of an existing AgentSpace. | [operations-1.md](operations-1.md#updateagentspace) |
| `UpdateApprovalAction` | Updates an approval request with the terminal decision (APPROVED or REJECTED). | [operations-1.md](operations-1.md#updateapprovalaction) |
| `UpdateAsset` | Updates an asset in the specified agent space | [operations-1.md](operations-1.md#updateasset) |
| `UpdateAssetFile` | Updates a file in an asset | [operations-2.md](operations-2.md#updateassetfile) |
| `UpdateAssociation` | Partially updates the configuration of an existing service association for an AgentSpace. | [operations-2.md](operations-2.md#updateassociation) |
| `UpdateBacklogTask` | Update an existing backlog task. | [operations-2.md](operations-2.md#updatebacklogtask) |
| `UpdateChat` | Updates a chat execution. | [operations-2.md](operations-2.md#updatechat) |
| `UpdateGoal` | Update an existing goal | [operations-2.md](operations-2.md#updategoal) |
| `UpdateOperatorAppIdpConfig` | Update the external Identity Provider configuration for the Operator App | [operations-2.md](operations-2.md#updateoperatorappidpconfig) |
| `UpdatePrivateConnectionCertificate` | Updates the certificate associated with a Private Connection. | [operations-2.md](operations-2.md#updateprivateconnectioncertificate) |
| `UpdateRecommendation` | Updates an existing recommendation with new content, status, or metadata | [operations-2.md](operations-2.md#updaterecommendation) |
| `UpdateTrigger` | Updates the status of an existing Trigger | [operations-2.md](operations-2.md#updatetrigger) |
| `ValidateAwsAssociations` | Validates an aws association and set status and returns a 204 No Content response on success. | [operations-2.md](operations-2.md#validateawsassociations) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `devops-agent`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `devops-agent`. | [shapes-2.md](shapes-2.md) |
