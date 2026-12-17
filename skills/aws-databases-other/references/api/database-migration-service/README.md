# AWS Database Migration Service API (database-migration-service)

| Name | Description | Path |
|---|---|---|
| `AddTagsToResource` | Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration task. | [operations-1.md](operations-1.md#addtagstoresource) |
| `ApplyPendingMaintenanceAction` | Applies a pending maintenance action to a resource (for example, to a replication instance). | [operations-1.md](operations-1.md#applypendingmaintenanceaction) |
| `BatchStartRecommendations` | Starts the analysis of up to 20 source databases to recommend target engines for each source database. | [operations-1.md](operations-1.md#batchstartrecommendations) |
| `CancelMetadataModelConversion` | Cancels a single metadata model conversion operation that was started with `StartMetadataModelConversion`. | [operations-1.md](operations-1.md#cancelmetadatamodelconversion) |
| `CancelMetadataModelCreation` | Cancels a single metadata model creation operation that was started with `StartMetadataModelCreation`. | [operations-1.md](operations-1.md#cancelmetadatamodelcreation) |
| `CancelReplicationTaskAssessmentRun` | Cancels a single premigration assessment run. | [operations-1.md](operations-1.md#cancelreplicationtaskassessmentrun) |
| `CreateDataMigration` | Creates a data migration using the provided settings. | [operations-1.md](operations-1.md#createdatamigration) |
| `CreateDataProvider` | Creates a data provider using the provided settings. | [operations-1.md](operations-1.md#createdataprovider) |
| `CreateEndpoint` | Creates an endpoint using the provided settings. | [operations-1.md](operations-1.md#createendpoint) |
| `CreateEventSubscription` | Creates an DMS event notification subscription. | [operations-1.md](operations-1.md#createeventsubscription) |
| `CreateFleetAdvisorCollector` | Creates a Fleet Advisor collector using the specified parameters. | [operations-1.md](operations-1.md#createfleetadvisorcollector) |
| `CreateInstanceProfile` | Creates the instance profile using the specified parameters. | [operations-1.md](operations-1.md#createinstanceprofile) |
| `CreateMigrationProject` | Creates the migration project using the specified parameters. | [operations-1.md](operations-1.md#createmigrationproject) |
| `CreateReplicationConfig` | Creates a configuration that you can later provide to configure and start an DMS Serverless replication. | [operations-1.md](operations-1.md#createreplicationconfig) |
| `CreateReplicationInstance` | Creates the replication instance using the specified parameters. | [operations-1.md](operations-1.md#createreplicationinstance) |
| `CreateReplicationSubnetGroup` | Creates a replication subnet group given a list of the subnet IDs in a VPC. | [operations-1.md](operations-1.md#createreplicationsubnetgroup) |
| `CreateReplicationTask` | Creates a replication task using the specified parameters. | [operations-1.md](operations-1.md#createreplicationtask) |
| `DeleteCertificate` | Deletes the specified certificate. | [operations-1.md](operations-1.md#deletecertificate) |
| `DeleteConnection` | Deletes the connection between a replication instance and an endpoint. | [operations-1.md](operations-1.md#deleteconnection) |
| `DeleteDataMigration` | Deletes the specified data migration. | [operations-1.md](operations-1.md#deletedatamigration) |
| `DeleteDataProvider` | Deletes the specified data provider. | [operations-1.md](operations-1.md#deletedataprovider) |
| `DeleteEndpoint` | Deletes the specified endpoint. | [operations-1.md](operations-1.md#deleteendpoint) |
| `DeleteEventSubscription` | Deletes an DMS event subscription. | [operations-1.md](operations-1.md#deleteeventsubscription) |
| `DeleteFleetAdvisorCollector` | Deletes the specified Fleet Advisor collector. | [operations-1.md](operations-1.md#deletefleetadvisorcollector) |
| `DeleteFleetAdvisorDatabases` | Deletes the specified Fleet Advisor collector databases. | [operations-1.md](operations-1.md#deletefleetadvisordatabases) |
| `DeleteInstanceProfile` | Deletes the specified instance profile. | [operations-1.md](operations-1.md#deleteinstanceprofile) |
| `DeleteMigrationProject` | Deletes the specified migration project. | [operations-1.md](operations-1.md#deletemigrationproject) |
| `DeleteReplicationConfig` | Deletes an DMS Serverless replication configuration. | [operations-1.md](operations-1.md#deletereplicationconfig) |
| `DeleteReplicationInstance` | Deletes the specified replication instance. | [operations-1.md](operations-1.md#deletereplicationinstance) |
| `DeleteReplicationSubnetGroup` | Deletes a subnet group. | [operations-1.md](operations-1.md#deletereplicationsubnetgroup) |
| `DeleteReplicationTask` | Deletes the specified replication task. | [operations-1.md](operations-1.md#deletereplicationtask) |
| `DeleteReplicationTaskAssessmentRun` | Deletes the record of a single premigration assessment run. | [operations-2.md](operations-2.md#deletereplicationtaskassessmentrun) |
| `DescribeAccountAttributes` | Lists all of the DMS attributes for a customer account. | [operations-2.md](operations-2.md#describeaccountattributes) |
| `DescribeApplicableIndividualAssessments` | Provides a list of individual assessments that you can specify for a new premigration assessment run, given one or more ... | [operations-2.md](operations-2.md#describeapplicableindividualassessments) |
| `DescribeCertificates` | Provides a description of the certificate. | [operations-2.md](operations-2.md#describecertificates) |
| `DescribeConnections` | Describes the status of the connections that have been made between the replication instance and an endpoint. | [operations-2.md](operations-2.md#describeconnections) |
| `DescribeConversionConfiguration` | Returns configuration parameters for a schema conversion project. | [operations-2.md](operations-2.md#describeconversionconfiguration) |
| `DescribeDataMigrations` | Returns information about data migrations. | [operations-2.md](operations-2.md#describedatamigrations) |
| `DescribeDataProviders` | Returns a paginated list of data providers for your account in the current region. | [operations-2.md](operations-2.md#describedataproviders) |
| `DescribeEndpointSettings` | Returns information about the possible endpoint settings available when you create an endpoint for a specific database ... | [operations-2.md](operations-2.md#describeendpointsettings) |
| `DescribeEndpointTypes` | Returns information about the type of endpoints available. | [operations-2.md](operations-2.md#describeendpointtypes) |
| `DescribeEndpoints` | Returns information about the endpoints for your account in the current region. | [operations-2.md](operations-2.md#describeendpoints) |
| `DescribeEngineVersions` | Returns information about the replication instance versions used in the project. | [operations-2.md](operations-2.md#describeengineversions) |
| `DescribeEventCategories` | Lists categories for all event source types, or, if specified, for a specified source type. | [operations-2.md](operations-2.md#describeeventcategories) |
| `DescribeEventSubscriptions` | Lists all the event subscriptions for a customer account. | [operations-2.md](operations-2.md#describeeventsubscriptions) |
| `DescribeEvents` | Lists events for a given source identifier and source type. | [operations-2.md](operations-2.md#describeevents) |
| `DescribeExtensionPackAssociations` | Returns a paginated list of extension pack installation requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describeextensionpackassociations) |
| `DescribeFleetAdvisorCollectors` | Returns a list of the Fleet Advisor collectors in your account. | [operations-2.md](operations-2.md#describefleetadvisorcollectors) |
| `DescribeFleetAdvisorDatabases` | Returns a list of Fleet Advisor databases in your account. | [operations-2.md](operations-2.md#describefleetadvisordatabases) |
| `DescribeFleetAdvisorLsaAnalysis` | Provides descriptions of large-scale assessment (LSA) analyses produced by your Fleet Advisor collectors. | [operations-2.md](operations-2.md#describefleetadvisorlsaanalysis) |
| `DescribeFleetAdvisorSchemaObjectSummary` | Provides descriptions of the schemas discovered by your Fleet Advisor collectors. | [operations-2.md](operations-2.md#describefleetadvisorschemaobjectsummary) |
| `DescribeFleetAdvisorSchemas` | Returns a list of schemas detected by Fleet Advisor Collectors in your account. | [operations-2.md](operations-2.md#describefleetadvisorschemas) |
| `DescribeInstanceProfiles` | Returns a paginated list of instance profiles for your account in the current region. | [operations-2.md](operations-2.md#describeinstanceprofiles) |
| `DescribeMetadataModel` | Gets detailed information about the specified metadata model, including its definition and corresponding converted ... | [operations-2.md](operations-2.md#describemetadatamodel) |
| `DescribeMetadataModelAssessments` | Returns a paginated list of metadata model assessment requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describemetadatamodelassessments) |
| `DescribeMetadataModelChildren` | Gets a list of child metadata models for the specified metadata model in the database hierarchy. | [operations-2.md](operations-2.md#describemetadatamodelchildren) |
| `DescribeMetadataModelConversions` | Returns a paginated list of metadata model conversion requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describemetadatamodelconversions) |
| `DescribeMetadataModelCreations` | Returns a paginated list of metadata model creation requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describemetadatamodelcreations) |
| `DescribeMetadataModelExportsAsScript` | Returns a paginated list of metadata model export requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describemetadatamodelexportsasscript) |
| `DescribeMetadataModelExportsToTarget` | Returns a paginated list of metadata model export requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describemetadatamodelexportstotarget) |
| `DescribeMetadataModelImports` | Returns a paginated list of metadata model import requests for a migration project, initiated by ... | [operations-2.md](operations-2.md#describemetadatamodelimports) |
| `DescribeMigrationProjects` | Returns a paginated list of migration projects for your account in the current region. | [operations-3.md](operations-3.md#describemigrationprojects) |
| `DescribeOrderableReplicationInstances` | Returns information about the replication instance types that can be created in the specified region. | [operations-3.md](operations-3.md#describeorderablereplicationinstances) |
| `DescribePendingMaintenanceActions` | Returns a list of upcoming maintenance events for replication instances in your account in the current Region. | [operations-3.md](operations-3.md#describependingmaintenanceactions) |
| `DescribeRecommendationLimitations` | Returns a paginated list of limitations for recommendations of target Amazon Web Services engines. | [operations-3.md](operations-3.md#describerecommendationlimitations) |
| `DescribeRecommendations` | Returns a paginated list of target engine recommendations for your source databases. | [operations-3.md](operations-3.md#describerecommendations) |
| `DescribeRefreshSchemasStatus` | Returns the status of the RefreshSchemas operation. | [operations-3.md](operations-3.md#describerefreshschemasstatus) |
| `DescribeReplicationConfigs` | Returns one or more existing DMS Serverless replication configurations as a list of structures. | [operations-3.md](operations-3.md#describereplicationconfigs) |
| `DescribeReplicationInstanceTaskLogs` | Returns information about the task logs for the specified task. | [operations-3.md](operations-3.md#describereplicationinstancetasklogs) |
| `DescribeReplicationInstances` | Returns information about replication instances for your account in the current region. | [operations-3.md](operations-3.md#describereplicationinstances) |
| `DescribeReplicationSubnetGroups` | Returns information about the replication subnet groups. | [operations-3.md](operations-3.md#describereplicationsubnetgroups) |
| `DescribeReplicationTableStatistics` | Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless ... | [operations-3.md](operations-3.md#describereplicationtablestatistics) |
| `DescribeReplicationTaskAssessmentResults` | Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services account. | [operations-3.md](operations-3.md#describereplicationtaskassessmentresults) |
| `DescribeReplicationTaskAssessmentRuns` | Returns a paginated list of premigration assessment runs based on filter settings. | [operations-3.md](operations-3.md#describereplicationtaskassessmentruns) |
| `DescribeReplicationTaskIndividualAssessments` | Returns a paginated list of individual assessments based on filter settings. | [operations-3.md](operations-3.md#describereplicationtaskindividualassessments) |
| `DescribeReplicationTasks` | Returns information about replication tasks for your account in the current region. | [operations-3.md](operations-3.md#describereplicationtasks) |
| `DescribeReplications` | Provides details on replication progress by returning status information for one or more provisioned DMS Serverless ... | [operations-3.md](operations-3.md#describereplications) |
| `DescribeSchemas` | Returns information about the schema for the specified endpoint. | [operations-3.md](operations-3.md#describeschemas) |
| `DescribeTableStatistics` | Returns table statistics on the database migration task, including table name, rows inserted, rows updated, and rows ... | [operations-3.md](operations-3.md#describetablestatistics) |
| `ExportMetadataModelAssessment` | Saves a copy of a database migration assessment report to your Amazon S3 bucket. | [operations-3.md](operations-3.md#exportmetadatamodelassessment) |
| `GetTargetSelectionRules` | Converts source selection rules into their target counterparts for schema conversion operations. | [operations-3.md](operations-3.md#gettargetselectionrules) |
| `ImportCertificate` | Uploads the specified certificate. | [operations-3.md](operations-3.md#importcertificate) |
| `ListTagsForResource` | Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group, and ... | [operations-3.md](operations-3.md#listtagsforresource) |
| `ModifyConversionConfiguration` | Modifies the specified schema conversion configuration using the provided parameters. | [operations-3.md](operations-3.md#modifyconversionconfiguration) |
| `ModifyDataMigration` | Modifies an existing DMS data migration. | [operations-3.md](operations-3.md#modifydatamigration) |
| `ModifyDataProvider` | Modifies the specified data provider using the provided settings. | [operations-3.md](operations-3.md#modifydataprovider) |
| `ModifyEndpoint` | Modifies the specified endpoint. | [operations-3.md](operations-3.md#modifyendpoint) |
| `ModifyEventSubscription` | Modifies an existing DMS event notification subscription. | [operations-3.md](operations-3.md#modifyeventsubscription) |
| `ModifyInstanceProfile` | Modifies the specified instance profile using the provided parameters. | [operations-3.md](operations-3.md#modifyinstanceprofile) |
| `ModifyMigrationProject` | Modifies the specified migration project using the provided parameters. | [operations-3.md](operations-3.md#modifymigrationproject) |
| `ModifyReplicationConfig` | Modifies an existing DMS Serverless replication configuration that you can use to start a replication. | [operations-3.md](operations-3.md#modifyreplicationconfig) |
| `ModifyReplicationInstance` | Modifies the replication instance to apply new settings. | [operations-3.md](operations-3.md#modifyreplicationinstance) |
| `ModifyReplicationSubnetGroup` | Modifies the settings for the specified replication subnet group. | [operations-3.md](operations-3.md#modifyreplicationsubnetgroup) |
| `ModifyReplicationTask` | Modifies the specified replication task. | [operations-3.md](operations-3.md#modifyreplicationtask) |
| `MoveReplicationTask` | Moves a replication task from its current replication instance to a different target replication instance using the ... | [operations-3.md](operations-3.md#movereplicationtask) |
| `RebootReplicationInstance` | Reboots a replication instance. | [operations-4.md](operations-4.md#rebootreplicationinstance) |
| `RefreshSchemas` | Populates the schema for the specified endpoint. | [operations-4.md](operations-4.md#refreshschemas) |
| `ReloadReplicationTables` | Reloads the target database table with the source data for a given DMS Serverless replication configuration. | [operations-4.md](operations-4.md#reloadreplicationtables) |
| `ReloadTables` | Reloads the target database table with the source data. | [operations-4.md](operations-4.md#reloadtables) |
| `RemoveTagsFromResource` | Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and migration task. | [operations-4.md](operations-4.md#removetagsfromresource) |
| `RunFleetAdvisorLsaAnalysis` | Runs large-scale assessment (LSA) analysis on every Fleet Advisor collector in your account. | [operations-4.md](operations-4.md#runfleetadvisorlsaanalysis) |
| `StartDataMigration` | Starts the specified data migration. | [operations-4.md](operations-4.md#startdatamigration) |
| `StartExtensionPackAssociation` | Queues the installation of the extension pack on your target database. | [operations-4.md](operations-4.md#startextensionpackassociation) |
| `StartMetadataModelAssessment` | Queues an assessment of the selected source metadata models (database objects such as tables, views, and procedures) to ... | [operations-4.md](operations-4.md#startmetadatamodelassessment) |
| `StartMetadataModelConversion` | Queues a conversion of the selected source metadata models (database objects such as tables, views, and procedures) to ... | [operations-4.md](operations-4.md#startmetadatamodelconversion) |
| `StartMetadataModelCreation` | Queues the creation of a metadata model in the source metadata tree. | [operations-4.md](operations-4.md#startmetadatamodelcreation) |
| `StartMetadataModelExportAsScript` | Queues an export of metadata models (database objects such as tables, views, and procedures) as a data definition ... | [operations-4.md](operations-4.md#startmetadatamodelexportasscript) |
| `StartMetadataModelExportToTarget` | Queues an export of the selected converted metadata models (database objects such as tables, views, and procedures) to ... | [operations-4.md](operations-4.md#startmetadatamodelexporttotarget) |
| `StartMetadataModelImport` | Queues an import of metadata models (database objects such as tables, views, and procedures) from your data provider ... | [operations-4.md](operations-4.md#startmetadatamodelimport) |
| `StartRecommendations` | Starts the analysis of your source database to provide recommendations of target engines. | [operations-4.md](operations-4.md#startrecommendations) |
| `StartReplication` | For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the metadata to ... | [operations-4.md](operations-4.md#startreplication) |
| `StartReplicationTask` | Starts the replication task. | [operations-4.md](operations-4.md#startreplicationtask) |
| `StartReplicationTaskAssessment` | Starts the replication task assessment for unsupported data types in the source database. | [operations-4.md](operations-4.md#startreplicationtaskassessment) |
| `StartReplicationTaskAssessmentRun` | Starts a new premigration assessment run for one or more individual assessments of a migration task. | [operations-4.md](operations-4.md#startreplicationtaskassessmentrun) |
| `StopDataMigration` | Stops the specified data migration. | [operations-4.md](operations-4.md#stopdatamigration) |
| `StopReplication` | For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless replications. | [operations-4.md](operations-4.md#stopreplication) |
| `StopReplicationTask` | Stops the replication task. | [operations-4.md](operations-4.md#stopreplicationtask) |
| `TestConnection` | Tests the connection between the replication instance and the endpoint. | [operations-4.md](operations-4.md#testconnection) |
| `UpdateSubscriptionsToEventBridge` | Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon EventBridge ... | [operations-4.md](operations-4.md#updatesubscriptionstoeventbridge) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `database-migration-service`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `database-migration-service`. | [shapes-2.md](shapes-2.md) |
