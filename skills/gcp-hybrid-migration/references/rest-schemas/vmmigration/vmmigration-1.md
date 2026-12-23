---
source:
  - https://vmmigration.googleapis.com/$discovery/rest?version=v1
  - https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1
---

# VM Migration API message schemas (vmmigration) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/vmmigration/`.

### `AccessKeyCredentials`

- Message describing AWS Credentials using access key id and secret.
- Version: v1 (same fields in v1alpha1)

### `AdaptationModifier`

- AdaptationModifier a modifier to be used for configuration of the OS adaptation process.
- Version: v1 (same fields in v1alpha1)

### `AdaptingOSStep`

- AdaptingOSStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AddGroupMigrationRequest`

- Request message for 'AddGroupMigration' request.
- Version: v1 (same fields in v1alpha1)

### `ApplianceVersion`

- Describes an appliance version.
- Version: v1 (same fields in v1alpha1)

### `AppliedLicense`

- AppliedLicense holds the license data returned by adaptation module report.
- Version: v1 (same fields in v1alpha1)

### `AvailableUpdates`

- Holds information about the available versions for upgrade.
- Version: v1 (same fields in v1alpha1)

### `AwsDiskDetails`

- The details of an AWS instance disk.
- Version: v1 (same fields in v1alpha1)

### `AwsSecurityGroup`

- AwsSecurityGroup describes a security group of an AWS VM.
- Version: v1 (same fields in v1alpha1)

### `AwsSourceDetails`

- AwsSourceDetails message describes a specific source details for the AWS source type.
- Version: v1 (same fields in v1alpha1)

### `AwsSourceDiskDetails`

- Represents the source AWS Disk details.
- Version: v1 (same fields in v1alpha1)

### `AwsSourceVmDetails`

- Represent the source AWS VM details.
- Version: v1 (same fields in v1alpha1)

### `AwsVmDetails`

- AwsVmDetails describes a VM in AWS.
- Version: v1 (same fields in v1alpha1)

### `AwsVmsDetails`

- AWSVmsDetails describes VMs in AWS.
- Version: v1 (same fields in v1alpha1)

### `AzureDiskDetails`

- The details of an Azure VM disk.
- Version: v1 (same fields in v1alpha1)

### `AzureSourceDetails`

- AzureSourceDetails message describes a specific source details for the Azure source type.
- Version: v1 (same fields in v1alpha1)

### `AzureSourceVmDetails`

- Represent the source Azure VM details.
- Version: v1 (same fields in v1alpha1)

### `AzureVmDetails`

- AzureVmDetails describes a VM in Azure.
- Version: v1 (same fields in v1alpha1)

### `AzureVmsDetails`

- AzureVmsDetails describes VMs in Azure.
- Version: v1 (same fields in v1alpha1)

### `BootDiskDefaults`

- BootDiskDefaults hold information about the boot disk of a VM.
- Version: v1 (same fields in v1alpha1)

### `CancelCloneJobRequest`

- Request message for 'CancelCloneJob' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelCutoverJobRequest`

- Request message for 'CancelCutoverJob' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelDiskMigrationJobRequest`

- Request message for 'CancelDiskMigrationJob' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelImageImportJobRequest`

- Request message for 'CancelImageImportJob' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ClientSecretCredentials`

- Message describing Azure Credentials using tenant ID, client ID and secret.
- Version: v1 (same fields in v1alpha1)

### `CloneJob`

- CloneJob describes the process of creating a clone of a MigratingVM to the requested target based on the latest successful uploaded snapshots. While the migration cycles of a MigratingVm take place, it is possible to verify the uploaded VM can be started in the cloud, by creating a clone. The clone can be created without any downtime, and it is created using the latest snapshots which are already in the cloud. The cloneJob is only responsible for its work, not its products, which means once it is finished, it will never touch the instance it created. It will only delete it in case of the CloneJob being cancelled or upon failure to clone.
- Version: v1

### `CloneJob` (v1alpha1)

- CloneJob describes the process of creating a clone of a MigratingVM to the requested target based on the latest successful uploaded snapshots. While the migration cycles of a MigratingVm take place, it is possible to verify the uploaded VM can be started in the cloud, by creating a clone. The clone can be created without any downtime, and it is created using the latest snapshots which are already in the cloud. The cloneJob is only responsible for its work, not its products, which means once it is finished, it will never touch the instance it created. It will only delete it in case of the CloneJob being cancelled or upon failure to clone.
- Version: v1alpha1

### `CloneStep`

- CloneStep holds information about the clone step progress.
- Version: v1 (same fields in v1alpha1)

### `ComputeEngineDisk`

- Compute Engine disk target details.
- Version: v1 (same fields in v1alpha1)

### `ComputeEngineDisksTargetDefaults`

- ComputeEngineDisksTargetDefaults is a collection of details for creating Persistent Disks in a target Compute Engine project.
- Version: v1 (same fields in v1alpha1)

### `ComputeEngineDisksTargetDetails`

- ComputeEngineDisksTargetDetails is a collection of created Persistent Disks details.
- Version: v1 (same fields in v1alpha1)

### `ComputeEngineTargetDefaults`

- ComputeEngineTargetDefaults is a collection of details for creating a VM in a target Compute Engine project.
- Version: v1 (same fields in v1alpha1)

### `ComputeEngineTargetDetails`

- ComputeEngineTargetDetails is a collection of details for creating a VM in a target Compute Engine project.
- Version: v1 (same fields in v1alpha1)

### `ComputeScheduling`

- Scheduling information for VM on maintenance/restart behaviour and node allocation in sole tenant nodes. Options for instance behavior when the host machine undergoes maintenance that may temporarily impact instance performance.
- Version: v1

### `ComputeScheduling` (v1alpha1)

- Scheduling information for VM on maintenance/restart behaviour and node allocation in sole tenant nodes. Options for instance behavior when the host machine undergoes maintenance that may temporarily impact instance performance.
- Version: v1alpha1

### `CopyingSourceDiskSnapshotStep`

- CopyingSourceDiskSnapshotStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CreatingImageStep`

- CreatingImageStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CreatingSourceDiskSnapshotStep`

- CreatingSourceDiskSnapshotStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CutoverForecast`

- CutoverForecast holds information about future CutoverJobs of a MigratingVm.
- Version: v1 (same fields in v1alpha1)

### `CutoverJob`

- CutoverJob message describes a cutover of a migrating VM. The CutoverJob is the operation of shutting down the VM, creating a snapshot and cloning the VM using the replicated snapshot.
- Version: v1

### `CutoverJob` (v1alpha1)

- CutoverJob message describes a cutover of a migrating VM. The CutoverJob is the operation of shutting down the VM, creating a snapshot and cloning the VM using the replicated snapshot.
- Version: v1alpha1

### `CutoverStep`

- CutoverStep holds information about the cutover step progress.
- Version: v1 (same fields in v1alpha1)

### `CycleStep`

- CycleStep holds information about a step progress.
- Version: v1 (same fields in v1alpha1)

### `DataDiskImageImport`

- Used when the image import is not using OS adaptation process.
- Version: v1 (same fields in v1alpha1)

### `DatacenterConnector`

- DatacenterConnector message describes a connector between the Source and Google Cloud, which is installed on a vmware datacenter (an OVA vm installed by the user) to connect the Datacenter to Google Cloud and support vm migration data transfer.
- Version: v1 (same fields in v1alpha1)

### `Disk`

- A message describing a data disk.
- Version: v1 (same fields in v1alpha1)

### `DiskImageDefaults`

- Contains details about the image source used to create the disk.
- Version: v1 (same fields in v1alpha1)

### `DiskImageTargetDetails`

- The target details of the image resource that will be created by the import job.
- Version: v1 (same fields in v1alpha1)

### `DiskMigrationJob`

- Describes the disk which will be migrated from the source environment. The source disk has to be unattached.
- Version: v1 (same fields in v1alpha1)

### `DiskMigrationJobTargetDetails`

- Details of the target disk in Compute Engine.
- Version: v1 (same fields in v1alpha1)

### `DiskMigrationStep`

- DiskMigrationStep holds information about the disk migration step progress.
- Version: v1 (same fields in v1alpha1)

### `DisksMigrationDisksTargetDefaults`

- Details for a disk only migration.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DisksMigrationDisksTargetDetails`

- Details for a disks-only migration.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DisksMigrationVmTargetDefaults`

- Details for creation of a VM that migrated data disks will be attached to.
- Version: v1 (same fields in v1alpha1)

### `DisksMigrationVmTargetDetails`

