---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json
---

# AWS Database Migration Service operations (database-migration-service) (part 3/4)

## Signature / Usage

Operations of `database-migration-service` (sdkId `Database Migration Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeMigrationProjects`

- Returns a paginated list of migration projects for your account in the current region.<br>Required permissions: `dms:ListMigrationProjects`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMigrationProjects`
- CLI: `aws dms describe-migration-projects`
- boto3: `describe_migration_projects` (client `dms`)
- IAM actions: `dms:ListMigrationProjects`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeMigrationProjectsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the migration projects.<br>The following filter names are supported:<br>- `migration-project-identifier` – The migration project name or ARN.<br>- `instance-profile-identifier` – The instance profile name or ARN.<br>- `data-provider-identifier` – The source or target data provider name or ARN.<br>- `source-data-provider-identifier` – The source data provider name or ARN.<br>- `target-data-provider-identifier` – The target data provider name or ARN. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |

Response (`DescribeMigrationProjectsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MigrationProjects` | list<[MigrationProject](shapes-2.md#migrationproject)> |  | A description of migration projects. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMigrationProjects`, lines 9188-9234 of the model file, verbatim): Describe migration projects with a filter

```json
          {
            "title": "Describe migration projects with a filter",
            "documentation": "The following example retrieves the details of a migration project identified by its ARN.",
            "input": {
              "Filters": [
                {
                  "Name": "migration-project-identifier",
                  "Values": [
                    "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  ]
                }
              ]
            },
            "output": {
              "MigrationProjects": [
                {
                  "MigrationProjectName": "example-migration-project",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "MigrationProjectCreationTime": "2026-01-09T12:30:00.000000Z",
                  "SourceDataProviderDescriptors": [
                    {
                      "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-source-secret-A1B2C3",
                      "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                      "DataProviderName": "example-data-provider",
                      "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                    }
                  ],
                  "TargetDataProviderDescriptors": [
                    {
                      "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-target-secret-A1B2C3",
                      "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                      "DataProviderName": "example-data-provider",
                      "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                    }
                  ],
                  "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "InstanceProfileName": "example-instance-profile",
                  "TransformationRules": "{\"rules\":[{\"rule-type\":\"transformation\",\"rule-id\":\"1\",\"rule-name\":\"1\",\"rule-target\":\"schema\",\"rule-action\":\"rename\",\"object-locator\":{\"schema-name\":\"ExampleSchema\"},\"value\":\"TargetSchema\"}]}",
                  "Description": "Example migration project for documentation",
                  "SchemaConversionApplicationAttributes": {
                    "S3BucketPath": "s3://amzn-s3-demo-bucket",
                    "S3BucketRoleArn": "arn:aws:iam::111122223333:role/example-s3-access-role"
                  }
                }
              ]
            }
          }
```

### `DescribeOrderableReplicationInstances`

- Returns information about the replication instance types that can be created in the specified region.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeOrderableReplicationInstances`
- CLI: `aws dms describe-orderable-replication-instances`
- boto3: `describe_orderable_replication_instances` (client `dms`)
- IAM actions: `dms:DescribeOrderableReplicationInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeOrderableReplicationInstancesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeOrderableReplicationInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrderableReplicationInstances` | list<[OrderableReplicationInstance](shapes-1.md#orderablereplicationinstance)> |  | The order-able replication instances available. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Example from the model (`smithy.api#examples` of `DescribeOrderableReplicationInstances`, lines 9300-9311 of the model file, verbatim): Describe orderable replication instances

```json
          {
            "title": "Describe orderable replication instances",
            "documentation": "Returns information about the replication instance types that can be created in the specified region.",
            "input": {
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "OrderableReplicationInstances": [],
              "Marker": ""
            }
          }
```

### `DescribePendingMaintenanceActions`

