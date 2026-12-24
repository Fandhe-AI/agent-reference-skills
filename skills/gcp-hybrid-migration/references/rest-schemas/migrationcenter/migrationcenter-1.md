---
source:
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1
---

# Migration Center API message schemas (migrationcenter) (part 1/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/migrationcenter/`.

### `AddAssetsToGroupRequest`

- A request to add assets to a group.
- Version: v1 (same fields in v1alpha1)

### `AggregateAssetsValuesRequest`

- A request to aggregate one or more values.
- Version: v1 (same fields in v1alpha1)

### `AggregateAssetsValuesResponse`

- A response to a request to aggregated assets values.
- Version: v1 (same fields in v1alpha1)

### `Aggregation`

- Message describing an aggregation. The message includes the aggregation type, parameters, and the field on which to perform the aggregation.
- Version: v1 (same fields in v1alpha1)

### `AggregationCount`

- Object count.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AggregationFrequency`

- Frequency distribution of all field values.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AggregationHistogram`

- Histogram of bucketed assets counts by field value.
- Version: v1 (same fields in v1alpha1)

### `AggregationResult`

- Message describing a result of an aggregation.
- Version: v1 (same fields in v1alpha1)

### `AggregationResultCount`

- The result of a count aggregation.
- Version: v1 (same fields in v1alpha1)

### `AggregationResultFrequency`

- The result of a frequency distribution aggregation.
- Version: v1 (same fields in v1alpha1)

### `AggregationResultHistogram`

- The result of a bucketed histogram aggregation.
- Version: v1 (same fields in v1alpha1)

### `AggregationResultHistogramBucket`

- A histogram bucket with a lower and upper bound, and a count of items with a field value between those bounds. The lower bound is inclusive and the upper bound is exclusive. Lower bound may be -infinity and upper bound may be infinity.
- Version: v1 (same fields in v1alpha1)

### `AggregationResultSum`

- The result of a sum aggregation.
- Version: v1 (same fields in v1alpha1)

### `AggregationSum`

- Sum of field values.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Asset`

- An asset represents a resource in your environment. Asset types include virtual machines and databases.
- Version: v1

### `Asset` (v1alpha1)

- An asset represents a resource in your environment. Asset types include virtual machines and databases.
- Version: v1alpha1

### `AssetFrame`

- Contains data reported from an inventory source on an asset.
- Version: v1

### `AssetFrame` (v1alpha1)

- Contains data reported from an inventory source on an asset.
- Version: v1alpha1

### `AssetList`

- Lists the asset IDs of all assets.
- Version: v1 (same fields in v1alpha1)

### `AssetPerformanceData`

- Performance data for an asset.
- Version: v1 (same fields in v1alpha1)

### `AssetsExportJob`

- Assets export job message.
- Version: v1 (same fields in v1alpha1)

### `AssetsExportJobExecution`

- Execution status of assets export job.
- Version: v1 (same fields in v1alpha1)

### `AssetsExportJobExecutionResult`

- Contains the result of the assets export.
- Version: v1 (same fields in v1alpha1)

### `AssetsExportJobExportCondition`

- Conditions for selecting assets to export.
- Version: v1 (same fields in v1alpha1)

### `AssetsExportJobInventory`

- Configuration for asset inventory details exports.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AssetsExportJobNetworkDependencies`

- Configuration for network dependencies exports.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AssetsExportJobPerformanceData`

- Configuration for performance data exports.
- Version: v1 (same fields in v1alpha1)

### `AwsApiGatewayRestApiDetails`

- Asset information specific for AWS API Gateway REST APIs.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsAppSyncGraphqlApiDetails`

- Asset information specific for AWS AppSync GraphQL APIs.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsApplicationLoadBalancerDetails`

- Asset information specific for AWS Application Load Balancers.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsAthenaWorkGroupDetails`

- Contains details for an AWS Athena Work Group asset.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsAutoscalingGroupDetails`

- Asset information specific for AWS Autoscaling Group.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsBatchComputeEnvironmentDetails`

- Asset information specific for AWS Batch Compute Environments.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsCloudFrontDistributionDetails`

- Details of an AWS CloudFront distribution.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsDynamoDBTableDetails`

- Details of an AWS DynamoDB table.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsEbsVolumeDetails`

- Asset information specific for AWS EBS Volumes.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsEc2PlatformDetails`

- AWS EC2 specific details.
- Version: v1 (same fields in v1alpha1)

### `AwsEcrRepositoryDetails`

- Asset information specific for AWS ECR Repository.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsEcsClusterDetails`

- Details of an AWS ECS cluster.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsEfsFileSystemDetails`

- Details of an AWS EFS file system.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsEksClusterDetails`

- Asset information specific for AWS EKS clusters.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsElastiCacheClusterDetails`

- Details of an AWS ElastiCache Cluster.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsElasticIpAddressDetails`

- Asset information specific for AWS Elastic IP Addresses.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsElasticNetworkInterfaceDetails`

- Asset information specific for AWS Elastic Network Interfaces.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsElbLoadBalancerDetails`

- Asset information specific for AWS Load Balancers.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsEmrClusterDetails`

- Contains details for an AWS EMR Cluster asset.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsFirehoseDetails`

- Contains details for an AWS Firehose asset.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsGlueJobDetails`

- Contains details for an AWS Glue Job asset.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsInternetGatewayDetails`

- Asset information specific for AWS Internet Gateways.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsKinesisStreamDetails`

- Contains details for an AWS Kinesis Stream asset.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsLambdaFunctionDetails`

- Asset information specific for AWS Lambda functions.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsNatGatewayDetails`

- Details of an AWS NAT Gateway.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsRds`

- Specific details for an AWS RDS database deployment.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsRedshiftDetails`

- Details of an AWS Redshift cluster.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsRoute53HostedZoneDetails`

- Details of an AWS Route 53 Hosted Zone.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsS3BucketDetails`

- Asset information specific for AWS S3 buckets.
- Version: v1alpha1

### `AwsS3BucketDetailsObjectsMetadata`

- The metadata of the objects in the bucket.
- Version: v1alpha1

### `AwsS3BucketDetailsObjectsMetadataTotalObjects`

- Information about the total number of objects in the bucket.
- Version: v1alpha1

### `AwsS3BucketDetailsStorageClass`

- Details about storage class.
- Version: v1alpha1

### `AwsS3BucketDetailsVersioning`

- Versioning configuration of the bucket.
- Version: v1alpha1

### `AwsSnsTopicDetails`

- Asset information specific for AWS SNS Topics.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AwsVpcDetails`

- Asset information specific for AWS VPCs.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AzureVmPlatformDetails`

- Azure VM specific details.
- Version: v1 (same fields in v1alpha1)

### `BatchDeleteAssetsRequest`

- A request to delete a list of asset.
- Version: v1 (same fields in v1alpha1)

### `BatchUpdateAssetsRequest`

- A request to update a list of assets.
- Version: v1 (same fields in v1alpha1)

### `BatchUpdateAssetsResponse`

- Response for updating a list of assets.
- Version: v1 (same fields in v1alpha1)

### `BiosDetails`

- Details about the BIOS.
- Version: v1

### `BiosDetails` (v1alpha1)

- Details about the BIOS.
- Version: v1alpha1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CascadeLogicalDBsRule`

- Cascading rule for related logical DBs.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CascadingRule`

- Specifies cascading rules for traversing relations.
- Version: v1 (same fields in v1alpha1)

### `CloudDatabaseMigrationTarget`

- Cloud database migration target.
- Version: v1alpha1

### `CloudSqlForMySqlShape`

- Cloud SQL for MySQL database shape.
- Version: v1alpha1

### `CloudSqlForPostgreSqlShape`

- Cloud SQL for PostgreSQL database shape.
- Version: v1alpha1

### `CloudSqlForSqlServerShape`

- Cloud SQL for SQL Server database shape.
- Version: v1alpha1

### `ComputeEngineMigrationTarget`

- Compute engine migration target.
- Version: v1 (same fields in v1alpha1)

### `ComputeEnginePreferences`

- The user preferences relating to Compute Engine target platform.
- Version: v1

### `ComputeEnginePreferences` (v1alpha1)

- The user preferences relating to Compute Engine target platform.
- Version: v1alpha1

### `ComputeEngineShapeDescriptor`

- Compute Engine target shape descriptor.
- Version: v1

### `ComputeEngineShapeDescriptor` (v1alpha1)

- Compute Engine target shape descriptor.
- Version: v1alpha1

### `ComputeEngineSoleTenantMigrationTarget`

