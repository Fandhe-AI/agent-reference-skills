---
source:
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1
---

# Migration Center API message schemas (migrationcenter) (part 2/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/migrationcenter/`.

### `ImportJob` (v1alpha1)

- A resource that represents the background job that imports asset frames.
- Version: v1alpha1

### `ImportRowError`

- A resource that reports the import job errors at row level.
- Version: v1 (same fields in v1alpha1)

### `ImportRowErrorArchiveErrorDetails`

- Error details for an archive file.
- Version: v1 (same fields in v1alpha1)

### `ImportRowErrorCsvErrorDetails`

- Error details for a CSV file.
- Version: v1 (same fields in v1alpha1)

### `ImportRowErrorXlsxErrorDetails`

- Error details for an XLSX file.
- Version: v1 (same fields in v1alpha1)

### `InlinePayloadInfo`

- A resource that represents the inline import job payload.
- Version: v1alpha1

### `Insight`

- An insight about an asset.
- Version: v1

### `Insight` (v1alpha1)

- An insight about an asset.
- Version: v1alpha1

### `InsightList`

- Message containing insights list.
- Version: v1 (same fields in v1alpha1)

### `Issue`

- An issue associated with a migration.
- Version: v1alpha1

### `IssueCompatibilityIssue`

- Details about a compatibility issue.
- Version: v1alpha1

### `ListAssetsExportJobsResponse`

- Response message for listing assets export jobs.
- Version: v1 (same fields in v1alpha1)

### `ListAssetsResponse`

- Response message for listing assets.
- Version: v1 (same fields in v1alpha1)

### `ListDiscoveryClientsResponse`

- Response message for listing discovery clients.
- Version: v1 (same fields in v1alpha1)

### `ListErrorFramesResponse`

- A response for listing error frames.
- Version: v1 (same fields in v1alpha1)

### `ListGroupsResponse`

- A response for listing groups.
- Version: v1 (same fields in v1alpha1)

### `ListImportDataFilesResponse`

- Response for listing payload files of an import job.
- Version: v1 (same fields in v1alpha1)

### `ListImportJobsResponse`

- A response for listing import jobs.
- Version: v1 (same fields in v1alpha1)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1alpha1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1alpha1)

### `ListPreferenceSetsResponse`

- Response message for listing preference sets.
- Version: v1 (same fields in v1alpha1)

### `ListRelationsResponse`

- Response message for listing relations.
- Version: v1 (same fields in v1alpha1)

### `ListReportConfigsResponse`

- Response message for listing report configs.
- Version: v1 (same fields in v1alpha1)

### `ListReportExportJobsResponse`

- Response message for listing report export jobs.
- Version: v1alpha1

### `ListReportsResponse`

- Response message for listing Reports.
- Version: v1 (same fields in v1alpha1)

### `ListSourcesResponse`

- Response message for listing sources.
- Version: v1 (same fields in v1alpha1)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1alpha1)

### `MachineArchitectureDetails`

- Details of the machine architecture.
- Version: v1

### `MachineArchitectureDetails` (v1alpha1)

- Details of the machine architecture.
- Version: v1alpha1

### `MachineDetails`

- Details of a machine.
- Version: v1 (same fields in v1alpha1)

### `MachineDiskDetails`

- Details of machine disks.
- Version: v1

### `MachineDiskDetails` (v1alpha1)

- Details of machine disks.
- Version: v1alpha1

### `MachineNetworkDetails`

- Details of network adapters and settings.
- Version: v1

### `MachineNetworkDetails` (v1alpha1)

- Details of network adapters and settings.
- Version: v1alpha1

### `MachinePreferences`

- The type of machines to consider when calculating virtual machine migration insights and recommendations. Not all machine types are available in all zones and regions.
- Version: v1 (same fields in v1alpha1)

### `MachineSeries`

- A machine series, for a target product (e.g. Compute Engine, Google Cloud VMware Engine).
- Version: v1 (same fields in v1alpha1)

### `MemoryUsageSample`

- Memory usage sample.
- Version: v1 (same fields in v1alpha1)

### `MigrationInsight`

- An insight about potential migrations for an asset.
- Version: v1

### `MigrationInsight` (v1alpha1)

- An insight about potential migrations for an asset.
- Version: v1alpha1

### `Money`

- Represents an amount of money with its currency type.
- Version: v1 (same fields in v1alpha1)

### `MySqlPlugin`

- MySql plugin.
- Version: v1 (same fields in v1alpha1)

### `MySqlProperty`

- MySql property.
- Version: v1 (same fields in v1alpha1)

### `MySqlSchemaDetails`

- Specific details for a Mysql database.
- Version: v1 (same fields in v1alpha1)

### `MySqlStorageEngineDetails`

- Mysql storage engine tables.
- Version: v1 (same fields in v1alpha1)

### `MySqlVariable`

- MySql variable.
- Version: v1 (same fields in v1alpha1)

### `MysqlDatabaseDeployment`

- Specific details for a Mysql database deployment.
- Version: v1 (same fields in v1alpha1)

### `NetworkAdapterDetails`

- Details of network adapter.
- Version: v1 (same fields in v1alpha1)

### `NetworkAdapterList`

- List of network adapters.
- Version: v1

### `NetworkAdapterList` (v1alpha1)

- List of network adapters.
- Version: v1alpha1

### `NetworkAddress`

- Details of network address.
- Version: v1 (same fields in v1alpha1)

### `NetworkAddressList`

- List of allocated/assigned network addresses.
- Version: v1

### `NetworkAddressList` (v1alpha1)

- List of allocated/assigned network addresses.
- Version: v1alpha1

### `NetworkConnection`

- Version: v1

### `NetworkConnection` (v1alpha1)

- Version: v1alpha1

### `NetworkConnectionList`

- Network connection list.
- Version: v1 (same fields in v1alpha1)

### `NetworkUsageSample`

- Network usage sample. Values are across all network interfaces.
- Version: v1 (same fields in v1alpha1)

### `NfsExport`

- NFS export.
- Version: v1 (same fields in v1alpha1)

### `NfsExportList`

- NFS exports.
- Version: v1 (same fields in v1alpha1)

### `OpenFileDetails`

- Open file Information.
- Version: v1 (same fields in v1alpha1)

### `OpenFileList`

- Open file list.
- Version: v1 (same fields in v1alpha1)

### `OperatingSystemPricingPreferences`

- Pricing options for OS images.
- Version: v1alpha1

### `OperatingSystemPricingPreferencesOperatingSystemPricing`

- Pricing options of an OS image.
- Version: v1alpha1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1alpha1)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha1)

### `OutputFile`

- Contains a single output file.
- Version: v1 (same fields in v1alpha1)

### `OutputFileList`

- Contains a list of output files.
- Version: v1 (same fields in v1alpha1)

### `PayloadFile`

- Payload file for inline import job payload.
- Version: v1alpha1

### `PerformanceSample`

- Performance data sample.
- Version: v1 (same fields in v1alpha1)

### `PhysicalPlatformDetails`

- Platform specific details for Physical Machines.
- Version: v1 (same fields in v1alpha1)

### `PlatformDetails`

- Information about the platform.
- Version: v1 (same fields in v1alpha1)

### `PostgreSqlDatabaseDeployment`

- Specific details for a PostgreSQL database deployment.
- Version: v1 (same fields in v1alpha1)

### `PostgreSqlExtension`

- PostgreSql extension.
- Version: v1 (same fields in v1alpha1)

### `PostgreSqlProperty`

- PostgreSql property.
- Version: v1 (same fields in v1alpha1)

### `PostgreSqlSchemaDetails`

- Specific details for a PostgreSql schema.
- Version: v1 (same fields in v1alpha1)

### `PostgreSqlSetting`

- PostgreSql setting.
- Version: v1 (same fields in v1alpha1)

### `PreferenceSet`

- The preferences that apply to all assets in a given context.
- Version: v1

### `PreferenceSet` (v1alpha1)

- The preferences that apply to all assets in a given context.
- Version: v1alpha1

### `RegionPreferences`

- The user preferences relating to target regions.
- Version: v1 (same fields in v1alpha1)

### `Relation`

- Message representing a relation between 2 resource.
- Version: v1 (same fields in v1alpha1)

### `RemoveAssetsFromGroupRequest`

- A request to remove assets from a group.
- Version: v1 (same fields in v1alpha1)

### `Report`

- Report represents a point-in-time rendering of the ReportConfig results.
- Version: v1 (same fields in v1alpha1)

### `ReportAssetFramesResponse`

