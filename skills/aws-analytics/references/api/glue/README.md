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
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-4.md](shapes-4.md) |
| Data types (shapes-5) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-5.md](shapes-5.md) |
| Data types (shapes-6) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-6.md](shapes-6.md) |
| Data types (shapes-7) | Structures, unions, enums and errors referenced by the operations of `glue`. | [shapes-7.md](shapes-7.md) |