- Details for the VM created VM as part of disks migration.
- Version: v1 (same fields in v1alpha1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Encryption`

- Encryption message describes the details of the applied encryption.
- Version: v1 (same fields in v1alpha1)

### `Expiration`

- Expiration holds information about the expiration of a MigratingVm.
- Version: v1 (same fields in v1alpha1)

### `ExtendMigrationRequest`

- Request message for 'ExtendMigrationRequest' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `FetchInventoryResponse`

- Response message for fetchInventory.
- Version: v1 (same fields in v1alpha1)

### `FetchStorageInventoryResponse`

- Response message for fetchStorageInventory.
- Version: v1 (same fields in v1alpha1)

### `FinalizeMigrationRequest`

- Request message for 'FinalizeMigration' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Group`

- Describes message for 'Group' resource. The Group is a collections of several MigratingVms.
- Version: v1 (same fields in v1alpha1)

### `ImageImport`

- ImageImport describes the configuration of the image import to run.
- Version: v1 (same fields in v1alpha1)

### `ImageImportJob`

- ImageImportJob describes the progress and result of an image import.
- Version: v1 (same fields in v1alpha1)

### `ImageImportOsAdaptationParameters`

- Parameters affecting the OS adaptation process.
- Version: v1 (same fields in v1alpha1)

### `ImageImportStep`

- ImageImportStep holds information about the image import step progress.
- Version: v1 (same fields in v1alpha1)

### `InitializingImageImportStep`

- InitializingImageImportStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `InitializingReplicationStep`

- InitializingReplicationStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `InstantiatingMigratedVMStep`

- InstantiatingMigratedVMStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Link`

- Describes a URL link.
- Version: v1 (same fields in v1alpha1)

### `ListCloneJobsResponse`

- Response message for 'ListCloneJobs' request.
- Version: v1 (same fields in v1alpha1)

### `ListCutoverJobsResponse`

- Response message for 'ListCutoverJobs' request.
- Version: v1 (same fields in v1alpha1)

### `ListDatacenterConnectorsResponse`

- Response message for 'ListDatacenterConnectors' request.
- Version: v1 (same fields in v1alpha1)

### `ListDiskMigrationJobsResponse`

- Response message for 'ListDiskMigrationJobs' request.
- Version: v1 (same fields in v1alpha1)

### `ListGroupsResponse`

- Response message for 'ListGroups' request.
- Version: v1 (same fields in v1alpha1)

### `ListImageImportJobsResponse`

- Response message for 'ListImageImportJobs' call.
- Version: v1 (same fields in v1alpha1)

### `ListImageImportsResponse`

- Response message for 'ListImageImports' call.
- Version: v1 (same fields in v1alpha1)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1alpha1)

### `ListMigratingVmsResponse`

- Response message for 'ListMigratingVms' request.
- Version: v1 (same fields in v1alpha1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1alpha1)

### `ListReplicationCyclesResponse`

- Response message for 'ListReplicationCycles' request.
- Version: v1 (same fields in v1alpha1)

### `ListSourcesResponse`

- Response message for 'ListSources' request.
- Version: v1 (same fields in v1alpha1)

### `ListTargetProjectsResponse`

- Response message for 'ListTargetProjects' call.
- Version: v1 (same fields in v1alpha1)

### `ListUtilizationReportsResponse`

- Response message for 'ListUtilizationReports' request.
- Version: v1 (same fields in v1alpha1)

### `LoadingImageSourceFilesStep`

- LoadingImageSourceFilesStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `LocalizedMessage`

- Provides a localized error message that is safe to return to the user which can be attached to an RPC error.
- Version: v1 (same fields in v1alpha1)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1alpha1)

### `MachineImageParametersOverrides`

- Parameters overriding decisions based on the source machine image configurations.
- Version: v1 (same fields in v1alpha1)

### `MachineImageTargetDetails`

- The target details of the machine image resource that will be created by the image import job.
- Version: v1 (same fields in v1alpha1)

### `MigratingVm`

- MigratingVm describes the VM that will be migrated from a Source environment and its replication state.
- Version: v1

### `MigratingVm` (v1alpha1)

- MigratingVm describes the VM that will be migrated from a Source environment and its replication state.
- Version: v1alpha1

### `MigrationError`

- Represents migration resource error information that can be used with google.rpc.Status message. MigrationError is used to present the user with error information in migration operations.
- Version: v1 (same fields in v1alpha1)

### `MigrationWarning`

- Represents migration resource warning information that can be used with google.rpc.Status message. MigrationWarning is used to present the user with warning information in migration operations.
- Version: v1 (same fields in v1alpha1)

### `NetworkInterface`

- NetworkInterface represents a NIC of a VM.
- Version: v1 (same fields in v1alpha1)

### `OSDescription`

- A message describing the VM's OS. Including OS, Publisher, Offer and Plan if applicable.
- Version: v1 (same fields in v1alpha1)

### `OSDisk`

- A message describing the OS disk.
- Version: v1 (same fields in v1alpha1)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1alpha1)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha1)

### `PauseMigrationRequest`

- Request message for 'PauseMigration' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `PersistentDisk`

- Details of a created Persistent Disk.
- Version: v1 (same fields in v1alpha1)

### `PersistentDiskDefaults`

- Details for creation of a Persistent Disk.
- Version: v1 (same fields in v1alpha1)

### `PostProcessingStep`

- PostProcessingStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `PreparingVMDisksStep`

- PreparingVMDisksStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ProvisioningTargetDiskStep`

- ProvisioningTargetDiskStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `RemoveGroupMigrationRequest`

- Request message for 'RemoveMigration' request.
- Version: v1 (same fields in v1alpha1)

### `ReplicatingStep`

- ReplicatingStep contains specific step details.
- Version: v1 (same fields in v1alpha1)

### `ReplicationCycle`

- ReplicationCycle contains information about the current replication cycle status.
- Version: v1

### `ReplicationCycle` (v1alpha1)

- ReplicationCycle contains information about the current replication cycle status.
- Version: v1alpha1

### `ReplicationSync`

- ReplicationSync contain information about the last replica sync to the cloud.
- Version: v1 (same fields in v1alpha1)

### `ResumeMigrationRequest`

- Request message for 'ResumeMigration' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `RunDiskMigrationJobRequest`

- Request message for 'RunDiskMigrationJobRequest' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SchedulePolicy`

- A policy for scheduling replications.
- Version: v1 (same fields in v1alpha1)

### `SchedulingNodeAffinity`

- Node Affinity: the configuration of desired nodes onto which this Instance could be scheduled. Based on https://cloud.google.com/compute/docs/reference/rest/v1/instances/setScheduling
- Version: v1 (same fields in v1alpha1)

### `ServiceAccount`

- Service account to assign to the instance created by the machine image.
- Version: v1 (same fields in v1alpha1)

### `ShieldedInstanceConfig`

- Shielded instance configuration.
- Version: v1 (same fields in v1alpha1)

### `ShuttingDownSourceVMStep`

- ShuttingDownSourceVMStep contains specific step details.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SkipOsAdaptation`

- Mentions that the machine image import is not using OS adaptation process.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Source`

- Source message describes a specific vm migration Source resource. It contains the source environment information.
- Version: v1

### `Source` (v1alpha1)

- Source message describes a specific vm migration Source resource. It contains the source environment information.
- Version: v1alpha1

### `SourceStorageResource`

- SourceStorageResource describes a storage resource in the source.
- Version: v1 (same fields in v1alpha1)

### `StartMigrationRequest`

- Request message for 'StartMigrationRequest' request.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1alpha1)

### `Tag`

- Tag is an AWS tag representation.
- Version: v1 (same fields in v1alpha1)

### `TargetProject`

- TargetProject message represents a target Compute Engine project for a migration or a clone.
- Version: v1 (same fields in v1alpha1)

### `TargetVMDetails`

- TargetVMDetails is a collection of details for creating a VM in a target Compute Engine project.
- Version: v1alpha1

### `UpgradeApplianceRequest`

- Request message for 'UpgradeAppliance' request.
- Version: v1 (same fields in v1alpha1)

### `UpgradeStatus`

- UpgradeStatus contains information about upgradeAppliance operation.
- Version: v1 (same fields in v1alpha1)

### `UtilizationReport`

- Utilization report details the utilization (CPU, memory, etc.) of selected source VMs.
- Version: v1

### `UtilizationReport` (v1alpha1)

- Utilization report details the utilization (CPU, memory, etc.) of selected source VMs.
- Version: v1alpha1

### `VmAttachmentDetails`

- Details for attachment of the disk to a VM.
- Version: v1 (same fields in v1alpha1)

### `VmCapabilities`

- Migrating VM source information about the VM capabilities needed for some Compute Engine features.
- Version: v1 (same fields in v1alpha1)

### `VmUtilizationInfo`

- Utilization information of a single VM.
- Version: v1 (same fields in v1alpha1)

### Shape of `AccessKeyCredentials`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "accessKeyId": "string",
  "secretAccessKey": "string",
  "sessionToken": "string"
}
```

### Example `AccessKeyCredentials` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "accessKeyId": "",
  "secretAccessKey": "",
  "sessionToken": ""
}
```

## Options / Props

### `AccessKeyCredentials` fields

| Field | Type | Description |
|---|---|---|
| `accessKeyId` | string | AWS access key ID. |
| `secretAccessKey` | string | Input only. AWS secret access key. |
| `sessionToken` | string | Input only. AWS session token. Used only when AWS security token service (STS) is responsible for creating the temporary credentials. |

### `AdaptationModifier` fields

| Field | Type | Description |
|---|---|---|
| `modifier` | string | Optional. The modifier name. |
| `value` | string | Optional. The value of the modifier. The actual value depends on the modifier and can also be empty. |

### `AddGroupMigrationRequest` fields

| Field | Type | Description |
|---|---|---|
| `migratingVm` | string | The full path name of the MigratingVm to add. |

### `ApplianceVersion` fields

| Field | Type | Description |
|---|---|---|
| `critical` | boolean | Determine whether it's critical to upgrade the appliance to this version. |
| `releaseNotesUri` | string | Link to a page that contains the version release notes. |
| `uri` | string | A link for downloading the version. |
| `version` | string | The appliance version. |

### `AppliedLicense` fields

| Field | Type | Description |
|---|---|---|
| `osLicense` | string | The OS license returned from the adaptation module's report. |
| `type` | string enum | The license type that was used in OS adaptation. Values: `TYPE_UNSPECIFIED`, `NONE`, `PAYG`, `BYOL`. |

### `AvailableUpdates` fields

| Field | Type | Description |
|---|---|---|
| `inPlaceUpdate` | ApplianceVersion | The latest version for in place update. The current appliance can be updated to this version using the API or m4c CLI. |
| `newDeployableAppliance` | ApplianceVersion | The newest deployable version of the appliance. The current appliance can't be updated into this version, and the owner must manually deploy this OVA to a new appliance. |

### `AwsDiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `diskNumber` | integer (int32) | Output only. The ordinal number of the disk. |
| `sizeGb` | string (int64) | Output only. Size in GB. |
| `volumeId` | string | Output only. AWS volume ID. |

### `AwsSecurityGroup` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The AWS security group id. |
| `name` | string | The AWS security group name. |

### `AwsSourceDetails` fields

| Field | Type | Description |
|---|---|---|
| `accessKeyCreds` | AccessKeyCredentials | AWS Credentials using access key id and secret. |
| `awsRegion` | string | Immutable. The AWS region that the source VMs will be migrated from. |
| `error` | Status | Output only. Provides details on the state of the Source in case of an error. |
| `inventorySecurityGroupNames` | `array<string>` | AWS security group names to limit the scope of the source inventory. |
| `inventoryTagList` | `array<Tag>` | AWS resource tags to limit the scope of the source inventory. |
| `migrationResourcesUserTags` | `map<string, string>` | User specified tags to add to every M2VM generated resource in AWS. These tags will be set in addition to the default tags that are set as part of the migration process. The tags must not begin with the reserved prefix `m2vm`. |
| `publicIp` | string | Output only. The source's public IP. All communication initiated by this source will originate from this IP. |
| `state` | string enum | Output only. State of the source as determined by the health check. Values: `STATE_UNSPECIFIED`, `PENDING`, `FAILED`, `ACTIVE`. |

### `AwsSourceDiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `diskType` | string enum | Optional. Output only. Disk type. Values: `TYPE_UNSPECIFIED`, `GP2`, `GP3`, `IO1`, `IO2`, `ST1`, `SC1`, `STANDARD`. |
| `sizeGib` | string (int64) | Output only. Size in GiB. |
| `tags` | `map<string, string>` | Optional. Output only. A map of AWS volume tags. |
| `volumeId` | string | Required. AWS volume ID. |

### `AwsSourceVmDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. The VM architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `VM_ARCHITECTURE_X86_FAMILY`, `VM_ARCHITECTURE_ARM64`. |
| `committedStorageBytes` | string (int64) | Output only. The total size of the disks being migrated in bytes. |
| `disks` | `array<AwsDiskDetails>` | Output only. The disks attached to the source VM. |
| `firmware` | string enum | Output only. The firmware type of the source VM. Values: `FIRMWARE_UNSPECIFIED`, `EFI`, `BIOS`. |
| `vmCapabilitiesInfo` | VmCapabilities | Output only. Information about VM capabilities needed for some Compute Engine features. |

