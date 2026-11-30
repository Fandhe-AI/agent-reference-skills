---
source:
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1
---

# Migration Center API message schemas (migrationcenter) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/migrationcenter/`.

### `SqlServerDatabaseDeployment`

- Specific details for a Microsoft SQL Server database deployment.
- Version: v1 (same fields in v1alpha1)

### `SqlServerFeature`

- SQL Server feature details.
- Version: v1 (same fields in v1alpha1)

### `SqlServerSchemaDetails`

- Specific details for a SqlServer database.
- Version: v1 (same fields in v1alpha1)

### `SqlServerServerFlag`

- SQL Server server flag details.
- Version: v1 (same fields in v1alpha1)

### `SqlServerTraceFlag`

- SQL Server trace flag details.
- Version: v1 (same fields in v1alpha1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1alpha1)

### `TimeZone`

- Represents a time zone from the IANA Time Zone Database (https://www.iana.org/time-zones).
- Version: v1alpha1

### `UpdateAssetRequest`

- A request to update an asset.
- Version: v1 (same fields in v1alpha1)

### `UploadFileInfo`

- A resource that contains a URI to which a data file can be uploaded.
- Version: v1 (same fields in v1alpha1)

### `VMwareEngineMachinePreferences`

- The type of machines to consider when calculating virtual machine migration insights and recommendations for VMware Engine. Not all machine types are available in all zones and regions.
- Version: v1alpha1

### `ValidateImportJobRequest`

- A request to validate an import job.
- Version: v1 (same fields in v1alpha1)

### `ValidationReport`

- A resource that aggregates errors across import job files.
- Version: v1 (same fields in v1alpha1)

### `VirtualMachineArchitectureDetails`

- Details of the VM architecture.
- Version: v1alpha1

### `VirtualMachineDetails`

- Details of a VirtualMachine.
- Version: v1alpha1

### `VirtualMachineDiskDetails`

- Details of VM disks.
- Version: v1alpha1

### `VirtualMachineNetworkDetails`

- Details of network adapters and settings.
- Version: v1alpha1

### `VirtualMachinePreferences`

- VirtualMachinePreferences enables you to create sets of assumptions, for example, a geographical location and pricing track, for your migrated virtual machines. The set of preferences influence recommendations for migrating virtual machine assets.
- Version: v1

### `VirtualMachinePreferences` (v1alpha1)

- VirtualMachinePreferences enables you to create sets of preferences, for example, a geographical location and pricing track, for your migrated virtual machines. The set of preferences influence recommendations for migrating virtual machine assets.
- Version: v1alpha1

### `VirtualMachinePreferencesNetworkCostParameters`

- Parameters that affect network cost estimations.
- Version: v1alpha1

### `VirtualMachinePreferencesSizingOptimizationCustomParameters`

- Custom data to use for sizing optimizations.
- Version: v1alpha1

### `VmwareDiskConfig`

- VMware disk config details.
- Version: v1

### `VmwareEngineMigrationTarget`

- VMWare engine migration target.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `VmwareEnginePreferences`

- The user preferences relating to Google Cloud VMware Engine target platform.
- Version: v1

### `VmwareEnginePreferences` (v1alpha1)

- The user preferences relating to Google Cloud VMware Engine target platform.
- Version: v1alpha1

### `VmwarePlatformDetails`

- VMware specific details.
- Version: v1 (same fields in v1alpha1)

### `XlsxOutputFile`

- Contains a single output file of type XLSX.
- Version: v1 (same fields in v1alpha1)

### Shape of `SqlServerDatabaseDeployment`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "features": "array<SqlServerFeature>",
  "serverFlags": "array<SqlServerServerFlag>",
  "traceFlags": "array<SqlServerTraceFlag>"
}
```

### Example `SqlServerDatabaseDeployment` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "features": [],
  "serverFlags": [],
  "traceFlags": []
}
```

## Options / Props

### `SqlServerDatabaseDeployment` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<SqlServerFeature>` | Optional. List of SQL Server features. |
| `serverFlags` | `array<SqlServerServerFlag>` | Optional. List of SQL Server server flags. |
| `traceFlags` | `array<SqlServerTraceFlag>` | Optional. List of SQL Server trace flags. |