- Compute engine sole tenant migration target.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ComputeStorageDescriptor`

- Compute Engine storage option descriptor.
- Version: v1 (same fields in v1alpha1)

### `CpuUsageSample`

- CPU usage sample.
- Version: v1 (same fields in v1alpha1)

### `CsvOutputFile`

- Contains a single output file of type CSV.
- Version: v1 (same fields in v1alpha1)

### `DailyResourceUsageAggregation`

- Usage data aggregation for a single day.
- Version: v1 (same fields in v1alpha1)

### `DailyResourceUsageAggregationCPU`

- Statistical aggregation of CPU usage.
- Version: v1 (same fields in v1alpha1)

### `DailyResourceUsageAggregationDisk`

- Statistical aggregation of disk usage.
- Version: v1 (same fields in v1alpha1)

### `DailyResourceUsageAggregationMemory`

- Statistical aggregation of memory usage.
- Version: v1 (same fields in v1alpha1)

### `DailyResourceUsageAggregationNetwork`

- Statistical aggregation of network usage.
- Version: v1 (same fields in v1alpha1)

### `DailyResourceUsageAggregationStats`

- Statistical aggregation of samples for a single resource usage.
- Version: v1 (same fields in v1alpha1)

### `DatabaseDeploymentDetails`

- The details of a database deployment asset.
- Version: v1 (same fields in v1alpha1)

### `DatabaseDeploymentDetailsAggregatedStats`

- Aggregated stats for the database deployment.
- Version: v1 (same fields in v1alpha1)

### `DatabaseDeploymentTopology`

- Details of database deployment's topology.
- Version: v1 (same fields in v1alpha1)

### `DatabaseDetails`

- Details of a logical database.
- Version: v1 (same fields in v1alpha1)

### `DatabaseDetailsParentDatabaseDeployment`

- The identifiers of the parent database deployment.
- Version: v1 (same fields in v1alpha1)

### `DatabaseInstance`

- Details of a database instance.
- Version: v1 (same fields in v1alpha1)

### `DatabaseInstanceNetwork`

- Network details of a database instance.
- Version: v1 (same fields in v1alpha1)

### `DatabaseObjects`

- Details of a group of database objects.
- Version: v1 (same fields in v1alpha1)

### `DatabasePreferences`

- DatabasePreferences enables you to create sets of preferences for your migrated databases.
- Version: v1alpha1

### `DatabasePreferencesCloudSqlCommon`

- Preferences common to Cloud SQL databases.
- Version: v1alpha1

### `DatabasePreferencesCloudSqlCommonBackup`

- Preferences for database backups.
- Version: v1alpha1

### `DatabasePreferencesCloudSqlMySql`

- Preferences for MySQL on Cloud SQL.
- Version: v1alpha1

### `DatabasePreferencesCloudSqlPostgreSql`

- Preferences for PostgreSQL on Cloud SQL.
- Version: v1alpha1

### `DatabasePreferencesCloudSqlSqlServer`

- Preferences for SQL Server on Cloud SQL.
- Version: v1alpha1

### `DatabaseSchema`

- Details of a database schema.
- Version: v1 (same fields in v1alpha1)

### `Date`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1 (same fields in v1alpha1)

### `DateTime`

- Represents civil time (or occasionally physical time). This type can represent a civil time in one of a few possible ways: \* When utc_offset is set and time_zone is unset: a civil time on a calendar day with a particular offset from UTC. \* When time_zone is set and utc_offset is unset: a civil time on a calendar day in a particular time zone. \* When neither time_zone nor utc_offset is set: a civil time on a calendar day in local time. The date is relative to the Proleptic Gregorian Calendar. If year, month, or day are 0, the DateTime is considered not to have a specific year, month, or day respectively. This type may also be used to represent a physical time if all the date and time fields are set and either case of the `time_offset` oneof is set. Consider using `Timestamp` message for physical time instead. If your use case also would like to store the user's timezone, that can be done in another field. This type is more flexible than some applications may want. Make sure to document and validate your application's limitations.
- Version: v1alpha1

### `DetectedSoftware`

- Information about software detected on an asset.
- Version: v1alpha1

### `DiscoveryClient`

- Represents an installed Migration Center Discovery Client instance.
- Version: v1

### `DiscoveryClient` (v1alpha1)

- Represents an installed Migration Center Discovery Client instance.
- Version: v1alpha1

### `DiscoveryClientDiscoveryClientRecommendedVersion`

- Discovery client recommended version.
- Version: v1alpha1

### `DiskEntry`

- Single disk entry.
- Version: v1

### `DiskEntry` (v1alpha1)

- Single disk entry.
- Version: v1alpha1

### `DiskEntryList`

- VM disks.
- Version: v1 (same fields in v1alpha1)

### `DiskPartition`

- Disk Partition details.
- Version: v1 (same fields in v1alpha1)

### `DiskPartitionDetails`

- Disk partition details.
- Version: v1 (same fields in v1alpha1)

### `DiskPartitionList`

- Disk partition list.
- Version: v1 (same fields in v1alpha1)

### `DiskUsageSample`

- Disk usage sample. Values are across all disks.
- Version: v1 (same fields in v1alpha1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ErrorFrame`

- Message representing a frame which failed to be processed due to an error.
- Version: v1 (same fields in v1alpha1)

### `EstimatedUsage`

- Estimated usage data.
- Version: v1alpha1

### `ExecutionReport`

- A resource that reports result of the import job execution.
- Version: v1

### `ExecutionReport` (v1alpha1)

- A resource that reports result of the import job execution.
- Version: v1alpha1

### `FileValidationReport`

- A resource that aggregates the validation errors found in an import job file.
- Version: v1 (same fields in v1alpha1)

### `FitDescriptor`

- Describes the fit level of an asset for migration to a specific target.
- Version: v1 (same fields in v1alpha1)

### `FrameViolationEntry`

- A resource that contains a single violation of a reported `AssetFrame` resource.
- Version: v1 (same fields in v1alpha1)

### `Frames`

- Collection of frame data.
- Version: v1 (same fields in v1alpha1)

### `FstabEntry`

- Single fstab entry.
- Version: v1 (same fields in v1alpha1)

### `FstabEntryList`

- Fstab content.
- Version: v1 (same fields in v1alpha1)

### `GCSPayloadInfo`

- A resource that represents a payload hosted on Google Cloud Storage.
- Version: v1alpha1

### `GenericInsight`

- A generic insight about an asset.
- Version: v1 (same fields in v1alpha1)

### `GenericPlatformDetails`

- Generic platform details.
- Version: v1 (same fields in v1alpha1)

### `GoogleKubernetesEngineMigrationTarget`

- GKE migration target.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Group`

- A resource that represents an asset group. The purpose of an asset group is to bundle a set of assets that have something in common, while allowing users to add annotations to the group. An asset can belong to multiple groups.
- Version: v1 (same fields in v1alpha1)

### `GuestConfigDetails`

- Guest OS config information.
- Version: v1

### `GuestConfigDetails` (v1alpha1)

- Guest OS config information.
- Version: v1alpha1

### `GuestInstalledApplication`

- Guest installed application information.
- Version: v1

### `GuestInstalledApplication` (v1alpha1)

- Guest installed application information.
- Version: v1alpha1

### `GuestInstalledApplicationList`

- Guest installed application list.
- Version: v1 (same fields in v1alpha1)

### `GuestOsDetails`

- Information from Guest-level collections.
- Version: v1 (same fields in v1alpha1)

### `GuestRuntimeDetails`

- Guest OS runtime information.
- Version: v1

### `GuestRuntimeDetails` (v1alpha1)

- Guest OS runtime information.
- Version: v1alpha1

### `HostingProviderDetails`

- Details about the hosting platform of the asset.
- Version: v1alpha1

### `HostingProviderDetailsAws`

- Details for AWS platform.
- Version: v1alpha1

### `HostsEntry`

- Single /etc/hosts entry.
- Version: v1 (same fields in v1alpha1)

### `HostsEntryList`

- Hosts content.
- Version: v1 (same fields in v1alpha1)

### `ImportDataFile`

- A resource that represents a payload file in an import job.
- Version: v1

### `ImportDataFile` (v1alpha1)

- A resource that represents a payload file in an import job.
- Version: v1alpha1

### `ImportError`

- A resource that reports the errors encountered while processing an import job.
- Version: v1 (same fields in v1alpha1)

### `ImportJob`

- A resource that represents the background job that imports asset frames.
- Version: v1

### Shape of `AddAssetsToGroupRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "allowExisting": "boolean",
  "assets": "AssetList",
  "requestId": "string"
}
```

### Example `AddAssetsToGroupRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "allowExisting": false,
  "assets": {},
  "requestId": ""
}
```

## Options / Props

### `AddAssetsToGroupRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowExisting` | boolean | Optional. When this value is set to `false` and one of the given assets is already an existing member of the group, the operation fails with an `Already Exists` error. When set to `true` this situation is silently ignored by the server. Default value is `false`. |
| `assets` | AssetList | Required. List of assets to be added. The maximum number of assets that can be added in a single request is 2000. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `AggregateAssetsValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `aggregations` | `array<Aggregation>` | Array of aggregations to perform. Up to 25 aggregations can be defined. |
| `filter` | string | Optional. The aggregation will be performed on assets that match the provided filter. |
| `showHidden` | boolean | Optional. When this value is set to 'true' the response will include all assets, including those that are hidden. |

### `AggregateAssetsValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `results` | `array<AggregationResult>` | The aggregation results. |

### `Aggregation` fields

| Field | Type | Description |
|---|---|---|
| `count` | AggregationCount | Count the number of matching objects. |
| `field` | string | The name of the field on which to aggregate. |
| `frequency` | AggregationFrequency | Creates a frequency distribution of all field values. |
| `histogram` | AggregationHistogram | Creates a bucketed histogram of field values. |
| `sum` | AggregationSum | Sum over a numeric field. |

### `AggregationHistogram` fields

| Field | Type | Description |
|---|---|---|
| `lowerBounds` | `array<number (double)>` | Lower bounds of buckets. The response will contain `n+1` buckets for `n` bounds. The first bucket will count all assets for which the field value is smaller than the first bound. Subsequent buckets will count assets for which the field value is greater or equal to a lower bound and smaller than the next one. The last bucket will count assets for which the field value is greater or equal to the final lower bound. You can define up to 20 lower bounds. |

### `AggregationResult` fields

| Field | Type | Description |
|---|---|---|
| `count` | AggregationResultCount | — |
| `field` | string | — |
| `frequency` | AggregationResultFrequency | — |
| `histogram` | AggregationResultHistogram | — |
| `sum` | AggregationResultSum | — |

### `AggregationResultCount` fields

| Field | Type | Description |
|---|---|---|
| `value` | string (int64) | — |

### `AggregationResultFrequency` fields

| Field | Type | Description |
|---|---|---|
| `values` | `map<string, string (int64)>` | — |

### `AggregationResultHistogram` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `array<AggregationResultHistogramBucket>` | Buckets in the histogram. There will be `n+1` buckets matching `n` lower bounds in the request. The first bucket will be from -infinity to the first bound. Subsequent buckets will be between one bound and the next. The final bucket will be from the final bound to infinity. |

### `AggregationResultHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Count of items in the bucket. |
| `lowerBound` | number (double) | Lower bound - inclusive. |
| `upperBound` | number (double) | Upper bound - exclusive. |

### `AggregationResultSum` fields

| Field | Type | Description |
|---|---|---|
| `value` | number (double) | — |

### `Asset` fields

| Field | Type | Description |
|---|---|---|
| `assignedGroups` | `array<string>` | Output only. The list of groups that the asset is assigned to. |
| `attributes` | `map<string, string>` | Generic asset attributes. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the asset was created. |
| `databaseDeploymentDetails` | DatabaseDeploymentDetails | Output only. Asset information specific for database deployments. |
| `databaseDetails` | DatabaseDetails | Output only. Asset information specific for logical databases. |
| `hidden` | boolean | Optional. Indicates if the asset is hidden. |
| `hideReason` | string | Optional. An optional reason for marking this asset as hidden. |
| `hideTime` | string (google-datetime) | Output only. The timestamp when the asset was marked as hidden. |
| `insightList` | InsightList | Output only. The list of insights associated with the asset. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `machineDetails` | MachineDetails | Output only. Asset information specific for virtual and physical machines. |
| `name` | string | Output only. The full name of the asset. |
| `performanceData` | AssetPerformanceData | Output only. Performance data for the asset. |
| `sources` | `array<string>` | Output only. The list of sources contributing to the asset. |
| `title` | string | Output only. Server generated human readable name of the asset. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the asset was last updated. |