- A response to a call to `ReportAssetFrame`.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ReportConfig`

- The groups and associated preference sets on which we can generate reports.
- Version: v1 (same fields in v1alpha1)

### `ReportConfigGroupPreferenceSetAssignment`

- Represents a combination of a group with a preference set.
- Version: v1 (same fields in v1alpha1)

### `ReportExportExecution`

- Execution status of report export operation.
- Version: v1alpha1

### `ReportExportExecutionResult`

- Contains the result of the report export.
- Version: v1alpha1

### `ReportExportJob`

- Report export job message.
- Version: v1alpha1

### `ReportSummary`

- Describes the Summary view of a Report, which contains aggregated values for all the groups and preference sets included in this Report.
- Version: v1

### `ReportSummary` (v1alpha1)

- Describes the Summary view of a Report, which contains aggregated values for all the groups and preference sets included in this Report.
- Version: v1alpha1

### `ReportSummaryAssetAggregateStats`

- Aggregate statistics for a collection of assets.
- Version: v1

### `ReportSummaryAssetAggregateStats` (v1alpha1)

- Aggregate statistics for a collection of assets.
- Version: v1alpha1

### `ReportSummaryAssetAggregateStatsEstimatedUsageStats`

- Estimated usage stats for the assets in this collection.
- Version: v1alpha1

### `ReportSummaryChartData`

- Describes a collection of data points rendered as a Chart.
- Version: v1 (same fields in v1alpha1)

### `ReportSummaryChartDataDataPoint`

- Describes a single data point in the Chart.
- Version: v1 (same fields in v1alpha1)

### `ReportSummaryComputeEngineFinding`

- A set of findings that applies to assets destined for Compute Engine.
- Version: v1

### `ReportSummaryDatabaseFinding`

- DatabaseFinding contains an aggregate costs and shapes for a single database type.
- Version: v1alpha1

### `ReportSummaryGroupFinding`

- Summary Findings for a specific Group.
- Version: v1

### `ReportSummaryGroupFinding` (v1alpha1)

- Summary Findings for a specific Group.
- Version: v1alpha1

### `ReportSummaryGroupPreferenceSetFinding`

- Summary Findings for a specific Group/PreferenceSet combination.
- Version: v1

### `ReportSummaryGroupPreferenceSetFinding` (v1alpha1)

- Summary Findings for a specific Group/PreferenceSet combination.
- Version: v1alpha1

### `ReportSummaryHistogramChartData`

- A Histogram Chart shows a distribution of values into buckets, showing a count of values which fall into a bucket.
- Version: v1 (same fields in v1alpha1)

### `ReportSummaryHistogramChartDataBucket`

- A histogram bucket with a lower and upper bound, and a count of items with a field value between those bounds. The lower bound is inclusive and the upper bound is exclusive. Lower bound may be -infinity and upper bound may be infinity.
- Version: v1 (same fields in v1alpha1)

### `ReportSummaryMachineFinding`

- A set of findings that applies to assets of type Virtual/Physical Machine.
- Version: v1alpha1

### `ReportSummaryMachineSeriesAllocation`

- Represents a data point tracking the count of assets allocated for a specific Machine Series.
- Version: v1 (same fields in v1alpha1)

### `ReportSummarySoleTenantFinding`

- A set of findings that applies to assets destined for Sole-Tenant nodes.
- Version: v1 (same fields in v1alpha1)

### `ReportSummarySoleTenantNodeAllocation`

- Represents the assets allocated to a specific Sole-Tenant node type.
- Version: v1 (same fields in v1alpha1)

### `ReportSummaryUtilizationChartData`

- Utilization Chart is a specific type of visualization which displays a metric classified into "Used" and "Free" buckets.
- Version: v1 (same fields in v1alpha1)

### `ReportSummaryVMWareEngineFinding`

- A set of findings that applies to assets destined for VMWare Engine.
- Version: v1alpha1

### `ReportSummaryVMWareNode`

- A VMWare Engine Node
- Version: v1alpha1

### `ReportSummaryVMWareNodeAllocation`

- Represents assets allocated to a specific VMWare Node type.
- Version: v1alpha1

### `ReportSummaryVmwareEngineFinding`

- A set of findings that applies to assets destined for VMWare Engine.
- Version: v1

### `ReportSummaryVmwareNode`

- A VMWare Engine Node
- Version: v1

### `ReportSummaryVmwareNodeAllocation`

- Represents assets allocated to a specific VMWare Node type.
- Version: v1

### `ResourceLocation`

- Location of a resource.
- Version: v1alpha1

### `RunAssetsExportJobRequest`

- A request to run an assets export job.
- Version: v1 (same fields in v1alpha1)

### `RunAssetsExportJobResponse`

- Response message for running an assets export job.
- Version: v1 (same fields in v1alpha1)

### `RunImportJobRequest`

- A request to run an import job.
- Version: v1 (same fields in v1alpha1)

### `RunReportExportJobRequest`

- A request to run a report export job.
- Version: v1alpha1

### `RunReportExportJobResponse`

- Response message for running a report export job.
- Version: v1alpha1

### `RunningProcess`

- Guest OS running process details.
- Version: v1 (same fields in v1alpha1)

### `RunningProcessList`

- List of running guest OS processes.
- Version: v1

### `RunningProcessList` (v1alpha1)

- List of running guest OS processes.
- Version: v1alpha1

### `RunningService`

- Guest OS running service details.
- Version: v1

### `RunningService` (v1alpha1)

- Guest OS running service details.
- Version: v1alpha1

### `RunningServiceList`

- List of running guest OS services.
- Version: v1

### `RunningServiceList` (v1alpha1)

- List of running guest OS services.
- Version: v1alpha1

### `RuntimeNetworkInfo`

- Runtime networking information.
- Version: v1

### `RuntimeNetworkInfo` (v1alpha1)

- Runtime networking information.
- Version: v1alpha1

### `Selinux`

- SELinux details.
- Version: v1alpha1

### `SendDiscoveryClientHeartbeatRequest`

- A request to send a discovery client heartbeat.
- Version: v1 (same fields in v1alpha1)

### `Settings`

- Describes the Migration Center settings related to the project.
- Version: v1

### `Settings` (v1alpha1)

- Describes the Migration Center settings related to the project.
- Version: v1alpha1

### `SignedUri`

- Contains a signed URI.
- Version: v1 (same fields in v1alpha1)

### `SignedUriDestination`

- Signed URI destination configuration.
- Version: v1 (same fields in v1alpha1)

### `SignedUris`

- Contains a list of Signed URIs.
- Version: v1 (same fields in v1alpha1)

### `SoftwareInsight`

- An insight regarding software detected on an asset.
- Version: v1alpha1

### `SoleTenancyPreferences`

- Preferences concerning Sole Tenancy nodes and VMs.
- Version: v1

### `SoleTenancyPreferences` (v1alpha1)

- Preferences concerning Sole Tenancy nodes and VMs.
- Version: v1alpha1

### `SoleTenantNodeType`

- A Sole Tenant node type.
- Version: v1 (same fields in v1alpha1)

### `Source`

- Source represents an object from which asset information is streamed to Migration Center.
- Version: v1

### `Source` (v1alpha1)

- Source represents an object from which asset information is streamed to Migration Center.
- Version: v1alpha1

### Shape of `ImportJob` (v1alpha1)

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "assetSource": "string",
  "completeTime": "string (google-datetime)",
  "createTime": "string (google-datetime)",
  "displayName": "string",
  "executionReport": "ExecutionReport",
  "gcsPayload": "GCSPayloadInfo",
  "inlinePayload": "InlinePayloadInfo",
  "labels": "map<string, string>",
  "name": "string",
  "state": "string enum",
  "updateTime": "string (google-datetime)",
  "validationReport": "ValidationReport"
}
```

### Example `ImportJob` value (v1alpha1)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`gcsPayload`; see the table and Notes). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `ASSET_SOURCE`; replace it with your value.

```json
{
  "assetSource": "ASSET_SOURCE",
  "completeTime": "2026-01-01T00:00:00Z",
  "createTime": "2026-01-01T00:00:00Z",
  "displayName": "",
  "executionReport": {},
  "inlinePayload": {},
  "labels": {},
  "name": "",
  "state": "IMPORT_JOB_STATE_PENDING",
  "updateTime": "2026-01-01T00:00:00Z",
  "validationReport": {}
}
```

## Options / Props

