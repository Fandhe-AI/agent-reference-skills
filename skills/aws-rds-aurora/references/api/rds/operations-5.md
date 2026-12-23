---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service operations (rds) (part 5/9)

## Signature / Usage

Operations of `rds` (sdkId `RDS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeEvents`

- Returns events related to DB instances, DB clusters, DB parameter groups, DB security groups, DB snapshots, DB cluster snapshots, and RDS Proxies for the past 14 days. Events specific to a particular DB instance, DB cluster, DB parameter group, DB security group, DB snapshot, DB cluster snapshot group, or RDS Proxy can be obtained by providing the name as a parameter.<br>For more information on working with events, see [Monitoring Amazon RDS events](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/working-with-events.html) in the Amazon RDS User Guide and [Monitoring Amazon Aurora events](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/working-with-events.html) in the Amazon Aurora User Guide.<br>Note:<br>By default, RDS returns events that were generated in the past hour.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws rds describe-events`
- boto3: `describe_events` (client `rds`)
- IAM actions: `rds:DescribeEvents`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Events`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier of the event source for which events are returned. If not specified, then all sources are included in the response.<br>Constraints:<br>- If `SourceIdentifier` is supplied, `SourceType` must also be provided.<br>- If the source type is a DB instance, a `DBInstanceIdentifier` value must be supplied.<br>- If the source type is a DB cluster, a `DBClusterIdentifier` value must be supplied.<br>- If the source type is a DB parameter group, a `DBParameterGroupName` value must be supplied.<br>- If the source type is a DB security group, a `DBSecurityGroupName` value must be supplied.<br>- If the source type is a DB snapshot, a `DBSnapshotIdentifier` value must be supplied.<br>- If the source type is a DB cluster snapshot, a `DBClusterSnapshotIdentifier` value must be supplied.<br>- If the source type is an RDS Proxy, a `DBProxyName` value must be supplied.<br>- Can't end with a hyphen or contain two consecutive hyphens. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: 2009-07-08T18:00Z |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: 2009-07-08T18:00Z |
| `Duration` | integer | no |  | The number of minutes to retrieve events for.<br>Default: 60 |
| `EventCategories` | list<string> | no |  | A list of event categories that trigger notifications for a event notification subscription. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeEvents request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`EventsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous Events request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Events` | list<[Event](shapes-2.md#event)> |  | A list of `Event` instances. |

Example from the model (`smithy.api#examples` of `DescribeEvents`, lines 19624-19655 of the model file, verbatim): To describe events

```json
          {
            "title": "To describe events",
            "documentation": "The following retrieves details for the events that have occurred for the specified DB instance.",
            "input": {
              "SourceIdentifier": "test-instance",
              "SourceType": "db-instance"
            },
            "output": {
              "Events": [
                {
                  "SourceType": "db-instance",
                  "SourceIdentifier": "test-instance",
                  "EventCategories": [
                    "backup"
                  ],
                  "Message": "Backing up DB instance",
                  "Date": "2018-07-31T23:09:23.983Z",
                  "SourceArn": "arn:aws:rds:us-east-1:123456789012:db:test-instance"
                },
                {
                  "SourceType": "db-instance",
                  "SourceIdentifier": "test-instance",
                  "EventCategories": [
                    "backup"
                  ],
                  "Message": "Finished DB Instance backup",
                  "Date": "2018-07-31T23:15:13.049Z",
                  "SourceArn": "arn:aws:rds:us-east-1:123456789012:db:test-instance"
                }
              ]
            }
          }
```

### `DescribeExportTasks`

- Returns information about a snapshot or cluster export to Amazon S3. This API operation supports pagination.
- HTTP: `POST /` with `Action=DescribeExportTasks`
- CLI: `aws rds describe-export-tasks`
- boto3: `describe_export_tasks` (client `rds`)
- IAM actions: `rds:DescribeExportTasks`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ExportTasks`, pageSize `MaxRecords`

Request (`DescribeExportTasksMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportTaskIdentifier` | string | no |  | The identifier of the snapshot or cluster export task to be described. |
| `SourceArn` | string | no |  | The Amazon Resource Name (ARN) of the snapshot or cluster exported to Amazon S3. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | Filters specify one or more snapshot or cluster exports to describe. The filters are specified as name-value pairs that define what to include in the output. Filter names and values are case-sensitive.<br>Supported filters include the following:<br>- `export-task-identifier` - An identifier for the snapshot or cluster export task.<br>- `s3-bucket` - The Amazon S3 bucket the data is exported to.<br>- `source-arn` - The Amazon Resource Name (ARN) of the snapshot or cluster exported to Amazon S3.<br>- `status` - The status of the export task. Must be lowercase. Valid statuses are the following:<br>- `canceled`<br>- `canceling`<br>- `complete`<br>- `failed`<br>- `in_progress`<br>- `starting` |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeExportTasks` request. If you specify this parameter, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. |
| `MaxRecords` | integer | no | range 20..100 | The maximum number of records to include in the response. If more records exist than the specified value, a pagination token called a marker is included in the response. You can use the marker in a later `DescribeExportTasks` request to retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `SourceType` | [ExportSourceType](shapes-1.md#exportsourcetype) | no |  | The type of source for the export. |

Response (`ExportTasksMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | A pagination token that can be used in a later `DescribeExportTasks` request. A marker is used for pagination to identify the location to begin output for the next response of `DescribeExportTasks`. |
| `ExportTasks` | list<[ExportTask](shapes-1.md#exporttask)> |  | Information about an export of a snapshot or cluster to Amazon S3. |

Errors: [`ExportTaskNotFoundFault`](shapes-1.md#exporttasknotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeExportTasks`, lines 19744-19777 of the model file, verbatim): To describe snapshot export tasks

```json
          {
            "title": "To describe snapshot export tasks",
            "documentation": "The following example returns information about snapshot exports to Amazon S3.",
            "output": {
              "ExportTasks": [
                {
                  "ExportTaskIdentifier": "test-snapshot-export",
                  "SourceArn": "arn:aws:rds:us-west-2:123456789012:snapshot:test-snapshot",
                  "SnapshotTime": "2020-03-02T18:26:28.163Z",
                  "TaskStartTime": "2020-03-02T18:57:56.896Z",
                  "TaskEndTime": "2020-03-02T19:10:31.985Z",
                  "S3Bucket": "mybucket",
                  "S3Prefix": "",
                  "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/ExportRole",
                  "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/abcd0000-7fca-4128-82f2-aabbccddeeff",
                  "Status": "COMPLETE",
                  "PercentProgress": 100,
                  "TotalExtractedDataInGB": 0
                },
                {
                  "ExportTaskIdentifier": "my-s3-export",
                  "SourceArn": "arn:aws:rds:us-west-2:123456789012:snapshot:db5-snapshot-test",
                  "SnapshotTime": "2020-03-27T20:48:42.023Z",
                  "S3Bucket": "mybucket",
                  "S3Prefix": "",
                  "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/ExportRole",
                  "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/abcd0000-7fca-4128-82f2-aabbccddeeff",
                  "Status": "STARTING",
                  "PercentProgress": 0,
                  "TotalExtractedDataInGB": 0
                }
              ]
            }
          }
```

### `DescribeGlobalClusters`

- Returns information about Aurora global database clusters. This API supports pagination.<br>For more information on Amazon Aurora, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>Note:<br>This action only applies to Aurora DB clusters.
- HTTP: `POST /` with `Action=DescribeGlobalClusters`
- CLI: `aws rds describe-global-clusters`
- boto3: `describe_global_clusters` (client `rds`)
- IAM actions: `rds:DescribeGlobalClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `GlobalClusters`, pageSize `MaxRecords`

Request (`DescribeGlobalClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | no | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The user-supplied DB cluster identifier. If this parameter is specified, information from only the specific DB cluster is returned. This parameter isn't case-sensitive.<br>Constraints:<br>- If supplied, must match an existing DBClusterIdentifier. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more global database clusters to describe. This parameter is case-sensitive.<br>Currently, the only supported filter is `region`.<br>If used, the request returns information about any global cluster with at least one member (primary or secondary) in the specified Amazon Web Services Regions. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeGlobalClusters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`GlobalClustersMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeGlobalClusters` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `GlobalClusters` | list<[GlobalCluster](shapes-3.md#globalcluster)> |  | The list of global clusters returned by this request. |

Errors: [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeGlobalClusters`, lines 19847-19865 of the model file, verbatim): To describe global DB clusters

```json
          {
            "title": "To describe global DB clusters",
            "documentation": "The following example lists Aurora global DB clusters in the current AWS Region.",
            "output": {
              "GlobalClusters": [
                {
                  "GlobalClusterIdentifier": "myglobalcluster",
                  "GlobalClusterResourceId": "cluster-f5982077e3b5aabb",
                  "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:myglobalcluster",
                  "Status": "available",
                  "Engine": "aurora-mysql",
                  "EngineVersion": "5.7.mysql_aurora.2.07.2",
                  "StorageEncrypted": false,
                  "DeletionProtection": false,
                  "GlobalClusterMembers": []
                }
              ]
            }
          }
```

### `DescribeIntegrations`

- Describe one or more zero-ETL integrations with Amazon Redshift.
- HTTP: `POST /` with `Action=DescribeIntegrations`
- CLI: `aws rds describe-integrations`
- boto3: `describe_integrations` (client `rds`)
- IAM actions: `rds:DescribeIntegrations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Integrations`, pageSize `MaxRecords`

Request (`DescribeIntegrationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | no | length 1..255; pattern `^[a-zA-Z0-9_:\-\/]+$` | The unique identifier of the integration. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more resources to return. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no | length 1..340 | An optional pagination token provided by a previous `DescribeIntegrations` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeIntegrationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 1..340 | A pagination token that can be used in a later `DescribeIntegrations` request. |
| `Integrations` | list<[Integration](shapes-3.md#integration)> |  | A list of integrations. |

Errors: [`IntegrationNotFoundFault`](shapes-2.md#integrationnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeIntegrations`, lines 19923-19943 of the model file, verbatim): To describe a zero-ETL integration

```json
          {
            "title": "To describe a zero-ETL integration",
            "documentation": "The following example retrieves information about a zero-ETL integration with Amazon Redshift.",
            "input": {
              "IntegrationIdentifier": "5b9f3d79-7392-4a3e-896c-58eaa1b53231"
            },
            "output": {
              "Integrations": [
                {
                  "IntegrationName": "my-integration",
                  "IntegrationArn": "arn:aws:rds:us-east-1:123456789012:integration:5b9f3d79-7392-4a3e-896c-58eaa1b53231",
                  "SourceArn": "arn:aws:rds:us-east-1:123456789012:cluster:my-cluster",
                  "TargetArn": "arn:aws:redshift-serverless:us-east-1:123456789012:namespace/62c70612-0302-4db7-8414-b5e3e049f0d8",
                  "Tags": [],
                  "CreateTime": "2023-12-28T17:20:20.629Z",
                  "KMSKeyId": "arn:aws:kms:us-east-1:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa",
                  "Status": "active"
                }
              ]
            }
          }
```

### `DescribeOptionGroupOptions`

- Describes all available options for the specified engine.
- HTTP: `POST /` with `Action=DescribeOptionGroupOptions`
- CLI: `aws rds describe-option-group-options`
- boto3: `describe_option_group_options` (client `rds`)
- IAM actions: `rds:DescribeOptionGroupOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OptionGroupOptions`, pageSize `MaxRecords`

Request (`DescribeOptionGroupOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineName` | string | yes |  | The name of the engine to describe options for.<br>Valid Values:<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `MajorEngineVersion` | string | no |  | If specified, filters the results to include only options for the specified major engine version. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`OptionGroupOptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptionGroupOptions` | list<[OptionGroupOption](shapes-2.md#optiongroupoption)> |  |  |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Example from the model (`smithy.api#examples` of `DescribeOptionGroupOptions`, lines 20016-20059 of the model file, verbatim): To describe all available options

```json
          {
            "title": "To describe all available options",
            "documentation": "The following example lists the options for an RDS for MySQL version 8.0 DB instance.",
            "input": {
              "EngineName": "mysql",
              "MajorEngineVersion": "8.0"
            },
            "output": {
              "OptionGroupOptions": [
                {
                  "Name": "MARIADB_AUDIT_PLUGIN",
                  "Description": "MariaDB Audit Plugin",
                  "EngineName": "mysql",
                  "MajorEngineVersion": "8.0",
                  "MinimumRequiredMinorEngineVersion": "25",
                  "PortRequired": false,
                  "OptionsDependedOn": [],
                  "OptionsConflictsWith": [],
                  "Persistent": false,
                  "Permanent": false,
                  "RequiresAutoMinorEngineVersionUpgrade": false,
                  "VpcOnly": false,
                  "OptionGroupOptionSettings": [
                    {
                      "SettingName": "SERVER_AUDIT_INCL_USERS",
                      "SettingDescription": "Include specified users",
                      "ApplyType": "DYNAMIC",
                      "IsModifiable": true,
                      "IsRequired": false,
                      "MinimumEngineVersionPerAllowedValue": []
                    },
                    {
                      "SettingName": "SERVER_AUDIT_EXCL_USERS",
                      "SettingDescription": "Exclude specified users",
                      "ApplyType": "DYNAMIC",
                      "IsModifiable": true,
                      "IsRequired": false,
                      "MinimumEngineVersionPerAllowedValue": []
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeOptionGroups`

- Describes the available option groups.
- HTTP: `POST /` with `Action=DescribeOptionGroups`
- CLI: `aws rds describe-option-groups`
- boto3: `describe_option_groups` (client `rds`)
- IAM actions: `rds:DescribeOptionGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OptionGroupsList`, pageSize `MaxRecords`

Request (`DescribeOptionGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | no |  | The name of the option group to describe. Can't be supplied together with EngineName or MajorEngineVersion. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeOptionGroups request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `EngineName` | string | no |  | A filter to only include option groups associated with this database engine.<br>Valid Values:<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `MajorEngineVersion` | string | no |  | Filters the list of option groups to only include groups associated with a specific database engine version. If specified, then EngineName must also be specified. |

Response (`OptionGroups`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptionGroupsList` | list<[OptionGroup](shapes-3.md#optiongroup)> |  | List of option groups. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`OptionGroupNotFoundFault`](shapes-2.md#optiongroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeOptionGroups`, lines 20126-20146 of the model file, verbatim): To describe the available option groups

```json
          {
            "title": "To describe the available option groups",
            "documentation": "The following example lists the options groups for an Oracle Database 19c instance.",
            "input": {
              "EngineName": "oracle-ee",
              "MajorEngineVersion": "19"
            },
            "output": {
              "OptionGroupsList": [
                {
                  "OptionGroupName": "default:oracle-ee-19",
                  "OptionGroupDescription": "Default option group for oracle-ee 19",
                  "EngineName": "oracle-ee",
                  "MajorEngineVersion": "19",
                  "Options": [],
                  "AllowsVpcAndNonVpcInstanceMemberships": true,
                  "OptionGroupArn": "arn:aws:rds:us-west-1:111122223333:og:default:oracle-ee-19"
                }
              ]
            }
          }
```

### `DescribeOrderableDBInstanceOptions`

- Describes the orderable DB instance options for a specified DB engine.
- HTTP: `POST /` with `Action=DescribeOrderableDBInstanceOptions`
- CLI: `aws rds describe-orderable-db-instance-options`
- boto3: `describe_orderable_db_instance_options` (client `rds`)
- IAM actions: `rds:DescribeOrderableDBInstanceOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OrderableDBInstanceOptions`, pageSize `MaxRecords`

Request (`DescribeOrderableDBInstanceOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | yes |  | The name of the database engine to describe DB instance options for.<br>Valid Values:<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `custom-oracle-ee`<br>- `custom-oracle-ee-cdb`<br>- `custom-oracle-se2`<br>- `custom-oracle-se2-cdb`<br>- `db2-ae`<br>- `db2-ce`<br>- `db2-se`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-ee-cdb`<br>- `oracle-se2`<br>- `oracle-se2-cdb`<br>- `postgres`<br>- `sqlserver-ee`<br>- `sqlserver-se`<br>- `sqlserver-ex`<br>- `sqlserver-web` |
| `EngineVersion` | string | no |  | A filter to include only the available options for the specified engine version. |
| `DBInstanceClass` | string | no |  | A filter to include only the available options for the specified DB instance class. |
| `LicenseModel` | string | no |  | A filter to include only the available options for the specified license model.<br>RDS Custom supports only the BYOL licensing model. |
| `AvailabilityZoneGroup` | string | no |  | The Availability Zone group associated with a Local Zone. Specify this parameter to retrieve available options for the Local Zones in the group.<br>Omit this parameter to show the available options in the specified Amazon Web Services Region.<br>This setting doesn't apply to RDS Custom DB instances. |
| `Vpc` | boolean | no |  | Specifies whether to show only VPC or non-VPC offerings. RDS Custom supports only VPC offerings.<br>RDS Custom supports only VPC offerings. If you describe non-VPC offerings for RDS Custom, the output shows VPC offerings. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 1000. |
| `Marker` | string | no |  | An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`OrderableDBInstanceOptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrderableDBInstanceOptions` | list<[OrderableDBInstanceOption](shapes-2.md#orderabledbinstanceoption)> |  | An `OrderableDBInstanceOption` structure containing information about orderable options for the DB instance. |
| `Marker` | string |  | An optional pagination token provided by a previous OrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Example from the model (`smithy.api#examples` of `DescribeOrderableDBInstanceOptions`, lines 20212-20253 of the model file, verbatim): To describe orderable DB instance options

```json
          {
            "title": "To describe orderable DB instance options",
            "documentation": "The following example retrieves details about the orderable options for a DB instances running the MySQL DB engine.",
            "input": {
              "Engine": "mysql"
            },
            "output": {
              "OrderableDBInstanceOptions": [
                {
                  "Engine": "mysql",
                  "EngineVersion": "5.7.33",
                  "DBInstanceClass": "db.m4.10xlarge",
                  "LicenseModel": "general-public-license",
                  "AvailabilityZones": [
                    {
                      "Name": "us-east-1a"
                    },
                    {
                      "Name": "us-east-1b"
                    },
                    {
                      "Name": "us-east-1c"
                    },
                    {
                      "Name": "us-east-1d"
                    },
                    {
                      "Name": "us-east-1e"
                    },
                    {
                      "Name": "us-east-1f"
                    }
                  ],
                  "MultiAZCapable": true,
                  "ReadReplicaCapable": true,
                  "Vpc": true,
                  "SupportsStorageEncryption": true,
                  "StorageType": "gp2"
                }
              ]
            }
          }
```

### `DescribePendingMaintenanceActions`

- Returns a list of resources (for example, DB instances) that have at least one pending maintenance action.<br>This API follows an eventual consistency model. This means that the result of the `DescribePendingMaintenanceActions` command might not be immediately visible to all subsequent RDS commands. Keep this in mind when you use `DescribePendingMaintenanceActions` immediately after using a previous API command such as `ApplyPendingMaintenanceActions`.
- HTTP: `POST /` with `Action=DescribePendingMaintenanceActions`
- CLI: `aws rds describe-pending-maintenance-actions`
- boto3: `describe_pending_maintenance_actions` (client `rds`)
- IAM actions: `rds:DescribePendingMaintenanceActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PendingMaintenanceActions`, pageSize `MaxRecords`

Request (`DescribePendingMaintenanceActionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | no |  | The ARN of a resource to return pending maintenance actions for. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more resources to return pending maintenance actions for.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes pending maintenance actions for the DB clusters identified by these ARNs.<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance ARNs. The results list only includes pending maintenance actions for the DB instances identified by these ARNs. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribePendingMaintenanceActions` request. If this parameter is specified, the response includes only records beyond the marker, up to a number of records specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |

Response (`PendingMaintenanceActionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PendingMaintenanceActions` | list<[ResourcePendingMaintenanceActions](shapes-2.md#resourcependingmaintenanceactions)> |  | A list of the pending maintenance actions for the resource. |
| `Marker` | string |  | An optional pagination token provided by a previous `DescribePendingMaintenanceActions` request. If this parameter is specified, the response includes only records beyond the marker, up to a number of records specified by `MaxRecords`. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribePendingMaintenanceActions`, lines 20344-20360 of the model file, verbatim): To list resources with at least one pending maintenance action

```json
          {
            "title": "To list resources with at least one pending maintenance action",
            "documentation": "The following example lists the pending maintenace action for a DB instance.",
            "output": {
              "PendingMaintenanceActions": [
                {
                  "ResourceIdentifier": "arn:aws:rds:us-west-2:123456789012:cluster:global-db1-cl1",
                  "PendingMaintenanceActionDetails": [
                    {
                      "Action": "system-update",
                      "Description": "Upgrade to Aurora PostgreSQL 2.4.2"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeReservedDBInstances`

- Returns information about reserved DB instances for this account, or about a specified reserved DB instance.
- HTTP: `POST /` with `Action=DescribeReservedDBInstances`
- CLI: `aws rds describe-reserved-db-instances`
- boto3: `describe_reserved_db_instances` (client `rds`)
- IAM actions: `rds:DescribeReservedDBInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedDBInstances`, pageSize `MaxRecords`

Request (`DescribeReservedDBInstancesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedDBInstanceId` | string | no |  | The reserved DB instance identifier filter value. Specify this parameter to show only the reservation that matches the specified reservation ID. |
| `ReservedDBInstancesOfferingId` | string | no |  | The offering identifier filter value. Specify this parameter to show only purchased reservations matching the specified offering identifier. |
| `DBInstanceClass` | string | no |  | The DB instance class filter value. Specify this parameter to show only those reservations matching the specified DB instances class. |
| `Duration` | string | no |  | The duration filter value, specified in years or seconds. Specify this parameter to show only reservations for this duration.<br>Valid Values: `1 \| 3 \| 31536000 \| 94608000` |
| `ProductDescription` | string | no |  | The product description filter value. Specify this parameter to show only those reservations matching the specified product description. |
| `OfferingType` | string | no |  | The offering type filter value. Specify this parameter to show only the available offerings matching the specified offering type.<br>Valid Values: `"Partial Upfront" \| "All Upfront" \| "No Upfront"` |
| `MultiAZ` | boolean | no |  | Specifies whether to show only those reservations that support Multi-AZ. |
| `LeaseId` | string | no |  | The lease identifier filter value. Specify this parameter to show only the reservation that matches the specified lease ID.<br>Note:<br>Amazon Web Services Support might request the lease ID for an issue related to a reserved DB instance. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ReservedDBInstanceMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReservedDBInstances` | list<[ReservedDBInstance](shapes-2.md#reserveddbinstance)> |  | A list of reserved DB instances. |

Errors: [`ReservedDBInstanceNotFoundFault`](shapes-2.md#reserveddbinstancenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReservedDBInstances`, lines 20419-20449 of the model file, verbatim): To describe reserved DB instances

```json
          {
            "title": "To describe reserved DB instances",
            "documentation": "The following example retrieves details about any reserved DB instances in the current AWS account.",
            "output": {
              "ReservedDBInstances": [
                {
                  "ReservedDBInstanceId": "myreservedinstance",
                  "ReservedDBInstancesOfferingId": "12ab34cd-59af-4b2c-a660-1abcdef23456",
                  "DBInstanceClass": "db.t3.micro",
                  "StartTime": "2020-06-01T13:44:21.436Z",
                  "Duration": 31536000,
                  "FixedPrice": 0,
                  "UsagePrice": 0,
                  "CurrencyCode": "USD",
                  "DBInstanceCount": 1,
                  "ProductDescription": "sqlserver-ex(li)",
                  "OfferingType": "No Upfront",
                  "MultiAZ": false,
                  "State": "payment-pending",
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.014,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ReservedDBInstanceArn": "arn:aws:rds:us-west-2:123456789012:ri:myreservedinstance",
                  "LeaseId": "a1b2c3d4-6b69-4a59-be89-5e11aa446666"
                }
              ]
            }
          }
```

### `DescribeReservedDBInstancesOfferings`

- Lists available reserved DB instance offerings.
- HTTP: `POST /` with `Action=DescribeReservedDBInstancesOfferings`
- CLI: `aws rds describe-reserved-db-instances-offerings`
- boto3: `describe_reserved_db_instances_offerings` (client `rds`)
- IAM actions: `rds:DescribeReservedDBInstancesOfferings`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedDBInstancesOfferings`, pageSize `MaxRecords`

Request (`DescribeReservedDBInstancesOfferingsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedDBInstancesOfferingId` | string | no |  | The offering identifier filter value. Specify this parameter to show only the available offering that matches the specified reservation identifier.<br>Example: `438012d3-4052-4cc7-b2e3-8d3372e0e706` |
| `DBInstanceClass` | string | no |  | The DB instance class filter value. Specify this parameter to show only the available offerings matching the specified DB instance class. |
| `Duration` | string | no |  | Duration filter value, specified in years or seconds. Specify this parameter to show only reservations for this duration.<br>Valid Values: `1 \| 3 \| 31536000 \| 94608000` |
| `ProductDescription` | string | no |  | Product description filter value. Specify this parameter to show only the available offerings that contain the specified product description.<br>Note:<br>The results show offerings that partially match the filter value. |
| `OfferingType` | string | no |  | The offering type filter value. Specify this parameter to show only the available offerings matching the specified offering type.<br>Valid Values: `"Partial Upfront" \| "All Upfront" \| "No Upfront"` |
| `MultiAZ` | boolean | no |  | Specifies whether to show only those reservations that support Multi-AZ. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ReservedDBInstancesOfferingMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ReservedDBInstancesOfferings` | list<[ReservedDBInstancesOffering](shapes-2.md#reserveddbinstancesoffering)> |  | A list of reserved DB instance offerings. |

Errors: [`ReservedDBInstancesOfferingNotFoundFault`](shapes-2.md#reserveddbinstancesofferingnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReservedDBInstancesOfferings`, lines 20550-20577 of the model file, verbatim): To describe reserved DB instance offerings

```json
          {
            "title": "To describe reserved DB instance offerings",
            "documentation": "The following example retrieves details about reserved DB instance options for RDS for Oracle.",
            "input": {
              "ProductDescription": "oracle"
            },
            "output": {
              "ReservedDBInstancesOfferings": [
                {
                  "CurrencyCode": "USD",
                  "UsagePrice": 0,
                  "ProductDescription": "oracle-se2(li)",
                  "ReservedDBInstancesOfferingId": "005bdee3-9ef4-4182-aa0c-58ef7cb6c2f8",
                  "MultiAZ": true,
                  "DBInstanceClass": "db.m4.xlarge",
                  "OfferingType": "Partial Upfront",
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.594,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "FixedPrice": 4089,
                  "Duration": 31536000
                }
              ]
            }
          }
```

### `DescribeServerlessV2PlatformVersions`

- Describes the properties of specific platform versions for Aurora Serverless v2.
- HTTP: `POST /` with `Action=DescribeServerlessV2PlatformVersions`
- CLI: `aws rds describe-serverless-v2-platform-versions`
- boto3: `describe_serverless_v2_platform_versions` (client `rds`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ServerlessV2PlatformVersions`, pageSize `MaxRecords`

Request (`DescribeServerlessV2PlatformVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessV2PlatformVersion` | string | no |  | A specific platform version to return details for.<br>Example: `3` |
| `Engine` | string | no |  | The database engine to return platform version details for.<br>Valid Values:<br>- `aurora-mysql`<br>- `aurora-postgresql` |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |
| `DefaultOnly` | boolean | no |  | Specifies whether to return only the default platform versions for each engine. The default platform version is the version used for new DB clusters. |
| `IncludeAll` | boolean | no |  | Specifies whether to also include platform versions which are no longer in use. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more than the `MaxRecords` value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 20<br>Constraints: Minimum 1, maximum 200. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ServerlessV2PlatformVersionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ServerlessV2PlatformVersions` | list<[ServerlessV2PlatformVersionInfo](shapes-2.md#serverlessv2platformversioninfo)> |  | A list of `ServerlessV2PlatformVersionInfo` elements. |

Example from the model (`smithy.api#examples` of `DescribeServerlessV2PlatformVersions`, lines 20661-20715 of the model file, verbatim): To describe the serverless platform versions for the Aurora MySQL DB engine

```json
          {
            "title": "To describe the serverless platform versions for the Aurora MySQL DB engine",
            "documentation": "The following example displays details about each of the serverless platform versions for the specified DB engine.",
            "input": {
              "Engine": "aurora-mysql"
            },
            "output": {
              "ServerlessV2PlatformVersions": [
                {
                  "Engine": "aurora-mysql",
                  "IsDefault": true,
                  "ServerlessV2FeaturesSupport": {
                    "MaxCapacity": 256.0,
                    "MinCapacity": 0.0
                  },
                  "ServerlessV2PlatformVersion": "4",
                  "ServerlessV2PlatformVersionDescription": "Version 4 offering scaling up to 256 ACUs, and performance improvement up to 30% compared to version 3",
                  "Status": "enabled"
                },
                {
                  "Engine": "aurora-mysql",
                  "IsDefault": false,
                  "ServerlessV2FeaturesSupport": {
                    "MaxCapacity": 256.0,
                    "MinCapacity": 0.0
                  },
                  "ServerlessV2PlatformVersion": "3",
                  "ServerlessV2PlatformVersionDescription": "Version 3 offering scaling up to 256 ACUs, and performance improvement up to 30% compared to version 2",
                  "Status": "enabled"
                },
                {
                  "Engine": "aurora-mysql",
                  "IsDefault": false,
                  "ServerlessV2FeaturesSupport": {
                    "MaxCapacity": 256.0,
                    "MinCapacity": 0.0
                  },
                  "ServerlessV2PlatformVersion": "2",
                  "ServerlessV2PlatformVersionDescription": "Version 2 offering scaling up to 256 ACUs",
                  "Status": "enabled"
                },
                {
                  "Engine": "aurora-mysql",
                  "IsDefault": false,
                  "ServerlessV2FeaturesSupport": {
                    "MaxCapacity": 128.0,
                    "MinCapacity": 0.0
                  },
                  "ServerlessV2PlatformVersion": "1",
                  "ServerlessV2PlatformVersionDescription": "Version 1 offering scaling up to 128 ACUs",
                  "Status": "enabled"
                }
              ]
            }
          }
```

### `DescribeSourceRegions`

- Returns a list of the source Amazon Web Services Regions where the current Amazon Web Services Region can create a read replica, copy a DB snapshot from, or replicate automated backups from.<br>Use this operation to determine whether cross-Region features are supported between other Regions and your current Region. This operation supports pagination.<br>To return information about the Regions that are enabled for your account, or all Regions, use the EC2 operation `DescribeRegions`. For more information, see [DescribeRegions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeRegions.html) in the Amazon EC2 API Reference.
- HTTP: `POST /` with `Action=DescribeSourceRegions`
- CLI: `aws rds describe-source-regions`
- boto3: `describe_source_regions` (client `rds`)
- IAM actions: `rds:DescribeSourceRegions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `SourceRegions`, pageSize `MaxRecords`

Request (`DescribeSourceRegionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The source Amazon Web Services Region name. For example, `us-east-1`.<br>Constraints:<br>- Must specify a valid Amazon Web Services Region name. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so you can retrieve the remaining results.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeSourceRegions` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |

Response (`SourceRegionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `SourceRegions` | list<[SourceRegion](shapes-2.md#sourceregion)> |  | A list of `SourceRegion` instances that contains each source Amazon Web Services Region that the current Amazon Web Services Region can get a read replica or a DB snapshot from. |

Example from the model (`smithy.api#examples` of `DescribeSourceRegions`, lines 20787-20923 of the model file, verbatim): To describe source Regions

```json
          {
            "title": "To describe source Regions",
            "documentation": "The following example retrieves details about all source AWS Regions where the current AWS Region can create a read replica, copy a DB snapshot from, or replicate automated backups from. It also shows that automated backups can be replicated only from US West (Oregon) to the destination AWS Region, US East (N. Virginia).",
            "input": {
              "RegionName": "us-east-1"
            },
            "output": {
              "SourceRegions": [
                {
                  "RegionName": "af-south-1",
                  "Endpoint": "https://rds.af-south-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "ap-east-1",
                  "Endpoint": "https://rds.ap-east-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "ap-northeast-1",
                  "Endpoint": "https://rds.ap-northeast-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "ap-northeast-2",
                  "Endpoint": "https://rds.ap-northeast-2.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "ap-northeast-3",
                  "Endpoint": "https://rds.ap-northeast-3.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "ap-south-1",
                  "Endpoint": "https://rds.ap-south-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "ap-southeast-1",
                  "Endpoint": "https://rds.ap-southeast-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "ap-southeast-2",
                  "Endpoint": "https://rds.ap-southeast-2.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "ap-southeast-3",
                  "Endpoint": "https://rds.ap-southeast-3.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "ca-central-1",
                  "Endpoint": "https://rds.ca-central-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "eu-north-1",
                  "Endpoint": "https://rds.eu-north-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "eu-south-1",
                  "Endpoint": "https://rds.eu-south-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "eu-west-1",
                  "Endpoint": "https://rds.eu-west-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "eu-west-2",
                  "Endpoint": "https://rds.eu-west-2.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "eu-west-3",
                  "Endpoint": "https://rds.eu-west-3.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "me-central-1",
                  "Endpoint": "https://rds.me-central-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "me-south-1",
                  "Endpoint": "https://rds.me-south-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": false
                },
                {
                  "RegionName": "sa-east-1",
                  "Endpoint": "https://rds.sa-east-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "us-east-2",
                  "Endpoint": "https://rds.us-east-2.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "us-west-1",
                  "Endpoint": "https://rds.us-west-1.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                },
                {
                  "RegionName": "us-west-2",
                  "Endpoint": "https://rds.us-west-2.amazonaws.com",
                  "Status": "available",
                  "SupportsDBInstanceAutomatedBackupsReplication": true
                }
              ]
            }
          }
```

### `DescribeTenantDatabases`

- Describes the tenant databases in a DB instance that uses the multi-tenant configuration. Only RDS for Oracle CDB instances are supported.
- HTTP: `POST /` with `Action=DescribeTenantDatabases`
- CLI: `aws rds describe-tenant-databases`
- boto3: `describe_tenant_databases` (client `rds`)
- IAM actions: `rds:DescribeTenantDatabases`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TenantDatabases`, pageSize `MaxRecords`

Request (`DescribeTenantDatabasesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | no |  | The user-supplied DB instance identifier, which must match the identifier of an existing instance owned by the Amazon Web Services account. This parameter isn't case-sensitive. |
| `TenantDBName` | string | no |  | The user-supplied tenant database name, which must match the name of an existing tenant database on the specified DB instance owned by your Amazon Web Services account. This parameter isn’t case-sensitive. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | A filter that specifies one or more database tenants to describe.<br>Supported filters:<br>- `tenant-db-name` - Tenant database names. The results list only includes information about the tenant databases that match these tenant DB names.<br>- `tenant-database-resource-id` - Tenant database resource identifiers.<br>- `dbi-resource-id` - DB instance resource identifiers. The results list only includes information about the tenants contained within the DB instances identified by these resource identifiers. |
| `Marker` | string | no |  | An optional pagination token provided by a previous `DescribeTenantDatabases` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that you can retrieve the remaining results. |

Response (`TenantDatabasesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous `DescribeTenantDatabases` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `TenantDatabases` | list<[TenantDatabase](shapes-3.md#tenantdatabase)> |  | An array of the tenant databases requested by the `DescribeTenantDatabases` operation. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault)

### `DescribeValidDBInstanceModifications`

- You can call `DescribeValidDBInstanceModifications` to learn what modifications you can make to your DB instance. You can use this information when you call `ModifyDBInstance`.<br>This command doesn't apply to RDS Custom.
- HTTP: `POST /` with `Action=DescribeValidDBInstanceModifications`
- CLI: `aws rds describe-valid-db-instance-modifications`
- boto3: `describe_valid_db_instance_modifications` (client `rds`)
- IAM actions: `rds:DescribeValidDBInstanceModifications`

Request (`DescribeValidDBInstanceModificationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The customer identifier or the ARN of your DB instance. |

Response (`DescribeValidDBInstanceModificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ValidDBInstanceModificationsMessage` | [ValidDBInstanceModificationsMessage](shapes-3.md#validdbinstancemodificationsmessage) |  |  |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `DescribeValidDBInstanceModifications`, lines 21116-21143 of the model file, verbatim): To describe valid modifications for a DB instance

```json
          {
            "title": "To describe valid modifications for a DB instance",
            "documentation": "The following example retrieves details about the valid modifications for the specified DB instance.",
            "input": {
              "DBInstanceIdentifier": "database-test1"
            },
            "output": {
              "ValidDBInstanceModificationsMessage": {
                "Storage": [
                  {
                    "StorageType": "gp2",
                    "StorageSize": [
                      {
                        "From": 20,
                        "To": 20,
                        "Step": 1
                      },
                      {
                        "From": 22,
                        "To": 6144,
                        "Step": 1
                      }
                    ]
                  }
                ]
              }
            }
          }
```

### `DisableHttpEndpoint`

- Disables the HTTP endpoint for the specified DB cluster. Disabling this endpoint disables RDS Data API.<br>For more information, see [Using RDS Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the Amazon Aurora User Guide.<br>Note:<br>This operation applies only to Aurora Serverless v2 and provisioned DB clusters. To disable the HTTP endpoint for Aurora Serverless v1 DB clusters, use the `EnableHttpEndpoint` parameter of the `ModifyDBCluster` operation.
- HTTP: `POST /` with `Action=DisableHttpEndpoint`
- CLI: `aws rds disable-http-endpoint`
- boto3: `disable_http_endpoint` (client `rds`)
- IAM actions: `rds:DisableHttpEndpoint`

Request (`DisableHttpEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the DB cluster. |

Response (`DisableHttpEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string |  | The ARN of the DB cluster. |
| `HttpEndpointEnabled` | boolean |  | Indicates whether the HTTP endpoint is enabled or disabled for the DB cluster. |

Errors: [`InvalidResourceStateFault`](shapes-2.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DownloadDBLogFilePortion`

- Downloads all or a portion of the specified log file, up to 1 MB in size.<br>This command doesn't apply to RDS Custom.<br>Note:<br>This operation uses resources on database instances. Because of this, we recommend publishing database logs to CloudWatch and then using the GetLogEvents operation. For more information, see [GetLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogEvents.html) in the Amazon CloudWatch Logs API Reference.
- HTTP: `POST /` with `Action=DownloadDBLogFilePortion`
- CLI: `aws rds download-db-log-file-portion`
- boto3: `download_db_log_file_portion` (client `rds`)
- IAM actions: `rds:DownloadDBLogFilePortion`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `NumberOfLines`

Request (`DownloadDBLogFilePortionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBInstanceIdentifier` | string | yes |  | The customer-assigned name of the DB instance that contains the log files you want to list.<br>Constraints:<br>- Must match the identifier of an existing DBInstance. |
| `LogFileName` | string | yes |  | The name of the log file to be downloaded. |
| `Marker` | string | no |  | The pagination token provided in the previous request or "0". If the Marker parameter is specified the response includes only records beyond the marker until the end of the file or up to NumberOfLines. |
| `NumberOfLines` | integer | no |  | The number of lines to download. If the number of lines specified results in a file over 1 MB in size, the file is truncated at 1 MB in size.<br>If the NumberOfLines parameter is specified, then the block of lines returned can be from the beginning or the end of the log file, depending on the value of the Marker parameter.<br>- If neither Marker or NumberOfLines are specified, the entire log file is returned up to a maximum of 10000 lines, starting with the most recent log entries first.<br>- If NumberOfLines is specified and Marker isn't specified, then the most recent lines from the end of the log file are returned.<br>- If Marker is specified as "0", then the specified number of lines from the beginning of the log file are returned.<br>- You can download the log file in blocks of lines by specifying the size of the block using the NumberOfLines parameter, and by specifying a value of "0" for the Marker parameter in your first request. Include the Marker value returned in the response as the Marker value for the next request, continuing until the AdditionalDataPending response element returns false. |

Response (`DownloadDBLogFilePortionDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LogFileData` | string | sensitive | Entries from the specified log file. |
| `Marker` | string |  | A pagination token that can be used in a later `DownloadDBLogFilePortion` request. |
| `AdditionalDataPending` | boolean |  | A Boolean value that, if true, indicates there is more data to be downloaded. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBInstanceNotReadyFault`](shapes-1.md#dbinstancenotreadyfault), [`DBLogFileNotFoundFault`](shapes-1.md#dblogfilenotfoundfault)

Example from the model (`smithy.api#examples` of `DownloadDBLogFilePortion`, lines 21400-21408 of the model file, verbatim): To download a DB log file

```json
          {
            "title": "To download a DB log file",
            "documentation": "The following example downloads only the latest part of your log file.",
            "input": {
              "DBInstanceIdentifier": "test-instance",
              "LogFileName": "log.txt"
            },
            "output": {}
          }
```

### `EnableHttpEndpoint`

- Enables the HTTP endpoint for the DB cluster. By default, the HTTP endpoint isn't enabled.<br>When enabled, this endpoint provides a connectionless web service API (RDS Data API) for running SQL queries on the Aurora DB cluster. You can also query your database from inside the RDS console with the RDS query editor.<br>For more information, see [Using RDS Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the Amazon Aurora User Guide.<br>Note:<br>This operation applies only to Aurora Serverless v2 and provisioned DB clusters. To enable the HTTP endpoint for Aurora Serverless v1 DB clusters, use the `EnableHttpEndpoint` parameter of the `ModifyDBCluster` operation.
- HTTP: `POST /` with `Action=EnableHttpEndpoint`
- CLI: `aws rds enable-http-endpoint`
- boto3: `enable_http_endpoint` (client `rds`)
- IAM actions: `rds:EnableHttpEndpoint`

Request (`EnableHttpEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the DB cluster. |

Response (`EnableHttpEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string |  | The ARN of the DB cluster. |
| `HttpEndpointEnabled` | boolean |  | Indicates whether the HTTP endpoint is enabled or disabled for the DB cluster. |

Errors: [`InvalidResourceStateFault`](shapes-2.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `FailoverDBCluster`

- Forces a failover for a DB cluster.<br>For an Aurora DB cluster, failover for a DB cluster promotes one of the Aurora Replicas (read-only instances) in the DB cluster to be the primary DB instance (the cluster writer).<br>For a Multi-AZ DB cluster, after RDS terminates the primary DB instance, the internal monitoring system detects that the primary DB instance is unhealthy and promotes a readable standby (read-only instances) in the DB cluster to be the primary DB instance (the cluster writer). Failover times are typically less than 35 seconds.<br>An Amazon Aurora DB cluster automatically fails over to an Aurora Replica, if one exists, when the primary DB instance fails. A Multi-AZ DB cluster automatically fails over to a readable standby DB instance when the primary DB instance fails.<br>To simulate a failure of a primary instance for testing, you can force a failover. Because each instance in a DB cluster has its own endpoint address, make sure to clean up and re-establish any existing connections that use those endpoint addresses when the failover is complete.<br>For more information on Amazon Aurora DB clusters, see [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html) in the Amazon Aurora User Guide.<br>For more information on Multi-AZ DB clusters, see [Multi-AZ DB cluster deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=FailoverDBCluster`
- CLI: `aws rds failover-db-cluster`
- boto3: `failover_db_cluster` (client `rds`)
- IAM actions: `rds:FailoverDBCluster`

Request (`FailoverDBClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The identifier of the DB cluster to force a failover for. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DB cluster. |
| `TargetDBInstanceIdentifier` | string | no |  | The name of the DB instance to promote to the primary DB instance.<br>Specify the DB instance identifier for an Aurora Replica or a Multi-AZ readable standby in the DB cluster, for example `mydbcluster-replica1`.<br>This setting isn't supported for RDS for MySQL Multi-AZ DB clusters. |

Response (`FailoverDBClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCluster` | [DBCluster](shapes-3.md#dbcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault)

Example from the model (`smithy.api#examples` of `FailoverDBCluster`, lines 22184-22194 of the model file, verbatim): To perform a failover for a DB cluster

```json
          {
            "title": "To perform a failover for a DB cluster",
            "documentation": "This example performs a failover for the specified DB cluster to the specified DB instance.",
            "input": {
              "DBClusterIdentifier": "myaurorainstance-cluster",
              "TargetDBInstanceIdentifier": "myaurorareplica"
            },
            "output": {
              "DBCluster": {}
            }
          }
```

### `FailoverGlobalCluster`

- Promotes the specified secondary DB cluster to be the primary DB cluster in the global database cluster to fail over or switch over a global database. Switchover operations were previously called "managed planned failovers."<br>Note:<br>Although this operation can be used either to fail over or to switch over a global database cluster, its intended use is for global database failover. To switch over a global database cluster, we recommend that you use the SwitchoverGlobalCluster operation instead.<br>How you use this operation depends on whether you are failing over or switching over your global database cluster:<br>- Failing over - Specify the `AllowDataLoss` parameter and don't specify the `Switchover` parameter.<br>- Switching over - Specify the `Switchover` parameter or omit it, but don't specify the `AllowDataLoss` parameter.<br>About failing over and switching over<br>While failing over and switching over a global database cluster both change the primary DB cluster, you use these operations for different reasons:<br>- Failing over - Use this operation to respond to an unplanned event, such as a Regional disaster in the primary Region. Failing over can result in a loss of write transaction data that wasn't replicated to the chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a transactionally consistent state.<br>For more information about failing over an Amazon Aurora global database, see [Performing managed failovers for Aurora global databases](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html#aurora-global-database-failover.managed-unplanned) in the Amazon Aurora User Guide.<br>- Switching over - Use this operation on a healthy global database cluster for planned events, such as Regional rotation or to fail back to the original primary DB cluster after a failover operation. With this operation, there is no data loss.<br>For more information about switching over an Amazon Aurora global database, see [Performing switchovers for Aurora global databases](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html#aurora-global-database-disaster-recovery.managed-failover) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=FailoverGlobalCluster`
- CLI: `aws rds failover-global-cluster`
- boto3: `failover_global_cluster` (client `rds`)
- IAM actions: `rds:FailoverGlobalCluster`

Request (`FailoverGlobalClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the global database cluster (Aurora global database) this operation should apply to. The identifier is the unique key assigned by the user when the Aurora global database is created. In other words, it's the name of the Aurora global database.<br>Constraints:<br>- Must match the identifier of an existing global database cluster. |
| `TargetDbClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The identifier of the secondary Aurora DB cluster that you want to promote to the primary for the global database cluster. Use the Amazon Resource Name (ARN) for the identifier so that Aurora can locate the cluster in its Amazon Web Services Region. |
| `AllowDataLoss` | boolean | no |  | Specifies whether to allow data loss for this global database cluster operation. Allowing data loss triggers a global failover operation.<br>If you don't specify `AllowDataLoss`, the global database cluster operation defaults to a switchover.<br>Constraints:<br>- Can't be specified together with the `Switchover` parameter. |
| `Switchover` | boolean | no |  | Specifies whether to switch over this global database cluster.<br>Constraints:<br>- Can't be specified together with the `AllowDataLoss` parameter. |

Response (`FailoverGlobalClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalCluster` | [GlobalCluster](shapes-3.md#globalcluster) |  |  |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`GlobalClusterNotFoundFault`](shapes-2.md#globalclusternotfoundfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault), [`InvalidGlobalClusterStateFault`](shapes-2.md#invalidglobalclusterstatefault)

### `ListTagsForResource`

- Lists all tags on an Amazon RDS resource.<br>For an overview on tagging an Amazon RDS resource, see [Tagging Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) in the Amazon RDS User Guide or [Tagging Amazon Aurora and Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=ListTagsForResource`
- CLI: `aws rds list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `rds`)
- IAM actions: `rds:ListTagsForResource`

Request (`ListTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon RDS resource with tags to be listed. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an ARN for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing) in the Amazon RDS User Guide. |
| `Filters` | list<[Filter](shapes-2.md#filter)> | no |  | This parameter isn't currently supported. |

Response (`TagListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-3.md#tag)> |  | List of tags returned by the `ListTagsForResource` operation. |

Errors: [`BlueGreenDeploymentNotFoundFault`](shapes-1.md#bluegreendeploymentnotfoundfault), [`BranchNotFoundFault`](shapes-3.md#branchnotfoundfault), [`DataGroupNotFoundFault`](shapes-3.md#datagroupnotfoundfault), [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`DBClusterGroupAutomatedBackupNotFoundFault`](shapes-3.md#dbclustergroupautomatedbackupnotfoundfault), [`DBClusterGroupNotFoundFault`](shapes-3.md#dbclustergroupnotfoundfault), [`DBClusterGroupSnapshotNotFoundFault`](shapes-3.md#dbclustergroupsnapshotnotfoundfault), [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`DBProxyEndpointNotFoundFault`](shapes-1.md#dbproxyendpointnotfoundfault), [`DBProxyNotFoundFault`](shapes-1.md#dbproxynotfoundfault), [`DBProxyTargetGroupNotFoundFault`](shapes-1.md#dbproxytargetgroupnotfoundfault), [`DBShardGroupNotFoundFault`](shapes-1.md#dbshardgroupnotfoundfault), [`DBSnapshotNotFoundFault`](shapes-1.md#dbsnapshotnotfoundfault), [`DBSnapshotTenantDatabaseNotFoundFault`](shapes-1.md#dbsnapshottenantdatabasenotfoundfault), [`IntegrationNotFoundFault`](shapes-2.md#integrationnotfoundfault), [`TenantDatabaseNotFoundFault`](shapes-3.md#tenantdatabasenotfoundfault)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 28034-28052 of the model file, verbatim): To list tags on an Amazon RDS resource

```json
          {
            "title": "To list tags on an Amazon RDS resource",
            "documentation": "The following example lists all tags on a DB instance.",
            "input": {
              "ResourceName": "arn:aws:rds:us-east-1:123456789012:db:orcl1"
            },
            "output": {
              "TagList": [
                {
                  "Key": "Environment",
                  "Value": "test"
                },
                {
                  "Key": "Name",
                  "Value": "MyDatabase"
                }
              ]
            }
          }
```

### `ModifyActivityStream`

- Changes the audit policy state of a database activity stream to either locked (default) or unlocked. A locked policy is read-only, whereas an unlocked policy is read/write. If your activity stream is started and locked, you can unlock it, customize your audit policy, and then lock your activity stream. Restarting the activity stream isn't required. For more information, see [Modifying a database activity stream](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/DBActivityStreams.Modifying.html) in the Amazon RDS User Guide.<br>This operation is supported for RDS for Oracle and Microsoft SQL Server.
- HTTP: `POST /` with `Action=ModifyActivityStream`
- CLI: `aws rds modify-activity-stream`
- boto3: `modify_activity_stream` (client `rds`)
- IAM actions: `rds:ModifyActivityStream`

Request (`ModifyActivityStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the RDS for Oracle or Microsoft SQL Server DB instance. For example, `arn:aws:rds:us-east-1:12345667890:db:my-orcl-db`. |
| `AuditPolicyState` | [AuditPolicyState](shapes-1.md#auditpolicystate) | no |  | The audit policy state. When a policy is unlocked, it is read/write. When it is locked, it is read-only. You can edit your audit policy only when the activity stream is unlocked or stopped. |

Response (`ModifyActivityStreamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KmsKeyId` | string |  | The Amazon Web Services KMS key identifier for encryption of messages in the database activity stream. |
| `KinesisStreamName` | string |  | The name of the Amazon Kinesis data stream to be used for the database activity stream. |
| `Status` | [ActivityStreamStatus](shapes-1.md#activitystreamstatus) |  | The status of the modification to the database activity stream. |
| `Mode` | [ActivityStreamMode](shapes-1.md#activitystreammode) |  | The mode of the database activity stream. |
| `EngineNativeAuditFieldsIncluded` | boolean |  | Indicates whether engine-native audit fields are included in the database activity stream. |
| `PolicyStatus` | [ActivityStreamPolicyStatus](shapes-1.md#activitystreampolicystatus) |  | The status of the modification to the policy state of the database activity stream. |

Errors: [`DBInstanceNotFoundFault`](shapes-1.md#dbinstancenotfoundfault), [`InvalidDBInstanceStateFault`](shapes-2.md#invaliddbinstancestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `ModifyCertificates`

- Override the system-default Secure Sockets Layer/Transport Layer Security (SSL/TLS) certificate for Amazon RDS for new DB instances, or remove the override.<br>By using this operation, you can specify an RDS-approved SSL/TLS certificate for new DB instances that is different from the default certificate provided by RDS. You can also use this operation to remove the override, so that new DB instances use the default certificate provided by RDS.<br>You might need to override the default certificate in the following situations:<br>- You already migrated your applications to support the latest certificate authority (CA) certificate, but the new CA certificate is not yet the RDS default CA certificate for the specified Amazon Web Services Region.<br>- RDS has already moved to a new default CA certificate for the specified Amazon Web Services Region, but you are still in the process of supporting the new CA certificate. In this case, you temporarily need additional time to finish your application changes.<br>For more information about rotating your SSL/TLS certificate for RDS DB engines, see [Rotating Your SSL/TLS Certificate](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL-certificate-rotation.html) in the Amazon RDS User Guide.<br>For more information about rotating your SSL/TLS certificate for Aurora DB engines, see [Rotating Your SSL/TLS Certificate](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL-certificate-rotation.html) in the Amazon Aurora User Guide.
- HTTP: `POST /` with `Action=ModifyCertificates`
- CLI: `aws rds modify-certificates`
- boto3: `modify_certificates` (client `rds`)
- IAM actions: `rds:ModifyCertificates`

Request (`ModifyCertificatesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | no |  | The new default certificate identifier to override the current one with.<br>To determine the valid values, use the `describe-certificates` CLI command or the `DescribeCertificates` API operation. |
| `RemoveCustomerOverride` | boolean | no |  | Specifies whether to remove the override for the default certificate. If the override is removed, the default certificate is the system default. |

Response (`ModifyCertificatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [Certificate](shapes-1.md#certificate) |  |  |

Errors: [`CertificateNotFoundFault`](shapes-1.md#certificatenotfoundfault)

Example from the model (`smithy.api#examples` of `ModifyCertificates`, lines 24276-24294 of the model file, verbatim): To temporarily override the system-default SSL/TLS certificate for new DB instances

```json
          {
            "title": "To temporarily override the system-default SSL/TLS certificate for new DB instances",
            "documentation": "The following example temporarily overrides the system-default SSL/TLS certificate for new DB instances.",
            "input": {
              "CertificateIdentifier": "rds-ca-2019"
            },
            "output": {
              "Certificate": {
                "CertificateIdentifier": "rds-ca-2019",
                "CertificateType": "CA",
                "Thumbprint": "EXAMPLE123456789012",
                "ValidFrom": "2019-09-19T18:16:53Z",
                "ValidTill": "2024-08-22T17:08:50Z",
                "CertificateArn": "arn:aws:rds:us-east-1::cert:rds-ca-2019",
                "CustomerOverride": true,
                "CustomerOverrideValidTill": "2024-08-22T17:08:50Z"
              }
            }
          }
```

### `ModifyCurrentDBClusterCapacity`

- Set the capacity of an Aurora Serverless v1 DB cluster to a specific value.<br>Aurora Serverless v1 scales seamlessly based on the workload on the DB cluster. In some cases, the capacity might not scale fast enough to meet a sudden change in workload, such as a large number of new transactions. Call `ModifyCurrentDBClusterCapacity` to set the capacity explicitly.<br>After this call sets the DB cluster capacity, Aurora Serverless v1 can automatically scale the DB cluster based on the cooldown period for scaling up and the cooldown period for scaling down.<br>For more information about Aurora Serverless v1, see [Using Amazon Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.html) in the Amazon Aurora User Guide.<br>Important:<br>If you call `ModifyCurrentDBClusterCapacity` with the default `TimeoutAction`, connections that prevent Aurora Serverless v1 from finding a scaling point might be dropped. For more information about scaling points, see [Autoscaling for Aurora Serverless v1](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless.how-it-works.html#aurora-serverless.how-it-works.auto-scaling) in the Amazon Aurora User Guide.<br>Note:<br>This operation only applies to Aurora Serverless v1 DB clusters.
- HTTP: `POST /` with `Action=ModifyCurrentDBClusterCapacity`
- CLI: `aws rds modify-current-db-cluster-capacity`
- boto3: `modify_current_db_cluster_capacity` (client `rds`)
- IAM actions: `rds:ModifyCurrentDBClusterCapacity`

Request (`ModifyCurrentDBClusterCapacityMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBClusterIdentifier` | string | yes |  | The DB cluster identifier for the cluster being modified. This parameter isn't case-sensitive.<br>Constraints:<br>- Must match the identifier of an existing DB cluster. |
| `Capacity` | integer | no |  | The DB cluster capacity.<br>When you change the capacity of a paused Aurora Serverless v1 DB cluster, it automatically resumes.<br>Constraints:<br>- For Aurora MySQL, valid capacity values are `1`, `2`, `4`, `8`, `16`, `32`, `64`, `128`, and `256`.<br>- For Aurora PostgreSQL, valid capacity values are `2`, `4`, `8`, `16`, `32`, `64`, `192`, and `384`. |
| `SecondsBeforeTimeout` | integer | no |  | The amount of time, in seconds, that Aurora Serverless v1 tries to find a scaling point to perform seamless scaling before enforcing the timeout action. The default is 300.<br>Specify a value between 10 and 600 seconds. |
| `TimeoutAction` | string | no |  | The action to take when the timeout is reached, either `ForceApplyCapacityChange` or `RollbackCapacityChange`.<br>`ForceApplyCapacityChange`, the default, sets the capacity to the specified value as soon as possible.<br>`RollbackCapacityChange` ignores the capacity change if a scaling point isn't found in the timeout period. |

Response (`DBClusterCapacityInfo`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBClusterIdentifier` | string |  | A user-supplied DB cluster identifier. This identifier is the unique key that identifies a DB cluster. |
| `PendingCapacity` | integer |  | A value that specifies the capacity that the DB cluster scales to next. |
| `CurrentCapacity` | integer |  | The current capacity of the DB cluster. |
| `SecondsBeforeTimeout` | integer |  | The number of seconds before a call to `ModifyCurrentDBClusterCapacity` times out. |
| `TimeoutAction` | string |  | The timeout action of a call to `ModifyCurrentDBClusterCapacity`, either `ForceApplyCapacityChange` or `RollbackCapacityChange`. |

Errors: [`DBClusterNotFoundFault`](shapes-1.md#dbclusternotfoundfault), [`InvalidDBClusterCapacityFault`](shapes-2.md#invaliddbclustercapacityfault), [`InvalidDBClusterStateFault`](shapes-2.md#invaliddbclusterstatefault)

Example from the model (`smithy.api#examples` of `ModifyCurrentDBClusterCapacity`, lines 24351-24365 of the model file, verbatim): To scale the capacity of an Aurora Serverless DB cluster

```json
          {
            "title": "To scale the capacity of an Aurora Serverless DB cluster",
            "documentation": "The following example scales the capacity of an Aurora Serverless DB cluster to 8.",
            "input": {
              "DBClusterIdentifier": "mydbcluster",
              "Capacity": 8
            },
            "output": {
              "DBClusterIdentifier": "mydbcluster",
              "PendingCapacity": 8,
              "CurrentCapacity": 1,
              "SecondsBeforeTimeout": 300,
              "TimeoutAction": "ForceApplyCapacityChange"
            }
          }
```

### `ModifyCustomDBEngineVersion`

- Modifies the status of a custom engine version (CEV). You can find CEVs to modify by calling `DescribeDBEngineVersions`.<br>Note:<br>The MediaImport service that imports files from Amazon S3 to create CEVs isn't integrated with Amazon Web Services CloudTrail. If you turn on data logging for Amazon RDS in CloudTrail, calls to the `ModifyCustomDbEngineVersion` event aren't logged. However, you might see calls from the API gateway that accesses your Amazon S3 bucket. These calls originate from the MediaImport service for the `ModifyCustomDbEngineVersion` event.<br>For more information, see [Modifying CEV status](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.html#custom-cev.modify) in the Amazon RDS User Guide.
- HTTP: `POST /` with `Action=ModifyCustomDBEngineVersion`
- CLI: `aws rds modify-custom-db-engine-version`
- boto3: `modify_custom_db_engine_version` (client `rds`)
- IAM actions: `rds:ModifyCustomDBEngineVersion`

Request (`ModifyCustomDBEngineVersionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | yes | length 1..35; pattern `^[A-Za-z0-9-]{1,35}$` | The database engine.<br>RDS Custom for Oracle supports the following values:<br>- `custom-oracle-ee`<br>- `custom-oracle-ee-cdb`<br>- `custom-oracle-se2`<br>- `custom-oracle-se2-cdb`<br>RDS Custom for SQL Server supports the following values:<br>- `custom-sqlserver-ee`<br>- `custom-sqlserver-se`<br>- `custom-sqlserver-web`<br>- `custom-sqlserver-dev`<br>RDS for SQL Server supports the following values:<br>- `sqlserver-ee` (Bring Your Own Media)<br>- `sqlserver-se` (Bring Your Own Media)<br>- `sqlserver-dev-ee` |
| `EngineVersion` | string | yes | length 1..60; pattern `^[a-z0-9_.-]{1,60}$` | The custom engine version (CEV) that you want to modify. This option is required for RDS Custom for Oracle, but optional for Amazon RDS. The combination of `Engine` and `EngineVersion` is unique per customer per Amazon Web Services Region. |
| `Description` | string | no | length 1..1000; pattern `.*` | An optional description of your CEV. |
| `Status` | [CustomEngineVersionStatus](shapes-1.md#customengineversionstatus) | no |  | The availability status to be assigned to the CEV. Valid values are as follows:<br>available<br>You can use this CEV to create a new RDS Custom DB instance.<br>inactive<br>You can create a new RDS Custom instance by restoring a DB snapshot with this CEV. You can't patch or create new instances with this CEV.<br>You can change any status to any status. A typical reason to change status is to prevent the accidental use of a CEV, or to make a deprecated CEV eligible for use again. For example, you might change the status of your CEV from `available` to `inactive`, and from `inactive` back to `available`. To change the availability status of the CEV, it must not currently be in use by an RDS Custom instance, snapshot, or automated backup. |

Response (`DBEngineVersion`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Engine` | string |  | The name of the database engine. |
| `MajorEngineVersion` | string |  | The major engine version of the CEV. |
| `EngineVersion` | string |  | The version number of the database engine. |
| `DatabaseInstallationFilesS3BucketName` | string |  | The name of the Amazon S3 bucket that contains your database installation files. |
| `DatabaseInstallationFilesS3Prefix` | string |  | The Amazon S3 directory that contains the database installation files. If not specified, then no prefix is assumed. |
| `DatabaseInstallationFiles` | list<string> |  | The database installation files (ISO and EXE) that were uploaded to Amazon S3 and used to import the database engine version to Amazon RDS. Returned for RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`) created from customer-supplied installation media. |
| `CustomDBEngineVersionManifest` | string | length 1..51000; pattern `^[\s\S]*$` | JSON string that lists the installation files and parameters that RDS Custom uses to create a custom engine version (CEV). RDS Custom applies the patches in the order in which they're listed in the manifest. You can set the Oracle home, Oracle base, and UNIX/Linux user and group using the installation parameters. For more information, see [JSON fields in the CEV manifest](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/custom-cev.preparing.html#custom-cev.preparing.manifest.fields) in the Amazon RDS User Guide. |
| `DBParameterGroupFamily` | string |  | The name of the DB parameter group family for the database engine. |
| `DBEngineDescription` | string |  | The description of the database engine. |
| `DBEngineVersionArn` | string |  | The ARN of the custom engine version. |
| `DBEngineVersionDescription` | string |  | The description of the database engine version. |
| `DefaultCharacterSet` | [CharacterSet](shapes-1.md#characterset) |  | The default character set for new instances of this engine version, if the `CharacterSetName` parameter of the CreateDBInstance API isn't specified. |
| `FailureReason` | string |  | The reason that the custom engine version creation failed with an `incompatible-installation-media` status. Applicable to RDS for SQL Server engine versions (`sqlserver-ee`, `sqlserver-se`, and `sqlserver-dev-ee`). |
| `Image` | [CustomDBEngineVersionAMI](shapes-1.md#customdbengineversionami) |  | The EC2 image |
| `DBEngineMediaType` | string |  | The source of the installation media for this engine version. A value of `Customer Provided` indicates that the engine version was created from customer-supplied installation media using `CreateCustomDBEngineVersion`. Applicable to RDS Custom for SQL Server and to RDS for SQL Server engine versions (`sqlserver-ee` and `sqlserver-se` with the `bring-your-own-media` license model, and `sqlserver-dev-ee`). |
| `KMSKeyId` | string |  | The Amazon Web Services KMS key identifier for an encrypted CEV. This parameter is required for RDS Custom, but optional for Amazon RDS. |
| `CreateTime` | timestamp |  | The creation time of the DB engine version. |
| `SupportedCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> |  | A list of the character sets supported by this engine for the `CharacterSetName` parameter of the `CreateDBInstance` operation. |
| `SupportedNcharCharacterSets` | list<[CharacterSet](shapes-1.md#characterset)> |  | A list of the character sets supported by the Oracle DB engine for the `NcharCharacterSetName` parameter of the `CreateDBInstance` operation. |
| `ValidUpgradeTarget` | list<[UpgradeTarget](shapes-3.md#upgradetarget)> |  | A list of engine versions that this database engine version can be upgraded to. |
| `SupportedTimezones` | list<[Timezone](shapes-3.md#timezone)> |  | A list of the time zones supported by this engine for the `Timezone` parameter of the `CreateDBInstance` action. |
| `ExportableLogTypes` | list<string> |  | The types of logs that the database engine has available for export to CloudWatch Logs. |
| `SupportsLogExportsToCloudwatchLogs` | boolean |  | Indicates whether the engine version supports exporting the log types specified by ExportableLogTypes to CloudWatch Logs. |
| `SupportsReadReplica` | boolean |  | Indicates whether the database engine version supports read replicas. |
| `SupportedEngineModes` | list<string> |  | A list of the supported DB engine modes. |
| `SupportedFeatureNames` | list<string> |  | A list of features supported by the DB engine.<br>The supported features vary by DB engine and DB engine version.<br>To determine the supported features for a specific DB engine and DB engine version using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine <engine_name> --engine-version <engine_version>`<br>For example, to determine the supported features for RDS for PostgreSQL version 13.3 using the CLI, use the following command:<br>`aws rds describe-db-engine-versions --engine postgres --engine-version 13.3`<br>The supported features are listed under `SupportedFeatureNames` in the output. |
| `Status` | string |  | The status of the DB engine version, either `available` or `deprecated`. |
| `SupportsParallelQuery` | boolean |  | Indicates whether you can use Aurora parallel query with a specific DB engine version. |
| `SupportsGlobalDatabases` | boolean |  | Indicates whether you can use Aurora global databases with a specific DB engine version. |
| `TagList` | list<[Tag](shapes-3.md#tag)> |  |  |
| `SupportsBabelfish` | boolean |  | Indicates whether the engine version supports Babelfish for Aurora PostgreSQL. |
| `SupportsLimitlessDatabase` | boolean |  | Indicates whether the DB engine version supports Aurora Limitless Database. |
| `SupportsCertificateRotationWithoutRestart` | boolean |  | Indicates whether the engine version supports rotating the server certificate without rebooting the DB instance. |
| `SupportedCACertificateIdentifiers` | list<string> |  | A list of the supported CA certificate identifiers.<br>For more information, see [Using SSL/TLS to encrypt a connection to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html) in the Amazon RDS User Guide and [Using SSL/TLS to encrypt a connection to a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html) in the Amazon Aurora User Guide. |
| `SupportsLocalWriteForwarding` | boolean |  | Indicates whether the DB engine version supports forwarding write operations from reader DB instances to the writer DB instance in the DB cluster. By default, write operations aren't allowed on reader DB instances.<br>Valid for: Aurora DB clusters only |
| `SupportsIntegrations` | boolean |  | Indicates whether the DB engine version supports zero-ETL integrations with Amazon Redshift. |
| `ServerlessV2FeaturesSupport` | [ServerlessV2FeaturesSupport](shapes-2.md#serverlessv2featuressupport) |  | Specifies any Aurora Serverless v2 properties or limits that differ between Aurora engine versions. You can test the values of this attribute when deciding which Aurora version to use in a new or upgraded DB cluster. You can also retrieve the version of an existing DB cluster and check whether that version supports certain Aurora Serverless v2 features before you attempt to use those features. |

Errors: [`CustomDBEngineVersionNotFoundFault`](shapes-1.md#customdbengineversionnotfoundfault), [`InvalidCustomDBEngineVersionStateFault`](shapes-2.md#invalidcustomdbengineversionstatefault)

### `ModifyDBCapacityReservation`

- Modifies a DB capacity reservation. You can change the reserved capacity in each Availability Zone of the reservation, and you can change the end date of the reservation. You can't change the Availability Zones of an existing reservation.<br>The reservation must be in the `active` state. A future-dated reservation that hasn't started isn't modifiable, and neither is a reservation that Amazon RDS is already modifying.<br>You must specify `CapacityPerAvailabilityZone`, `EndDateType`, or `EndDate`. A request that specifies none of the three changes nothing, and Amazon RDS rejects it.
- HTTP: `POST /` with `Action=ModifyDBCapacityReservation`
- CLI: `aws rds modify-db-capacity-reservation`
- boto3: `modify_db_capacity_reservation` (client `rds`)
- IAM actions: `rds:ModifyDBCapacityReservation`

Request (`ModifyDBCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBCapacityReservationIdentifier` | string | yes | length 1..63; pattern `^[a-z](?:-?[a-z0-9]+){0,15}$` | The identifier or the name of the DB capacity reservation to modify. You can specify the identifier, which has the prefix `dbcr-`, or the reservation name. |
| `CapacityPerAvailabilityZone` | integer | no |  | The new number of DB instances to reserve in each Availability Zone of the reservation. Amazon RDS applies this number to every Availability Zone of the reservation.<br>An increase reserves more capacity at the time of the request, so it can fail when the Amazon Web Services Region has insufficient capacity.<br>This value multiplied by the number of Availability Zones counts against the DB instances quota for your Amazon Web Services account in the Amazon Web Services Region. Amazon RDS checks the quota only when you increase the value.<br>Constraints:<br>- Minimum 1.<br>- Can't be less than the highest number of DB instances that use the reservation in any single Availability Zone of the reservation. That number includes a DB instance that holds a unit of reserved capacity for a pending modification. To find that number for an Availability Zone, subtract `AvailableCapacity` from `ReservedCapacityPerAvailabilityZone`.<br>- During a capacity commitment, can't be less than `CommittedCapacityPerAvailabilityZone`. |
| `EndDateType` | [EndDateType](shapes-1.md#enddatetype) | no |  | The end date type for the reservation.<br>Valid Values:<br>- `limited` - The reservation has a specific end date. You must also specify `EndDate`.<br>- `unlimited` - The reservation doesn't expire. Don't specify `EndDate`. |
| `EndDate` | timestamp | no |  | The new end date for the reservation, in Universal Coordinated Time (UTC). Required when `EndDateType` is `limited`. Don't specify a value when `EndDateType` is `unlimited`.<br>When you specify `EndDate`, you must also specify `EndDateType`.<br>Constraints:<br>- Must be a date and time in the future.<br>- During a capacity commitment, must be at or after `CommitmentEndDate`. |

Response (`ModifyDBCapacityReservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DBCapacityReservation` | [DBCapacityReservation](shapes-3.md#dbcapacityreservation) |  | Contains the details of the modified DB capacity reservation. |

Errors: [`DBCapacityReservationNotFoundFault`](shapes-1.md#dbcapacityreservationnotfoundfault), [`InstanceQuotaExceededFault`](shapes-2.md#instancequotaexceededfault), [`InsufficientDBInstanceCapacityFault`](shapes-2.md#insufficientdbinstancecapacityfault), [`InvalidDBCapacityReservationStateFault`](shapes-2.md#invaliddbcapacityreservationstatefault)

Example from the model (`smithy.api#examples` of `ModifyDBCapacityReservation`, lines 24484-24493 of the model file, verbatim): To change the capacity and the end date of a DB capacity reservation

```json
          {
            "title": "To change the capacity and the end date of a DB capacity reservation",
            "documentation": "The following example raises the reserved capacity to three DB instances in each Availability Zone of the reservation, and it sets an end date. Set EndDateType to limited to give the reservation an end date. Set EndDateType to unlimited to remove the end date, and specify no EndDate. Amazon RDS applies the modification asynchronously, and it moves the reservation to the pending state. Call DescribeDBCapacityReservations to check when the reservation returns to the active state with the new capacity.",
            "input": {
              "DBCapacityReservationIdentifier": "dbcr-7hqk2m9xv4t1bn6cz3ws8dj5fp0gyr2a",
              "CapacityPerAvailabilityZone": 3,
              "EndDateType": "limited",
              "EndDate": "2026-12-31T23:59:59Z"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `ModifyCustomDBEngineVersion`: the model description of `Status` says "You can change any status to any status. A typical reason to change status is to prevent the accidental use of a CEV, or to make a deprecated CEV eligible for use again. For example, you might change the status of your CEV from available to inactive, and from inactive back to available. To change the availability status of the CEV, it must not currently be in use by an RDS Custom instance, snapshot, or automated backup." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `ModifyCustomDBEngineVersion`: the model description of `Status` says "The status of the DB engine version, either available or deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds/2014-10-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `ListTagsForResource` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
