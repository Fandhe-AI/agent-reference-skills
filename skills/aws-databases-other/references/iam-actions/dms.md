---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html
---

# AWS Database Migration Service IAM actions, resources and condition keys (`dms`)

## Signature / Usage

Use `dms:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dms` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/dms/latest/userguide/fa-resources.html (lines 203-216 of its Markdown twin https://docs.aws.amazon.com/dms/latest/userguide/fa-resources.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
       "Version":"2012-10-17",
       "Statement": [
       {
           "Effect": "Allow",
           "Action": [
               "dms:DescribeFleetAdvisorCollectors",
               "dms:ModifyFleetAdvisorCollectorStatuses",
               "dms:UploadFileMetadataList"
           ],
           "Resource": "*"
       }
       ]
       }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `dms:AddTagsToResource` | Grants permission to add metadata tags to DMS resources, including replication instances, endpoints, security groups, and migration tasks | Tagging, Write | Certificate, DataMigration, DataProvider, Endpoint, EventSubscription, InstanceProfile, MigrationProject, ReplicationConfig, ReplicationInstance, ReplicationSubnetGroup, ReplicationTask, ReplicationTaskAssessmentRun, ReplicationTaskIndividualAssessment | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:cert-tag/${TagKey}`, `dms:req-tag/${TagKey}`, `dms:data-migration-tag/${TagKey}`, `dms:data-provider-tag/${TagKey}`, `dms:endpoint-tag/${TagKey}`, `dms:es-tag/${TagKey}`, `dms:instance-profile-tag/${TagKey}`, `dms:migration-project-tag/${TagKey}`, `dms:replication-config-tag/${TagKey}`, `dms:rep-tag/${TagKey}`, `dms:subgrp-tag/${TagKey}`, `dms:task-tag/${TagKey}`, `dms:assessment-run-tag/${TagKey}`, `dms:individual-assessment-tag/${TagKey}` |
| `dms:ApplyPendingMaintenanceAction` | Grants permission to apply a pending maintenance action to a resource (for example, to a replication instance) | Write | ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:AssociateExtensionPack` | Grants permission to associate a extension pack | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:BatchStartRecommendations` | Grants permission to start the analysis of up to 20 source databases to recommend target engines for each source database | Write | not listed | not listed |
| `dms:CancelMetadataModelConversion` | Grants permission to cancel a single metadata model conversion operation that was started with StartMetadataModelConversion | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:CancelMetadataModelCreation` | Grants permission to cancel a single metadata model creation operation that was started with StartMetadataModelCreation | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:CancelReplicationTaskAssessmentRun` | Grants permission to cancel a single premigration assessment run | Write | ReplicationTaskAssessmentRun\* | `aws:ResourceTag/${TagKey}`, `dms:assessment-run-tag/${TagKey}` |
| `dms:CreateDataMigration` | Grants permission to create a database migration using the provided settings | Write | MigrationProject\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:migration-project-tag/${TagKey}`, `dms:req-tag/${TagKey}` |
| `dms:CreateDataProvider` | Grants permission to create a data provider using the provided settings | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:req-tag/${TagKey}` |
| `dms:CreateEndpoint` | Grants permission to create an endpoint using the provided settings | Write | Certificate, Endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:cert-tag/${TagKey}`, `dms:req-tag/${TagKey}`, `dms:endpoint-tag/${TagKey}` |
| `dms:CreateEventSubscription` | Grants permission to create an AWS DMS event notification subscription | Write | EventSubscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:es-tag/${TagKey}`, `dms:req-tag/${TagKey}` |
| `dms:CreateFleetAdvisorCollector` | Grants permission to create a Fleet Advisor collector using the specified parameters | Write | not listed | not listed |
| `dms:CreateInstanceProfile` | Grants permission to create an instance profile using the provided settings | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:req-tag/${TagKey}` |
| `dms:CreateMigrationProject` | Grants permission to create a migration project using the provided settings | Write | DataProvider\*, InstanceProfile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:data-provider-tag/${TagKey}`, `dms:req-tag/${TagKey}`, `dms:instance-profile-tag/${TagKey}` |
| `dms:CreateReplicationConfig` | Grants permission to create a replication config using the provided settings | Write | Endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:endpoint-tag/${TagKey}`, `dms:req-tag/${TagKey}` |
| `dms:CreateReplicationInstance` | Grants permission to create a replication instance using the specified parameters | Write | ReplicationInstance\*, ReplicationSubnetGroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:rep-tag/${TagKey}`, `dms:req-tag/${TagKey}`, `dms:subgrp-tag/${TagKey}` |
| `dms:CreateReplicationSubnetGroup` | Grants permission to create a replication subnet group given a list of the subnet IDs in a VPC | Write | ReplicationSubnetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:req-tag/${TagKey}`, `dms:subgrp-tag/${TagKey}` |
| `dms:CreateReplicationTask` | Grants permission to create a replication task using the specified parameters | Write | Endpoint\*, ReplicationInstance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:endpoint-tag/${TagKey}`, `dms:req-tag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:DeleteCertificate` | Grants permission to delete the specified certificate | Write | Certificate\* | `aws:ResourceTag/${TagKey}`, `dms:cert-tag/${TagKey}` |
| `dms:DeleteConnection` | Grants permission to delete the specified connection between a replication instance and an endpoint | Write | Endpoint\*, ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:DeleteDataMigration` | Grants permission to delete the specified database migration | Write | DataMigration\* | `aws:ResourceTag/${TagKey}`, `dms:data-migration-tag/${TagKey}` |
| `dms:DeleteDataProvider` | Grants permission to delete the specified data provider | Write | DataProvider\* | `aws:ResourceTag/${TagKey}`, `dms:data-provider-tag/${TagKey}` |
| `dms:DeleteEndpoint` | Grants permission to delete the specified endpoint | Write | Endpoint\* | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}` |
| `dms:DeleteEventSubscription` | Grants permission to delete an AWS DMS event subscription | Write | EventSubscription\* | `aws:ResourceTag/${TagKey}`, `dms:es-tag/${TagKey}` |
| `dms:DeleteFleetAdvisorCollector` | Grants permission to delete the specified Fleet Advisor collector | Write | not listed | not listed |
| `dms:DeleteFleetAdvisorDatabases` | Grants permission to delete the specified Fleet Advisor databases | Write | not listed | not listed |
| `dms:DeleteInstanceProfile` | Grants permission to delete the specified instance profile | Write | InstanceProfile\* | `aws:ResourceTag/${TagKey}`, `dms:instance-profile-tag/${TagKey}` |
| `dms:DeleteMigrationProject` | Grants permission to delete the specified migration project | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:DeleteReplicationConfig` | Grants permission to delete the specified replication config | Write | ReplicationConfig\* | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `dms:DeleteReplicationInstance` | Grants permission to delete the specified replication instance | Write | ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:DeleteReplicationSubnetGroup` | Grants permission to delete a subnet group | Write | ReplicationSubnetGroup\* | `aws:ResourceTag/${TagKey}`, `dms:subgrp-tag/${TagKey}` |
| `dms:DeleteReplicationTask` | Grants permission to delete the specified replication task | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:DeleteReplicationTaskAssessmentRun` | Grants permission to delete the record of a single premigration assessment run | Write | ReplicationTaskAssessmentRun\* | `aws:ResourceTag/${TagKey}`, `dms:assessment-run-tag/${TagKey}` |
| `dms:DescribeAccountAttributes` | Grants permission to list all of the AWS DMS attributes for a customer account | Read | not listed | not listed |
| `dms:DescribeApplicableIndividualAssessments` | Grants permission to list individual assessments that you can specify for a new premigration assessment run | Read | ReplicationInstance, ReplicationTask | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:DescribeCertificates` | Grants permission to provide a description of the certificate | Read | not listed | not listed |
| `dms:DescribeConnections` | Grants permission to describe the status of the connections that have been made between the replication instance and an endpoint | Read | not listed | not listed |
| `dms:DescribeConversionConfiguration` | Grants permission to return information about DMS Schema Conversion project configuration | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:DescribeDataMigrations` | Grants permission to return information about database migrations for your account in the specified region | Read | not listed | not listed |
| `dms:DescribeEndpointSettings` | Grants permission to return the possible endpoint settings available when you create an endpoint for a specific database engine | Read | not listed | not listed |
| `dms:DescribeEndpointTypes` | Grants permission to return information about the type of endpoints available | Read | not listed | not listed |
| `dms:DescribeEndpoints` | Grants permission to return information about the endpoints for your account in the current region | Read | not listed | not listed |
| `dms:DescribeEngineVersions` | Grants permission to return information about the available versions for DMS replication instances | Read | not listed | not listed |
| `dms:DescribeEventCategories` | Grants permission to list categories for all event source types, or, if specified, for a specified source type | Read | not listed | not listed |
| `dms:DescribeEventSubscriptions` | Grants permission to list all the event subscriptions for a customer account | Read | not listed | not listed |
| `dms:DescribeEvents` | Grants permission to list events for a given source identifier and source type | Read | not listed | not listed |
| `dms:DescribeFleetAdvisorCollectors` | Grants permission to return a paginated list of Fleet Advisor collectors in your account based on filter settings | Read | not listed | not listed |
| `dms:DescribeFleetAdvisorDatabases` | Grants permission to return a paginated list of Fleet Advisor databases in your account based on filter settings | Read | not listed | not listed |
| `dms:DescribeFleetAdvisorLsaAnalysis` | Grants permission to return a paginated list of descriptions of large-scale assessment (LSA) analyses produced by your Fleet Advisor collectors | Read | not listed | not listed |
| `dms:DescribeFleetAdvisorSchemaObjectSummary` | Grants permission to return a paginated list of descriptions of schemas discovered by your Fleet Advisor collectors based on filter settings | Read | not listed | not listed |
| `dms:DescribeFleetAdvisorSchemas` | Grants permission to return a paginated list of schemas discovered by your Fleet Advisor collectors based on filter settings | Read | not listed | not listed |
| `dms:DescribeMetadataModel` | Grants permission to get detailed information about the specified metadata model, including its definition and corresponding converted objects in the target database if applicable | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:DescribeMetadataModelChildren` | Grants permission to get a list of child metadata models for the specified metadata model in the database hierarchy | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:DescribeMetadataModelCreations` | Grants permission to return a paginated list of metadata model creation requests for a migration project | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:DescribeMetadataModelImports` | Grants permission to return information about start metadata model import operations for a migration project | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:DescribeOrderableReplicationInstances` | Grants permission to return information about the replication instance types that can be created in the specified region | Read | not listed | not listed |
| `dms:DescribePendingMaintenanceActions` | Grants permission to return information about pending maintenance actions | Read | not listed | not listed |
| `dms:DescribeRecommendationLimitations` | Grants permission to return a paginated list of descriptions of limitations for recommendations of target AWS engines | Read | not listed | not listed |
| `dms:DescribeRecommendations` | Grants permission to return a paginated list of descriptions of target engine recommendations for your source databases | Read | not listed | not listed |
| `dms:DescribeRefreshSchemasStatus` | Grants permission to return the status of the RefreshSchemas operation | Read | Endpoint\* | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}` |
| `dms:DescribeReplicationConfigs` | Grants permission to describe replication configs | Read | not listed | not listed |
| `dms:DescribeReplicationInstanceTaskLogs` | Grants permission to return information about the task logs for the specified task | Read | ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:rep-tag/${TagKey}` |
| `dms:DescribeReplicationInstances` | Grants permission to return information about replication instances for your account in the current region | Read | not listed | not listed |
| `dms:DescribeReplicationSubnetGroups` | Grants permission to return information about the replication subnet groups | Read | not listed | not listed |
| `dms:DescribeReplicationTableStatistics` | Grants permission to describe replication table statistics | Read | ReplicationConfig\* | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `dms:DescribeReplicationTaskAssessmentResults` | Grants permission to return the latest task assessment results from Amazon S3 | Read | ReplicationTask | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:DescribeReplicationTaskAssessmentRuns` | Grants permission to return a paginated list of premigration assessment runs based on filter settings | Read | ReplicationInstance, ReplicationTask, ReplicationTaskAssessmentRun | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}`, `dms:task-tag/${TagKey}`, `dms:assessment-run-tag/${TagKey}` |
| `dms:DescribeReplicationTaskIndividualAssessments` | Grants permission to return a paginated list of individual assessments based on filter settings | Read | ReplicationTask, ReplicationTaskAssessmentRun | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}`, `dms:assessment-run-tag/${TagKey}` |
| `dms:DescribeReplicationTasks` | Grants permission to return information about replication tasks for your account in the current region | Read | not listed | not listed |
| `dms:DescribeReplications` | Grants permission to describe replications | Read | not listed | not listed |
| `dms:DescribeSchemas` | Grants permission to return information about the schema for the specified endpoint | Read | Endpoint\* | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}` |
| `dms:DescribeTableStatistics` | Grants permission to return table statistics on the database migration task, including table name, rows inserted, rows updated, and rows deleted | Read | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:ExportMetadataModelAssessment` | Grants permission to export the specified metadata model assessment | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:GetTargetSelectionRules` | Grants permission to convert source selection rules into their target counterparts for schema conversion operations | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ImportCertificate` | Grants permission to upload the specified certificate | Write | Certificate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:cert-tag/${TagKey}` |
| `dms:ListDataProviders` | Grants permission to list the AWS DMS attributes for data providers | Read | not listed | not listed |
| `dms:ListExtensionPacks` | Grants permission to list the AWS DMS attributes for extension packs | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ListInstanceProfiles` | Grants permission to list the AWS DMS attributes for instance profiles | Read | InstanceProfile | `aws:ResourceTag/${TagKey}`, `dms:instance-profile-tag/${TagKey}` |
| `dms:ListMetadataModelAssessments` | Grants permission to list the AWS DMS attributes for a metadata model assessments | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ListMetadataModelConversions` | Grants permission to list the AWS DMS attributes for a metadata model conversions | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ListMetadataModelExports` | Grants permission to list the AWS DMS attributes for a metadata model exports | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ListMigrationProjects` | Grants permission to list the AWS DMS attributes for a migration projects | Read | DataProvider, InstanceProfile, MigrationProject | `aws:ResourceTag/${TagKey}`, `dms:data-provider-tag/${TagKey}`, `dms:instance-profile-tag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ListTagsForResource` | Grants permission to list all tags for an AWS DMS resource | Read | Certificate, DataMigration, DataProvider, Endpoint, EventSubscription, InstanceProfile, MigrationProject, ReplicationConfig, ReplicationInstance, ReplicationSubnetGroup, ReplicationTask, ReplicationTaskAssessmentRun, ReplicationTaskIndividualAssessment | `aws:ResourceTag/${TagKey}`, `dms:cert-tag/${TagKey}`, `dms:data-migration-tag/${TagKey}`, `dms:data-provider-tag/${TagKey}`, `dms:endpoint-tag/${TagKey}`, `dms:es-tag/${TagKey}`, `dms:instance-profile-tag/${TagKey}`, `dms:migration-project-tag/${TagKey}`, `dms:replication-config-tag/${TagKey}`, `dms:rep-tag/${TagKey}`, `dms:subgrp-tag/${TagKey}`, `dms:task-tag/${TagKey}`, `dms:assessment-run-tag/${TagKey}`, `dms:individual-assessment-tag/${TagKey}` |
| `dms:ModifyDataMigration` | Grants permission to modify the specified database migration | Write | DataMigration\* | `aws:ResourceTag/${TagKey}`, `dms:data-migration-tag/${TagKey}` |
| `dms:ModifyEndpoint` | Grants permission to modify the specified endpoint | Write | Certificate, Endpoint\* | `aws:ResourceTag/${TagKey}`, `dms:cert-tag/${TagKey}`, `dms:endpoint-tag/${TagKey}` |
| `dms:ModifyEventSubscription` | Grants permission to modify an existing AWS DMS event notification subscription | Write | EventSubscription\* | `aws:ResourceTag/${TagKey}`, `dms:es-tag/${TagKey}` |
| `dms:ModifyReplicationConfig` | Grants permission to modify the specified replication config | Write | ReplicationConfig\* | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `dms:ModifyReplicationInstance` | Grants permission to modify the replication instance to apply new settings | Write | ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:ModifyReplicationSubnetGroup` | Grants permission to modify the settings for the specified replication subnet group | Write | ReplicationSubnetGroup\* | `aws:ResourceTag/${TagKey}`, `dms:subgrp-tag/${TagKey}` |
| `dms:ModifyReplicationTask` | Grants permission to modify the specified replication task | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:MoveReplicationTask` | Grants permission to move the specified replication task to a different replication instance | Write | ReplicationInstance\*, ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:RebootReplicationInstance` | Grants permission to reboot a replication instance. Rebooting results in a momentary outage, until the replication instance becomes available again | Write | ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:RefreshSchemas` | Grants permission to populate the schema for the specified endpoint | Write | Endpoint\*, ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:ReloadReplicationTables` | Grants permission to reload the target database table with the source for a replication | Write | ReplicationConfig\* | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `dms:ReloadTables` | Grants permission to reload the target database table with the source data | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:RemoveTagsFromResource` | Grants permission to remove metadata tags from a DMS resource | Tagging, Write | Certificate, DataMigration, DataProvider, Endpoint, EventSubscription, InstanceProfile, MigrationProject, ReplicationConfig, ReplicationInstance, ReplicationSubnetGroup, ReplicationTask, ReplicationTaskAssessmentRun, ReplicationTaskIndividualAssessment | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:cert-tag/${TagKey}`, `dms:data-migration-tag/${TagKey}`, `dms:data-provider-tag/${TagKey}`, `dms:endpoint-tag/${TagKey}`, `dms:es-tag/${TagKey}`, `dms:instance-profile-tag/${TagKey}`, `dms:migration-project-tag/${TagKey}`, `dms:replication-config-tag/${TagKey}`, `dms:rep-tag/${TagKey}`, `dms:subgrp-tag/${TagKey}`, `dms:task-tag/${TagKey}`, `dms:assessment-run-tag/${TagKey}`, `dms:individual-assessment-tag/${TagKey}` |
| `dms:RunFleetAdvisorLsaAnalysis` | Grants permission to run a large-scale assessment (LSA) analysis on every Fleet Advisor collector in your account | Write | not listed | not listed |
| `dms:StartDataMigration` | Grants permission to start the database migration | Write | DataMigration\* | `aws:ResourceTag/${TagKey}`, `dms:data-migration-tag/${TagKey}` |
| `dms:StartMetadataModelAssessment` | Grants permission to start a new assessment of metadata model | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:StartMetadataModelConversion` | Grants permission to start a new conversion of metadata model | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:StartMetadataModelCreation` | Grants permission to create source metadata model of the given type with the specified properties for schema conversion operations | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:StartMetadataModelExportAsScripts` | Grants permission to start a new export of metadata model as script | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:StartMetadataModelExportToTarget` | Grants permission to start a new export of metadata model to target | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:StartMetadataModelImport` | Grants permission to start a new import of metadata model | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:StartRecommendations` | Grants permission to start the analysis of your source database to provide recommendations of target engines | Write | not listed | not listed |
| `dms:StartReplication` | Grants permission to start a replication | Write | ReplicationConfig\* | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `dms:StartReplicationTask` | Grants permission to start the replication task | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:StartReplicationTaskAssessment` | Grants permission to start the replication task assessment for unsupported data types in the source database | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:StartReplicationTaskAssessmentRun` | Grants permission to start a new premigration assessment run for one or more individual assessments of a migration task | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:StopDataMigration` | Grants permission to stop the database migration | Write | DataMigration\* | `aws:ResourceTag/${TagKey}`, `dms:data-migration-tag/${TagKey}` |
| `dms:StopReplication` | Grants permission to stop a replication | Write | ReplicationConfig\* | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `dms:StopReplicationTask` | Grants permission to stop the replication task | Write | ReplicationTask\* | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `dms:TestConnection` | Grants permission to test the connection between the replication instance and the endpoint | Read | Endpoint\*, ReplicationInstance\* | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `dms:UpdateConversionConfiguration` | Grants permission to update a conversion configuration | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:UpdateDataProvider` | Grants permission to update the specified data provider | Write | DataProvider\* | `aws:ResourceTag/${TagKey}`, `dms:data-provider-tag/${TagKey}` |
| `dms:UpdateInstanceProfile` | Grants permission to update the specified instance profile | Write | InstanceProfile\* | `aws:ResourceTag/${TagKey}`, `dms:instance-profile-tag/${TagKey}` |
| `dms:UpdateMigrationProject` | Grants permission to update the specified migration project | Write | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:UpdateSubscriptionsToEventBridge` | Grants permission to migrate DMS subcriptions to Eventbridge | Write | not listed | not listed |
| `dms:CreateOutboundIntegration` | Grants permission to DMS to create resources for zero-ETL integrations with self managed databases | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dms:req-tag/${TagKey}` |
| `dms:GetMetadataModel` | Grants permission to list all of the AWS DMS attributes for a metadata model | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ListMetadataModelAssessmentActionItems` | Grants permission to list the AWS DMS attributes for a metadata model assessment action items | Read | MigrationProject\* | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `dms:ModifyFleetAdvisorCollector` | Grants permission to modify the name and description of the specified Fleet Advisor collector | Write | not listed | not listed |
| `dms:ModifyFleetAdvisorCollectorStatuses` | Grants permission to modify the status of the specified Fleet Advisor collector | Write | not listed | not listed |
| `dms:ModifyOutboundIntegration` | Grants permission to DMS to modify resources for zero-ETL integrations with self managed databases | Write | not listed | not listed |
| `dms:UploadFileMetadataList` | Grants permission to upload files to your Amazon S3 bucket | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Certificate` | `arn:${Partition}:dms:${Region}:${Account}:cert:*` | `aws:ResourceTag/${TagKey}`, `dms:cert-tag/${TagKey}` |
| `DataMigration` | `arn:${Partition}:dms:${Region}:${Account}:data-migration:*` | `aws:ResourceTag/${TagKey}`, `dms:data-migration-tag/${TagKey}` |
| `DataProvider` | `arn:${Partition}:dms:${Region}:${Account}:data-provider:*` | `aws:ResourceTag/${TagKey}`, `dms:data-provider-tag/${TagKey}` |
| `Endpoint` | `arn:${Partition}:dms:${Region}:${Account}:endpoint:*` | `aws:ResourceTag/${TagKey}`, `dms:endpoint-tag/${TagKey}` |
| `EventSubscription` | `arn:${Partition}:dms:${Region}:${Account}:es:*` | `aws:ResourceTag/${TagKey}`, `dms:es-tag/${TagKey}` |
| `InstanceProfile` | `arn:${Partition}:dms:${Region}:${Account}:instance-profile:*` | `aws:ResourceTag/${TagKey}`, `dms:instance-profile-tag/${TagKey}` |
| `MigrationProject` | `arn:${Partition}:dms:${Region}:${Account}:migration-project:*` | `aws:ResourceTag/${TagKey}`, `dms:migration-project-tag/${TagKey}` |
| `ReplicationConfig` | `arn:${Partition}:dms:${Region}:${Account}:replication-config:*` | `aws:ResourceTag/${TagKey}`, `dms:replication-config-tag/${TagKey}` |
| `ReplicationInstance` | `arn:${Partition}:dms:${Region}:${Account}:rep:*` | `aws:ResourceTag/${TagKey}`, `dms:rep-tag/${TagKey}` |
| `ReplicationSubnetGroup` | `arn:${Partition}:dms:${Region}:${Account}:subgrp:*` | `aws:ResourceTag/${TagKey}`, `dms:subgrp-tag/${TagKey}` |
| `ReplicationTask` | `arn:${Partition}:dms:${Region}:${Account}:task:*` | `aws:ResourceTag/${TagKey}`, `dms:task-tag/${TagKey}` |
| `ReplicationTaskAssessmentRun` | `arn:${Partition}:dms:${Region}:${Account}:assessment-run:*` | `aws:ResourceTag/${TagKey}`, `dms:assessment-run-tag/${TagKey}` |
| `ReplicationTaskIndividualAssessment` | `arn:${Partition}:dms:${Region}:${Account}:individual-assessment:*` | `aws:ResourceTag/${TagKey}`, `dms:individual-assessment-tag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `dms:assessment-run-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for AssessmentRun | String |
| `dms:cert-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for Certificate | String |
| `dms:data-migration-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for DataMigration | String |
| `dms:data-provider-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for DataProvider | String |
| `dms:endpoint-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for Endpoint | String |
| `dms:es-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for EventSubscription | String |
| `dms:individual-assessment-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for IndividualAssessment | String |
| `dms:instance-profile-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for InstanceProfile | String |
| `dms:migration-project-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for MigrationProject | String |
| `dms:rep-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for ReplicationInstance | String |
| `dms:replication-config-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for ReplicationConfig | String |
| `dms:req-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the given request | String |
| `dms:subgrp-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for ReplicationSubnetGroup | String |
| `dms:task-tag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request for ReplicationTask | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTagsToResource` | not listed | `dms:AddTagsToResource` |
| `ApplyPendingMaintenanceAction` | not listed | `dms:ApplyPendingMaintenanceAction` |
| `BatchStartRecommendations` | not listed | `dms:BatchStartRecommendations` |
| `CancelMetadataModelConversion` | not listed | `dms:CancelMetadataModelConversion` |
| `CancelMetadataModelCreation` | not listed | `dms:CancelMetadataModelCreation` |
| `CancelReplicationTaskAssessmentRun` | not listed | `dms:CancelReplicationTaskAssessmentRun` |
| `CreateDataMigration` | not listed | `dms:AddTagsToResource`, `dms:CreateDataMigration`, `iam:PassRole` |
| `CreateDataProvider` | not listed | `dms:AddTagsToResource`, `dms:CreateDataProvider`, `iam:PassRole` |
| `CreateEndpoint` | not listed | `dms:AddTagsToResource`, `dms:CreateEndpoint`, `iam:PassRole` |
| `CreateEventSubscription` | not listed | `dms:AddTagsToResource`, `dms:CreateEventSubscription` |
| `CreateFleetAdvisorCollector` | not listed | `dms:CreateFleetAdvisorCollector`, `iam:PassRole` |
| `CreateInstanceProfile` | not listed | `dms:AddTagsToResource`, `dms:CreateInstanceProfile`, `iam:PassRole` |
| `CreateMigrationProject` | not listed | `dms:AddTagsToResource`, `dms:CreateMigrationProject`, `iam:PassRole` |
| `CreateReplicationConfig` | not listed | `dms:AddTagsToResource`, `dms:CreateReplicationConfig` |
| `CreateReplicationInstance` | not listed | `dms:AddTagsToResource`, `dms:CreateReplicationInstance`, `iam:PassRole` |
| `CreateReplicationSubnetGroup` | not listed | `dms:AddTagsToResource`, `dms:CreateReplicationSubnetGroup` |
| `CreateReplicationTask` | not listed | `dms:AddTagsToResource`, `dms:CreateReplicationTask`, `iam:PassRole` |
| `DeleteCertificate` | not listed | `dms:DeleteCertificate` |
| `DeleteConnection` | not listed | `dms:DeleteConnection` |
| `DeleteDataMigration` | not listed | `dms:DeleteDataMigration` |
| `DeleteDataProvider` | not listed | `dms:DeleteDataProvider` |
| `DeleteEndpoint` | not listed | `dms:DeleteEndpoint` |
| `DeleteEventSubscription` | not listed | `dms:DeleteEventSubscription` |
| `DeleteFleetAdvisorCollector` | not listed | `dms:DeleteFleetAdvisorCollector` |
| `DeleteFleetAdvisorDatabases` | not listed | `dms:DeleteFleetAdvisorDatabases` |
| `DeleteInstanceProfile` | not listed | `dms:DeleteInstanceProfile` |
| `DeleteMigrationProject` | not listed | `dms:DeleteMigrationProject` |
| `DeleteReplicationConfig` | not listed | `dms:DeleteReplicationConfig` |
| `DeleteReplicationInstance` | not listed | `dms:DeleteReplicationInstance` |
| `DeleteReplicationSubnetGroup` | not listed | `dms:DeleteReplicationSubnetGroup` |
| `DeleteReplicationTask` | not listed | `dms:DeleteReplicationTask` |
| `DeleteReplicationTaskAssessmentRun` | not listed | `dms:DeleteReplicationTaskAssessmentRun` |
| `DescribeAccountAttributes` | not listed | `dms:DescribeAccountAttributes` |
| `DescribeApplicableIndividualAssessments` | not listed | `dms:DescribeApplicableIndividualAssessments` |
| `DescribeCertificates` | not listed | `dms:DescribeCertificates` |
| `DescribeConnections` | not listed | `dms:DescribeConnections` |
| `DescribeConversionConfiguration` | not listed | `dms:DescribeConversionConfiguration` |
| `DescribeDataMigrations` | not listed | `dms:DescribeDataMigrations` |
| `DescribeDataProviders` | not listed | `dms:ListDataProviders` |
| `DescribeEndpointSettings` | not listed | `dms:DescribeEndpointSettings` |
| `DescribeEndpointTypes` | not listed | `dms:DescribeEndpointTypes` |
| `DescribeEndpoints` | not listed | `dms:DescribeEndpoints` |
| `DescribeEngineVersions` | not listed | `dms:DescribeEngineVersions` |
| `DescribeEventCategories` | not listed | `dms:DescribeEventCategories` |
| `DescribeEventSubscriptions` | not listed | `dms:DescribeEventSubscriptions` |
| `DescribeEvents` | not listed | `dms:DescribeEvents` |
| `DescribeExtensionPackAssociations` | not listed | `dms:ListExtensionPacks` |
| `DescribeFleetAdvisorCollectors` | not listed | `dms:DescribeFleetAdvisorCollectors` |
| `DescribeFleetAdvisorDatabases` | not listed | `dms:DescribeFleetAdvisorDatabases` |
| `DescribeFleetAdvisorLsaAnalysis` | not listed | `dms:DescribeFleetAdvisorLsaAnalysis` |
| `DescribeFleetAdvisorSchemaObjectSummary` | not listed | `dms:DescribeFleetAdvisorSchemaObjectSummary` |
| `DescribeFleetAdvisorSchemas` | not listed | `dms:DescribeFleetAdvisorSchemas` |
| `DescribeInstanceProfiles` | not listed | `dms:ListInstanceProfiles` |
| `DescribeMetadataModel` | not listed | `dms:DescribeMetadataModel` |
| `DescribeMetadataModelAssessments` | not listed | `dms:ListMetadataModelAssessments` |
| `DescribeMetadataModelChildren` | not listed | `dms:DescribeMetadataModelChildren` |
| `DescribeMetadataModelConversions` | not listed | `dms:ListMetadataModelConversions` |
| `DescribeMetadataModelCreations` | not listed | `dms:DescribeMetadataModelCreations` |
| `DescribeMetadataModelExportsAsScript` | not listed | `dms:ListMetadataModelExports` |
| `DescribeMetadataModelExportsToTarget` | not listed | `dms:ListMetadataModelExports` |
| `DescribeMetadataModelImports` | not listed | `dms:DescribeMetadataModelImports` |
| `DescribeMigrationProjects` | not listed | `dms:ListMigrationProjects` |
| `DescribeOrderableReplicationInstances` | not listed | `dms:DescribeOrderableReplicationInstances` |
| `DescribePendingMaintenanceActions` | not listed | `dms:DescribePendingMaintenanceActions` |
| `DescribeRecommendationLimitations` | not listed | `dms:DescribeRecommendationLimitations` |
| `DescribeRecommendations` | not listed | `dms:DescribeRecommendations` |
| `DescribeRefreshSchemasStatus` | not listed | `dms:DescribeRefreshSchemasStatus` |
| `DescribeReplicationConfigs` | not listed | `dms:DescribeReplicationConfigs` |
| `DescribeReplicationInstanceTaskLogs` | not listed | `dms:DescribeReplicationInstanceTaskLogs` |
| `DescribeReplicationInstances` | not listed | `dms:DescribeReplicationInstances` |
| `DescribeReplicationSubnetGroups` | not listed | `dms:DescribeReplicationSubnetGroups` |
| `DescribeReplicationTableStatistics` | not listed | `dms:DescribeReplicationTableStatistics` |
| `DescribeReplicationTaskAssessmentResults` | not listed | `dms:DescribeReplicationTaskAssessmentResults` |
| `DescribeReplicationTaskAssessmentRuns` | not listed | `dms:DescribeReplicationTaskAssessmentRuns` |
| `DescribeReplicationTaskIndividualAssessments` | not listed | `dms:DescribeReplicationTaskIndividualAssessments` |
| `DescribeReplicationTasks` | not listed | `dms:DescribeReplicationTasks` |
| `DescribeReplications` | not listed | `dms:DescribeReplications` |
| `DescribeSchemas` | not listed | `dms:DescribeSchemas` |
| `DescribeTableStatistics` | not listed | `dms:DescribeTableStatistics` |
| `ExportMetadataModelAssessment` | not listed | `dms:ExportMetadataModelAssessment` |
| `GetTargetSelectionRules` | not listed | `dms:GetTargetSelectionRules` |
| `ImportCertificate` | not listed | `dms:AddTagsToResource`, `dms:ImportCertificate` |
| `ListTagsForResource` | not listed | `dms:ListTagsForResource` |
| `ModifyConversionConfiguration` | not listed | `dms:UpdateConversionConfiguration` |
| `ModifyDataMigration` | not listed | `dms:ModifyDataMigration`, `iam:PassRole` |
| `ModifyDataProvider` | not listed | `dms:UpdateDataProvider`, `iam:PassRole` |
| `ModifyEndpoint` | not listed | `dms:ModifyEndpoint`, `iam:PassRole` |
| `ModifyEventSubscription` | not listed | `dms:ModifyEventSubscription` |
| `ModifyInstanceProfile` | not listed | `dms:UpdateInstanceProfile`, `iam:PassRole` |
| `ModifyMigrationProject` | not listed | `dms:UpdateMigrationProject`, `iam:PassRole` |
| `ModifyReplicationConfig` | not listed | `dms:ModifyReplicationConfig` |
| `ModifyReplicationInstance` | not listed | `dms:ModifyReplicationInstance`, `iam:PassRole` |
| `ModifyReplicationSubnetGroup` | not listed | `dms:ModifyReplicationSubnetGroup` |
| `ModifyReplicationTask` | not listed | `dms:ModifyReplicationTask`, `iam:PassRole` |
| `MoveReplicationTask` | not listed | `dms:MoveReplicationTask` |
| `RebootReplicationInstance` | not listed | `dms:RebootReplicationInstance` |
| `RefreshSchemas` | not listed | `dms:RefreshSchemas` |
| `ReloadReplicationTables` | not listed | `dms:ReloadReplicationTables` |
| `ReloadTables` | not listed | `dms:ReloadTables` |
| `RemoveTagsFromResource` | not listed | `dms:RemoveTagsFromResource` |
| `RunFleetAdvisorLsaAnalysis` | not listed | `dms:RunFleetAdvisorLsaAnalysis` |
| `StartDataMigration` | not listed | `dms:StartDataMigration` |
| `StartExtensionPackAssociation` | not listed | `dms:AssociateExtensionPack` |
| `StartMetadataModelAssessment` | not listed | `dms:StartMetadataModelAssessment` |
| `StartMetadataModelConversion` | not listed | `dms:StartMetadataModelConversion` |
| `StartMetadataModelCreation` | not listed | `dms:StartMetadataModelCreation` |
| `StartMetadataModelExportAsScript` | not listed | `dms:StartMetadataModelExportAsScripts` |
| `StartMetadataModelExportToTarget` | not listed | `dms:StartMetadataModelExportToTarget` |
| `StartMetadataModelImport` | not listed | `dms:StartMetadataModelImport` |
| `StartRecommendations` | not listed | `dms:StartRecommendations` |
| `StartReplication` | not listed | `dms:StartReplication` |
| `StartReplicationTask` | not listed | `dms:StartReplicationTask` |
| `StartReplicationTaskAssessment` | not listed | `dms:StartReplicationTaskAssessment` |
| `StartReplicationTaskAssessmentRun` | not listed | `dms:AddTagsToResource`, `dms:StartReplicationTaskAssessmentRun`, `iam:PassRole` |
| `StopDataMigration` | not listed | `dms:StopDataMigration` |
| `StopReplication` | not listed | `dms:StopReplication` |
| `StopReplicationTask` | not listed | `dms:StopReplicationTask` |
| `TestConnection` | not listed | `dms:TestConnection` |
| `UpdateSubscriptionsToEventBridge` | not listed | `dms:UpdateSubscriptionsToEventBridge` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/dms/latest/userguide/fa-resources.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/dms/latest/userguide/fa-resources.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