### `Asset` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `assignedGroups` | `array<string>` | Output only. The list of groups that the asset is assigned to. |
| `attributes` | `map<string, string>` | Generic asset attributes. |
| `awsApiGatewayRestApiDetails` | AwsApiGatewayRestApiDetails | Output only. Asset information specific for AWS API Gateway REST APIs. |
| `awsAppSyncGraphqlApiDetails` | AwsAppSyncGraphqlApiDetails | Output only. Asset information specific for AWS AppSync GraphQL APIs. |
| `awsApplicationLoadBalancerDetails` | AwsApplicationLoadBalancerDetails | Output only. Asset information specific for AWS Application Load Balancers. |
| `awsAthenaWorkGroupDetails` | AwsAthenaWorkGroupDetails | Output only. Asset information specific for AwsAthenaWorkGroupDetails |
| `awsAutoscalingGroupDetails` | AwsAutoscalingGroupDetails | Output only. Asset information specific for AwsAutoscalingGroupDetails |
| `awsBatchComputeEnvironmentDetails` | AwsBatchComputeEnvironmentDetails | Output only. Asset information specific for AWS Batch Compute Environments. |
| `awsCloudFrontDistributionDetails` | AwsCloudFrontDistributionDetails | Output only. Asset information specific for AWS CloudFront distributions. |
| `awsDynamodbTableDetails` | AwsDynamoDBTableDetails | Output only. Asset information specific for AWS DynamoDB tables. |
| `awsEbsVolumeDetails` | AwsEbsVolumeDetails | Output only. Asset information specific for AWS EBS Volumes. |
| `awsEcrRepositoryDetails` | AwsEcrRepositoryDetails | Output only. Asset information specific for AwsEcrRepositoryDetails |
| `awsEcsClusterDetails` | AwsEcsClusterDetails | Output only. Asset information specific for AWS ECS clusters. |
| `awsEfsFileSystemDetails` | AwsEfsFileSystemDetails | Output only. Asset information specific for AWS EFS file systems. |
| `awsEksClusterDetails` | AwsEksClusterDetails | Output only. Asset information specific for AWS EKS clusters. |
| `awsElasticIpAddressDetails` | AwsElasticIpAddressDetails | Output only. Asset information specific for AWS Elastic IP Addresses. |
| `awsElasticNetworkInterfaceDetails` | AwsElasticNetworkInterfaceDetails | Output only. Asset information specific for AWS Elastic Network Interfaces. |
| `awsElasticacheClusterDetails` | AwsElastiCacheClusterDetails | Output only. Asset information specific for AWS ElastiCache Clusters. |
| `awsElbLoadBalancerDetails` | AwsElbLoadBalancerDetails | Output only. Asset information specific for AWS Load Balancers. |
| `awsEmrClusterDetails` | AwsEmrClusterDetails | Output only. Asset information specific for AwsEmrClusterDetails |
| `awsFirehoseDetails` | AwsFirehoseDetails | Output only. Asset information specific for AwsFirehoseDetails |
| `awsGlueJobDetails` | AwsGlueJobDetails | Output only. Asset information specific for AwsGlueJobDetails |
| `awsInternetGatewayDetails` | AwsInternetGatewayDetails | Output only. Asset information specific for AWS Internet Gateways. |
| `awsKinesisStreamDetails` | AwsKinesisStreamDetails | Output only. Asset information specific for AwsKinesisStreamDetails |
| `awsLambdaFunctionDetails` | AwsLambdaFunctionDetails | Output only. Asset information specific for AWS Lambda functions. |
| `awsNatGatewayDetails` | AwsNatGatewayDetails | Output only. Asset information specific for AwsNatGatewayDetails |
| `awsRedshiftDetails` | AwsRedshiftDetails | Output only. Asset information specific for AWS Redshift |
| `awsRoute53HostedZoneDetails` | AwsRoute53HostedZoneDetails | Output only. Asset information specific for AwsRoute53HostedZoneDetails |
| `awsS3BucketDetails` | AwsS3BucketDetails | Output only. Asset information specific for AWS S3 buckets. |
| `awsSnsTopicDetails` | AwsSnsTopicDetails | Output only. Asset information specific for AWS SNS Topics. |
| `awsVpcDetails` | AwsVpcDetails | Output only. Asset information specific for AWS VPCs. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the asset was created. |
| `databaseDeploymentDetails` | DatabaseDeploymentDetails | Output only. Asset information specific for database deployments. |
| `databaseDetails` | DatabaseDetails | Output only. Asset information specific for logical databases. |
| `hidden` | boolean | Optional. Indicates if the asset is hidden. |
| `hideReason` | string | Optional. An optional reason for marking this asset as hidden. |
| `hideTime` | string (google-datetime) | Output only. The timestamp when the asset was marked as hidden. |
| `hostingProviderDetails` | HostingProviderDetails | Output only. Details about the hosting provider of the asset. |
| `insightList` | InsightList | Output only. The list of insights associated with the asset. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `machineDetails` | MachineDetails | Output only. Asset information specific for virtual machines. |
| `name` | string | Output only. The full name of the asset. |
| `performanceData` | AssetPerformanceData | Performance data for the asset. |
| `sources` | `array<string>` | Output only. The list of sources contributing to the asset. |
| `structuredAttributes` | `map<string, any>` | Optional. Generic structured asset attributes. |
| `title` | string | Output only. Server generated human readable name of the asset. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the asset was last updated. |
| `virtualMachineDetails` | VirtualMachineDetails | Output only. Asset information specific for virtual machines. |

### `AssetFrame` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Generic asset attributes. |
| `collectionType` | string enum | Optional. Frame collection type, if not specified the collection type will be based on the source type of the source the frame was reported on. Values: `SOURCE_TYPE_UNKNOWN`, `SOURCE_TYPE_UPLOAD`, `SOURCE_TYPE_GUEST_OS_SCAN`, `SOURCE_TYPE_INVENTORY_SCAN`, `SOURCE_TYPE_CUSTOM`, `SOURCE_TYPE_DISCOVERY_CLIENT`. |
| `databaseDeploymentDetails` | DatabaseDeploymentDetails | Asset information specific for database deployments. |
| `databaseDetails` | DatabaseDetails | Asset information specific for logical databases. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `machineDetails` | MachineDetails | Asset information specific for virtual machines. |
| `performanceSamples` | `array<PerformanceSample>` | Asset performance data samples. Samples that are from more than 40 days ago or after tomorrow are ignored. |
| `reportTime` | string (google-datetime) | The time the data was reported. |
| `traceToken` | string | Optional. Trace token is optionally provided to assist with debugging and traceability. |

### `AssetFrame` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Generic asset attributes. |
| `awsApiGatewayRestApiDetails` | AwsApiGatewayRestApiDetails | Optional. Asset information specific for AWS API Gateway REST APIs. |
| `awsAppSyncGraphqlApiDetails` | AwsAppSyncGraphqlApiDetails | Optional. Asset information specific for AWS AppSync GraphQL APIs. |
| `awsApplicationLoadBalancerDetails` | AwsApplicationLoadBalancerDetails | Optional. Asset information specific for AWS Application Load Balancers. |
| `awsAthenaWorkGroupDetails` | AwsAthenaWorkGroupDetails | Optional. Asset information specific for AwsAthenaWorkGroupDetails |
| `awsAutoscalingGroupDetails` | AwsAutoscalingGroupDetails | Optional. Asset information specific for AwsAutoscalingGroupDetails |
| `awsBatchComputeEnvironmentDetails` | AwsBatchComputeEnvironmentDetails | Optional. Asset information specific for AWS Batch Compute Environments. |
| `awsCloudFrontDistributionDetails` | AwsCloudFrontDistributionDetails | Asset information specific for AWS CloudFront distributions. |
| `awsDynamodbTableDetails` | AwsDynamoDBTableDetails | Asset information specific for AWS DynamoDB tables. |
| `awsEbsVolumeDetails` | AwsEbsVolumeDetails | Optional. Asset information specific for AWS EBS Volumes. |
| `awsEcrRepositoryDetails` | AwsEcrRepositoryDetails | Asset information specific for AwsEcrRepositoryDetails |
| `awsEcsClusterDetails` | AwsEcsClusterDetails | Asset information specific for AWS ECS clusters. |
| `awsEfsFileSystemDetails` | AwsEfsFileSystemDetails | Asset information specific for AWS EFS file systems. |
| `awsEksClusterDetails` | AwsEksClusterDetails | Asset information specific for AWS EKS clusters. |
| `awsElasticIpAddressDetails` | AwsElasticIpAddressDetails | Optional. Asset information specific for AWS Elastic IP Addresses. |
| `awsElasticNetworkInterfaceDetails` | AwsElasticNetworkInterfaceDetails | Optional. Asset information specific for AWS Elastic Network Interfaces. |
| `awsElasticacheClusterDetails` | AwsElastiCacheClusterDetails | Optional. Asset information specific for AWS ElastiCache Clusters. |
| `awsElbLoadBalancerDetails` | AwsElbLoadBalancerDetails | Asset information specific for AWS Load Balancers. |
| `awsEmrClusterDetails` | AwsEmrClusterDetails | Optional. Asset information specific for AwsEmrClusterDetails |
| `awsFirehoseDetails` | AwsFirehoseDetails | Optional. Asset information specific for AwsFirehoseDetails |
| `awsGlueJobDetails` | AwsGlueJobDetails | Optional. Asset information specific for AwsGlueJobDetails |
| `awsInternetGatewayDetails` | AwsInternetGatewayDetails | Optional. Asset information specific for AWS Internet Gateways. |
| `awsKinesisStreamDetails` | AwsKinesisStreamDetails | Optional. Asset information specific for AwsKinesisStreamDetails |
| `awsLambdaFunctionDetails` | AwsLambdaFunctionDetails | Asset information specific for AWS Lambda functions. |
| `awsNatGatewayDetails` | AwsNatGatewayDetails | Asset information specific for AwsNatGatewayDetails |
| `awsRedshiftDetails` | AwsRedshiftDetails | Asset information specific for AWS Redshift clusters. |
| `awsRoute53HostedZoneDetails` | AwsRoute53HostedZoneDetails | Asset information specific for AwsRoute53HostedZoneDetails |
| `awsS3BucketDetails` | AwsS3BucketDetails | Asset information specific for AWS S3 buckets. |
| `awsSnsTopicDetails` | AwsSnsTopicDetails | Optional. Asset information specific for AWS SNS Topics. |
| `awsVpcDetails` | AwsVpcDetails | Asset information specific for AWS VPCs. |
| `collectionType` | string enum | Optional. Frame collection type, if not specified the collection type will be based on the source type of the source the frame was reported on. Values: `SOURCE_TYPE_UNKNOWN`, `SOURCE_TYPE_UPLOAD`, `SOURCE_TYPE_GUEST_OS_SCAN`, `SOURCE_TYPE_INVENTORY_SCAN`, `SOURCE_TYPE_CUSTOM`, `SOURCE_TYPE_DISCOVERY_CLIENT`. |
| `databaseDeploymentDetails` | DatabaseDeploymentDetails | Asset information specific for database deployments. |
| `databaseDetails` | DatabaseDetails | Asset information specific for logical databases. |
| `hostingProviderDetails` | HostingProviderDetails | Optional. Details about the hosting provider of the asset. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `machineDetails` | MachineDetails | Asset information specific for virtual and physical machines. |
| `performanceSamples` | `array<PerformanceSample>` | Asset performance data samples. Samples that are from more than 40 days ago or after tomorrow are ignored. |
| `reportTime` | string (google-datetime) | The time the data was reported. |
| `structuredAttributes` | `map<string, any>` | Optional. Generic structured asset attributes. |
| `traceToken` | string | Optional. Trace token is optionally provided to assist with debugging and traceability. |
| `virtualMachineDetails` | VirtualMachineDetails | Asset information specific for virtual machines. |

