# AWS EntityResolution API (entityresolution)

| Name | Description | Path |
|---|---|---|
| `AddPolicyStatement` | Adds a policy statement object. | [operations-1.md](operations-1.md#addpolicystatement) |
| `BatchDeleteUniqueId` | Deletes multiple unique IDs in a matching workflow. | [operations-1.md](operations-1.md#batchdeleteuniqueid) |
| `CreateIdMappingWorkflow` | Creates an `IdMappingWorkflow` object which stores the configuration of the data processing job to be run. | [operations-1.md](operations-1.md#createidmappingworkflow) |
| `CreateIdNamespace` | Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to use it. | [operations-1.md](operations-1.md#createidnamespace) |
| `CreateMatchingWorkflow` | Creates a matching workflow that defines the configuration for a data processing job. | [operations-1.md](operations-1.md#creatematchingworkflow) |
| `CreateSchemaMapping` | Creates a schema mapping, which defines the schema of the input customer records table. | [operations-1.md](operations-1.md#createschemamapping) |
| `DeleteIdMappingWorkflow` | Deletes the `IdMappingWorkflow` with a given name. | [operations-1.md](operations-1.md#deleteidmappingworkflow) |
| `DeleteIdNamespace` | Deletes the `IdNamespace` with a given name. | [operations-1.md](operations-1.md#deleteidnamespace) |
| `DeleteMatchingWorkflow` | Deletes the `MatchingWorkflow` with a given name. | [operations-1.md](operations-1.md#deletematchingworkflow) |
| `DeletePolicyStatement` | Deletes the policy statement. | [operations-1.md](operations-1.md#deletepolicystatement) |
| `DeleteSchemaMapping` | Deletes the `SchemaMapping` with a given name. | [operations-1.md](operations-1.md#deleteschemamapping) |
| `GenerateMatchId` | Generates or retrieves Match IDs for records using a rule-based matching workflow. | [operations-1.md](operations-1.md#generatematchid) |
| `GetIdMappingJob` | Returns the status, metrics, and errors (if there are any) that are associated with a job. | [operations-1.md](operations-1.md#getidmappingjob) |
| `GetIdMappingWorkflow` | Returns the `IdMappingWorkflow` with a given name, if it exists. | [operations-1.md](operations-1.md#getidmappingworkflow) |
| `GetIdNamespace` | Returns the `IdNamespace` with a given name, if it exists. | [operations-1.md](operations-1.md#getidnamespace) |
| `GetMatchId` | Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based matching ... | [operations-1.md](operations-1.md#getmatchid) |
| `GetMatchingJob` | Returns the status, metrics, and errors (if there are any) that are associated with a job. | [operations-1.md](operations-1.md#getmatchingjob) |
| `GetMatchingWorkflow` | Returns the `MatchingWorkflow` with a given name, if it exists. | [operations-1.md](operations-1.md#getmatchingworkflow) |
| `GetPolicy` | Returns the resource-based policy. | [operations-1.md](operations-1.md#getpolicy) |
| `GetProviderService` | Returns the `ProviderService` of a given name. | [operations-1.md](operations-1.md#getproviderservice) |
| `GetSchemaMapping` | Returns the SchemaMapping of a given name. | [operations-1.md](operations-1.md#getschemamapping) |
| `ListIdMappingJobs` | Lists all ID mapping jobs for a given workflow. | [operations-1.md](operations-1.md#listidmappingjobs) |
| `ListIdMappingWorkflows` | Returns a list of all the `IdMappingWorkflows` that have been created for an Amazon Web Services account. | [operations-1.md](operations-1.md#listidmappingworkflows) |
| `ListIdNamespaces` | Returns a list of all ID namespaces. | [operations-1.md](operations-1.md#listidnamespaces) |
| `ListMatchingJobs` | Lists all jobs for a given workflow. | [operations-1.md](operations-1.md#listmatchingjobs) |
| `ListMatchingWorkflows` | Returns a list of all the `MatchingWorkflows` that have been created for an Amazon Web Services account. | [operations-1.md](operations-1.md#listmatchingworkflows) |
| `ListProviderServices` | Returns a list of all the `ProviderServices` that are available in this Amazon Web Services Region. | [operations-1.md](operations-1.md#listproviderservices) |
| `ListSchemaMappings` | Returns a list of all the `SchemaMappings` that have been created for an Amazon Web Services account. | [operations-1.md](operations-1.md#listschemamappings) |
| `ListTagsForResource` | Displays the tags associated with an Entity Resolution resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutPolicy` | Updates the resource-based policy. | [operations-1.md](operations-1.md#putpolicy) |
| `StartIdMappingJob` | Starts the `IdMappingJob` of a workflow. | [operations-1.md](operations-1.md#startidmappingjob) |
| `StartMatchingJob` | Starts the `MatchingJob` of a workflow. | [operations-1.md](operations-1.md#startmatchingjob) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified Entity Resolution resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateIdMappingWorkflow` | Updates an existing `IdMappingWorkflow`. | [operations-1.md](operations-1.md#updateidmappingworkflow) |
| `UpdateIdNamespace` | Updates an existing ID namespace. | [operations-1.md](operations-1.md#updateidnamespace) |
| `UpdateMatchingWorkflow` | Updates an existing matching workflow. | [operations-1.md](operations-1.md#updatematchingworkflow) |
| `UpdateSchemaMapping` | Updates a schema mapping. | [operations-1.md](operations-1.md#updateschemamapping) |
| Data types | Structures, unions, enums and errors referenced by the operations of `entityresolution`. | [shapes-1.md](shapes-1.md) |