### `AwsVmDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The CPU architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `I386`, `X86_64`, `ARM64`, `X86_64_MAC`. |
| `bootOption` | string enum | The VM Boot Option. Values: `BOOT_OPTION_UNSPECIFIED`, `EFI`, `BIOS`. |
| `committedStorageMb` | string (int64) | The total size of the storage allocated to the VM in MB. |
| `cpuCount` | integer (int32) | The number of CPU cores the VM has. |
| `diskCount` | integer (int32) | The number of disks the VM has. |
| `displayName` | string | The display name of the VM. Note that this value is not necessarily unique. |
| `instanceType` | string | The instance type of the VM. |
| `memoryMb` | integer (int32) | The memory size of the VM in MB. |
| `osDescription` | string | The VM's OS. |
| `powerState` | string enum | Output only. The power state of the VM at the moment list was taken. Values: `POWER_STATE_UNSPECIFIED`, `ON`, `OFF`, `SUSPENDED`, `PENDING`. |
| `securityGroups` | `array<AwsSecurityGroup>` | The security groups the VM belongs to. |
| `sourceDescription` | string | The descriptive name of the AWS's source this VM is connected to. |
| `sourceId` | string | The id of the AWS's source this VM is connected to. |
| `tags` | `map<string, string>` | The tags of the VM. |
| `vcpuCount` | integer (int32) | The number of vCPUs the VM has. It is calculated as the number of CPU cores \* threads per CPU the VM has. |
| `virtualizationType` | string enum | The virtualization type. Values: `VM_VIRTUALIZATION_TYPE_UNSPECIFIED`, `HVM`, `PARAVIRTUAL`. |
| `vmId` | string | The VM ID in AWS. |
| `vpcId` | string | The VPC ID the VM belongs to. |
| `zone` | string | The AWS zone of the VM. |

### `AwsVmsDetails` fields

| Field | Type | Description |
|---|---|---|
| `details` | `array<AwsVmDetails>` | The details of the AWS VMs. |

### `AzureDiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `diskId` | string | Output only. Azure disk ID. |
| `diskNumber` | integer (int32) | Output only. The ordinal number of the disk. |
| `sizeGb` | string (int64) | Output only. Size in GB. |

### `AzureSourceDetails` fields

| Field | Type | Description |
|---|---|---|
| `azureLocation` | string | Immutable. The Azure location (region) that the source VMs will be migrated from. |
| `clientSecretCreds` | ClientSecretCredentials | Azure Credentials using tenant ID, client ID and secret. |
| `error` | Status | Output only. Provides details on the state of the Source in case of an error. |
| `migrationResourcesUserTags` | `map<string, string>` | User specified tags to add to every M2VM generated resource in Azure. These tags will be set in addition to the default tags that are set as part of the migration process. The tags must not begin with the reserved prefix `m4ce` or `m2vm`. |
| `resourceGroupId` | string | Output only. The ID of the Azure resource group that contains all resources related to the migration process of this source. |
| `state` | string enum | Output only. State of the source as determined by the health check. Values: `STATE_UNSPECIFIED`, `PENDING`, `FAILED`, `ACTIVE`. |
| `subscriptionId` | string | Immutable. Azure subscription ID. |

### `AzureSourceVmDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. The VM architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `VM_ARCHITECTURE_X86_FAMILY`, `VM_ARCHITECTURE_ARM64`. |
| `committedStorageBytes` | string (int64) | Output only. The total size of the disks being migrated in bytes. |
| `disks` | `array<AzureDiskDetails>` | Output only. The disks attached to the source VM. |
| `firmware` | string enum | Output only. The firmware type of the source VM. Values: `FIRMWARE_UNSPECIFIED`, `EFI`, `BIOS`. |
| `vmCapabilitiesInfo` | VmCapabilities | Output only. Information about VM capabilities needed for some Compute Engine features. |

### `AzureVmDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The CPU architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `VM_ARCHITECTURE_X86_FAMILY`, `VM_ARCHITECTURE_ARM64`. |
| `bootOption` | string enum | The VM Boot Option. Values: `BOOT_OPTION_UNSPECIFIED`, `EFI`, `BIOS`. |
| `committedStorageMb` | string (int64) | The total size of the storage allocated to the VM in MB. |
| `computerName` | string | The VM's ComputerName. |
| `cpuCount` | integer (int32) | The number of cpus the VM has. |
| `diskCount` | integer (int32) | The number of disks the VM has, including OS disk. |
| `disks` | `array<Disk>` | Description of the data disks. |
| `memoryMb` | integer (int32) | The memory size of the VM in MB. |
| `osDescription` | OSDescription | Description of the OS. |
| `osDisk` | OSDisk | Description of the OS disk. |
| `powerState` | string enum | The power state of the VM at the moment list was taken. Values: `POWER_STATE_UNSPECIFIED`, `STARTING`, `RUNNING`, `STOPPING`, `STOPPED`, `DEALLOCATING`, `DEALLOCATED`, `UNKNOWN`. |
| `tags` | `map<string, string>` | The tags of the VM. |
| `vmId` | string | The VM full path in Azure. |
| `vmSize` | string | VM size as configured in Azure. Determines the VM's hardware spec. |

### `AzureVmsDetails` fields

| Field | Type | Description |
|---|---|---|
| `details` | `array<AzureVmDetails>` | The details of the Azure VMs. |

### `BootDiskDefaults` fields

| Field | Type | Description |
|---|---|---|
| `deviceName` | string | Optional. Specifies a unique device name of your choice that is reflected into the /dev/disk/by-id/google-\* tree of a Linux operating system running within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine. This field is only applicable for persistent disks. |
| `diskName` | string | Optional. The name of the disk. |
| `diskType` | string enum | Optional. The type of disk provisioning to use for the VM. Values: `COMPUTE_ENGINE_DISK_TYPE_UNSPECIFIED`, `COMPUTE_ENGINE_DISK_TYPE_STANDARD`, `COMPUTE_ENGINE_DISK_TYPE_SSD`, `COMPUTE_ENGINE_DISK_TYPE_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED_HIGH_AVAILABILITY`. |
| `encryption` | Encryption | Optional. The encryption to apply to the boot disk. |
| `image` | DiskImageDefaults | The image to use when creating the disk. |

### `ClientSecretCredentials` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Azure client ID. |
| `clientSecret` | string | Input only. Azure client secret. |
| `tenantId` | string | Azure tenant ID. |

### `CloneJob` fields

| Field | Type | Description |
|---|---|---|
| `computeEngineDisksTargetDetails` | ComputeEngineDisksTargetDetails | Output only. Details of the target Persistent Disks in Compute Engine. |
| `computeEngineTargetDetails` | ComputeEngineTargetDetails | Output only. Details of the target VM in Compute Engine. |
| `createTime` | string (google-datetime) | Output only. The time the clone job was created (as an API call, not when it was actually created in the target). |
| `endTime` | string (google-datetime) | Output only. The time the clone job was ended. |
| `error` | Status | Output only. Provides details for the errors that led to the Clone Job's state. |
| `name` | string | Output only. The name of the clone. |
| `state` | string enum | Output only. State of the clone job. Values: `STATE_UNSPECIFIED`, `PENDING`, `ACTIVE`, `FAILED`, `SUCCEEDED`, `CANCELLED`, `CANCELLING`, `ADAPTING_OS`. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last updated. |
| `steps` | `array<CloneStep>` | Output only. The clone steps list representing its progress. |

### `CloneJob` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `computeEngineDisksTargetDetails` | ComputeEngineDisksTargetDetails | Output only. Details of the target Persistent Disks in Compute Engine. |
| `computeEngineTargetDetails` | ComputeEngineTargetDetails | Output only. Details of the target VM in Compute Engine. |
| `computeEngineVmDetails` | TargetVMDetails | Output only. Details of the VM in Compute Engine. Deprecated: Use compute_engine_target_details instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description). |
| `createTime` | string (google-datetime) | Output only. The time the clone job was created (as an API call, not when it was actually created in the target). |
| `endTime` | string (google-datetime) | Output only. The time the clone job was ended. |
| `error` | Status | Output only. Provides details for the errors that led to the Clone Job's state. |
| `name` | string | Output only. The name of the clone. |
| `state` | string enum | Output only. State of the clone job. Values: `STATE_UNSPECIFIED`, `PENDING`, `ACTIVE`, `FAILED`, `SUCCEEDED`, `CANCELLED`, `CANCELLING`, `ADAPTING_OS`. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last updated. |
| `steps` | `array<CloneStep>` | Output only. The clone steps list representing its progress. |
| `targetDetails` | TargetVMDetails | Output only. Details of the VM to create as the target of this clone job. Deprecated: Use compute_engine_target_details instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description). |

### `CloneStep` fields

| Field | Type | Description |
|---|---|---|
| `adaptingOs` | AdaptingOSStep | Adapting OS step. |
| `endTime` | string (google-datetime) | The time the step has ended. |
| `instantiatingMigratedVm` | InstantiatingMigratedVMStep | Instantiating migrated VM step. |
| `preparingVmDisks` | PreparingVMDisksStep | Preparing VM disks step. |
| `startTime` | string (google-datetime) | The time the step has started. |

### `ComputeEngineDisk` fields

| Field | Type | Description |
|---|---|---|
| `diskId` | string | Optional. Target Compute Engine Disk ID. This is the resource ID segment of the Compute Engine Disk to create. In the resource name compute/v1/projects/{project}/zones/{zone}/disks/disk1 "disk1" is the resource ID for the disk. |
| `diskType` | string enum | Required. The disk type to use. Values: `COMPUTE_ENGINE_DISK_TYPE_UNSPECIFIED`, `COMPUTE_ENGINE_DISK_TYPE_STANDARD`, `COMPUTE_ENGINE_DISK_TYPE_SSD`, `COMPUTE_ENGINE_DISK_TYPE_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED_HIGH_AVAILABILITY`. |
| `replicaZones` | `array<string>` | Optional. Replication zones of the regional disk. Should be of the form: projects/{target-project}/locations/{replica-zone} Currently only one replica zone is supported. |
| `zone` | string | Required. The Compute Engine zone in which to create the disk. Should be of the form: projects/{target-project}/locations/{zone} |

### `ComputeEngineDisksTargetDefaults` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<PersistentDiskDefaults>` | The details of each Persistent Disk to create. |
| `disksTargetDefaults` | DisksMigrationDisksTargetDefaults | Details of the disk only migration target. |
| `targetProject` | string | The full path of the resource of type TargetProject which represents the Compute Engine project in which to create the Persistent Disks. |
| `vmTargetDefaults` | DisksMigrationVmTargetDefaults | Details of the VM migration target. |
| `zone` | string | The zone in which to create the Persistent Disks. |

### `ComputeEngineDisksTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<PersistentDisk>` | The details of each created Persistent Disk. |
| `disksTargetDetails` | DisksMigrationDisksTargetDetails | Details of the disks-only migration target. |
| `vmTargetDetails` | DisksMigrationVmTargetDetails | Details for the VM the migrated data disks are attached to. |

### `ComputeEngineTargetDefaults` fields