### `ImportJob` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `assetSource` | string | Required. Reference to a source. |
| `completeTime` | string (google-datetime) | Output only. The timestamp when the import job was completed. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the import job was created. |
| `displayName` | string | User-friendly display name. Maximum length is 63 characters. |
| `executionReport` | ExecutionReport (definition for this version: [`ExecutionReport` (v1alpha1)](./migrationcenter-1.md#executionreport-v1alpha1)) | Output only. The report with the results of running the import job. |
| `gcsPayload` | GCSPayloadInfo | The payload is in Google Cloud Storage. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `inlinePayload` | InlinePayloadInfo | The payload is included in the request, mainly used for small import jobs. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `name` | string | Output only. The full name of the import job. |
| `state` | string enum | Output only. The state of the import job. Values: `IMPORT_JOB_STATE_UNSPECIFIED`, `IMPORT_JOB_STATE_PENDING`, `IMPORT_JOB_STATE_RUNNING`, `IMPORT_JOB_STATE_COMPLETED`, `IMPORT_JOB_STATE_FAILED`, `IMPORT_JOB_STATE_VALIDATING`, `IMPORT_JOB_STATE_FAILED_VALIDATION`, `IMPORT_JOB_STATE_READY`. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the import job was last updated. |
| `validationReport` | ValidationReport | Output only. The report with the validation results of the import job. |

### `ImportRowError` fields

| Field | Type | Description |
|---|---|---|
| `archiveError` | ImportRowErrorArchiveErrorDetails | Error details for an archive file. |
| `assetTitle` | string | Output only. The asset title. |
| `csvError` | ImportRowErrorCsvErrorDetails | Error details for a CSV file. |
| `errors` | `array<ImportError>` | The list of errors detected in the row. |
| `rowNumber` | integer (int32) | The row number where the error was detected. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `vmName` | string | The name of the VM in the row. |
| `vmUuid` | string | The VM UUID. |
| `xlsxError` | ImportRowErrorXlsxErrorDetails | Error details for an XLSX file. |

### `ImportRowErrorArchiveErrorDetails` fields

| Field | Type | Description |
|---|---|---|
| `csvError` | ImportRowErrorCsvErrorDetails | Error details for a CSV file. |
| `filePath` | string | Output only. The file path inside the archive where the error was detected. |

### `ImportRowErrorCsvErrorDetails` fields

| Field | Type | Description |
|---|---|---|
| `rowNumber` | integer (int32) | The row number where the error was detected. |

### `ImportRowErrorXlsxErrorDetails` fields

| Field | Type | Description |
|---|---|---|
| `rowNumber` | integer (int32) | The row number where the error was detected. |
| `sheet` | string | The name of the sheet where the error was detected. |

### `InlinePayloadInfo` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | The import job format. Values: `IMPORT_JOB_FORMAT_UNSPECIFIED`, `IMPORT_JOB_FORMAT_CMDB` (deprecated, see Notes), `IMPORT_JOB_FORMAT_RVTOOLS_XLSX`, `IMPORT_JOB_FORMAT_RVTOOLS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AWS_CSV`, `IMPORT_JOB_FORMAT_EXPORTED_AZURE_CSV`, `IMPORT_JOB_FORMAT_MANUAL_CSV`, `IMPORT_JOB_FORMAT_DATABASE_ZIP`. |
| `payload` | `array<PayloadFile>` | List of payload files. |

### `Insight` fields

| Field | Type | Description |
|---|---|---|
| `genericInsight` | GenericInsight | Output only. A generic insight about an asset. |
| `migrationInsight` | MigrationInsight (definition for this version: [`MigrationInsight` (v1)](#migrationinsight)) | Output only. An insight about potential migrations for an asset. |

### `Insight` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `genericInsight` | GenericInsight | Output only. A generic insight about an asset. |
| `migrationInsight` | MigrationInsight (definition for this version: [`MigrationInsight` (v1alpha1)](#migrationinsight-v1alpha1)) | Output only. An insight about potential migrations for an asset. |
| `softwareInsight` | SoftwareInsight | Output only. An insight regarding software detected on an asset. |

### `InsightList` fields

| Field | Type | Description |
|---|---|---|
| `insights` | `array<Insight>` (definitions by version: [`Insight` (v1)](#insight), [`Insight` (v1alpha1)](#insight-v1alpha1)) | Output only. Insights of the list. |
| `updateTime` | string (google-datetime) | Output only. Update timestamp. |

### `Issue` fields

| Field | Type | Description |
|---|---|---|
| `compatibilityIssue` | IssueCompatibilityIssue | Output only. Details about a compatibility issue. |
| `description` | string | Output only. English description of the issue. |
| `issueCode` | string | Output only. Unique identifier for this issue type. |

### `IssueCompatibilityIssue` fields

| Field | Type | Description |
|---|---|---|
| `associatedObject` | string | Output only. Name of the object associated with this compatibility issue relative to the relevant asset. Does not represent a fully qualified resource name and is not intended for programmatic use. |
| `associatedObjectType` | string enum | Output only. Type of object associated with this migration compatibility issue. Values: `OBJECT_TYPE_UNSPECIFIED`, `DATABASE_DEPLOYMENT`, `DATABASE`, `SCHEMA`. |
| `associatedValue` | string | Output only. A string representation of actual value associated with this issue. Some values may contain aggregated information, such as a flag name and the actual value assigned to it. |
| `category` | string enum | Output only. Category of this compatibility issue. Values: `CATEGORY_UNSPECIFIED`, `DATABASE_FLAG`, `DATABASE_FEATURE`. |

### `ListAssetsExportJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assetsExportJobs` | `array<AssetsExportJob>` | Output only. The list of assets export jobs. |
| `nextPageToken` | string | Output only. A token identifying a page of results the server should return. |

### `ListAssetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assets` | `array<Asset>` (definitions by version: [`Asset` (v1)](./migrationcenter-1.md#asset), [`Asset` (v1alpha1)](./migrationcenter-1.md#asset-v1alpha1)) | A list of assets. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListDiscoveryClientsResponse` fields

| Field | Type | Description |
|---|---|---|
| `discoveryClients` | `array<DiscoveryClient>` (definitions by version: [`DiscoveryClient` (v1)](./migrationcenter-1.md#discoveryclient), [`DiscoveryClient` (v1alpha1)](./migrationcenter-1.md#discoveryclient-v1alpha1)) | List of discovery clients. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListErrorFramesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorFrames` | `array<ErrorFrame>` | The list of error frames. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `groups` | `array<Group>` | The list of Group |
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListImportDataFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `importDataFiles` | `array<ImportDataFile>` (definitions by version: [`ImportDataFile` (v1)](./migrationcenter-1.md#importdatafile), [`ImportDataFile` (v1alpha1)](./migrationcenter-1.md#importdatafile-v1alpha1)) | The list of import data files. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListImportJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `importJobs` | `array<ImportJob>` (definitions by version: [`ImportJob` (v1)](./migrationcenter-1.md#importjob), [`ImportJob` (v1alpha1)](#importjob-v1alpha1)) | The list of import jobs. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListPreferenceSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `preferenceSets` | `array<PreferenceSet>` (definitions by version: [`PreferenceSet` (v1)](#preferenceset), [`PreferenceSet` (v1alpha1)](#preferenceset-v1alpha1)) | The list of PreferenceSets |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListRelationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `relations` | `array<Relation>` | A list of relations. |

### `ListReportConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `reportConfigs` | `array<ReportConfig>` | A list of report configs. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListReportExportJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. A token identifying a page of results the server should return. |
| `reportExportJobs` | `array<ReportExportJob>` | Output only. The list of report export jobs. |

### `ListReportsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `reports` | `array<Report>` | The list of Reports. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListSourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `sources` | `array<Source>` (definitions by version: [`Source` (v1)](#source), [`Source` (v1alpha1)](#source-v1alpha1)) | The list of sources. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `MachineArchitectureDetails` fields

| Field | Type | Description |
|---|---|---|
| `bios` | BiosDetails (definition for this version: [`BiosDetails` (v1)](./migrationcenter-1.md#biosdetails)) | BIOS Details. |
| `cpuArchitecture` | string | CPU architecture, e.g., "x64-based PC", "x86_64", "i686" etc. |
| `cpuManufacturer` | string | Optional. CPU manufacturer, e.g., "Intel", "AMD". |
| `cpuName` | string | CPU name, e.g., "Intel Xeon E5-2690", "AMD EPYC 7571" etc. |
| `cpuSocketCount` | integer (int32) | Number of processor sockets allocated to the machine. |
| `cpuThreadCount` | integer (int32) | Deprecated: use MachineDetails.core_count instead. Number of CPU threads allocated to the machine. |
| `firmwareType` | string enum | Firmware type. Values: `FIRMWARE_TYPE_UNSPECIFIED`, `BIOS`, `EFI`. |
| `hyperthreading` | string enum | CPU hyper-threading support. Values: `CPU_HYPER_THREADING_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `vendor` | string | Hardware vendor. |

### `MachineArchitectureDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `bios` | BiosDetails (definition for this version: [`BiosDetails` (v1alpha1)](./migrationcenter-1.md#biosdetails-v1alpha1)) | BIOS Details. |
| `cpuArchitecture` | string | CPU architecture, e.g., "x64-based PC", "x86_64", "i686" etc. |
| `cpuManufacturer` | string | Optional. CPU manufacturer, e.g., "Intel", "AMD". |
| `cpuName` | string | CPU name, e.g., "Intel Xeon E5-2690", "AMD EPYC 7571" etc. |
| `cpuSocketCount` | integer (int32) | Number of processor sockets allocated to the machine. |
| `firmwareType` | string enum | Firmware type. Values: `FIRMWARE_TYPE_UNSPECIFIED`, `BIOS`, `EFI`. |
| `hyperthreading` | string enum | CPU hyper-threading support. Values: `CPU_HYPER_THREADING_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `vendor` | string | Hardware vendor. |

### `MachineDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | MachineArchitectureDetails (definitions by version: [`MachineArchitectureDetails` (v1)](#machinearchitecturedetails), [`MachineArchitectureDetails` (v1alpha1)](#machinearchitecturedetails-v1alpha1)) | Architecture details (vendor, CPU architecture). |
| `coreCount` | integer (int32) | Number of logical CPU cores in the machine. Must be non-negative. |
| `createTime` | string (google-datetime) | Machine creation time. |
| `diskPartitions` | DiskPartitionDetails | Optional. Disk partitions details. Note: Partitions are not necessarily mounted on local disks and therefore might not have a one-to-one correspondence with local disks. |
| `disks` | MachineDiskDetails (definitions by version: [`MachineDiskDetails` (v1)](#machinediskdetails), [`MachineDiskDetails` (v1alpha1)](#machinediskdetails-v1alpha1)) | Disk details. |
| `guestOs` | GuestOsDetails | Guest OS information. |
| `machineName` | string | Machine name. |
| `memoryMb` | integer (int32) | The amount of memory in the machine. Must be non-negative. |
| `network` | MachineNetworkDetails (definitions by version: [`MachineNetworkDetails` (v1)](#machinenetworkdetails), [`MachineNetworkDetails` (v1alpha1)](#machinenetworkdetails-v1alpha1)) | Network details. |
| `platform` | PlatformDetails | Platform specific information. |
| `powerState` | string enum | Power state of the machine. Values: `POWER_STATE_UNSPECIFIED`, `PENDING`, `ACTIVE`, `SUSPENDING`, `SUSPENDED`, `DELETING`, `DELETED`. |
| `uuid` | string | Machine unique identifier. |

### `MachineDiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `disks` | DiskEntryList | List of disks. |
| `totalCapacityBytes` | string (int64) | Disk total Capacity. |
| `totalFreeBytes` | string (int64) | Total disk free space. |

### `MachineDiskDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `disks` | DiskEntryList | List of disks. |
| `rawScanResult` | string | Raw disk scan result. This field is intended for human inspection. The format of this field may be lsblk output or any another raw output. The exact format may change without notice and should not be relied upon. |
| `totalCapacityBytes` | string (int64) | Disk total Capacity. |
| `totalFreeBytes` | string (int64) | Total disk free space. |

### `MachineNetworkDetails` fields

| Field | Type | Description |
|---|---|---|
| `adapters` | NetworkAdapterList (definition for this version: [`NetworkAdapterList` (v1)](#networkadapterlist)) | List of network adapters. |
| `defaultGateway` | string | Optional. Default gateway address. |
| `primaryIpAddress` | string | The primary IP address of the machine. |
| `primaryMacAddress` | string | MAC address of the machine. This property is used to uniqly identify the machine. |
| `publicIpAddress` | string | The public IP address of the machine. |

### `MachineNetworkDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `defaultGateway` | string | Default gateway address. |
| `networkAdapters` | NetworkAdapterList (definition for this version: [`NetworkAdapterList` (v1alpha1)](#networkadapterlist-v1alpha1)) | List of network adapters. |
| `primaryIpAddress` | string | The primary IP address of the machine. |
| `primaryMacAddress` | string | MAC address of the machine. This property is used to uniqly identify the machine. |
| `publicIpAddress` | string | The public IP address of the machine. |

### `MachinePreferences` fields

| Field | Type | Description |
|---|---|---|
| `allowedMachineSeries` | `array<MachineSeries>` | Compute Engine machine series to consider for insights and recommendations. If empty, no restriction is applied on the machine series. |

### `MachineSeries` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Code to identify a machine series. Consult this for more details on the available series for Compute Engine: https://cloud.google.com/compute/docs/machine-resource#machine_type_comparison Consult this for more details on the available series for Google Cloud VMware Engine: https://cloud.google.com/vmware-engine/pricing |

### `MemoryUsageSample` fields

| Field | Type | Description |
|---|---|---|
| `utilizedPercentage` | number (float) | Percentage of system memory utilized. Must be in the interval \[0, 100\]. |

### `MigrationInsight` fields

| Field | Type | Description |
|---|---|---|
| `computeEngineTarget` | ComputeEngineMigrationTarget | Output only. A Google Compute Engine target. |
| `fit` | FitDescriptor | Output only. Description of how well the asset this insight is associated with fits the proposed migration. |

### `MigrationInsight` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `cloudDatabaseTarget` | CloudDatabaseMigrationTarget | Output only. A Cloud database migration target. |
| `computeEngineSoleTenantTarget` | ComputeEngineSoleTenantMigrationTarget | Output only. A Google Compute Engine Sole Tenant target. |
| `computeEngineTarget` | ComputeEngineMigrationTarget | Output only. A Google Compute Engine target. |
| `fit` | FitDescriptor | Output only. Description of how well the asset this insight is associated with fits the proposed migration. |
| `gkeTarget` | GoogleKubernetesEngineMigrationTarget | Output only. A Google Kubernetes Engine target. |
| `issues` | `array<Issue>` | Output only. Issues associated with this migration. |
| `vmwareEngineTarget` | VmwareEngineMigrationTarget | Output only. A VMWare Engine target. |

### `Money` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

### `MySqlPlugin` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Required. The plugin is active. |
| `plugin` | string | Required. The plugin name. |
| `version` | string | Required. The plugin version. |

### `MySqlProperty` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Required. The property is enabled. |
| `numericValue` | string (int64) | Required. The property numeric value. |
| `property` | string | Required. The property name. |

### `MySqlSchemaDetails` fields

| Field | Type | Description |
|---|---|---|
| `storageEngines` | `array<MySqlStorageEngineDetails>` | Optional. Mysql storage engine tables. |

### `MySqlStorageEngineDetails` fields

| Field | Type | Description |
|---|---|---|
| `encryptedTableCount` | integer (int32) | Optional. The number of encrypted tables. |
| `engine` | string enum | Required. The storage engine. Values: `ENGINE_UNSPECIFIED`, `INNODB`, `MYISAM`, `MEMORY`, `CSV`, `ARCHIVE`, `BLACKHOLE`, `NDB`, `MERGE`, `FEDERATED`, `EXAMPLE`, `OTHER`. |
| `tableCount` | integer (int32) | Optional. The number of tables. |

### `MySqlVariable` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | Required. The variable category. |
| `value` | string | Required. The variable value. |
| `variable` | string | Required. The variable name. |

### `MysqlDatabaseDeployment` fields

| Field | Type | Description |
|---|---|---|
| `plugins` | `array<MySqlPlugin>` | Optional. List of MySql plugins. |
| `properties` | `array<MySqlProperty>` | Optional. List of MySql properties. |
| `resourceGroupsCount` | integer (int32) | Optional. Number of resource groups. |
| `variables` | `array<MySqlVariable>` | Optional. List of MySql variables. |

### `NetworkAdapterDetails` fields

| Field | Type | Description |
|---|---|---|
| `adapterType` | string | Network adapter type (e.g. VMXNET3). |
| `addresses` | NetworkAddressList (definitions by version: [`NetworkAddressList` (v1)](#networkaddresslist), [`NetworkAddressList` (v1alpha1)](#networkaddresslist-v1alpha1)) | NetworkAddressList |
| `macAddress` | string | MAC address. |

### `NetworkAdapterList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<NetworkAdapterDetails>` | Network adapter entries. |

### `NetworkAdapterList` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<NetworkAdapterDetails>` | Network adapter entries. |
| `networkAdapters` | `array<NetworkAdapterDetails>` | Network adapter descriptions. |

### `NetworkAddress` fields

| Field | Type | Description |
|---|---|---|
| `assignment` | string enum | Whether DHCP is used to assign addresses. Values: `ADDRESS_ASSIGNMENT_UNSPECIFIED`, `ADDRESS_ASSIGNMENT_STATIC`, `ADDRESS_ASSIGNMENT_DHCP`. |
| `bcast` | string | Broadcast address. |
| `fqdn` | string | Fully qualified domain name. |
| `ipAddress` | string | Assigned or configured IP Address. |
| `subnetMask` | string | Subnet mask. |

### `NetworkAddressList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<NetworkAddress>` | Network address entries. |

### `NetworkAddressList` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `addresses` | `array<NetworkAddress>` | Network address entries. |
| `entries` | `array<NetworkAddress>` | Network address entries. |

### `NetworkConnection` fields

| Field | Type | Description |
|---|---|---|
| `localIpAddress` | string | Local IP address. |
| `localPort` | integer (int32) | Local port. |
| `pid` | string (int64) | Process ID. |
| `processName` | string | Process or service name. |
| `protocol` | string | Connection protocol (e.g. TCP/UDP). |
| `remoteIpAddress` | string | Remote IP address. |
| `remotePort` | integer (int32) | Remote port. |
| `state` | string enum | Network connection state. Values: `STATE_UNSPECIFIED`, `OPENING`, `OPEN`, `LISTEN`, `CLOSING`, `CLOSED`. |

### `NetworkConnection` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `localIpAddress` | string | Local IP address. |
| `localPort` | integer (int32) | Local port. |
| `pid` | string (int64) | Process ID. |
| `processName` | string | Process or service name. |
| `protocol` | string | Connection protocol (e.g. TCP/UDP). |
| `remoteIpAddress` | string | Remote IP address. |
| `remotePort` | integer (int32) | Remote port. |
| `state` | string | Connection state (e.g. CONNECTED). |

### `NetworkConnectionList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<NetworkConnection>` (definitions by version: [`NetworkConnection` (v1)](#networkconnection), [`NetworkConnection` (v1alpha1)](#networkconnection-v1alpha1)) | Network connection entries. |

### `NetworkUsageSample` fields

| Field | Type | Description |
|---|---|---|
| `averageEgressBps` | number (float) | Average network egress in B/s sampled over a short window. Must be non-negative. |
| `averageIngressBps` | number (float) | Average network ingress in B/s sampled over a short window. Must be non-negative. |

### `NfsExport` fields

| Field | Type | Description |
|---|---|---|
| `exportDirectory` | string | The directory being exported. |
| `hosts` | `array<string>` | The hosts or networks to which the export is being shared. |

### `NfsExportList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<NfsExport>` | NFS export entries. |

### `OpenFileDetails` fields

| Field | Type | Description |
|---|---|---|
| `command` | string | Opened file command. |
| `filePath` | string | Opened file file path. |
| `fileType` | string | Opened file file type. |
| `user` | string | Opened file user. |

### `OpenFileList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<OpenFileDetails>` | Open file details entries. |

### `OperatingSystemPricingPreferences` fields

| Field | Type | Description |
|---|---|---|
| `rhel` | OperatingSystemPricingPreferencesOperatingSystemPricing | Optional. Pricing options for RHEL images. |
| `sles` | OperatingSystemPricingPreferencesOperatingSystemPricing | Optional. Pricing options for SLES images. |
| `slesForSap` | OperatingSystemPricingPreferencesOperatingSystemPricing | Optional. Pricing options for SLES for SAP images. |
| `windows` | OperatingSystemPricingPreferencesOperatingSystemPricing | Optional. Pricing options for Windows images. No commitment plans are available, set it to unspecified. |

### `OperatingSystemPricingPreferencesOperatingSystemPricing` fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Optional. The plan of commitments for committed use discounts (CUD). Values: `COMMITMENT_PLAN_UNSPECIFIED`, `COMMITMENT_PLAN_ON_DEMAND`, `COMMITMENT_PLAN_1_YEAR`, `COMMITMENT_PLAN_3_YEAR`. |
| `licenseType` | string enum | Optional. License type for premium images (RHEL, RHEL for SAP, SLES, SLES for SAP, Windows Server). Values: `LICENSE_TYPE_UNSPECIFIED`, `LICENSE_TYPE_DEFAULT`, `LICENSE_TYPE_BRING_YOUR_OWN_LICENSE`. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `OutputFile` fields

| Field | Type | Description |
|---|---|---|
| `csvOutputFile` | CsvOutputFile | Output only. CSV output file. |
| `fileSizeBytes` | string (int64) | Output only. File size in bytes. |
| `xlsxOutputFile` | XlsxOutputFile | Output only. XLSX output file. |

### `OutputFileList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<OutputFile>` | Output only. List of output files. |

### `PayloadFile` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The file data. |
| `name` | string | The file name. |

### `PerformanceSample` fields

| Field | Type | Description |
|---|---|---|
| `cpu` | CpuUsageSample | CPU usage sample. |
| `disk` | DiskUsageSample | Disk usage sample. |
| `memory` | MemoryUsageSample | Memory usage sample. |
| `network` | NetworkUsageSample | Network usage sample. |
| `sampleTime` | string (google-datetime) | Time the sample was collected. If omitted, the frame report time will be used. |

### `PhysicalPlatformDetails` fields

| Field | Type | Description |
|---|---|---|
| `hyperthreading` | string enum | Whether the machine is hyperthreaded. Values: `HYPERTHREADING_STATUS_UNSPECIFIED`, `HYPERTHREADING_STATUS_DISABLED`, `HYPERTHREADING_STATUS_ENABLED`. |
| `location` | string | Free text representation of the machine location. The format of this field should not be relied on. Different machines in the same location may have different string values for this field. |

### `PlatformDetails` fields

| Field | Type | Description |
|---|---|---|
| `awsEc2Details` | AwsEc2PlatformDetails | AWS EC2 specific details. |
| `azureVmDetails` | AzureVmPlatformDetails | Azure VM specific details. |
| `genericDetails` | GenericPlatformDetails | Generic platform details. |
| `physicalDetails` | PhysicalPlatformDetails | Physical machines platform details. |
| `vmwareDetails` | VmwarePlatformDetails | VMware specific details. |

### `PostgreSqlDatabaseDeployment` fields

| Field | Type | Description |
|---|---|---|
| `properties` | `array<PostgreSqlProperty>` | Optional. List of PostgreSql properties. |
| `settings` | `array<PostgreSqlSetting>` | Optional. List of PostgreSql settings. |

### `PostgreSqlExtension` fields

| Field | Type | Description |
|---|---|---|
| `extension` | string | Required. The extension name. |
| `version` | string | Required. The extension version. |

### `PostgreSqlProperty` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Required. The property is enabled. |
| `numericValue` | string (int64) | Required. The property numeric value. |
| `property` | string | Required. The property name. |

### `PostgreSqlSchemaDetails` fields

| Field | Type | Description |
|---|---|---|
| `foreignTablesCount` | integer (int32) | Optional. PostgreSql foreign tables. |
| `postgresqlExtensions` | `array<PostgreSqlExtension>` | Optional. PostgreSql extensions. |

### `PostgreSqlSetting` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Required. The setting boolean value. |
| `intValue` | string (int64) | Required. The setting int value. |
| `realValue` | number (float) | Required. The setting real value. |
| `setting` | string | Required. The setting name. |
| `source` | string | Required. The setting source. |
| `stringValue` | string | Required. The setting string value. Notice that enum values are stored as strings. |
| `unit` | string | Optional. The setting unit. |

### `PreferenceSet` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the preference set was created. |
| `description` | string | A description of the preference set. |
| `displayName` | string | User-friendly display name. Maximum length is 63 characters. |
| `name` | string | Output only. Name of the preference set. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the preference set was last updated. |
| `virtualMachinePreferences` | VirtualMachinePreferences (definition for this version: [`VirtualMachinePreferences` (v1)](./migrationcenter-3.md#virtualmachinepreferences)) | Optional. A set of preferences that applies to all virtual machines in the context. |

### `PreferenceSet` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the preference set was created. |
| `databasePreferences` | DatabasePreferences | Optional. A set of preferences that applies to all databases in the context. |
| `description` | string | A description of the preference set. |
| `displayName` | string | User-friendly display name. Maximum length is 63 characters. |
| `name` | string | Output only. Name of the PreferenceSet. |
| `regionPreferences` | RegionPreferences | Optional. Region preferences for assets using this preference set. If you are unsure which value to set, the migration service API region is often a good value to start with. If unspecified, VirtualMachinePreferences.RegionPreferences is used. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the preference set was last updated. |
| `virtualMachinePreferences` | VirtualMachinePreferences (definition for this version: [`VirtualMachinePreferences` (v1alpha1)](./migrationcenter-3.md#virtualmachinepreferences-v1alpha1)) | A set of preferences that applies to all virtual machines in the context. |

### `RegionPreferences` fields

| Field | Type | Description |
|---|---|---|
| `preferredRegions` | `array<string>` | A list of preferred regions, ordered by the most preferred region first. Set only valid Google Cloud region names. See https://cloud.google.com/compute/docs/regions-zones for available regions. |

### `Relation` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the relation was created. |
| `dstAsset` | string | Output only. The destination asset name in the relation. |
| `name` | string | Output only. Identifier. The identifier of the relation. |
| `srcAsset` | string | Output only. The source asset name in the relation. |
| `type` | string enum | Optional. The type of the relation. Values: `TYPE_UNSPECIFIED`, `LOGICAL_DATABASE`, `DATABASE_DEPLOYMENT_HOSTING_SERVER`. |

### `RemoveAssetsFromGroupRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | Optional. When this value is set to `false` and one of the given assets is not an existing member of the group, the operation fails with a `Not Found` error. When set to `true` this situation is silently ignored by the server. Default value is `false`. |
| `assets` | AssetList | Required. List of assets to be removed. The maximum number of assets that can be removed in a single request is 1000. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `Report` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation timestamp. |
| `description` | string | Free-text description. |
| `displayName` | string | User-friendly display name. Maximum length is 63 characters. |
| `name` | string | Output only. Name of resource. |
| `state` | string enum | Report creation state. Values: `STATE_UNSPECIFIED`, `PENDING`, `SUCCEEDED`, `FAILED`. |
| `summary` | ReportSummary (definitions by version: [`ReportSummary` (v1)](#reportsummary), [`ReportSummary` (v1alpha1)](#reportsummary-v1alpha1)) | Output only. Summary view of the Report. |
| `type` | string enum | Report type. Values: `TYPE_UNSPECIFIED`, `TOTAL_COST_OF_OWNERSHIP`. |
| `updateTime` | string (google-datetime) | Output only. Last update timestamp. |

### `ReportConfig` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the resource was created. |
| `description` | string | Free-text description. |
| `displayName` | string | User-friendly display name. Maximum length is 63 characters. |
| `groupPreferencesetAssignments` | `array<ReportConfigGroupPreferenceSetAssignment>` | Required. Collection of combinations of groups and preference sets. |
| `name` | string | Output only. Name of resource. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the resource was last updated. |

### `ReportConfigGroupPreferenceSetAssignment` fields

| Field | Type | Description |
|---|---|---|
| `group` | string | Required. Name of the group. |
| `preferenceSet` | string | Required. Name of the Preference Set. |

### `ReportExportExecution` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. Completion time of the export. |
| `executionId` | string | Output only. Globally unique identifier of the execution. |
| `expireTime` | string (google-datetime) | Output only. Expiration time for the export and artifacts. |
| `progressPercentage` | integer (int32) | Output only. Represents the progress of the execution. It reaches 100 when the execution is successfully completed. When the execution finishes with a failure, the progress is set to 0. |
| `result` | ReportExportExecutionResult | Output only. Result of the export execution. |
| `startTime` | string (google-datetime) | Output only. Execution start timestamp. |

### `ReportExportExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | Output only. Error encountered during export. |
| `outputFiles` | OutputFileList | Output only. List of output files. |
| `signedUris` | SignedUris | Output only. Signed URLs for downloading export artifacts. |

### `ReportExportJob` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. Identifier. Resource name. |
| `recentExecutions` | `array<ReportExportExecution>` | Output only. Recent not expired executions of the export report job. |
| `signedUriDestination` | SignedUriDestination | Export with a SignedUri. |

### `ReportSummary` fields

| Field | Type | Description |
|---|---|---|
| `allAssetsStats` | ReportSummaryAssetAggregateStats (definition for this version: [`ReportSummaryAssetAggregateStats` (v1)](#reportsummaryassetaggregatestats)) | Aggregate statistics for all the assets across all the groups. |
| `groupFindings` | `array<ReportSummaryGroupFinding>` (definition for this version: [`ReportSummaryGroupFinding` (v1)](#reportsummarygroupfinding)) | Findings for each Group included in this report. |

### `ReportSummary` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `allAssetsStats` | ReportSummaryAssetAggregateStats (definition for this version: [`ReportSummaryAssetAggregateStats` (v1alpha1)](#reportsummaryassetaggregatestats-v1alpha1)) | Aggregate statistics for unique assets across all the groups. |
| `databaseStats` | ReportSummaryAssetAggregateStats (definition for this version: [`ReportSummaryAssetAggregateStats` (v1alpha1)](#reportsummaryassetaggregatestats-v1alpha1)) | Output only. Aggregate statistics for unique database assets across all the groups. |
| `groupFindings` | `array<ReportSummaryGroupFinding>` (definition for this version: [`ReportSummaryGroupFinding` (v1alpha1)](#reportsummarygroupfinding-v1alpha1)) | Findings for each Group included in this report. |
| `virtualMachineStats` | ReportSummaryAssetAggregateStats (definition for this version: [`ReportSummaryAssetAggregateStats` (v1alpha1)](#reportsummaryassetaggregatestats-v1alpha1)) | Output only. Aggregate statistics for unique virtual machine assets across all the groups. |

### `ReportSummaryAssetAggregateStats` fields

| Field | Type | Description |
|---|---|---|
| `coreCountHistogram` | ReportSummaryHistogramChartData | Histogram showing a distribution of logical CPU core counts. |
| `memoryBytesHistogram` | ReportSummaryHistogramChartData | Histogram showing a distribution of memory sizes. |
| `memoryUtilizationChart` | ReportSummaryUtilizationChartData | Total memory split into Used/Free buckets. |
| `operatingSystem` | ReportSummaryChartData | Count of assets grouped by Operating System families. |
| `softwareInstances` | ReportSummaryChartData | Output only. Count of assets grouped by software name. Only present for virtual machines. |
| `storageBytesHistogram` | ReportSummaryHistogramChartData | Histogram showing a distribution of storage sizes. |
| `storageUtilizationChart` | ReportSummaryUtilizationChartData | Total memory split into Used/Free buckets. |
| `totalAssets` | string (int64) | Count of the number of unique assets in this collection. |
| `totalCores` | string (int64) | Sum of the CPU core count of all the assets in this collection. |
| `totalMemoryBytes` | string (int64) | Sum of the memory in bytes of all the assets in this collection. |
| `totalStorageBytes` | string (int64) | Sum of persistent storage in bytes of all the assets in this collection. |

### `ReportSummaryAssetAggregateStats` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `assetAge` | ReportSummaryChartData | Count of assets grouped by age. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `coreCountHistogram` | ReportSummaryHistogramChartData | Histogram showing a distribution of logical CPU core counts. |
| `databaseTypes` | ReportSummaryChartData | Output only. Count of assets grouped by database type. Keys here are taken from DatabaseType enum. Only present for databases. |
| `estimatedUsageStats` | ReportSummaryAssetAggregateStatsEstimatedUsageStats | Output only. Estimated usage stats for the assets in this collection. |
| `memoryBytesHistogram` | ReportSummaryHistogramChartData | Histogram showing a distribution of memory sizes. |
| `memoryUtilization` | ReportSummaryChartData | Total memory split into Used/Free buckets. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `memoryUtilizationChart` | ReportSummaryUtilizationChartData | Total memory split into Used/Free buckets. |
| `operatingSystem` | ReportSummaryChartData | Count of assets grouped by Operating System families. Only present for virtual machines. |
| `softwareInstances` | ReportSummaryChartData | Output only. Count of assets grouped by software name. Only present for virtual machines. |
| `storageBytesHistogram` | ReportSummaryHistogramChartData | Histogram showing a distribution of storage sizes. |
| `storageUtilization` | ReportSummaryChartData | Total storage split into Used/Free buckets. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `storageUtilizationChart` | ReportSummaryUtilizationChartData | Total memory split into Used/Free buckets. |
| `totalAssets` | string (int64) | Count of the number of unique assets in this collection. |
| `totalCores` | string (int64) | Sum of the CPU core count of all the assets in this collection. |
| `totalMemoryBytes` | string (int64) | Sum of the memory in bytes of all the assets in this collection. |
| `totalStorageBytes` | string (int64) | Sum of persistent storage in bytes of all the assets in this collection. |

### `ReportSummaryAssetAggregateStatsEstimatedUsageStats` fields

| Field | Type | Description |
|---|---|---|
| `totalAssetsUsingEstimatedUsage` | string (int64) | Output only. The number of assets that are using at least one estimated usage metric for rightsizing. |
| `totalVirtualMachinesUsingEstimatedUsage` | string (int64) | Output only. The number of virtual machines in this finding that are using at least one estimated usage metric for rightsizing. |

### `ReportSummaryChartData` fields

| Field | Type | Description |
|---|---|---|
| `dataPoints` | `array<ReportSummaryChartDataDataPoint>` | Each data point in the chart is represented as a name-value pair with the name being the x-axis label, and the value being the y-axis value. |

### `ReportSummaryChartDataDataPoint` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | The X-axis label for this data point. |
| `value` | number (double) | The Y-axis value for this data point. |

### `ReportSummaryComputeEngineFinding` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets which were allocated. |
| `allocatedDiskTypes` | `array<string enum>` | Set of disk types allocated to assets. Values: `PERSISTENT_DISK_TYPE_UNSPECIFIED`, `PERSISTENT_DISK_TYPE_STANDARD`, `PERSISTENT_DISK_TYPE_BALANCED`, `PERSISTENT_DISK_TYPE_SSD`. |
| `allocatedRegions` | `array<string>` | Set of regions in which the assets were allocated. |
| `machineSeriesAllocations` | `array<ReportSummaryMachineSeriesAllocation>` | Distribution of assets based on the Machine Series. |

### `ReportSummaryDatabaseFinding` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Output only. Number of database assets which were successfully assigned in this finding. |
| `totalAssets` | string (int64) | Output only. Number of database assets in this finding. |

### `ReportSummaryGroupFinding` fields

| Field | Type | Description |
|---|---|---|
| `assetAggregateStats` | ReportSummaryAssetAggregateStats (definition for this version: [`ReportSummaryAssetAggregateStats` (v1)](#reportsummaryassetaggregatestats)) | Summary statistics for all the assets in this group. |
| `description` | string | Description for the Group. |
| `displayName` | string | Display Name for the Group. |
| `overlappingAssetCount` | string (int64) | This field is deprecated, do not rely on it having a value. |
| `preferenceSetFindings` | `array<ReportSummaryGroupPreferenceSetFinding>` (definition for this version: [`ReportSummaryGroupPreferenceSetFinding` (v1)](#reportsummarygrouppreferencesetfinding)) | Findings for each of the PreferenceSets for this group. |

### `ReportSummaryGroupFinding` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `assetAggregateStats` | ReportSummaryAssetAggregateStats (definition for this version: [`ReportSummaryAssetAggregateStats` (v1alpha1)](#reportsummaryassetaggregatestats-v1alpha1)) | Summary statistics for all the assets in this group. |
| `assetType` | string enum | Output only. Asset type for the group finding. Values: `ASSET_TYPE_UNSPECIFIED`, `VIRTUAL_MACHINE`, `DATABASE`. |
| `databaseType` | string enum | Output only. Source asset database type for the group finding. Only present for databases. Values: `DATABASE_TYPE_UNSPECIFIED`, `SQL_SERVER`, `MYSQL`, `POSTGRES`. |
| `description` | string | Description for this group finding. |
| `displayName` | string | Display Name for this group finding. |
| `group` | string | Output only. Full name of the group. |
| `overlappingAssetCount` | string (int64) | This field is deprecated, do not rely on it having a value. |
| `preferenceSetFindings` | `array<ReportSummaryGroupPreferenceSetFinding>` (definition for this version: [`ReportSummaryGroupPreferenceSetFinding` (v1alpha1)](#reportsummarygrouppreferencesetfinding-v1alpha1)) | Findings for each of the PreferenceSets for this group. |

### `ReportSummaryGroupPreferenceSetFinding` fields

| Field | Type | Description |
|---|---|---|
| `computeEngineFinding` | ReportSummaryComputeEngineFinding | A set of findings that applies to Compute Engine machines in the input. |
| `description` | string | Description for the Preference Set. |
| `displayName` | string | Display Name of the Preference Set |
| `machinePreferences` | VirtualMachinePreferences (definition for this version: [`VirtualMachinePreferences` (v1)](./migrationcenter-3.md#virtualmachinepreferences)) | A set of preferences that applies to all machines in the context. |
| `monthlyCostCompute` | Money | Compute monthly cost for this preference set. |
| `monthlyCostNetworkEgress` | Money | Network Egress monthly cost for this preference set. |
| `monthlyCostOsLicense` | Money | Licensing monthly cost for this preference set. |
| `monthlyCostOther` | Money | Miscellaneous monthly cost for this preference set. |
| `monthlyCostStorage` | Money | Storage monthly cost for this preference set. |
| `monthlyCostTotal` | Money | Total monthly cost for this preference set. |
| `soleTenantFinding` | ReportSummarySoleTenantFinding | A set of findings that applies to Sole-Tenant machines in the input. |
| `vmwareEngineFinding` | ReportSummaryVmwareEngineFinding | A set of findings that applies to VMWare machines in the input. |

### `ReportSummaryGroupPreferenceSetFinding` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `databaseFinding` | ReportSummaryDatabaseFinding | Output only. Details about databases in this finding. Only present for databases. |
| `description` | string | Description for the Preference Set. |
| `displayName` | string | Display Name of the Preference Set |
| `machineFinding` | ReportSummaryMachineFinding | Output only. A set of findings that applies to all virtual machines in the input. Only present for virtual machines. |
| `machinePreferences` | VirtualMachinePreferences (definition for this version: [`VirtualMachinePreferences` (v1alpha1)](./migrationcenter-3.md#virtualmachinepreferences-v1alpha1)) | A set of preferences that applies to all machines in the context. |
| `monthlyCostCompute` | Money | Output only. Compute monthly cost for this preference set. |
| `monthlyCostDatabaseBackup` | Money | Output only. Backup monthly cost for this preference set. Only present for databases. |
| `monthlyCostDatabaseLicensing` | Money | Output only. Database licensing monthly cost for this preference set. Only present for databases. |
| `monthlyCostGcveProtected` | Money | Output only. GCVE Protected nodes cost for this preference set. |
| `monthlyCostNetworkEgress` | Money | Output only. Network Egress monthly cost for this preference set. Only present for virtual machines. |
| `monthlyCostOsLicense` | Money | Output only. All operating systems licensing monthly cost for this preference set. Only present for virtual machines. |
| `monthlyCostOther` | Money | Output only. Miscellaneous monthly cost for this preference set. |
| `monthlyCostPortableVmwareLicense` | Money | Output only. VMware portable license monthly cost for this preference set. Only present for VMware target with portable license service type. This cost is not paid to google, but is an estimate of license costs paid to VMware. |
| `monthlyCostStorage` | Money | Output only. Storage monthly cost for this preference set. |
| `monthlyCostTotal` | Money | Output only. Total monthly cost for this preference set. |
| `preferenceSet` | PreferenceSet (definition for this version: [`PreferenceSet` (v1alpha1)](#preferenceset-v1alpha1)) | Output only. A copy of the preference set used for this finding. |
| `preferredRegion` | string | Target region for this Preference Set Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `pricingTrack` | string | Text describing the pricing track specified for this Preference Set Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `soleTenantFinding` | ReportSummarySoleTenantFinding | A set of findings that applies to Stole-Tenant machines in the input. Only present for virtual machines. |
| `topPriority` | string | Text describing the business priority specified for this Preference Set Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `vmwareEngineFinding` | ReportSummaryVMWareEngineFinding | A set of findings that applies to VMWare machines in the input. Only present for virtual machines. |

### `ReportSummaryHistogramChartData` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `array<ReportSummaryHistogramChartDataBucket>` | Buckets in the histogram. There will be `n+1` buckets matching `n` lower bounds in the request. The first bucket will be from -infinity to the first bound. Subsequent buckets will be between one bound and the next. The final bucket will be from the final bound to infinity. |

### `ReportSummaryHistogramChartDataBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Count of items in the bucket. |
| `lowerBound` | string (int64) | Lower bound - inclusive. |
| `upperBound` | string (int64) | Upper bound - exclusive. |

### `ReportSummaryMachineFinding` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets which were allocated. |
| `allocatedDiskTypes` | `array<string enum>` | @deprecated. Use storage_allocations instead. Set of disk types allocated to assets. Values: `PERSISTENT_DISK_TYPE_UNSPECIFIED`, `PERSISTENT_DISK_TYPE_STANDARD`, `PERSISTENT_DISK_TYPE_BALANCED`, `PERSISTENT_DISK_TYPE_SSD`. |
| `allocatedRegions` | `array<string>` | Set of regions in which the assets were allocated. |
| `machineSeriesAllocations` | `array<ReportSummaryMachineSeriesAllocation>` | Distribution of assets based on the Machine Series. |

### `ReportSummaryMachineSeriesAllocation` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets allocated to this machine series. |
| `machineSeries` | MachineSeries | The Machine Series (e.g. "E2", "N2") |

### `ReportSummarySoleTenantFinding` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets which are allocated |
| `allocatedRegions` | `array<string>` | Set of regions in which the assets are allocated |
| `nodeAllocations` | `array<ReportSummarySoleTenantNodeAllocation>` | Set of per-nodetype allocation records |

### `ReportSummarySoleTenantNodeAllocation` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets allocated to these nodes |
| `node` | SoleTenantNodeType | Sole Tenant node type, e.g. "m3-node-128-3904" |
| `nodeCount` | string (int64) | Count of this node type to be provisioned |

### `ReportSummaryUtilizationChartData` fields

| Field | Type | Description |
|---|---|---|
| `free` | string (int64) | Aggregate value which falls into the "Free" bucket. |
| `used` | string (int64) | Aggregate value which falls into the "Used" bucket. |

### `ReportSummaryVMWareEngineFinding` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets which are allocated |
| `allocatedRegions` | `array<string>` | Set of regions in which the assets were allocated |
| `nodeAllocations` | `array<ReportSummaryVMWareNodeAllocation>` | Set of per-nodetype allocation records |

### `ReportSummaryVMWareNode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Code to identify VMware Engine node series, e.g. "ve1-standard-72". Based on the displayName of cloud.google.com/vmware-engine/docs/reference/rest/v1/projects.locations.nodeTypes |

### `ReportSummaryVMWareNodeAllocation` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets allocated to these nodes |
| `nodeCount` | string (int64) | Count of this node type to be provisioned |
| `vmwareNode` | ReportSummaryVMWareNode | VMWare node type, e.g. "ve1-standard-72" |

### `ReportSummaryVmwareEngineFinding` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets which are allocated |
| `allocatedRegions` | `array<string>` | Set of regions in which the assets were allocated |
| `nodeAllocations` | `array<ReportSummaryVmwareNodeAllocation>` | Set of per-nodetype allocation records |

### `ReportSummaryVmwareNode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Code to identify VMware Engine node series, e.g. "ve1-standard-72". Based on the displayName of cloud.google.com/vmware-engine/docs/reference/rest/v1/projects.locations.nodeTypes |

### `ReportSummaryVmwareNodeAllocation` fields

| Field | Type | Description |
|---|---|---|
| `allocatedAssetCount` | string (int64) | Count of assets allocated to these nodes |
| `nodeCount` | string (int64) | Count of this node type to be provisioned |
| `vmwareNode` | ReportSummaryVmwareNode | VMWare node type, e.g. "ve1-standard-72" |

### `ResourceLocation` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | Optional. The name of the region. |

### `RunAssetsExportJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `RunAssetsExportJobResponse` fields

| Field | Type | Description |
|---|---|---|
| `assetsExportJobExecution` | AssetsExportJobExecution | Output only. Execution status of the assets export operation. |

### `RunImportJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `RunReportExportJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `RunReportExportJobResponse` fields

| Field | Type | Description |
|---|---|---|
| `reportExportExecution` | ReportExportExecution | Output only. Execution status of the export operation. |

### `RunningProcess` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Process extended attributes. |
| `cmdline` | string | Process full command line. |
| `exePath` | string | Process binary path. |
| `pid` | string (int64) | Process ID. |
| `user` | string | User running the process. |

### `RunningProcessList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<RunningProcess>` | Running process entries. |

### `RunningProcessList` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<RunningProcess>` | Running process entries. |
| `processes` | `array<RunningProcess>` | Running process entries. |

### `RunningService` fields

| Field | Type | Description |
|---|---|---|
| `cmdline` | string | Service command line. |
| `exePath` | string | Service binary path. |
| `pid` | string (int64) | Service pid. |
| `serviceName` | string | Service name. |
| `startMode` | string enum | Service start mode (OS-agnostic). Values: `START_MODE_UNSPECIFIED`, `BOOT`, `SYSTEM`, `AUTO`, `MANUAL`, `DISABLED`. |
| `state` | string enum | Service state (OS-agnostic). Values: `STATE_UNSPECIFIED`, `ACTIVE`, `PAUSED`, `STOPPED`. |

### `RunningService` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `cmdline` | string | Service command line. |
| `exePath` | string | Service binary path. |
| `name` | string | Service name. |
| `pid` | string (int64) | Service pid. |
| `serviceName` | string | Service name. |
| `startMode` | string | Service start mode (raw, OS-agnostic). |
| `state` | string | Service state (raw, OS-agnostic). |
| `status` | string | Service status. |

### `RunningServiceList` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<RunningService>` (definition for this version: [`RunningService` (v1)](#runningservice)) | Running service entries. |

### `RunningServiceList` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<RunningService>` (definition for this version: [`RunningService` (v1alpha1)](#runningservice-v1alpha1)) | Running service entries. |
| `services` | `array<RunningService>` (definition for this version: [`RunningService` (v1alpha1)](#runningservice-v1alpha1)) | Running service entries. |

### `RuntimeNetworkInfo` fields

| Field | Type | Description |
|---|---|---|
| `connections` | NetworkConnectionList | Network connections. |
| `scanTime` | string (google-datetime) | Time of the last network scan. |

### `RuntimeNetworkInfo` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `connections` | NetworkConnectionList | Network connections. |
| `netstat` | string | Netstat (raw, OS-agnostic). |
| `netstatTime` | DateTime | Netstat time collected. |
| `rawScanResult` | string | Raw network scan result. This field is intended for human inspection. The format of this field may be netstat output or any another raw output. The exact format may change without notice and should not be relied upon. |
| `scanTime` | string (google-datetime) | Time of the last network scan. |

### `Selinux` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Is SELinux enabled. |
| `mode` | string | SELinux mode disabled / enforcing / permissive. |

### `SendDiscoveryClientHeartbeatRequest` fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<Status>` | Optional. Errors affecting client functionality. |
| `version` | string | Optional. Client application version. |

### `Settings` fields

| Field | Type | Description |
|---|---|---|
| `disableCloudLogging` | boolean | Disable Cloud Logging for the Migration Center API. Users are billed for the logs. |
| `name` | string | Output only. The name of the resource. |
| `preferenceSet` | string | The preference set used by default for a project. |

### `Settings` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `customerConsentForGoogleSalesToAccessMigrationCenter` | boolean | Customer consent for Google sales to access their Cloud Migration Center project. |
| `disableCloudLogging` | boolean | Disable Cloud Logging for the Migration Center API. Users are billed for the logs. |
| `name` | string | Output only. The name of the resource. |
| `preferenceSet` | string | The preference set used by default for a project. |

### `SignedUri` fields

| Field | Type | Description |
|---|---|---|
| `file` | string | Output only. Name of the file the Signed URI references. |
| `uri` | string | Output only. Download URI for the file. |

### `SignedUriDestination` fields

| Field | Type | Description |
|---|---|---|
| `fileFormat` | string enum | Required. The file format to export. Values: `FILE_FORMAT_UNSPECIFIED`, `CSV`, `XLSX`. |

### `SignedUris` fields

| Field | Type | Description |
|---|---|---|
| `signedUris` | `array<SignedUri>` | Output only. List of signed URIs. |

### `SoftwareInsight` fields

| Field | Type | Description |
|---|---|---|
| `detectedSoftware` | DetectedSoftware | Output only. Information about the detected software. |

### `SoleTenancyPreferences` fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Commitment plan to consider when calculating costs for virtual machine insights and recommendations. If you are unsure which value to set, a 3 year commitment plan is often a good value to start with. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `ON_DEMAND`, `COMMITMENT_1_YEAR`, `COMMITMENT_3_YEAR`. |
| `cpuOvercommitRatio` | number (double) | CPU overcommit ratio. Acceptable values are between 1.0 and 2.0 inclusive. |
| `hostMaintenancePolicy` | string enum | Sole Tenancy nodes maintenance policy. Values: `HOST_MAINTENANCE_POLICY_UNSPECIFIED`, `HOST_MAINTENANCE_POLICY_DEFAULT`, `HOST_MAINTENANCE_POLICY_RESTART_IN_PLACE`, `HOST_MAINTENANCE_POLICY_MIGRATE_WITHIN_NODE_GROUP`. |
| `nodeTypes` | `array<SoleTenantNodeType>` | A list of sole tenant node types. An empty list means that all possible node types will be considered. |

### `SoleTenancyPreferences` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Commitment plan to consider when calculating costs for virtual machine insights and recommendations. If you are unsure which value to set, a 3 year commitment plan is often a good value to start with. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `ON_DEMAND`, `COMMITMENT_1_YEAR`, `COMMITMENT_3_YEAR`, `COMMITMENT_FLEXIBLE_1_YEAR`, `COMMITMENT_FLEXIBLE_3_YEAR`. |
| `cpuOvercommitRatio` | number (double) | CPU overcommit ratio. Acceptable values are between 1.0 and 2.0 inclusive. |
| `hostMaintenancePolicy` | string enum | Sole Tenancy nodes maintenance policy. Values: `HOST_MAINTENANCE_POLICY_UNSPECIFIED`, `HOST_MAINTENANCE_POLICY_DEFAULT`, `HOST_MAINTENANCE_POLICY_RESTART_IN_PLACE`, `HOST_MAINTENANCE_POLICY_MIGRATE_WITHIN_NODE_GROUP`. |
| `nodeTypes` | `array<SoleTenantNodeType>` | A list of sole tenant node types. An empty list means that all possible node types will be considered. |
| `osPricingPreferences` | OperatingSystemPricingPreferences | Optional. Pricing options for OS images. |

### `SoleTenantNodeType` fields

| Field | Type | Description |
|---|---|---|
| `nodeName` | string | Name of the Sole Tenant node. Consult https://cloud.google.com/compute/docs/nodes/sole-tenant-nodes |

### `Source` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the source was created. |
| `description` | string | Free-text description. |
| `displayName` | string | User-friendly display name. |
| `errorFrameCount` | integer (int32) | Output only. The number of frames that were reported by the source and contained errors. |
| `managed` | boolean | If `true`, the source is managed by other service(s). |
| `name` | string | Output only. The full name of the source. |
| `pendingFrameCount` | integer (int32) | Output only. Number of frames that are still being processed. |
| `priority` | integer (int32) | The information confidence of the source. The higher the value, the higher the confidence. |
| `state` | string enum | Output only. The state of the source. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `DELETING`, `INVALID`. |
| `type` | string enum | Data source type. Values: `SOURCE_TYPE_UNKNOWN`, `SOURCE_TYPE_UPLOAD`, `SOURCE_TYPE_GUEST_OS_SCAN`, `SOURCE_TYPE_INVENTORY_SCAN`, `SOURCE_TYPE_CUSTOM`, `SOURCE_TYPE_DISCOVERY_CLIENT`. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the source was last updated. |

### `Source` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when the source was created. |
| `description` | string | Free-text description. |
| `displayName` | string | User-friendly display name. |
| `errorFrameCount` | integer (int32) | Output only. The number of frames that were reported by the source and contained errors. |
| `isManaged` | boolean | If `true`, the source is managed by other service(s). |
| `name` | string | Output only. The full name of the source. |
| `pendingFrameCount` | integer (int32) | Output only. Number of frames that are still being processed. |
| `priority` | integer (int32) | The information confidence of the source. The higher the value, the higher the confidence. |
| `state` | string enum | Output only. The state of the source. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `DELETING`, `INVALID`. |
| `type` | string enum | Data source type. Values: `SOURCE_TYPE_UNKNOWN`, `SOURCE_TYPE_UPLOAD`, `SOURCE_TYPE_GUEST_OS_SCAN`, `SOURCE_TYPE_INVENTORY_SCAN`, `SOURCE_TYPE_CUSTOM`, `SOURCE_TYPE_DISCOVERY_CLIENT`. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the source was last updated. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `migrationcenter` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/migrationcenter.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1.json, v1alpha1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `ImportJob.gcsPayload` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ImportRowError.rowNumber` (v1, v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `MachineArchitectureDetails.cpuThreadCount` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use MachineDetails.core_count instead."
- Deprecated: `ReportSummaryAssetAggregateStats.assetAge` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReportSummaryAssetAggregateStats.memoryUtilization` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReportSummaryAssetAggregateStats.storageUtilization` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReportSummaryGroupFinding.overlappingAssetCount` (v1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `ReportSummaryGroupFinding.overlappingAssetCount` (v1alpha1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `ReportSummaryGroupPreferenceSetFinding.preferredRegion` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReportSummaryGroupPreferenceSetFinding.pricingTrack` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReportSummaryGroupPreferenceSetFinding.topPriority` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReportSummaryMachineFinding.allocatedDiskTypes` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use storage_allocations instead."
- Source: https://migrationcenter.googleapis.com/$discovery/rest?version=v1, https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
