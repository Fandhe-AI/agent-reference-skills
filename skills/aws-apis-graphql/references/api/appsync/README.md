# AWS AppSync API (appsync)

| Name | Description | Path |
|---|---|---|
| `AssociateApi` | Maps an endpoint to your custom domain. | [operations-1.md](operations-1.md#associateapi) |
| `AssociateMergedGraphqlApi` | Creates an association between a Merged API and source API using the source API's identifier. | [operations-1.md](operations-1.md#associatemergedgraphqlapi) |
| `AssociateSourceGraphqlApi` | Creates an association between a Merged API and source API using the Merged API's identifier. | [operations-1.md](operations-1.md#associatesourcegraphqlapi) |
| `CreateApi` | Creates an `Api` object. | [operations-1.md](operations-1.md#createapi) |
| `CreateApiCache` | Creates a cache for the GraphQL API. | [operations-1.md](operations-1.md#createapicache) |
| `CreateApiKey` | Creates a unique key that you can distribute to clients who invoke your API. | [operations-1.md](operations-1.md#createapikey) |
| `CreateChannelNamespace` | Creates a `ChannelNamespace` for an `Api`. | [operations-1.md](operations-1.md#createchannelnamespace) |
| `CreateDataSource` | Creates a `DataSource` object. | [operations-1.md](operations-1.md#createdatasource) |
| `CreateDomainName` | Creates a custom `DomainName` object. | [operations-1.md](operations-1.md#createdomainname) |
| `CreateFunction` | Creates a `Function` object. | [operations-1.md](operations-1.md#createfunction) |
| `CreateGraphqlApi` | Creates a `GraphqlApi` object. | [operations-1.md](operations-1.md#creategraphqlapi) |
| `CreateResolver` | Creates a `Resolver` object. | [operations-1.md](operations-1.md#createresolver) |
| `CreateType` | Creates a `Type` object. | [operations-1.md](operations-1.md#createtype) |
| `DeleteApi` | Deletes an `Api` object | [operations-1.md](operations-1.md#deleteapi) |
| `DeleteApiCache` | Deletes an `ApiCache` object. | [operations-1.md](operations-1.md#deleteapicache) |
| `DeleteApiKey` | Deletes an API key. | [operations-1.md](operations-1.md#deleteapikey) |
| `DeleteChannelNamespace` | Deletes a `ChannelNamespace`. | [operations-1.md](operations-1.md#deletechannelnamespace) |
| `DeleteDataSource` | Deletes a `DataSource` object. | [operations-1.md](operations-1.md#deletedatasource) |
| `DeleteDomainName` | Deletes a custom `DomainName` object. | [operations-1.md](operations-1.md#deletedomainname) |
| `DeleteFunction` | Deletes a `Function`. | [operations-1.md](operations-1.md#deletefunction) |
| `DeleteGraphqlApi` | Deletes a `GraphqlApi` object. | [operations-1.md](operations-1.md#deletegraphqlapi) |
| `DeleteResolver` | Deletes a `Resolver` object. | [operations-1.md](operations-1.md#deleteresolver) |
| `DeleteType` | Deletes a `Type` object. | [operations-1.md](operations-1.md#deletetype) |
| `DisassociateApi` | Removes an `ApiAssociation` object from a custom domain. | [operations-1.md](operations-1.md#disassociateapi) |
| `DisassociateMergedGraphqlApi` | Deletes an association between a Merged API and source API using the source API's identifier and the association ID. | [operations-1.md](operations-1.md#disassociatemergedgraphqlapi) |
| `DisassociateSourceGraphqlApi` | Deletes an association between a Merged API and source API using the Merged API's identifier and the association ID. | [operations-1.md](operations-1.md#disassociatesourcegraphqlapi) |
| `EvaluateCode` | Evaluates the given code and returns the response. | [operations-1.md](operations-1.md#evaluatecode) |
| `EvaluateMappingTemplate` | Evaluates a given template and returns the response. | [operations-1.md](operations-1.md#evaluatemappingtemplate) |
| `FlushApiCache` | Flushes an `ApiCache` object. | [operations-1.md](operations-1.md#flushapicache) |
| `GetApi` | Retrieves an `Api` object. | [operations-1.md](operations-1.md#getapi) |
| `GetApiAssociation` | Retrieves an `ApiAssociation` object. | [operations-1.md](operations-1.md#getapiassociation) |
| `GetApiCache` | Retrieves an `ApiCache` object. | [operations-1.md](operations-1.md#getapicache) |
| `GetChannelNamespace` | Retrieves the channel namespace for a specified `Api`. | [operations-1.md](operations-1.md#getchannelnamespace) |
| `GetDataSource` | Retrieves a `DataSource` object. | [operations-1.md](operations-1.md#getdatasource) |
| `GetDataSourceIntrospection` | Retrieves the record of an existing introspection. | [operations-1.md](operations-1.md#getdatasourceintrospection) |
| `GetDomainName` | Retrieves a custom `DomainName` object. | [operations-1.md](operations-1.md#getdomainname) |
| `GetFunction` | Get a `Function`. | [operations-1.md](operations-1.md#getfunction) |
| `GetGraphqlApi` | Retrieves a `GraphqlApi` object. | [operations-1.md](operations-1.md#getgraphqlapi) |
| `GetGraphqlApiEnvironmentVariables` | Retrieves the list of environmental variable key-value pairs associated with an API by its ID value. | [operations-1.md](operations-1.md#getgraphqlapienvironmentvariables) |
| `GetIntrospectionSchema` | Retrieves the introspection schema for a GraphQL API. | [operations-1.md](operations-1.md#getintrospectionschema) |
| `GetResolver` | Retrieves a `Resolver` object. | [operations-1.md](operations-1.md#getresolver) |
| `GetSchemaCreationStatus` | Retrieves the current status of a schema creation operation. | [operations-1.md](operations-1.md#getschemacreationstatus) |
| `GetSourceApiAssociation` | Retrieves a `SourceApiAssociation` object. | [operations-1.md](operations-1.md#getsourceapiassociation) |
| `GetType` | Retrieves a `Type` object. | [operations-1.md](operations-1.md#gettype) |
| `ListApiKeys` | Lists the API keys for a given API. | [operations-1.md](operations-1.md#listapikeys) |
| `ListApis` | Lists the APIs in your AppSync account. | [operations-1.md](operations-1.md#listapis) |
| `ListChannelNamespaces` | Lists the channel namespaces for a specified `Api`. | [operations-1.md](operations-1.md#listchannelnamespaces) |
| `ListDataSources` | Lists the data sources for a given API. | [operations-1.md](operations-1.md#listdatasources) |
| `ListDomainNames` | Lists multiple custom domain names. | [operations-1.md](operations-1.md#listdomainnames) |
| `ListFunctions` | List multiple functions. | [operations-1.md](operations-1.md#listfunctions) |
| `ListGraphqlApis` | Lists your GraphQL APIs. | [operations-1.md](operations-1.md#listgraphqlapis) |
| `ListResolvers` | Lists the resolvers for a given API and type. | [operations-1.md](operations-1.md#listresolvers) |
| `ListResolversByFunction` | List the resolvers that are associated with a specific function. | [operations-1.md](operations-1.md#listresolversbyfunction) |
| `ListSourceApiAssociations` | Lists the `SourceApiAssociationSummary` data. | [operations-1.md](operations-1.md#listsourceapiassociations) |
| `ListTagsForResource` | Lists the tags for a resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTypes` | Lists the types for a given API. | [operations-1.md](operations-1.md#listtypes) |
| `ListTypesByAssociation` | Lists `Type` objects by the source API association ID. | [operations-1.md](operations-1.md#listtypesbyassociation) |
| `PutGraphqlApiEnvironmentVariables` | Creates a list of environmental variables in an API by its ID value. | [operations-1.md](operations-1.md#putgraphqlapienvironmentvariables) |
| `StartDataSourceIntrospection` | Creates a new introspection. | [operations-1.md](operations-1.md#startdatasourceintrospection) |
| `StartSchemaCreation` | Adds a new schema to your GraphQL API. | [operations-2.md](operations-2.md#startschemacreation) |
| `StartSchemaMerge` | Initiates a merge operation. | [operations-2.md](operations-2.md#startschemamerge) |
| `TagResource` | Tags a resource with user-supplied tags. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Untags a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateApi` | Updates an `Api`. | [operations-2.md](operations-2.md#updateapi) |
| `UpdateApiCache` | Updates the cache for the GraphQL API. | [operations-2.md](operations-2.md#updateapicache) |
| `UpdateApiKey` | Updates an API key. | [operations-2.md](operations-2.md#updateapikey) |
| `UpdateChannelNamespace` | Updates a `ChannelNamespace` associated with an `Api`. | [operations-2.md](operations-2.md#updatechannelnamespace) |
| `UpdateDataSource` | Updates a `DataSource` object. | [operations-2.md](operations-2.md#updatedatasource) |
| `UpdateDomainName` | Updates a custom `DomainName` object. | [operations-2.md](operations-2.md#updatedomainname) |
| `UpdateFunction` | Updates a `Function` object. | [operations-2.md](operations-2.md#updatefunction) |
| `UpdateGraphqlApi` | Updates a `GraphqlApi` object. | [operations-2.md](operations-2.md#updategraphqlapi) |
| `UpdateResolver` | Updates a `Resolver` object. | [operations-2.md](operations-2.md#updateresolver) |
| `UpdateSourceApiAssociation` | Updates some of the configuration choices of a particular source API association. | [operations-2.md](operations-2.md#updatesourceapiassociation) |
| `UpdateType` | Updates a `Type` object. | [operations-2.md](operations-2.md#updatetype) |
| Data types | Structures, unions, enums and errors referenced by the operations of `appsync`. | [shapes-1.md](shapes-1.md) |