### `SqlServerFeature` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Required. Field enabled is set when a feature is used on the source deployment. |
| `featureName` | string | Required. The feature name. |

### `SqlServerSchemaDetails` fields

| Field | Type | Description |
|---|---|---|
| `clrObjectCount` | integer (int32) | Optional. SqlServer number of CLR objects. |

### `SqlServerServerFlag` fields

| Field | Type | Description |
|---|---|---|
| `serverFlagName` | string | Required. The server flag name. |
| `value` | string | Required. The server flag value set by the user. |
| `valueInUse` | string | Required. The server flag actual value. If `value_in_use` is different from `value` it means that either the configuration change was not applied or it is an expected behavior. See SQL Server documentation for more details. |

### `SqlServerTraceFlag` fields

| Field | Type | Description |
|---|---|---|
| `scope` | string enum | Required. The trace flag scope. Values: `SCOPE_UNSPECIFIED`, `OFF`, `GLOBAL`, `SESSION`. |
| `traceFlagName` | string | Required. The trace flag name. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TimeZone` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | IANA Time Zone Database time zone. For example "America/New_York". |
| `version` | string | Optional. IANA Time Zone Database version number. For example "2019a". |

### `UpdateAssetRequest` fields

| Field | Type | Description |
|---|---|---|
| `asset` | Asset (definitions by version: [`Asset` (v1)](./migrationcenter-1.md#asset), [`Asset` (v1alpha1)](./migrationcenter-1.md#asset-v1alpha1)) | Required. The resource being updated. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | string (google-fieldmask) | Required. Field mask is used to specify the fields to be overwritten in the `Asset` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `UploadFileInfo` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `map<string, string>` | Output only. The headers that were used to sign the URI. |
| `signedUri` | string | Output only. Upload URI for the file. |
| `uriExpirationTime` | string (google-datetime) | Output only. Expiration time of the upload URI. |

### `VMwareEngineMachinePreferences` fields

| Field | Type | Description |
|---|---|---|
| `allowedMachineSeries` | `array<MachineSeries>` | Optional. VMware Engine on Google Cloud machine series to consider for insights and recommendations. If empty, no restriction is applied on the machine series. |
| `protectedNodes` | string enum | Optional. Whether to use VMware Engine Protected offering. Values: `PROTECTED_NODES_UNSPECIFIED`, `PROTECTED_NODES_ENABLED`, `PROTECTED_NODES_DISABLED`. |
| `storageOnlyNodes` | string enum | Optional. Whether to use storage-only nodes, if those are available. Values: `STORAGE_ONLY_NODES_UNSPECIFIED`, `STORAGE_ONLY_NODES_ENABLED`, `STORAGE_ONLY_NODES_DISABLED`. |

### `ValidateImportJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `ValidationReport` fields

| Field | Type | Description |
|---|---|---|
| `fileValidations` | `array<FileValidationReport>` | List of errors found in files. |
| `jobErrors` | `array<ImportError>` | List of job level errors. |

### `VirtualMachineArchitectureDetails` fields

