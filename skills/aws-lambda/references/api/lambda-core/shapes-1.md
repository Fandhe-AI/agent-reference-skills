---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json
---

# AWS Lambda Core data types (lambda-core)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lambda-core`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json#L4253-L4272 (shape `NetworkConnectorConfiguration`, lines 4253-4272 of the model file, verbatim):

```json
    "com.amazonaws.lambdacore#NetworkConnectorConfiguration": {
      "type": "union",
      "members": {
        "VpcEgressConfiguration": {
          "target": "com.amazonaws.lambdacore#NetworkConnectorVpcEgressConfiguration",
          "traits": {
            "smithy.api#documentation": "<p>Configuration for a VPC egress network connector. Specifies the subnets, security groups, and network protocol for routing outbound traffic through your VPC.</p>",
            "smithy.api#tags": [
              "feature:public"
            ]
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The network configuration for a network connector. Different connector types use different configuration shapes; specify the configuration that matches your connector type.</p>",
        "smithy.api#tags": [
          "feature:public"
        ]
      }
    },
```

## Options / Props

### Compatibility

- Kind: structure
- Defines the compatibility matrix for a runtime version, indicating supported integration models, architectures, and feature availability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationModels` | list<[IntegrationModel](shapes-1.md#integrationmodel)> | no |  | Supported integration models for the runtime version. |
| `Architectures` | list<[RuntimeArchitecture](shapes-1.md#runtimearchitecture)> | no |  | Supported architectures for the runtime version. |
| `ManagedInstances` | [CompatibilityPolicy](shapes-1.md#compatibilitypolicy) | no |  | Whether the runtime version is compatible with managed instances. |

### CompatibilityPolicy

- Kind: enum
- Indicates whether a runtime version supports a feature.

| Value | Description |
|---|---|
| `Supported` | The feature is supported by the runtime |
| `NotSupported` | The feature is not supported by the runtime |

### ComputeResourceType

- Kind: enum
- The type of Lambda compute resource that can use a network connector.

| Value | Description |
|---|---|
| `MicroVm` | MicroVm compute resource type |
| `WebFunction` | WebFunction compute resource type |

### ElasticIpConfiguration

- Kind: structure
- How the connector's network interfaces get an Elastic IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ElasticIpType](shapes-1.md#elasticiptype) | yes |  | The Elastic IP type for the connector's network interfaces. |

### ElasticIpType

- Kind: enum
- The Elastic IP type for a network connector's ENIs.

| Value | Description |
|---|---|
| `None` | No Elastic IP address is assigned to the connector's network interfaces. |
| `ServiceManaged` | A service-managed Elastic IP address is allocated for each network interface and associated with it. |

### IntegrationModel

- Kind: enum
- Supported integration model for a runtime.

| Value | Description |
|---|---|
| `RuntimeAPI` | (Functions) / Standard Lambda Runtime API integration |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- One of the parameters in the request is not valid. Check the error message for details about which parameter failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The error message that describes the exception. |

### NetworkConnectorConfiguration

- Kind: union
- The network configuration for a network connector. Different connector types use different configuration shapes; specify the configuration that matches your connector type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEgressConfiguration` | [NetworkConnectorVpcEgressConfiguration](shapes-1.md#networkconnectorvpcegressconfiguration) | no |  | Configuration for a VPC egress network connector. Specifies the subnets, security groups, and network protocol for routing outbound traffic through your VPC. |

### NetworkConnectorLastUpdateStatus

- Kind: enum
- The status of the most recent update operation on a network connector: `Successful`, `Failed`, or `InProgress`.

| Value | Description |
|---|---|
| `Successful` |  |
| `Failed` |  |
| `InProgress` |  |

### NetworkConnectorLastUpdateStatusReasonCode

- Kind: enum
- A machine-readable code indicating why the last update operation reached its current status. Use this for programmatic error handling.

| Value | Description |
|---|---|
| `DisallowedByVpcEncryptionControl` |  |
| `Ec2RequestLimitExceeded` |  |
| `InsufficientRolePermissions` |  |
| `InternalError` |  |
| `InternetGatewayNotAttached` |  |
| `InvalidSecurityGroup` |  |
| `InvalidSubnet` |  |
| `SecurityGroupsPerInterfaceLimitExceeded` |  |
| `SubnetOutOfIPAddresses` |  |

### NetworkConnectorLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The request would exceed a network connector limit. For `CreateNetworkConnector`, the account has reached the maximum number of network connectors allowed. For `UpdateNetworkConnector`, the connector has reached the maximum number of versions allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The account has reached the maximum number of network connectors allowed. |

### NetworkConnectorState

- Kind: enum
- The lifecycle state of a network connector. A connector is `PENDING` while resources provision, `ACTIVE` when ready for use, `INACTIVE` when temporarily unavailable, `FAILED` when creation or update fails, `DELETING` while resources are cleaned up, and `DELETE_FAILED` when deletion fails.

| Value | Description |
|---|---|
| `PENDING` | Being created, resources provisioning |
| `ACTIVE` | Active and ready for use |
| `INACTIVE` | Temporarily inactive |
| `FAILED` | Creation or update failed |
| `DELETING` | Being deleted, cleaning up resources |
| `DELETE_FAILED` | Deletion failed |

### NetworkConnectorStateReasonCode

- Kind: enum
- A machine-readable code indicating why the connector reached its current state. Use this for programmatic error handling.

| Value | Description |
|---|---|
| `DisallowedByVpcEncryptionControl` |  |
| `Ec2RequestLimitExceeded` |  |
| `InsufficientRolePermissions` |  |
| `InternalError` |  |
| `InternetGatewayNotAttached` |  |
| `InvalidSecurityGroup` |  |
| `InvalidSubnet` |  |
| `SecurityGroupsPerInterfaceLimitExceeded` |  |
| `SubnetOutOfIPAddresses` |  |

### NetworkConnectorSummary

- Kind: structure
- Summary information about a network connector returned by `ListNetworkConnectors`. Contains identifying fields and current state. To retrieve full configuration details, use `GetNetworkConnector`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The ARN of the network connector. |
| `Name` | string | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | The name of the network connector. |
| `Id` | string | yes | length 1..140 | The unique identifier of the network connector. |
| `Type` | [NetworkConnectorType](shapes-1.md#networkconnectortype) | yes |  | The type of the network connector (`VPC_EGRESS`). |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | no |  | The current state of the network connector. |
| `LastModified` | timestamp | no |  | The date and time when the connector was last modified. |
| `LatestVersionArn` | string | no | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of the connector's latest version, including the immutable version suffix. |
| `LatestVersion` | long | no | range 1.. | The version number of the connector's latest version. Each configuration update creates a new immutable version; this attribute exposes the most recent one. |

### NetworkConnectorType

- Kind: enum
- The type of a network connector. `VPC_EGRESS` provides VPC egress connectivity.

| Value | Description |
|---|---|
| `VPC_EGRESS` | VPC egress connectivity |

### NetworkConnectorVersionSummary

- Kind: structure
- Summary information about a single version of a network connector returned by `ListNetworkConnectorVersions`. Each configuration update creates a new immutable version; this shape describes one such version. To retrieve the full configuration of a version, call `GetNetworkConnector` with a version-qualified identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The unqualified ARN of the network connector that this version belongs to. |
| `VersionArn` | string | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of this connector version, including the immutable version suffix. |
| `Name` | string | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | The name of the network connector. |
| `Id` | string | yes | length 1..140 | The unique identifier of the network connector. |
| `Version` | long | yes | range 1.. | The version number of this connector version. |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | yes |  | The current state of this connector version. |
| `StateReason` | string | no |  | A human-readable explanation of the current state, populated when the state is `FAILED`. |
| `StateReasonCode` | [NetworkConnectorStateReasonCode](shapes-1.md#networkconnectorstatereasoncode) | no |  | A machine-readable code indicating the reason for the current state. Use this for programmatic error handling. |
| `LastModified` | timestamp | no |  | The date and time when this connector version was last modified. |

### NetworkConnectorVpcEgressConfiguration

- Kind: structure
- Configuration for a VPC egress network connector. Specifies the VPC subnets, security groups, network protocol, and associated Lambda compute resource types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no | length 1..16 | The IDs of the VPC subnets where Lambda provisions elastic network interfaces (ENIs). Specify 1 to 16 subnets. All subnets must be in the same VPC. |
| `SecurityGroupIds` | list<string> | no | length 0..16 | The IDs of the VPC security groups to attach to the ENIs. All security groups must be in the same VPC as the subnets. |
| `NetworkProtocol` | [NetworkProtocol](shapes-1.md#networkprotocol) | no |  | The network protocol for the connector. Specify `IPv4` for IPv4-only networking, or `DualStack` for both IPv4 and IPv6. |
| `AssociatedComputeResourceTypes` | list<[ComputeResourceType](shapes-1.md#computeresourcetype)> | no | length 1..1 | The types of Lambda compute resources that can use this connector. Valid values are `MicroVm` and `WebFunction`. Specify exactly one value. |
| `ElasticIpConfiguration` | [ElasticIpConfiguration](shapes-1.md#elasticipconfiguration) | no |  | The Elastic IP configuration for the connector's ENIs. Specify `ServiceManaged` to have Lambda assign a service-managed Elastic IP address to each ENI. The operator role must allow `ec2:AllocateAddress` and `ec2:AssociateAddress`. |

### NetworkProtocol

- Kind: enum
- The network protocol for a connector. `IPv4` enables IPv4-only networking; `DualStack` enables both IPv4 and IPv6.

| Value | Description |
|---|---|
| `IPv4` | IPv4 |
| `DualStack` | DualStack |

### Platform

- Kind: structure
- Describes a single OCI platform (CPU architecture and operating system) available for a runtime version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architecture` | string | yes |  | The CPU architecture of the platform, for example x86_64 or arm64. |
| `Os` | string | yes |  | The operating system of the platform. |
| `Digest` | string | yes |  | The content digest of the platform-specific image. |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource. For example, attempting to modify a resource that is not in a state that permits the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The error message that describes the exception. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist. Verify the identifier and Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The error message that describes the exception. |

### RuntimeAliasInfo

- Kind: structure
- Summary information about a runtime alias returned by ListRuntimeAliases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias. |
| `Arn` | string | yes | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime alias. |
| `RuntimeVersion` | string | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version the alias points to. |
| `RuntimeVersionArn` | string | yes | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version the alias points to. |
| `State` | [RuntimeAliasState](shapes-1.md#runtimealiasstate) | yes |  | The current state of the runtime alias. |
| `PendingDeletionAt` | string | no | length 1..64 | Present only when State is PENDING_DELETION. The date and time at which the runtime alias will be permanently deleted. |
| `Description` | string | no | length 0..1024; pattern `^[^\p{C}]*$` | A description of the runtime alias. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | no |  | The compatibility matrix of the runtime version the alias points to. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | no |  | The lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required. |
| `Created` | string | yes | length 1..64 | The date and time when the runtime alias was created. |
| `LastModified` | string | yes | length 1..64 | The date and time when the runtime alias was last modified. |

### RuntimeAliasState

- Kind: enum
- The state of a runtime alias.

| Value | Description |
|---|---|
| `CREATING` | The runtime alias is being created and is not yet available for use. |
| `ACTIVE` | The runtime alias is active and available for use. |
| `UPDATING` | The runtime alias is being updated to point to a new runtime version. |
| `DELETING` | The runtime alias is being deleted. |
| `PENDING_DELETION` | The runtime alias is scheduled for deletion. It can be restored to ACTIVE state until the date and time specified in PendingDeletionAt. Function invokes fail for functions using the alias, and functions cannot be assigned to the alias. |

### RuntimeArchitecture

- Kind: enum
- Supported CPU architecture for a runtime.

| Value | Description |
|---|---|
| `x86_64` | 64-bit x86 architecture. |
| `arm64` | 64-bit ARM architecture. |

### RuntimeInfo

- Kind: structure
- Summary information about a runtime returned by ListRuntimes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime. |
| `Name` | string | yes | length 2..128; pattern `^[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name of the runtime. |
| `Description` | string | no | length 0..1024 | The description of the runtime. |
| `LicenseInfo` | string | no | length 0..1024 | The license information for the runtime. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | no |  | The runtime lifecycle for the runtime. Used to schedule runtime deprecation. |
| `State` | [RuntimeState](shapes-1.md#runtimestate) | no |  | The current state of the runtime. |
| `PendingDeletionAt` | string | no | length 1..64 | Present only when State is PENDING_DELETION. The date and time at which the runtime will be permanently deleted. |
| `Created` | string | yes | length 1..64 | The date and time when the runtime was created. |
| `LastModified` | string | yes | length 1..64 | The date and time when the runtime was last modified. |

### RuntimeReleaseLifecycle

- Kind: structure
- The runtime lifecycle for the runtime or alias. Optional. Used to schedule runtime deprecation. Omitting or providing an empty object removes the existing lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReleaseState` | [RuntimeReleaseState](shapes-1.md#runtimereleasestate) | no |  | Optional, with no default applied. DEPRECATED requires a DeprecationDate on or before today (UTC); PREVIEW and GA require a later one, or none. Reads report DEPRECATED once DeprecationDate is reached. |
| `DeprecationDate` | string | no | length 10..10; pattern `^\d{4}-\d{2}-\d{2}$` | The date (UTC) on which the runtime or alias becomes deprecated. |
| `FunctionCreateBlockDate` | string | no | length 10..10; pattern `^\d{4}-\d{2}-\d{2}$` | The date (UTC) on which creating new functions that use this runtime or alias is blocked. |
| `FunctionUpdateBlockDate` | string | no | length 10..10; pattern `^\d{4}-\d{2}-\d{2}$` | The date (UTC) on which updating existing functions that use this runtime or alias is blocked. |

### RuntimeReleaseState

- Kind: enum
- The release state declared by a runtime publisher for a runtime or runtime alias.

| Value | Description |
|---|---|
| `PREVIEW` | The runtime is in preview and not generally available. |
| `GA` | The runtime is generally available. |
| `DEPRECATED` | The runtime is deprecated. |

### RuntimeState

- Kind: enum
- The state of the runtime. The state is automatically managed by the service and indicates the current status of the runtime.

| Value | Description |
|---|---|
| `ACTIVE` | The runtime is active and available for use. |
| `PENDING_DELETION` | The runtime is scheduled for deletion. It can be restored to ACTIVE state until the date and time specified in PendingDeletionAt. |
| `DELETING` | The runtime is being deleted and can no longer be restored. |
| `FAILED` | The runtime deletion failed to complete because the runtime's versions were not removed in time. The runtime is no longer scheduled for deletion. |

### RuntimeVersionInfo

- Kind: structure
- Summary information about a runtime version returned by ListRuntimeVersions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version. |
| `Arn` | string | yes | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version. |
| `ResolvedUri` | string | yes |  | The resolved image URI of the runtime version. |
| `State` | [RuntimeVersionState](shapes-1.md#runtimeversionstate) | yes |  | The current state of the runtime version. |
| `PendingDeletionAt` | string | no | length 1..64 | Present only when State is PENDING_DELETION. The date and time at which the runtime version will be permanently deleted. |
| `ReleaseNotes` | string | no |  | The release notes associated with the runtime version. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | no |  | The compatibility matrix of the runtime version. |
| `Created` | string | yes | length 1..64 | The date and time when the runtime version was created. |
| `LastModified` | string | yes | length 1..64 | The date and time when the runtime version was last modified. |

### RuntimeVersionState

- Kind: enum
- The state of a runtime version.

| Value | Description |
|---|---|
| `CREATING` | The runtime version is being created. |
| `ACTIVE` | The runtime version is active and available for use. |
| `FAILED` | The runtime version creation failed. |
| `DELETING` | The runtime version is being deleted |
| `PENDING_DELETION` | The runtime version is scheduled for deletion. It can be restored to ACTIVE state until the date and time specified in PendingDeletionAt. Function invokes fail for functions using the runtime version, and functions cannot be assigned to the runtime version. |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred. Retry the request with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The error message that describes the exception. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota for your account. Request a quota increase or reduce the number of resources in use, then retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `Message` | string | no |  | The error message that describes the exception. |

### ThrottleReason

- Kind: enum

| Value | Description |
|---|---|
| `ConcurrentInvocationLimitExceeded` |  |
| `FunctionInvocationRateLimitExceeded` |  |
| `ReservedFunctionConcurrentInvocationLimitExceeded` |  |
| `ReservedFunctionInvocationRateLimitExceeded` |  |
| `CallerRateLimitExceeded` |  |
| `ConcurrentSnapshotCreateLimitExceeded` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request was throttled due to exceeding the allowed request rate. Retry the request after a brief wait using exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  | The number of seconds to wait before retrying the request. |
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  | The error message that describes the exception. |
| `Reason` | [ThrottleReason](shapes-1.md#throttlereason) | no |  | The reason for the throttling. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `RuntimeInfo`: the model description of `ReleaseLifecycle` says "The runtime lifecycle for the runtime. Used to schedule runtime deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `RuntimeReleaseLifecycle` says "The runtime lifecycle for the runtime or alias. Optional. Used to schedule runtime deprecation. Omitting or providing an empty object removes the existing lifecycle." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `RuntimeReleaseLifecycle`: the model description of `ReleaseState` says "Optional, with no default applied. DEPRECATED requires a DeprecationDate on or before today (UTC); PREVIEW and GA require a later one, or none. Reads report DEPRECATED once DeprecationDate is reached." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