### `AssetList` fields

| Field | Type | Description |
|---|---|---|
| `assetIds` | `array<string>` | Required. A list of asset IDs |

### `AssetPerformanceData` fields

| Field | Type | Description |
|---|---|---|
| `dailyResourceUsageAggregations` | `array<DailyResourceUsageAggregation>` | Daily resource usage aggregations. Contains all of the data available for an asset, up to the last 420 days. Aggregations are sorted from oldest to most recent. |

### `AssetsExportJob` fields

| Field | Type | Description |
|---|---|---|
| `condition` | AssetsExportJobExportCondition | Optional. Conditions for selecting assets to export. |
| `createTime` | string (google-datetime) | Output only. Resource creation time. |
| `inventory` | AssetsExportJobInventory | Export asset inventory details. |
| `labels` | `map<string, string>` | Optional. Labels as key value pairs. Labels must meet the following constraints: \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. \* All characters must use UTF-8 encoding, and international characters are allowed. \* Keys must start with a lowercase letter or international character. \* Each resource is limited to a maximum of 64 labels. Both keys and values are additionally constrained to be <= 128 bytes. |
| `name` | string | Output only. Identifier. Resource name. |
| `networkDependencies` | AssetsExportJobNetworkDependencies | Export data regarding asset network dependencies. |
| `performanceData` | AssetsExportJobPerformanceData | Export asset with performance data. |
| `recentExecutions` | `array<AssetsExportJobExecution>` | Output only. Recent non expired executions of the job. |
| `showHidden` | boolean | Optional. When this value is set to 'true' the response will include all assets, including those that are hidden. |
| `signedUriDestination` | SignedUriDestination | Export to Cloud Storage files downloadable using signed URIs. |
| `updateTime` | string (google-datetime) | Output only. Resource update time. |

### `AssetsExportJobExecution` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. Completion time of the export. |
| `executionId` | string | Output only. Globally unique identifier of the execution. |
| `expireTime` | string (google-datetime) | Output only. Expiration time for the export and artifacts. |
| `requestedAssetCount` | integer (int32) | Output only. Number of assets requested for export after resolving the requested filters. |
| `result` | AssetsExportJobExecutionResult | Output only. Result of the export execution. |
| `startTime` | string (google-datetime) | Output only. Execution timestamp. |

### `AssetsExportJobExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | Output only. Error encountered during export. |
| `outputFiles` | OutputFileList | Output only. List of output files. |
| `signedUris` | SignedUris | Output only. Signed URLs for downloading export artifacts. |

### `AssetsExportJobExportCondition` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. Assets filter, supports the same syntax as asset listing. |

### `AssetsExportJobPerformanceData` fields

| Field | Type | Description |
|---|---|---|
| `maxDays` | integer (int32) | Optional. When this value is set to a positive integer, performance data will be returned for the most recent days for which data is available. When this value is unset (or set to zero), all available data is returned. The maximum value is 420; values above 420 will be coerced to 420. If unset (0 value) a default value of 40 will be used. |

### `AwsEc2PlatformDetails` fields

| Field | Type | Description |
|---|---|---|
| `hyperthreading` | string enum | Optional. Whether the machine is hyperthreaded. Values: `HYPERTHREADING_STATUS_UNSPECIFIED`, `HYPERTHREADING_STATUS_DISABLED`, `HYPERTHREADING_STATUS_ENABLED`. |
| `location` | string | The location of the machine in the AWS format. |
| `machineTypeLabel` | string | AWS platform's machine type label. |

### `AwsS3BucketDetails` fields

| Field | Type | Description |
|---|---|---|
| `objectsMetadata` | AwsS3BucketDetailsObjectsMetadata | Optional. The metadata of the objects in the bucket. |
| `storageClasses` | `array<AwsS3BucketDetailsStorageClass>` | Optional. The storage classes in the bucket. |
| `versioning` | AwsS3BucketDetailsVersioning | Optional. Versioning configuration of the bucket. |

### `AwsS3BucketDetailsObjectsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `totalObjects` | AwsS3BucketDetailsObjectsMetadataTotalObjects | Optional. The total number of objects in the bucket. |

### `AwsS3BucketDetailsObjectsMetadataTotalObjects` fields

| Field | Type | Description |
|---|---|---|
| `value` | integer (int32) | Optional. The total number of objects in the bucket. |

### `AwsS3BucketDetailsStorageClass` fields

| Field | Type | Description |
|---|---|---|
| `totalBytes` | string (int64) | Optional. The total size of the storage class in bytes. |
| `type` | string enum | Required. Type of the storage class. Values: `STORAGE_CLASS_TYPE_UNSPECIFIED`, `STANDARD`, `INTELLIGENT_TIERING`, `STANDARD_IA`, `ONE_ZONE_IA`, `GLACIER`, `DEEP_ARCHIVE`, `GLACIER_IR`, `REDUCED_REDUNDANCY`, `EXPRESS_ONEZONE`. |

### `AwsS3BucketDetailsVersioning` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Whether versioning is enabled. |

### `AzureVmPlatformDetails` fields

| Field | Type | Description |
|---|---|---|
| `hyperthreading` | string enum | Whether the machine is hyperthreaded. Values: `HYPERTHREADING_STATUS_UNSPECIFIED`, `HYPERTHREADING_STATUS_DISABLED`, `HYPERTHREADING_STATUS_ENABLED`. |
| `location` | string | The location of the machine in the Azure format. |
| `machineTypeLabel` | string | Azure platform's machine type label. |
| `provisioningState` | string | Azure platform's provisioning state. |

### `BatchDeleteAssetsRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | Optional. When this value is set to `true` the request is a no-op for non-existing assets. See https://google.aip.dev/135#delete-if-existing for additional details. Default value is `false`. |
| `cascadingRules` | `array<CascadingRule>` | Optional. Optional cascading rules for deleting related assets. |
| `names` | `array<string>` | Required. The IDs of the assets to delete. A maximum of 1000 assets can be deleted in a batch. Format: projects/{project}/locations/{location}/assets/{name}. |

### `BatchUpdateAssetsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<UpdateAssetRequest>` | Required. The request message specifying the resources to update. A maximum of 1000 assets can be modified in a batch. |

### `BatchUpdateAssetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assets` | `array<Asset>` (definitions by version: [`Asset` (v1)](#asset), [`Asset` (v1alpha1)](#asset-v1alpha1)) | Update asset content. The content only includes values after field mask being applied. |

### `BiosDetails` fields

| Field | Type | Description |
|---|---|---|
| `biosName` | string | BIOS name. This fields is deprecated. Please use the `id` field instead. |
| `id` | string | BIOS ID. |
| `manufacturer` | string | BIOS manufacturer. |
| `releaseDate` | Date | BIOS release date. |
| `smbiosUuid` | string | SMBIOS UUID. |
| `version` | string | BIOS version. |

### `BiosDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `biosManufacturer` | string | BIOS manufacturer. |
| `biosName` | string | BIOS name. |
| `biosReleaseDate` | string | BIOS release date. |
| `biosVersion` | string | BIOS version. |
| `id` | string | BIOS ID. |
| `manufacturer` | string | BIOS manufacturer. |
| `releaseTime` | string (google-datetime) | BIOS release date. |
| `smbiosUuid` | string | SMBIOS UUID. |
| `version` | string | BIOS version. |

### `CascadingRule` fields

| Field | Type | Description |
|---|---|---|
| `cascadeLogicalDbs` | CascadeLogicalDBsRule | Cascading rule for related logical DBs. |

### `CloudDatabaseMigrationTarget` fields

| Field | Type | Description |
|---|---|---|
| `cloudSqlForMysqlShape` | CloudSqlForMySqlShape | Cloud SQL for MySQL database shape. |
| `cloudSqlForPostgresqlShape` | CloudSqlForPostgreSqlShape | Cloud SQL for PostgreSQL database shape. |
| `cloudSqlShape` | CloudSqlForSqlServerShape | Cloud SQL for SQL Server database shape. |

### `CloudSqlForMySqlShape` fields

| Field | Type | Description |
|---|---|---|
| `backupStorageGb` | integer (int32) | Output only. Predicted backup storage size in GiB. |
| `edition` | string enum | Output only. Cloud SQL edition. Values: `CLOUD_SQL_EDITION_UNSPECIFIED`, `CLOUD_SQL_EDITION_ENTERPRISE`, `CLOUD_SQL_EDITION_ENTERPRISE_PLUS`. |
| `egressGbPerMonth` | string (int64) | Output only. Predicted Network Out traffic GiB per month. |
| `logicalCoreCount` | integer (int32) | Output only. Number of logical cores. |
| `memoryMb` | integer (int32) | Output only. Predicted amount of memory in MiB. |
| `storage` | ComputeStorageDescriptor | Output only. Predicted storage shape. |
| `version` | string enum | Output only. MySQL version to be used on the Cloud SQL for MySQL instance. Values: `MY_SQL_VERSION_UNSPECIFIED`, `MY_SQL_VERSION_5_6`, `MY_SQL_VERSION_5_7`, `MY_SQL_VERSION_8_0`. |
| `zoneAvailability` | string enum | Output only. Cloud SQL zone availability. Values: `CLOUD_SQL_ZONE_AVAILABILITY_UNSPECIFIED`, `CLOUD_SQL_ZONE_AVAILABILITY_ZONAL`, `CLOUD_SQL_ZONE_AVAILABILITY_REGIONAL`. |

### `CloudSqlForPostgreSqlShape` fields