| Field | Type | Description |
|---|---|---|
| `bios` | BiosDetails (definition for this version: [`BiosDetails` (v1alpha1)](./migrationcenter-1.md#biosdetails-v1alpha1)) | BIOS Details. |
| `cpuArchitecture` | string | CPU architecture, e.g., "x64-based PC", "x86_64", "i686" etc. |
| `cpuManufacturer` | string | CPU manufacturer, e.g., "Intel", "AMD". |
| `cpuName` | string | CPU name, e.g., "Intel Xeon E5-2690", "AMD EPYC 7571" etc. |
| `cpuSocketCount` | integer (int32) | Number of processor sockets allocated to the machine. |
| `cpuThreadCount` | integer (int32) | Deprecated: use VirtualMachineDetails.core_count instead. Number of CPU threads allocated to the machine. |
| `firmware` | string | Firmware (BIOS/efi). |
| `hyperthreading` | string enum | CPU hyperthreading support. Values: `HYPER_THREADING_UNSPECIFIED`, `HYPER_THREADING_DISABLED`, `HYPER_THREADING_ENABLED`. |
| `vendor` | string | Hardware vendor. |

### `VirtualMachineDetails` fields

| Field | Type | Description |
|---|---|---|
| `coreCount` | integer (int32) | Number of logical CPU cores in the VirtualMachine. Must be non-negative. |
| `createTime` | string (google-datetime) | VM creation timestamp. |
| `diskPartitions` | DiskPartitionDetails | Optional. Disk partitions details. Note: Partitions are not necessarily mounted on local disks and therefore might not have a one-to-one correspondence with local disks. |
| `guestOs` | GuestOsDetails | Guest OS information. |
| `memoryMb` | integer (int32) | The amount of memory in the VirtualMachine. Must be non-negative. |
| `osFamily` | string enum | What family the OS belong to, if known. Values: `OS_FAMILY_UNKNOWN`, `OS_FAMILY_WINDOWS`, `OS_FAMILY_LINUX`, `OS_FAMILY_UNIX`. |
| `osName` | string | The name of the operating system running on the VirtualMachine. |
| `osVersion` | string | The version of the operating system running on the virtual machine. |
| `platform` | PlatformDetails | Platform information. |
| `powerState` | string | Power state of VM (poweredOn or poweredOff). |
| `vcenterFolder` | string | Folder name in vCenter where asset resides. |
| `vcenterUrl` | string | vCenter URL used in collection. |
| `vcenterVmId` | string | vCenter VM ID. |
| `vmArchitecture` | VirtualMachineArchitectureDetails | VM architecture details (vendor, cpu arch). |
| `vmDisks` | VirtualMachineDiskDetails | VM disk details. |
| `vmName` | string | Virtual Machine display name. |
| `vmNetwork` | VirtualMachineNetworkDetails | VM network details. |
| `vmUuid` | string | Virtual Machine unique identifier. |

### `VirtualMachineDiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `disks` | DiskEntryList | List of disks. |
| `hddTotalCapacityBytes` | string (int64) | Disk total Capacity. |
| `hddTotalFreeBytes` | string (int64) | Total Disk Free Space. |
| `lsblkJson` | string | Raw lsblk output in json. |

### `VirtualMachineNetworkDetails` fields

| Field | Type | Description |
|---|---|---|
| `defaultGw` | string | Default gateway address. |
| `networkAdapters` | NetworkAdapterList (definition for this version: [`NetworkAdapterList` (v1alpha1)](./migrationcenter-2.md#networkadapterlist-v1alpha1)) | List of network adapters. |
| `primaryIpAddress` | string | IP address of the machine. |
| `primaryMacAddress` | string | MAC address of the machine. This property is used to uniqly identify the machine. |
| `publicIpAddress` | string | Public IP address of the machine. |

### `VirtualMachinePreferences` fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Commitment plan to consider when calculating costs for virtual machine insights and recommendations. If you are unsure which value to set, a 3 year commitment plan is often a good value to start with. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `COMMITMENT_PLAN_NONE`, `COMMITMENT_PLAN_ONE_YEAR`, `COMMITMENT_PLAN_THREE_YEARS`. |
| `computeEnginePreferences` | ComputeEnginePreferences (definition for this version: [`ComputeEnginePreferences` (v1)](./migrationcenter-1.md#computeenginepreferences)) | Compute Engine preferences concern insights and recommendations for Compute Engine target. |
| `regionPreferences` | RegionPreferences | Region preferences for assets using this preference set. If you are unsure which value to set, the migration service API region is often a good value to start with. |
| `sizingOptimizationStrategy` | string enum | Sizing optimization strategy specifies the preferred strategy used when extrapolating usage data to calculate insights and recommendations for a virtual machine. If you are unsure which value to set, a moderate sizing optimization strategy is often a good value to start with. Values: `SIZING_OPTIMIZATION_STRATEGY_UNSPECIFIED`, `SIZING_OPTIMIZATION_STRATEGY_SAME_AS_SOURCE`, `SIZING_OPTIMIZATION_STRATEGY_MODERATE`, `SIZING_OPTIMIZATION_STRATEGY_AGGRESSIVE`. |
| `soleTenancyPreferences` | SoleTenancyPreferences (definition for this version: [`SoleTenancyPreferences` (v1)](./migrationcenter-2.md#soletenancypreferences)) | Preferences concerning Sole Tenant nodes and virtual machines. |
| `targetProduct` | string enum | Target product for assets using this preference set. Specify either target product or business goal, but not both. Values: `COMPUTE_MIGRATION_TARGET_PRODUCT_UNSPECIFIED`, `COMPUTE_MIGRATION_TARGET_PRODUCT_COMPUTE_ENGINE`, `COMPUTE_MIGRATION_TARGET_PRODUCT_VMWARE_ENGINE`, `COMPUTE_MIGRATION_TARGET_PRODUCT_SOLE_TENANCY`. |
| `vmwareEnginePreferences` | VmwareEnginePreferences (definition for this version: [`VmwareEnginePreferences` (v1)](#vmwareenginepreferences)) | Preferences concerning insights and recommendations for Google Cloud VMware Engine. |

### `VirtualMachinePreferences` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Commitment plan to consider when calculating costs for virtual machine insights and recommendations. If you are unsure which value to set, a 3 year commitment plan is often a good value to start with. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `COMMITMENT_PLAN_NONE`, `COMMITMENT_PLAN_ONE_YEAR`, `COMMITMENT_PLAN_THREE_YEARS`, `COMMITMENT_PLAN_FLEXIBLE_ONE_YEAR`, `COMMITMENT_PLAN_FLEXIBLE_THREE_YEARS`. |
| `computeEnginePreferences` | ComputeEnginePreferences (definition for this version: [`ComputeEnginePreferences` (v1alpha1)](./migrationcenter-1.md#computeenginepreferences-v1alpha1)) | Optional. Compute Engine preferences concern insights and recommendations for Compute Engine target. |
| `estimatedUsage` | EstimatedUsage | Optional. Estimated usage data for missing usage data. If performance data is available, it overrides this field. If not set, default values will be used for the usage data. |
| `networkCostParameters` | VirtualMachinePreferencesNetworkCostParameters | Optional. Parameters that affect network cost estimations. If not set, default values will be used for the parameters. |
| `regionPreferences` | RegionPreferences | Region preferences for assets using this preference set. If you are unsure which value to set, the migration service API region is often a good value to start with. If PreferenceSet.RegionPreferences is specified, it overrides this field. |
| `sizingOptimizationCustomParameters` | VirtualMachinePreferencesSizingOptimizationCustomParameters | Optional. Custom data to use for sizing optimizations. Relevant when SizingOptimizationStrategy is set to "custom". |
| `sizingOptimizationStrategy` | string enum | Sizing optimization strategy specifies the preferred strategy used when extrapolating usage data to calculate insights and recommendations for a virtual machine. If you are unsure which value to set, a moderate sizing optimization strategy is often a good value to start with. Values: `SIZING_OPTIMIZATION_STRATEGY_UNSPECIFIED`, `SIZING_OPTIMIZATION_STRATEGY_SAME_AS_SOURCE`, `SIZING_OPTIMIZATION_STRATEGY_MODERATE`, `SIZING_OPTIMIZATION_STRATEGY_AGGRESSIVE`, `SIZING_OPTIMIZATION_STRATEGY_CUSTOM`. |
| `soleTenancyPreferences` | SoleTenancyPreferences (definition for this version: [`SoleTenancyPreferences` (v1alpha1)](./migrationcenter-2.md#soletenancypreferences-v1alpha1)) | Preferences concerning Sole Tenant nodes and virtual machines. |
| `targetProduct` | string enum | Target product for assets using this preference set. Specify either target product or business goal, but not both. Values: `COMPUTE_MIGRATION_TARGET_PRODUCT_UNSPECIFIED`, `COMPUTE_MIGRATION_TARGET_PRODUCT_COMPUTE_ENGINE`, `COMPUTE_MIGRATION_TARGET_PRODUCT_VMWARE_ENGINE`, `COMPUTE_MIGRATION_TARGET_PRODUCT_SOLE_TENANCY`. |
| `vmwareEnginePreferences` | VmwareEnginePreferences (definition for this version: [`VmwareEnginePreferences` (v1alpha1)](#vmwareenginepreferences-v1alpha1)) | Preferences concerning insights and recommendations for Google Cloud VMware Engine. |

### `VirtualMachinePreferencesNetworkCostParameters` fields

| Field | Type | Description |
|---|---|---|
| `estimatedEgressTrafficPercentage` | integer (int32) | Optional. An estimated percentage of priced outbound traffic (egress traffic) from the measured outbound traffic. Must be in the interval \[0, 100\]. |

### `VirtualMachinePreferencesSizingOptimizationCustomParameters` fields

| Field | Type | Description |
|---|---|---|
| `aggregationMethod` | string enum | Optional. Type of statistical aggregation of a resource utilization data, on which to base the sizing metrics. Values: `AGGREGATION_METHOD_UNSPECIFIED`, `AGGREGATION_METHOD_AVERAGE`, `AGGREGATION_METHOD_MEDIAN`, `AGGREGATION_METHOD_NINETY_FIFTH_PERCENTILE`, `AGGREGATION_METHOD_PEAK`. |
| `cpuUsagePercentage` | integer (int32) | Optional. Desired percentage of CPU usage. Must be in the interval \[1, 100\] (or 0 for default value). |
| `memoryUsagePercentage` | integer (int32) | Optional. Desired percentage of memory usage. Must be in the interval \[1, 100\] (or 0 for default value). |
| `storageMultiplier` | number (double) | Optional. Desired increase factor of storage, relative to currently used storage. Must be in the interval \[1.0, 2.0\] (or 0 for default value). |

### `VmwareDiskConfig` fields

| Field | Type | Description |
|---|---|---|
| `backingType` | string enum | VMDK backing type. Values: `BACKING_TYPE_UNSPECIFIED`, `BACKING_TYPE_FLAT_V1`, `BACKING_TYPE_FLAT_V2`, `BACKING_TYPE_PMEM`, `BACKING_TYPE_RDM_V1`, `BACKING_TYPE_RDM_V2`, `BACKING_TYPE_SESPARSE`, `BACKING_TYPE_SESPARSE_V1`, `BACKING_TYPE_SESPARSE_V2`. |
| `rdmCompatibility` | string enum | RDM compatibility mode. Values: `RDM_COMPATIBILITY_UNSPECIFIED`, `PHYSICAL_COMPATIBILITY`, `VIRTUAL_COMPATIBILITY`. |
| `shared` | boolean | Is VMDK shared with other VMs. |
| `vmdkMode` | string enum | VMDK disk mode. Values: `VMDK_MODE_UNSPECIFIED`, `DEPENDENT`, `INDEPENDENT_PERSISTENT`, `INDEPENDENT_NONPERSISTENT`. |

### `VmwareEnginePreferences` fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Commitment plan to consider when calculating costs for virtual machine insights and recommendations. If you are unsure which value to set, a 3 year commitment plan is often a good value to start with. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `ON_DEMAND`, `COMMITMENT_1_YEAR_MONTHLY_PAYMENTS`, `COMMITMENT_3_YEAR_MONTHLY_PAYMENTS`, `COMMITMENT_1_YEAR_UPFRONT_PAYMENT`, `COMMITMENT_3_YEAR_UPFRONT_PAYMENT`. |
| `cpuOvercommitRatio` | number (double) | CPU overcommit ratio. Acceptable values are between 1.0 and 8.0, with 0.1 increment. |
| `memoryOvercommitRatio` | number (double) | Memory overcommit ratio. Acceptable values are 1.0, 1.25, 1.5, 1.75 and 2.0. |
| `storageDeduplicationCompressionRatio` | number (double) | The Deduplication and Compression ratio is based on the logical (Used Before) space required to store data before applying deduplication and compression, in relation to the physical (Used After) space required after applying deduplication and compression. Specifically, the ratio is the Used Before space divided by the Used After space. For example, if the Used Before space is 3 GB, but the physical Used After space is 1 GB, the deduplication and compression ratio is 3x. Acceptable values are between 1.0 and 4.0. |

### `VmwareEnginePreferences` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `commitmentPlan` | string enum | Commitment plan to consider when calculating costs for virtual machine insights and recommendations. If you are unsure which value to set, a 3 year commitment plan is often a good value to start with. Values: `COMMITMENT_PLAN_UNSPECIFIED`, `ON_DEMAND`, `COMMITMENT_1_YEAR_MONTHLY_PAYMENTS`, `COMMITMENT_3_YEAR_MONTHLY_PAYMENTS`, `COMMITMENT_1_YEAR_UPFRONT_PAYMENT`, `COMMITMENT_3_YEAR_UPFRONT_PAYMENT`, `COMMITMENT_FLEXIBLE_3_YEAR_MONTHLY_PAYMENTS`, `COMMITMENT_FLEXIBLE_3_YEAR_UPFRONT_PAYMENT`. |
| `cpuOvercommitRatio` | number (double) | CPU overcommit ratio. Acceptable values are between 1.0 and 8.0, with 0.1 increment. |
| `licenseDiscountPercentage` | number (float) | Optional. Discount percentage for the license offered to you by Broadcom. Must be between 0 and 100. Only valid when service_type is set to SERVICE_TYPE_PORTABLE_LICENSE. |
| `machinePreferences` | VMwareEngineMachinePreferences | Optional. Preferences concerning the machine types to consider on Google Cloud VMware Engine. |
| `memoryOvercommitRatio` | number (double) | Memory overcommit ratio. Acceptable values are 1.0, 1.25, 1.5, 1.75 and 2.0. |
| `serviceType` | string enum | Optional. GCVE service type (fully licensed or portable license). Values: `SERVICE_TYPE_UNSPECIFIED`, `SERVICE_TYPE_FULLY_LICENSED`, `SERVICE_TYPE_PORTABLE_LICENSE`. |
| `storageDeduplicationCompressionRatio` | number (double) | The Deduplication and Compression ratio is based on the logical (Used Before) space required to store data before applying deduplication and compression, in relation to the physical (Used After) space required after applying deduplication and compression. Specifically, the ratio is the Used Before space divided by the Used After space. For example, if the Used Before space is 3 GB, but the physical Used After space is 1 GB, the deduplication and compression ratio is 3x. Acceptable values are between 1.0 and 4.0. |

### `VmwarePlatformDetails` fields

| Field | Type | Description |
|---|---|---|
| `esxHyperthreading` | string enum | Whether the ESX is hyperthreaded. Values: `HYPERTHREADING_STATUS_UNSPECIFIED`, `HYPERTHREADING_STATUS_DISABLED`, `HYPERTHREADING_STATUS_ENABLED`. |
| `esxVersion` | string | ESX version. |
| `osid` | string | VMware os enum - https://vdc-repo.vmware.com/vmwb-repository/dcr-public/da47f910-60ac-438b-8b9b-6122f4d14524/16b7274a-bf8b-4b4c-a05e-746f2aa93c8c/doc/vim.vm.GuestOsDescriptor.GuestOsIdentifier.html. |
| `vcenterFolder` | string | Folder name in vCenter where asset resides. |
| `vcenterUri` | string | vCenter URI used in collection. |
| `vcenterVersion` | string | vCenter version. |
| `vcenterVmId` | string | vCenter VM ID. |

### `XlsxOutputFile` fields

| Field | Type | Description |
|---|---|---|
| `signedUri` | SignedUri | Output only. Signed URI destination. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `migrationcenter` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/migrationcenter.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1.json, v1alpha1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `VirtualMachineArchitectureDetails.cpuThreadCount` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use VirtualMachineDetails.core_count instead."
- Source: https://migrationcenter.googleapis.com/$discovery/rest?version=v1, https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