| Field | Type | Description |
|---|---|---|
| `adaptationModifiers` | `array<AdaptationModifier>` | Optional. AdaptationModifiers are the set of modifiers used during OS adaptation. |
| `additionalLicenses` | `array<string>` | Additional licenses to assign to the VM. |
| `appliedLicense` | AppliedLicense | Output only. The OS license returned from the adaptation module report. |
| `bootConversion` | string enum | Optional. By default the virtual machine will keep its existing boot option. Setting this property will trigger an internal process which will convert the virtual machine from using the existing boot option to another. Values: `BOOT_CONVERSION_UNSPECIFIED`, `NONE`, `BIOS_TO_EFI`. |
| `bootOption` | string enum | Output only. The VM Boot Option, as set in the source VM. Values: `COMPUTE_ENGINE_BOOT_OPTION_UNSPECIFIED`, `COMPUTE_ENGINE_BOOT_OPTION_EFI`, `COMPUTE_ENGINE_BOOT_OPTION_BIOS`. |
| `computeScheduling` | ComputeScheduling (definitions by version: [`ComputeScheduling` (v1)](#computescheduling), [`ComputeScheduling` (v1alpha1)](#computescheduling-v1alpha1)) | Compute instance scheduling information (if empty default is used). |
| `diskReplicaZones` | `array<string>` | Optional. Additional replica zones of the target regional disks. If this list is not empty a regional disk will be created. The first supported zone would be the one stated in the zone field. The rest are taken from this list. Please refer to the regional disk creation API (https://cloud.google.com/compute/docs/regions-zones/global-regional-zonal-resources) for further details about regional vs zonal disks. If not specified, a zonal disk will be created in the same zone the VM is created. |
| `diskType` | string enum | The disk type to use in the VM. Values: `COMPUTE_ENGINE_DISK_TYPE_UNSPECIFIED`, `COMPUTE_ENGINE_DISK_TYPE_STANDARD`, `COMPUTE_ENGINE_DISK_TYPE_SSD`, `COMPUTE_ENGINE_DISK_TYPE_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED_HIGH_AVAILABILITY`. |
| `disks` | `array<PersistentDiskDefaults>` | Optional. The details of each disk to create. |
| `enableIntegrityMonitoring` | boolean | Optional. Defines whether the instance has integrity monitoring enabled. This can be set to true only if the VM boot option is EFI, and vTPM is enabled. |
| `enableVtpm` | boolean | Optional. Defines whether the instance has vTPM enabled. This can be set to true only if the VM boot option is EFI. |
| `encryption` | Encryption | Optional. Immutable. The encryption to apply to the VM disks. |
| `hostname` | string | The hostname to assign to the VM. |
| `labels` | `map<string, string>` | A map of labels to associate with the VM. |
| `licenseType` | string enum | The license type to use in OS adaptation. Values: `COMPUTE_ENGINE_LICENSE_TYPE_DEFAULT`, `COMPUTE_ENGINE_LICENSE_TYPE_PAYG`, `COMPUTE_ENGINE_LICENSE_TYPE_BYOL`. |
| `machineType` | string | The machine type to create the VM with. |
| `machineTypeSeries` | string | The machine type series to create the VM with. |
| `metadata` | `map<string, string>` | The metadata key/value pairs to assign to the VM. |
| `networkInterfaces` | `array<NetworkInterface>` | List of NICs connected to this VM. |
| `networkTags` | `array<string>` | A list of network tags to associate with the VM. |
| `secureBoot` | boolean | Defines whether the instance has Secure Boot enabled. This can be set to true only if the VM boot option is EFI. |
| `serviceAccount` | string | Optional. The service account to associate the VM with. The caller must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `storagePool` | string | Optional. If specified this will be the storage pool in which the disk is created. This is the full path of the storage pool resource, for example: "projects/my-project/zones/us-central1-a/storagePools/my-storage-pool". The storage pool must be in the same project and zone as the target disks. The storage pool's type must match the disk type. |
| `targetProject` | string | The full path of the resource of type TargetProject which represents the Compute Engine project in which to create this VM. |
| `vmName` | string | The name of the VM to create. |
| `zone` | string | The zone in which to create the VM. |

### `ComputeEngineTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `adaptationModifiers` | `array<AdaptationModifier>` | Optional. Modifiers to be used as configuration of the OS adaptation process. |
| `additionalLicenses` | `array<string>` | Additional licenses to assign to the VM. |
| `appliedLicense` | AppliedLicense | The OS license returned from the adaptation module report. |
| `bootConversion` | string enum | Optional. By default the virtual machine will keep its existing boot option. Setting this property will trigger an internal process which will convert the virtual machine from using the existing boot option to another. Values: `BOOT_CONVERSION_UNSPECIFIED`, `NONE`, `BIOS_TO_EFI`. |
| `bootOption` | string enum | The VM Boot Option, as set in the source VM. Values: `COMPUTE_ENGINE_BOOT_OPTION_UNSPECIFIED`, `COMPUTE_ENGINE_BOOT_OPTION_EFI`, `COMPUTE_ENGINE_BOOT_OPTION_BIOS`. |
| `computeScheduling` | ComputeScheduling (definitions by version: [`ComputeScheduling` (v1)](#computescheduling), [`ComputeScheduling` (v1alpha1)](#computescheduling-v1alpha1)) | Compute instance scheduling information (if empty default is used). |
| `diskReplicaZones` | `array<string>` | Optional. Additional replica zones of the target regional disks. If this list is not empty a regional disk will be created. The first supported zone would be the one stated in the zone field. The rest are taken from this list. Please refer to the regional disk creation API (https://cloud.google.com/compute/docs/regions-zones/global-regional-zonal-resources) for further details about regional vs zonal disks. If not specified, a zonal disk will be created in the same zone the VM is created. |
| `diskType` | string enum | The disk type to use in the VM. Values: `COMPUTE_ENGINE_DISK_TYPE_UNSPECIFIED`, `COMPUTE_ENGINE_DISK_TYPE_STANDARD`, `COMPUTE_ENGINE_DISK_TYPE_SSD`, `COMPUTE_ENGINE_DISK_TYPE_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED_HIGH_AVAILABILITY`. |
| `enableIntegrityMonitoring` | boolean | Optional. Defines whether the instance has integrity monitoring enabled. |
| `enableVtpm` | boolean | Optional. Defines whether the instance has vTPM enabled. |
| `encryption` | Encryption | Optional. The encryption to apply to the VM disks. |
| `hostname` | string | The hostname to assign to the VM. |
| `labels` | `map<string, string>` | A map of labels to associate with the VM. |
| `licenseType` | string enum | The license type to use in OS adaptation. Values: `COMPUTE_ENGINE_LICENSE_TYPE_DEFAULT`, `COMPUTE_ENGINE_LICENSE_TYPE_PAYG`, `COMPUTE_ENGINE_LICENSE_TYPE_BYOL`. |
| `machineType` | string | The machine type to create the VM with. |
| `machineTypeSeries` | string | The machine type series to create the VM with. |
| `metadata` | `map<string, string>` | The metadata key/value pairs to assign to the VM. |
| `networkInterfaces` | `array<NetworkInterface>` | List of NICs connected to this VM. |
| `networkTags` | `array<string>` | A list of network tags to associate with the VM. |
| `project` | string | The Google Cloud target project ID or project name. |
| `secureBoot` | boolean | Defines whether the instance has Secure Boot enabled. This can be set to true only if the VM boot option is EFI. |
| `serviceAccount` | string | The service account to associate the VM with. The caller must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `storagePool` | string | Optional. The storage pool used for the VM disks. If specified this will be the storage pool in which the disk is created. This is the full path of the storage pool resource, for example: "projects/my-project/zones/us-central1-a/storagePools/my-storage-pool". The storage pool must be in the same project and zone as the target disks. The storage pool's type must match the disk type. |
| `vmName` | string | The name of the VM to create. |
| `zone` | string | The zone in which to create the VM. |

### `ComputeScheduling` fields

| Field | Type | Description |
|---|---|---|
| `minNodeCpus` | integer (int32) | The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. Ignored if no node_affinites are configured. |
| `nodeAffinities` | `array<SchedulingNodeAffinity>` | A set of node affinity and anti-affinity configurations for sole tenant nodes. |
| `onHostMaintenance` | string enum | How the instance should behave when the host machine undergoes maintenance that may temporarily impact instance performance. Values: `ON_HOST_MAINTENANCE_UNSPECIFIED`, `TERMINATE`, `MIGRATE`. |
| `restartType` | string enum | Whether the Instance should be automatically restarted whenever it is terminated by Compute Engine (not terminated by user). This configuration is identical to `automaticRestart` field in Compute Engine create instance under scheduling. It was changed to an enum (instead of a boolean) to match the default value in Compute Engine which is automatic restart. Values: `RESTART_TYPE_UNSPECIFIED`, `AUTOMATIC_RESTART`, `NO_AUTOMATIC_RESTART`. |

### `ComputeScheduling` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `automaticRestart` | boolean | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `minNodeCpus` | integer (int32) | The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. Ignored if no node_affinites are configured. |
| `nodeAffinities` | `array<SchedulingNodeAffinity>` | A set of node affinity and anti-affinity configurations for sole tenant nodes. |
| `onHostMaintenance` | string enum | How the instance should behave when the host machine undergoes maintenance that may temporarily impact instance performance. Values: `ON_HOST_MAINTENANCE_UNSPECIFIED`, `TERMINATE`, `MIGRATE`. |
| `restartType` | string enum | Whether the Instance should be automatically restarted whenever it is terminated by Compute Engine (not terminated by user). This configuration is identical to `automaticRestart` field in Compute Engine create instance under scheduling. It was changed to an enum (instead of a boolean) to match the default value in Compute Engine which is automatic restart. Values: `RESTART_TYPE_UNSPECIFIED`, `AUTOMATIC_RESTART`, `NO_AUTOMATIC_RESTART`. |

### `CutoverForecast` fields

| Field | Type | Description |
|---|---|---|
| `estimatedCutoverJobDuration` | string (google-duration) | Output only. Estimation of the CutoverJob duration. |

### `CutoverJob` fields

| Field | Type | Description |
|---|---|---|
| `computeEngineDisksTargetDetails` | ComputeEngineDisksTargetDetails | Output only. Details of the target Persistent Disks in Compute Engine. |
| `computeEngineTargetDetails` | ComputeEngineTargetDetails | Output only. Details of the target VM in Compute Engine. |
| `createTime` | string (google-datetime) | Output only. The time the cutover job was created (as an API call, not when it was actually created in the target). |
| `endTime` | string (google-datetime) | Output only. The time the cutover job had finished. |
| `error` | Status | Output only. Provides details for the errors that led to the Cutover Job's state. |
| `name` | string | Output only. The name of the cutover job. |
| `progressPercent` | integer (int32) | Output only. The current progress in percentage of the cutover job. |
| `state` | string enum | Output only. State of the cutover job. Values: `STATE_UNSPECIFIED`, `PENDING`, `FAILED`, `SUCCEEDED`, `CANCELLED`, `CANCELLING`, `ACTIVE`, `ADAPTING_OS`. |
| `stateMessage` | string | Output only. A message providing possible extra details about the current state. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last updated. |
| `steps` | `array<CutoverStep>` | Output only. The cutover steps list representing its progress. |

### `CutoverJob` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `computeEngineDisksTargetDetails` | ComputeEngineDisksTargetDetails | Output only. Details of the target Persistent Disks in Compute Engine. |
| `computeEngineTargetDetails` | ComputeEngineTargetDetails | Output only. Details of the target VM in Compute Engine. |
| `computeEngineVmDetails` | TargetVMDetails | Output only. Details of the VM in Compute Engine. Deprecated: Use compute_engine_target_details instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description). |
| `createTime` | string (google-datetime) | Output only. The time the cutover job was created (as an API call, not when it was actually created in the target). |
| `endTime` | string (google-datetime) | Output only. The time the cutover job had finished. |
| `error` | Status | Output only. Provides details for the errors that led to the Cutover Job's state. |
| `name` | string | Output only. The name of the cutover job. |
| `progress` | integer (int32) | Output only. The current progress in percentage of the cutover job. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `progressPercent` | integer (int32) | Output only. The current progress in percentage of the cutover job. |
| `state` | string enum | Output only. State of the cutover job. Values: `STATE_UNSPECIFIED`, `PENDING`, `FAILED`, `SUCCEEDED`, `CANCELLED`, `CANCELLING`, `ACTIVE`, `ADAPTING_OS`. |
| `stateMessage` | string | Output only. A message providing possible extra details about the current state. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last updated. |
| `steps` | `array<CutoverStep>` | Output only. The cutover steps list representing its progress. |
| `targetDetails` | TargetVMDetails | Output only. Details of the VM to create as the target of this cutover job. Deprecated: Use compute_engine_target_details instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description). |

### `CutoverStep` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time the step has ended. |
| `finalSync` | ReplicationCycle (definitions by version: [`ReplicationCycle` (v1)](#replicationcycle), [`ReplicationCycle` (v1alpha1)](#replicationcycle-v1alpha1)) | Final sync step. |
| `instantiatingMigratedVm` | InstantiatingMigratedVMStep | Instantiating migrated VM step. |
| `preparingVmDisks` | PreparingVMDisksStep | Preparing VM disks step. |
| `previousReplicationCycle` | ReplicationCycle (definitions by version: [`ReplicationCycle` (v1)](#replicationcycle), [`ReplicationCycle` (v1alpha1)](#replicationcycle-v1alpha1)) | A replication cycle prior cutover step. |
| `shuttingDownSourceVm` | ShuttingDownSourceVMStep | Shutting down VM step. |
| `startTime` | string (google-datetime) | The time the step has started. |

### `CycleStep` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time the cycle step has ended. |
| `initializingReplication` | InitializingReplicationStep | Initializing replication step. |
| `postProcessing` | PostProcessingStep | Post processing step. |
| `replicating` | ReplicatingStep | Replicating step. |
| `startTime` | string (google-datetime) | The time the cycle step has started. |

### `DataDiskImageImport` fields

| Field | Type | Description |
|---|---|---|
| `guestOsFeatures` | `array<string>` | Optional. A list of guest OS features to apply to the imported image. These features are flags that are used by Compute Engine to enable certain capabilities for virtual machine instances that are created from the image. This field does not change the OS of the image; it only marks the image with the specified features. The user must ensure that the OS is compatible with the features. For a list of available features, see https://cloud.google.com/compute/docs/images/create-custom#guest-os-features. |

### `DatacenterConnector` fields

| Field | Type | Description |
|---|---|---|
| `applianceInfrastructureVersion` | string | Output only. Appliance OVA version. This is the OVA which is manually installed by the user and contains the infrastructure for the automatically updatable components on the appliance. |
| `applianceSoftwareVersion` | string | Output only. Appliance last installed update bundle version. This is the version of the automatically updatable components on the appliance. |
| `availableVersions` | AvailableUpdates | Output only. The available versions for updating this appliance. |
| `bucket` | string | Output only. The communication channel between the datacenter connector and Google Cloud. |
| `createTime` | string (google-datetime) | Output only. The time the connector was created (as an API call, not when it was actually installed). |
| `error` | Status | Output only. Provides details on the state of the Datacenter Connector in case of an error. |
| `name` | string | Output only. The connector's name. |
| `registrationId` | string | Immutable. A unique key for this connector. This key is internal to the OVA connector and is supplied with its creation during the registration process and can not be modified. |
| `serviceAccount` | string | The service account to use in the connector when communicating with the cloud. |
| `state` | string enum | Output only. State of the DatacenterConnector, as determined by the health checks. Values: `STATE_UNSPECIFIED`, `PENDING`, `OFFLINE`, `FAILED`, `ACTIVE`. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last set. |
| `updateTime` | string (google-datetime) | Output only. The last time the connector was updated with an API call. |
| `upgradeStatus` | UpgradeStatus | Output only. The status of the current / last upgradeAppliance operation. |
| `version` | string | The version running in the DatacenterConnector. This is supplied by the OVA connector during the registration process and can not be modified. |

### `Disk` fields

| Field | Type | Description |
|---|---|---|
| `lun` | integer (int32) | The disk's Logical Unit Number (LUN). |
| `name` | string | The disk name. |
| `sizeGb` | integer (int32) | The disk size in GB. |

### `DiskImageDefaults` fields

| Field | Type | Description |
|---|---|---|
| `sourceImage` | string | Required. The Image resource used when creating the disk. |

### `DiskImageTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `additionalLicenses` | `array<string>` | Optional. Additional licenses to assign to the image. Format: https://www.googleapis.com/compute/v1/projects/PROJECT_ID/global/licenses/LICENSE_NAME Or https://www.googleapis.com/compute/beta/projects/PROJECT_ID/global/licenses/LICENSE_NAME |
| `dataDiskImageImport` | DataDiskImageImport | Optional. Use to skip OS adaptation process. |
| `description` | string | Optional. An optional description of the image. |
| `encryption` | Encryption | Immutable. The encryption to apply to the image. |
| `familyName` | string | Optional. The name of the image family to which the new image belongs. |
| `imageName` | string | Required. The name of the image to be created. |
| `labels` | `map<string, string>` | Optional. A map of labels to associate with the image. |
| `osAdaptationParameters` | ImageImportOsAdaptationParameters | Optional. Use to set the parameters relevant for the OS adaptation process. |
| `singleRegionStorage` | boolean | Optional. Set to true to set the image storageLocations to the single region of the import job. When false, the closest multi-region is selected. |
| `targetProject` | string | Required. Reference to the TargetProject resource that represents the target project in which the imported image will be created. |

### `DiskMigrationJob` fields

| Field | Type | Description |
|---|---|---|
| `awsSourceDiskDetails` | AwsSourceDiskDetails | Details of the unattached AWS source disk. |
| `createTime` | string (google-datetime) | Output only. The time the DiskMigrationJob resource was created. |
| `errors` | `array<Status>` | Output only. Provides details on the errors that led to the disk migration job's state in case of an error. |
| `name` | string | Output only. Identifier. The identifier of the DiskMigrationJob. |
| `state` | string enum | Output only. State of the DiskMigrationJob. Values: `STATE_UNSPECIFIED`, `READY`, `RUNNING`, `SUCCEEDED`, `CANCELLING`, `CANCELLED`, `FAILED`. |
| `steps` | `array<DiskMigrationStep>` | Output only. The disk migration steps list representing its progress. |
| `targetDetails` | DiskMigrationJobTargetDetails | Required. Details of the target Disk in Compute Engine. |
| `updateTime` | string (google-datetime) | Output only. The last time the DiskMigrationJob resource was updated. |

### `DiskMigrationJobTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `encryption` | Encryption | Optional. The encryption to apply to the disk. If the DiskMigrationJob parent Source resource has an encryption, this field must be set to the same encryption key. |
| `labels` | `map<string, string>` | Optional. A map of labels to associate with the disk. |
| `targetDisk` | ComputeEngineDisk | Required. The target disk. |
| `targetProject` | string | Required. The name of the resource of type TargetProject which represents the Compute Engine project in which to create the disk. Should be of the form: projects/{project}/locations/global/targetProjects/{target-project} |

### `DiskMigrationStep` fields

| Field | Type | Description |
|---|---|---|
| `copyingSourceDiskSnapshot` | CopyingSourceDiskSnapshotStep | Copying source disk snapshot step. |
| `creatingSourceDiskSnapshot` | CreatingSourceDiskSnapshotStep | Creating source disk snapshot step. |
| `endTime` | string (google-datetime) | Output only. The time the step has ended. |
| `provisioningTargetDisk` | ProvisioningTargetDiskStep | Creating target disk step. |
| `startTime` | string (google-datetime) | Output only. The time the step has started. |

### `DisksMigrationVmTargetDefaults` fields

| Field | Type | Description |
|---|---|---|
| `additionalLicenses` | `array<string>` | Optional. Additional licenses to assign to the VM. |
| `bootDiskDefaults` | BootDiskDefaults | Optional. Details of the boot disk of the VM. |
| `computeScheduling` | ComputeScheduling (definitions by version: [`ComputeScheduling` (v1)](#computescheduling), [`ComputeScheduling` (v1alpha1)](#computescheduling-v1alpha1)) | Optional. Compute instance scheduling information (if empty default is used). |
| `enableIntegrityMonitoring` | boolean | Optional. Defines whether the instance has integrity monitoring enabled. |
| `enableVtpm` | boolean | Optional. Defines whether the instance has vTPM enabled. |
| `encryption` | Encryption | Optional. The encryption to apply to the VM. |
| `hostname` | string | Optional. The hostname to assign to the VM. |
| `labels` | `map<string, string>` | Optional. A map of labels to associate with the VM. |
| `machineType` | string | Required. The machine type to create the VM with. |
| `machineTypeSeries` | string | Optional. The machine type series to create the VM with. For presentation only. |
| `metadata` | `map<string, string>` | Optional. The metadata key/value pairs to assign to the VM. |
| `networkInterfaces` | `array<NetworkInterface>` | Optional. NICs to attach to the VM. |
| `networkTags` | `array<string>` | Optional. A list of network tags to associate with the VM. |
| `secureBoot` | boolean | Optional. Defines whether the instance has Secure Boot enabled. This can be set to true only if the VM boot option is EFI. |
| `serviceAccount` | string | Optional. The service account to associate the VM with. The caller must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `vmName` | string | Required. The name of the VM to create. |

### `DisksMigrationVmTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `vmUri` | string | Output only. The URI of the Compute Engine VM. |

### `Encryption` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. The name of the encryption key that is stored in Google Cloud KMS. |

### `Expiration` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | Output only. Timestamp of when this resource is considered expired. |
| `extendable` | boolean | Output only. Describes whether the expiration can be extended. |
| `extensionCount` | integer (int32) | Output only. The number of times expiration was extended. |

### `FetchInventoryResponse` fields

| Field | Type | Description |
|---|---|---|
| `awsVms` | AwsVmsDetails | The description of the VMs in a Source of type AWS. |
| `azureVms` | AzureVmsDetails | The description of the VMs in a Source of type Azure. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the source was last queried (if the result is from the cache). |
| `vmwareVms` | VmwareVmsDetails | The description of the VMs in a Source of type Vmware. |

### `FetchStorageInventoryResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `resources` | `array<SourceStorageResource>` | The list of storage resources in the source. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the source was last queried (if the result is from the cache). |

### `Group` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time timestamp. |
| `description` | string | User-provided description of the group. |
| `displayName` | string | Display name is a user defined name for this group which can be updated. |
| `migrationTargetType` | string enum | Immutable. The target type of this group. Values: `MIGRATION_TARGET_TYPE_UNSPECIFIED`, `MIGRATION_TARGET_TYPE_GCE`, `MIGRATION_TARGET_TYPE_DISKS`. |
| `name` | string | Output only. The Group name. |
| `updateTime` | string (google-datetime) | Output only. The update time timestamp. |

### `ImageImport` fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageUri` | string | Immutable. The path to the Cloud Storage file from which the image should be imported. |
| `createTime` | string (google-datetime) | Output only. The time the image import was created. |
| `diskImageTargetDefaults` | DiskImageTargetDetails | Immutable. Target details for importing a disk image, will be used by ImageImportJob. |
| `encryption` | Encryption | Immutable. The encryption details used by the image import process during the image adaptation for Compute Engine. |
| `machineImageTargetDefaults` | MachineImageTargetDetails | Immutable. Target details for importing a machine image, will be used by ImageImportJob. |
| `name` | string | Output only. The resource path of the ImageImport. |
| `recentImageImportJobs` | `array<ImageImportJob>` | Output only. The result of the most recent runs for this ImageImport. All jobs for this ImageImport can be listed via ListImageImportJobs. |

### `ImageImportJob` fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageUri` | string | Output only. The path to the Cloud Storage file from which the image should be imported. |
| `createTime` | string (google-datetime) | Output only. The time the image import was created (as an API call, not when it was actually created in the target). |
| `createdResources` | `array<string>` | Output only. The resource paths of the resources created by the image import job. |
| `diskImageTargetDetails` | DiskImageTargetDetails | Output only. Target details used to import a disk image. |
| `endTime` | string (google-datetime) | Output only. The time the image import was ended. |
| `errors` | `array<Status>` | Output only. Provides details on the error that led to the image import state in case of an error. |
| `machineImageTargetDetails` | MachineImageTargetDetails | Output only. Target details used to import a machine image. |
| `name` | string | Output only. The resource path of the ImageImportJob. |
| `state` | string enum | Output only. The state of the image import. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLING`, `CANCELLED`. |
| `steps` | `array<ImageImportStep>` | Output only. The image import steps list representing its progress. |
| `warnings` | `array<MigrationWarning>` | Output only. Warnings that occurred during the image import. |

### `ImageImportOsAdaptationParameters` fields

| Field | Type | Description |
|---|---|---|
| `adaptationModifiers` | `array<AdaptationModifier>` | Optional. Modifiers to be used as configuration of the OS adaptation process. |
| `bootConversion` | string enum | Optional. By default the image will keep its existing boot option. Setting this property will trigger an internal process which will convert the image from using the existing boot option to another. The size of the boot disk might be increased to allow the conversion Values: `BOOT_CONVERSION_UNSPECIFIED`, `NONE`, `BIOS_TO_EFI`. |
| `generalize` | boolean | Optional. Set to true in order to generalize the imported image. The generalization process enables co-existence of multiple VMs created from the same image. For Windows, generalizing the image removes computer-specific information such as installed drivers and the computer security identifier (SID). |
| `licenseType` | string enum | Optional. Choose which type of license to apply to the imported image. Values: `COMPUTE_ENGINE_LICENSE_TYPE_DEFAULT`, `COMPUTE_ENGINE_LICENSE_TYPE_PAYG`, `COMPUTE_ENGINE_LICENSE_TYPE_BYOL`. |

### `ImageImportStep` fields

| Field | Type | Description |
|---|---|---|
| `adaptingOs` | AdaptingOSStep | Adapting OS step. |
| `creatingImage` | CreatingImageStep | Creating image step. |
| `endTime` | string (google-datetime) | Output only. The time the step has ended. |
| `initializing` | InitializingImageImportStep | Initializing step. |
| `loadingSourceFiles` | LoadingImageSourceFilesStep | Loading source files step. |
| `startTime` | string (google-datetime) | Output only. The time the step has started. |

### `Link` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Describes what the link offers. |
| `url` | string | The URL of the link. |

### `ListCloneJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cloneJobs` | `array<CloneJob>` (definitions by version: [`CloneJob` (v1)](#clonejob), [`CloneJob` (v1alpha1)](#clonejob-v1alpha1)) | Output only. The list of clone jobs response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListCutoverJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cutoverJobs` | `array<CutoverJob>` (definitions by version: [`CutoverJob` (v1)](#cutoverjob), [`CutoverJob` (v1alpha1)](#cutoverjob-v1alpha1)) | Output only. The list of cutover jobs response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListDatacenterConnectorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datacenterConnectors` | `array<DatacenterConnector>` | Output only. The list of sources response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListDiskMigrationJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `diskMigrationJobs` | `array<DiskMigrationJob>` | Output only. The list of the disk migration jobs. |
| `nextPageToken` | string | Optional. Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `groups` | `array<Group>` | Output only. The list of groups response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListImageImportJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `imageImportJobs` | `array<ImageImportJob>` | Output only. The list of target response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListImageImportsResponse` fields

| Field | Type | Description |
|---|---|---|
| `imageImports` | `array<ImageImport>` | Output only. The list of target response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListMigratingVmsResponse` fields

| Field | Type | Description |
|---|---|---|
| `migratingVms` | `array<MigratingVm>` (definitions by version: [`MigratingVm` (v1)](#migratingvm), [`MigratingVm` (v1alpha1)](#migratingvm-v1alpha1)) | Output only. The list of Migrating VMs response. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListReplicationCyclesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `replicationCycles` | `array<ReplicationCycle>` (definitions by version: [`ReplicationCycle` (v1)](#replicationcycle), [`ReplicationCycle` (v1alpha1)](#replicationcycle-v1alpha1)) | Output only. The list of replication cycles response. |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListSourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `sources` | `array<Source>` (definitions by version: [`Source` (v1)](#source), [`Source` (v1alpha1)](#source-v1alpha1)) | Output only. The list of sources response. |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListTargetProjectsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetProjects` | `array<TargetProject>` | Output only. The list of target response. |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |

### `ListUtilizationReportsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Output only. Locations that could not be reached. |
| `utilizationReports` | `array<UtilizationReport>` (definitions by version: [`UtilizationReport` (v1)](#utilizationreport), [`UtilizationReport` (v1alpha1)](#utilizationreport-v1alpha1)) | Output only. The list of reports. |

### `LocalizedMessage` fields

| Field | Type | Description |
|---|---|---|
| `locale` | string | The locale used following the specification defined at https://www.rfc-editor.org/rfc/bcp/bcp47.txt. Examples are: "en-US", "fr-CH", "es-MX" |
| `message` | string | The localized error message in the above locale. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `MachineImageParametersOverrides` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Optional. The machine type to create the MachineImage with. If empty, the service will choose a relevant machine type based on the information from the source image. For more information about machine types, please refer to https://cloud.google.com/compute/docs/machine-resource. |

### `MachineImageTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `additionalLicenses` | `array<string>` | Optional. Additional licenses to assign to the instance created by the machine image. Format: https://www.googleapis.com/compute/v1/projects/PROJECT_ID/global/licenses/LICENSE_NAME Or https://www.googleapis.com/compute/beta/projects/PROJECT_ID/global/licenses/LICENSE_NAME |
| `description` | string | Optional. An optional description of the machine image. |
| `encryption` | Encryption | Immutable. The encryption to apply to the machine image. If the Image Import resource has an encryption, this field must be set to the same encryption key. |
| `labels` | `map<string, string>` | Optional. The labels to apply to the instance created by the machine image. |
| `machineImageName` | string | Required. The name of the machine image to be created. |
| `machineImageParametersOverrides` | MachineImageParametersOverrides | Optional. Parameters overriding decisions based on the source machine image configurations. |
| `networkInterfaces` | `array<NetworkInterface>` | Optional. The network interfaces to create with the instance created by the machine image. Internal and external IP addresses, and network tiers are ignored for machine image import. |
| `osAdaptationParameters` | ImageImportOsAdaptationParameters | Optional. Use to set the parameters relevant for the OS adaptation process. |
| `serviceAccount` | ServiceAccount | Optional. The service account to assign to the instance created by the machine image. The caller must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Optional. Shielded instance configuration. |
| `singleRegionStorage` | boolean | Optional. Set to true to set the machine image storageLocations to the single region of the import job. When false, the closest multi-region is selected. |
| `skipOsAdaptation` | SkipOsAdaptation | Optional. Use to skip OS adaptation process. |
| `tags` | `array<string>` | Optional. The tags to apply to the instance created by the machine image. |
| `targetProject` | string | Required. Reference to the TargetProject resource that represents the target project in which the imported machine image will be created. |

### `MigratingVm` fields

| Field | Type | Description |
|---|---|---|
| `awsSourceVmDetails` | AwsSourceVmDetails | Output only. Details of the VM from an AWS source. |
| `azureSourceVmDetails` | AzureSourceVmDetails | Output only. Details of the VM from an Azure source. |
| `computeEngineDisksTargetDefaults` | ComputeEngineDisksTargetDefaults | Details of the target Persistent Disks in Compute Engine. |
| `computeEngineTargetDefaults` | ComputeEngineTargetDefaults | Details of the target VM in Compute Engine. |
| `createTime` | string (google-datetime) | Output only. The time the migrating VM was created (this refers to this resource and not to the time it was installed in the source). |
| `currentSyncInfo` | ReplicationCycle (definition for this version: [`ReplicationCycle` (v1)](#replicationcycle)) | Output only. Details of the current running replication cycle. |
| `cutoverForecast` | CutoverForecast | Output only. Provides details of future CutoverJobs of a MigratingVm. Set to empty when cutover forecast is unavailable. |
| `description` | string | The description attached to the migrating VM by the user. |
| `displayName` | string | The display name attached to the MigratingVm by the user. |
| `error` | Status | Output only. Provides details on the state of the Migrating VM in case of an error in replication. |
| `expiration` | Expiration | Output only. Provides details about the expiration state of the migrating VM. |
| `group` | string | Output only. The group this migrating vm is included in, if any. The group is represented by the full path of the appropriate Group resource. |
| `labels` | `map<string, string>` | The labels of the migrating VM. |
| `lastReplicationCycle` | ReplicationCycle (definition for this version: [`ReplicationCycle` (v1)](#replicationcycle)) | Output only. Details of the last replication cycle. This will be updated whenever a replication cycle is finished and is not to be confused with last_sync which is only updated on successful replication cycles. |
| `lastSync` | ReplicationSync | Output only. The most updated snapshot created time in the source that finished replication. |
| `name` | string | Output only. The identifier of the MigratingVm. |
| `policy` | SchedulePolicy | The replication schedule policy. |
| `recentCloneJobs` | `array<CloneJob>` (definition for this version: [`CloneJob` (v1)](#clonejob)) | Output only. The recent clone jobs performed on the migrating VM. This field holds the vm's last completed clone job and the vm's running clone job, if one exists. Note: To have this field populated you need to explicitly request it via the "view" parameter of the Get/List request. |
| `recentCutoverJobs` | `array<CutoverJob>` (definition for this version: [`CutoverJob` (v1)](#cutoverjob)) | Output only. The recent cutover jobs performed on the migrating VM. This field holds the vm's last completed cutover job and the vm's running cutover job, if one exists. Note: To have this field populated you need to explicitly request it via the "view" parameter of the Get/List request. |
| `sourceVmId` | string | The unique ID of the VM in the source. The VM's name in vSphere can be changed, so this is not the VM's name but rather its moRef id. This id is of the form vm-. |
| `state` | string enum | Output only. State of the MigratingVm. Values: `STATE_UNSPECIFIED`, `PENDING`, `READY`, `FIRST_SYNC`, `ACTIVE`, `CUTTING_OVER`, `CUTOVER`, `FINAL_SYNC`, `PAUSED`, `FINALIZING`, `FINALIZED`, `ERROR`, `EXPIRED`, `FINALIZED_EXPIRED`. |
| `stateTime` | string (google-datetime) | Output only. The last time the migrating VM state was updated. |
| `updateTime` | string (google-datetime) | Output only. The last time the migrating VM resource was updated. |
| `vmwareSourceVmDetails` | VmwareSourceVmDetails | Output only. Details of the VM from a Vmware source. |

### `MigratingVm` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `awsSourceVmDetails` | AwsSourceVmDetails | Output only. Details of the VM from an AWS source. |
| `azureSourceVmDetails` | AzureSourceVmDetails | Output only. Details of the VM from an Azure source. |
| `computeEngineDisksTargetDefaults` | ComputeEngineDisksTargetDefaults | Details of the target Persistent Disks in Compute Engine. |
| `computeEngineTargetDefaults` | ComputeEngineTargetDefaults | Details of the target VM in Compute Engine. |
| `computeEngineVmDefaults` | TargetVMDetails | Details of the VM in Compute Engine. Deprecated: Use compute_engine_target_defaults instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDefaults` (`compute_engine_target_defaults` in the description). |
| `createTime` | string (google-datetime) | Output only. The time the migrating VM was created (this refers to this resource and not to the time it was installed in the source). |
| `currentSyncInfo` | ReplicationCycle (definition for this version: [`ReplicationCycle` (v1alpha1)](#replicationcycle-v1alpha1)) | Output only. Details of the current running replication cycle. |
| `cutoverForecast` | CutoverForecast | Output only. Provides details of future CutoverJobs of a MigratingVm. Set to empty when cutover forecast is unavailable. |
| `description` | string | The description attached to the migrating VM by the user. |
| `displayName` | string | The display name attached to the MigratingVm by the user. |
| `error` | Status | Output only. Provides details on the state of the Migrating VM in case of an error in replication. |
| `expiration` | Expiration | Output only. Provides details about the expiration state of the migrating VM. |
| `group` | string | Output only. The group this migrating vm is included in, if any. The group is represented by the full path of the appropriate Group resource. |
| `labels` | `map<string, string>` | The labels of the migrating VM. |
| `lastReplicationCycle` | ReplicationCycle (definition for this version: [`ReplicationCycle` (v1alpha1)](#replicationcycle-v1alpha1)) | Output only. Details of the last replication cycle. This will be updated whenever a replication cycle is finished and is not to be confused with last_sync which is only updated on successful replication cycles. |
| `lastSync` | ReplicationSync | Output only. The most updated snapshot created time in the source that finished replication. |
| `name` | string | Output only. The identifier of the MigratingVm. |
| `policy` | SchedulePolicy | The replication schedule policy. |
| `recentCloneJobs` | `array<CloneJob>` (definition for this version: [`CloneJob` (v1alpha1)](#clonejob-v1alpha1)) | Output only. The recent clone jobs performed on the migrating VM. This field holds the vm's last completed clone job and the vm's running clone job, if one exists. Note: To have this field populated you need to explicitly request it via the "view" parameter of the Get/List request. |
| `recentCutoverJobs` | `array<CutoverJob>` (definition for this version: [`CutoverJob` (v1alpha1)](#cutoverjob-v1alpha1)) | Output only. The recent cutover jobs performed on the migrating VM. This field holds the vm's last completed cutover job and the vm's running cutover job, if one exists. Note: To have this field populated you need to explicitly request it via the "view" parameter of the Get/List request. |
| `sourceVmId` | string | The unique ID of the VM in the source. The VM's name in vSphere can be changed, so this is not the VM's name but rather its moRef id. This id is of the form vm-. |
| `state` | string enum | Output only. State of the MigratingVm. Values: `STATE_UNSPECIFIED`, `PENDING`, `READY`, `FIRST_SYNC`, `ACTIVE`, `CUTTING_OVER`, `CUTOVER`, `FINAL_SYNC`, `PAUSED`, `FINALIZING`, `FINALIZED`, `ERROR`, `EXPIRED`, `FINALIZED_EXPIRED`. |
| `stateTime` | string (google-datetime) | Output only. The last time the migrating VM state was updated. |
| `targetDefaults` | TargetVMDetails | The default configuration of the target VM that will be created in Google Cloud as a result of the migration. Deprecated: Use compute_engine_target_defaults instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDefaults` (`compute_engine_target_defaults` in the description). |
| `updateTime` | string (google-datetime) | Output only. The last time the migrating VM resource was updated. |
| `vmwareSourceVmDetails` | VmwareSourceVmDetails | Output only. Details of the VM from a Vmware source. |

### `MigrationError` fields

| Field | Type | Description |
|---|---|---|
| `actionItem` | LocalizedMessage | Output only. Suggested action for solving the error. |
| `code` | string enum | Output only. The error code. Values: `ERROR_CODE_UNSPECIFIED`, `UNKNOWN_ERROR`, `SOURCE_VALIDATION_ERROR`, `SOURCE_REPLICATION_ERROR`, `TARGET_REPLICATION_ERROR`, `OS_ADAPTATION_ERROR`, `CLONE_ERROR`, `CUTOVER_ERROR`, `UTILIZATION_REPORT_ERROR`, `APPLIANCE_UPGRADE_ERROR`, `IMAGE_IMPORT_ERROR`, `DISK_MIGRATION_ERROR`. |
| `errorMessage` | LocalizedMessage | Output only. The localized error message. |
| `errorTime` | string (google-datetime) | Output only. The time the error occurred. |
| `helpLinks` | `array<Link>` | Output only. URL(s) pointing to additional information on handling the current error. |

### `MigrationWarning` fields

| Field | Type | Description |
|---|---|---|
| `actionItem` | LocalizedMessage | Output only. Suggested action for solving the warning. |
| `code` | string enum | The warning code. Values: `WARNING_CODE_UNSPECIFIED`, `ADAPTATION_WARNING`. |
| `helpLinks` | `array<Link>` | Output only. URL(s) pointing to additional information on handling the current warning. |
| `warningMessage` | LocalizedMessage | Output only. The localized warning message. |
| `warningTime` | string (google-datetime) | The time the warning occurred. |

### `NetworkInterface` fields

| Field | Type | Description |
|---|---|---|
| `externalIp` | string | Optional. The external IP to define in the NIC. |
| `internalIp` | string | Optional. The internal IP to define in the NIC. The formats accepted are: `ephemeral` \ ipv4 address \ a named address resource full path. |
| `network` | string | Optional. The network to connect the NIC to. |
| `networkTier` | string enum | Optional. The networking tier used for optimizing connectivity between instances and systems on the internet. Applies only for external ephemeral IP addresses. If left empty, will default to PREMIUM. Values: `COMPUTE_ENGINE_NETWORK_TIER_UNSPECIFIED`, `NETWORK_TIER_STANDARD`, `NETWORK_TIER_PREMIUM`. |
| `subnetwork` | string | Optional. The subnetwork to connect the NIC to. |

### `OSDescription` fields

| Field | Type | Description |
|---|---|---|
| `offer` | string | OS offer. |
| `plan` | string | OS plan. |
| `publisher` | string | OS publisher. |
| `type` | string | OS type. |

### `OSDisk` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The disk's full name. |
| `sizeGb` | integer (int32) | The disk's size in GB. |
| `type` | string | The disk's type. |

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
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `PersistentDisk` fields

| Field | Type | Description |
|---|---|---|
| `diskUri` | string | Output only. The URI of the Persistent Disk. |
| `sourceDiskNumber` | integer (int32) | Output only. The ordinal number of the source VM disk. |

### `PersistentDiskDefaults` fields

| Field | Type | Description |
|---|---|---|
| `additionalLabels` | `map<string, string>` | A map of labels to associate with the Persistent Disk. |
| `diskName` | string | Optional. The name of the Persistent Disk to create. |
| `diskType` | string enum | The disk type to use. Values: `COMPUTE_ENGINE_DISK_TYPE_UNSPECIFIED`, `COMPUTE_ENGINE_DISK_TYPE_STANDARD`, `COMPUTE_ENGINE_DISK_TYPE_SSD`, `COMPUTE_ENGINE_DISK_TYPE_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED`, `COMPUTE_ENGINE_DISK_TYPE_HYPERDISK_BALANCED_HIGH_AVAILABILITY`. |
| `encryption` | Encryption | Optional. The encryption to apply to the disk. |
| `sourceDiskNumber` | integer (int32) | Required. The ordinal number of the source VM disk. |
| `vmAttachmentDetails` | VmAttachmentDetails | Optional. Details for attachment of the disk to a VM. Used when the disk is set to be attached to a target VM. |

### `RemoveGroupMigrationRequest` fields

| Field | Type | Description |
|---|---|---|
| `migratingVm` | string | The MigratingVm to remove. |

### `ReplicatingStep` fields

| Field | Type | Description |
|---|---|---|
| `lastThirtyMinutesAverageBytesPerSecond` | string (int64) | The source disks replication rate for the last 30 minutes in bytes per second. |
| `lastTwoMinutesAverageBytesPerSecond` | string (int64) | The source disks replication rate for the last 2 minutes in bytes per second. |
| `replicatedBytes` | string (int64) | Replicated bytes in the step. |
| `totalBytes` | string (int64) | Total bytes to be handled in the step. |

### `ReplicationCycle` fields

| Field | Type | Description |
|---|---|---|
| `cycleNumber` | integer (int32) | The cycle's ordinal number. |
| `endTime` | string (google-datetime) | The time the replication cycle has ended. |
| `error` | Status | Output only. Provides details on the state of the cycle in case of an error. |
| `name` | string | The identifier of the ReplicationCycle. |
| `progressPercent` | integer (int32) | The current progress in percentage of this cycle. Was replaced by 'steps' field, which breaks down the cycle progression more accurately. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `startTime` | string (google-datetime) | The time the replication cycle has started. |
| `state` | string enum | State of the ReplicationCycle. Values: `STATE_UNSPECIFIED`, `RUNNING`, `PAUSED`, `FAILED`, `SUCCEEDED`. |
| `steps` | `array<CycleStep>` | The cycle's steps list representing its progress. |
| `totalPauseDuration` | string (google-duration) | The accumulated duration the replication cycle was paused. |
| `warnings` | `array<MigrationWarning>` | Output only. Warnings that occurred during the cycle. |

### `ReplicationCycle` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `cycleNumber` | integer (int32) | The cycle's ordinal number. |
| `endTime` | string (google-datetime) | The time the replication cycle has ended. |
| `error` | Status | Output only. Provides details on the state of the cycle in case of an error. |
| `name` | string | The identifier of the ReplicationCycle. |
| `progress` | integer (int32) | The current progress in percentage of this cycle. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `progressPercent` | integer (int32) | The current progress in percentage of this cycle. Was replaced by 'steps' field, which breaks down the cycle progression more accurately. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `startTime` | string (google-datetime) | The time the replication cycle has started. |
| `state` | string enum | State of the ReplicationCycle. Values: `STATE_UNSPECIFIED`, `RUNNING`, `PAUSED`, `FAILED`, `SUCCEEDED`. |
| `steps` | `array<CycleStep>` | The cycle's steps list representing its progress. |
| `totalPauseDuration` | string (google-duration) | The accumulated duration the replication cycle was paused. |
| `warnings` | `array<MigrationWarning>` | Output only. Warnings that occurred during the cycle. |

### `ReplicationSync` fields

| Field | Type | Description |
|---|---|---|
| `lastSyncTime` | string (google-datetime) | The most updated snapshot created time in the source that finished replication. |

### `SchedulePolicy` fields

| Field | Type | Description |
|---|---|---|
| `idleDuration` | string (google-duration) | The idle duration between replication stages. |
| `skipOsAdaptation` | boolean | A flag to indicate whether to skip OS adaptation during the replication sync. OS adaptation is a process where the VM's operating system undergoes changes and adaptations to fully function on Compute Engine. |

### `SchedulingNodeAffinity` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The label key of Node resource to reference. |
| `operator` | string enum | The operator to use for the node resources specified in the `values` parameter. Values: `OPERATOR_UNSPECIFIED`, `IN`, `NOT_IN`. |
| `values` | `array<string>` | Corresponds to the label values of Node resource. |

### `ServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Required. The email address of the service account. |
| `scopes` | `array<string>` | Optional. The list of scopes to be made available for this service account. |

### `ShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Optional. Defines whether the instance created by the machine image has integrity monitoring enabled. This can be set to true only if the image boot option is EFI, and vTPM is enabled. |
| `enableVtpm` | boolean | Optional. Defines whether the instance created by the machine image has vTPM enabled. This can be set to true only if the image boot option is EFI. |
| `secureBoot` | string enum | Optional. Defines whether the instance created by the machine image has Secure Boot enabled. This can be set to true only if the image boot option is EFI. Values: `SECURE_BOOT_UNSPECIFIED`, `TRUE`, `FALSE`. |

### `Source` fields

| Field | Type | Description |
|---|---|---|
| `aws` | AwsSourceDetails | AWS type source details. |
| `azure` | AzureSourceDetails | Azure type source details. |
| `createTime` | string (google-datetime) | Output only. The create time timestamp. |
| `description` | string | User-provided description of the source. |
| `encryption` | Encryption | Optional. Immutable. The encryption details of the source data stored by the service. |
| `labels` | `map<string, string>` | The labels of the source. |
| `name` | string | Output only. The Source name. |
| `updateTime` | string (google-datetime) | Output only. The update time timestamp. |
| `vmware` | VmwareSourceDetails | Vmware type source details. |

### `Source` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `aws` | AwsSourceDetails | AWS type source details. |
| `azure` | AzureSourceDetails | Azure type source details. |
| `createTime` | string (google-datetime) | Output only. The create time timestamp. |
| `description` | string | User-provided description of the source. |
| `encryption` | Encryption | Optional. Immutable. The encryption details of the source data stored by the service. |
| `error` | Status | Output only. Provides details on the state of the Source in case of an error. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `labels` | `map<string, string>` | The labels of the source. |
| `name` | string | Output only. The Source name. |
| `updateTime` | string (google-datetime) | Output only. The update time timestamp. |
| `vmware` | VmwareSourceDetails | Vmware type source details. |

### `SourceStorageResource` fields

| Field | Type | Description |
|---|---|---|
| `awsDiskDetails` | AwsSourceDiskDetails | Source AWS volume details. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Tag` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. Key of tag. |
| `value` | string | Required. Value of tag. |

### `TargetProject` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time this target project resource was created (not related to when the Compute Engine project it points to was created). |
| `description` | string | The target project's description. |
| `name` | string | Output only. The name of the target project. |
| `project` | string | Required. The target project ID (number) or project name. |
| `updateTime` | string (google-datetime) | Output only. The last time the target project resource was updated. |

### `TargetVMDetails` fields

| Field | Type | Description |
|---|---|---|
| `appliedLicense` | AppliedLicense | Output only. The OS license returned from the adaptation module report. |
| `bootOption` | string enum | Output only. The VM Boot Option, as set in the source VM. Values: `BOOT_OPTION_UNSPECIFIED`, `EFI`, `BIOS`. |
| `computeScheduling` | ComputeScheduling (definition for this version: [`ComputeScheduling` (v1alpha1)](#computescheduling-v1alpha1)) | Compute instance scheduling information (if empty default is used). |
| `diskType` | string enum | The disk type to use in the VM. Values: `DISK_TYPE_UNSPECIFIED`, `STANDARD`, `BALANCED`, `SSD`, `HYPERDISK_BALANCED`, `HYPERDISK_BALANCED_HIGH_AVAILABILITY`. |
| `externalIp` | string | The external IP to define in the VM. |
| `internalIp` | string | The internal IP to define in the VM. The formats accepted are: `ephemeral` \ ipv4 address \ a named address resource full path. |
| `labels` | `map<string, string>` | A map of labels to associate with the VM. |
| `licenseType` | string enum | The license type to use in OS adaptation. Values: `DEFAULT`, `PAYG`, `BYOL`. |
| `machineType` | string | The machine type to create the VM with. |
| `machineTypeSeries` | string | The machine type series to create the VM with. |
| `metadata` | `map<string, string>` | The metadata key/value pairs to assign to the VM. |
| `name` | string | The name of the VM to create. |
| `network` | string | The network to connect the VM to. |
| `networkInterfaces` | `array<NetworkInterface>` | List of NICs connected to this VM. |
| `networkTags` | `array<string>` | A list of network tags to associate with the VM. |
| `project` | string | Output only. The project in which to create the VM. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `secureBoot` | boolean | Defines whether the instance has Secure Boot enabled. This can be set to true only if the vm boot option is EFI. |
| `serviceAccount` | string | The service account to associate the VM with. The caller must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `subnetwork` | string | The subnetwork to connect the VM to. |
| `targetProject` | string | The full path of the resource of type TargetProject which represents the Compute Engine project in which to create this VM. |
| `zone` | string | The zone in which to create the VM. |

### `UpgradeApplianceRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `UpgradeStatus` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | Output only. Provides details on the state of the upgrade operation in case of an error. |
| `previousVersion` | string | The version from which we upgraded. |
| `startTime` | string (google-datetime) | The time the operation was started. |
| `state` | string enum | The state of the upgradeAppliance operation. Values: `STATE_UNSPECIFIED`, `RUNNING`, `FAILED`, `SUCCEEDED`. |
| `version` | string | The version to upgrade to. |

### `UtilizationReport` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the report was created (this refers to the time of the request, not the time the report creation completed). |
| `displayName` | string | The report display name, as assigned by the user. |
| `error` | Status | Output only. Provides details on the state of the report in case of an error. |
| `frameEndTime` | string (google-datetime) | Output only. The point in time when the time frame ends. Notice that the time frame is counted backwards. For instance if the "frame_end_time" value is 2021/01/20 and the time frame is WEEK then the report covers the week between 2021/01/20 and 2021/01/14. |
| `name` | string | Output only. The report unique name. |
| `state` | string enum | Output only. Current state of the report. Values: `STATE_UNSPECIFIED`, `CREATING`, `SUCCEEDED`, `FAILED`. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last set. |
| `timeFrame` | string enum | Time frame of the report. Values: `TIME_FRAME_UNSPECIFIED`, `WEEK`, `MONTH`, `YEAR`. `TIME_FRAME_UNSPECIFIED` defaults to `WEEK`. |
| `vmCount` | integer (int32) | Output only. Total number of VMs included in the report. |
| `vms` | `array<VmUtilizationInfo>` | List of utilization information per VM. When sent as part of the request, the "vm_id" field is used in order to specify which VMs to include in the report. In that case all other fields are ignored. |

### `UtilizationReport` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the report was created (this refers to the time of the request, not the time the report creation completed). |
| `displayName` | string | The report display name, as assigned by the user. |
| `error` | Status | Output only. Provides details on the state of the report in case of an error. |
| `frameEndTime` | string (google-datetime) | Output only. The point in time when the time frame ends. Notice that the time frame is counted backwards. For instance if the "frame_end_time" value is 2021/01/20 and the time frame is WEEK then the report covers the week between 2021/01/20 and 2021/01/14. |
| `name` | string | Output only. The report unique name. |
| `state` | string enum | Output only. Current state of the report. Values: `STATE_UNSPECIFIED`, `CREATING`, `SUCCEEDED`, `FAILED`. |
| `stateTime` | string (google-datetime) | Output only. The time the state was last set. |
| `timeFrame` | string enum | Time frame of the report. Values: `TIME_FRAME_UNSPECIFIED`, `WEEK`, `MONTH`, `YEAR`. `TIME_FRAME_UNSPECIFIED` defaults to `WEEK`. |
| `vmCount` | integer (int32) | Output only. Total number of VMs included in the report. |
| `vms` | `array<VmUtilizationInfo>` | List of utilization information per VM. When sent as part of the request, the "vm_id" field is used in order to specify which VMs to include in the report. In that case all other fields are ignored. |
| `vmsCount` | integer (int32) | Output only. Total number of VMs included in the report. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `VmAttachmentDetails` fields

| Field | Type | Description |
|---|---|---|
| `deviceName` | string | Optional. Specifies a unique device name of your choice that is reflected into the /dev/disk/by-id/google-\* tree of a Linux operating system running within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine. This field is only applicable for persistent disks. |

### `VmCapabilities` fields

| Field | Type | Description |
|---|---|---|
| `lastOsCapabilitiesUpdateTime` | string (google-datetime) | Output only. The last time OS capabilities list was updated. |
| `osCapabilities` | `array<string enum>` | Output only. Unordered list. List of certain VM OS capabilities needed for some Compute Engine features. Values: `OS_CAPABILITY_UNSPECIFIED`, `OS_CAPABILITY_NVME_STORAGE_ACCESS`, `OS_CAPABILITY_GVNIC_NETWORK_INTERFACE`, `OS_CAPABILITY_IDPF_NETWORK_INTERFACE`. |

### `VmUtilizationInfo` fields

| Field | Type | Description |
|---|---|---|
| `utilization` | VmUtilizationMetrics (definitions by version: [`VmUtilizationMetrics` (v1)](./vmmigration-2.md#vmutilizationmetrics), [`VmUtilizationMetrics` (v1alpha1)](./vmmigration-2.md#vmutilizationmetrics-v1alpha1)) | Utilization metrics for this VM. |
| `vmId` | string | The VM's ID in the source. |
| `vmwareVmDetails` | VmwareVmDetails (definitions by version: [`VmwareVmDetails` (v1)](./vmmigration-2.md#vmwarevmdetails), [`VmwareVmDetails` (v1alpha1)](./vmmigration-2.md#vmwarevmdetails-v1alpha1)) | The description of the VM in a Source of type Vmware. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `vmmigration` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/vmmigration.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/vmmigration.v1.json, v1alpha1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/vmmigration.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `CloneJob.computeEngineVmDetails` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use compute_engine_target_details instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description).
- Deprecated: `CloneJob.targetDetails` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use compute_engine_target_details instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description).
- Deprecated: `ComputeScheduling.automaticRestart` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `CutoverJob.computeEngineVmDetails` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use compute_engine_target_details instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description).
- Deprecated: `CutoverJob.progress` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `CutoverJob.targetDetails` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use compute_engine_target_details instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDetails` (`compute_engine_target_details` in the description).
- Deprecated: `MigratingVm.computeEngineVmDefaults` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use compute_engine_target_defaults instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDefaults` (`compute_engine_target_defaults` in the description).
- Deprecated: `MigratingVm.targetDefaults` (v1alpha1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use compute_engine_target_defaults instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `computeEngineTargetDefaults` (`compute_engine_target_defaults` in the description).
- Deprecated: `ReplicationCycle.progressPercent` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Was replaced by 'steps' field, which breaks down the cycle progression more accurately."
- Deprecated: `ReplicationCycle.progress` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ReplicationCycle.progressPercent` (v1alpha1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Was replaced by 'steps' field, which breaks down the cycle progression more accurately."
- Deprecated: `Source.error` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `TargetVMDetails.project` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `UtilizationReport.vmsCount` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://vmmigration.googleapis.com/$discovery/rest?version=v1, https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