| Field | Type | Description |
|---|---|---|
| `backupStorageGb` | integer (int32) | Output only. Predicted backup storage size in GiB. |
| `edition` | string enum | Output only. Cloud SQL edition. Values: `CLOUD_SQL_EDITION_UNSPECIFIED`, `CLOUD_SQL_EDITION_ENTERPRISE`, `CLOUD_SQL_EDITION_ENTERPRISE_PLUS`. |
| `egressGbPerMonth` | string (int64) | Output only. Predicted Network Out traffic GiB per month. |
| `logicalCoreCount` | integer (int32) | Output only. Number of logical cores. |
| `memoryMb` | integer (int32) | Output only. Predicted amount of memory in MiB. |
| `storage` | ComputeStorageDescriptor | Output only. Predicted storage shape. |
| `version` | string enum | Output only. PostgreSql version to be used on the Cloud SQL for PostgreSql instance. Values: `POSTGRESQL_VERSION_UNSPECIFIED`, `POSTGRESQL_VERSION_9_6`, `POSTGRESQL_VERSION_10`, `POSTGRESQL_VERSION_11`, `POSTGRESQL_VERSION_12`, `POSTGRESQL_VERSION_13`, `POSTGRESQL_VERSION_14`, `POSTGRESQL_VERSION_15`. |
| `zoneAvailability` | string enum | Output only. Cloud SQL zone availability. Values: `CLOUD_SQL_ZONE_AVAILABILITY_UNSPECIFIED`, `CLOUD_SQL_ZONE_AVAILABILITY_ZONAL`, `CLOUD_SQL_ZONE_AVAILABILITY_REGIONAL`. |

### `CloudSqlForSqlServerShape` fields

