# AWS Glue API (glue)

| Name | Description | Path |
|---|---|---|
| `AssociateGlossaryTerms` | Associates one or more glossary terms with an asset in Glue Data Catalog. | [operations-1.md](operations-1.md#associateglossaryterms) |
| `BatchCreatePartition` | Creates one or more partitions in a batch operation. | [operations-1.md](operations-1.md#batchcreatepartition) |
| `BatchDeleteConnection` | Deletes a list of connection definitions from the Data Catalog. | [operations-1.md](operations-1.md#batchdeleteconnection) |
| `BatchDeletePartition` | Deletes one or more partitions in a batch operation. | [operations-1.md](operations-1.md#batchdeletepartition) |
| `BatchDeleteTable` | Deletes multiple tables at once. | [operations-1.md](operations-1.md#batchdeletetable) |
| `BatchDeleteTableVersion` | Deletes a specified batch of versions of a table. | [operations-1.md](operations-1.md#batchdeletetableversion) |
| `BatchGetBlueprints` | Retrieves information about a list of blueprints. | [operations-1.md](operations-1.md#batchgetblueprints) |
| `BatchGetCrawlers` | Returns a list of resource metadata for a given list of crawler names. | [operations-1.md](operations-1.md#batchgetcrawlers) |
| `BatchGetCustomEntityTypes` | Retrieves the details for the custom patterns specified by a list of names. | [operations-1.md](operations-1.md#batchgetcustomentitytypes) |
| `BatchGetDataQualityResult` | Retrieves a list of data quality results for the specified result IDs. | [operations-1.md](operations-1.md#batchgetdataqualityresult) |
| `BatchGetDataQualityResultV2` | Retrieves a list of data quality results for the specified result IDs. | [operations-1.md](operations-1.md#batchgetdataqualityresultv2) |
| `BatchGetDataQualityRulesetEvaluationRun` | Retrieves the details of multiple evaluation runs in a single request. | [operations-1.md](operations-1.md#batchgetdataqualityrulesetevaluationrun) |
| `BatchGetDevEndpoints` | Returns a list of resource metadata for a given list of development endpoint names. | [operations-1.md](operations-1.md#batchgetdevendpoints) |
| `BatchGetIterableForms` | Retrieves multiple items from an iterable form on an asset in Glue Data Catalog in a single request. | [operations-1.md](operations-1.md#batchgetiterableforms) |
| `BatchGetJobs` | Returns a list of resource metadata for a given list of job names. | [operations-1.md](operations-1.md#batchgetjobs) |
| `BatchGetPartition` | Retrieves partitions in a batch request. | [operations-1.md](operations-1.md#batchgetpartition) |
| `BatchGetTableOptimizer` | Returns the configuration for the specified table optimizers. | [operations-1.md](operations-1.md#batchgettableoptimizer) |
| `BatchGetTriggers` | Returns a list of resource metadata for a given list of trigger names. | [operations-1.md](operations-1.md#batchgettriggers) |
| `BatchGetWorkflows` | Returns a list of resource metadata for a given list of workflow names. | [operations-1.md](operations-1.md#batchgetworkflows) |
| `BatchPutDataQualityStatisticAnnotation` | Annotate datapoints over time for a specific data quality statistic. | [operations-1.md](operations-1.md#batchputdataqualitystatisticannotation) |
| `BatchStopJobRun` | Stops one or more job runs for a specified job definition. | [operations-1.md](operations-1.md#batchstopjobrun) |
| `BatchUpdatePartition` | Updates one or more partitions in a batch operation. | [operations-1.md](operations-1.md#batchupdatepartition) |
| `CancelDataQualityRuleRecommendationRun` | Cancels the specified recommendation run that was being used to generate rules. | [operations-1.md](operations-1.md#canceldataqualityrulerecommendationrun) |
| `CancelDataQualityRulesetEvaluationRun` | Cancels a run where a ruleset is being evaluated against a data source. | [operations-1.md](operations-1.md#canceldataqualityrulesetevaluationrun) |
| `CancelMLTaskRun` | Cancels (stops) a task run. | [operations-1.md](operations-1.md#cancelmltaskrun) |
| `CancelStatement` | Cancels the statement. | [operations-1.md](operations-1.md#cancelstatement) |
| `CheckSchemaVersionValidity` | Validates the supplied schema. | [operations-1.md](operations-1.md#checkschemaversionvalidity) |
| `CreateBlueprint` | Registers a blueprint with Glue. | [operations-1.md](operations-1.md#createblueprint) |
| `CreateCatalog` | Creates a new catalog in the Glue Data Catalog. | [operations-1.md](operations-1.md#createcatalog) |
| `CreateClassifier` | Creates a classifier in the user's account. | [operations-1.md](operations-1.md#createclassifier) |
| `CreateColumnStatisticsTaskSettings` | Creates settings for a column statistics task. | [operations-1.md](operations-1.md#createcolumnstatisticstasksettings) |
| `CreateConnection` | Creates a connection definition in the Data Catalog. | [operations-1.md](operations-1.md#createconnection) |
| `CreateCrawler` | Creates a new crawler with specified targets, role, configuration, and optional schedule. | [operations-1.md](operations-1.md#createcrawler) |
| `CreateCustomEntityType` | Creates a custom pattern that is used to detect sensitive data across the columns and rows of your structured data. | [operations-1.md](operations-1.md#createcustomentitytype) |
| `CreateDataQualityEvaluationConfig` | Creates a data quality evaluation configuration, which evaluates the data quality of a collection of tables in the Glue ... | [operations-1.md](operations-1.md#createdataqualityevaluationconfig) |
| `CreateDataQualityRuleset` | Creates a data quality ruleset with DQDL rules applied to a specified Glue table. | [operations-1.md](operations-1.md#createdataqualityruleset) |
| `CreateDatabase` | Creates a new database in a Data Catalog. | [operations-1.md](operations-1.md#createdatabase) |
| `CreateDevEndpoint` | Creates a new development endpoint. | [operations-1.md](operations-1.md#createdevendpoint) |
| `CreateGlossary` | Creates a business glossary in Glue Data Catalog. | [operations-1.md](operations-1.md#createglossary) |
| `CreateGlossaryTerm` | Creates a glossary term within a business glossary in Glue Data Catalog. | [operations-1.md](operations-1.md#createglossaryterm) |
| `CreateGlueIdentityCenterConfiguration` | Creates a new Glue Identity Center configuration to enable integration between Glue and Amazon Web Services IAM ... | [operations-1.md](operations-1.md#createglueidentitycenterconfiguration) |
| `CreateIntegration` | Creates a Zero-ETL integration in the caller's account between two resources with Amazon Resource Names (ARNs): the ... | [operations-1.md](operations-1.md#createintegration) |
| `CreateIntegrationResourceProperty` | This API can be used for setting up the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN ... | [operations-1.md](operations-1.md#createintegrationresourceproperty) |
| `CreateIntegrationTableProperties` | This API is used to provide optional override properties for the the tables that need to be replicated. | [operations-1.md](operations-1.md#createintegrationtableproperties) |
| `CreateJob` | Creates a new job definition. | [operations-1.md](operations-1.md#createjob) |
| `CreateMLTransform` | Creates an Glue machine learning transform. | [operations-1.md](operations-1.md#createmltransform) |
| `CreatePartition` | Creates a new partition. | [operations-1.md](operations-1.md#createpartition) |
| `CreatePartitionIndex` | Creates a specified partition index in an existing table. | [operations-1.md](operations-1.md#createpartitionindex) |
| `CreateRegistry` | Creates a new registry which may be used to hold a collection of schemas. | [operations-1.md](operations-1.md#createregistry) |
| `CreateSchema` | Creates a new schema set and registers the schema definition. | [operations-1.md](operations-1.md#createschema) |
| `CreateScript` | Transforms a directed acyclic graph (DAG) into code. | [operations-1.md](operations-1.md#createscript) |
| `CreateSecurityConfiguration` | Creates a new security configuration. | [operations-1.md](operations-1.md#createsecurityconfiguration) |
| `CreateSession` | Creates a new session. | [operations-1.md](operations-1.md#createsession) |
| `CreateTable` | Creates a new table definition in the Data Catalog. | [operations-1.md](operations-1.md#createtable) |
| `CreateTableOptimizer` | Creates a new table optimizer for a specific function. | [operations-2.md](operations-2.md#createtableoptimizer) |
| `CreateTrigger` | Creates a new trigger. | [operations-2.md](operations-2.md#createtrigger) |
| `CreateUsageProfile` | Creates an Glue usage profile. | [operations-2.md](operations-2.md#createusageprofile) |
| `CreateUserDefinedFunction` | Creates a new function definition in the Data Catalog. | [operations-2.md](operations-2.md#createuserdefinedfunction) |
| `CreateWorkflow` | Creates a new workflow. | [operations-2.md](operations-2.md#createworkflow) |
| `DeleteAsset` | Deletes an asset from Glue Data Catalog. | [operations-2.md](operations-2.md#deleteasset) |
| `DeleteAttachment` | Deletes a form attachment from an asset in Glue Data Catalog. | [operations-2.md](operations-2.md#deleteattachment) |
| `DeleteBlueprint` | Deletes an existing blueprint. | [operations-2.md](operations-2.md#deleteblueprint) |
| `DeleteCatalog` | Removes the specified catalog from the Glue Data Catalog. | [operations-2.md](operations-2.md#deletecatalog) |
| `DeleteClassifier` | Removes a classifier from the Data Catalog. | [operations-2.md](operations-2.md#deleteclassifier) |
| `DeleteColumnStatisticsForPartition` | Delete the partition column statistics of a column. | [operations-2.md](operations-2.md#deletecolumnstatisticsforpartition) |
| `DeleteColumnStatisticsForTable` | Retrieves table statistics of columns. | [operations-2.md](operations-2.md#deletecolumnstatisticsfortable) |
| `DeleteColumnStatisticsTaskSettings` | Deletes settings for a column statistics task. | [operations-2.md](operations-2.md#deletecolumnstatisticstasksettings) |
| `DeleteConnection` | Deletes a connection from the Data Catalog. | [operations-2.md](operations-2.md#deleteconnection) |
| `DeleteConnectionType` | Deletes a custom connection type in Glue. | [operations-2.md](operations-2.md#deleteconnectiontype) |
| `DeleteCrawler` | Removes a specified crawler from the Glue Data Catalog, unless the crawler state is `RUNNING`. | [operations-2.md](operations-2.md#deletecrawler) |
| `DeleteCustomEntityType` | Deletes a custom pattern by specifying its name. | [operations-2.md](operations-2.md#deletecustomentitytype) |
| `DeleteDataQualityEvaluationConfig` | Deletes a data quality evaluation configuration. | [operations-2.md](operations-2.md#deletedataqualityevaluationconfig) |
| `DeleteDataQualityRuleset` | Deletes a data quality ruleset. | [operations-2.md](operations-2.md#deletedataqualityruleset) |
| `DeleteDatabase` | Removes a specified database from a Data Catalog. | [operations-2.md](operations-2.md#deletedatabase) |
| `DeleteDevEndpoint` | Deletes a specified development endpoint. | [operations-2.md](operations-2.md#deletedevendpoint) |
| `DeleteFormType` | Deletes a form type from Glue Data Catalog. | [operations-2.md](operations-2.md#deleteformtype) |
| `DeleteGlossary` | Deletes a business glossary from Glue Data Catalog. | [operations-2.md](operations-2.md#deleteglossary) |
| `DeleteGlossaryTerm` | Deletes a glossary term from Glue Data Catalog. | [operations-2.md](operations-2.md#deleteglossaryterm) |
| `DeleteGlueIdentityCenterConfiguration` | Deletes the existing Glue Identity Center configuration, removing the integration between Glue and Amazon Web Services ... | [operations-2.md](operations-2.md#deleteglueidentitycenterconfiguration) |
| `DeleteIntegration` | Deletes the specified Zero-ETL integration. | [operations-2.md](operations-2.md#deleteintegration) |
| `DeleteIntegrationResourceProperty` | This API is used for deleting the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN (for ... | [operations-2.md](operations-2.md#deleteintegrationresourceproperty) |
| `DeleteIntegrationTableProperties` | Deletes the table properties that have been created for the tables that need to be replicated. | [operations-2.md](operations-2.md#deleteintegrationtableproperties) |
| `DeleteJob` | Deletes a specified job definition. | [operations-2.md](operations-2.md#deletejob) |
| `DeleteMLTransform` | Deletes an Glue machine learning transform. | [operations-2.md](operations-2.md#deletemltransform) |
| `DeletePartition` | Deletes a specified partition. | [operations-2.md](operations-2.md#deletepartition) |
| `DeletePartitionIndex` | Deletes a specified partition index from an existing table. | [operations-2.md](operations-2.md#deletepartitionindex) |
| `DeleteRegistry` | Delete the entire registry including schema and all of its versions. | [operations-2.md](operations-2.md#deleteregistry) |
| `DeleteResourcePolicy` | Deletes a specified policy. | [operations-2.md](operations-2.md#deleteresourcepolicy) |
| `DeleteSchema` | Deletes the entire schema set, including the schema set and all of its versions. | [operations-2.md](operations-2.md#deleteschema) |
| `DeleteSchemaVersions` | Remove versions from the specified schema. | [operations-2.md](operations-2.md#deleteschemaversions) |
| `DeleteSecurityConfiguration` | Deletes a specified security configuration. | [operations-2.md](operations-2.md#deletesecurityconfiguration) |
| `DeleteSession` | Deletes the session. | [operations-2.md](operations-2.md#deletesession) |
| `DeleteTable` | Removes a table definition from the Data Catalog. | [operations-2.md](operations-2.md#deletetable) |
| `DeleteTableOptimizer` | Deletes an optimizer and all associated metadata for a table. | [operations-2.md](operations-2.md#deletetableoptimizer) |
| `DeleteTableVersion` | Deletes a specified version of a table. | [operations-2.md](operations-2.md#deletetableversion) |
| `DeleteTrigger` | Deletes a specified trigger. | [operations-2.md](operations-2.md#deletetrigger) |
| `DeleteUsageProfile` | Deletes the Glue specified usage profile. | [operations-2.md](operations-2.md#deleteusageprofile) |
| `DeleteUserDefinedFunction` | Deletes an existing function definition from the Data Catalog. | [operations-2.md](operations-2.md#deleteuserdefinedfunction) |
| `DeleteWorkflow` | Deletes a workflow. | [operations-2.md](operations-2.md#deleteworkflow) |
| `DescribeConnectionType` | The `DescribeConnectionType` API provides full details of the supported options for a given connection type in Glue. | [operations-2.md](operations-2.md#describeconnectiontype) |
| `DescribeEntity` | Provides details regarding the entity used with the connection type, with a description of the data model for each ... | [operations-2.md](operations-2.md#describeentity) |
| `DescribeInboundIntegrations` | Returns a list of inbound integrations for the specified integration. | [operations-2.md](operations-2.md#describeinboundintegrations) |
| `DescribeIntegrations` | The API is used to retrieve a list of integrations. | [operations-2.md](operations-2.md#describeintegrations) |
| `DisassociateGlossaryTerms` | Removes the association of one or more glossary terms from an asset in Glue Data Catalog. | [operations-2.md](operations-2.md#disassociateglossaryterms) |
| `GetAsset` | Retrieves the metadata for an asset in Glue Data Catalog, including its forms, additional attachments, and associated ... | [operations-2.md](operations-2.md#getasset) |
| `GetAssetType` | Retrieves an asset type in Glue Data Catalog by its identifier. | [operations-2.md](operations-2.md#getassettype) |
| `GetBlueprint` | Retrieves the details of a blueprint. | [operations-2.md](operations-2.md#getblueprint) |
| `GetBlueprintRun` | Retrieves the details of a blueprint run. | [operations-2.md](operations-2.md#getblueprintrun) |
| `GetBlueprintRuns` | Retrieves the details of blueprint runs for a specified blueprint. | [operations-2.md](operations-2.md#getblueprintruns) |
| `GetCatalog` | The name of the Catalog to retrieve. | [operations-2.md](operations-2.md#getcatalog) |
| `GetCatalogDiscovery` | Retrieves the catalog discovery mode for the Glue Data Catalog in your account, and any problems with the last change ... | [operations-2.md](operations-2.md#getcatalogdiscovery) |
| `GetCatalogImportStatus` | Retrieves the status of a migration operation. | [operations-2.md](operations-2.md#getcatalogimportstatus) |
| `GetCatalogs` | Retrieves all catalogs defined in a catalog in the Glue Data Catalog. | [operations-2.md](operations-2.md#getcatalogs) |
| `GetClassifier` | Retrieve a classifier by name. | [operations-2.md](operations-2.md#getclassifier) |
| `GetClassifiers` | Lists all classifier objects in the Data Catalog. | [operations-2.md](operations-2.md#getclassifiers) |
| `GetColumnStatisticsForPartition` | Retrieves partition statistics of columns. | [operations-2.md](operations-2.md#getcolumnstatisticsforpartition) |
| `GetColumnStatisticsForTable` | Retrieves table statistics of columns. | [operations-3.md](operations-3.md#getcolumnstatisticsfortable) |
| `GetColumnStatisticsTaskRun` | Get the associated metadata/information for a task run, given a task run ID. | [operations-3.md](operations-3.md#getcolumnstatisticstaskrun) |
| `GetColumnStatisticsTaskRuns` | Retrieves information about all runs associated with the specified table. | [operations-3.md](operations-3.md#getcolumnstatisticstaskruns) |
| `GetColumnStatisticsTaskSettings` | Gets settings for a column statistics task. | [operations-3.md](operations-3.md#getcolumnstatisticstasksettings) |
| `GetConnection` | Retrieves a connection definition from the Data Catalog. | [operations-3.md](operations-3.md#getconnection) |
| `GetConnections` | Retrieves a list of connection definitions from the Data Catalog. | [operations-3.md](operations-3.md#getconnections) |
| `GetCrawler` | Retrieves metadata for a specified crawler. | [operations-3.md](operations-3.md#getcrawler) |
| `GetCrawlerMetrics` | Retrieves metrics about specified crawlers. | [operations-3.md](operations-3.md#getcrawlermetrics) |
| `GetCrawlers` | Retrieves metadata for all crawlers defined in the customer account. | [operations-3.md](operations-3.md#getcrawlers) |
| `GetCustomEntityType` | Retrieves the details of a custom pattern by specifying its name. | [operations-3.md](operations-3.md#getcustomentitytype) |
| `GetDashboardUrl` | Retrieves the URL for the Spark monitoring dashboard for a Glue resource. | [operations-3.md](operations-3.md#getdashboardurl) |
| `GetDataCatalogEncryptionSettings` | Retrieves the security configuration for a specified catalog. | [operations-3.md](operations-3.md#getdatacatalogencryptionsettings) |
| `GetDataCatalogExportConfiguration` | Retrieves the current export configuration for the Glue Data Catalog. | [operations-3.md](operations-3.md#getdatacatalogexportconfiguration) |
| `GetDataQualityEvaluationConfig` | Retrieves a data quality evaluation configuration. | [operations-3.md](operations-3.md#getdataqualityevaluationconfig) |
| `GetDataQualityModel` | Retrieve the training status of the model along with more information (CompletedOn, StartedOn, FailureReason). | [operations-3.md](operations-3.md#getdataqualitymodel) |
| `GetDataQualityModelResult` | Retrieve a statistic's predictions for a given Profile ID. | [operations-3.md](operations-3.md#getdataqualitymodelresult) |
| `GetDataQualityResult` | Retrieves the result of a data quality rule evaluation. | [operations-3.md](operations-3.md#getdataqualityresult) |
| `GetDataQualityResultV2` | Retrieves the result of a data quality rule evaluation published from any supported data platform. | [operations-3.md](operations-3.md#getdataqualityresultv2) |
| `GetDataQualityRuleRecommendationRun` | Gets the specified recommendation run that was used to generate rules. | [operations-3.md](operations-3.md#getdataqualityrulerecommendationrun) |
| `GetDataQualityRuleset` | Returns an existing ruleset by identifier or name. | [operations-3.md](operations-3.md#getdataqualityruleset) |
| `GetDataQualityRulesetEvaluationRun` | Retrieves a specific run where a ruleset is evaluated against a data source. | [operations-3.md](operations-3.md#getdataqualityrulesetevaluationrun) |
| `GetDatabase` | Retrieves the definition of a specified database. | [operations-3.md](operations-3.md#getdatabase) |
| `GetDatabases` | Retrieves all databases defined in a given Data Catalog. | [operations-3.md](operations-3.md#getdatabases) |
| `GetDataflowGraph` | Transforms a Python script into a directed acyclic graph (DAG). | [operations-3.md](operations-3.md#getdataflowgraph) |
| `GetDevEndpoint` | Retrieves information about a specified development endpoint. | [operations-3.md](operations-3.md#getdevendpoint) |
| `GetDevEndpoints` | Retrieves all the development endpoints in this Amazon Web Services account. | [operations-3.md](operations-3.md#getdevendpoints) |
| `GetEntityRecords` | This API is used to query preview data from a given connection type or from a native Amazon S3 based Glue Data Catalog. | [operations-3.md](operations-3.md#getentityrecords) |
| `GetFormType` | Retrieves a form type in Glue Data Catalog by its identifier. | [operations-3.md](operations-3.md#getformtype) |
| `GetGlossary` | Retrieves a business glossary in Glue Data Catalog by its identifier. | [operations-3.md](operations-3.md#getglossary) |
| `GetGlossaryTerm` | Retrieves a glossary term in Glue Data Catalog by its identifier. | [operations-3.md](operations-3.md#getglossaryterm) |
| `GetGlueIdentityCenterConfiguration` | Retrieves the current Glue Identity Center configuration details, including the associated Identity Center instance and ... | [operations-3.md](operations-3.md#getglueidentitycenterconfiguration) |
| `GetIntegrationResourceProperty` | This API is used for fetching the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN (for ... | [operations-3.md](operations-3.md#getintegrationresourceproperty) |
| `GetIntegrationTableProperties` | This API is used to retrieve optional override properties for the tables that need to be replicated. | [operations-3.md](operations-3.md#getintegrationtableproperties) |
| `GetJob` | Retrieves an existing job definition. | [operations-3.md](operations-3.md#getjob) |
| `GetJobBookmark` | Returns information on a job bookmark entry. | [operations-3.md](operations-3.md#getjobbookmark) |
| `GetJobRun` | Retrieves the metadata for a given job run. | [operations-3.md](operations-3.md#getjobrun) |
| `GetJobRuns` | Retrieves metadata for all runs of a given job definition. | [operations-3.md](operations-3.md#getjobruns) |
| `GetJobUpgradeAnalysis` | Retrieves the current status and results of an upgrade analysis. | [operations-3.md](operations-3.md#getjobupgradeanalysis) |
| `GetJobs` | Retrieves all current job definitions. | [operations-3.md](operations-3.md#getjobs) |
| `GetLineageNode` | Retrieves a lineage node from the Glue Data Catalog, with the nodes immediately upstream and downstream of it. | [operations-3.md](operations-3.md#getlineagenode) |
| `GetMLTaskRun` | Gets details for a specific task run on a machine learning transform. | [operations-3.md](operations-3.md#getmltaskrun) |
| `GetMLTaskRuns` | Gets a list of runs for a machine learning transform. | [operations-3.md](operations-3.md#getmltaskruns) |
| `GetMLTransform` | Gets an Glue machine learning transform artifact and all its corresponding metadata. | [operations-3.md](operations-3.md#getmltransform) |
| `GetMLTransforms` | Gets a sortable, filterable list of existing Glue machine learning transforms. | [operations-3.md](operations-3.md#getmltransforms) |
| `GetMapping` | Creates mappings. | [operations-3.md](operations-3.md#getmapping) |
| `GetMaterializedViewRefreshTaskRun` | Get the associated metadata/information for a task run, given a task run ID. | [operations-3.md](operations-3.md#getmaterializedviewrefreshtaskrun) |
| `GetPartition` | Retrieves information about a specified partition. | [operations-3.md](operations-3.md#getpartition) |
| `GetPartitionIndexes` | Retrieves the partition indexes associated with a table. | [operations-3.md](operations-3.md#getpartitionindexes) |
| `GetPartitions` | Retrieves information about the partitions in a table. | [operations-3.md](operations-3.md#getpartitions) |
| `GetPlan` | Gets code to perform a specified mapping. | [operations-3.md](operations-3.md#getplan) |
| `GetRegistry` | Describes the specified registry in detail. | [operations-3.md](operations-3.md#getregistry) |
| `GetResourcePolicies` | Retrieves the resource policies set on individual resources by Resource Access Manager during cross-account permission ... | [operations-3.md](operations-3.md#getresourcepolicies) |
| `GetResourcePolicy` | Retrieves a specified resource policy. | [operations-3.md](operations-3.md#getresourcepolicy) |
| `GetSchema` | Describes the specified schema in detail. | [operations-4.md](operations-4.md#getschema) |
| `GetSchemaByDefinition` | Retrieves a schema by the `SchemaDefinition`. | [operations-4.md](operations-4.md#getschemabydefinition) |
| `GetSchemaVersion` | Get the specified schema by its unique ID assigned when a version of the schema is created or registered. | [operations-4.md](operations-4.md#getschemaversion) |
| `GetSchemaVersionsDiff` | Fetches the schema version difference in the specified difference type between two stored schema versions in the Schema ... | [operations-4.md](operations-4.md#getschemaversionsdiff) |
| `GetSecurityConfiguration` | Retrieves a specified security configuration. | [operations-4.md](operations-4.md#getsecurityconfiguration) |
| `GetSecurityConfigurations` | Retrieves a list of all security configurations. | [operations-4.md](operations-4.md#getsecurityconfigurations) |
| `GetSession` | Retrieves the session. | [operations-4.md](operations-4.md#getsession) |
| `GetSessionEndpoint` | Returns the Spark Connect endpoint URL and authentication token for an interactive session. | [operations-4.md](operations-4.md#getsessionendpoint) |
| `GetStatement` | Retrieves the statement. | [operations-4.md](operations-4.md#getstatement) |
| `GetSystemLogsForJobRun` | Retrieves the system logs for a job run. | [operations-4.md](operations-4.md#getsystemlogsforjobrun) |
| `GetSystemLogsForSession` | Retrieves the system logs for an interactive session. | [operations-4.md](operations-4.md#getsystemlogsforsession) |
| `GetSystemTable` | Retrieves the status and configuration of a single Glue system table for the account in the current Region. | [operations-4.md](operations-4.md#getsystemtable) |
| `GetTable` | Retrieves the `Table` definition in a Data Catalog for a specified table. | [operations-4.md](operations-4.md#gettable) |
| `GetTableOptimizer` | Returns the configuration of all optimizers associated with a specified table. | [operations-4.md](operations-4.md#gettableoptimizer) |
| `GetTableVersion` | Retrieves a specified version of a table. | [operations-4.md](operations-4.md#gettableversion) |
| `GetTableVersions` | Retrieves a list of strings that identify available versions of a specified table. | [operations-4.md](operations-4.md#gettableversions) |
| `GetTables` | Retrieves the definitions of some or all of the tables in a given `Database`. | [operations-4.md](operations-4.md#gettables) |
| `GetTags` | Retrieves a list of tags associated with a resource. | [operations-4.md](operations-4.md#gettags) |
| `GetTrigger` | Retrieves the definition of a trigger. | [operations-4.md](operations-4.md#gettrigger) |
| `GetTriggers` | Gets all the triggers associated with a job. | [operations-4.md](operations-4.md#gettriggers) |
| `GetUnfilteredPartitionMetadata` | Retrieves partition metadata from the Data Catalog that contains unfiltered metadata. | [operations-4.md](operations-4.md#getunfilteredpartitionmetadata) |
| `GetUnfilteredPartitionsMetadata` | Retrieves partition metadata from the Data Catalog that contains unfiltered metadata. | [operations-4.md](operations-4.md#getunfilteredpartitionsmetadata) |
| `GetUnfilteredTableMetadata` | Allows a third-party analytical engine to retrieve unfiltered table metadata from the Data Catalog. | [operations-4.md](operations-4.md#getunfilteredtablemetadata) |
| `GetUsageProfile` | Retrieves information about the specified Glue usage profile. | [operations-4.md](operations-4.md#getusageprofile) |
| `GetUserDefinedFunction` | Retrieves a specified function definition from the Data Catalog. | [operations-4.md](operations-4.md#getuserdefinedfunction) |
| `GetUserDefinedFunctions` | Retrieves multiple function definitions from the Data Catalog. | [operations-4.md](operations-4.md#getuserdefinedfunctions) |
| `GetWorkflow` | Retrieves resource metadata for a workflow. | [operations-4.md](operations-4.md#getworkflow) |
| `GetWorkflowRun` | Retrieves the metadata for a given workflow run. | [operations-4.md](operations-4.md#getworkflowrun) |
| `GetWorkflowRunProperties` | Retrieves the workflow run properties which were set during the run. | [operations-4.md](operations-4.md#getworkflowrunproperties) |
| `GetWorkflowRuns` | Retrieves metadata for all runs of a given workflow. | [operations-4.md](operations-4.md#getworkflowruns) |
| `ImportCatalogToGlue` | Imports an existing Amazon Athena Data Catalog to Glue. | [operations-4.md](operations-4.md#importcatalogtoglue) |
| `ListAssetTypes` | Lists the asset types defined in Glue Data Catalog. | [operations-4.md](operations-4.md#listassettypes) |
| `ListBlueprints` | Lists all the blueprint names in an account. | [operations-4.md](operations-4.md#listblueprints) |
| `ListColumnStatisticsTaskRuns` | List all task runs for a particular account. | [operations-4.md](operations-4.md#listcolumnstatisticstaskruns) |
| `ListConnectionTypes` | The `ListConnectionTypes` API provides a discovery mechanism to learn available connection types in Glue. | [operations-4.md](operations-4.md#listconnectiontypes) |
| `ListCrawlers` | Retrieves the names of all crawler resources in this Amazon Web Services account, or the resources with the specified ... | [operations-4.md](operations-4.md#listcrawlers) |
| `ListCrawls` | Returns all the crawls of a specified crawler. | [operations-4.md](operations-4.md#listcrawls) |
| `ListCustomEntityTypes` | Lists all the custom patterns that have been created. | [operations-4.md](operations-4.md#listcustomentitytypes) |
| `ListDataQualityEvaluationConfigs` | Lists the data quality evaluation configurations in your account, optionally filtered by level. | [operations-4.md](operations-4.md#listdataqualityevaluationconfigs) |
| `ListDataQualityResults` | Returns all data quality execution results for your account. | [operations-4.md](operations-4.md#listdataqualityresults) |
| `ListDataQualityResultsV2` | Returns a paginated list of data quality execution results for your account, filtered by the specified criteria. | [operations-4.md](operations-4.md#listdataqualityresultsv2) |
| `ListDataQualityRuleRecommendationRuns` | Lists the recommendation runs meeting the filter criteria. | [operations-4.md](operations-4.md#listdataqualityrulerecommendationruns) |
| `ListDataQualityRulesetEvaluationRuns` | Lists all the runs meeting the filter criteria, where a ruleset is evaluated against a data source. | [operations-4.md](operations-4.md#listdataqualityrulesetevaluationruns) |
| `ListDataQualityRulesets` | Returns a paginated list of rulesets for the specified list of Glue tables. | [operations-4.md](operations-4.md#listdataqualityrulesets) |
| `ListDataQualityStatisticAnnotations` | Retrieve annotations for a data quality statistic. | [operations-4.md](operations-4.md#listdataqualitystatisticannotations) |
| `ListDataQualityStatistics` | Retrieves a list of data quality statistics. | [operations-4.md](operations-4.md#listdataqualitystatistics) |
| `ListDevEndpoints` | Retrieves the names of all `DevEndpoint` resources in this Amazon Web Services account, or the resources with the ... | [operations-4.md](operations-4.md#listdevendpoints) |
| `ListEntities` | Returns the available entities supported by the connection type. | [operations-4.md](operations-4.md#listentities) |
| `ListFormTypes` | Lists the form types defined in Glue Data Catalog. | [operations-4.md](operations-4.md#listformtypes) |
| `ListGlossaries` | Lists business glossaries in Glue Data Catalog. | [operations-4.md](operations-4.md#listglossaries) |
| `ListGlossaryTerms` | Lists glossary terms within a business glossary in Glue Data Catalog. | [operations-4.md](operations-4.md#listglossaryterms) |
| `ListIntegrationResourceProperties` | List integration resource properties for a single customer. | [operations-4.md](operations-4.md#listintegrationresourceproperties) |
| `ListIntegrationTableProperties` | Lists the integration table properties in your account. | [operations-4.md](operations-4.md#listintegrationtableproperties) |
| `ListIterableForms` | Lists the items in an iterable form on an asset in Glue Data Catalog. | [operations-4.md](operations-4.md#listiterableforms) |
| `ListJobs` | Retrieves the names of all job resources in this Amazon Web Services account, or the resources with the specified tag. | [operations-4.md](operations-4.md#listjobs) |
| `ListMLTransforms` | Retrieves a sortable, filterable list of existing Glue machine learning transforms in this Amazon Web Services account, ... | [operations-5.md](operations-5.md#listmltransforms) |
| `ListMaterializedViewRefreshTaskRuns` | List all task runs for a particular account. | [operations-5.md](operations-5.md#listmaterializedviewrefreshtaskruns) |
| `ListRegistries` | Returns a list of registries that you have created, with minimal registry information. | [operations-5.md](operations-5.md#listregistries) |
| `ListSchemaVersions` | Returns a list of schema versions that you have created, with minimal information. | [operations-5.md](operations-5.md#listschemaversions) |
| `ListSchemas` | Returns a list of schemas with minimal details. | [operations-5.md](operations-5.md#listschemas) |
| `ListSessions` | Retrieve a list of sessions. | [operations-5.md](operations-5.md#listsessions) |
| `ListStatements` | Lists statements for the session. | [operations-5.md](operations-5.md#liststatements) |
| `ListTableOptimizerRuns` | Lists the history of previous optimizer runs for a specific table. | [operations-5.md](operations-5.md#listtableoptimizerruns) |
| `ListTriggers` | Retrieves the names of all trigger resources in this Amazon Web Services account, or the resources with the specified ... | [operations-5.md](operations-5.md#listtriggers) |
| `ListUsageProfiles` | List all the Glue usage profiles. | [operations-5.md](operations-5.md#listusageprofiles) |
| `ListWorkflows` | Lists names of workflows created in the account. | [operations-5.md](operations-5.md#listworkflows) |
| `ModifyIntegration` | Modifies a Zero-ETL integration in the caller's account. | [operations-5.md](operations-5.md#modifyintegration) |
| `PostLineageEvent` | Publishes a lineage event to the Glue Data Catalog. | [operations-5.md](operations-5.md#postlineageevent) |
| `PublishDataQualityResultV2` | AWS Glue Data Quality uses this operation to publish a data quality result. | [operations-5.md](operations-5.md#publishdataqualityresultv2) |
| `PutAsset` | Creates or updates an asset in Glue Data Catalog. | [operations-5.md](operations-5.md#putasset) |
| `PutAttachment` | Attaches a form to an asset or an iterable form item in Glue Data Catalog. | [operations-5.md](operations-5.md#putattachment) |
| `PutCatalogDiscovery` | Turns business context and search on or off for the Glue Data Catalog in your account. | [operations-5.md](operations-5.md#putcatalogdiscovery) |
| `PutDataCatalogEncryptionSettings` | Sets the security configuration for a specified catalog. | [operations-5.md](operations-5.md#putdatacatalogencryptionsettings) |
| `PutDataCatalogExportConfiguration` | Creates or updates the export configuration for the Glue Data Catalog. | [operations-5.md](operations-5.md#putdatacatalogexportconfiguration) |
| `PutDataQualityProfileAnnotation` | Annotate all datapoints for a Profile. | [operations-5.md](operations-5.md#putdataqualityprofileannotation) |
| `PutFormType` | Creates or updates a form type in Glue Data Catalog. | [operations-5.md](operations-5.md#putformtype) |
| `PutResourcePolicy` | Sets the Data Catalog resource policy for access control. | [operations-5.md](operations-5.md#putresourcepolicy) |
| `PutSchemaVersionMetadata` | Puts the metadata key value pair for a specified schema version ID. | [operations-5.md](operations-5.md#putschemaversionmetadata) |
| `PutWorkflowRunProperties` | Puts the specified workflow run properties for the given workflow run. | [operations-5.md](operations-5.md#putworkflowrunproperties) |
| `QuerySchemaVersionMetadata` | Queries for the schema version metadata information. | [operations-5.md](operations-5.md#queryschemaversionmetadata) |
| `RegisterConnectionType` | Registers a custom connection type in Glue based on the configuration provided. | [operations-5.md](operations-5.md#registerconnectiontype) |
| `RegisterSchemaVersion` | Adds a new version to the existing schema. | [operations-5.md](operations-5.md#registerschemaversion) |
| `RemoveSchemaVersionMetadata` | Removes a key value pair from the schema version metadata for the specified schema version ID. | [operations-5.md](operations-5.md#removeschemaversionmetadata) |
| `ResetJobBookmark` | Resets a bookmark entry. | [operations-5.md](operations-5.md#resetjobbookmark) |
| `ResumeWorkflowRun` | Restarts selected nodes of a previous partially completed workflow run and resumes the workflow run. | [operations-5.md](operations-5.md#resumeworkflowrun) |
| `RunStatement` | Executes the statement. | [operations-5.md](operations-5.md#runstatement) |
| `SearchAssets` | Searches for assets in Glue Data Catalog using full-text search, filters, and sorting. | [operations-5.md](operations-5.md#searchassets) |
| `SearchTables` | Searches a set of tables based on properties in the table metadata as well as on the parent database. | [operations-5.md](operations-5.md#searchtables) |
| `StartBlueprintRun` | Starts a new run of the specified blueprint. | [operations-5.md](operations-5.md#startblueprintrun) |
| `StartColumnStatisticsTaskRun` | Starts a column statistics task run, for a specified table and columns. | [operations-5.md](operations-5.md#startcolumnstatisticstaskrun) |
| `StartColumnStatisticsTaskRunSchedule` | Starts a column statistics task run schedule. | [operations-5.md](operations-5.md#startcolumnstatisticstaskrunschedule) |
| `StartCrawler` | Starts a crawl using the specified crawler, regardless of what is scheduled. | [operations-5.md](operations-5.md#startcrawler) |
| `StartCrawlerSchedule` | Changes the schedule state of the specified crawler to `SCHEDULED`, unless the crawler is already running or the ... | [operations-5.md](operations-5.md#startcrawlerschedule) |
| `StartDataQualityRuleRecommendationRun` | Starts a recommendation run that is used to generate rules when you don't know what rules to write. | [operations-5.md](operations-5.md#startdataqualityrulerecommendationrun) |
| `StartDataQualityRulesetEvaluationRun` | Once you have a ruleset definition (either recommended or your own), you call this operation to evaluate the ruleset ... | [operations-5.md](operations-5.md#startdataqualityrulesetevaluationrun) |
| `StartExportLabelsTaskRun` | Begins an asynchronous task to export all labeled data for a particular transform. | [operations-5.md](operations-5.md#startexportlabelstaskrun) |
| `StartImportLabelsTaskRun` | Enables you to provide additional labels (examples of truth) to be used to teach the machine learning transform and ... | [operations-5.md](operations-5.md#startimportlabelstaskrun) |
| `StartJobRun` | Starts a job run using a job definition. | [operations-5.md](operations-5.md#startjobrun) |
| `StartJobUpgradeAnalysis` | Resumes an analysis that is waiting for upgrade consent. | [operations-5.md](operations-5.md#startjobupgradeanalysis) |
| `StartMLEvaluationTaskRun` | Starts a task to estimate the quality of the transform. | [operations-5.md](operations-5.md#startmlevaluationtaskrun) |
| `StartMLLabelingSetGenerationTaskRun` | Starts the active learning workflow for your machine learning transform to improve the transform's quality by ... | [operations-5.md](operations-5.md#startmllabelingsetgenerationtaskrun) |
| `StartMaterializedViewRefreshTaskRun` | Starts a materialized view refresh task run for a specified materialized view. | [operations-5.md](operations-5.md#startmaterializedviewrefreshtaskrun) |
| `StartTrigger` | Starts an existing trigger. | [operations-5.md](operations-5.md#starttrigger) |
| `StartWorkflowRun` | Starts a new run of the specified workflow. | [operations-5.md](operations-5.md#startworkflowrun) |
| `StopColumnStatisticsTaskRun` | Stops a task run for the specified table. | [operations-5.md](operations-5.md#stopcolumnstatisticstaskrun) |
| `StopColumnStatisticsTaskRunSchedule` | Stops a column statistics task run schedule. | [operations-5.md](operations-5.md#stopcolumnstatisticstaskrunschedule) |
| `StopCrawler` | If the specified crawler is running, stops the crawl. | [operations-5.md](operations-5.md#stopcrawler) |
| `StopCrawlerSchedule` | Sets the schedule state of the specified crawler to `NOT_SCHEDULED`, but does not stop the crawler if it is already ... | [operations-5.md](operations-5.md#stopcrawlerschedule) |
| `StopJobUpgradeAnalysis` | Stops an in-progress upgrade analysis. | [operations-5.md](operations-5.md#stopjobupgradeanalysis) |
| `StopMaterializedViewRefreshTaskRun` | Stops a materialized view refresh task run for a specified materialized view. | [operations-5.md](operations-5.md#stopmaterializedviewrefreshtaskrun) |
| `StopSession` | Stops the session. | [operations-5.md](operations-5.md#stopsession) |
| `StopTrigger` | Stops a specified trigger. | [operations-6.md](operations-6.md#stoptrigger) |
| `StopWorkflowRun` | Stops the execution of the specified workflow run. | [operations-6.md](operations-6.md#stopworkflowrun) |
| `TagResource` | Adds tags to a resource. | [operations-6.md](operations-6.md#tagresource) |
| `TestConnection` | Tests a connection to a service to validate the service credentials that you provide. | [operations-6.md](operations-6.md#testconnection) |
| `UntagResource` | Removes tags from a resource. | [operations-6.md](operations-6.md#untagresource) |
| `UpdateAsset` | Updates the name and description of an existing asset in Glue Data Catalog. | [operations-6.md](operations-6.md#updateasset) |
| `UpdateBlueprint` | Updates a registered blueprint. | [operations-6.md](operations-6.md#updateblueprint) |
| `UpdateCatalog` | Updates an existing catalog's properties in the Glue Data Catalog. | [operations-6.md](operations-6.md#updatecatalog) |
| `UpdateClassifier` | Modifies an existing classifier (a `GrokClassifier`, an `XMLClassifier`, a `JsonClassifier`, or a `CsvClassifier`, ... | [operations-6.md](operations-6.md#updateclassifier) |
| `UpdateColumnStatisticsForPartition` | Creates or updates partition statistics of columns. | [operations-6.md](operations-6.md#updatecolumnstatisticsforpartition) |
| `UpdateColumnStatisticsForTable` | Creates or updates table statistics of columns. | [operations-6.md](operations-6.md#updatecolumnstatisticsfortable) |
| `UpdateColumnStatisticsTaskSettings` | Updates settings for a column statistics task. | [operations-6.md](operations-6.md#updatecolumnstatisticstasksettings) |
| `UpdateConnection` | Updates a connection definition in the Data Catalog. | [operations-6.md](operations-6.md#updateconnection) |
| `UpdateCrawler` | Updates a crawler. | [operations-6.md](operations-6.md#updatecrawler) |
| `UpdateCrawlerSchedule` | Updates the schedule of a crawler using a `cron` expression. | [operations-6.md](operations-6.md#updatecrawlerschedule) |
| `UpdateDataQualityEvaluationConfig` | Updates a data quality evaluation configuration. | [operations-6.md](operations-6.md#updatedataqualityevaluationconfig) |
| `UpdateDataQualityRuleset` | Updates the specified data quality ruleset. | [operations-6.md](operations-6.md#updatedataqualityruleset) |
| `UpdateDatabase` | Updates an existing database definition in a Data Catalog. | [operations-6.md](operations-6.md#updatedatabase) |
| `UpdateDevEndpoint` | Updates a specified development endpoint. | [operations-6.md](operations-6.md#updatedevendpoint) |
| `UpdateGlossary` | Updates a business glossary in Glue Data Catalog. | [operations-6.md](operations-6.md#updateglossary) |
| `UpdateGlossaryTerm` | Updates a glossary term in Glue Data Catalog. | [operations-6.md](operations-6.md#updateglossaryterm) |
| `UpdateGlueIdentityCenterConfiguration` | Updates the existing Glue Identity Center configuration, allowing modification of scopes and permissions for the ... | [operations-6.md](operations-6.md#updateglueidentitycenterconfiguration) |
| `UpdateIntegrationResourceProperty` | This API can be used for updating the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN ... | [operations-6.md](operations-6.md#updateintegrationresourceproperty) |
| `UpdateIntegrationTableProperties` | This API is used to provide optional override properties for the tables that need to be replicated. | [operations-6.md](operations-6.md#updateintegrationtableproperties) |
| `UpdateJob` | Updates an existing job definition. | [operations-6.md](operations-6.md#updatejob) |
| `UpdateJobFromSourceControl` | Synchronizes a job from the source control repository. | [operations-6.md](operations-6.md#updatejobfromsourcecontrol) |
| `UpdateMLTransform` | Updates an existing machine learning transform. | [operations-6.md](operations-6.md#updatemltransform) |
| `UpdatePartition` | Updates a partition. | [operations-6.md](operations-6.md#updatepartition) |
| `UpdateRegistry` | Updates an existing registry which is used to hold a collection of schemas. | [operations-6.md](operations-6.md#updateregistry) |
| `UpdateSchema` | Updates the description, compatibility setting, or version checkpoint for a schema set. | [operations-6.md](operations-6.md#updateschema) |
| `UpdateSourceControlFromJob` | Synchronizes a job to the source control repository. | [operations-6.md](operations-6.md#updatesourcecontrolfromjob) |
| `UpdateSystemTable` | Updates the status of a single Glue system table for the account in the current Region. | [operations-6.md](operations-6.md#updatesystemtable) |
| `UpdateTable` | Updates a metadata table in the Data Catalog. | [operations-6.md](operations-6.md#updatetable) |
| `UpdateTableOptimizer` | Updates the configuration for an existing table optimizer. | [operations-6.md](operations-6.md#updatetableoptimizer) |
| `UpdateTrigger` | Updates a trigger definition. | [operations-6.md](operations-6.md#updatetrigger) |
| `UpdateUsageProfile` | Update an Glue usage profile. | [operations-6.md](operations-6.md#updateusageprofile) |
| `UpdateUserDefinedFunction` | Updates an existing function definition in the Data Catalog. | [operations-6.md](operations-6.md#updateuserdefinedfunction) |
| `UpdateWorkflow` | Updates an existing workflow. | [operations-6.md](operations-6.md#updateworkflow) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-4.md](shapes-4.md) |
| Data types (shapes-5) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-5.md](shapes-5.md) |
| Data types (shapes-6) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-6.md](shapes-6.md) |
| Data types (shapes-7) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-7.md](shapes-7.md) |
