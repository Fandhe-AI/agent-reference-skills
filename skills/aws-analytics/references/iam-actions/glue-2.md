---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html
---

# AWS Glue IAM actions, resources and condition keys (`glue`) (part 2/2)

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

### Resource types (continued)

| Resource type | ARN | Condition keys |
|---|---|---|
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
| `AssociateGlossaryTerms` | not listed | `glue:AssociateGlossaryTerms` |
| `BatchDeleteConnection` | not listed | `glue:BatchDeleteConnection`, `glue:DeleteConnection` |
| `BatchDeleteTableVersion` | not listed | `glue:BatchDeleteTableVersion`, `glue:DeleteTableVersion` |
| `BatchGetBlueprints` | not listed | `glue:BatchGetBlueprints`, `glue:GetBlueprint` |
| `BatchGetCrawlers` | not listed | `glue:BatchGetCrawlers` |
| `BatchGetCustomEntityTypes` | not listed | `glue:BatchGetCustomEntityTypes`, `glue:GetCustomEntityType` |
| `BatchGetDataQualityResult` | not listed | `glue:GetDataQualityResult` |
| `BatchGetDataQualityResultV2` | not listed | `glue:GetDataQualityResult` |
| `BatchGetDataQualityRulesetEvaluationRun` | not listed | `glue:GetDataQualityRulesetEvaluationRun` |
| `BatchGetDevEndpoints` | not listed | `glue:BatchGetDevEndpoints`, `glue:GetDevEndpoint` |
| `BatchGetIterableForms` | not listed | `glue:BatchGetIterableForms` |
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
| `CheckSchemaVersionValidity` | not listed | `glue:CheckSchemaVersionValidity` |
| `CreateBlueprint` | not listed | `glue:CreateBlueprint`, `glue:TagResource` |
| `CreateCatalog` | not listed | `glue:CreateCatalog`, `glue:PassConnection`, `glue:TagResource`, `iam:PassRole` |
| `CreateClassifier` | not listed | `glue:CreateClassifier` |
| `CreateColumnStatisticsTaskSettings` | not listed | `glue:CreateColumnStatisticsTaskSettings`, `iam:PassRole` |
| `CreateConnection` | not listed | `glue:CreateConnection`, `glue:DescribeConnectionType`, `glue:TagResource`, `iam:PassRole` |
| `CreateCrawler` | not listed | `glue:CreateCrawler`, `glue:TagResource`, `iam:PassRole` |
| `CreateCustomEntityType` | not listed | `glue:CreateCustomEntityType`, `glue:TagResource` |
| `CreateDataQualityEvaluationConfig` | not listed | `glue:CreateDataQualityEvaluationConfig`, `glue:TagResource`, `iam:PassRole` |
| `CreateDataQualityRuleset` | not listed | `glue:CreateDataQualityRuleset`, `glue:TagResource` |
| `CreateDatabase` | not listed | `glue:CreateDatabase`, `glue:PassConnection`, `glue:TagResource` |
| `CreateDevEndpoint` | not listed | `glue:CreateDevEndpoint`, `glue:TagResource`, `iam:PassRole` |
| `CreateGlossary` | not listed | `glue:CreateGlossary` |
| `CreateGlossaryTerm` | not listed | `glue:CreateGlossaryTerm` |
| `CreateGlueIdentityCenterConfiguration` | not listed | `glue:CreateGlueIdentityCenterConfiguration` |
| `CreateIntegration` | not listed | `glue:CreateIntegration`, `glue:TagResource` |
| `CreateIntegrationResourceProperty` | not listed | `glue:CreateIntegrationResourceProperty`, `glue:TagResource`, `iam:PassRole` |
| `CreateIntegrationTableProperties` | not listed | `glue:CreateIntegrationTableProperties` |
| `CreateJob` | not listed | `glue:CreateJob`, `glue:GetUsageProfile`, `glue:TagResource`, `iam:PassRole` |
| `CreateMLTransform` | not listed | `glue:CreateMLTransform`, `glue:TagResource`, `iam:PassRole` |
| `CreatePartition` | not listed | `glue:CreatePartition` |
| `CreatePartitionIndex` | not listed | `glue:UpdateTable` |
| `CreateRegistry` | not listed | `glue:CreateRegistry`, `glue:TagResource` |
| `CreateSchema` | not listed | `glue:CreateSchema`, `glue:TagResource` |
| `CreateScript` | not listed | `glue:CreateScript` |
| `CreateSecurityConfiguration` | not listed | `glue:CreateSecurityConfiguration` |
| `CreateSession` | not listed | `glue:CreateSession`, `glue:GetUsageProfile`, `glue:TagResource`, `iam:PassRole` |
| `CreateTable` | not listed | `glue:CreateTable`, `glue:PassConnection`, `iam:PassRole` |
| `CreateTableOptimizer` | not listed | `glue:CreateTableOptimizer`, `glue:PassConnection`, `iam:PassRole` |
| `CreateTrigger` | not listed | `glue:CreateTrigger`, `glue:TagResource` |
| `CreateUsageProfile` | not listed | `glue:CreateUsageProfile`, `glue:TagResource` |
| `CreateUserDefinedFunction` | not listed | `glue:CreateUserDefinedFunction` |
| `CreateWorkflow` | not listed | `glue:CreateWorkflow`, `glue:TagResource` |
| `DeleteAsset` | not listed | `glue:DeleteAsset` |
| `DeleteAttachment` | not listed | `glue:DeleteAttachment` |
| `DeleteBlueprint` | not listed | `glue:DeleteBlueprint` |
| `DeleteCatalog` | not listed | `glue:DeleteCatalog` |
| `DeleteClassifier` | not listed | `glue:DeleteClassifier` |
| `DeleteColumnStatisticsForPartition` | not listed | `glue:UpdatePartition` |
| `DeleteColumnStatisticsForTable` | not listed | `glue:UpdateTable` |
| `DeleteColumnStatisticsTaskSettings` | not listed | `glue:DeleteColumnStatisticsTaskSettings` |
| `DeleteConnection` | not listed | `glue:DeleteConnection` |
| `DeleteConnectionType` | not listed | `glue:DeleteConnectionType` |
| `DeleteCrawler` | not listed | `glue:DeleteCrawler` |
| `DeleteCustomEntityType` | not listed | `glue:DeleteCustomEntityType` |
| `DeleteDataQualityEvaluationConfig` | not listed | `glue:DeleteDataQualityEvaluationConfig` |
| `DeleteDataQualityRuleset` | not listed | `glue:DeleteDataQualityRuleset` |
| `DeleteDatabase` | not listed | `glue:DeleteDatabase` |
| `DeleteDevEndpoint` | not listed | `glue:DeleteDevEndpoint` |
| `DeleteFormType` | not listed | `glue:DeleteFormType` |
| `DeleteGlossary` | not listed | `glue:DeleteGlossary` |
| `DeleteGlossaryTerm` | not listed | `glue:DeleteGlossaryTerm` |
| `DeleteGlueIdentityCenterConfiguration` | not listed | `glue:DeleteGlueIdentityCenterConfiguration` |
| `DeleteIntegration` | not listed | `glue:DeleteIntegration` |
| `DeleteIntegrationResourceProperty` | not listed | `glue:DeleteIntegrationResourceProperty` |
| `DeleteIntegrationTableProperties` | not listed | `glue:DeleteIntegrationTableProperties` |
| `DeleteJob` | not listed | `glue:DeleteJob` |
| `DeleteMLTransform` | not listed | `glue:DeleteMLTransform` |
| `DeletePartition` | not listed | `glue:DeletePartition` |
| `DeletePartitionIndex` | not listed | `glue:UpdateTable` |
| `DeleteRegistry` | not listed | `glue:DeleteRegistry` |
| `DeleteSchema` | not listed | `glue:DeleteSchema` |
| `DeleteSchemaVersions` | not listed | `glue:DeleteSchemaVersions` |
| `DeleteSecurityConfiguration` | not listed | `glue:DeleteSecurityConfiguration` |
| `DeleteSession` | not listed | `glue:DeleteSession` |
| `DeleteTable` | not listed | `glue:DeleteTable` |
| `DeleteTableOptimizer` | not listed | `glue:DeleteTableOptimizer` |
| `DeleteTableVersion` | not listed | `glue:DeleteTableVersion` |
| `DeleteTrigger` | not listed | `glue:DeleteTrigger` |
| `DeleteUsageProfile` | not listed | `glue:DeleteUsageProfile` |
| `DeleteUserDefinedFunction` | not listed | `glue:DeleteUserDefinedFunction` |
| `DeleteWorkflow` | not listed | `glue:DeleteWorkflow` |
| `DescribeConnectionType` | not listed | `glue:DescribeConnectionType` |
| `DescribeEntity` | not listed | `glue:DescribeEntity` |
| `DescribeInboundIntegrations` | not listed | `glue:DescribeInboundIntegrations` |
| `DescribeIntegrations` | not listed | `glue:DescribeIntegrations` |
| `DisassociateGlossaryTerms` | not listed | `glue:DisassociateGlossaryTerms` |
| `GetAsset` | not listed | `glue:GetAsset` |
| `GetAssetType` | not listed | `glue:GetAssetType` |
| `GetBlueprint` | not listed | `glue:GetBlueprint` |
| `GetBlueprintRun` | not listed | `glue:GetBlueprintRun` |
| `GetBlueprintRuns` | not listed | `glue:GetBlueprintRuns` |
| `GetCatalog` | not listed | `glue:GetCatalog` |
| `GetCatalogDiscovery` | not listed | `aws-catalog:GetCatalogDiscovery` |
| `GetCatalogImportStatus` | not listed | `glue:GetCatalogImportStatus` |
| `GetCatalogs` | not listed | `glue:GetCatalogs`, `athena:GetCatalogs` |
| `GetClassifier` | not listed | `glue:GetClassifier` |
| `GetClassifiers` | not listed | `glue:GetClassifiers` |
| `GetColumnStatisticsForPartition` | not listed | `glue:GetPartition` |
| `GetColumnStatisticsForTable` | not listed | `glue:GetTable` |
| `GetColumnStatisticsTaskRun` | not listed | `glue:GetColumnStatisticsTaskRun` |
| `GetColumnStatisticsTaskRuns` | not listed | `glue:GetColumnStatisticsTaskRuns` |
| `GetColumnStatisticsTaskSettings` | not listed | `glue:GetColumnStatisticsTaskSettings` |
| `GetConnection` | not listed | `glue:GetConnection` |
| `GetConnections` | not listed | `glue:GetConnections` |
| `GetCrawler` | not listed | `glue:GetCrawler` |
| `GetCrawlerMetrics` | not listed | `glue:GetCrawlerMetrics` |
| `GetCrawlers` | not listed | `glue:GetCrawlers` |
| `GetCustomEntityType` | not listed | `glue:GetCustomEntityType` |
| `GetDashboardUrl` | not listed | `glue:GetDashboardUrl` |
| `GetDataCatalogEncryptionSettings` | not listed | `glue:GetDataCatalogEncryptionSettings` |
| `GetDataCatalogExportConfiguration` | not listed | `glue:GetDataCatalogExportConfiguration` |
| `GetDataQualityEvaluationConfig` | not listed | `glue:GetDataQualityEvaluationConfig` |
| `GetDataQualityModel` | not listed | `glue:GetDataQualityModel` |
| `GetDataQualityModelResult` | not listed | `glue:GetDataQualityModelResult` |
| `GetDataQualityResult` | not listed | `glue:GetDataQualityResult` |
| `GetDataQualityResultV2` | not listed | `glue:GetDataQualityResult` |
| `GetDataQualityRuleRecommendationRun` | not listed | `glue:GetDataQualityRuleRecommendationRun` |
| `GetDataQualityRuleset` | not listed | `glue:GetDataQualityRuleset` |
| `GetDataQualityRulesetEvaluationRun` | not listed | `glue:GetDataQualityRulesetEvaluationRun` |
| `GetDatabase` | not listed | `glue:GetDatabase` |
| `GetDatabases` | not listed | `glue:GetDatabases` |
| `GetDataflowGraph` | not listed | `glue:GetDataflowGraph` |
| `GetDevEndpoint` | not listed | `glue:GetDevEndpoint` |
| `GetDevEndpoints` | not listed | `glue:GetDevEndpoints` |
| `GetEntityRecords` | not listed | `glue:GetEntityRecords` |
| `GetFormType` | not listed | `glue:GetFormType` |
| `GetGlossary` | not listed | `glue:GetGlossary` |
| `GetGlossaryTerm` | not listed | `glue:GetGlossaryTerm` |
| `GetGlueIdentityCenterConfiguration` | not listed | `glue:GetGlueIdentityCenterConfiguration` |
| `GetIntegrationResourceProperty` | not listed | `glue:GetIntegrationResourceProperty` |
| `GetIntegrationTableProperties` | not listed | `glue:GetIntegrationTableProperties` |
| `GetJob` | not listed | `glue:GetJob`, `iam:PassRole` |
| `GetJobBookmark` | not listed | `glue:GetJobBookmark` |
| `GetJobRun` | not listed | `glue:GetJobRun` |
| `GetJobRuns` | not listed | `glue:GetJobRuns` |
| `GetJobUpgradeAnalysis` | not listed | `glue:GetJobUpgradeAnalysis` |
| `GetJobs` | not listed | `glue:GetJobs`, `iam:PassRole` |
| `GetLineageNode` | not listed | `glue:GetLineageNode` |
| `GetMLTaskRun` | not listed | `glue:GetMLTaskRun` |
| `GetMLTaskRuns` | not listed | `glue:GetMLTaskRuns` |
| `GetMLTransform` | not listed | `glue:GetMLTransform` |
| `GetMLTransforms` | not listed | `glue:GetMLTransforms` |
| `GetMapping` | not listed | `glue:GetMapping` |
| `GetMaterializedViewRefreshTaskRun` | not listed | `glue:GetMaterializedViewRefreshTaskRun` |
| `GetPartition` | not listed | `glue:GetPartition` |
| `GetPartitions` | not listed | `glue:GetPartitions` |
| `GetPlan` | not listed | `glue:GetPlan` |
| `GetRegistry` | not listed | `glue:GetRegistry` |
| `GetSchema` | not listed | `glue:GetSchema` |
| `GetSchemaByDefinition` | not listed | `glue:GetSchemaByDefinition` |
| `GetSchemaVersion` | not listed | `glue:GetSchemaVersion` |
| `GetSchemaVersionsDiff` | not listed | `glue:GetSchemaVersionsDiff` |
| `GetSecurityConfiguration` | not listed | `glue:GetSecurityConfiguration` |
| `GetSecurityConfigurations` | not listed | `glue:GetSecurityConfigurations` |
| `GetSession` | not listed | `glue:GetSession` |
| `GetSessionEndpoint` | not listed | `glue:GetSessionEndpoint` |
| `GetStatement` | not listed | `glue:GetStatement` |
| `GetSystemLogsForJobRun` | not listed | `glue:GetDatabases`, `glue:GetSystemLogsForJobRun`, `glue:SearchTables` |
| `GetSystemLogsForSession` | not listed | `glue:GetDatabases`, `glue:GetSystemLogsForSession`, `glue:SearchTables` |
| `GetSystemTable` | not listed | `glue:GetSystemTable` |
| `GetTable` | not listed | `glue:GetTable`, `athena:GetTable` |
| `GetTableOptimizer` | not listed | `glue:GetTableOptimizer` |
| `GetTableVersion` | not listed | `glue:GetTableVersion` |
| `GetTableVersions` | not listed | `glue:GetTableVersions` |
| `GetTables` | not listed | `glue:GetTables`, `athena:GetTables` |
| `GetTags` | not listed | `glue:GetTags` |
| `GetTrigger` | not listed | `glue:GetTrigger` |
| `GetTriggers` | not listed | `glue:GetTriggers` |
| `GetUsageProfile` | not listed | `glue:GetUsageProfile` |
| `GetUserDefinedFunction` | not listed | `glue:GetUserDefinedFunction` |
| `GetUserDefinedFunctions` | not listed | `glue:GetUserDefinedFunctions` |
| `GetWorkflow` | not listed | `glue:GetWorkflow` |
| `GetWorkflowRun` | not listed | `glue:GetWorkflowRun` |
| `GetWorkflowRunProperties` | not listed | `glue:GetWorkflowRunProperties` |
| `GetWorkflowRuns` | not listed | `glue:GetWorkflowRuns` |
| `ImportCatalogToGlue` | not listed | `glue:ImportCatalogToGlue` |
| `ListAssetTypes` | not listed | `glue:ListAssetTypes` |
| `ListBlueprints` | not listed | `glue:ListBlueprints` |
| `ListColumnStatisticsTaskRuns` | not listed | `glue:ListColumnStatisticsTaskRuns` |
| `ListConnectionTypes` | not listed | `glue:ListConnectionTypes` |
| `ListCrawlers` | not listed | `glue:ListCrawlers` |
| `ListCrawls` | not listed | `glue:ListCrawls` |
| `ListCustomEntityTypes` | not listed | `glue:ListCustomEntityTypes` |
| `ListDataQualityEvaluationConfigs` | not listed | `glue:ListDataQualityEvaluationConfigs` |
| `ListDataQualityResults` | not listed | `glue:ListDataQualityResults` |
| `ListDataQualityResultsV2` | not listed | `glue:ListDataQualityResults` |
| `ListDataQualityRuleRecommendationRuns` | not listed | `glue:ListDataQualityRuleRecommendationRuns` |
| `ListDataQualityRulesetEvaluationRuns` | not listed | `glue:ListDataQualityRulesetEvaluationRuns` |
| `ListDataQualityRulesets` | not listed | `glue:ListDataQualityRulesets` |
| `ListDataQualityStatisticAnnotations` | not listed | `glue:GetDataQualityResult` |
| `ListDataQualityStatistics` | not listed | `glue:GetDataQualityResult` |
| `ListDevEndpoints` | not listed | `glue:ListDevEndpoints` |
| `ListEntities` | not listed | `glue:ListEntities` |
| `ListFormTypes` | not listed | `glue:ListFormTypes` |
| `ListGlossaries` | not listed | `glue:ListGlossaries` |
| `ListGlossaryTerms` | not listed | `glue:ListGlossaryTerms` |
| `ListIntegrationResourceProperties` | not listed | `glue:ListIntegrationResourceProperties` |
| `ListIntegrationTableProperties` | not listed | `glue:ListIntegrationTableProperties` |
| `ListIterableForms` | not listed | `glue:ListIterableForms` |
| `ListJobs` | not listed | `glue:ListJobs` |
| `ListMLTransforms` | not listed | `glue:ListMLTransforms` |
| `ListMaterializedViewRefreshTaskRuns` | not listed | `glue:ListMaterializedViewRefreshTaskRuns` |
| `ListRegistries` | not listed | `glue:ListRegistries` |
| `ListSchemaVersions` | not listed | `glue:ListSchemaVersions` |
| `ListSchemas` | not listed | `glue:ListSchemas` |
| `ListSessions` | not listed | `glue:ListSessions` |
| `ListStatements` | not listed | `glue:ListStatements` |
| `ListTableOptimizerRuns` | not listed | `glue:ListTableOptimizerRuns` |
| `ListTriggers` | not listed | `glue:ListTriggers` |
| `ListUsageProfiles` | not listed | `glue:ListUsageProfiles` |
| `ListWorkflows` | not listed | `glue:ListWorkflows` |
| `ModifyIntegration` | not listed | `glue:ModifyIntegration` |
| `PostLineageEvent` | not listed | `glue:PostLineageEvent` |
| `PublishDataQualityResultV2` | not listed | `glue:PublishDataQuality` |
| `PutAsset` | not listed | `glue:PutAsset` |
| `PutAttachment` | not listed | `glue:PutAttachment` |
| `PutCatalogDiscovery` | not listed | `aws-catalog:PutCatalogDiscovery` |
| `PutDataCatalogEncryptionSettings` | not listed | `glue:PutDataCatalogEncryptionSettings`, `iam:PassRole` |
| `PutDataCatalogExportConfiguration` | not listed | `glue:PutDataCatalogExportConfiguration` |
| `PutDataQualityProfileAnnotation` | not listed | `glue:PutDataQualityProfileAnnotation` |
| `PutFormType` | not listed | `glue:PutFormType` |
| `PutSchemaVersionMetadata` | not listed | `glue:PutSchemaVersionMetadata` |
| `PutWorkflowRunProperties` | not listed | `glue:PutWorkflowRunProperties` |
| `QuerySchemaVersionMetadata` | not listed | `glue:QuerySchemaVersionMetadata` |
| `RegisterConnectionType` | not listed | `glue:RegisterConnectionType`, `glue:TagResource` |
| `RegisterSchemaVersion` | not listed | `glue:RegisterSchemaVersion` |
| `RemoveSchemaVersionMetadata` | not listed | `glue:RemoveSchemaVersionMetadata` |
| `ResetJobBookmark` | not listed | `glue:ResetJobBookmark` |
| `ResumeWorkflowRun` | not listed | `glue:ResumeWorkflowRun` |
| `RunStatement` | not listed | `glue:RunStatement` |
| `SearchAssets` | not listed | `glue:SearchAssets` |
| `SearchTables` | not listed | `glue:SearchTables` |
| `StartBlueprintRun` | not listed | `glue:StartBlueprintRun`, `iam:PassRole` |
| `StartColumnStatisticsTaskRun` | not listed | `glue:StartColumnStatisticsTaskRun`, `iam:PassRole` |
| `StartColumnStatisticsTaskRunSchedule` | not listed | `glue:StartColumnStatisticsTaskRunSchedule` |
| `StartCrawler` | not listed | `glue:StartCrawler` |
| `StartCrawlerSchedule` | not listed | `glue:StartCrawlerSchedule` |
| `StartDataQualityRuleRecommendationRun` | not listed | `glue:StartDataQualityRuleRecommendationRun`, `iam:PassRole` |
| `StartDataQualityRulesetEvaluationRun` | not listed | `glue:StartDataQualityRulesetEvaluationRun`, `iam:PassRole` |
| `StartExportLabelsTaskRun` | not listed | `glue:StartExportLabelsTaskRun` |
| `StartImportLabelsTaskRun` | not listed | `glue:StartImportLabelsTaskRun` |
| `StartJobRun` | not listed | `glue:GetUsageProfile`, `glue:StartJobRun` |
| `StartJobUpgradeAnalysis` | not listed | `glue:StartJobUpgradeAnalysis` |
| `StartMLEvaluationTaskRun` | not listed | `glue:StartMLEvaluationTaskRun` |
| `StartMLLabelingSetGenerationTaskRun` | not listed | `glue:StartMLLabelingSetGenerationTaskRun` |
| `StartMaterializedViewRefreshTaskRun` | not listed | `glue:StartMaterializedViewRefreshTaskRun` |
| `StartTrigger` | not listed | `glue:StartTrigger` |
| `StartWorkflowRun` | not listed | `glue:StartWorkflowRun` |
| `StopColumnStatisticsTaskRun` | not listed | `glue:StopColumnStatisticsTaskRun` |
| `StopColumnStatisticsTaskRunSchedule` | not listed | `glue:StopColumnStatisticsTaskRunSchedule` |
| `StopCrawler` | not listed | `glue:StopCrawler` |
| `StopCrawlerSchedule` | not listed | `glue:StopCrawlerSchedule` |
| `StopJobUpgradeAnalysis` | not listed | `glue:StopJobUpgradeAnalysis` |
| `StopMaterializedViewRefreshTaskRun` | not listed | `glue:StopMaterializedViewRefreshTaskRun` |
| `StopSession` | not listed | `glue:StopSession` |
| `StopTrigger` | not listed | `glue:StopTrigger` |
| `StopWorkflowRun` | not listed | `glue:StopWorkflowRun` |
| `TagResource` | not listed | `glue:TagResource` |
| `TestConnection` | not listed | `glue:TestConnection`, `iam:PassRole` |
| `UntagResource` | not listed | `glue:UntagResource` |
| `UpdateAsset` | not listed | `glue:UpdateAsset` |
| `UpdateBlueprint` | not listed | `glue:UpdateBlueprint` |
| `UpdateCatalog` | not listed | `glue:UpdateCatalog`, `iam:PassRole` |
| `UpdateClassifier` | not listed | `glue:UpdateClassifier` |
| `UpdateColumnStatisticsForPartition` | not listed | `glue:UpdatePartition` |
| `UpdateColumnStatisticsForTable` | not listed | `glue:UpdateTable` |
| `UpdateColumnStatisticsTaskSettings` | not listed | `glue:UpdateColumnStatisticsTaskSettings`, `iam:PassRole` |
| `UpdateConnection` | not listed | `glue:DescribeConnectionType`, `glue:UpdateConnection`, `iam:PassRole` |
| `UpdateCrawler` | not listed | `glue:UpdateCrawler`, `iam:PassRole` |
| `UpdateCrawlerSchedule` | not listed | `glue:UpdateCrawlerSchedule` |
| `UpdateDataQualityEvaluationConfig` | not listed | `glue:UpdateDataQualityEvaluationConfig`, `iam:PassRole` |
| `UpdateDataQualityRuleset` | not listed | `glue:UpdateDataQualityRuleset` |
| `UpdateDatabase` | not listed | `glue:UpdateDatabase` |
| `UpdateDevEndpoint` | not listed | `glue:UpdateDevEndpoint` |
| `UpdateGlossary` | not listed | `glue:UpdateGlossary` |
| `UpdateGlossaryTerm` | not listed | `glue:UpdateGlossaryTerm` |
| `UpdateGlueIdentityCenterConfiguration` | not listed | `glue:UpdateGlueIdentityCenterConfiguration` |
| `UpdateIntegrationResourceProperty` | not listed | `glue:UpdateIntegrationResourceProperty`, `iam:PassRole` |
| `UpdateIntegrationTableProperties` | not listed | `glue:UpdateIntegrationTableProperties` |
| `UpdateJob` | not listed | `glue:GetUsageProfile`, `glue:UpdateJob`, `iam:PassRole` |
| `UpdateJobFromSourceControl` | not listed | `glue:UpdateJobFromSourceControl` |
| `UpdateMLTransform` | not listed | `glue:UpdateMLTransform`, `iam:PassRole` |
| `UpdatePartition` | not listed | `glue:UpdatePartition` |
| `UpdateRegistry` | not listed | `glue:UpdateRegistry` |
| `UpdateSchema` | not listed | `glue:UpdateSchema` |
| `UpdateSourceControlFromJob` | not listed | `glue:UpdateSourceControlFromJob` |
| `UpdateSystemTable` | not listed | `glue:UpdateSystemTable` |
| `UpdateTable` | not listed | `glue:PassConnection`, `glue:UpdateTable`, `iam:PassRole` |
| `UpdateTableOptimizer` | not listed | `glue:PassConnection`, `glue:UpdateTableOptimizer`, `iam:PassRole` |
| `UpdateTrigger` | not listed | `glue:UpdateTrigger` |
| `UpdateUsageProfile` | not listed | `glue:UpdateUsageProfile` |
| `UpdateUserDefinedFunction` | not listed | `glue:UpdateUserDefinedFunction` |
| `UpdateWorkflow` | not listed | `glue:UpdateWorkflow` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/glue/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/glue/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 190-205 the Markdown twin wraps 6 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [glue-1.md](glue-1.md).

## Related

- [README](README.md)