| Field | Type | Description |
|---|---|---|
| `backupStorageGb` | integer (int32) | Output only. Predicted backup storage size in GiB. |
| `edition` | string enum | Output only. Cloud SQL edition. Values: `CLOUD_SQL_EDITION_UNSPECIFIED`, `CLOUD_SQL_EDITION_ENTERPRISE`, `CLOUD_SQL_EDITION_ENTERPRISE_PLUS`. |
| `egressGbPerMonth` | string (int64) | Output only. Predicted Network Out traffic GiB per month. |
| `logicalCoreCount` | integer (int32) | Output only. Number of logical cores. |
| `memoryMb` | integer (int32) | Output only. Predicted amount of memory in MiB. |
| `smtEnabled` | boolean | Output only. Whether simultaneous multithreading is enabled (see https://cloud.google.com/sql/docs/sqlserver/create-instance#smt-create-instance). |
| `storage` | ComputeStorageDescriptor | Output only. Predicted storage shape. |
| `version` | string enum | Output only. Microsoft SQL Server version to be used on the Cloud SQL for SQL server instance. Values: `SQL_SERVER_VERSION_UNSPECIFIED`, `SQL_SERVER_VERSION_2017_EXPRESS`, `SQL_SERVER_VERSION_2017_WEB`, `SQL_SERVER_VERSION_2017_STANDARD`, `SQL_SERVER_VERSION_2017_ENTERPRISE`, `SQL_SERVER_VERSION_2019_EXPRESS`, `SQL_SERVER_VERSION_2019_WEB`, `SQL_SERVER_VERSION_2019_STANDARD`, `SQL_SERVER_VERSION_2019_ENTERPRISE`, `SQL_SERVER_VERSION_2022_EXPRESS`, `SQL_SERVER_VERSION_2022_WEB`, `SQL_SERVER_VERSION_2022_STANDARD`, `SQL_SERVER_VERSION_2022_ENTERPRISE`. |
| `zoneAvailability` | string enum | Output only. Cloud SQL zone availability. Values: `CLOUD_SQL_ZONE_AVAILABILITY_UNSPECIFIED`, `CLOUD_SQL_ZONE_AVAILABILITY_ZONAL`, `CLOUD_SQL_ZONE_AVAILABILITY_REGIONAL`. |

### `ComputeEngineMigrationTarget` fields

| Field | Type | Description |
|---|---|---|
| `shape` | ComputeEngineShapeDescriptor (definitions by version: [`ComputeEngineShapeDescriptor` (v1)](#computeengineshapedescriptor), [`ComputeEngineShapeDescriptor` (v1alpha1)](#computeengineshapedescriptor-v1alpha1)) | Description of the suggested shape for the migration target. |

### `ComputeEnginePreferences` fields

| Field | Type | Description |
|---|---|---|
| `licenseType` | string enum | License type to consider when calculating costs for virtual machine insights and recommendations. If unspecified, costs are calculated based on the default licensing plan. Values: `LICENSE_TYPE_UNSPECIFIED`, `LICENSE_TYPE_DEFAULT`, `LICENSE_TYPE_BRING_YOUR_OWN_LICENSE`. |
| `machinePreferences` | MachinePreferences | Preferences concerning the machine types to consider on Compute Engine. |
| `persistentDiskType` | string enum | Persistent disk type to use. If unspecified (default), all types are considered, based on available usage data. Values: `PERSISTENT_DISK_TYPE_UNSPECIFIED`, `PERSISTENT_DISK_TYPE_STANDARD`, `PERSISTENT_DISK_TYPE_BALANCED`, `PERSISTENT_DISK_TYPE_SSD`. |

### `ComputeEnginePreferences` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `licenseType` | string enum | License type to consider when calculating costs for operating systems. If unspecified, costs are calculated based on the default licensing plan. If os_pricing_preferences is specified, it overrides this field. Values: `LICENSE_TYPE_UNSPECIFIED`, `LICENSE_TYPE_DEFAULT`, `LICENSE_TYPE_BRING_YOUR_OWN_LICENSE`. |
| `machinePreferences` | MachinePreferences | Preferences concerning the machine types to consider on Compute Engine. |
| `multithreading` | string enum | Optional. Preferences for multithreading support on Windows Server. Values: `MULTITHREADING_UNSPECIFIED`, `MULTITHREADING_DISABLED`, `MULTITHREADING_ENABLED`, `MULTITHREADING_DISABLED_WITH_COMPENSATION`. |
| `osPricingPreferences` | OperatingSystemPricingPreferences | Optional. Pricing options for OS images. |
| `persistentDiskType` | string enum | Persistent disk type to use. If unspecified (default), all types are considered, based on available usage data. Values: `PERSISTENT_DISK_TYPE_UNSPECIFIED`, `PERSISTENT_DISK_TYPE_STANDARD`, `PERSISTENT_DISK_TYPE_BALANCED`, `PERSISTENT_DISK_TYPE_SSD`. |

### `ComputeEngineShapeDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `logicalCoreCount` | integer (int32) | Output only. Number of logical cores. |
| `machineType` | string | Output only. Compute Engine machine type. |
| `memoryMb` | integer (int32) | Memory in mebibytes. |
| `physicalCoreCount` | integer (int32) | Number of physical cores. |
| `series` | string | Output only. Compute Engine machine series. |
| `storage` | `array<ComputeStorageDescriptor>` | Output only. Compute Engine storage. Never empty. |

### `ComputeEngineShapeDescriptor` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `logicalCoreCount` | integer (int32) | Output only. Number of logical cores. |
| `machineType` | string | Output only. Compute Engine machine type. |
| `memoryMb` | integer (int32) | Output only. Memory in mebibytes. |
| `physicalCoreCount` | integer (int32) | Output only. Number of physical cores. |
| `series` | string | Output only. Compute Engine machine series. |
| `smtEnabled` | boolean | Output only. Whether simultaneous multithreading is enabled. See https://cloud.google.com/compute/docs/instances/set-threads-per-core. |
| `storage` | `array<ComputeStorageDescriptor>` | Output only. Compute Engine storage. Never empty. |

### `ComputeStorageDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `sizeGb` | integer (int32) | Output only. Disk size in GiB. |
| `type` | string enum | Output only. Disk type backing the storage. Values: `PERSISTENT_DISK_TYPE_UNSPECIFIED`, `PERSISTENT_DISK_TYPE_STANDARD`, `PERSISTENT_DISK_TYPE_BALANCED`, `PERSISTENT_DISK_TYPE_SSD`. |

### `CpuUsageSample` fields

| Field | Type | Description |
|---|---|---|
| `utilizedPercentage` | number (float) | Percentage of total CPU capacity utilized. Must be in the interval \[0, 100\]. On most systems can be calculated using 100 - idle percentage. |

### `CsvOutputFile` fields

| Field | Type | Description |
|---|---|---|
| `columnsCount` | integer (int32) | Output only. Number of columns in the file. |
| `rowCount` | integer (int32) | Output only. Number of rows in the file. |
| `signedUri` | SignedUri | Output only. Signed URI destination. |

### `DailyResourceUsageAggregation` fields

| Field | Type | Description |
|---|---|---|
| `cpu` | DailyResourceUsageAggregationCPU | CPU usage. |
| `date` | Date | Aggregation date. Day boundaries are at midnight UTC. |
| `disk` | DailyResourceUsageAggregationDisk | Disk usage. |
| `memory` | DailyResourceUsageAggregationMemory | Memory usage. |
| `network` | DailyResourceUsageAggregationNetwork | Network usage. |

### `DailyResourceUsageAggregationCPU` fields

| Field | Type | Description |
|---|---|---|
| `utilizationPercentage` | DailyResourceUsageAggregationStats | CPU utilization percentage. |

### `DailyResourceUsageAggregationDisk` fields

| Field | Type | Description |
|---|---|---|
| `iops` | DailyResourceUsageAggregationStats | Optional. Disk I/O operations per second. |
| `readIops` | DailyResourceUsageAggregationStats | Optional. Disk read I/O operations per second. |
| `writeIops` | DailyResourceUsageAggregationStats | Optional. Disk write I/O operations per second. |

### `DailyResourceUsageAggregationMemory` fields

| Field | Type | Description |
|---|---|---|
| `utilizationPercentage` | DailyResourceUsageAggregationStats | Memory utilization percentage. |

### `DailyResourceUsageAggregationNetwork` fields

| Field | Type | Description |
|---|---|---|
| `egressBps` | DailyResourceUsageAggregationStats | Network egress in B/s. |
| `ingressBps` | DailyResourceUsageAggregationStats | Network ingress in B/s. |

### `DailyResourceUsageAggregationStats` fields

| Field | Type | Description |
|---|---|---|
| `average` | number (float) | Average usage value. |
| `median` | number (float) | Median usage value. |
| `ninteyFifthPercentile` | number (float) | 95th percentile usage value. |
| `peak` | number (float) | Peak usage value. |

### `DatabaseDeploymentDetails` fields

| Field | Type | Description |
|---|---|---|
| `aggregatedStats` | DatabaseDeploymentDetailsAggregatedStats | Output only. Aggregated stats for the database deployment. |
| `awsRds` | AwsRds | Optional. Details of an AWS RDS instance. |
| `edition` | string | Optional. The database deployment edition. |
| `generatedId` | string | Optional. The database deployment generated ID. |
| `manualUniqueId` | string | Optional. A manual unique ID set by the user. |
| `mysql` | MysqlDatabaseDeployment | Optional. Details of a MYSQL database deployment. |
| `postgresql` | PostgreSqlDatabaseDeployment | Optional. Details of a PostgreSQL database deployment. |
| `sqlServer` | SqlServerDatabaseDeployment | Optional. Details of a Microsoft SQL Server database deployment. |
| `topology` | DatabaseDeploymentTopology | Optional. Details of the database deployment topology. |
| `version` | string | Optional. The database deployment version. |

### `DatabaseDeploymentDetailsAggregatedStats` fields

| Field | Type | Description |
|---|---|---|
| `databaseCount` | integer (int32) | Output only. The number of databases in the deployment. |

### `DatabaseDeploymentTopology` fields

| Field | Type | Description |
|---|---|---|
| `coreCount` | integer (int32) | Optional. Number of total logical cores. |
| `coreLimit` | integer (int32) | Optional. Number of total logical cores limited by db deployment. |
| `diskAllocatedBytes` | string (int64) | Optional. Disk allocated in bytes. |
| `diskUsedBytes` | string (int64) | Optional. Disk used in bytes. |
| `instances` | `array<DatabaseInstance>` | Optional. List of database instances. |
| `memoryBytes` | string (int64) | Optional. Total memory in bytes. |
| `memoryLimitBytes` | string (int64) | Optional. Total memory in bytes limited by db deployment. |
| `physicalCoreCount` | integer (int32) | Optional. Number of total physical cores. |
| `physicalCoreLimit` | integer (int32) | Optional. Number of total physical cores limited by db deployment. |

### `DatabaseDetails` fields

| Field | Type | Description |
|---|---|---|
| `allocatedStorageBytes` | string (int64) | Optional. The allocated storage for the database in bytes. |
| `databaseName` | string | Required. The name of the database. |
| `parentDatabaseDeployment` | DatabaseDetailsParentDatabaseDeployment | Required. The parent database deployment that contains the logical database. |
| `schemas` | `array<DatabaseSchema>` | Optional. The database schemas. |

### `DatabaseDetailsParentDatabaseDeployment` fields

| Field | Type | Description |
|---|---|---|
| `generatedId` | string | Optional. The parent database deployment generated ID. |
| `manualUniqueId` | string | Optional. The parent database deployment optional manual unique ID set by the user. |

### `DatabaseInstance` fields

| Field | Type | Description |
|---|---|---|
| `instanceName` | string | Optional. The instance's name. |
| `network` | DatabaseInstanceNetwork | Optional. Networking details. |
| `role` | string enum | Optional. The instance role in the database engine. Values: `ROLE_UNSPECIFIED`, `PRIMARY`, `SECONDARY`, `ARBITER`. |

### `DatabaseInstanceNetwork` fields

| Field | Type | Description |
|---|---|---|
| `hostNames` | `array<string>` | Optional. The instance's host names. |
| `ipAddresses` | `array<string>` | Optional. The instance's IP addresses. |
| `primaryMacAddress` | string | Optional. The instance's primary MAC address. |

### `DatabaseObjects` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Optional. The category of the objects. Values: `CATEGORY_UNSPECIFIED`, `TABLE`, `INDEX`, `CONSTRAINTS`, `VIEWS`, `SOURCE_CODE`, `OTHER`. |
| `count` | string (int64) | Optional. The number of objects. |

### `DatabasePreferences` fields

| Field | Type | Description |
|---|---|---|
| `mssqlToCloudSqlForSqlServerPreferences` | DatabasePreferencesCloudSqlSqlServer | Optional. Preferences for target SQL Server on Cloud SQL when migrating from source Microsoft SQL server. |
| `mysqlToCloudSqlForMysqlPreferences` | DatabasePreferencesCloudSqlMySql | Optional. Preferences for target MySQL on Cloud SQL when migrating from source MySQL. |
| `postgresqlToCloudSqlForPostgresqlPreferences` | DatabasePreferencesCloudSqlPostgreSql | Optional. Preferences for target PostgreSQL on Cloud SQL when migrating from source PostgreSQL. |

### `DatabasePreferencesCloudSqlCommon` fields

| Field | Type | Description |
|---|---|---|
| `backup` | DatabasePreferencesCloudSqlCommonBackup | Optional. Preferences for database backups. |
| `commitmentPlan` | string enum | Optional. Commitment plan to consider when calculating costs. Only regular CUDs (not flexible) are currently available. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `COMMITMENT_PLAN_NONE`, `COMMITMENT_PLAN_ONE_YEAR`, `COMMITMENT_PLAN_THREE_YEARS`, `COMMITMENT_PLAN_FLEXIBLE_ONE_YEAR`, `COMMITMENT_PLAN_FLEXIBLE_THREE_YEARS`. |
| `edition` | string enum | Optional. Preferred Cloud SQL edition. Values: `CLOUD_SQL_EDITION_UNSPECIFIED`, `CLOUD_SQL_EDITION_ENTERPRISE`, `CLOUD_SQL_EDITION_ENTERPRISE_PLUS`. |
| `persistentDiskType` | string enum | Optional. Persistent disk type to use. If unspecified, a disk type is recommended based on available usage data. For SQL Server, only SSD is available. For MySQL and PostgreSQL, only STANDARD (HDD) and SSD types are available. Values: `PERSISTENT_DISK_TYPE_UNSPECIFIED`, `PERSISTENT_DISK_TYPE_STANDARD`, `PERSISTENT_DISK_TYPE_BALANCED`, `PERSISTENT_DISK_TYPE_SSD`. |
| `sizingOptimizationStrategy` | string enum | Optional. Sizing optimization strategy of the database. Currently supported for Cloud SQL are just two values: SIZING_OPTIMIZATION_STRATEGY_MODERATE and SIZING_OPTIMIZATION_STRATEGY_SAME_AS_SOURCE. SIZING_OPTIMIZATION_STRATEGY_UNSPECIFIED will behave like SIZING_OPTIMIZATION_STRATEGY_MODERATE. Values: `SIZING_OPTIMIZATION_STRATEGY_UNSPECIFIED`, `SIZING_OPTIMIZATION_STRATEGY_SAME_AS_SOURCE`, `SIZING_OPTIMIZATION_STRATEGY_MODERATE`, `SIZING_OPTIMIZATION_STRATEGY_AGGRESSIVE`, `SIZING_OPTIMIZATION_STRATEGY_CUSTOM`. |
| `zoneAvailability` | string enum | Optional. Preferred zone availability. Values: `CLOUD_SQL_ZONE_AVAILABILITY_UNSPECIFIED`, `CLOUD_SQL_ZONE_AVAILABILITY_ZONAL`, `CLOUD_SQL_ZONE_AVAILABILITY_REGIONAL`. |

### `DatabasePreferencesCloudSqlCommonBackup` fields

| Field | Type | Description |
|---|---|---|
| `backupMode` | string enum | Optional. Automated backup mode. Values: `BACKUP_MODE_UNSPECIFIED`, `BACKUP_MODE_DISABLED`, `BACKUP_MODE_ENABLED`. |

### `DatabasePreferencesCloudSqlMySql` fields

| Field | Type | Description |
|---|---|---|
| `common` | DatabasePreferencesCloudSqlCommon | Optional. Preferences to Cloud SQL databases. |

### `DatabasePreferencesCloudSqlPostgreSql` fields

| Field | Type | Description |
|---|---|---|
| `common` | DatabasePreferencesCloudSqlCommon | Optional. Preferences to Cloud SQL databases. |

### `DatabasePreferencesCloudSqlSqlServer` fields

| Field | Type | Description |
|---|---|---|
| `common` | DatabasePreferencesCloudSqlCommon | Optional. Preferences to Cloud SQL databases. |
| `multithreading` | string enum | Optional. Preferences for multithreading support. Values: `MULTITHREADING_UNSPECIFIED`, `MULTITHREADING_DISABLED`, `MULTITHREADING_ENABLED`, `MULTITHREADING_DISABLED_WITH_COMPENSATION`. |
| `versionType` | string enum | Optional. Edition of Microsoft SQL version that is used on a Cloud SQL for SQL server instance. Values: `VERSION_TYPE_UNSPECIFIED`, `VERSION_TYPE_AUTO`, `VERSION_TYPE_EXPRESS`, `VERSION_TYPE_WEB`, `VERSION_TYPE_STANDARD`, `VERSION_TYPE_ENTERPRISE`. |

### `DatabaseSchema` fields

| Field | Type | Description |
|---|---|---|
| `mysql` | MySqlSchemaDetails | Optional. Details of a Mysql schema. |
| `objects` | `array<DatabaseObjects>` | Optional. List of details of objects by category. |
| `postgresql` | PostgreSqlSchemaDetails | Optional. Details of a PostgreSql schema. |
| `schemaName` | string | Required. The name of the schema. |
| `sqlServer` | SqlServerSchemaDetails | Optional. Details of a SqlServer schema. |
| `tablesSizeBytes` | string (int64) | Optional. The total size of tables in bytes. |

### `Date` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `DateTime` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Optional. Day of month. Must be from 1 to 31 and valid for the year and month, or 0 if specifying a datetime without a day. |
| `hours` | integer (int32) | Optional. Hours of day in 24 hour format. Should be from 0 to 23, defaults to 0 (midnight). An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Optional. Minutes of hour of day. Must be from 0 to 59, defaults to 0. |
| `month` | integer (int32) | Optional. Month of year. Must be from 1 to 12, or 0 if specifying a datetime without a month. |
| `nanos` | integer (int32) | Optional. Fractions of seconds in nanoseconds. Must be from 0 to 999,999,999, defaults to 0. |
| `seconds` | integer (int32) | Optional. Seconds of minutes of the time. Must normally be from 0 to 59, defaults to 0. An API may allow the value 60 if it allows leap-seconds. |
| `timeZone` | TimeZone | Time zone. |
| `utcOffset` | string (google-duration) | UTC offset. Must be whole seconds, between -18 hours and +18 hours. For example, a UTC offset of -4:00 would be represented as { seconds: -14400 } (in REST JSON, the string `"-14400s"`; see Notes). |
| `year` | integer (int32) | Optional. Year of date. Must be from 1 to 9999, or 0 if specifying a datetime without a year. |

### `DetectedSoftware` fields

| Field | Type | Description |
|---|---|---|
| `softwareFamily` | string | Output only. Software family of the detected software, e.g. Database, SAP family. |
| `softwareName` | string | Output only. Software's name. |

### `DiscoveryClient` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the discovery client was first created. |
| `description` | string | Optional. Free text description. Maximum length is 1000 characters. |
| `displayName` | string | Optional. Free text display name. Maximum length is 63 characters. |
| `errors` | `array<Status>` | Output only. Errors affecting client functionality. |
| `expireTime` | string (google-datetime) | Optional. Client expiration time in UTC. If specified, the backend will not accept new frames after this time. |
| `heartbeatTime` | string (google-datetime) | Output only. Last heartbeat time. Healthy clients are expected to send heartbeats regularly (normally every few minutes). |
| `labels` | `map<string, string>` | Optional. Labels as key value pairs. |
| `name` | string | Output only. Identifier. Full name of this discovery client. |
| `serviceAccount` | string | Required. Service account used by the discovery client for various operation. |
| `signalsEndpoint` | string | Output only. This field is intended for internal use. |
| `source` | string | Required. Immutable. Full name of the source object associated with this discovery client. |
| `state` | string enum | Output only. Current state of the discovery client. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `OFFLINE`, `DEGRADED`, `EXPIRED`. |
| `ttl` | string (google-duration) | Optional. Input only. Client time-to-live. If specified, the backend will not accept new frames after this time. This field is input only. The derived expiration time is provided as output through the `expire_time` field. |
| `updateTime` | string (google-datetime) | Output only. Time when the discovery client was last updated. This value is not updated by heartbeats, to view the last heartbeat time please refer to the `heartbeat_time` field. |
| `version` | string | Output only. Client version, as reported in recent heartbeat. |

### `DiscoveryClient` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the discovery client was first created. |
| `description` | string | Optional. Free text description. Maximum length is 1000 characters. |
| `displayName` | string | Optional. Free text display name. Maximum length is 63 characters. |
| `errors` | `array<Status>` | Output only. Errors affecting client functionality. |
| `expireTime` | string (google-datetime) | Optional. Client expiration time in UTC. If specified, the backend will not accept new frames after this time. |
| `heartbeatTime` | string (google-datetime) | Output only. Last heartbeat time. Healthy clients are expected to send heartbeats regularly (normally every few minutes). |
| `labels` | `map<string, string>` | Optional. Labels as key value pairs. |
| `name` | string | Output only. Identifier. Full name of this discovery client. |
| `recommendedVersions` | `array<DiscoveryClientDiscoveryClientRecommendedVersion>` | Output only. The recommended versions of the discovery client. |
| `serviceAccount` | string | Required. Service account used by the discovery client for various operation. |
| `signalsEndpoint` | string | Output only. This field is intended for internal use. |
| `source` | string | Required. Full name of the source object associated with this discovery client. |
| `state` | string enum | Output only. Current state of the discovery client. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `OFFLINE`, `DEGRADED`, `EXPIRED`. |
| `ttl` | string (google-duration) | Optional. Input only. Client time-to-live. If specified, the backend will not accept new frames after this time. This field is input only. The derived expiration time is provided as output through the `expire_time` field. |
| `updateTime` | string (google-datetime) | Output only. Time when the discovery client was last updated. This value is not updated by heartbeats, to view the last heartbeat time please refer to the `heartbeat_time` field. |
| `version` | string | Output only. Client version, as reported in recent heartbeat. |

### `DiscoveryClientDiscoveryClientRecommendedVersion` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Output only. The URI of the discovery client version. |
| `version` | string | Output only. The version of the discovery client. |

### `DiskEntry` fields

| Field | Type | Description |
|---|---|---|
| `capacityBytes` | string (int64) | Disk capacity. |
| `diskLabel` | string | Disk label. |
| `diskLabelType` | string | Disk label type (e.g. BIOS/GPT) |
| `freeBytes` | string (int64) | Disk free space. |
| `hwAddress` | string | Disk hardware address (e.g. 0:1 for SCSI). |
| `interfaceType` | string enum | Disks interface type. Values: `INTERFACE_TYPE_UNSPECIFIED`, `IDE`, `SATA`, `SAS`, `SCSI`, `NVME`, `FC`, `ISCSI`. |
| `partitions` | DiskPartitionList | Partition layout. |
| `vmware` | VmwareDiskConfig | VMware disk details. |

### `DiskEntry` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `capacityBytes` | string (int64) | Disk capacity. |
| `diskLabel` | string | Disk label. |
| `diskLabelType` | string | Disk label type (e.g. BIOS/GPT) |
| `freeSpaceBytes` | string (int64) | Disk free space. |
| `hwAddress` | string | Disk hardware address (e.g. 0:1 for SCSI). |
| `interfaceType` | string | Disks interface type (e.g. SATA/SCSI) |
| `partitions` | DiskPartitionList | Partition layout. |
| `status` | string | Disk status (e.g. online). |
| `totalCapacityBytes` | string (int64) | Disk capacity. |
| `totalFreeBytes` | string (int64) | Disk free space. |

### `DiskEntryList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<DiskEntry>` (definitions by version: [`DiskEntry` (v1)](#diskentry), [`DiskEntry` (v1alpha1)](#diskentry-v1alpha1)) | Disk entries. |

### `DiskPartition` fields

| Field | Type | Description |
|---|---|---|
| `capacityBytes` | string (int64) | Partition capacity. |
| `fileSystem` | string | Partition file system. |
| `freeBytes` | string (int64) | Partition free space. |
| `mountPoint` | string | Mount point (Linux/Windows) or drive letter (Windows). |
| `subPartitions` | DiskPartitionList | Sub-partitions. |
| `type` | string | Partition type. |
| `uuid` | string | Partition UUID. |

### `DiskPartitionDetails` fields

| Field | Type | Description |
|---|---|---|
| `freeSpaceBytes` | string (int64) | Output only. Total free space of all partitions. |
| `partitions` | DiskPartitionList | Optional. List of partitions. |
| `totalCapacityBytes` | string (int64) | Output only. Total capacity of all partitions. |

### `DiskPartitionList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<DiskPartition>` | Partition entries. |

### `DiskUsageSample` fields

| Field | Type | Description |
|---|---|---|
| `averageIops` | number (float) | Optional. Average IOPS sampled over a short window. Must be non-negative. If read or write are set, the sum of read and write will override the value of the average_iops. |
| `averageReadIops` | number (float) | Optional. Average read IOPS sampled over a short window. Must be non-negative. If both read and write are zero they are ignored. |
| `averageWriteIops` | number (float) | Optional. Average write IOPS sampled over a short window. Must be non-negative. If both read and write are zero they are ignored. |

### `ErrorFrame` fields

| Field | Type | Description |
|---|---|---|
| `ingestionTime` | string (google-datetime) | Output only. Frame ingestion time. |
| `name` | string | Output only. The identifier of the ErrorFrame. |
| `originalFrame` | AssetFrame (definitions by version: [`AssetFrame` (v1)](#assetframe), [`AssetFrame` (v1alpha1)](#assetframe-v1alpha1)) | Output only. The frame that was originally reported. |
| `violations` | `array<FrameViolationEntry>` | Output only. All the violations that were detected for the frame. |

### `EstimatedUsage` fields

| Field | Type | Description |
|---|---|---|
| `estimatedCpuPercentage` | number (float) | Optional. Estimated CPU utilization percentage. Must be in the range \[1, 100\]. |
| `estimatedDiskPercentage` | number (float) | Optional. Estimated disk utilization percentage. Must be in the range \[1, 100\]. |
| `estimatedMemoryPercentage` | number (float) | Optional. Estimated memory utilization percentage. Must be in the range \[1, 100\]. |

### `ExecutionReport` fields

| Field | Type | Description |
|---|---|---|
| `executionErrors` | ValidationReport | Validation errors encountered during the execution of the import job. |
| `framesReported` | integer (int32) | Total number of asset frames reported for the import job. |
| `totalRowsCount` | integer (int32) | Output only. Total number of rows in the import job. |

### `ExecutionReport` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `executionErrors` | ValidationReport | Validation errors encountered during the execution of the import job. |
| `framesReported` | integer (int32) | Total number of asset frames reported for the import job. |
| `jobErrors` | `array<ImportError>` | List of job-level errors. Deprecated, use the job errors under execution_errors instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `executionErrors` (`execution_errors` in the description). |
| `totalRowsCount` | integer (int32) | Total number of rows in the import job. |

### `FileValidationReport` fields

| Field | Type | Description |
|---|---|---|
| `fileErrors` | `array<ImportError>` | List of file level errors. |
| `fileName` | string | The name of the file. |
| `partialReport` | boolean | Flag indicating that processing was aborted due to maximum number of errors. |
| `rowErrors` | `array<ImportRowError>` | Partial list of rows that encountered validation error. |

### `FitDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `fitLevel` | string enum | Output only. Fit level. Values: `FIT_LEVEL_UNSPECIFIED`, `FIT`, `NO_FIT`, `REQUIRES_EFFORT`. |

### `FrameViolationEntry` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field of the original frame where the violation occurred. |
| `violation` | string | A message describing the violation. |

### `Frames` fields

| Field | Type | Description |
|---|---|---|
| `framesData` | `array<AssetFrame>` (definitions by version: [`AssetFrame` (v1)](#assetframe), [`AssetFrame` (v1alpha1)](#assetframe-v1alpha1)) | A repeated field of asset data. |

### `FstabEntry` fields

| Field | Type | Description |
|---|---|---|
| `file` | string | The mount point for the filesystem. |
| `freq` | integer (int32) | Used by dump to determine which filesystems need to be dumped. |
| `mntops` | string | Mount options associated with the filesystem. |
| `passno` | integer (int32) | Used by the fsck(8) program to determine the order in which filesystem checks are done at reboot time. |
| `spec` | string | The block special device or remote filesystem to be mounted. |
| `vfstype` | string | The type of the filesystem. |

### `FstabEntryList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<FstabEntry>` | Fstab entries. |

### `GCSPayloadInfo` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | The import job format. Values: `IMPORT_JOB_FORMAT_UNSPECIFIED`, `IMPORT_JOB_FORMAT_CMDB` (deprecated, see Notes), `IMPORT_JOB_FORMAT_RVTOOLS_XLSX`, `IMPORT_JOB_FORMAT_RVTOOLS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AWS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AZURE_CSV`, `IMPORT_JOB_FORMAT_MANUAL_CSV`, `IMPORT_JOB_FORMAT_DATABASE_ZIP`. |
| `path` | string | The payload path in Google Cloud Storage. |

### `GenericInsight` fields

| Field | Type | Description |
|---|---|---|
| `additionalInformation` | `array<string>` | Output only. Additional information about the insight, each entry can be a logical entry and must make sense if it is displayed with line breaks between each entry. Text can contain md style links. |
| `defaultMessage` | string | Output only. In case message_code is not yet known by the client default_message will be the message to be used instead. |
| `messageId` | string (int64) | Output only. Represents a globally unique message id for this insight, can be used for localization purposes, in case message_code is not yet known by the client use default_message instead. |

### `GenericPlatformDetails` fields

| Field | Type | Description |
|---|---|---|
| `hyperthreading` | string enum | Whether the machine is hyperthreaded. Values: `HYPERTHREADING_STATUS_UNSPECIFIED`, `HYPERTHREADING_STATUS_DISABLED`, `HYPERTHREADING_STATUS_ENABLED`. |
| `location` | string | Free text representation of the machine location. The format of this field should not be relied on. Different VMs in the same location may have different string values for this field. |

### `Group` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the group was created. |
| `description` | string | Optional. The description of the group. |
| `displayName` | string | Optional. User-friendly display name. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `name` | string | Output only. The name of the group. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the group was last updated. |

### `GuestConfigDetails` fields

| Field | Type | Description |
|---|---|---|
| `fstab` | FstabEntryList | Mount list (Linux fstab). |
| `hosts` | HostsEntryList | Hosts file (/etc/hosts). |
| `issue` | string | OS issue (typically /etc/issue in Linux). |
| `nfsExports` | NfsExportList | NFS exports. |
| `selinuxMode` | string enum | Security-Enhanced Linux (SELinux) mode. Values: `SE_LINUX_MODE_UNSPECIFIED`, `SE_LINUX_MODE_DISABLED`, `SE_LINUX_MODE_PERMISSIVE`, `SE_LINUX_MODE_ENFORCING`. |

### `GuestConfigDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `fstab` | FstabEntryList | Mount list (Linux fstab). |
| `hosts` | HostsEntryList | Output only. Hosts file (/etc/hosts). |
| `issue` | string | OS issue (typically /etc/issue in Linux). |
| `nfsExports` | NfsExportList | NFS exports. |
| `selinux` | Selinux | SELinux details. |
| `selinuxMode` | string enum | Security-Enhanced Linux (SELinux) mode. Values: `SE_LINUX_MODE_UNSPECIFIED`, `SE_LINUX_MODE_DISABLED`, `SE_LINUX_MODE_PERMISSIVE`, `SE_LINUX_MODE_ENFORCING`. |

### `GuestInstalledApplication` fields

| Field | Type | Description |
|---|---|---|
| `applicationName` | string | Installed application name. |
| `installTime` | string (google-datetime) | The time when the application was installed. |
| `licenses` | `array<string>` | License strings associated with the installed application. |
| `path` | string | Source path. |
| `vendor` | string | Installed application vendor. |
| `version` | string | Installed application version. |

### `GuestInstalledApplication` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `applicationName` | string | Installed application name. |
| `installTime` | string (google-datetime) | The time when the application was installed. |
| `licenses` | `array<string>` | License strings associated with the installed application. |
| `name` | string | Installed application name. |
| `path` | string | Source path. |
| `time` | string | Date application was installed. |
| `vendor` | string | Installed application vendor. |
| `version` | string | Installed application version. |

### `GuestInstalledApplicationList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<GuestInstalledApplication>` (definitions by version: [`GuestInstalledApplication` (v1)](#guestinstalledapplication), [`GuestInstalledApplication` (v1alpha1)](#guestinstalledapplication-v1alpha1)) | Application entries. |

### `GuestOsDetails` fields

| Field | Type | Description |
|---|---|---|
| `config` | GuestConfigDetails (definitions by version: [`GuestConfigDetails` (v1)](#guestconfigdetails), [`GuestConfigDetails` (v1alpha1)](#guestconfigdetails-v1alpha1)) | OS and app configuration. |
| `family` | string enum | What family the OS belong to, if known. Values: `OS_FAMILY_UNKNOWN`, `OS_FAMILY_WINDOWS`, `OS_FAMILY_LINUX`, `OS_FAMILY_UNIX`. |
| `osName` | string | The name of the operating system. |
| `runtime` | GuestRuntimeDetails (definitions by version: [`GuestRuntimeDetails` (v1)](#guestruntimedetails), [`GuestRuntimeDetails` (v1alpha1)](#guestruntimedetails-v1alpha1)) | Runtime information. |
| `version` | string | The version of the operating system. |

### `GuestRuntimeDetails` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Domain, e.g. c.stratozone-development.internal. |
| `installedApps` | GuestInstalledApplicationList | Installed applications information. |
| `lastBootTime` | string (google-datetime) | Last time the OS was booted. |
| `machineName` | string | Machine name. |
| `network` | RuntimeNetworkInfo (definition for this version: [`RuntimeNetworkInfo` (v1)](./migrationcenter-2.md#runtimenetworkinfo)) | Runtime network information (connections, ports). |
| `openFileList` | OpenFileList | Open files information. |
| `processes` | RunningProcessList (definition for this version: [`RunningProcessList` (v1)](./migrationcenter-2.md#runningprocesslist)) | Running processes. |
| `services` | RunningServiceList (definition for this version: [`RunningServiceList` (v1)](./migrationcenter-2.md#runningservicelist)) | Running background services. |

### `GuestRuntimeDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Domain, e.g. c.stratozone-development.internal. |
| `installedApps` | GuestInstalledApplicationList | Installed applications information. |
| `lastBootTime` | string (google-datetime) | Last time the OS was booted. |
| `lastUptime` | Date | Date since last booted (last uptime date). |
| `machineName` | string | Machine name. |
| `networkInfo` | RuntimeNetworkInfo (definition for this version: [`RuntimeNetworkInfo` (v1alpha1)](./migrationcenter-2.md#runtimenetworkinfo-v1alpha1)) | Runtime network information (connections, ports). |
| `openFileList` | OpenFileList | Open files information. |
| `processes` | RunningProcessList (definition for this version: [`RunningProcessList` (v1alpha1)](./migrationcenter-2.md#runningprocesslist-v1alpha1)) | Running processes. |
| `services` | RunningServiceList (definition for this version: [`RunningServiceList` (v1alpha1)](./migrationcenter-2.md#runningservicelist-v1alpha1)) | Running background services. |

### `HostingProviderDetails` fields

| Field | Type | Description |
|---|---|---|
| `aws` | HostingProviderDetailsAws | Optional. The AWS platform details. |
| `createTime` | string (google-datetime) | Optional. The timestamp when resource was created in the hosting provider. |
| `displayName` | string | Optional. Display name of the asset. |
| `location` | ResourceLocation | Optional. Location of the asset. |
| `originalId` | string | Optional. Unique identifier for the asset in the hosting provider. |

### `HostingProviderDetailsAws` fields

| Field | Type | Description |
|---|---|---|
| `owningAccountId` | string | Optional. The AWS account ID owning the resource represented by this asset. |

### `HostsEntry` fields

| Field | Type | Description |
|---|---|---|
| `hostNames` | `array<string>` | List of host names / aliases. |
| `ip` | string | IP (raw, IPv4/6 agnostic). |

### `HostsEntryList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<HostsEntry>` | Hosts entries. |

### `ImportDataFile` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the file was created. |
| `displayName` | string | Optional. User-friendly display name. Maximum length is 63 characters. |
| `format` | string enum | Required. The payload format. Values: `IMPORT_JOB_FORMAT_UNSPECIFIED`, `IMPORT_JOB_FORMAT_RVTOOLS_XLSX`, `IMPORT_JOB_FORMAT_RVTOOLS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AWS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AZURE_CSV`, `IMPORT_JOB_FORMAT_STRATOZONE_CSV`, `IMPORT_JOB_FORMAT_DATABASE_ZIP`. |
| `name` | string | Output only. The name of the file. |
| `state` | string enum | Output only. The state of the import data file. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`. |
| `uploadFileInfo` | UploadFileInfo | Information about a file that is uploaded to a storage service. |

### `ImportDataFile` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the file was created. |
| `displayName` | string | Optional. User-friendly display name. Maximum length is 256 characters. |
| `format` | string enum | Required. The payload format. Values: `IMPORT_JOB_FORMAT_UNSPECIFIED`, `IMPORT_JOB_FORMAT_CMDB` (deprecated, see Notes), `IMPORT_JOB_FORMAT_RVTOOLS_XLSX`, `IMPORT_JOB_FORMAT_RVTOOLS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AWS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AZURE_CSV`, `IMPORT_JOB_FORMAT_MANUAL_CSV`, `IMPORT_JOB_FORMAT_DATABASE_ZIP`. |
| `name` | string | Output only. The name of the file. |
| `state` | string enum | Output only. The state of the import data file. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`. |
| `uploadFileInfo` | UploadFileInfo | Information about a file that is uploaded to a storage service. |

### `ImportError` fields

| Field | Type | Description |
|---|---|---|
| `errorDetails` | string | The error information. |
| `severity` | string enum | The severity of the error. Values: `SEVERITY_UNSPECIFIED`, `ERROR`, `WARNING`, `INFO`. |

### `ImportJob` fields

| Field | Type | Description |
|---|---|---|
| `assetSource` | string | Required. Reference to a source. |
| `completeTime` | string (google-datetime) | Output only. The timestamp when the import job was completed. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the import job was created. |
| `displayName` | string | Optional. User-friendly display name. Maximum length is 256 characters. |
| `executionReport` | ExecutionReport (definition for this version: [`ExecutionReport` (v1)](./migrationcenter-1.md#executionreport)) | Output only. The report with the results of running the import job. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `name` | string | Output only. The full name of the import job. |
| `state` | string enum | Output only. The state of the import job. Values: `IMPORT_JOB_STATE_UNSPECIFIED`, `IMPORT_JOB_STATE_PENDING`, `IMPORT_JOB_STATE_RUNNING`, `IMPORT_JOB_STATE_COMPLETED`, `IMPORT_JOB_STATE_FAILED`, `IMPORT_JOB_STATE_VALIDATING`, `IMPORT_JOB_STATE_FAILED_VALIDATION`, `IMPORT_JOB_STATE_READY`. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the import job was last updated. |
| `validationReport` | ValidationReport | Output only. The report with the validation results of the import job. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `migrationcenter` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/migrationcenter.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1.json, v1alpha1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Adapted from the Discovery document: `utcOffset` of `DateTime` is a `google.protobuf.Duration` (`format: google-duration`); the example `{ seconds: -14400 }` is the proto message form, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"-14400s"`.
- Deprecated: `BiosDetails.biosName` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use the `id` field instead."
- Deprecated: `ExecutionReport.jobErrors` (v1alpha1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated, use the job errors under execution_errors instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `executionErrors` (`execution_errors` in the description).
- Source: https://migrationcenter.googleapis.com/$discovery/rest?version=v1, https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
