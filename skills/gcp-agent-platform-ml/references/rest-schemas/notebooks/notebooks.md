---
source:
  - https://notebooks.googleapis.com/$discovery/rest?version=v2
  - https://notebooks.googleapis.com/$discovery/rest?version=v1
---

# Notebooks API message schemas (notebooks)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/notebooks/`.

### `AcceleratorConfig`

- An accelerator configuration for a VM instance Definition of a hardware accelerator. Note that there is no check on `type` and `core_count` combinations. TPUs are not supported. See GPUs on Compute Engine (https://cloud.google.com/compute/docs/gpus/#gpus-list) to find a valid combination.
- Version: v2 (same fields in v1)

### `AccessConfig`

- An access configuration attached to an instance's network interface.
- Version: v2

### `Binding`

- Associates `members`, or principals, with a `role`.
- Version: v2 (same fields in v1)

### `BootDisk`

- The definition of a boot disk.
- Version: v2

### `BootImage`

- Definition of the boot image used by the Runtime. Used to facilitate runtime upgradeability.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v2 (same fields in v1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CheckAuthorizationRequest`

- Request message for checking authorization for the instance owner.
- Version: v2

### `CheckAuthorizationResponse`

- Response message for checking authorization for the instance owner.
- Version: v2

### `CheckInstanceUpgradabilityResponse`

- Response for checking if a notebook instance is upgradeable.
- Version: v2

### `ConfidentialInstanceConfig`

- A set of Confidential Instance options.
- Version: v2

### `Config`

- Response for getting WbI configurations in a location
- Version: v2

### `ContainerImage`

- Definition of a container image for starting a notebook instance with the environment installed in a container.
- Version: v2 (same fields in v1)

### `DataDisk`

- An instance-attached disk resource.
- Version: v2

### `DataprocParameters`

- Parameters used in Dataproc JobType executions.
- Version: v1

### `DefaultValues`

- DefaultValues represents the default configuration values.
- Version: v2

### `DiagnoseInstanceRequest`

- Request for creating a notebook instance diagnostic file.
- Version: v2 (same fields in v1)

### `DiagnoseRuntimeRequest`

- Request for creating a notebook instance diagnostic file.
- Version: v1

### `DiagnosticConfig`

- Defines flags that are used to run the diagnostic tool
- Version: v2

### `DiagnosticConfig` (v1)

- Defines flags that are used to run the diagnostic tool
- Version: v1

### `Disk`

- An instance-attached disk resource.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v2 (same fields in v1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EncryptionConfig`

- Represents a custom encryption key configuration that can be applied to a resource. This will encrypt all disks in Virtual Machine.
- Version: v1

### `Environment`

- Definition of a software environment that is used to start a notebook instance.
- Version: v1

### `Event`

- The definition of an Event for a managed / semi-managed notebook instance.
- Version: v2 (same fields in v1)

### `Execution`

- The definition of a single executed notebook.
- Version: v1

### `ExecutionTemplate`

- The description a notebook execution workload.
- Version: v1

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v2 (same fields in v1)

### `GPUDriverConfig`

- A GPU driver configuration
- Version: v2

### `GceSetup`

- The definition of how to configure a VM instance outside of Resources and Identity.
- Version: v2

### `GenerateAccessTokenRequest`

- Request message for generating an EUC for the instance owner.
- Version: v2

### `GenerateAccessTokenResponse`

- Response message for generating an EUC for the instance owner.
- Version: v2

### `GetInstanceHealthResponse`

- Response for checking if a notebook instance is healthy.
- Version: v1

### `GuestOsFeature`

- Guest OS features for boot disk.
- Version: v1

### `ImageRelease`

- ConfigImage represents an image release available to create a WbI
- Version: v2

### `Instance`

- The definition of a notebook instance.
- Version: v2

### `Instance` (v1)

- The definition of a notebook instance.
- Version: v1

### `InstanceConfig`

- Notebook instance configurations that can be updated.
- Version: v1

### `InstanceMigrationEligibility`

- InstanceMigrationEligibility represents the feasibility information of a migration from UmN to WbI.
- Version: v1

### `IsInstanceUpgradeableResponse`

- Response for checking if a notebook instance is upgradeable.
- Version: v1

### `ListEnvironmentsResponse`

- Response for listing environments.
- Version: v1

### `ListExecutionsResponse`

- Response for listing scheduled notebook executions
- Version: v1

### `ListInstancesResponse`

- Response for listing notebook instances.
- Version: v2 (same fields in v1)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v2 (same fields in v1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v2 (same fields in v1)

### `ListRuntimesResponse`

- Response for listing Managed Notebook Runtimes.
- Version: v1

### `ListSchedulesResponse`

- Response for listing scheduled notebook job.
- Version: v1

### `LocalDisk`

- A Local attached disk resource.
- Version: v1

### `LocalDiskInitializeParams`

- Input only. Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new runtime. This property is mutually exclusive with the source property; you can only define one or the other, but not both.
- Version: v1

### `Location`

- A resource that represents a Google Cloud location.
- Version: v2 (same fields in v1)

### `MigrateInstanceRequest`

- Request for migrating a User-Managed Notebook to Workbench Instances.
- Version: v1

### `MigrateRuntimeRequest`

- Request for migrating a Runtime to a Workbench Instance.
- Version: v1

### `NetworkInterface`

- The definition of a network interface resource attached to a VM.
- Version: v2

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v2 (same fields in v1)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v2 (same fields in v1)

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v2 (same fields in v1)

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `RefreshRuntimeTokenInternalRequest`

- Request for getting a new access token.
- Version: v1

### `RefreshRuntimeTokenInternalResponse`

- Response with a new access token.
- Version: v1

### `RegisterInstanceRequest`

- Request for registering a notebook instance.
- Version: v1

### `ReportInstanceEventRequest`

- Request for reporting a Managed Notebook Event.
- Version: v1

### `ReportInstanceInfoRequest`

- Request for notebook instances to report information to Notebooks API.
- Version: v1

### `ReportInstanceInfoSystemRequest`

- Request for notebook instances to report information to Notebooks API.
- Version: v2

### `ReportRuntimeEventRequest`

- Request for reporting a Managed Notebook Event.
- Version: v1

### `ReservationAffinity`

- A reservation that an instance can consume from.
- Version: v2 (same fields in v1)

### `ResetInstanceRequest`

- Request for resetting a notebook instance
- Version: v2 (same fields in v1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResetRuntimeRequest`

- Request for resetting a Managed Notebook Runtime.
- Version: v1

### `ResizeDiskRequest`

- Request for resizing the notebook instance disks
- Version: v2

### `RestoreInstanceRequest`

- Request for restoring the notebook instance from a BackupSource.
- Version: v2

### `RollbackInstanceRequest`

- Request for rollbacking a notebook instance
- Version: v2

### `RollbackInstanceRequest` (v1)

- Request for rollbacking a notebook instance
- Version: v1

### `Runtime`

- The definition of a Runtime for a managed notebook instance.
- Version: v1

### `RuntimeAcceleratorConfig`

- Definition of the types of hardware accelerators that can be used. See Compute Engine AcceleratorTypes (https://cloud.google.com/compute/docs/reference/beta/acceleratorTypes). Examples: \* `nvidia-tesla-k80` \* `nvidia-tesla-p100` \* `nvidia-tesla-v100` \* `nvidia-tesla-p4` \* `nvidia-tesla-t4` \* `nvidia-tesla-a100`
- Version: v1

### `RuntimeAccessConfig`

- Specifies the login configuration for Runtime
- Version: v1

### `RuntimeGuestOsFeature`

- Optional. A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features (https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features) to see a list of available options. Guest OS features for boot disk.
- Version: v1

### `RuntimeMetrics`

- Contains runtime daemon metrics, such as OS and kernels and sessions stats.
- Version: v1

### `RuntimeMigrationEligibility`

- RuntimeMigrationEligibility represents the feasibility information of a migration from GmN to WbI.
- Version: v1

### `RuntimeShieldedInstanceConfig`

- A set of Shielded Instance options. See Images using supported Shielded VM features (https://cloud.google.com/compute/docs/instances/modifying-shielded-vm). Not all combinations are valid.
- Version: v1

### `RuntimeSoftwareConfig`

- Specifies the selection and configuration of software inside the runtime. The properties to set on runtime. Properties keys are specified in `key:value` format, for example: \* `idle_shutdown: true` \* `idle_shutdown_timeout: 180` \* `enable_health_monitoring: true`
- Version: v1

### `Schedule`

- The definition of a schedule.
- Version: v1

### `SchedulerAcceleratorConfig`

- Definition of a hardware accelerator. Note that not all combinations of `type` and `core_count` are valid. See GPUs on Compute Engine (https://cloud.google.com/compute/docs/gpus) to find a valid combination. TPUs are not supported.
- Version: v1

### `ServiceAccount`

- A service account that acts as an identity.
- Version: v2

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v2 (same fields in v1)

### `SetInstanceAcceleratorRequest`

- Request for setting instance accelerator.
- Version: v1

### `SetInstanceLabelsRequest`

- Request for setting instance labels.
- Version: v1

### `SetInstanceMachineTypeRequest`

- Request for setting instance machine type.
- Version: v1

### `ShieldedInstanceConfig`

- A set of Shielded Instance options. See Images using supported Shielded VM features (https://cloud.google.com/compute/docs/instances/modifying-shielded-vm). Not all combinations are valid.
- Version: v2 (same fields in v1)

### `Snapshot`

- Snapshot represents the snapshot of the data disk used to restore the Workbench Instance from. Refers to: compute/v1/projects/{project_id}/global/snapshots/{snapshot_id}
- Version: v2

### `StartInstanceRequest`

- Request for starting a notebook instance
- Version: v2 (same fields in v1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StartRuntimeRequest`

- Request for starting a Managed Notebook Runtime.
- Version: v1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v2 (same fields in v1)

### `StopInstanceRequest`

- Request for stopping a notebook instance
- Version: v2 (same fields in v1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StopRuntimeRequest`

- Request for stopping a Managed Notebook Runtime.
- Version: v1

### `SupportedValues`

- SupportedValues represents the values supported by the configuration.
- Version: v2

### `SwitchRuntimeRequest`

- Request for switching a Managed Notebook Runtime.
- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v2 (same fields in v1)

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v2 (same fields in v1)

### `TriggerScheduleRequest`

- Request for created scheduled notebooks
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `UpdateInstanceConfigRequest`

- Request for updating instance configurations.
- Version: v1

### `UpdateInstanceMetadataItemsRequest`

- Request for adding/changing metadata items for an instance.
- Version: v1

### `UpdateInstanceMetadataItemsResponse`

- Response for adding/changing metadata items for an instance.
- Version: v1

### `UpdateShieldedInstanceConfigRequest`

- Request for updating the Shielded Instance config for a notebook instance. You can only use this method on a stopped instance
- Version: v1

### `UpgradeHistoryEntry`

- The entry of VM image upgrade history.
- Version: v2

### `UpgradeHistoryEntry` (v1)

- The entry of VM image upgrade history.
- Version: v1

### `UpgradeInstanceInternalRequest`

- Request for upgrading a notebook instance from within the VM
- Version: v1

### `UpgradeInstanceRequest`

- Request for upgrading a notebook instance
- Version: v2

### `UpgradeInstanceRequest` (v1)

- Request for upgrading a notebook instance
- Version: v1

### `UpgradeInstanceSystemRequest`

- Request for upgrading a notebook instance from within the VM
- Version: v2

### `UpgradeRuntimeRequest`

- Request for upgrading a Managed Notebook Runtime to the latest version. option (google.api.message_visibility).restriction = "TRUSTED_TESTER,SPECIAL_TESTER";
- Version: v1

### `VertexAIParameters`

- Parameters used in Vertex AI JobType executions.
- Version: v1

### `VirtualMachine`

- Runtime using Virtual Machine for computing.
- Version: v1

### `VirtualMachineConfig`

- The config settings for virtual machine.
- Version: v1

### `VmImage`

- Definition of a custom Compute Engine virtual machine image for starting a notebook instance with the environment installed directly on the VM.
- Version: v2

### `VmImage` (v1)

- Definition of a custom Compute Engine virtual machine image for starting a notebook instance with the environment installed directly on the VM.
- Version: v1

### Shape of `AcceleratorConfig`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "coreCount": "string (int64)",
  "type": "string enum"
}
```

### Example `AcceleratorConfig` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "coreCount": "0",
  "type": "NVIDIA_TESLA_V100"
}
```

## Options / Props

### `AcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `coreCount` | string (int64) | Optional. Count of cores of this accelerator. |
| `type` | string enum | Optional. Type of this accelerator. Values: `ACCELERATOR_TYPE_UNSPECIFIED`, `NVIDIA_TESLA_P100` (deprecated, see Notes), `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `NVIDIA_A100_80GB`, `NVIDIA_L4`, `NVIDIA_H100_80GB`, `NVIDIA_H100_MEGA_80GB`, `NVIDIA_H200_141GB`, `NVIDIA_TESLA_T4_VWS`, `NVIDIA_TESLA_P100_VWS` (deprecated; use `NVIDIA_TESLA_T4_VWS`, see Notes), `NVIDIA_TESLA_P4_VWS`, `NVIDIA_B200`, `NVIDIA_RTX6000`. |

### `AccessConfig` fields

| Field | Type | Description |
|---|---|---|
| `externalIp` | string | Optional. An external IP address associated with this instance. Specify an unused static external IP address available to the project or leave this field undefined to use an IP from a shared ephemeral IP address pool. If you specify a static external IP address, it must live in the same region as the zone of the instance. |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `BootDisk` fields

| Field | Type | Description |
|---|---|---|
| `diskEncryption` | string enum | Optional. Disk encryption method used on the boot and data disks, defaults to GMEK. Values: `DISK_ENCRYPTION_UNSPECIFIED`, `GMEK`, `CMEK`. |
| `diskSizeGb` | string (int64) | Optional. The size of the boot disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). If not specified, this defaults to the recommended value of 150GB. |
| `diskType` | string enum | Optional. Indicates the type of the disk. Values: `DISK_TYPE_UNSPECIFIED`, `PD_STANDARD`, `PD_SSD`, `PD_BALANCED`, `PD_EXTREME`, `HYPERDISK_BALANCED`, `HYPERDISK_EXTREME`, `HYPERDISK_THROUGHPUT`, `HYPERDISK_BALANCED_HIGH_AVAILABILITY`, `HYPERDISK_ML`. |
| `kmsKey` | string | Optional. The KMS key used to encrypt the disks, only applicable if disk_encryption is CMEK. Format: `projects/{project_id}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{key_id}` Learn more about using your own encryption keys. |

### `CheckAuthorizationRequest` fields

| Field | Type | Description |
|---|---|---|
| `authorizationDetails` | `map<string, string>` | Optional. The details of the OAuth authorization response. This may include additional params such as dry_run, version_info, origin, propagate, etc. |

### `CheckAuthorizationResponse` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Authorization request was created. |
| `oauth_uri` | string | If the user has not completed OAuth consent, then the oauth_url is returned. Otherwise, this field is not set. |
| `success` | boolean | Success indicates that the user completed OAuth consent and access tokens can be generated. |

### `CheckInstanceUpgradabilityResponse` fields

| Field | Type | Description |
|---|---|---|
| `upgradeImage` | string | The new image self link this instance will be upgraded to if calling the upgrade endpoint. This field will only be populated if field upgradeable is true. |
| `upgradeInfo` | string | Additional information about upgrade. |
| `upgradeVersion` | string | The version this instance will be upgraded to if calling the upgrade endpoint. This field will only be populated if field upgradeable is true. |
| `upgradeable` | boolean | If an instance is upgradeable. |

### `ConfidentialInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `confidentialInstanceType` | string enum | Optional. Defines the type of technology used by the confidential instance. Values: `CONFIDENTIAL_INSTANCE_TYPE_UNSPECIFIED`, `SEV`. |

### `Config` fields

| Field | Type | Description |
|---|---|---|
| `availableImages` | `array<ImageRelease>` | Output only. The list of available images to create a WbI. |
| `defaultValues` | DefaultValues | Output only. The default values for configuration. |
| `disableWorkbenchLegacyCreation` | boolean | Output only. Flag to disable the creation of legacy Workbench notebooks (User-managed notebooks and Google-managed notebooks). |
| `supportedValues` | SupportedValues | Output only. The supported values for configuration. |

### `ContainerImage` fields

| Field | Type | Description |
|---|---|---|
| `repository` | string | Required. The path to the container image repository. For example: `gcr.io/{project_id}/{image_name}` |
| `tag` | string | Optional. The tag of the container image. If not specified, this defaults to the latest tag. |

### `DataDisk` fields

| Field | Type | Description |
|---|---|---|
| `diskEncryption` | string enum | Optional. Disk encryption method used on the boot and data disks, defaults to GMEK. Values: `DISK_ENCRYPTION_UNSPECIFIED`, `GMEK`, `CMEK`. |
| `diskSizeGb` | string (int64) | Optional. The size of the disk in GB attached to this VM instance, up to a maximum of 64000 GB (64 TB). If not specified, this defaults to 100. |
| `diskType` | string enum | Optional. Indicates the type of the disk. Values: `DISK_TYPE_UNSPECIFIED`, `PD_STANDARD`, `PD_SSD`, `PD_BALANCED`, `PD_EXTREME`, `HYPERDISK_BALANCED`, `HYPERDISK_EXTREME`, `HYPERDISK_THROUGHPUT`, `HYPERDISK_BALANCED_HIGH_AVAILABILITY`, `HYPERDISK_ML`. |
| `kmsKey` | string | Optional. The KMS key used to encrypt the disks, only applicable if disk_encryption is CMEK. Format: `projects/{project_id}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{key_id}` Learn more about using your own encryption keys. |
| `resourcePolicies` | `array<string>` | Optional. The resource policies to apply to the data disk. |

### `DataprocParameters` fields

| Field | Type | Description |
|---|---|---|
| `cluster` | string | URI for cluster used to run Dataproc execution. Format: `projects/{PROJECT_ID}/regions/{REGION}/clusters/{CLUSTER_NAME}` |

### `DefaultValues` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Output only. The default machine type used by the backend if not provided by the user. |

### `DiagnoseInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `diagnosticConfig` | DiagnosticConfig (definitions by version: [`DiagnosticConfig` (v2)](#diagnosticconfig), [`DiagnosticConfig` (v1)](#diagnosticconfig-v1)) | Required. Defines flags that are used to run the diagnostic tool |
| `timeoutMinutes` | integer (int32) | Optional. Maximum amount of time in minutes before the operation times out. |

### `DiagnoseRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `diagnosticConfig` | DiagnosticConfig (definition for this version: [`DiagnosticConfig` (v1)](#diagnosticconfig-v1)) | Required. Defines flags that are used to run the diagnostic tool |
| `timeoutMinutes` | integer (int32) | Optional. Maximum amount of time in minutes before the operation times out. |

### `DiagnosticConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableCopyHomeFilesFlag` | boolean | Optional. Enables flag to copy all `/home/jupyter` folder contents |
| `enablePacketCaptureFlag` | boolean | Optional. Enables flag to capture packets from the instance for 30 seconds |
| `enableRepairFlag` | boolean | Optional. Enables flag to repair service for instance |
| `gcsBucket` | string | Required. User Cloud Storage bucket location (REQUIRED). Must be formatted with path prefix (`gs://$GCS_BUCKET`). Permissions: User Managed Notebooks: - storage.buckets.writer: Must be given to the project's service account attached to VM. Google Managed Notebooks: - storage.buckets.writer: Must be given to the project's service account or user credentials attached to VM depending on authentication mode. Cloud Storage bucket Log file will be written to `gs://$GCS_BUCKET/$RELATIVE_PATH/$VM_DATE_$TIME.tar.gz` |
| `relativePath` | string | Optional. Defines the relative storage path in the Cloud Storage bucket where the diagnostic logs will be written: Default path will be the root directory of the Cloud Storage bucket (`gs://$GCS_BUCKET/$DATE_$TIME.tar.gz`) Example of full path where Log file will be written: `gs://$GCS_BUCKET/$RELATIVE_PATH/` |

### `DiagnosticConfig` (v1) fields

| Field | Type | Description |
|---|---|---|
| `copyHomeFilesFlagEnabled` | boolean | Optional. Enables flag to copy all `/home/jupyter` folder contents |
| `gcsBucket` | string | Required. User Cloud Storage bucket location (REQUIRED). Must be formatted with path prefix (`gs://$GCS_BUCKET`). Permissions: User Managed Notebooks: - storage.buckets.writer: Must be given to the project's service account attached to VM. Google Managed Notebooks: - storage.buckets.writer: Must be given to the project's service account or user credentials attached to VM depending on authentication mode. Cloud Storage bucket Log file will be written to `gs://$GCS_BUCKET/$RELATIVE_PATH/$VM_DATE_$TIME.tar.gz` |
| `packetCaptureFlagEnabled` | boolean | Optional. Enables flag to capture packets from the instance for 30 seconds |
| `relativePath` | string | Optional. Defines the relative storage path in the Cloud Storage bucket where the diagnostic logs will be written: Default path will be the root directory of the Cloud Storage bucket (`gs://$GCS_BUCKET/$DATE_$TIME.tar.gz`) Example of full path where Log file will be written: `gs://$GCS_BUCKET/$RELATIVE_PATH/` |
| `repairFlagEnabled` | boolean | Optional. Enables flag to repair service for instance |

### `Disk` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | boolean | Indicates whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Indicates a unique device name of your choice that is reflected into the `/dev/disk/by-id/google-*` tree of a Linux operating system running within the instance. This name can be used to reference the device for mounting, resizing, and so on, from within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine.This field is only applicable for persistent disks. |
| `diskSizeGb` | string (int64) | Indicates the size of the disk in base-2 GB. |
| `guestOsFeatures` | `array<GuestOsFeature>` | Indicates a list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | string (int64) | A zero-based index to this disk, where 0 is reserved for the boot disk. If you have many disks attached to an instance, each disk would have a unique index number. |
| `interface` | string | Indicates the disk interface to use for attaching this disk, which is either SCSI or NVME. The default is SCSI. Persistent disks must always use SCSI and the request will fail if you attempt to attach a persistent disk in any other format than SCSI. Local SSDs can use either NVME or SCSI. For performance characteristics of SCSI over NVMe, see Local SSD performance. Valid values: \* `NVME` \* `SCSI` |
| `kind` | string | Type of the resource. Always compute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | A list of publicly visible licenses. Reserved for Google's use. A License represents billing and aggregate usage data for public and marketplace images. |
| `mode` | string | The mode in which to attach this disk, either `READ_WRITE` or `READ_ONLY`. If not specified, the default is to attach the disk in `READ_WRITE` mode. Valid values: \* `READ_ONLY` \* `READ_WRITE` |
| `source` | string | Indicates a valid partial or full URL to an existing Persistent Disk resource. |
| `type` | string | Indicates the type of the disk, either `SCRATCH` or `PERSISTENT`. Valid values: \* `PERSISTENT` \* `SCRATCH` |

### `EncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | The Cloud KMS resource identifier of the customer-managed encryption key used to protect a resource, such as a disks. It has the following format: `projects/{PROJECT_ID}/locations/{REGION}/keyRings/{KEY_RING_NAME}/cryptoKeys/{KEY_NAME}` |

### `Environment` fields

| Field | Type | Description |
|---|---|---|
| `containerImage` | ContainerImage | Use a container image to start the notebook instance. |
| `createTime` | string (google-datetime) | Output only. The time at which this environment was created. |
| `description` | string | A brief description of this environment. |
| `displayName` | string | Display name of this environment for the UI. |
| `name` | string | Output only. Name of this environment. Format: `projects/{project_id}/locations/{location}/environments/{environment_id}` |
| `postStartupScript` | string | Path to a Bash script that automatically runs after a notebook instance fully boots up. The path must be a URL or Cloud Storage path. Example: `"gs://path-to-file/file-name"` |
| `vmImage` | VmImage (definition for this version: [`VmImage` (v1)](#vmimage-v1)) | Use a Compute Engine VM image to start the notebook instance. |

### `Event` fields

| Field | Type | Description |
|---|---|---|
| `details` | `map<string, string>` | Optional. Event details. This field is used to pass event information. |
| `reportTime` | string (google-datetime) | Optional. Event report time. |
| `type` | string enum | Optional. Event type. Values: `EVENT_TYPE_UNSPECIFIED`, `IDLE`, `HEARTBEAT`, `HEALTH`, `MAINTENANCE`, `METADATA_CHANGE`. |

### `Execution` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time the Execution was instantiated. |
| `description` | string | A brief description of this execution. |
| `displayName` | string | Output only. Name used for UI purposes. Name can only contain alphanumeric characters and underscores '\_'. |
| `executionTemplate` | ExecutionTemplate | execute metadata including name, hardware spec, region, labels, etc. |
| `jobUri` | string | Output only. The URI of the external job used to execute the notebook. |
| `name` | string | Output only. The resource name of the execute. Format: `projects/{project_id}/locations/{location}/executions/{execution_id}` |
| `outputNotebookFile` | string | Output notebook file generated by this execution |
| `state` | string enum | Output only. State of the underlying AI Platform job. Values: `STATE_UNSPECIFIED`, `QUEUED`, `PREPARING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLING`, `CANCELLED`, `EXPIRED`, `INITIALIZING`. |
| `updateTime` | string (google-datetime) | Output only. Time the Execution was last updated. |

### `ExecutionTemplate` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfig` | SchedulerAcceleratorConfig | Configuration (count and accelerator type) for hardware running notebook execution. |
| `containerImageUri` | string | Container Image URI to a DLVM Example: 'gcr.io/deeplearning-platform-release/base-cu100' More examples can be found at: https://cloud.google.com/ai-platform/deep-learning-containers/docs/choosing-container |
| `dataprocParameters` | DataprocParameters | Parameters used in Dataproc JobType executions. |
| `inputNotebookFile` | string | Path to the notebook file to execute. Must be in a Google Cloud Storage bucket. Format: `gs://{bucket_name}/{folder}/{notebook_file_name}` Ex: `gs://notebook_user/scheduled_notebooks/sentiment_notebook.ipynb` |
| `jobType` | string enum | The type of Job to be used on this execution. Values: `JOB_TYPE_UNSPECIFIED`, `VERTEX_AI`, `DATAPROC`. |
| `kernelSpec` | string | Name of the kernel spec to use. This must be specified if the kernel spec name on the execution target does not match the name in the input notebook file. |
| `labels` | `map<string, string>` | Labels for execution. If execution is scheduled, a field included will be 'nbs-scheduled'. Otherwise, it is an immediate execution, and an included field will be 'nbs-immediate'. Use fields to efficiently index between various types of executions. |
| `masterType` | string | Specifies the type of virtual machine to use for your training job's master worker. You must specify this field when `scaleTier` is set to `CUSTOM`. You can use certain Compute Engine machine types directly in this field. The following types are supported: - `n1-standard-4` - `n1-standard-8` - `n1-standard-16` - `n1-standard-32` - `n1-standard-64` - `n1-standard-96` - `n1-highmem-2` - `n1-highmem-4` - `n1-highmem-8` - `n1-highmem-16` - `n1-highmem-32` - `n1-highmem-64` - `n1-highmem-96` - `n1-highcpu-16` - `n1-highcpu-32` - `n1-highcpu-64` - `n1-highcpu-96` Alternatively, you can use the following legacy machine types: - `standard` - `large_model` - `complex_model_s` - `complex_model_m` - `complex_model_l` - `standard_gpu` - `complex_model_m_gpu` - `complex_model_l_gpu` - `standard_p100` - `complex_model_m_p100` - `standard_v100` - `large_model_v100` - `complex_model_m_v100` - `complex_model_l_v100` Finally, if you want to use a TPU for training, specify `cloud_tpu` in this field. Learn more about the special configuration options for training with TPU (https://cloud.google.com/ai-platform/training/docs/using-tpus#configuring_a_custom_tpu_machine). |
| `outputNotebookFolder` | string | Path to the notebook folder to write to. Must be in a Google Cloud Storage bucket path. Format: `gs://{bucket_name}/{folder}` Ex: `gs://notebook_user/scheduled_notebooks` |
| `parameters` | string | Parameters used within the 'input_notebook_file' notebook. |
| `paramsYamlFile` | string | Parameters to be overridden in the notebook during execution. Ref https://papermill.readthedocs.io/en/latest/usage-parameterize.html on how to specifying parameters in the input notebook and pass them here in an YAML file. Ex: `gs://notebook_user/scheduled_notebooks/sentiment_notebook_params.yaml` |
| `scaleTier` | string enum | Required. Scale tier of the hardware used for notebook execution. DEPRECATED Will be discontinued. As right now only CUSTOM is supported. Values: `SCALE_TIER_UNSPECIFIED`, `BASIC`, `STANDARD_1`, `PREMIUM_1`, `BASIC_GPU`, `BASIC_TPU`, `CUSTOM`. |
| `serviceAccount` | string | The email address of a service account to use when running the execution. You must have the `iam.serviceAccounts.actAs` permission for the specified service account. |
| `tensorboard` | string | The name of a Vertex AI \[Tensorboard\] resource to which this execution will upload Tensorboard logs. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `vertexAiParameters` | VertexAIParameters | Parameters used in Vertex AI JobType executions. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `GPUDriverConfig` fields

| Field | Type | Description |
|---|---|---|
| `customGpuDriverPath` | string | Optional. Specify a custom Cloud Storage path where the GPU driver is stored. If not specified, we'll automatically choose from official GPU drivers. |
| `enableGpuDriver` | boolean | Optional. Whether the end user authorizes Google Cloud to install GPU driver on this VM instance. If this field is empty or set to false, the GPU driver won't be installed. Only applicable to instances with GPUs. |

### `GceSetup` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfigs` | `array<AcceleratorConfig>` | Optional. The hardware accelerators used on this instance. If you use accelerators, make sure that your configuration has enough vCPUs and memory to support the `machine_type` you have selected (https://cloud.google.com/compute/docs/gpus/#gpus-list). Currently supports only one accelerator configuration. |
| `bootDisk` | BootDisk | Optional. The boot disk for the VM. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig | Optional. Confidential instance configuration. |
| `containerImage` | ContainerImage | Optional. Use a container image to start the notebook instance. |
| `dataDisks` | `array<DataDisk>` | Optional. Data disks attached to the VM instance. Currently supports only one data disk. |
| `disablePublicIp` | boolean | Optional. If true, no external IP will be assigned to this VM instance. |
| `enableIpForwarding` | boolean | Optional. Flag to enable ip forwarding or not, default false/off. https://cloud.google.com/vpc/docs/using-routes#canipforward |
| `gpuDriverConfig` | GPUDriverConfig | Optional. Configuration for GPU drivers. |
| `instanceId` | string | Output only. The unique ID of the Compute Engine instance resource. |
| `machineType` | string | Optional. The machine type of the VM instance. https://cloud.google.com/compute/docs/machine-resource |
| `metadata` | `map<string, string>` | Optional. Custom metadata to apply to this instance. |
| `minCpuPlatform` | string | Optional. The minimum CPU platform to use for this instance. The list of valid values can be found in https://cloud.google.com/compute/docs/instances/specify-min-cpu-platform#availablezones |
| `networkInterfaces` | `array<NetworkInterface>` | Optional. The network interfaces for the VM. Supports only one interface. |
| `reservationAffinity` | ReservationAffinity | Optional. Specifies the reservations that this instance can consume from. |
| `serviceAccounts` | `array<ServiceAccount>` | Optional. The service account that serves as an identity for the VM instance. Currently supports only one service account. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Optional. Shielded VM configuration. Images using supported Shielded VM features (https://cloud.google.com/compute/docs/instances/modifying-shielded-vm). |
| `systemMetadata` | `map<string, string>` | Output only. Represents system-managed metadata for this instance: the subset of `metadata` whose keys are recognized Workbench system keys. |
| `tags` | `array<string>` | Optional. The Compute Engine network tags to add to runtime (see Add network tags (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `vmImage` | VmImage (definition for this version: [`VmImage` (v2)](#vmimage)) | Optional. Use a Compute Engine VM image to start the notebook instance. |

### `GenerateAccessTokenRequest` fields

| Field | Type | Description |
|---|---|---|
| `vmToken` | string | Required. The VM identity token (a JWT) for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `GenerateAccessTokenResponse` fields

| Field | Type | Description |
|---|---|---|
| `access_token` | string | Short-lived access token string which may be used to access Google APIs. |
| `expires_in` | integer (int32) | The time in seconds when the access token expires. Typically that's 3600. |
| `scope` | string | Space-separated list of scopes contained in the returned token. https://cloud.google.com/docs/authentication/token-types#access-contents |
| `token_type` | string | Type of the returned access token (e.g. "Bearer"). It specifies how the token must be used. Bearer tokens may be used by any entity without proof of identity. |

### `GetInstanceHealthResponse` fields

| Field | Type | Description |
|---|---|---|
| `healthInfo` | `map<string, string>` | Output only. Additional information about instance health. Example: healthInfo": { "docker_proxy_agent_status": "1", "docker_status": "1", "jupyterlab_api_status": "-1", "jupyterlab_status": "-1", "updated": "2020-10-18 09:40:03.573409" } |
| `healthState` | string enum | Output only. Runtime health_state. Values: `HEALTH_STATE_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`, `AGENT_NOT_INSTALLED`, `AGENT_NOT_RUNNING`. |

### `GuestOsFeature` fields

| Field | Type | Description |
|---|---|---|
| `type` | string | The ID of a supported feature. Read Enabling guest operating system features to see a list of available options. Valid values: \* `FEATURE_TYPE_UNSPECIFIED` \* `MULTI_IP_SUBNET` \* `SECURE_BOOT` \* `UEFI_COMPATIBLE` \* `VIRTIO_SCSI_MULTIQUEUE` \* `WINDOWS` |

### `ImageRelease` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the image. |
| `imageFamily` | string | Output only. The image family of the image. (ex: workbench-instances or workbench-2603) |
| `imageName` | string | Output only. The name of the image of the form workbench-instances-vYYYYmmdd-- |
| `releaseName` | string | Output only. The release of the image of the form m123 |

### `Instance` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Instance creation time. |
| `creator` | string | Output only. Email address of entity that sent original CreateInstance request. |
| `disableProxyAccess` | boolean | Optional. If true, the notebook instance will not register with the proxy. |
| `enableDeletionProtection` | boolean | Optional. If true, deletion protection will be enabled for this Workbench Instance. If false, deletion protection will be disabled for this Workbench Instance. |
| `enableManagedEuc` | boolean | Optional. Flag to enable managed end user credentials for the instance. |
| `enableThirdPartyIdentity` | boolean | Optional. Flag that specifies that a notebook can be accessed with third party identity provider. |
| `gceSetup` | GceSetup | Optional. Compute Engine setup for the notebook. Uses notebook-defined fields. |
| `healthInfo` | `map<string, string>` | Output only. Additional information about instance health. Example: healthInfo": { "docker_proxy_agent_status": "1", "docker_status": "1", "jupyterlab_api_status": "-1", "jupyterlab_status": "-1", "updated": "2020-10-18 09:40:03.573409" } |
| `healthState` | string enum | Output only. Instance health_state. Values: `HEALTH_STATE_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`, `AGENT_NOT_INSTALLED`, `AGENT_NOT_RUNNING`. |
| `id` | string | Output only. Unique ID of the resource. |
| `instanceOwners` | `array<string>` | Optional. The owner of this instance after creation. Format: `alias@example.com` Currently supports one owner only. If not specified, all of the service account users of your VM instance's service account can use the instance. |
| `labels` | `map<string, string>` | Optional. Labels to apply to this instance. These can be later modified by the UpdateInstance method. |
| `name` | string | Output only. Identifier. The name of this notebook instance. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |
| `proxyUri` | string | Output only. The proxy endpoint that is used to access the Jupyter notebook. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use for Zone Isolation. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use for Zone Separation. |
| `state` | string enum | Output only. The state of this instance. Values: `STATE_UNSPECIFIED`, `STARTING`, `PROVISIONING`, `ACTIVE`, `STOPPING`, `STOPPED`, `DELETED`, `UPGRADING`, `INITIALIZING`, `SUSPENDING`, `SUSPENDED`, `ORPHANED`. |
| `thirdPartyProxyUrl` | string | Output only. The workforce pools proxy endpoint that is used to access the Jupyter notebook. |
| `updateTime` | string (google-datetime) | Output only. Instance update time. |
| `upgradeHistory` | `array<UpgradeHistoryEntry>` (definition for this version: [`UpgradeHistoryEntry` (v2)](#upgradehistoryentry)) | Output only. The upgrade history of this instance. |

### `Instance` (v1) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfig` | AcceleratorConfig | The hardware accelerator used on this instance. If you use accelerators, make sure that your configuration has enough vCPUs and memory to support the `machine_type` you have selected (https://cloud.google.com/compute/docs/gpus/#gpus-list). |
| `bootDiskSizeGb` | string (int64) | Input only. The size of the boot disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). The minimum recommended value is 100 GB. If not specified, this defaults to 100. |
| `bootDiskType` | string enum | Input only. The type of the boot disk attached to this instance, defaults to standard persistent disk (`PD_STANDARD`). Values: `DISK_TYPE_UNSPECIFIED`, `PD_STANDARD`, `PD_SSD`, `PD_BALANCED`, `PD_EXTREME`. |
| `canIpForward` | boolean | Optional. Flag to enable ip forwarding or not, default false/off. https://cloud.google.com/vpc/docs/using-routes#canipforward |
| `containerImage` | ContainerImage | Use a container image to start the notebook instance. |
| `createTime` | string (google-datetime) | Output only. Instance creation time. |
| `creator` | string | Output only. Email address of entity that sent original CreateInstance request. |
| `customGpuDriverPath` | string | Specify a custom Cloud Storage path where the GPU driver is stored. If not specified, we'll automatically choose from official GPU drivers. |
| `dataDiskSizeGb` | string (int64) | Input only. The size of the data disk in GB attached to this instance, up to a maximum of 64000 GB (64 TB). You can choose the size of the data disk based on how big your notebooks and data are. If not specified, this defaults to 100. |
| `dataDiskType` | string enum | Input only. The type of the data disk attached to this instance, defaults to standard persistent disk (`PD_STANDARD`). Values: `DISK_TYPE_UNSPECIFIED`, `PD_STANDARD`, `PD_SSD`, `PD_BALANCED`, `PD_EXTREME`. |
| `diskEncryption` | string enum | Input only. Disk encryption method used on the boot and data disks, defaults to GMEK. Values: `DISK_ENCRYPTION_UNSPECIFIED`, `GMEK`, `CMEK`. |
| `disks` | `array<Disk>` | Output only. Attached disks to notebook instance. |
| `installGpuDriver` | boolean | Whether the end user authorizes Google Cloud to install GPU driver on this instance. If this field is empty or set to false, the GPU driver won't be installed. Only applicable to instances with GPUs. |
| `instanceMigrationEligibility` | InstanceMigrationEligibility | Output only. Checks how feasible a migration from UmN to WbI is. |
| `instanceOwners` | `array<string>` | Input only. The owner of this instance after creation. Format: `alias@example.com` Currently supports one owner only. If not specified, all of the service account users of your VM instance's service account can use the instance. |
| `kmsKey` | string | Input only. The KMS key used to encrypt the disks, only applicable if disk_encryption is CMEK. Format: `projects/{project_id}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{key_id}` Learn more about using your own encryption keys. |
| `labels` | `map<string, string>` | Labels to apply to this instance. These can be later modified by the setLabels method. |
| `machineType` | string | Required. The Compute Engine machine type (https://cloud.google.com/compute/docs/machine-resource) of this instance. |
| `metadata` | `map<string, string>` | Custom metadata to apply to this instance. For example, to specify a Cloud Storage bucket for automatic backup, you can use the `gcs-data-bucket` metadata tag. Format: `"--metadata=gcs-data-bucket=BUCKET"`. |
| `migrated` | boolean | Output only. Bool indicating whether this notebook has been migrated to a Workbench Instance |
| `name` | string | Output only. The name of this notebook instance. Format: `projects/{project_id}/locations/{location}/instances/{instance_id}` |
| `network` | string | The name of the VPC that this instance is in. Format: `projects/{project_id}/global/networks/{network_id}` |
| `nicType` | string enum | Optional. The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`, `GVNIC`. |
| `noProxyAccess` | boolean | If true, the notebook instance will not register with the proxy. |
| `noPublicIp` | boolean | If true, no external IP will be assigned to this instance. |
| `noRemoveDataDisk` | boolean | Input only. If true, the data disk will not be auto deleted when deleting the instance. |
| `postStartupScript` | string | Path to a Bash script that automatically runs after a notebook instance fully boots up. The path must be a URL or Cloud Storage path (`gs://path-to-file/file-name`). |
| `proxyUri` | string | Output only. The proxy endpoint that is used to access the Jupyter notebook. |
| `reservationAffinity` | ReservationAffinity | Optional. The optional reservation affinity. Setting this field will apply the specified Zonal Compute Reservation (https://cloud.google.com/compute/docs/instances/reserving-zonal-resources) to this notebook instance. |
| `serviceAccount` | string | The service account on this instance, giving access to other Google Cloud services. You can use any service account within the same project, but you must have the service account user permission to use the instance. If not specified, the Compute Engine default service account (https://cloud.google.com/compute/docs/access/service-accounts#default_service_account) is used. |
| `serviceAccountScopes` | `array<string>` | Optional. The URIs of service account scopes to be included in Compute Engine instances. If not specified, the following scopes (https://cloud.google.com/compute/docs/access/service-accounts#accesscopesiam) are defined: - https://www.googleapis.com/auth/cloud-platform - https://www.googleapis.com/auth/userinfo.email If not using default scopes, you need at least: https://www.googleapis.com/auth/compute |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Optional. Shielded VM configuration. Images using supported Shielded VM features (https://cloud.google.com/compute/docs/instances/modifying-shielded-vm). |
| `state` | string enum | Output only. The state of this instance. Values: `STATE_UNSPECIFIED`, `STARTING`, `PROVISIONING`, `ACTIVE`, `STOPPING`, `STOPPED`, `DELETED`, `UPGRADING`, `INITIALIZING`, `REGISTERING`, `SUSPENDING`, `SUSPENDED`. |
| `subnet` | string | The name of the subnet that this instance is in. Format: `projects/{project_id}/regions/{region}/subnetworks/{subnetwork_id}` |
| `tags` | `array<string>` | Optional. The Compute Engine network tags to add to runtime (see Add network tags (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `updateTime` | string (google-datetime) | Output only. Instance update time. |
| `upgradeHistory` | `array<UpgradeHistoryEntry>` (definition for this version: [`UpgradeHistoryEntry` (v1)](#upgradehistoryentry-v1)) | The upgrade history of this instance. |
| `vmImage` | VmImage (definition for this version: [`VmImage` (v1)](#vmimage-v1)) | Use a Compute Engine VM image to start the notebook instance. |

### `InstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableHealthMonitoring` | boolean | Verifies core internal services are running. |
| `notebookUpgradeSchedule` | string | Cron expression in UTC timezone, used to schedule instance auto upgrade. Please follow the cron format (https://en.wikipedia.org/wiki/Cron). |

### `InstanceMigrationEligibility` fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<string enum>` | Output only. Certain configurations make the UmN ineligible for an automatic migration. A manual migration is required. Values: `ERROR_UNSPECIFIED`, `DATAPROC_HUB`. |
| `warnings` | `array<string enum>` | Output only. Certain configurations will be defaulted during the migration. Values: `WARNING_UNSPECIFIED`, `UNSUPPORTED_MACHINE_TYPE`, `UNSUPPORTED_ACCELERATOR_TYPE`, `UNSUPPORTED_OS`, `NO_REMOVE_DATA_DISK`, `GCS_BACKUP`, `POST_STARTUP_SCRIPT`. |

### `IsInstanceUpgradeableResponse` fields

| Field | Type | Description |
|---|---|---|
| `upgradeImage` | string | The new image self link this instance will be upgraded to if calling the upgrade endpoint. This field will only be populated if field upgradeable is true. |
| `upgradeInfo` | string | Additional information about upgrade. |
| `upgradeVersion` | string | The version this instance will be upgraded to if calling the upgrade endpoint. This field will only be populated if field upgradeable is true. |
| `upgradeable` | boolean | If an instance is upgradeable. |

### `ListEnvironmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `environments` | `array<Environment>` | A list of returned environments. |
| `nextPageToken` | string | A page token that can be used to continue listing from the last result in the next list call. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListExecutionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `executions` | `array<Execution>` | A list of returned instances. |
| `nextPageToken` | string | Page token that can be used to continue listing from the last result in the next list call. |
| `unreachable` | `array<string>` | Executions IDs that could not be reached. For example: \['projects/{project_id}/location/{location}/executions/imagenet_test1', 'projects/{project_id}/location/{location}/executions/classifier_train1'\] |

### `ListInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<Instance>` (definitions by version: [`Instance` (v2)](#instance), [`Instance` (v1)](#instance-v1)) | A list of returned instances. |
| `nextPageToken` | string | Page token that can be used to continue listing from the last result in the next list call. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. For example, \['projects/{project_id}/locations/us-west1-a', 'projects/{project_id}/locations/us-central1-b'\]. A ListInstancesResponse will only contain either instances or unreachables, |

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

### `ListRuntimesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Page token that can be used to continue listing from the last result in the next list call. |
| `runtimes` | `array<Runtime>` | A list of returned Runtimes. |
| `unreachable` | `array<string>` | Locations that could not be reached. For example, `['us-west1', 'us-central1']`. A ListRuntimesResponse will only contain either runtimes or unreachables, |

### `ListSchedulesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Page token that can be used to continue listing from the last result in the next list call. |
| `schedules` | `array<Schedule>` | A list of returned instances. |
| `unreachable` | `array<string>` | Schedules that could not be reached. For example: \['projects/{project_id}/location/{location}/schedules/monthly_digest', 'projects/{project_id}/location/{location}/schedules/weekly_sentiment'\] |

### `LocalDisk` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | boolean | Optional. Output only. Specifies whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Optional. Output only. Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Optional. Output only. Specifies a unique device name of your choice that is reflected into the `/dev/disk/by-id/google-*` tree of a Linux operating system running within the instance. This name can be used to reference the device for mounting, resizing, and so on, from within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine. This field is only applicable for persistent disks. |
| `guestOsFeatures` | `array<RuntimeGuestOsFeature>` | Output only. Indicates a list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | integer (int32) | Output only. A zero-based index to this disk, where 0 is reserved for the boot disk. If you have many disks attached to an instance, each disk would have a unique index number. |
| `initializeParams` | LocalDiskInitializeParams | Input only. Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both. |
| `interface` | string | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. The default is SCSI. Persistent disks must always use SCSI and the request will fail if you attempt to attach a persistent disk in any other format than SCSI. Local SSDs can use either NVME or SCSI. For performance characteristics of SCSI over NVMe, see Local SSD performance. Valid values: \* `NVME` \* `SCSI` |
| `kind` | string | Output only. Type of the resource. Always compute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | Output only. Any valid publicly visible licenses. |
| `mode` | string | The mode in which to attach this disk, either `READ_WRITE` or `READ_ONLY`. If not specified, the default is to attach the disk in `READ_WRITE` mode. Valid values: \* `READ_ONLY` \* `READ_WRITE` |
| `source` | string | Specifies a valid partial or full URL to an existing Persistent Disk resource. |
| `type` | string | Specifies the type of the disk, either `SCRATCH` or `PERSISTENT`. If not specified, the default is `PERSISTENT`. Valid values: \* `PERSISTENT` \* `SCRATCH` |

### `LocalDiskInitializeParams` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Provide this property when creating the disk. |
| `diskName` | string | Optional. Specifies the disk name. If not specified, the default is to use the name of the instance. If the disk with the instance name exists already in the given zone/region, a new name will be automatically generated. |
| `diskSizeGb` | string (int64) | Optional. Specifies the size of the disk in base-2 GB. If not specified, the disk will be the same size as the image (usually 10GB). If specified, the size must be equal to or larger than 10GB. Default 100 GB. |
| `diskType` | string enum | Input only. The type of the boot disk attached to this instance, defaults to standard persistent disk (`PD_STANDARD`). Values: `DISK_TYPE_UNSPECIFIED`, `PD_STANDARD`, `PD_SSD`, `PD_BALANCED`, `PD_EXTREME`. |
| `labels` | `map<string, string>` | Optional. Labels to apply to this disk. These can be later modified by the disks.setLabels method. This field is only applicable for persistent disks. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `MigrateInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `postStartupScriptOption` | string enum | Optional. Specifies the behavior of post startup script during migration. Values: `POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED`, `POST_STARTUP_SCRIPT_OPTION_SKIP`, `POST_STARTUP_SCRIPT_OPTION_RERUN`. |

### `MigrateRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `network` | string | Optional. Name of the VPC that the new Instance is in. This is required if the Runtime uses google-managed network. If the Runtime uses customer-owned network, it will reuse the same VPC, and this field must be empty. Format: `projects/{project_id}/global/networks/{network_id}` |
| `postStartupScriptOption` | string enum | Optional. Specifies the behavior of post startup script during migration. Values: `POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED`, `POST_STARTUP_SCRIPT_OPTION_SKIP`, `POST_STARTUP_SCRIPT_OPTION_RERUN`. |
| `requestId` | string | Optional. Idempotent request UUID. |
| `serviceAccount` | string | Optional. The service account to be included in the Compute Engine instance of the new Workbench Instance when the Runtime uses "single user only" mode for permission. If not specified, the Compute Engine default service account (https://cloud.google.com/compute/docs/access/service-accounts#default_service_account) is used. When the Runtime uses service account mode for permission, it will reuse the same service account, and this field must be empty. |
| `subnet` | string | Optional. Name of the subnet that the new Instance is in. This is required if the Runtime uses google-managed network. If the Runtime uses customer-owned network, it will reuse the same subnet, and this field must be empty. Format: `projects/{project_id}/regions/{region}/subnetworks/{subnetwork_id}` |

### `NetworkInterface` fields

| Field | Type | Description |
|---|---|---|
| `accessConfigs` | `array<AccessConfig>` | Optional. An array of configurations for this interface. Currently, only one access config, ONE_TO_ONE_NAT, is supported. If no accessConfigs specified, the instance will have an external internet access through an ephemeral external IP address. |
| `internalIp` | string | Optional. An internal IP address associated with this instance. Specify an unused static internal IP address available to the subnet this instance is in, or leave this field undefined to use an IP from the subnet's ephemeral range. |
| `network` | string | Optional. The name of the VPC that this VM instance is in. Format: `projects/{project_id}/global/networks/{network_id}` |
| `nicType` | string enum | Optional. The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `NIC_TYPE_UNSPECIFIED`, `VIRTIO_NET`, `GVNIC`. |
| `subnet` | string | Optional. The name of the subnet that this VM instance is in. Format: `projects/{project_id}/regions/{region}/subnetworks/{subnetwork_id}` |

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
| `apiVersion` | string | API version used to start the operation. |
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `endpoint` | string | API endpoint name of this operation. |
| `requestedCancellation` | boolean | Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Human-readable status of the operation, if any. |
| `target` | string | Server-defined resource path for the target of the operation. |
| `verb` | string | Name of the verb executed by the operation. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `RefreshRuntimeTokenInternalRequest` fields

| Field | Type | Description |
|---|---|---|
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `RefreshRuntimeTokenInternalResponse` fields

| Field | Type | Description |
|---|---|---|
| `accessToken` | string | The OAuth 2.0 access token. |
| `expireTime` | string (google-datetime) | Output only. Token expiration time. |

### `RegisterInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | Required. User defined unique ID of this instance. The `instance_id` must be 1 to 63 characters long and contain only lowercase letters, numeric characters, and dashes. The first character must be a lowercase letter and the last character cannot be a dash. |

### `ReportInstanceEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `event` | Event | Required. The Event to be reported. |
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `ReportInstanceInfoRequest` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | `map<string, string>` | The metadata reported to Notebooks API. This will be merged to the instance metadata store |
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `ReportInstanceInfoSystemRequest` fields

| Field | Type | Description |
|---|---|---|
| `event` | Event | Required. The Event to be reported. |
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `ReportRuntimeEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `event` | Event | Required. The Event to be reported. |
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `ReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Required. Specifies the type of reservation from which this instance can consume resources: RESERVATION_ANY (default), RESERVATION_SPECIFIC, or RESERVATION_NONE. See Consuming reserved instances for examples. Values: `RESERVATION_UNSPECIFIED`, `RESERVATION_NONE`, `RESERVATION_ANY`, `RESERVATION_SPECIFIC`. |
| `key` | string | Optional. Corresponds to the label key of a reservation resource. To target a RESERVATION_SPECIFIC by name, use compute.googleapis.com/reservation-name as the key and specify the name of your reservation as its value. |
| `values` | `array<string>` | Optional. Corresponds to the label values of a reservation resource. This can be either a name to a reservation in the same project or "projects/different-project/reservations/some-reservation-name" to target a shared reservation in the same zone but in a different project. |

### `ResetRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Idempotent request UUID. |

### `ResizeDiskRequest` fields

| Field | Type | Description |
|---|---|---|
| `bootDisk` | BootDisk | Required. The boot disk to be resized. Only disk_size_gb will be used. |
| `dataDisk` | DataDisk | Required. The data disk to be resized. Only disk_size_gb will be used. |

### `RestoreInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `snapshot` | Snapshot | Snapshot to be used for restore. |

### `RollbackInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `revisionId` | string | Required. Output only. Revision Id |
| `targetSnapshot` | string | Required. The snapshot for rollback. Example: "projects/test-project/global/snapshots/krwlzipynril". |

### `RollbackInstanceRequest` (v1) fields

| Field | Type | Description |
|---|---|---|
| `targetSnapshot` | string | Required. The snapshot for rollback. Example: `projects/test-project/global/snapshots/krwlzipynril`. |

### `Runtime` fields

| Field | Type | Description |
|---|---|---|
| `accessConfig` | RuntimeAccessConfig | The config settings for accessing runtime. |
| `createTime` | string (google-datetime) | Output only. Runtime creation time. |
| `healthState` | string enum | Output only. Runtime health_state. Values: `HEALTH_STATE_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`, `AGENT_NOT_INSTALLED`, `AGENT_NOT_RUNNING`. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this Managed Notebook or Runtime. Label \*\*keys\*\* must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label \*\*values\*\* may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a cluster. |
| `metrics` | RuntimeMetrics | Output only. Contains Runtime daemon metrics such as Service status and JupyterLab stats. |
| `migrated` | boolean | Output only. Bool indicating whether this notebook has been migrated to a Workbench Instance |
| `name` | string | Output only. The resource name of the runtime. Format: `projects/{project}/locations/{location}/runtimes/{runtimeId}` |
| `runtimeMigrationEligibility` | RuntimeMigrationEligibility | Output only. Checks how feasible a migration from GmN to WbI is. |
| `softwareConfig` | RuntimeSoftwareConfig | The config settings for software inside the runtime. |
| `state` | string enum | Output only. Runtime state. Values: `STATE_UNSPECIFIED`, `STARTING`, `PROVISIONING`, `ACTIVE`, `STOPPING`, `STOPPED`, `DELETING`, `UPGRADING`, `INITIALIZING`. |
| `updateTime` | string (google-datetime) | Output only. Runtime update time. |
| `virtualMachine` | VirtualMachine | Use a Compute Engine VM image to start the managed notebook instance. |

### `RuntimeAcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `coreCount` | string (int64) | Count of cores of this accelerator. |
| `type` | string enum | Accelerator model. Values: `ACCELERATOR_TYPE_UNSPECIFIED`, `NVIDIA_TESLA_K80` (deprecated, see Notes), `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `NVIDIA_L4`, `TPU_V2`, `TPU_V3`, `NVIDIA_TESLA_T4_VWS`, `NVIDIA_TESLA_P100_VWS`, `NVIDIA_TESLA_P4_VWS`. |

### `RuntimeAccessConfig` fields

| Field | Type | Description |
|---|---|---|
| `accessType` | string enum | The type of access mode this instance. Values: `RUNTIME_ACCESS_TYPE_UNSPECIFIED`, `SINGLE_USER`, `SERVICE_ACCOUNT`. |
| `proxyUri` | string | Output only. The proxy endpoint that is used to access the runtime. |
| `runtimeOwner` | string | The owner of this runtime after creation. Format: `alias@example.com` Currently supports one owner only. |

### `RuntimeGuestOsFeature` fields

| Field | Type | Description |
|---|---|---|
| `type` | string | The ID of a supported feature. Read Enabling guest operating system features (https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features) to see a list of available options. Valid values: \* `FEATURE_TYPE_UNSPECIFIED` \* `MULTI_IP_SUBNET` \* `SECURE_BOOT` \* `UEFI_COMPATIBLE` \* `VIRTIO_SCSI_MULTIQUEUE` \* `WINDOWS` |

### `RuntimeMetrics` fields

| Field | Type | Description |
|---|---|---|
| `systemMetrics` | `map<string, string>` | Output only. The system metrics. |

### `RuntimeMigrationEligibility` fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<string enum>` | Output only. Certain configurations make the GmN ineligible for an automatic migration. A manual migration is required. Values: `ERROR_UNSPECIFIED`, `CUSTOM_CONTAINER`. |
| `warnings` | `array<string enum>` | Output only. Certain configurations will be defaulted during the migration. Values: `WARNING_UNSPECIFIED`, `UNSUPPORTED_ACCELERATOR_TYPE`, `UNSUPPORTED_OS`, `RESERVED_IP_RANGE`, `GOOGLE_MANAGED_NETWORK`, `POST_STARTUP_SCRIPT`, `SINGLE_USER`. |

### `RuntimeShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Defines whether the instance has integrity monitoring enabled. Enables monitoring and attestation of the boot integrity of the instance. The attestation is performed against the integrity policy baseline. This baseline is initially derived from the implicitly trusted boot image when the instance is created. Enabled by default. |
| `enableSecureBoot` | boolean | Defines whether the instance has Secure Boot enabled. Secure Boot helps ensure that the system only runs authentic software by verifying the digital signature of all boot components, and halting the boot process if signature verification fails. Disabled by default. |
| `enableVtpm` | boolean | Defines whether the instance has the vTPM enabled. Enabled by default. |

### `RuntimeSoftwareConfig` fields

| Field | Type | Description |
|---|---|---|
| `customGpuDriverPath` | string | Specify a custom Cloud Storage path where the GPU driver is stored. If not specified, we'll automatically choose from official GPU drivers. |
| `disableTerminal` | boolean | Bool indicating whether JupyterLab terminal will be available or not. Default: False |
| `enableHealthMonitoring` | boolean | Verifies core internal services are running. Default: True |
| `idleShutdown` | boolean | Runtime will automatically shutdown after idle_shutdown_time. Default: True |
| `idleShutdownTimeout` | integer (int32) | Time in minutes to wait before shutting down runtime. Default: 180 minutes |
| `installGpuDriver` | boolean | Install Nvidia Driver automatically. Default: True |
| `kernels` | `array<ContainerImage>` | Optional. Use a list of container images to use as Kernels in the notebook instance. |
| `mixerDisabled` | boolean | Bool indicating whether mixer client should be disabled. Default: False |
| `notebookUpgradeSchedule` | string | Cron expression in UTC timezone, used to schedule instance auto upgrade. Please follow the cron format (https://en.wikipedia.org/wiki/Cron). |
| `postStartupScript` | string | Path to a Bash script that automatically runs after a notebook instance fully boots up. The path must be a URL or Cloud Storage path (`gs://path-to-file/file-name`). |
| `postStartupScriptBehavior` | string enum | Behavior for the post startup script. Values: `POST_STARTUP_SCRIPT_BEHAVIOR_UNSPECIFIED`, `RUN_EVERY_START`, `DOWNLOAD_AND_RUN_EVERY_START`. |
| `upgradeable` | boolean | Output only. Bool indicating whether an newer image is available in an image family. |
| `version` | string | Output only. version of boot image such as M100, from release label of the image. |

### `Schedule` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time the schedule was created. |
| `cronSchedule` | string | Cron-tab formatted schedule by which the job will execute. Format: minute, hour, day of month, month, day of week, e.g. `0 0 * * WED` = every Wednesday More examples: https://crontab.guru/examples.html |
| `description` | string | A brief description of this environment. |
| `displayName` | string | Output only. Display name used for UI purposes. Name can only contain alphanumeric characters, hyphens `-`, and underscores `_`. |
| `executionTemplate` | ExecutionTemplate | Notebook Execution Template corresponding to this schedule. |
| `name` | string | Output only. The name of this schedule. Format: `projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `recentExecutions` | `array<Execution>` | Output only. The most recent execution names triggered from this schedule and their corresponding states. |
| `state` | string enum | — Values: `STATE_UNSPECIFIED`, `ENABLED`, `PAUSED`, `DISABLED`, `UPDATE_FAILED`, `INITIALIZING`, `DELETING`. |
| `timeZone` | string | Timezone on which the cron_schedule. The value of this field must be a time zone name from the tz database. TZ Database: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones Note that some time zones include a provision for daylight savings time. The rules for daylight saving time are determined by the chosen tz. For UTC use the string "utc". If a time zone is not specified, the default will be in UTC (also known as GMT). |
| `updateTime` | string (google-datetime) | Output only. Time the schedule was last updated. |

### `SchedulerAcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `coreCount` | string (int64) | Count of cores of this accelerator. |
| `type` | string enum | Type of this accelerator. Values: `SCHEDULER_ACCELERATOR_TYPE_UNSPECIFIED`, `NVIDIA_TESLA_K80`, `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `TPU_V2`, `TPU_V3`. |

### `ServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. Email address of the service account. |
| `scopes` | `array<string>` | Output only. The list of scopes to be made available for this service account. Set by the CLH to https://www.googleapis.com/auth/cloud-platform |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |

### `SetInstanceAcceleratorRequest` fields

| Field | Type | Description |
|---|---|---|
| `coreCount` | string (int64) | Required. Count of cores of this accelerator. Note that not all combinations of `type` and `core_count` are valid. See GPUs on Compute Engine (https://cloud.google.com/compute/docs/gpus/#gpus-list) to find a valid combination. TPUs are not supported. |
| `type` | string enum | Required. Type of this accelerator. Values: `ACCELERATOR_TYPE_UNSPECIFIED`, `NVIDIA_TESLA_K80`, `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `NVIDIA_L4`, `NVIDIA_A100_80GB`, `NVIDIA_TESLA_T4_VWS`, `NVIDIA_TESLA_P100_VWS`, `NVIDIA_TESLA_P4_VWS`, `NVIDIA_H100_80GB`, `NVIDIA_H100_MEGA_80GB`, `TPU_V2`, `TPU_V3`. |

### `SetInstanceLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Labels to apply to this instance. These can be later modified by the setLabels method |

### `SetInstanceMachineTypeRequest` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Required. The Compute Engine machine type (https://cloud.google.com/compute/docs/machine-resource). |

### `ShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Optional. Defines whether the VM instance has integrity monitoring enabled. Enables monitoring and attestation of the boot integrity of the VM instance. The attestation is performed against the integrity policy baseline. This baseline is initially derived from the implicitly trusted boot image when the VM instance is created. |
| `enableSecureBoot` | boolean | Optional. Defines whether the VM instance has Secure Boot enabled. Secure Boot helps ensure that the system only runs authentic software by verifying the digital signature of all boot components, and halting the boot process if signature verification fails. Disabled by default. |
| `enableVtpm` | boolean | Optional. Defines whether the VM instance has the vTPM enabled. |

### `Snapshot` fields

| Field | Type | Description |
|---|---|---|
| `projectId` | string | Required. The project ID of the snapshot. |
| `snapshotId` | string | Required. The ID of the snapshot. |

### `StartRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Idempotent request UUID. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StopRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Idempotent request UUID. |

### `SupportedValues` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTypes` | `array<string>` | Output only. The accelerator types supported by WbI. |
| `machineTypes` | `array<string>` | Output only. The machine types supported by WbI. |

### `SwitchRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfig` | RuntimeAcceleratorConfig | accelerator config. |
| `machineType` | string | machine type. |
| `requestId` | string | Idempotent request UUID. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `UpdateInstanceConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `config` | InstanceConfig | The instance configurations to be updated. |

### `UpdateInstanceMetadataItemsRequest` fields

| Field | Type | Description |
|---|---|---|
| `items` | `map<string, string>` | Metadata items to add/update for the instance. |

### `UpdateInstanceMetadataItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `map<string, string>` | Map of items that were added/updated to/in the metadata. |

### `UpdateShieldedInstanceConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `shieldedInstanceConfig` | ShieldedInstanceConfig | ShieldedInstance configuration to be updated. |

### `UpgradeHistoryEntry` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Optional. Action. Rolloback or Upgrade. Values: `ACTION_UNSPECIFIED`, `UPGRADE`, `ROLLBACK`. |
| `containerImage` | string | Optional. The container image before this instance upgrade. |
| `createTime` | string (google-datetime) | Immutable. The time that this instance upgrade history entry is created. |
| `framework` | string | Optional. The framework of this notebook instance. |
| `snapshot` | string | Optional. The snapshot of the boot disk of this notebook instance before upgrade. |
| `state` | string enum | Output only. The state of this instance upgrade history entry. Values: `STATE_UNSPECIFIED`, `STARTED`, `SUCCEEDED`, `FAILED`. |
| `targetVersion` | string | Optional. Target VM Version, like m63. |
| `version` | string | Optional. The version of the notebook instance before this upgrade. |
| `vmImage` | string | Optional. The VM image before this instance upgrade. |

### `UpgradeHistoryEntry` (v1) fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Action. Rolloback or Upgrade. Values: `ACTION_UNSPECIFIED`, `UPGRADE`, `ROLLBACK`. |
| `containerImage` | string | The container image before this instance upgrade. |
| `createTime` | string (google-datetime) | The time that this instance upgrade history entry is created. |
| `framework` | string | The framework of this notebook instance. |
| `snapshot` | string | The snapshot of the boot disk of this notebook instance before upgrade. |
| `state` | string enum | The state of this instance upgrade history entry. Values: `STATE_UNSPECIFIED`, `STARTED`, `SUCCEEDED`, `FAILED`. |
| `targetImage` | string | Target VM Image. Format: `ainotebooks-vm/project/image-name/name`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `targetVersion` | string | Target VM Version, like m63. |
| `version` | string | The version of the notebook instance before this upgrade. |
| `vmImage` | string | The VM image before this instance upgrade. |

### `UpgradeInstanceInternalRequest` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Optional. The optional UpgradeType. Setting this field will search for additional compute images to upgrade this instance. Values: `UPGRADE_TYPE_UNSPECIFIED`, `UPGRADE_FRAMEWORK`, `UPGRADE_OS`, `UPGRADE_CUDA`, `UPGRADE_ALL`. |
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `UpgradeInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `imageFamily` | string | Optional. The Compute Engine image family resource name to upgrade to. Format: `projects/{project_id}/global/images/family/{image_family}` If specified, the instance will be upgraded to the latest image in the specified image family, allowing upgrades across image families. If not specified, the instance will be upgraded to the latest image in its current image family. |

### `UpgradeInstanceRequest` (v1) fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Optional. The optional UpgradeType. Setting this field will search for additional compute images to upgrade this instance. Values: `UPGRADE_TYPE_UNSPECIFIED`, `UPGRADE_FRAMEWORK`, `UPGRADE_OS`, `UPGRADE_CUDA`, `UPGRADE_ALL`. |

### `UpgradeInstanceSystemRequest` fields

| Field | Type | Description |
|---|---|---|
| `vmId` | string | Required. The VM hardware token for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `UpgradeRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Idempotent request UUID. |

### `VertexAIParameters` fields

| Field | Type | Description |
|---|---|---|
| `env` | `map<string, string>` | Environment variables. At most 100 environment variables can be specified and unique. Example: `GCP_BUCKET=gs://my-bucket/samples/` |
| `network` | string | The full name of the Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks) to which the Job should be peered. For example, `projects/12345/global/networks/myVPC`. Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert) is of the form `projects/{project}/global/networks/{network}`. Where `{project}` is a project number, as in `12345`, and `{network}` is a network name. Private services access must already be configured for the network. If left unspecified, the job is not peered with any network. |

### `VirtualMachine` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | Output only. The unique identifier of the Managed Compute Engine instance. |
| `instanceName` | string | Output only. The user-friendly name of the Managed Compute Engine instance. |
| `virtualMachineConfig` | VirtualMachineConfig | Virtual Machine configuration settings. |

### `VirtualMachineConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfig` | RuntimeAcceleratorConfig | Optional. The Compute Engine accelerator configuration for this runtime. |
| `bootImage` | BootImage | Optional. Boot image metadata used for runtime upgradeability. |
| `containerImages` | `array<ContainerImage>` | Optional. Use a list of container images to use as Kernels in the notebook instance. |
| `dataDisk` | LocalDisk | Required. Data disk option configuration settings. |
| `encryptionConfig` | EncryptionConfig | Optional. Encryption settings for virtual machine data disk. |
| `guestAttributes` | `map<string, string>` | Output only. The Compute Engine guest attributes. (see Project and instance guest attributes (https://cloud.google.com/compute/docs/storing-retrieving-metadata#guest_attributes)). |
| `internalIpOnly` | boolean | Optional. If true, runtime will only have internal IP addresses. By default, runtimes are not restricted to internal IP addresses, and will have ephemeral external IP addresses assigned to each vm. This `internal_ip_only` restriction can only be enabled for subnetwork enabled networks, and all dependencies must be configured to be accessible without external IP addresses. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this runtime. Label \*\*keys\*\* must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label \*\*values\*\* may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a cluster. |
| `machineType` | string | Required. The Compute Engine machine type used for runtimes. Short name is valid. Examples: \* `n1-standard-2` \* `e2-standard-8` |
| `metadata` | `map<string, string>` | Optional. The Compute Engine metadata entries to add to virtual machine. (see Project and instance metadata (https://cloud.google.com/compute/docs/storing-retrieving-metadata#project_and_instance_metadata)). |
| `network` | string | Optional. The Compute Engine network to be used for machine communications. Cannot be specified with subnetwork. If neither `network` nor `subnet` is specified, the "default" network of the project is used, if it exists. A full URL or partial URI. Examples: \* `https://www.googleapis.com/compute/v1/projects/[project_id]/global/networks/default` \* `projects/[project_id]/global/networks/default` Runtimes are managed resources inside Google Infrastructure. Runtimes support the following network configurations: \* Google Managed Network (Network & subnet are empty) \* Consumer Project VPC (network & subnet are required). Requires configuring Private Service Access. \* Shared VPC (network & subnet are required). Requires configuring Private Service Access. |
| `nicType` | string enum | Optional. The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`, `GVNIC`. |
| `reservedIpRange` | string | Optional. Reserved IP Range name is used for VPC Peering. The subnetwork allocation will use the range \*name\* if it's assigned. Example: managed-notebooks-range-c PEERING_RANGE_NAME_3=managed-notebooks-range-c gcloud compute addresses create $PEERING_RANGE_NAME_3 \ --global \ --prefix-length=24 \ --description="Google Cloud Managed Notebooks Range 24 c" \ --network=$NETWORK \ --addresses=192.168.0.0 \ --purpose=VPC_PEERING Field value will be: `managed-notebooks-range-c` |
| `shieldedInstanceConfig` | RuntimeShieldedInstanceConfig | Optional. Shielded VM Instance configuration settings. |
| `subnet` | string | Optional. The Compute Engine subnetwork to be used for machine communications. Cannot be specified with network. A full URL or partial URI are valid. Examples: \* `https://www.googleapis.com/compute/v1/projects/[project_id]/regions/us-east1/subnetworks/sub0` \* `projects/[project_id]/regions/us-east1/subnetworks/sub0` |
| `tags` | `array<string>` | Optional. The Compute Engine network tags to add to runtime (see Add network tags (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `zone` | string | Output only. The zone where the virtual machine is located. If using regional request, the notebooks service will pick a location in the corresponding runtime region. On a get request, zone will always be present. Example: \* `us-central1-b` |

### `VmImage` fields

| Field | Type | Description |
|---|---|---|
| `family` | string | Optional. Use this VM image family to find the image; the newest image in this family will be used. |
| `imageDescription` | string | Output only. A human-readable description of the image running on the instance (for example, "Debian 11, Python 3.10"), derived at read time from the image release configuration (the source of truth). Set to "Custom" for unrecognized boot-disk images. |
| `imageId` | string | Output only. The ID of the specific Compute Engine VM image the instance is currently running (for example, "workbench-instances-2603-20260918-2130-rc0"). |
| `name` | string | Optional. Use VM image name to find the image. |
| `project` | string | Required. The name of the Google Cloud project that this VM image belongs to. Format: `{project_id}` |

### `VmImage` (v1) fields

| Field | Type | Description |
|---|---|---|
| `imageFamily` | string | Use this VM image family to find the image; the newest image in this family will be used. |
| `imageName` | string | Use VM image name to find the image. |
| `project` | string | Required. The name of the Google Cloud project that this VM image belongs to. Format: `{project_id}` |

## Notes

- Generated from the Discovery document(s) v2, v1 of `notebooks` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/notebooks.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261006) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/notebooks.v2.json, v1 (revision 20260812) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/notebooks.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. In the v1 Discovery document, `Runtime` is "The definition of a Runtime for a managed notebook instance." and `instances.migrate` "Migrates an existing User-Managed Notebook to Workbench Instances."; the v2 `instances` methods (Workbench instances; a method whose `Versions` line lists v2 shows the v2 URL) continue. The Discovery documents do not say which product the other v1 resources belong to.
- Corrected from the official docs (the Discovery text above is verbatim): the `DiagnosticConfig.gcsBucket` description (notebooks `v1` and `v2` Discovery documents) says "storage.buckets.writer: Must be given to the project's service account"; Cloud Storage has no IAM permission named `storage.buckets.writer` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14, lists the `storage.buckets.*` and `storage.objects.*` permissions). Writing the log files to the bucket takes `storage.objects.create`, which is in, for example, Storage Object Creator (`roles/storage.objectCreator`) and Storage Legacy Bucket Writer (`roles/storage.legacyBucketWriter`); the Discovery document does not say which other permissions the diagnosis uses.
- Corrected from the official docs (the Discovery text above is verbatim): the `ListExecutionsResponse.unreachable` description (notebooks `v1` Discovery document) gives the examples `projects/{project_id}/location/{location}/executions/imagenet_test1` and `projects/{project_id}/location/{location}/executions/classifier_train1`; the collection is `locations` (plural): the notebooks.v1 Discovery path pattern for executions is `projects/[^/]+/locations/[^/]+/executions/[^/]+`, so the value has the form `projects/{project_id}/locations/{location}/executions/{execution_id}`.
- Corrected from the official docs (the Discovery text above is verbatim): the `ListSchedulesResponse.unreachable` description (notebooks `v1` Discovery document) gives the examples `projects/{project_id}/location/{location}/schedules/monthly_digest` and `projects/{project_id}/location/{location}/schedules/weekly_sentiment`; the collection is `locations` (plural): the notebooks.v1 Discovery path pattern for schedules is `projects/[^/]+/locations/[^/]+/schedules/[^/]+`, so the value has the form `projects/{project_id}/locations/{location}/schedules/{schedule_id}`.
- Corrected from the Discovery document: the link https://cloud.google.com//compute/docs/networks-and-firewalls#networks has a double slash after the host name; this page shows it as https://cloud.google.com/compute/docs/networks-and-firewalls#networks.
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `ExecutionTemplate.scaleTier` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `UpgradeHistoryEntry.targetImage` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://notebooks.googleapis.com/$discovery/rest?version=v2, https://notebooks.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
