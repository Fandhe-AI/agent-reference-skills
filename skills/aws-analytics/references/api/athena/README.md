# Amazon Athena API (athena)

| Name | Description | Path |
|---|---|---|
| `BatchGetNamedQuery` | Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of query ID ... | [operations-1.md](operations-1.md#batchgetnamedquery) |
| `BatchGetPreparedStatement` | Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array of prepared ... | [operations-1.md](operations-1.md#batchgetpreparedstatement) |
| `BatchGetQueryExecution` | Returns the details of a single query execution or a list of up to 50 query executions, which you provide as an array ... | [operations-1.md](operations-1.md#batchgetqueryexecution) |
| `CancelCapacityReservation` | Cancels the capacity reservation with the specified name. | [operations-1.md](operations-1.md#cancelcapacityreservation) |
| `CreateCapacityReservation` | Creates a capacity reservation with the specified name and number of requested data processing units. | [operations-1.md](operations-1.md#createcapacityreservation) |
| `CreateDataCatalog` | Creates (registers) a data catalog with the specified name and properties. | [operations-1.md](operations-1.md#createdatacatalog) |
| `CreateNamedQuery` | Creates a named query in the specified workgroup. | [operations-1.md](operations-1.md#createnamedquery) |
| `CreateNotebook` | Creates an empty `ipynb` file in the specified Apache Spark enabled workgroup. | [operations-1.md](operations-1.md#createnotebook) |
| `CreatePreparedStatement` | Creates a prepared statement for use with SQL queries in Athena. | [operations-1.md](operations-1.md#createpreparedstatement) |
| `CreatePresignedNotebookUrl` | Gets an authentication token and the URL at which the notebook can be accessed. | [operations-1.md](operations-1.md#createpresignednotebookurl) |
| `CreateSystemTableConfiguration` | Enables system tables for the current account. | [operations-1.md](operations-1.md#createsystemtableconfiguration) |
| `CreateWorkGroup` | Creates a workgroup with the specified name. | [operations-1.md](operations-1.md#createworkgroup) |
| `DeleteCapacityReservation` | Deletes a cancelled capacity reservation. | [operations-1.md](operations-1.md#deletecapacityreservation) |
| `DeleteDataCatalog` | Deletes a data catalog. | [operations-1.md](operations-1.md#deletedatacatalog) |
| `DeleteNamedQuery` | Deletes the named query if you have access to the workgroup in which the query was saved. | [operations-1.md](operations-1.md#deletenamedquery) |
| `DeleteNotebook` | Deletes the specified notebook. | [operations-1.md](operations-1.md#deletenotebook) |
| `DeletePreparedStatement` | Deletes the prepared statement with the specified name from the specified workgroup. | [operations-1.md](operations-1.md#deletepreparedstatement) |
| `DeleteSystemTableConfiguration` | Disables system tables for the current account by deleting the account-level configuration. | [operations-1.md](operations-1.md#deletesystemtableconfiguration) |
| `DeleteWorkGroup` | Deletes the workgroup with the specified name. | [operations-1.md](operations-1.md#deleteworkgroup) |
| `ExportNotebook` | Exports the specified notebook and its metadata. | [operations-1.md](operations-1.md#exportnotebook) |
| `GetCalculationExecution` | Describes a previously submitted calculation execution. | [operations-1.md](operations-1.md#getcalculationexecution) |
| `GetCalculationExecutionCode` | Retrieves the unencrypted code that was executed for the calculation. | [operations-1.md](operations-1.md#getcalculationexecutioncode) |
| `GetCalculationExecutionStatus` | Gets the status of a current calculation. | [operations-1.md](operations-1.md#getcalculationexecutionstatus) |
| `GetCapacityAssignmentConfiguration` | Gets the capacity assignment configuration for a capacity reservation, if one exists. | [operations-1.md](operations-1.md#getcapacityassignmentconfiguration) |
| `GetCapacityReservation` | Returns information about the capacity reservation with the specified name. | [operations-1.md](operations-1.md#getcapacityreservation) |
| `GetDataCatalog` | Returns the specified data catalog. | [operations-1.md](operations-1.md#getdatacatalog) |
| `GetDatabase` | Returns a database object for the specified database and data catalog. | [operations-1.md](operations-1.md#getdatabase) |
| `GetNamedQuery` | Returns information about a single query. | [operations-1.md](operations-1.md#getnamedquery) |
| `GetNotebookMetadata` | Retrieves notebook metadata for the specified notebook ID. | [operations-1.md](operations-1.md#getnotebookmetadata) |
| `GetPreparedStatement` | Retrieves the prepared statement with the specified name from the specified workgroup. | [operations-1.md](operations-1.md#getpreparedstatement) |
| `GetQueryExecution` | Returns information about a single execution of a query if you have access to the workgroup in which the query ran. | [operations-1.md](operations-1.md#getqueryexecution) |
| `GetQueryResultStream` | Returns query results as a raw binary stream for a single query execution specified by `QueryExecutionId`. | [operations-2.md](operations-2.md#getqueryresultstream) |
| `GetQueryResults` | Streams the results of a single query execution specified by `QueryExecutionId` from the Athena query results location ... | [operations-1.md](operations-1.md#getqueryresults) |
| `GetQueryRuntimeStatistics` | Returns query execution runtime statistics related to a single execution of a query if you have access to the workgroup ... | [operations-1.md](operations-1.md#getqueryruntimestatistics) |
| `GetResourceDashboard` | Gets the Live UI/Persistence UI for a session. | [operations-1.md](operations-1.md#getresourcedashboard) |
| `GetSession` | Gets the full details of a previously created session, including the session status and configuration. | [operations-1.md](operations-1.md#getsession) |
| `GetSessionEndpoint` | Gets a connection endpoint and authentication token for a given session Id. | [operations-1.md](operations-1.md#getsessionendpoint) |
| `GetSessionStatus` | Gets the current status of a session. | [operations-1.md](operations-1.md#getsessionstatus) |
| `GetSystemTableConfiguration` | Returns the account-level system tables configuration. | [operations-1.md](operations-1.md#getsystemtableconfiguration) |
| `GetTableMetadata` | Returns table metadata for the specified catalog, database, and table. | [operations-1.md](operations-1.md#gettablemetadata) |
| `GetWorkGroup` | Returns information about the workgroup with the specified name. | [operations-1.md](operations-1.md#getworkgroup) |
| `ImportNotebook` | Imports a single `ipynb` file to a Spark enabled workgroup. | [operations-1.md](operations-1.md#importnotebook) |
| `ListApplicationDPUSizes` | Returns the supported DPU sizes for the supported application runtimes (for example, `Athena notebook version 1`). | [operations-1.md](operations-1.md#listapplicationdpusizes) |
| `ListCalculationExecutions` | Lists the calculations that have been submitted to a session in descending order. | [operations-1.md](operations-1.md#listcalculationexecutions) |
| `ListCapacityReservations` | Lists the capacity reservations for the current account. | [operations-1.md](operations-1.md#listcapacityreservations) |
| `ListDataCatalogs` | Lists the data catalogs in the current Amazon Web Services account. | [operations-1.md](operations-1.md#listdatacatalogs) |
| `ListDatabases` | Lists the databases in the specified data catalog. | [operations-1.md](operations-1.md#listdatabases) |
| `ListEngineVersions` | Returns a list of engine versions that are available to choose from, including the Auto option. | [operations-1.md](operations-1.md#listengineversions) |
| `ListExecutors` | Lists, in descending order, the executors that joined a session. | [operations-1.md](operations-1.md#listexecutors) |
| `ListNamedQueries` | Provides a list of available query IDs only for queries saved in the specified workgroup. | [operations-1.md](operations-1.md#listnamedqueries) |
| `ListNotebookMetadata` | Displays the notebook files for the specified workgroup in paginated format. | [operations-1.md](operations-1.md#listnotebookmetadata) |
| `ListNotebookSessions` | Lists, in descending order, the sessions that have been created in a notebook that are in an active state like ... | [operations-1.md](operations-1.md#listnotebooksessions) |
| `ListPreparedStatements` | Lists the prepared statements in the specified workgroup. | [operations-1.md](operations-1.md#listpreparedstatements) |
| `ListQueryExecutions` | Provides a list of available query execution IDs for the queries in the specified workgroup. | [operations-1.md](operations-1.md#listqueryexecutions) |
| `ListSessions` | Lists the sessions in a workgroup that are in an active state like `CREATING`, `CREATED`, `IDLE`, or `BUSY`. | [operations-1.md](operations-1.md#listsessions) |
| `ListSystemTableStatuses` | Lists the system tables that the account-level configuration activates, along with whether each is currently enabled. | [operations-1.md](operations-1.md#listsystemtablestatuses) |
| `ListTableMetadata` | Lists the metadata for the tables in the specified data catalog database. | [operations-1.md](operations-1.md#listtablemetadata) |
| `ListTagsForResource` | Lists the tags associated with an Athena resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListWorkGroups` | Lists available workgroups for the account. | [operations-1.md](operations-1.md#listworkgroups) |
| `PutCapacityAssignmentConfiguration` | Puts a new capacity assignment configuration for a specified capacity reservation. | [operations-2.md](operations-2.md#putcapacityassignmentconfiguration) |
| `StartCalculationExecution` | Submits calculations for execution within a session. | [operations-2.md](operations-2.md#startcalculationexecution) |
| `StartQueryExecution` | Runs the SQL query statements contained in the `Query`. | [operations-2.md](operations-2.md#startqueryexecution) |
| `StartSession` | Creates a session for running calculations within a workgroup. | [operations-2.md](operations-2.md#startsession) |
| `StopCalculationExecution` | Requests the cancellation of a calculation. | [operations-2.md](operations-2.md#stopcalculationexecution) |
| `StopQueryExecution` | Stops a query execution. | [operations-2.md](operations-2.md#stopqueryexecution) |
| `TagResource` | Adds one or more tags to an Athena resource. | [operations-2.md](operations-2.md#tagresource) |
| `TerminateSession` | Terminates an active session. | [operations-2.md](operations-2.md#terminatesession) |
| `UntagResource` | Removes one or more tags from an Athena resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateCapacityReservation` | Updates the number of requested data processing units for the capacity reservation with the specified name. | [operations-2.md](operations-2.md#updatecapacityreservation) |
| `UpdateDataCatalog` | Updates the data catalog that has the specified name. | [operations-2.md](operations-2.md#updatedatacatalog) |
| `UpdateNamedQuery` | Updates a NamedQuery object. | [operations-2.md](operations-2.md#updatenamedquery) |
| `UpdateNotebook` | Updates the contents of a Spark notebook. | [operations-2.md](operations-2.md#updatenotebook) |
| `UpdateNotebookMetadata` | Updates the metadata for a notebook. | [operations-2.md](operations-2.md#updatenotebookmetadata) |
| `UpdatePreparedStatement` | Updates a prepared statement. | [operations-2.md](operations-2.md#updatepreparedstatement) |
| `UpdateSystemTableConfiguration` | Updates the account-level system tables configuration. | [operations-2.md](operations-2.md#updatesystemtableconfiguration) |
| `UpdateWorkGroup` | Updates the workgroup with the specified name. | [operations-2.md](operations-2.md#updateworkgroup) |
| Data types | Structures, unions, enums and errors referenced by the operations of `athena`. | [shapes-1.md](shapes-1.md) |
