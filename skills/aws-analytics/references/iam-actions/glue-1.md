---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html
---

# AWS Glue IAM actions, resources and condition keys (`glue`) (part 1/2)

## Signature / Usage

Use `glue:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `glue` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/glue/latest/dg/security_iam_id-based-policy-examples.html (lines 190-205 of its Markdown twin https://docs.aws.amazon.com/glue/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 6 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "glue:CreateTable"
      ],
      "Resource": [
        "arn:aws:glue:us-east-1:111122223333:table/db1/tbl1",
        "arn:aws:glue:us-east-1:111122223333:database/db1",
        "arn:aws:glue:us-east-1:111122223333:catalog"
      ]
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `glue:BatchCreatePartition` | Grants permission to create one or more partitions | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:BatchDeleteConnection` | Grants permission to delete one or more connections | Write | connection\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:BatchDeletePartition` | Grants permission to delete one or more partitions | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:BatchDeleteTable` | Grants permission to delete one or more tables | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:BatchDeleteTableVersion` | Grants permission to delete one or more versions of a table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:BatchGetBlueprints` | Grants permission to retrieve one or more blueprints | Read | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchGetCrawlers` | Grants permission to retrieve one or more crawlers | Read | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchGetCustomEntityTypes` | Grants permission to retrieve one or more Custom Entity Types | Read | not listed | not listed |
| `glue:BatchGetDevEndpoints` | Grants permission to retrieve one or more development endpoints | Read | devendpoint\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchGetJobs` | Grants permission to retrieve one or more jobs | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchGetPartition` | Grants permission to retrieve one or more partitions | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:BatchGetStageFiles` | Grants permission to batch get stage files for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:BatchGetTableOptimizer` | Grants permission to return the configuration for the specified table optimizers | Read | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchGetTriggers` | Grants permission to retrieve one or more triggers | Read | trigger\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchGetWorkflows` | Grants permission to retrieve one or more workflows | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchStopJobRun` | Grants permission to stop one or more job runs for a job | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:BatchUpdatePartition` | Grants permission to update one or more partitions | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:CancelDataQualityRuleRecommendationRun` | Grants permission to stop a running Data Quality rule recommendation run | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:CancelDataQualityRulesetEvaluationRun` | Grants permission to stop a running Data Quality ruleset evaluation run | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:CancelMLTaskRun` | Grants permission to stop a running ML Task Run | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:CancelStatement` | Grants permission to cancel a statement in an interactive session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:CheckSchemaVersionValidity` | Grants permission to retrieve a check the validity of schema version | Read | not listed | not listed |
| `glue:CreateBlueprint` | Grants permission to create a blueprint | Write | blueprint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateCatalog` | Grants permission to create a catalog | Write | catalog\*, rootcatalog\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:CreateClassifier` | Grants permission to create a classifier | Write | not listed | not listed |
| `glue:CreateColumnStatisticsTaskSettings` | Grants permission to create settings for a column statistics task | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:CreateConnection` | Grants permission to create a connection | Write | connectionType, rootcatalog\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:ConnectionType`, `glue:CredentialVendingMode`, `glue:InstanceUrl`, `glue:LakeFormationPermissions` |
| `glue:CreateCrawler` | Grants permission to create a crawler | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateCustomEntityType` | Grants permission to create a Custom Entity Type | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateDataQualityEvaluationConfig` | Grants permission to create a Data Quality evaluation configuration | Write | dataQualityEvaluationConfig\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateDataQualityRuleset` | Grants permission to create a Data Quality ruleset | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateDatabase` | Grants permission to create a database | Write | catalog, database\*, rootcatalog\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:CreateDevEndpoint` | Grants permission to create a development endpoint | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateGlueIdentityCenterConfiguration` | Grants permission to connect Glue with Identity Center | Write | not listed | not listed |
| `glue:CreateIntegration` | Grants permission to create an integration | Write | catalog\*, connection\*, database\*, integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateIntegrationResourceProperty` | Grants permission to create integration resource property | Write | catalog\*, connection\*, database\*, integrationResourceProperty\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateIntegrationTableProperties` | Grants permission to create integration table properties | Write | catalog\*, connection\*, database\* | `aws:ResourceTag/${TagKey}` |
| `glue:CreateJob` | Grants permission to create a job | Write | job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:SecurityGroupIds`, `glue:SubnetIds`, `glue:VpcIds` |
| `glue:CreateMLTransform` | Grants permission to create an ML Transform | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreatePartition` | Grants permission to create a partition | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:CreatePartitionIndex` | Grants permission to create a specified partition index in an existing table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:CreateRegistry` | Grants permission to create a new schema registry | Write | registry\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateSchema` | Grants permission to create a new schema container | Write | registry\*, schema\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateScript` | Grants permission to create a script | Write | not listed | not listed |
| `glue:CreateSecurityConfiguration` | Grants permission to create a security configuration | Write | not listed | not listed |
| `glue:CreateSession` | Grants permission to create an interactive session | Write | session\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:SecurityGroupIds`, `glue:SubnetIds`, `glue:VpcIds` |
| `glue:CreateTable` | Grants permission to create a table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:CreateTableOptimizer` | Grants permission to create a new table optimizer for a specific function. Compaction is the only currently supported optimizer type | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:CreateTrigger` | Grants permission to create a trigger | Write | trigger\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateUsageProfile` | Grants permission to create a usage profile | Write | usageProfile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:CreateUserDefinedFunction` | Grants permission to create a function definition | Write | catalog, database\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:CreateWorkflow` | Grants permission to create a workflow | Write | workflow\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:DeleteBlueprint` | Grants permission to delete a blueprint | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteCatalog` | Grants permission to delete a catalog | Write | catalog, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:DeleteClassifier` | Grants permission to delete a classifier | Write | not listed | not listed |
| `glue:DeleteColumnStatisticsForPartition` | Grants permission to delete the partition column statistics of a column | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeleteColumnStatisticsForTable` | Grants permission to delete the table statistics of columns | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeleteColumnStatisticsTaskSettings` | Grants permission to delete settings for a column statistics task | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteConnection` | Grants permission to delete a connection | Write | connection\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeleteConnectionType` | Grants permission to delete connection type | Write | connectionType\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteCrawler` | Grants permission to delete a crawler | Write | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteCustomEntityType` | Grants permission to delete a Custom Entity Type | Write | not listed | not listed |
| `glue:DeleteDataQualityEvaluationConfig` | Grants permission to delete a Data Quality evaluation configuration | Write | dataQualityEvaluationConfig\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteDataQualityRuleset` | Grants permission to delete a Data Quality ruleset | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteDatabase` | Grants permission to delete a database | Write | catalog, database\*, rootcatalog\*, table\*, userdefinedfunction\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:DeleteDevEndpoint` | Grants permission to delete a development endpoint | Write | devendpoint\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteGlueIdentityCenterConfiguration` | Grants permission to disconnect Glue with Identity Center | Write | not listed | not listed |
| `glue:DeleteIntegration` | Grants permission to delete an integration | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteIntegrationResourceProperty` | Grants permission to delete the integration resource property | Write | catalog\*, connection\*, database\*, integrationResourceProperty\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteIntegrationTableProperties` | Grants permission to delete integration table properties | Write | catalog\*, connection\*, database\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteJob` | Grants permission to delete a job | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteMLTransform` | Grants permission to delete an ML Transform | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeletePartition` | Grants permission to delete a partition | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeletePartitionIndex` | Grants permission to delete a specified partition index from an existing table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeleteRegistry` | Grants permission to delete a schema registry | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteResourcePolicy` | Grants permission to delete a resource policy | Permissions management, Write | catalog, database, rootcatalog\*, table | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteSchema` | Grants permission to delete a schema container | Write | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteSchemaVersions` | Grants permission to delete a range of schema versions | Write | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteSecurityConfiguration` | Grants permission to delete a security configuration | Write | not listed | not listed |
| `glue:DeleteSession` | Grants permission to delete an interactive session after stopping the session if not already stopped | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteTable` | Grants permission to delete a table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:DeleteTableOptimizer` | Grants permission to delete an optimizer and all associated metadata for a table. The optimization will no longer be performed on the table | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteTableVersion` | Grants permission to delete a version of a table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeleteTrigger` | Grants permission to delete a trigger | Write | trigger\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteUsageProfile` | Grants permission to delete a usage profile | Write | usageProfile\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeleteUserDefinedFunction` | Grants permission to delete a function definition | Write | catalog, database\*, rootcatalog\*, userdefinedfunction\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:DeleteWorkflow` | Grants permission to delete a workflow | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:DeregisterDataPreview` | Grants permission to terminate Glue Studio Notebook session | Permissions management, Write | not listed | not listed |
| `glue:DescribeConnectionType` | Grants permission to describe connection type in glue | Permissions management, Write | connectionType | `aws:ResourceTag/${TagKey}` |
| `glue:DescribeEntity` | Grants permission to describe entity in glue studio | Permissions management, Write | connection\*, connectionType, rootcatalog\* | `aws:ResourceTag/${TagKey}` |
| `glue:DescribeInboundIntegrations` | Grants permission to list the inbound integrations | List | not listed | not listed |
| `glue:DescribeIntegrations` | Grants permission to describe zero-ETL integrations | List | integration\* | `aws:ResourceTag/${TagKey}` |
| `glue:FederateAuthorization` | Grants permission to read and write redshift federated resources | Write | catalog, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:EnabledForRedshiftAutoDiscovery`, `glue:FederatedAuthorizationSource` |
| `glue:GetBlueprint` | Grants permission to retrieve a blueprint | Read | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetBlueprintRun` | Grants permission to retrieve a blueprint run | Read | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetBlueprintRuns` | Grants permission to retrieve all runs of a blueprint | Read | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetCatalog` | Grants permission to retrieve a catalog | Read | catalog, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:EnabledForRedshiftAutoDiscovery`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetCatalogImportStatus` | Grants permission to retrieve the catalog import status | Read | rootcatalog\* | `glue:LakeFormationPermissions` |
| `glue:GetCatalogs` | Grants permission to retrieve all catalogs | Read | catalog, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:EnabledForRedshiftAutoDiscovery`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetClassifier` | Grants permission to retrieve a classifier | Read | not listed | not listed |
| `glue:GetClassifiers` | Grants permission to list all classifiers | Read | not listed | not listed |
| `glue:GetColumnStatisticsForPartition` | Grants permission to retrieve partition statistics of columns | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetColumnStatisticsForTable` | Grants permission to retrieve table statistics of columns | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetColumnStatisticsTaskRun` | Grants permission to retrieve Column Statistics run information for the table based on run-id | Read | not listed | not listed |
| `glue:GetColumnStatisticsTaskRuns` | Grants permission to retrieve Column Statistics run information for the table based on run-ids | Read | not listed | not listed |
| `glue:GetColumnStatisticsTaskSettings` | Grants permission to retrieve settings for a column statistics task | Read | not listed | not listed |
| `glue:GetCompletion` | Grants permission to get generated response for a completion request in Glue from AWS Q | Read | completion\* | not listed |
| `glue:GetConnection` | Grants permission to retrieve a connection | Read | connection\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetConnections` | Grants permission to retrieve a list of connections | Read | connection\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetCrawler` | Grants permission to retrieve a crawler | Read | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetCrawlerMetrics` | Grants permission to retrieve metrics about crawlers | Read | not listed | not listed |
| `glue:GetCrawlers` | Grants permission to retrieve all crawlers | Read | not listed | not listed |
| `glue:GetCustomEntityType` | Grants permission to read a Custom Entity Type | Read | not listed | not listed |
| `glue:GetDashboardUrl` | Grants permission to generate presigned url for accessing spark live UI | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataCatalogEncryptionSettings` | Grants permission to retrieve catalog encryption settings | Read | rootcatalog\* | not listed |
| `glue:GetDataPreviewStatement` | Grants permission to get Data Preview Statement | Permissions management, Write | not listed | not listed |
| `glue:GetDataQualityEvaluationConfig` | Grants permission to retrieve a Data Quality evaluation configuration | Read | dataQualityEvaluationConfig\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataQualityModel` | Grants permission to retrieve the training status of the prediction model for a statistic | Read | dataQualityRuleset\*, job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataQualityModelResult` | Grants permission to retrieve the predictions for a statistic from the latest model | Read | dataQualityRuleset\*, job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataQualityResult` | Grants permission to retrieve a Data Quality result | Read | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataQualityRuleRecommendationRun` | Grants permission to retrieve a Data Quality rule recommendation run | Read | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataQualityRuleset` | Grants permission to retrieve a Data Quality ruleset | Read | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDataQualityRulesetEvaluationRun` | Grants permission to retrieve a Data Quality rule recommendation run | Read | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDatabase` | Grants permission to retrieve a database | Read | catalog, database\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetDatabases` | Grants permission to retrieve all databases | Read | catalog, database\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetDataflowGraph` | Grants permission to transform a script into a directed acyclic graph (DAG) | Read | not listed | not listed |
| `glue:GetDevEndpoint` | Grants permission to retrieve a development endpoint | Read | devendpoint\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetDevEndpoints` | Grants permission to retrieve all development endpoints | Read | not listed | not listed |
| `glue:GetEntityRecords` | Grants permission to preview entity records in glue | Read | catalog\*, connection, connectionType | `aws:ResourceTag/${TagKey}` |
| `glue:GetEnvironment` | Grants permission to get environment details for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetExecutors` | Grants permission to get executors for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetExecutorsThreads` | Grants permission to get executor threads for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetGeneratedCode` | Transforms a directed acyclic graph (DAG) into code | Read | not listed | not listed |
| `glue:GetGlueIdentityCenterConfiguration` | Grants permission to retrieve the managed Idc application | Read | not listed | not listed |
| `glue:GetIntegrationResourceProperty` | Grants permission to retrieve the integration resource property | Read | catalog\*, connection\*, database\*, integrationResourceProperty\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetIntegrationTableProperties` | Grants permission to retrieve the integration table properties | Read | catalog\*, connection\*, database\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetJob` | Grants permission to retrieve a job | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetJobBookmark` | Grants permission to retrieve a job bookmark | Read | not listed | not listed |
| `glue:GetJobRun` | Grants permission to retrieve a job run | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetJobRuns` | Grants permission to retrieve all job runs of a job | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetJobUpgradeAnalysis` | Grants permission to retrieve an upgrade analysis for a job | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetJobs` | Grants permission to retrieve all current jobs | Read | not listed | not listed |
| `glue:GetLogParsingStatus` | Grants permission to get log parsing status for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetMLTaskRun` | Grants permission to retrieve an ML Task Run | Read | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetMLTaskRuns` | Grants permission to retrieve all ML Task Runs | List | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetMLTransform` | Grants permission to retrieve an ML Transform | Read | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetMLTransforms` | Grants permission to retrieve all ML Transforms | List | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetMapping` | Grants permission to create a mapping | Read | not listed | not listed |
| `glue:GetNotebookInstanceStatus` | Grants permission to retrieve Glue Studio Notebooks session status | Permissions management, Write | not listed | not listed |
| `glue:GetPartition` | Grants permission to retrieve a partition | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetPartitionIndexes` | Grants permission to retrieve partition indexes for a table | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetPartitions` | Grants permission to retrieve the partitions of a table | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetPlan` | Grants permission to retrieve a mapping for a script | Read | not listed | not listed |
| `glue:GetQueries` | Grants permission to get queries for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetQuery` | Grants permission to get a specific query for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetRecipeAction` | Grants permission to get the result of a Data Preparation Recipe statement | Permissions management, Write | not listed | not listed |
| `glue:GetRegistry` | Grants permission to retrieve a schema registry | Read | registry\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetResourcePolicies` | Grants permission to retrieve resource policies | Read | rootcatalog\* | not listed |
| `glue:GetResourcePolicy` | Grants permission to retrieve a resource policy | Read | catalog, database, rootcatalog\*, table | `aws:ResourceTag/${TagKey}` |
| `glue:GetSchema` | Grants permission to retrieve a schema container | Read | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetSchemaByDefinition` | Grants permission to retrieve a schema version based on schema definition | Read | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetSchemaVersion` | Grants permission to retrieve a schema version | Read | registry, schema | `aws:ResourceTag/${TagKey}` |
| `glue:GetSchemaVersionsDiff` | Grants permission to compare two schema versions in schema registry | Read | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetSecurityConfiguration` | Grants permission to retrieve a security configuration | Read | not listed | not listed |
| `glue:GetSecurityConfigurations` | Grants permission to retrieve one or more security configurations | Read | not listed | not listed |
| `glue:GetSession` | Grants permission to retrieve an interactive session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetSessionEndpoint` | Grants permission to retrieve an interactive session endpoint | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetStage` | Grants permission to get a stage for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStageAttempt` | Grants permission to get a stage attempt for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStageAttemptTaskList` | Grants permission to get the task list for a stage attempt for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStageAttemptTaskSummary` | Grants permission to get the task summary for a stage attempt for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStageFiles` | Grants permission to get stage files for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStages` | Grants permission to get stages for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStatement` | Grants permission to retrieve result and information about a statement in an interactive session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetStorage` | Grants permission to get storage details for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetStorageUnit` | Grants permission to get storage unit details for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:GetSystemLogsForJobRun` | Grants permission to retrieve system logs for a job run | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetSystemLogsForSession` | Grants permission to retrieve system logs for an interactive session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetTable` | Grants permission to retrieve a table | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetTableOptimizer` | Grants permission to return the configuration of all optimizers associated with a specified table | Read | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetTableVersion` | Grants permission to retrieve a version of a table | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetTableVersions` | Grants permission to retrieve a list of versions of a table | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetTables` | Grants permission to retrieve the tables in a database | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetTags` | Grants permission to retrieve all tags associated with a resource | Read | blueprint, catalog, connection, connectionType, crawler, customEntityType, dataQualityEvaluationConfig, database, devendpoint, job, trigger, usageProfile, workflow | `aws:ResourceTag/${TagKey}` |
| `glue:GetTrigger` | Grants permission to retrieve a trigger | Read | trigger\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetTriggers` | Grants permission to retrieve the triggers associated with a job | Read | not listed | not listed |
| `glue:GetUsageProfile` | Grants permission to retrieve a usage profile | Read | usageProfile\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetUserDefinedFunction` | Grants permission to retrieve a function definition | Read | catalog, database\*, rootcatalog\*, userdefinedfunction\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:GetUserDefinedFunctions` | Grants permission to retrieve multiple function definitions | Read | catalog, database\*, rootcatalog\*, userdefinedfunction\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:GetWorkflow` | Grants permission to retrieve a workflow | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetWorkflowRun` | Grants permission to retrieve a workflow run | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetWorkflowRunProperties` | Grants permission to retrieve workflow run properties | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:GetWorkflowRuns` | Grants permission to retrieve all runs of a workflow | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:GlueNotebookAuthorize` | Grants permission to access Glue Studio Notebooks | Permissions management, Write | not listed | not listed |
| `glue:GlueNotebookRefreshCredentials` | Grants permission to refresh Glue Studio Notebooks credentials | Permissions management, Write | not listed | not listed |
| `glue:ImportCatalogToGlue` | Grants permission to import an Athena data catalog into AWS Glue | Write | rootcatalog\* | `glue:LakeFormationPermissions` |
| `glue:ListBlueprints` | Grants permission to retrieve all blueprints | List | not listed | not listed |
| `glue:ListColumnStatisticsTaskRuns` | Grants permission to list all Column Statistics run-ids that have been executed for the account | Read | not listed | not listed |
| `glue:ListConnectionTypes` | Grants permission to list connection types in glue | Permissions management, Write | not listed | not listed |
| `glue:ListCrawlers` | Grants permission to retrieve all crawlers | List | not listed | not listed |
| `glue:ListCrawls` | Grants permission to retrieve crawl run history for a crawler | List | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListCustomEntityTypes` | Grants permission to retrieve all Custom Entity Types | List | not listed | not listed |
| `glue:ListDataQualityEvaluationConfigs` | Grants permission to retrieve a list of Data Quality evaluation configurations | List | dataQualityEvaluationConfig\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListDataQualityResults` | Grants permission to retrieve all Data Quality results | List | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListDataQualityRuleRecommendationRuns` | Grants permission to retrieve all Data Quality rule recommendation runs | List | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListDataQualityRulesetEvaluationRuns` | Grants permission to retrieve all Data Quality rule recommendation runs | List | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListDataQualityRulesets` | Grants permission to retrieve a list of Data Quality rulesets | List | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListDevEndpoints` | Grants permission to retrieve all development endpoints | List | not listed | not listed |
| `glue:ListEntities` | Grants permission to list entities in glue studio | Permissions management, Write | connection\*, connectionType, rootcatalog\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListIntegrationResourceProperties` | Grants permission to list zero-ETL integration resource properties | List | catalog\*, connection\*, database\*, integrationResourceProperty\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListIntegrationTableProperties` | Grants permission to list zero-ETL integration table properties | List | not listed | not listed |
| `glue:ListJobUpgradeAnalyses` | Grants permission to list upgrade analyses for a job | List | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListJobs` | Grants permission to retrieve all current jobs | List | not listed | not listed |
| `glue:ListMLTransforms` | Grants permission to retrieve all ML Transforms | List | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListRegistries` | Grants permission to retrieve a list of schema registries | List | not listed | not listed |
| `glue:ListSchemaVersions` | Grants permission to retrieve a list of schema versions | List | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListSchemas` | Grants permission to retrieve a list of schema containers | List | registry | `aws:ResourceTag/${TagKey}` |
| `glue:ListSessions` | Grants permission to retrieve a list of interactive session | List | not listed | not listed |
| `glue:ListStatements` | Grants permission to retrieve a list of statements in an interactive session | List | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListTableOptimizerRuns` | Grants permission to list the history of previous optimizer runs for a specific table | List | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:ListTriggers` | Grants permission to retrieve all triggers | List | not listed | not listed |
| `glue:ListUsageProfiles` | Grants permission to retrieve a list of usage profiles | List | not listed | not listed |
| `glue:ListWorkflows` | Grants permission to retrieve all workflows | List | not listed | not listed |
| `glue:ManagedConnector` | Grants permission to use Glue managed connectors to query data | Permissions management, Write | not listed | not listed |
| `glue:ModifyIntegration` | Grants permission to modify a zero-ETL integration | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `glue:NotifyEvent` | Grants permission to notify an event to the event-driven workflow | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:PutDataCatalogEncryptionSettings` | Grants permission to update catalog encryption settings | Write | rootcatalog\* | not listed |
| `glue:PutDataQualityProfileAnnotation` | Grants permission to annotate all datapoints for a profile | Write | dataQualityRuleset\*, job\* | `aws:ResourceTag/${TagKey}` |
| `glue:PutDataQualityStatisticAnnotation` | Grants permission to annotate datapoints over time for a specific data quality statistic | Write | dataQualityRuleset\*, job\* | `aws:ResourceTag/${TagKey}` |
| `glue:PutResourcePolicy` | Grants permission to update a resource policy | Permissions management, Write | catalog, database, rootcatalog\*, table | `aws:ResourceTag/${TagKey}` |
| `glue:PutSchemaVersionMetadata` | Grants permission to add metadata to schema version | Write | registry, schema | `aws:ResourceTag/${TagKey}` |
| `glue:PutWorkflowRunProperties` | Grants permission to update workflow run properties | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:QuerySchemaVersionMetadata` | Grants permission to fetch metadata for a schema version | List | registry, schema | `aws:ResourceTag/${TagKey}` |
| `glue:RefreshOAuth2Tokens` | Grants permission to refresh the oauth2 tokens for connection during job execution | Permissions management, Write | connection\*, connectionType, rootcatalog\* | `aws:ResourceTag/${TagKey}` |
| `glue:RegisterConnectionType` | Grants permission to register connection type | Write | connectionType\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `glue:RegisterSchemaVersion` | Grants permission to create a new schema version | Write | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:RemoveSchemaVersionMetadata` | Grants permission to remove metadata from schema version | Write | registry, schema | `aws:ResourceTag/${TagKey}` |
| `glue:RenameTable` | Grants permission to rename a table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:RequestLogParsing` | Grants permission to request log parsing for SparkUI | Permissions management, Write | not listed | not listed |
| `glue:ResetJobBookmark` | Grants permission to reset a job bookmark | Write | not listed | not listed |
| `glue:ResumeWorkflowRun` | Grants permission to resume a workflow run | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:RunDataPreviewStatement` | Grants permission to run Data Preview Statement | Permissions management, Write | not listed | not listed |
| `glue:RunStatement` | Grants permission to run a code or statement in an interactive session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:SearchTables` | Grants permission to retrieve the tables in the catalog | Read | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:SendFeedback` | Grants permission to provide feedback about a glue completion experience in AWS Q | Write | not listed | not listed |
| `glue:SendRecipeAction` | Grants permission to execute a Data Preparation Recipe statement in data preview | Permissions management, Write | not listed | not listed |
| `glue:StartBlueprintRun` | Grants permission to start running a blueprint | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartColumnStatisticsTaskRun` | Grants permission to start a run for generating Column Statistics for the table | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartColumnStatisticsTaskRunSchedule` | Grants permission to start a column statistics task run schedule | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartCompletion` | Grants permission to create a completion request in Glue for AWS Q experience | Write | not listed | not listed |
| `glue:StartCrawler` | Grants permission to start a crawler | Write | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartCrawlerSchedule` | Grants permission to change the schedule state of a crawler to SCHEDULED | Write | not listed | not listed |
| `glue:StartDataQualityRuleRecommendationRun` | Grants permission to start a Data Quality rule recommendation run | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartDataQualityRulesetEvaluationRun` | Grants permission to start a Data Quality rule recommendation run | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartExportLabelsTaskRun` | Grants permission to start an Export Labels ML Task Run | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartImportLabelsTaskRun` | Grants permission to start an Import Labels ML Task Run | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartJobRun` | Grants permission to start running a job | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartJobUpgradeAnalysis` | Grants permission to start running upgrade analysis for a job | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartMLEvaluationTaskRun` | Grants permission to start an Evaluation ML Task Run | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartMLLabelingSetGenerationTaskRun` | Grants permission to start a Labeling Set Generation ML Task Run | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartNotebook` | Grants permission to start Glue Studio Notebooks | Permissions management, Write | not listed | not listed |
| `glue:StartTrigger` | Grants permission to start a trigger | Write | trigger\* | `aws:ResourceTag/${TagKey}` |
| `glue:StartWorkflowRun` | Grants permission to start running a workflow | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopColumnStatisticsTaskRun` | Grants permission to stop execution for Column Statistics run | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopColumnStatisticsTaskRunSchedule` | Grants permission to stop a column statistics task run schedule | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopCrawler` | Grants permission to stop a running crawler | Write | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopCrawlerSchedule` | Grants permission to set the schedule state of a crawler to NOT\_SCHEDULED | Write | not listed | not listed |
| `glue:StopJobUpgradeAnalysis` | Grants permission to stop an on-going upgrade analysis for a job | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopSession` | Grants permission to stop an interactive session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopTrigger` | Grants permission to stop a trigger | Write | trigger\* | `aws:ResourceTag/${TagKey}` |
| `glue:StopWorkflowRun` | Grants permission to stop a workflow run | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:TagResource` | Grants permission to add tags to a resource | Tagging, Write | blueprint, catalog, connection, connectionType, crawler, customEntityType, dataQualityEvaluationConfig, dataQualityRuleset, database, devendpoint, integration, integrationResourceProperty, job, mlTransform, registry, schema, session, trigger, usageProfile, workflow | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:LakeFormationPermissions` |
| `glue:TerminateNotebook` | Grants permission to terminate Glue Studio Notebooks | Permissions management, Write | not listed | not listed |
| `glue:TestConnection` | Grants permission to test connection in Glue Studio | Permissions management, Write | connection, connectionType | `aws:ResourceTag/${TagKey}` |
| `glue:UntagResource` | Grants permission to remove tags associated with a resource | Tagging, Write | blueprint, catalog, connection, connectionType, crawler, customEntityType, dataQualityEvaluationConfig, dataQualityRuleset, database, devendpoint, integration, integrationResourceProperty, job, mlTransform, registry, schema, session, trigger, usageProfile, workflow | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `glue:LakeFormationPermissions` |
| `glue:UpdateBlueprint` | Grants permission to update a blueprint | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateCatalog` | Grants permission to update a catalog | Write | catalog, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:UpdateClassifier` | Grants permission to update a classifier | Write | not listed | not listed |
| `glue:UpdateColumnStatisticsForPartition` | Grants permission to update partition statistics of columns | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:UpdateColumnStatisticsForTable` | Grants permission to update table statistics of columns | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:UpdateColumnStatisticsTaskSettings` | Grants permission to update settings for a column statistics task | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateConnection` | Grants permission to update a connection | Write | connection\*, connectionType, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:ConnectionType`, `glue:CredentialVendingMode`, `glue:InstanceUrl`, `glue:LakeFormationPermissions` |
| `glue:UpdateCrawler` | Grants permission to update a crawler | Write | crawler\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateCrawlerSchedule` | Grants permission to update the schedule of a crawler | Write | not listed | not listed |
| `glue:UpdateDataQualityEvaluationConfig` | Grants permission to update a Data Quality evaluation configuration | Write | dataQualityEvaluationConfig\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateDataQualityRuleset` | Grants permission to update a Data Quality ruleset | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateDatabase` | Grants permission to update a database | Write | catalog, database\*, rootcatalog\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:UpdateDevEndpoint` | Grants permission to update a development endpoint | Write | devendpoint\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateGlueIdentityCenterConfiguration` | Grants permission to update the managed Idc application | Write | not listed | not listed |
| `glue:UpdateIntegrationResourceProperty` | Grants permission to update the integration resource property | Write | catalog\*, connection\*, database\*, integrationResourceProperty\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateIntegrationTableProperties` | Grants permission to update the integration table properties | Write | catalog\*, connection\*, database\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateJob` | Grants permission to update a job | Write | job\* | `aws:ResourceTag/${TagKey}`, `glue:SecurityGroupIds`, `glue:SubnetIds`, `glue:VpcIds` |
| `glue:UpdateJobFromSourceControl` | Grants permission to update a job from source control provider | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateMLTransform` | Grants permission to update an ML Transform | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdatePartition` | Grants permission to update a partition | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:UpdateRegistry` | Grants permission to update a schema registry | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateSchema` | Grants permission to update a schema container | Write | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateSourceControlFromJob` | Grants permission to update source control provider from a job | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateTable` | Grants permission to update a table | Write | catalog, database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}`, `glue:FederatedAuthorizationSource`, `glue:LakeFormationPermissions` |
| `glue:UpdateTableOptimizer` | Grants permission to update the configuration for an existing table optimizer | Write | database\*, rootcatalog\*, table\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateTrigger` | Grants permission to update a trigger | Write | trigger\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateUsageProfile` | Grants permission to update a usage profile | Write | usageProfile\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpdateUserDefinedFunction` | Grants permission to update a function definition | Write | catalog, database\*, rootcatalog\*, userdefinedfunction\* | `aws:ResourceTag/${TagKey}`, `glue:LakeFormationPermissions` |
| `glue:UpdateWorkflow` | Grants permission to update a workflow | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `glue:UpgradeJob` | Grants permission to upgrade a job to the latest version | Write | job\* | `aws:ResourceTag/${TagKey}` |
| `glue:UseGlueStudio` | Grants permission to use Glue Studio and access its internal APIs | Permissions management, Write | not listed | not listed |
| `glue:AccessDataQualityRuntimeConfiguration` | Grants permission to retrieve runtime configuration for Data Quality features | Read | not listed | not listed |
| `glue:AuthorizeInboundIntegration` | Grants permission to Glue to continuously validate that the target Arn can receive data replicated from the source ARN | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `glue:CreateInboundIntegration` | Grants permission to the source principal to create an inbound integration for data to be replicated from the source into the target | Write | not listed | not listed |
| `glue:PassConnection` | Grants permission to pass glue connection name in input for APIs that require them | Write | connection\* | `aws:ResourceTag/${TagKey}` |
| `glue:PublishDataQuality` | Grants permission to publish Data Quality results | Write | dataQualityRuleset\* | `aws:ResourceTag/${TagKey}` |
| `glue:UseMLTransforms` | Grants permission to use an ML Transform from within a Glue ETL Script | Write | mlTransform\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `blueprint` | `arn:${Partition}:glue:${Region}:${Account}:blueprint/${BlueprintName}` | `aws:ResourceTag/${TagKey}` |
| `catalog` | `arn:${Partition}:glue:${Region}:${Account}:catalog/${CatalogName}` | `aws:ResourceTag/${TagKey}` |
| `completion` | `arn:${Partition}:glue:${Region}:${Account}:completion/${CompletionId}` | not listed |
| `connection` | `arn:${Partition}:glue:${Region}:${Account}:connection/${ConnectionName}` | `aws:ResourceTag/${TagKey}` |
| `connectionType` | `arn:${Partition}:glue:${Region}:${Account}:connectionType:${ConnectionTypeName}` | `aws:ResourceTag/${TagKey}` |
| `crawler` | `arn:${Partition}:glue:${Region}:${Account}:crawler/${CrawlerName}` | `aws:ResourceTag/${TagKey}` |
| `customEntityType` | `arn:${Partition}:glue:${Region}:${Account}:customEntityType/${CustomEntityTypeId}` | `aws:ResourceTag/${TagKey}` |
| `dataQualityEvaluationConfig` | `arn:${Partition}:glue:${Region}:${Account}:dataQualityEvaluationConfig/${EvaluationConfigName}` | `aws:ResourceTag/${TagKey}` |
| `dataQualityRuleset` | `arn:${Partition}:glue:${Region}:${Account}:dataQualityRuleset/${RulesetName}` | `aws:ResourceTag/${TagKey}` |
| `database` | `arn:${Partition}:glue:${Region}:${Account}:database/${DatabaseName}` | `aws:ResourceTag/${TagKey}` |
| `devendpoint` | `arn:${Partition}:glue:${Region}:${Account}:devEndpoint/${DevEndpointName}` | `aws:ResourceTag/${TagKey}` |
| `integration` | `arn:${Partition}:glue:${Region}:${Account}:integration:${IntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `integrationResourceProperty` | `arn:${Partition}:glue:${Region}:${Account}:integrationresourceproperty/${ResourceType}/${ResourceName}` | `aws:ResourceTag/${TagKey}` |
| `job` | `arn:${Partition}:glue:${Region}:${Account}:job/${JobName}` | `aws:ResourceTag/${TagKey}` |
| `mlTransform` | `arn:${Partition}:glue:${Region}:${Account}:mlTransform/${TransformId}` | `aws:ResourceTag/${TagKey}` |
| `registry` | `arn:${Partition}:glue:${Region}:${Account}:registry/${RegistryName}` | `aws:ResourceTag/${TagKey}` |
| `rootcatalog` | `arn:${Partition}:glue:${Region}:${Account}:catalog` | not listed |
| `schema` | `arn:${Partition}:glue:${Region}:${Account}:schema/${SchemaName}` | `aws:ResourceTag/${TagKey}` |
| `session` | `arn:${Partition}:glue:${Region}:${Account}:session/${SessionId}` | `aws:ResourceTag/${TagKey}` |
| `table` | `arn:${Partition}:glue:${Region}:${Account}:table/${DatabaseName}/${TableName}` | `aws:ResourceTag/${TagKey}` |
| `tableversion` | `arn:${Partition}:glue:${Region}:${Account}:tableVersion/${DatabaseName}/${TableName}/${TableVersionName}` | `aws:ResourceTag/${TagKey}` |
| `trigger` | `arn:${Partition}:glue:${Region}:${Account}:trigger/${TriggerName}` | `aws:ResourceTag/${TagKey}` |
| `usageProfile` | `arn:${Partition}:glue:${Region}:${Account}:usageProfile/${UsageProfileId}` | `aws:ResourceTag/${TagKey}` |
| `userdefinedfunction` | `arn:${Partition}:glue:${Region}:${Account}:userDefinedFunction/${DatabaseName}/${UserDefinedFunctionName}` | `aws:ResourceTag/${TagKey}` |
| `workflow` | `arn:${Partition}:glue:${Region}:${Account}:workflow/${WorkflowName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `glue:ConnectionType` | Filters access by the connection type specified in the request | String |
| `glue:CredentialIssuingService` | Filters access by the service from which the credentials of the request is issued | String |
| `glue:CredentialVendingMode` | Filters access by the credential vending mode connection property specified in the request | String |
| `glue:EnabledForRedshiftAutoDiscovery` | Filters access by the presence of the key configured for role's identity-based policy | Bool |
| `glue:FederatedAuthorizationSource` | Filters access by whether the resource belongs to federated authorization | String |
| `glue:InstanceUrl` | Filters access by the URL and INSTANCE\_URL connection property specified in the request | String |
| `glue:LakeFormationPermissions` | Filters access by whether Lake Formation permission checks will be performed for a given caller and the Glue resource | String |
| `glue:RoleAssumedBy` | Filters access by the service from which the credentials of the request is obtained by assuming the customer role | String |
| `glue:SecurityGroupIds` | Filters access by the ID of security groups configured for the Glue job | ArrayOfString |
| `glue:SubnetIds` | Filters access by the ID of subnets configured for the Glue job | ArrayOfString |
| `glue:VpcIds` | Filters access by the ID of the VPC configured for the Glue job | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchDeleteConnection` | not listed | `glue:BatchDeleteConnection`, `glue:DeleteConnection` |
| `BatchDeleteTableVersion` | not listed | `glue:BatchDeleteTableVersion`, `glue:DeleteTableVersion` |
| `BatchGetBlueprints` | not listed | `glue:BatchGetBlueprints`, `glue:GetBlueprint` |
| `BatchGetCrawlers` | not listed | `glue:BatchGetCrawlers` |
| `BatchGetCustomEntityTypes` | not listed | `glue:BatchGetCustomEntityTypes`, `glue:GetCustomEntityType` |
| `BatchGetDataQualityResult` | not listed | `glue:GetDataQualityResult` |
| `BatchGetDataQualityResultV2` | not listed | `glue:GetDataQualityResult` |
| `BatchGetDataQualityRulesetEvaluationRun` | not listed | `glue:GetDataQualityRulesetEvaluationRun` |
| `BatchGetDevEndpoints` | not listed | `glue:BatchGetDevEndpoints`, `glue:GetDevEndpoint` |
| `BatchGetJobs` | not listed | `glue:BatchGetJobs`, `glue:GetJob` |
| `BatchGetTableOptimizer` | not listed | `glue:BatchGetTableOptimizer` |
| `BatchGetTriggers` | not listed | `glue:BatchGetTriggers`, `glue:GetTrigger` |
| `BatchGetWorkflows` | not listed | `glue:BatchGetWorkflows`, `glue:GetWorkflow` |
| `BatchPutDataQualityStatisticAnnotation` | not listed | `glue:PutDataQualityStatisticAnnotation` |
| `BatchStopJobRun` | not listed | `glue:BatchStopJobRun` |
| `CancelDataQualityRuleRecommendationRun` | not listed | `glue:CancelDataQualityRuleRecommendationRun` |
| `CancelDataQualityRulesetEvaluationRun` | not listed | `glue:CancelDataQualityRulesetEvaluationRun` |
| `CancelMLTaskRun` | not listed | `glue:CancelMLTaskRun` |
| `CancelStatement` | not listed | `glue:CancelStatement` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/glue/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/glue/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 190-205 the Markdown twin wraps 6 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: the Service Authorization Reference JSON lists 37 actions for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).
- Other parts of this prefix: [glue-2.md](glue-2.md).

## Related

- [README](README.md)