- Returns a list of upcoming maintenance events for replication instances in your account in the current Region.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribePendingMaintenanceActions`
- CLI: `aws dms describe-pending-maintenance-actions`
- boto3: `describe_pending_maintenance_actions` (client `dms`)
- IAM actions: `dms:DescribePendingMaintenanceActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribePendingMaintenanceActionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the replication instance. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  |  |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`DescribePendingMaintenanceActionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PendingMaintenanceActions` | list<[ResourcePendingMaintenanceActions](shapes-2.md#resourcependingmaintenanceactions)> |  | The pending maintenance action. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeRecommendationLimitations`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Returns a paginated list of limitations for recommendations of target Amazon Web Services engines.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeRecommendationLimitations`
- CLI: `aws dms describe-recommendation-limitations`
- boto3: `describe_recommendation_limitations` (client `dms`)
- IAM actions: `dms:DescribeRecommendationLimitations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeRecommendationLimitationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the limitations described in the form of key-value pairs.<br>Valid filter names: `database-id` \| `engine-name` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, Fleet Advisor includes a pagination token in the response so that you can retrieve the remaining results. |
| `NextToken` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeRecommendationLimitationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The unique pagination token returned for you to pass to a subsequent request. Fleet Advisor returns this token when the number of records in the response is greater than the `MaxRecords` value. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Limitations` | list<[Limitation](shapes-1.md#limitation)> |  | The list of limitations for recommendations of target Amazon Web Services engines. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeRecommendations`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Returns a paginated list of target engine recommendations for your source databases.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeRecommendations`
- CLI: `aws dms describe-recommendations`
- boto3: `describe_recommendations` (client `dms`)
- IAM actions: `dms:DescribeRecommendations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the target engine recommendations described in the form of key-value pairs.<br>Valid filter names: `database-id` \| `engine-name` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, Fleet Advisor includes a pagination token in the response so that you can retrieve the remaining results. |
| `NextToken` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The unique pagination token returned for you to pass to a subsequent request. Fleet Advisor returns this token when the number of records in the response is greater than the `MaxRecords` value. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Recommendations` | list<[Recommendation](shapes-1.md#recommendation)> |  | The list of recommendations of target engines that Fleet Advisor created for the source database. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeRefreshSchemasStatus`

- Returns the status of the RefreshSchemas operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeRefreshSchemasStatus`
- CLI: `aws dms describe-refresh-schemas-status`
- boto3: `describe_refresh_schemas_status` (client `dms`)
- IAM actions: `dms:DescribeRefreshSchemasStatus`

Request (`DescribeRefreshSchemasStatusMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |

Response (`DescribeRefreshSchemasStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RefreshSchemasStatus` | [RefreshSchemasStatus](shapes-1.md#refreshschemasstatus) |  | The status of the schema. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeRefreshSchemasStatus`, lines 9599-9608 of the model file, verbatim): Describe refresh schema status

```json
          {
            "title": "Describe refresh schema status",
            "documentation": "Returns the status of the refresh-schemas operation.",
            "input": {
              "EndpointArn": ""
            },
            "output": {
              "RefreshSchemasStatus": {}
            }
          }
```

### `DescribeReplicationConfigs`

- Returns one or more existing DMS Serverless replication configurations as a list of structures.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationConfigs`
- CLI: `aws dms describe-replication-configs`
- boto3: `describe_replication_configs` (client `dms`)
- IAM actions: `dms:DescribeReplicationConfigs`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationConfigsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the replication configs. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReplicationConfigs` | list<[ReplicationConfig](shapes-2.md#replicationconfig)> |  | Returned configuration parameters that describe each provisioned DMS Serverless replication. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeReplicationInstanceTaskLogs`

- Returns information about the task logs for the specified task.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationInstanceTaskLogs`
- CLI: `aws dms describe-replication-instance-task-logs`
- boto3: `describe_replication_instance_task_logs` (client `dms`)
- IAM actions: `dms:DescribeReplicationInstanceTaskLogs`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationInstanceTaskLogsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationInstanceTaskLogsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationInstanceArn` | string |  | The Amazon Resource Name (ARN) of the replication instance. |
| `ReplicationInstanceTaskLogs` | list<[ReplicationInstanceTaskLog](shapes-2.md#replicationinstancetasklog)> |  | An array of replication task log metadata. Each member of the array contains the replication task name, ARN, and task log size (in bytes). |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeReplicationInstances`

- Returns information about replication instances for your account in the current region.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationInstances`
- CLI: `aws dms describe-replication-instances`
- boto3: `describe_replication_instances` (client `dms`)
- IAM actions: `dms:DescribeReplicationInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationInstancesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to replication instances.<br>Valid filter names: replication-instance-arn \| replication-instance-id \| replication-instance-class \| engine-version |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReplicationInstances` | list<[ReplicationInstance](shapes-2.md#replicationinstance)> |  | The replication instances described. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReplicationInstances`, lines 9807-9827 of the model file, verbatim): Describe replication instances

```json
          {
            "title": "Describe replication instances",
            "documentation": "Returns the status of the refresh-schemas operation.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "ReplicationInstances": []
            }
          }
```

### `DescribeReplicationSubnetGroups`

- Returns information about the replication subnet groups.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationSubnetGroups`
- CLI: `aws dms describe-replication-subnet-groups`
- boto3: `describe_replication_subnet_groups` (client `dms`)
- IAM actions: `dms:DescribeReplicationSubnetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationSubnetGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to replication subnet groups.<br>Valid filter names: replication-subnet-group-id |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationSubnetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReplicationSubnetGroups` | list<[ReplicationSubnetGroup](shapes-2.md#replicationsubnetgroup)> |  | A description of the replication subnet groups. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReplicationSubnetGroups`, lines 9980-10000 of the model file, verbatim): Describe replication subnet groups

```json
          {
            "title": "Describe replication subnet groups",
            "documentation": "Returns information about the replication subnet groups.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "ReplicationSubnetGroups": []
            }
          }
```

### `DescribeReplicationTableStatistics`

- Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless replication configuration.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationTableStatistics`
- CLI: `aws dms describe-replication-table-statistics`
- boto3: `describe_replication_table_statistics` (client `dms`)
- IAM actions: `dms:DescribeReplicationTableStatistics`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationTableStatisticsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigArn` | string | yes |  | The replication config to describe. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the replication table statistics. |

Response (`DescribeReplicationTableStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationConfigArn` | string |  | The Amazon Resource Name of the replication config. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReplicationTableStatistics` | list<[TableStatistics](shapes-2.md#tablestatistics)> |  | Returns table statistics on the replication, including table name, rows inserted, rows updated, and rows deleted. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeReplicationTaskAssessmentResults`

- Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services account. This action always returns the latest results.<br>For more information about DMS task assessments, see [Creating a task assessment report](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.AssessmentReport.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationTaskAssessmentResults`
- CLI: `aws dms describe-replication-task-assessment-results`
- boto3: `describe_replication_task_assessment_results` (client `dms`)
- IAM actions: `dms:DescribeReplicationTaskAssessmentResults`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationTaskAssessmentResultsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the task. When this input parameter is specified, the API returns only one result and ignore the values of the `MaxRecords` and `Marker` parameters. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationTaskAssessmentResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `BucketName` | string |  | - The Amazon S3 bucket where the task assessment report is located. |
| `ReplicationTaskAssessmentResults` | list<[ReplicationTaskAssessmentResult](shapes-2.md#replicationtaskassessmentresult)> |  | The task assessment report. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeReplicationTaskAssessmentRuns`

- Returns a paginated list of premigration assessment runs based on filter settings.<br>These filter settings can specify a combination of premigration assessment runs, migration tasks, replication instances, and assessment run status values.<br>Note:<br>This operation doesn't return information about individual assessments. For this information, see the `DescribeReplicationTaskIndividualAssessments` operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationTaskAssessmentRuns`
- CLI: `aws dms describe-replication-task-assessment-runs`
- boto3: `describe_replication_task_assessment_runs` (client `dms`)
- IAM actions: `dms:DescribeReplicationTaskAssessmentRuns`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationTaskAssessmentRunsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the premigration assessment runs described in the form of key-value pairs.<br>Valid filter names: `replication-task-assessment-run-arn`, `replication-task-arn`, `replication-instance-arn`, `status` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationTaskAssessmentRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token returned for you to pass to a subsequent request. If you pass this token as the `Marker` value in a subsequent request, the response includes only records beyond the marker, up to the value specified in the request by `MaxRecords`. |
| `ReplicationTaskAssessmentRuns` | list<[ReplicationTaskAssessmentRun](shapes-2.md#replicationtaskassessmentrun)> |  | One or more premigration assessment runs as specified by `Filters`. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeReplicationTaskIndividualAssessments`

- Returns a paginated list of individual assessments based on filter settings.<br>These filter settings can specify a combination of premigration assessment runs, migration tasks, and assessment status values.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationTaskIndividualAssessments`
- CLI: `aws dms describe-replication-task-individual-assessments`
- boto3: `describe_replication_task_individual_assessments` (client `dms`)
- IAM actions: `dms:DescribeReplicationTaskIndividualAssessments`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationTaskIndividualAssessmentsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the individual assessments described in the form of key-value pairs.<br>Valid filter names: `replication-task-assessment-run-arn`, `replication-task-arn`, `status` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationTaskIndividualAssessmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token returned for you to pass to a subsequent request. If you pass this token as the `Marker` value in a subsequent request, the response includes only records beyond the marker, up to the value specified in the request by `MaxRecords`. |
| `ReplicationTaskIndividualAssessments` | list<[ReplicationTaskIndividualAssessment](shapes-2.md#replicationtaskindividualassessment)> |  | One or more individual assessments as specified by `Filters`. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeReplicationTasks`

- Returns information about replication tasks for your account in the current region.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplicationTasks`
- CLI: `aws dms describe-replication-tasks`
- boto3: `describe_replication_tasks` (client `dms`)
- IAM actions: `dms:DescribeReplicationTasks`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationTasksMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to replication tasks.<br>Valid filter names: replication-task-arn \| replication-task-id \| migration-type \| endpoint-arn \| replication-instance-arn |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `WithoutSettings` | boolean | no |  | An option to set to avoid returning information about settings. Use this to reduce overhead when setting information is too large. To use this option, choose `true`; otherwise, choose `false` (the default). |

Response (`DescribeReplicationTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReplicationTasks` | list<[ReplicationTask](shapes-2.md#replicationtask)> |  | A description of the replication tasks. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReplicationTasks`, lines 10375-10395 of the model file, verbatim): Describe replication tasks

```json
          {
            "title": "Describe replication tasks",
            "documentation": "Returns information about replication tasks for your account in the current region.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "ReplicationTasks": []
            }
          }
```

### `DescribeReplications`

- Provides details on replication progress by returning status information for one or more provisioned DMS Serverless replications.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeReplications`
- CLI: `aws dms describe-replications`
- boto3: `describe_replications` (client `dms`)
- IAM actions: `dms:DescribeReplications`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeReplicationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the replications.<br>Valid filter names: `replication-config-arn` \| `replication-config-id` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeReplicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Replications` | list<[Replication](shapes-2.md#replication)> |  | The replication descriptions. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeSchemas`

- Returns information about the schema for the specified endpoint.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeSchemas`
- CLI: `aws dms describe-schemas`
- boto3: `describe_schemas` (client `dms`)
- IAM actions: `dms:DescribeSchemas`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeSchemasMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeSchemasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Schemas` | list<string> |  | The described schema. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeSchemas`, lines 10889-10901 of the model file, verbatim): Describe schemas

```json
          {
            "title": "Describe schemas",
            "documentation": "Returns information about the schema for the specified endpoint.",
            "input": {
              "EndpointArn": "",
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "Schemas": []
            }
          }
```

### `DescribeTableStatistics`

- Returns table statistics on the database migration task, including table name, rows inserted, rows updated, and rows deleted.<br>Note that the "last updated" column the DMS console only indicates the time that DMS last updated the table statistics record for a table. It does not indicate the time of the last update to the table.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeTableStatistics`
- CLI: `aws dms describe-table-statistics`
- boto3: `describe_table_statistics` (client `dms`)
- IAM actions: `dms:DescribeTableStatistics`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeTableStatisticsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication task. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 500. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to table statistics.<br>Valid filter names: schema-name \| table-name \| table-state<br>A combination of filters creates an AND condition where each record matches all specified filters. |

Response (`DescribeTableStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTaskArn` | string |  | The Amazon Resource Name (ARN) of the replication task. |
| `TableStatistics` | list<[TableStatistics](shapes-2.md#tablestatistics)> |  | The table statistics. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeTableStatistics`, lines 10981-10994 of the model file, verbatim): Describe table statistics

```json
          {
            "title": "Describe table statistics",
            "documentation": "Returns table statistics on the database migration task, including table name, rows inserted, rows updated, and rows deleted.",
            "input": {
              "ReplicationTaskArn": "",
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "ReplicationTaskArn": "",
              "TableStatistics": [],
              "Marker": ""
            }
          }
```

### `ExportMetadataModelAssessment`

- Saves a copy of a database migration assessment report to your Amazon S3 bucket. DMS can save your assessment report as a comma-separated value (CSV) or a PDF file.<br>Required permissions: `dms:ExportMetadataModelAssessment`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ExportMetadataModelAssessment`
- CLI: `aws dms export-metadata-model-assessment`
- boto3: `export_metadata_model_assessment` (client `dms`)
- IAM actions: `dms:ExportMetadataModelAssessment`

Request (`ExportMetadataModelAssessmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata models to export a conversion assessment report for. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts only source selection rules, where `server-name` in the object locator matches the source data provider.<br>- Supports only `explicit` rule actions. |
| `FileName` | string | no |  | The name of the assessment file to create in your Amazon S3 bucket. |
| `AssessmentReportTypes` | list<[AssessmentReportType](shapes-1.md#assessmentreporttype)> | no | length 1.. | The file format of the assessment file. |

Response (`ExportMetadataModelAssessmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PdfReport` | [ExportMetadataModelAssessmentResultEntry](shapes-1.md#exportmetadatamodelassessmentresultentry) |  | The Amazon S3 details for an assessment exported in PDF format. |
| `CsvReport` | [ExportMetadataModelAssessmentResultEntry](shapes-1.md#exportmetadatamodelassessmentresultentry) |  | The Amazon S3 details for an assessment exported in CSV format. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ExportMetadataModelAssessment`, lines 11941-11963 of the model file, verbatim): Export a conversion assessment report

```json
          {
            "title": "Export a conversion assessment report",
            "documentation": "The following example exports a conversion assessment report for all objects in the ExampleSchema schema.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"}, \"rule-action\": \"explicit\"}]}",
              "FileName": "example-assessment-report",
              "AssessmentReportTypes": [
                "pdf",
                "csv"
              ]
            },
            "output": {
              "PdfReport": {
                "S3ObjectKey": "example-migration-project/example-assessment-report.pdf",
                "ObjectURL": "https://amzn-s3-demo-bucket.s3.amazonaws.com/example-migration-project/example-assessment-report.pdf"
              },
              "CsvReport": {
                "S3ObjectKey": "example-migration-project/example-assessment-report.zip",
                "ObjectURL": "https://amzn-s3-demo-bucket.s3.amazonaws.com/example-migration-project/example-assessment-report.zip"
              }
            }
          }
```

### `GetTargetSelectionRules`

- Converts source selection rules into their target counterparts for schema conversion operations.<br>Required permissions: `dms:GetTargetSelectionRules`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.GetTargetSelectionRules`
- CLI: `aws dms get-target-selection-rules`
- boto3: `get_target_selection_rules` (client `dms`)
- IAM actions: `dms:GetTargetSelectionRules`

Request (`GetTargetSelectionRulesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that contains the source selection rules to convert into their target counterparts. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts only source selection rules, where `server-name` in the object locator matches the source data provider.<br>- Supports only `explicit` rule actions.<br>- Does not support `category-name` in the object locator.<br>- Up to 10 rules are allowed. |

Response (`GetTargetSelectionRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetSelectionRules` | string |  | The JSON string representing the counterpart selection rules in the target. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `GetTargetSelectionRules`, lines 12303-12313 of the model file, verbatim): Convert source selection rules to target selection rules

```json
          {
            "title": "Convert source selection rules to target selection rules",
            "documentation": "The following example converts source selection rules that select the ExampleTable table in the ExampleSchema schema into target selection rules that reference its converted counterpart.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"database-name\": \"ExampleDatabase\", \"schema-name\": \"ExampleSchema\", \"table-name\": \"ExampleTable\"}, \"rule-action\": \"explicit\"}]}"
            },
            "output": {
              "TargetSelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-target-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"exampledatabase_exampleschema\", \"table-name\": \"exampletable\"}, \"rule-action\": \"explicit\"}]}"
            }
          }
```

### `ImportCertificate`

- Uploads the specified certificate.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ImportCertificate`
- CLI: `aws dms import-certificate`
- boto3: `import_certificate` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:ImportCertificate`

Request (`ImportCertificateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | yes |  | A customer-assigned name for the certificate. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens. |
| `CertificatePem` | string | no | sensitive | The contents of a `.pem` file, which contains an X.509 certificate. |
| `CertificateWallet` | blob | no |  | The location of an imported Oracle Wallet certificate for use with SSL. Provide the name of a `.sso` file using the `fileb://` prefix. You can't provide the certificate inline.<br>Example: `filebase64("${path.root}/rds-ca-2019-root.sso")` |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags associated with the certificate. |
| `KmsKeyId` | string | no |  | An KMS key identifier that is used to encrypt the certificate.<br>If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key.<br>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |

Response (`ImportCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [Certificate](shapes-1.md#certificate) |  | The certificate to be uploaded. |

Errors: [`InvalidCertificateFault`](shapes-1.md#invalidcertificatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `ImportCertificate`, lines 12582-12592 of the model file, verbatim): Import certificate

```json
          {
            "title": "Import certificate",
            "documentation": "Uploads the specified certificate.",
            "input": {
              "CertificateIdentifier": "",
              "CertificatePem": ""
            },
            "output": {
              "Certificate": {}
            }
          }
```

### `ListTagsForResource`

- Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group, and migration task. For more information, see [`Tag`](https://docs.aws.amazon.com/dms/latest/APIReference/API_Tag.html) data type description.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ListTagsForResource`
- CLI: `aws dms list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `dms`)
- IAM actions: `dms:ListTagsForResource`

Request (`ListTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) string that uniquely identifies the DMS resource to list tags for. This returns a list of keys (names of tags) created for the resource and their associated tag values. |
| `ResourceArnList` | list<string> | no |  | List of ARNs that identify multiple DMS resources that you want to list tags for. This returns a list of keys (tag names) and their associated tag values. It also returns each tag's associated `ResourceArn` value, which is the ARN of the resource for which each listed tag is created. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-2.md#tag)> |  | A list of tags for the resource. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 13322-13331 of the model file, verbatim): List tags for resource

```json
          {
            "title": "List tags for resource",
            "documentation": "Lists all tags for an AWS DMS resource.",
            "input": {
              "ResourceArn": ""
            },
            "output": {
              "TagList": []
            }
          }
```

### `ModifyConversionConfiguration`

- Modifies the specified schema conversion configuration using the provided parameters.<br>Required permissions: `dms:UpdateConversionConfiguration`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyConversionConfiguration`
- CLI: `aws dms modify-conversion-configuration`
- boto3: `modify_conversion_configuration` (client `dms`)
- IAM actions: `dms:UpdateConversionConfiguration`

Request (`ModifyConversionConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `ConversionConfiguration` | string | yes |  | A JSON string that contains the schema conversion settings to update. For the format and available settings, see [Specifying schema conversion settings for migration projects](https://docs.aws.amazon.com/dms/latest/userguide/schema-conversion-settings.html).<br>Usage:<br>- Include only the sections and keys to change. The operation merges supplied values with the existing configuration. |

Response (`ModifyConversionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MigrationProjectIdentifier` | string |  | The name or Amazon Resource Name (ARN) of the modified configuration. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyConversionConfiguration`, lines 13807-13817 of the model file, verbatim): Modifying conversion configuration for a migration project

```json
          {
            "title": "Modifying conversion configuration for a migration project",
            "documentation": "The following example enables generative AI assisted conversion and updates a conversion pair setting for a migration project.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "ConversionConfiguration": "{\"Common project settings\":{\"EnableGenAiConversion\":true},\"MSSQL_TO_AURORA_POSTGRESQL\":{\"ConvertProceduresToFunction\":false}}"
            },
            "output": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
            }
          }
```

### `ModifyDataMigration`

- Modifies an existing DMS data migration.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyDataMigration`
- CLI: `aws dms modify-data-migration`
- boto3: `modify_data_migration` (client `dms`)
- IAM actions: `dms:ModifyDataMigration`, `iam:PassRole`

Request (`ModifyDataMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataMigrationIdentifier` | string | yes |  | The identifier (name or ARN) of the data migration to modify. |
| `DataMigrationName` | string | no |  | The new name for the data migration. |
| `EnableCloudwatchLogs` | boolean | no |  | Whether to enable Cloudwatch logs for the data migration. |
| `ServiceAccessRoleArn` | string | no |  | The new service access role ARN for the data migration. |
| `DataMigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | The new migration type for the data migration. |
| `SourceDataSettings` | list<[SourceDataSetting](shapes-2.md#sourcedatasetting)> | no |  | The new information about the source data provider for the data migration. |
| `TargetDataSettings` | list<[TargetDataSetting](shapes-2.md#targetdatasetting)> | no |  | The new information about the target data provider for the data migration. |
| `NumberOfJobs` | integer | no |  | The number of parallel jobs that trigger parallel threads to unload the tables from the source, and then load them to the target. |
| `SelectionRules` | string | no | sensitive | A JSON-formatted string that defines what objects to include and exclude from the migration. |

Response (`ModifyDataMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataMigration` | [DataMigration](shapes-2.md#datamigration) |  | Information about the modified data migration. |

Errors: [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `ModifyDataProvider`

- Modifies the specified data provider using the provided settings.<br>Required permissions: `dms:UpdateDataProvider`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).<br>Note:<br>You must remove the data provider from all migration projects before you can modify it.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyDataProvider`
- CLI: `aws dms modify-data-provider`
- boto3: `modify_data_provider` (client `dms`)
- IAM actions: `dms:UpdateDataProvider`, `iam:PassRole`

Request (`ModifyDataProviderMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProviderIdentifier` | string | yes |  | The identifier of the data provider. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens. |
| `DataProviderName` | string | no |  | The name of the data provider. |
| `Description` | string | no |  | A user-friendly description of the data provider. |
| `Engine` | string | no |  | The type of database engine for the data provider.<br>Valid values: `aurora`, `aurora-postgresql`, `db2`, `db2-zos`, `docdb`, `mariadb`, `mongodb`, `mysql`, `oracle`, `postgres`, `redshift`, `sqlserver`, and `sybase`. A value of `aurora` represents Amazon Aurora MySQL-Compatible Edition. |
| `Virtual` | boolean | no |  | Indicates whether the data provider is virtual. |
| `ExactSettings` | boolean | no |  | If this attribute is Y, the current call to `ModifyDataProvider` replaces all existing data provider settings with the exact settings that you specify in this call. If this attribute is N, the current call to `ModifyDataProvider` does two things:<br>- It replaces any data provider settings that already exist with new values, for settings with the same names.<br>- It creates new data provider settings that you specify in the call, for settings with different names. |
| `Settings` | [DataProviderSettings](shapes-2.md#dataprovidersettings) | no |  | The settings in JSON format for a data provider. |

Response (`ModifyDataProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataProvider` | [DataProvider](shapes-2.md#dataprovider) |  | The data provider that was modified. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyDataProvider`, lines 13982-14013 of the model file, verbatim): Modify a data provider

```json
          {
            "title": "Modify a data provider",
            "documentation": "The following example updates the description and server name of a data provider.",
            "input": {
              "DataProviderIdentifier": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Description": "Updated data provider description",
              "Engine": "sqlserver",
              "Settings": {
                "MicrosoftSqlServerSettings": {
                  "ServerName": "new-source-server.us-east-1.rds.amazonaws.com"
                }
              }
            },
            "output": {
              "DataProvider": {
                "DataProviderName": "example-data-provider",
                "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "DataProviderCreationTime": "2026-01-09T12:30:00.000000Z",
                "Description": "Updated data provider description",
                "Engine": "sqlserver",
                "Settings": {
                  "MicrosoftSqlServerSettings": {
                    "ServerName": "new-source-server.us-east-1.rds.amazonaws.com",
                    "Port": 1433,
                    "DatabaseName": "ExampleDatabase",
                    "SslMode": "verify-full",
                    "CertificateArn": "arn:aws:dms:us-east-1:111122223333:cert:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                }
              }
            }
          }
```

### `ModifyEndpoint`

- Modifies the specified endpoint.<br>Note:<br>For a MySQL source or target endpoint, don't explicitly specify the database using the `DatabaseName` request parameter on the `ModifyEndpoint` API call. Specifying `DatabaseName` when you modify a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyEndpoint`
- CLI: `aws dms modify-endpoint`
- boto3: `modify_endpoint` (client `dms`)
- IAM actions: `dms:ModifyEndpoint`, `iam:PassRole`

Request (`ModifyEndpointMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |
| `EndpointIdentifier` | string | no |  | The database endpoint identifier. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens. |
| `EndpointType` | [ReplicationEndpointTypeValue](shapes-2.md#replicationendpointtypevalue) | no |  | The type of endpoint. Valid values are `source` and `target`. |
| `EngineName` | string | no |  | The database engine name. Valid values, depending on the EndpointType, include `"mysql"`, `"oracle"`, `"postgres"`, `"mariadb"`, `"aurora"`, `"aurora-postgresql"`, `"redshift"`, `"s3"`, `"db2"`, `"db2-zos"`, `"azuredb"`, `"sybase"`, `"dynamodb"`, `"mongodb"`, `"kinesis"`, `"kafka"`, `"elasticsearch"`, `"documentdb"`, `"sqlserver"`, `"neptune"`, and `"babelfish"`. |
| `Username` | string | no |  | The user name to be used to login to the endpoint database. |
| `Password` | string | no | sensitive | The password to be used to login to the endpoint database. |
| `ServerName` | string | no |  | The name of the server where the endpoint database resides. |
| `Port` | integer | no |  | The port used by the endpoint database. |
| `DatabaseName` | string | no |  | The name of the endpoint database. For a MySQL source or target endpoint, do not specify DatabaseName. |
| `ExtraConnectionAttributes` | string | no |  | Additional attributes associated with the connection. To reset this parameter, pass the empty string ("") as an argument. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate used for SSL connection. |
| `SslMode` | [DmsSslModeValue](shapes-1.md#dmssslmodevalue) | no |  | The SSL mode used to connect to the endpoint. The default value is `none`. |
| `ServiceAccessRoleArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM role you want to use to modify the endpoint. The role must allow the `iam:PassRole` action. |
| `ExternalTableDefinition` | string | no |  | The external table definition. |
| `DynamoDbSettings` | [DynamoDbSettings](shapes-1.md#dynamodbsettings) | no |  | Settings in JSON format for the target Amazon DynamoDB endpoint. For information about other available settings, see [Using Object Mapping to Migrate Data to DynamoDB](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.DynamoDB.html#CHAP_Target.DynamoDB.ObjectMapping) in the Database Migration Service User Guide. |
| `S3Settings` | [S3Settings](shapes-2.md#s3settings) | no |  | Settings in JSON format for the target Amazon S3 endpoint. For more information about the available settings, see [Extra Connection Attributes When Using Amazon S3 as a Target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.Configuring) in the Database Migration Service User Guide. |
| `DmsTransferSettings` | [DmsTransferSettings](shapes-1.md#dmstransfersettings) | no |  | The settings in JSON format for the DMS transfer type of source endpoint.<br>Attributes include the following:<br>- serviceAccessRoleArn - The Amazon Resource Name (ARN) used by the service access IAM role. The role must allow the `iam:PassRole` action.<br>- BucketName - The name of the S3 bucket to use.<br>Shorthand syntax for these settings is as follows: `ServiceAccessRoleArn=string ,BucketName=string`<br>JSON syntax for these settings is as follows: `{ "ServiceAccessRoleArn": "string", "BucketName": "string"}` |
| `MongoDbSettings` | [MongoDbSettings](shapes-1.md#mongodbsettings) | no |  | Settings in JSON format for the source MongoDB endpoint. For more information about the available settings, see the configuration properties section in [Endpoint configuration settings when using MongoDB as a source for Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.MongoDB.html#CHAP_Source.MongoDB.Configuration) in the Database Migration Service User Guide. |
| `KinesisSettings` | [KinesisSettings](shapes-1.md#kinesissettings) | no |  | Settings in JSON format for the target endpoint for Amazon Kinesis Data Streams. For more information about the available settings, see [Using object mapping to migrate data to a Kinesis data stream](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Kinesis.html#CHAP_Target.Kinesis.ObjectMapping) in the Database Migration Service User Guide. |
| `KafkaSettings` | [KafkaSettings](shapes-1.md#kafkasettings) | no |  | Settings in JSON format for the target Apache Kafka endpoint. For more information about the available settings, see [Using object mapping to migrate data to a Kafka topic](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Kafka.html#CHAP_Target.Kafka.ObjectMapping) in the Database Migration Service User Guide. |
| `ElasticsearchSettings` | [ElasticsearchSettings](shapes-1.md#elasticsearchsettings) | no |  | Settings in JSON format for the target OpenSearch endpoint. For more information about the available settings, see [Extra Connection Attributes When Using OpenSearch as a Target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Elasticsearch.html#CHAP_Target.Elasticsearch.Configuration) in the Database Migration Service User Guide. |
| `NeptuneSettings` | [NeptuneSettings](shapes-1.md#neptunesettings) | no |  | Settings in JSON format for the target Amazon Neptune endpoint. For more information about the available settings, see [Specifying graph-mapping rules using Gremlin and R2RML for Amazon Neptune as a target](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Neptune.html#CHAP_Target.Neptune.EndpointSettings) in the Database Migration Service User Guide. |
| `RedshiftSettings` | [RedshiftSettings](shapes-1.md#redshiftsettings) | no |  |  |
| `PostgreSQLSettings` | [PostgreSQLSettings](shapes-1.md#postgresqlsettings) | no |  | Settings in JSON format for the source and target PostgreSQL endpoint. For information about other available settings, see [Extra connection attributes when using PostgreSQL as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.PostgreSQL.html#CHAP_Source.PostgreSQL.ConnectionAttrib) and [Extra connection attributes when using PostgreSQL as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.PostgreSQL.html#CHAP_Target.PostgreSQL.ConnectionAttrib) in the Database Migration Service User Guide. |
| `MySQLSettings` | [MySQLSettings](shapes-2.md#mysqlsettings) | no |  | Settings in JSON format for the source and target MySQL endpoint. For information about other available settings, see [Extra connection attributes when using MySQL as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.MySQL.html#CHAP_Source.MySQL.ConnectionAttrib) and [Extra connection attributes when using a MySQL-compatible database as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.MySQL.html#CHAP_Target.MySQL.ConnectionAttrib) in the Database Migration Service User Guide. |
| `OracleSettings` | [OracleSettings](shapes-1.md#oraclesettings) | no |  | Settings in JSON format for the source and target Oracle endpoint. For information about other available settings, see [Extra connection attributes when using Oracle as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html#CHAP_Source.Oracle.ConnectionAttrib) and [Extra connection attributes when using Oracle as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Oracle.html#CHAP_Target.Oracle.ConnectionAttrib) in the Database Migration Service User Guide. |
| `SybaseSettings` | [SybaseSettings](shapes-2.md#sybasesettings) | no |  | Settings in JSON format for the source and target SAP ASE endpoint. For information about other available settings, see [Extra connection attributes when using SAP ASE as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.SAP.html#CHAP_Source.SAP.ConnectionAttrib) and [Extra connection attributes when using SAP ASE as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.SAP.html#CHAP_Target.SAP.ConnectionAttrib) in the Database Migration Service User Guide. |
| `MicrosoftSQLServerSettings` | [MicrosoftSQLServerSettings](shapes-2.md#microsoftsqlserversettings) | no |  | Settings in JSON format for the source and target Microsoft SQL Server endpoint. For information about other available settings, see [Extra connection attributes when using SQL Server as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.SQLServer.html#CHAP_Source.SQLServer.ConnectionAttrib) and [Extra connection attributes when using SQL Server as a target for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.SQLServer.html#CHAP_Target.SQLServer.ConnectionAttrib) in the Database Migration Service User Guide. |
| `IBMDb2Settings` | [IBMDb2Settings](shapes-1.md#ibmdb2settings) | no |  | Settings in JSON format for the source IBM Db2 LUW endpoint. For information about other available settings, see [Extra connection attributes when using Db2 LUW as a source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.DB2.html#CHAP_Source.DB2.ConnectionAttrib) in the Database Migration Service User Guide. |
| `DocDbSettings` | [DocDbSettings](shapes-1.md#docdbsettings) | no |  | Settings in JSON format for the source DocumentDB endpoint. For more information about the available settings, see the configuration properties section in [Using DocumentDB as a Target for Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.DocumentDB.html) in the Database Migration Service User Guide. |
| `RedisSettings` | [RedisSettings](shapes-2.md#redissettings) | no |  | Settings in JSON format for the Redis target endpoint. |
| `ExactSettings` | boolean | no |  | If this attribute is Y, the current call to `ModifyEndpoint` replaces all existing endpoint settings with the exact settings that you specify in this call. If this attribute is N, the current call to `ModifyEndpoint` does two things:<br>- It replaces any endpoint settings that already exist with new values, for settings with the same names.<br>- It creates new endpoint settings that you specify in the call, for settings with different names.<br>For example, if you call `create-endpoint ... --endpoint-settings '{"a":1}' ...`, the endpoint has the following endpoint settings: `'{"a":1}'`. If you then call `modify-endpoint ... --endpoint-settings '{"b":2}' ...` for the same endpoint, the endpoint has the following settings: `'{"a":1,"b":2}'`.<br>However, suppose that you follow this with a call to `modify-endpoint ... --endpoint-settings '{"b":2}' --exact-settings ...` for that same endpoint again. Then the endpoint has the following settings: `'{"b":2}'`. All existing settings are replaced with the exact settings that you specify. |
| `GcpMySQLSettings` | [GcpMySQLSettings](shapes-2.md#gcpmysqlsettings) | no |  | Settings in JSON format for the source GCP MySQL endpoint. |
| `TimestreamSettings` | [TimestreamSettings](shapes-2.md#timestreamsettings) | no |  | Settings in JSON format for the target Amazon Timestream endpoint. |

Response (`ModifyEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoint` | [Endpoint](shapes-2.md#endpoint) |  | The modified endpoint. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyEndpoint`, lines 14110-14130 of the model file, verbatim): Modify endpoint

```json
          {
            "title": "Modify endpoint",
            "documentation": "Modifies the specified endpoint.",
            "input": {
              "EndpointArn": "",
              "EndpointIdentifier": "",
              "EndpointType": "source",
              "EngineName": "",
              "Username": "",
              "Password": "",
              "ServerName": "",
              "Port": 123,
              "DatabaseName": "",
              "ExtraConnectionAttributes": "",
              "CertificateArn": "",
              "SslMode": "require"
            },
            "output": {
              "Endpoint": {}
            }
          }
```

### `ModifyEventSubscription`

- Modifies an existing DMS event notification subscription.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyEventSubscription`
- CLI: `aws dms modify-event-subscription`
- boto3: `modify_event_subscription` (client `dms`)
- IAM actions: `dms:ModifyEventSubscription`

Request (`ModifyEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes |  | The name of the DMS event notification subscription to be modified. |
| `SnsTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic created for event notification. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no |  | The type of DMS resource that generates the events you want to subscribe to.<br>Valid values: replication-instance \| replication-task |
| `EventCategories` | list<string> | no |  | A list of event categories for a source type that you want to subscribe to. Use the `DescribeEventCategories` action to see a list of event categories. |
| `Enabled` | boolean | no |  | A Boolean value; set to true to activate the subscription. |

Response (`ModifyEventSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-1.md#eventsubscription) |  | The modified event subscription. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`KMSAccessDeniedFault`](shapes-1.md#kmsaccessdeniedfault), [`KMSDisabledFault`](shapes-1.md#kmsdisabledfault), [`KMSInvalidStateFault`](shapes-1.md#kmsinvalidstatefault), [`KMSNotFoundFault`](shapes-1.md#kmsnotfoundfault), [`KMSThrottlingFault`](shapes-1.md#kmsthrottlingfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`SNSInvalidTopicFault`](shapes-2.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-2.md#snsnoauthorizationfault)

### `ModifyInstanceProfile`

- Modifies the specified instance profile using the provided parameters.<br>Required permissions: `dms:UpdateInstanceProfile`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).<br>Note:<br>All migration projects associated with the instance profile must be deleted or modified before you can modify the instance profile.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyInstanceProfile`
- CLI: `aws dms modify-instance-profile`
- boto3: `modify_instance_profile` (client `dms`)
- IAM actions: `dms:UpdateInstanceProfile`, `iam:PassRole`

Request (`ModifyInstanceProfileMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileIdentifier` | string | yes |  | The identifier of the instance profile. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens. |
| `AvailabilityZone` | string | no |  | The Availability Zone where the instance profile runs. |
| `KmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key that is used to encrypt the connection parameters for the instance profile.<br>If you don't specify a value for the `KmsKeyArn` parameter, then DMS uses an Amazon Web Services owned encryption key to encrypt your resources. |
| `PubliclyAccessible` | boolean | no |  | Specifies the accessibility options for the instance profile. A value of `true` represents an instance profile with a public IP address. A value of `false` represents an instance profile with a private IP address. The default value is `true`. |
| `NetworkType` | string | no |  | Specifies the network type for the instance profile. A value of `IPV4` represents an instance profile with IPv4 network type and only supports IPv4 addressing. A value of `IPV6` represents an instance profile with IPv6 network type and only supports IPv6 addressing. A value of `DUAL` represents an instance profile with dual network type that supports IPv4 and IPv6 addressing. |
| `InstanceProfileName` | string | no |  | A user-friendly name for the instance profile. |
| `Description` | string | no |  | A user-friendly description for the instance profile. |
| `SubnetGroupIdentifier` | string | no |  | A subnet group to associate with the instance profile. |
| `VpcSecurityGroups` | list<string> | no |  | Specifies the VPC security groups to be used with the instance profile. The VPC security group must work with the VPC containing the instance profile. |

Response (`ModifyInstanceProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | The instance profile that was modified. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyInstanceProfile`, lines 14493-14516 of the model file, verbatim): Modify an instance profile

```json
          {
            "title": "Modify an instance profile",
            "documentation": "The following example updates the description and network type of an instance profile.",
            "input": {
              "InstanceProfileIdentifier": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Description": "Updated instance profile description",
              "NetworkType": "DUAL"
            },
            "output": {
              "InstanceProfile": {
                "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "KmsKeyArn": "arn:aws:kms:us-east-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "PubliclyAccessible": false,
                "NetworkType": "DUAL",
                "InstanceProfileName": "example-instance-profile",
                "Description": "Updated instance profile description",
                "InstanceProfileCreationTime": "2026-01-09T12:30:00.000000Z",
                "SubnetGroupIdentifier": "example-replication-subnet-group",
                "VpcSecurityGroups": [
                  "sg-0123456789abcdef0"
                ]
              }
            }
          }
```

### `ModifyMigrationProject`

- Modifies the specified migration project using the provided parameters.<br>Required permissions: `dms:UpdateMigrationProject`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).<br>Note:<br>The migration project must be closed before you can modify it.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyMigrationProject`
- CLI: `aws dms modify-migration-project`
- boto3: `modify_migration_project` (client `dms`)
- IAM actions: `dms:UpdateMigrationProject`, `iam:PassRole`

Request (`ModifyMigrationProjectMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes |  | The identifier of the migration project. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens. |
| `MigrationProjectName` | string | no |  | A user-friendly name for the migration project. |
| `SourceDataProviderDescriptors` | list<[DataProviderDescriptorDefinition](shapes-1.md#dataproviderdescriptordefinition)> | no |  | Information about the source data provider, including the name, ARN, and Amazon Web Services Secrets Manager parameters. |
| `TargetDataProviderDescriptors` | list<[DataProviderDescriptorDefinition](shapes-1.md#dataproviderdescriptordefinition)> | no |  | Information about the target data provider, including the name, ARN, and Amazon Web Services Secrets Manager parameters. |
| `InstanceProfileIdentifier` | string | no |  | The name or Amazon Resource Name (ARN) for the instance profile. |
| `TransformationRules` | string | no |  | A JSON string that specifies the transformation rules for the migration project. Transformation rules let you customize how DMS Schema Conversion converts your source database objects, including renaming, adding prefixes or suffixes, and changing data types. For the transformation rule format and examples, see [Transformation rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-transformation-rules.html).<br>Note:<br>Homogeneous data migrations do not support transformation rules. |
| `Description` | string | no |  | A user-friendly description of the migration project. |
| `SchemaConversionApplicationAttributes` | [SCApplicationAttributes](shapes-2.md#scapplicationattributes) | no |  | The schema conversion application attributes, including the Amazon S3 bucket name and Amazon S3 role ARN. |

Response (`ModifyMigrationProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MigrationProject` | [MigrationProject](shapes-2.md#migrationproject) |  | The migration project that was modified. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyMigrationProject`, lines 14628-14671 of the model file, verbatim): Modify a migration project

```json
          {
            "title": "Modify a migration project",
            "documentation": "The following example updates the source data provider and description of a migration project.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Description": "Updated migration project description",
              "SourceDataProviderDescriptors": [
                {
                  "DataProviderIdentifier": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                }
              ]
            },
            "output": {
              "MigrationProject": {
                "MigrationProjectName": "example-migration-project",
                "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "MigrationProjectCreationTime": "2026-01-09T12:30:00.000000Z",
                "SourceDataProviderDescriptors": [
                  {
                    "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-source-secret-A1B2C3",
                    "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                    "DataProviderName": "example-data-provider",
                    "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                ],
                "TargetDataProviderDescriptors": [
                  {
                    "SecretsManagerSecretId": "arn:aws:secretsmanager:us-east-1:111122223333:secret:example-target-secret-A1B2C3",
                    "SecretsManagerAccessRoleArn": "arn:aws:iam::111122223333:role/example-secrets-manager-role",
                    "DataProviderName": "example-data-provider",
                    "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  }
                ],
                "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                "InstanceProfileName": "example-instance-profile",
                "TransformationRules": "{\"rules\":[{\"rule-type\":\"transformation\",\"rule-id\":\"1\",\"rule-name\":\"1\",\"rule-target\":\"schema\",\"rule-action\":\"rename\",\"object-locator\":{\"schema-name\":\"ExampleSchema\"},\"value\":\"TargetSchema\"}]}",
                "Description": "Updated migration project description",
                "SchemaConversionApplicationAttributes": {
                  "S3BucketPath": "s3://amzn-s3-demo-bucket",
                  "S3BucketRoleArn": "arn:aws:iam::111122223333:role/example-s3-access-role"
                }
              }
            }
          }
```

### `ModifyReplicationConfig`

- Modifies an existing DMS Serverless replication configuration that you can use to start a replication. This command includes input validation and logic to check the state of any replication that uses this configuration. You can only modify a replication configuration before any replication that uses it has started. As soon as you have initially started a replication with a given configuiration, you can't modify that configuration, even if you stop it.<br>Other run statuses that allow you to run this command include FAILED and CREATED. A provisioning state that allows you to run this command is FAILED_PROVISION.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyReplicationConfig`
- CLI: `aws dms modify-replication-config`
- boto3: `modify_replication_config` (client `dms`)
- IAM actions: `dms:ModifyReplicationConfig`

Request (`ModifyReplicationConfigMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigArn` | string | yes |  | The Amazon Resource Name of the replication to modify. |
| `ReplicationConfigIdentifier` | string | no |  | The new replication config to apply to the replication. |
| `ReplicationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | The type of replication. |
| `TableMappings` | string | no |  | Table mappings specified in the replication. |
| `ReplicationSettings` | string | no |  | The settings for the replication. |
| `SupplementalSettings` | string | no |  | Additional settings for the replication. |
| `ComputeConfig` | [ComputeConfig](shapes-1.md#computeconfig) | no |  | Configuration parameters for provisioning an DMS Serverless replication. |
| `SourceEndpointArn` | string | no |  | The Amazon Resource Name (ARN) of the source endpoint for this DMS serverless replication configuration. |
| `TargetEndpointArn` | string | no |  | The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration. |

Response (`ModifyReplicationConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationConfig` | [ReplicationConfig](shapes-2.md#replicationconfig) |  | Information about the serverless replication config that was modified. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ReplicationSubnetGroupDoesNotCoverEnoughAZs`](shapes-2.md#replicationsubnetgroupdoesnotcoverenoughazs), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `ModifyReplicationInstance`

- Modifies the replication instance to apply new settings. You can change one or more parameters by specifying these parameters and the new values in the request.<br>Some settings are applied during the maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyReplicationInstance`
- CLI: `aws dms modify-replication-instance`
- boto3: `modify_replication_instance` (client `dms`)
- IAM actions: `dms:ModifyReplicationInstance`, `iam:PassRole`

Request (`ModifyReplicationInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance. |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gigabytes) to be allocated for the replication instance. |
| `ApplyImmediately` | boolean | no | model default `false` | Indicates whether the changes should be applied immediately or during the next maintenance window. |
| `ReplicationInstanceClass` | string | no | length 0..30 | The compute and memory capacity of the replication instance as defined for the specified replication instance class. For example to specify the instance class dms.c4.large, set this parameter to `"dms.c4.large"`.<br>For more information on the settings and capacities for the available replication instance classes, see [Selecting the right DMS replication instance for your migration](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html#CHAP_ReplicationInstance.InDepth). |
| `VpcSecurityGroupIds` | list<string> | no |  | Specifies the VPC security group to be used with the replication instance. The VPC security group must work with the VPC containing the replication instance. |
| `PreferredMaintenanceWindow` | string | no |  | The weekly time range (in UTC) during which system maintenance can occur, which might result in an outage. Changing this parameter does not result in an outage, except in the following situation, and the change is asynchronously applied as soon as possible. If moving this window to the current time, there must be at least 30 minutes between the current time and end of the window to ensure pending changes are applied.<br>Default: Uses existing setting<br>Format: ddd:hh24:mi-ddd:hh24:mi<br>Valid Days: Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun<br>Constraints: Must be at least 30 minutes |
| `MultiAZ` | boolean | no |  | Specifies whether the replication instance is a Multi-AZ deployment. You can't set the `AvailabilityZone` parameter if the Multi-AZ parameter is set to `true`. |
| `EngineVersion` | string | no |  | The engine version number of the replication instance.<br>When modifying a major engine version of an instance, also set `AllowMajorVersionUpgrade` to `true`. |
| `AllowMajorVersionUpgrade` | boolean | no | model default `false` | Indicates that major version upgrades are allowed. Changing this parameter does not result in an outage, and the change is asynchronously applied as soon as possible.<br>This parameter must be set to `true` when specifying a value for the `EngineVersion` parameter that is a different major version than the replication instance's current version. |
| `AutoMinorVersionUpgrade` | boolean | no |  | A value that indicates that minor version upgrades are applied automatically to the replication instance during the maintenance window. Changing this parameter doesn't result in an outage, except in the case described following. The change is asynchronously applied as soon as possible.<br>An outage does result if these factors apply:<br>- This parameter is set to `true` during the maintenance window.<br>- A newer minor version is available.<br>- DMS has enabled automatic patching for the given engine version. |
| `ReplicationInstanceIdentifier` | string | no |  | The replication instance identifier. This parameter is stored as a lowercase string. |
| `NetworkType` | string | no |  | The type of IP address protocol used by a replication instance, such as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported. |
| `KerberosAuthenticationSettings` | [KerberosAuthenticationSettings](shapes-1.md#kerberosauthenticationsettings) | no |  | Specifies the settings required for kerberos authentication when modifying a replication instance. |

Response (`ModifyReplicationInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationInstance` | [ReplicationInstance](shapes-2.md#replicationinstance) |  | The modified replication instance. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InsufficientResourceCapacityFault`](shapes-1.md#insufficientresourcecapacityfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`StorageQuotaExceededFault`](shapes-2.md#storagequotaexceededfault), [`UpgradeDependencyFailureFault`](shapes-2.md#upgradedependencyfailurefault)

Example from the model (`smithy.api#examples` of `ModifyReplicationInstance`, lines 14890-14957 of the model file, verbatim): Modify replication instance

```json
          {
            "title": "Modify replication instance",
            "documentation": "Modifies the replication instance to apply new settings. You can change one or more parameters by specifying these parameters and the new values in the request. Some settings are applied during the maintenance window.",
            "input": {
              "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
              "AllocatedStorage": 123,
              "ApplyImmediately": true,
              "ReplicationInstanceClass": "dms.t2.micro",
              "VpcSecurityGroupIds": [],
              "PreferredMaintenanceWindow": "sun:06:00-sun:14:00",
              "MultiAZ": true,
              "EngineVersion": "1.5.0",
              "AllowMajorVersionUpgrade": true,
              "AutoMinorVersionUpgrade": true,
              "ReplicationInstanceIdentifier": "test-rep-1"
            },
            "output": {
              "ReplicationInstance": {
                "PubliclyAccessible": true,
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "ReplicationInstanceClass": "dms.t2.micro",
                "ReplicationSubnetGroup": {
                  "ReplicationSubnetGroupDescription": "default",
                  "Subnets": [
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-f6dd91af",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1d"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-3605751d",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1b"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-c2daefb5",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1c"
                      }
                    },
                    {
                      "SubnetStatus": "Active",
                      "SubnetIdentifier": "subnet-85e90cb8",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1e"
                      }
                    }
                  ],
                  "VpcId": "vpc-6741a603",
                  "SubnetGroupStatus": "Complete",
                  "ReplicationSubnetGroupIdentifier": "default"
                },
                "AutoMinorVersionUpgrade": true,
                "ReplicationInstanceStatus": "available",
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/4c1731d6-5435-ed4d-be13-d53411a7cfbd",
                "AllocatedStorage": 5,
                "EngineVersion": "1.5.0",
                "ReplicationInstanceIdentifier": "test-rep-1",
                "PreferredMaintenanceWindow": "sun:06:00-sun:14:00",
                "PendingModifiedValues": {}
              }
            }
          }
```

### `ModifyReplicationSubnetGroup`

- Modifies the settings for the specified replication subnet group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyReplicationSubnetGroup`
- CLI: `aws dms modify-replication-subnet-group`
- boto3: `modify_replication_subnet_group` (client `dms`)
- IAM actions: `dms:ModifyReplicationSubnetGroup`

Request (`ModifyReplicationSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationSubnetGroupIdentifier` | string | yes |  | The name of the replication instance subnet group. |
| `ReplicationSubnetGroupDescription` | string | no |  | A description for the replication instance subnet group. |
| `SubnetIds` | list<string> | yes |  | A list of subnet IDs. |

Response (`ModifyReplicationSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationSubnetGroup` | [ReplicationSubnetGroup](shapes-2.md#replicationsubnetgroup) |  | The modified replication subnet group. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`ReplicationSubnetGroupDoesNotCoverEnoughAZs`](shapes-2.md#replicationsubnetgroupdoesnotcoverenoughazs), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`SubnetAlreadyInUse`](shapes-2.md#subnetalreadyinuse)

Example from the model (`smithy.api#examples` of `ModifyReplicationSubnetGroup`, lines 15097-15108 of the model file, verbatim): Modify replication subnet group

```json
          {
            "title": "Modify replication subnet group",
            "documentation": "Modifies the settings for the specified replication subnet group.",
            "input": {
              "ReplicationSubnetGroupIdentifier": "",
              "ReplicationSubnetGroupDescription": "",
              "SubnetIds": []
            },
            "output": {
              "ReplicationSubnetGroup": {}
            }
          }
```

### `ModifyReplicationTask`

- Modifies the specified replication task.<br>You can't modify the task endpoints. The task must be stopped before you can modify it.<br>For more information about DMS tasks, see [Working with Migration Tasks](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ModifyReplicationTask`
- CLI: `aws dms modify-replication-task`
- boto3: `modify_replication_task` (client `dms`)
- IAM actions: `dms:ModifyReplicationTask`, `iam:PassRole`

Request (`ModifyReplicationTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication task. |
| `ReplicationTaskIdentifier` | string | no |  | The replication task identifier.<br>Constraints:<br>- Must contain 1-255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `MigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | The migration type. Valid values: `full-load` \| `cdc` \| `full-load-and-cdc` |
| `TableMappings` | string | no |  | When using the CLI or boto3, provide the path of the JSON file that contains the table mappings. Precede the path with `file://`. For example, `--table-mappings file://mappingfile.json`. When working with the DMS API, provide the JSON as the parameter value. |
| `ReplicationTaskSettings` | string | no |  | JSON file that contains settings for the task, such as task metadata settings. |
| `CdcStartTime` | timestamp | no |  | Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition to specify when you want a CDC operation to start. Specifying both values results in an error.<br>Timestamp Example: --cdc-start-time “2018-03-08T12:12:12” |
| `CdcStartPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to start. Use either CdcStartPosition or CdcStartTime to specify when you want a CDC operation to start. Specifying both values results in an error.<br>The value can be in date, checkpoint, or LSN/SCN format.<br>Date Example: --cdc-start-position “2018-03-08T12:12:12”<br>Checkpoint Example: --cdc-start-position "checkpoint:V1#27#mysql-bin-changelog.157832:1975:-1:2002:677883278264080:mysql-bin-changelog.157832:1876#0#0#\*#0#93"<br>LSN Example: --cdc-start-position “mysql-bin-changelog.000024:373”<br>Note:<br>When you use this task setting with a source PostgreSQL database, a logical replication slot should already be created and associated with the source endpoint. You can verify this by setting the `slotName` extra connection attribute to the name of this logical replication slot. For more information, see [Extra Connection Attributes When Using PostgreSQL as a Source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.PostgreSQL.html#CHAP_Source.PostgreSQL.ConnectionAttrib). |
| `CdcStopPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or commit time.<br>Server time example: --cdc-stop-position “server_time:2018-02-09T12:12:12”<br>Commit time example: --cdc-stop-position “commit_time:2018-02-09T12:12:12“ |
| `TaskData` | string | no |  | Supplemental information that the task requires to migrate the data for certain source and target endpoints. For more information, see [Specifying Supplemental Data for Task Settings](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.TaskData.html) in the Database Migration Service User Guide. |

Response (`ModifyReplicationTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The replication task that was modified. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `MoveReplicationTask`

- Moves a replication task from its current replication instance to a different target replication instance using the specified parameters. The target replication instance must be created with the same or later DMS version as the current replication instance.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.MoveReplicationTask`
- CLI: `aws dms move-replication-task`
- boto3: `move_replication_task` (client `dms`)
- IAM actions: `dms:MoveReplicationTask`

Request (`MoveReplicationTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the task that you want to move. |
| `TargetReplicationInstanceArn` | string | yes |  | The ARN of the replication instance where you want to move the task to. |

Response (`MoveReplicationTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The replication task that was moved. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- End of support: the model description of the operation `DescribeRecommendationLimitations` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DescribeRecommendations` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dms/2016-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
