# AWS Lake Formation API (lakeformation)

| Name | Description | Path |
|---|---|---|
| `AddLFTagsToResource` | Attaches one or more LF-tags to an existing resource. | [operations-1.md](operations-1.md#addlftagstoresource) |
| `AnalyzeAccess` | Returns the effective access of a principal on a resource, and the Lake Formation permissions and row-level security ... | [operations-2.md](operations-2.md#analyzeaccess) |
| `AssumeDecoratedRoleWithSAML` | Allows a caller to assume an IAM role decorated as the SAML user specified in the SAML assertion included in the ... | [operations-1.md](operations-1.md#assumedecoratedrolewithsaml) |
| `AttachRLSPolicy` | Attaches a row-level security policy to a resource for a principal. | [operations-1.md](operations-1.md#attachrlspolicy) |
| `BatchGrantPermissions` | Batch operation to grant permissions to the principal. | [operations-1.md](operations-1.md#batchgrantpermissions) |
| `BatchRevokePermissions` | Batch operation to revoke permissions from the principal. | [operations-1.md](operations-1.md#batchrevokepermissions) |
| `CancelTransaction` | Attempts to cancel the specified transaction. | [operations-1.md](operations-1.md#canceltransaction) |
| `CommitTransaction` | Attempts to commit the specified transaction. | [operations-1.md](operations-1.md#committransaction) |
| `CreateDataCellsFilter` | Creates a data cell filter to allow one to grant access to certain columns on certain rows. | [operations-1.md](operations-1.md#createdatacellsfilter) |
| `CreateLFTag` | Creates an LF-tag with the specified name and values. | [operations-1.md](operations-1.md#createlftag) |
| `CreateLFTagExpression` | Creates a new LF-Tag expression with the provided name, description, catalog ID, and expression body. | [operations-1.md](operations-1.md#createlftagexpression) |
| `CreateLakeFormationIdentityCenterConfiguration` | Creates an IAM Identity Center connection with Lake Formation to allow IAM Identity Center users and groups to access ... | [operations-1.md](operations-1.md#createlakeformationidentitycenterconfiguration) |
| `CreateLakeFormationOptIn` | Enforce Lake Formation permissions for the given databases, tables, and principals. | [operations-1.md](operations-1.md#createlakeformationoptin) |
| `CreateRLSPolicy` | Creates a row-level security (RLS) policy. | [operations-1.md](operations-1.md#createrlspolicy) |
| `DeleteDataCellsFilter` | Deletes a data cell filter. | [operations-1.md](operations-1.md#deletedatacellsfilter) |
| `DeleteLFTag` | Deletes an LF-tag by its key name. | [operations-1.md](operations-1.md#deletelftag) |
| `DeleteLFTagExpression` | Deletes the LF-Tag expression. | [operations-1.md](operations-1.md#deletelftagexpression) |
| `DeleteLakeFormationIdentityCenterConfiguration` | Deletes an IAM Identity Center connection with Lake Formation. | [operations-1.md](operations-1.md#deletelakeformationidentitycenterconfiguration) |
| `DeleteLakeFormationOptIn` | Remove the Lake Formation permissions enforcement of the given databases, tables, and principals. | [operations-1.md](operations-1.md#deletelakeformationoptin) |
| `DeleteObjectsOnCancel` | For a specific governed table, provides a list of Amazon S3 objects that will be written during the current transaction ... | [operations-1.md](operations-1.md#deleteobjectsoncancel) |
| `DeleteRLSPolicy` | Deletes a row-level security policy. | [operations-1.md](operations-1.md#deleterlspolicy) |
| `DeregisterResource` | Deregisters the resource as managed by the Data Catalog. | [operations-1.md](operations-1.md#deregisterresource) |
| `DescribeLakeFormationIdentityCenterConfiguration` | Retrieves the instance ARN and application ARN for the connection. | [operations-1.md](operations-1.md#describelakeformationidentitycenterconfiguration) |
| `DescribeResource` | Retrieves the current data access role for the given resource registered in Lake Formation. | [operations-1.md](operations-1.md#describeresource) |
| `DescribeTransaction` | Returns the details of a single transaction. | [operations-1.md](operations-1.md#describetransaction) |
| `DetachRLSPolicy` | Detaches a row-level security policy from a resource for a principal. | [operations-1.md](operations-1.md#detachrlspolicy) |
| `ExtendTransaction` | Indicates to the service that the specified transaction is still active and should not be treated as idle and aborted. | [operations-1.md](operations-1.md#extendtransaction) |
| `GetDataCellsFilter` | Returns a data cells filter. | [operations-1.md](operations-1.md#getdatacellsfilter) |
| `GetDataLakePrincipal` | Returns the identity of the invoking principal. | [operations-1.md](operations-1.md#getdatalakeprincipal) |
| `GetDataLakeSettings` | Retrieves the list of the data lake administrators of a Lake Formation-managed data lake. | [operations-1.md](operations-1.md#getdatalakesettings) |
| `GetEffectivePermissionsForPath` | Returns the Lake Formation permissions for a specified table or database resource located at a path in Amazon S3. | [operations-1.md](operations-1.md#geteffectivepermissionsforpath) |
| `GetGlueFunctionSessionContext` | Returns a session context for one or more user-defined functions that an integrated analytics engine runs together in a ... | [operations-1.md](operations-1.md#getgluefunctionsessioncontext) |
| `GetLFTag` | Returns an LF-tag definition. | [operations-1.md](operations-1.md#getlftag) |
| `GetLFTagExpression` | Returns the details about the LF-Tag expression. | [operations-1.md](operations-1.md#getlftagexpression) |
| `GetQueryState` | Returns the state of a query previously submitted. | [operations-1.md](operations-1.md#getquerystate) |
| `GetQueryStatistics` | Retrieves statistics on the planning and execution of a query. | [operations-1.md](operations-1.md#getquerystatistics) |
| `GetRLSPolicy` | Returns the definition of a row-level security policy, including its attachment columns and filter expression. | [operations-1.md](operations-1.md#getrlspolicy) |
| `GetResourceLFTags` | Returns the LF-tags applied to a resource. | [operations-1.md](operations-1.md#getresourcelftags) |
| `GetTableObjects` | Returns the set of Amazon S3 objects that make up the specified governed table. | [operations-1.md](operations-1.md#gettableobjects) |
| `GetTemporaryDataLocationCredentials` | Allows a user or application in a secure environment to access data in a specific Amazon S3 location registered with ... | [operations-1.md](operations-1.md#gettemporarydatalocationcredentials) |
| `GetTemporaryGlueFunctionCredentials` | Returns temporary credentials that you can use to download the artifacts of a user-defined function whose ... | [operations-1.md](operations-1.md#gettemporarygluefunctioncredentials) |
| `GetTemporaryGluePartitionCredentials` | This API is identical to `GetTemporaryTableCredentials` except that this is used when the target Data Catalog resource ... | [operations-1.md](operations-1.md#gettemporarygluepartitioncredentials) |
| `GetTemporaryGlueTableCredentials` | Allows a caller in a secure environment to assume a role with permission to access Amazon S3. | [operations-1.md](operations-1.md#gettemporarygluetablecredentials) |
| `GetWorkUnitResults` | Returns the work units resulting from the query. | [operations-1.md](operations-1.md#getworkunitresults) |
| `GetWorkUnits` | Retrieves the work units generated by the `StartQueryPlanning` operation. | [operations-1.md](operations-1.md#getworkunits) |
| `GrantPermissions` | Grants permissions to the principal to access metadata in the Data Catalog and data organized in underlying data ... | [operations-1.md](operations-1.md#grantpermissions) |
| `ListDataCellsFilter` | Lists all the data cell filters on a table. | [operations-1.md](operations-1.md#listdatacellsfilter) |
| `ListLFTagExpressions` | Returns the LF-Tag expressions in caller’s account filtered based on caller's permissions. | [operations-1.md](operations-1.md#listlftagexpressions) |
| `ListLFTags` | Lists LF-tags that the requester has permission to view. | [operations-1.md](operations-1.md#listlftags) |
| `ListLakeFormationOptIns` | Retrieve the current list of resources and principals that are opt in to enforce Lake Formation permissions. | [operations-1.md](operations-1.md#listlakeformationoptins) |
| `ListPermissions` | Returns a list of the principal permissions on the resource, filtered by the permissions of the caller. | [operations-1.md](operations-1.md#listpermissions) |
| `ListRLSPolicies` | Lists the row-level security policies in the Data Catalog. | [operations-1.md](operations-1.md#listrlspolicies) |
| `ListRLSPolicyAttachments` | Lists the row-level security policy attachments in the Data Catalog. | [operations-1.md](operations-1.md#listrlspolicyattachments) |
| `ListResources` | Lists the resources registered to be managed by the Data Catalog. | [operations-1.md](operations-1.md#listresources) |
| `ListTableStorageOptimizers` | Returns the configuration of all storage optimizers associated with a specified table. | [operations-1.md](operations-1.md#listtablestorageoptimizers) |
| `ListTransactions` | Returns metadata about transactions and their status. | [operations-1.md](operations-1.md#listtransactions) |
| `PutDataLakeSettings` | Sets the list of data lake administrators who have admin privileges on all resources managed by Lake Formation. | [operations-1.md](operations-1.md#putdatalakesettings) |
| `RegisterResource` | Registers the resource as managed by the Data Catalog. | [operations-1.md](operations-1.md#registerresource) |
| `RemoveLFTagsFromResource` | Removes an LF-tag from the resource. | [operations-1.md](operations-1.md#removelftagsfromresource) |
| `RevokePermissions` | Revokes permissions to the principal to access metadata in the Data Catalog and data organized in underlying data ... | [operations-1.md](operations-1.md#revokepermissions) |
| `SearchDatabasesByLFTags` | This operation allows a search on `DATABASE` resources by `TagCondition`. | [operations-2.md](operations-2.md#searchdatabasesbylftags) |
| `SearchTablesByLFTags` | This operation allows a search on `TABLE` resources by `LFTag`s. | [operations-2.md](operations-2.md#searchtablesbylftags) |
| `StartQueryPlanning` | Submits a request to process a query statement. | [operations-2.md](operations-2.md#startqueryplanning) |
| `StartTransaction` | Starts a new transaction and returns its transaction ID. | [operations-2.md](operations-2.md#starttransaction) |
| `UpdateDataCellsFilter` | Updates a data cell filter. | [operations-2.md](operations-2.md#updatedatacellsfilter) |
| `UpdateLFTag` | Updates the list of possible values for the specified LF-tag key. | [operations-2.md](operations-2.md#updatelftag) |
| `UpdateLFTagExpression` | Updates the name of the LF-Tag expression to the new description and expression body provided. | [operations-2.md](operations-2.md#updatelftagexpression) |
| `UpdateLakeFormationIdentityCenterConfiguration` | Updates the IAM Identity Center connection parameters. | [operations-2.md](operations-2.md#updatelakeformationidentitycenterconfiguration) |
| `UpdateRLSPolicy` | Updates the filter expression of an existing row-level security policy. | [operations-2.md](operations-2.md#updaterlspolicy) |
| `UpdateResource` | Updates the data access role used for vending access to the given (registered) resource in Lake Formation. | [operations-2.md](operations-2.md#updateresource) |
| `UpdateTableObjects` | Updates the manifest of Amazon S3 objects that make up the specified governed table. | [operations-2.md](operations-2.md#updatetableobjects) |
| `UpdateTableStorageOptimizer` | Updates the configuration of the storage optimizers for a table. | [operations-2.md](operations-2.md#updatetablestorageoptimizer) |
| Data types | Structures, unions, enums and errors referenced by the operations of `lakeformation`. | [shapes-1.md](shapes-1.md) |
