---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json
---

# Lambda MicroVMs data types (lambda-microvms)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lambda-microvms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json#L3302-L3308 (shape `LoggingDisabled`, lines 3302-3308 of the model file, verbatim):

```json
    "com.amazonaws.lambdamicrovms#LoggingDisabled": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Specifies that logging is disabled for the MicroVM.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Architecture

- Kind: enum

| Value | Description |
|---|---|
| `ARM_64` |  |
| `X86_64` |  |

### BuildState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |

### Capability

- Kind: enum
- Capability granted to the application when booted

| Value | Description |
|---|---|
| `ALL` | The application is granted all available OS capabilities |

### Chipset

- Kind: enum

| Value | Description |
|---|---|
| `GRAVITON` |  |
| `INTEL` |  |

### CloudWatchLogging

- Kind: structure
- Configuration for Amazon CloudWatch Logs logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroup` | string | no | length 1..512; pattern `^[a-zA-Z0-9_\-/.#]+$` | The name of the CloudWatch Logs log group to send logs to. |
| `logStream` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the CloudWatch Logs log stream within the log group. |

### CodeArtifact

- Kind: union
- Contains the location of the code artifact for a MicroVM image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no | length 1..2048; pattern `^[^\s]+$` | The URI of the code artifact in Amazon S3. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceId` | string | no |  | The identifier of the resource that caused the conflict. |
| `resourceType` | string | no |  | The type of the resource that caused the conflict. |

### CpuConfiguration

- Kind: structure
- Configuration for the CPU architecture of a MicroVM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `architecture` | [Architecture](shapes-1.md#architecture) | yes |  | The CPU architecture. |

### HookState

- Kind: enum
- Whether invocation hooks are enabled or disabled on a MicroVm.

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### Hooks

- Kind: structure
- Lifecycle hook configuration for MicroVMs and MicroVM images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | no | range 1..65535 | The port number on which the hooks listener runs. |
| `microvmHooks` | [MicrovmHooks](shapes-1.md#microvmhooks) | no |  | The lifecycle hooks for MicroVM events. |
| `microvmImageHooks` | [MicrovmImageHooks](shapes-1.md#microvmimagehooks) | no |  | The hooks for MicroVM image build events. |

### IdlePolicy

- Kind: structure
- Configuration that controls MicroVM auto-suspend and auto-resume behavior. Idle time is measured by inbound traffic through the MicroVM proxy endpoint — if no requests arrive within the configured duration, the MicroVM is suspended.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxIdleDurationSeconds` | integer | yes | range 60.. | The maximum time in seconds that a MicroVM can remain idle before it is automatically suspended. |
| `suspendedDurationSeconds` | integer | yes | range 0.. | The maximum time in seconds that a MicroVM can remain suspended before it is automatically terminated. |
| `autoResumeEnabled` | boolean | yes |  | Indicates whether the MicroVM automatically resumes when it receives a request while suspended. |

### InsufficientCapacityException

- Kind: structure (error, server, HTTP 500)
- There is insufficient capacity to fulfill the request. Retry the request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry the request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- One of the parameters in the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### Logging

- Kind: union
- Configuration for MicroVM logging output. Specify exactly one: cloudWatch to enable CloudWatch logging, or disabled to turn off logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `disabled` | [LoggingDisabled](shapes-1.md#loggingdisabled) | no |  | Specifies that logging is disabled. |
| `cloudWatch` | [CloudWatchLogging](shapes-1.md#cloudwatchlogging) | no |  | Configuration for sending logs to Amazon CloudWatch Logs. |

### LoggingDisabled

- Kind: structure
- Specifies that logging is disabled for the MicroVM.

(no members)

### ManagedMicrovmImageSummary

- Kind: structure
- Contains summary information about a managed MicroVM image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the managed MicroVM image. |
| `createdAt` | timestamp | yes |  | The timestamp when the managed MicroVM image was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the managed MicroVM image was last updated. |

### ManagedMicrovmImageVersion

- Kind: structure
- Contains version information for a managed MicroVM image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the managed MicroVM image. |
| `imageVersion` | string | yes | length 1..2048; pattern `^[^\s]+$` | The version of the managed MicroVM image. |
| `status` | [ManagedMicrovmImageVersionStatus](shapes-1.md#managedmicrovmimageversionstatus) | no |  | The lifecycle status of the managed MicroVM image version. Valid values: AVAILABLE (the version is available for use) or DEPRECATED (the version is deprecated; do not use it for new MicroVM images). |
| `supportedCpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | no |  | CPU configurations supported by this managed base image version. |
| `createdAt` | timestamp | yes |  | The timestamp when the version was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the version was last updated. |

### ManagedMicrovmImageVersionStatus

- Kind: enum
- The lifecycle status of a managed MicroVM image version.

| Value | Description |
|---|---|
| `AVAILABLE` | The version is available for use. |
| `DEPRECATED` | The version is deprecated. Do not use this version for new MicroVM images. Existing MicroVM images that use this version will continue to function. |
| `RECALLED` |  |

### MicrovmHooks

- Kind: structure
- Configuration for lifecycle hooks invoked during MicroVM events such as run, resume, suspend, and terminate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `run` | [HookState](shapes-1.md#hookstate) | no | model default `"DISABLED"` | The path of the hook invoked when the MicroVM starts running. |
| `runTimeoutInSeconds` | integer | no | range 1..60; model default `1` | The maximum time in seconds for the run hook to complete. |
| `resume` | [HookState](shapes-1.md#hookstate) | no | model default `"DISABLED"` | The path of the hook invoked when the MicroVM resumes from a suspended state. |
| `resumeTimeoutInSeconds` | integer | no | range 1..60; model default `1` | The maximum time in seconds for the resume hook to complete. |
| `suspend` | [HookState](shapes-1.md#hookstate) | no | model default `"DISABLED"` | The path of the hook invoked when the MicroVM is suspended. |
| `suspendTimeoutInSeconds` | integer | no | range 1..60; model default `1` | The maximum time in seconds for the suspend hook to complete. |
| `terminate` | [HookState](shapes-1.md#hookstate) | no | model default `"DISABLED"` | The path of the hook invoked when the MicroVM is terminated. |
| `terminateTimeoutInSeconds` | integer | no | range 1..60; model default `1` | The maximum time in seconds for the terminate hook to complete. |

### MicrovmImageBuildSummary

- Kind: structure
- Contains summary information about a MicroVM image build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `imageVersion` | string | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |
| `buildId` | string | yes | length 1..2048; pattern `^[^\s]+$` | The build request ID. |
| `buildState` | [BuildState](shapes-1.md#buildstate) | yes |  | The current state of the build. |
| `architecture` | [Architecture](shapes-1.md#architecture) | yes |  | The target CPU architecture for the build. Supported value: ARM_64. |
| `chipset` | [Chipset](shapes-1.md#chipset) | yes |  | The target chipset for the build. |
| `chipsetGeneration` | string | yes | length 1..2048; pattern `^[^\s]+$` | The target chipset generation for the build. |
| `stateReason` | string | no |  | The reason for the build state, if applicable. |
| `createdAt` | timestamp | yes |  | The timestamp when the build was created. |

### MicrovmImageHooks

- Kind: structure
- Configuration for hooks invoked during MicroVM image build events such as ready and validate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ready` | [HookState](shapes-1.md#hookstate) | no | model default `"DISABLED"` | The path of the hook invoked when the MicroVM image build is ready. |
| `readyTimeoutInSeconds` | integer | no | range 1..3600; model default `30` | The maximum time in seconds for the ready hook to complete. |
| `validate` | [HookState](shapes-1.md#hookstate) | no | model default `"DISABLED"` | The path of the hook invoked to validate the MicroVM image build. |
| `validateTimeoutInSeconds` | integer | no | range 1..3600; model default `30` | The maximum time in seconds for the validate hook to complete. |

### MicrovmImageState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATED` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `DELETED` |  |

### MicrovmImageSummary

- Kind: structure
- Contains summary information about a MicroVM image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the MicroVM image. |
| `state` | [MicrovmImageState](shapes-1.md#microvmimagestate) | yes |  | The current state of the MicroVM image. |
| `latestActiveImageVersion` | string | no | length 1..2048; pattern `^[^\s]+$` | The latest active version of the MicroVM image. |
| `latestFailedImageVersion` | string | no | length 1..2048; pattern `^[^\s]+$` | The latest failed version of the MicroVM image, if any. |
| `createdAt` | timestamp | yes |  | The timestamp when the MicroVM image was created. |

### MicrovmImageVersionState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DELETE_FAILED` |  |

### MicrovmImageVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` | Customer image version is active and can be used |
| `INACTIVE` | Customer image version is inactive and should not be used |

### MicrovmImageVersionSummary

- Kind: structure
- Contains summary information about a version of a MicroVM image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseImageArn` | string | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the base MicroVM image used. |
| `baseImageVersion` | string | no | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image. |
| `buildRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM build role. |
| `description` | string | no |  | The description of the version. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | yes |  | The code artifact for this version. |
| `logging` | [Logging](shapes-1.md#logging) | no |  | The logging configuration for this version. |
| `egressNetworkConnectors` | list<string> | no | length ..1 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | no |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | no | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | no |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | no |  |  |
| `environmentVariables` | map<string, string> | no | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | no | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `imageArn` | string | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `imageVersion` | string | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |
| `state` | [MicrovmImageVersionState](shapes-1.md#microvmimageversionstate) | yes |  | The current state of the version. |
| `status` | [MicrovmImageVersionStatus](shapes-1.md#microvmimageversionstatus) | yes |  | The availability status of the version: ACTIVE (can be used by RunMicrovm) or INACTIVE (blocked from launching new MicroVMs). |
| `createdAt` | timestamp | yes |  | The timestamp when the version was created. |
| `updatedAt` | timestamp | no |  | The timestamp when the version was last updated. |
| `stateReason` | string | no |  | The reason for the current state. For example, one or more builds failed. |
| `tags` | map<string, string> | no |  | Key-value pairs associated with the version. |

### MicrovmItem

- Kind: structure
- Contains summary information about a MicroVM instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `microvmId` | string | yes | length 1..256 | The unique identifier of the MicroVM. |
| `state` | [MicrovmState](shapes-1.md#microvmstate) | yes |  | The current lifecycle state of the MicroVM. |
| `imageArn` | string | yes | length 20..2048; pattern `^arn:[a-z0-9-]+:lambda:[a-z0-9-]*:[a-z0-9]*:microvm-image:.+$` | The ARN of the MicroVM image used to run this MicroVM. |
| `imageVersion` | string | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image used to run this MicroVM. |
| `startedAt` | timestamp | yes |  | The timestamp when the MicroVM started. |

### MicrovmState

- Kind: enum
- The lifecycle state of a MicroVm.

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `SUSPENDING` |  |
| `SUSPENDED` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |

### PortRange

- Kind: structure
- Specifies a range of ports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startPort` | integer | yes | range 1..65535 | The starting port number of the range. |
| `endPort` | integer | yes | range 1..65535 | The ending port number of the range. |

### PortSpecification

- Kind: union
- Specifies which ports are accessible on a MicroVM. Only one of the port specification options can be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | no | range 1..65535 | A single port number. |
| `range` | [PortRange](shapes-1.md#portrange) | no |  | A range of ports. |
| `allPorts` | unit | no |  | Indicates that all ports are accessible. |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- The resource already exists, or another operation is in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceType` | string | no |  | The type of the resource that was not found. |
| `resourceId` | string | no |  | The identifier of the resource that was not found. |

### Resources

- Kind: structure
- Resource requirements for a MicroVM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumMemoryInMiB` | integer | yes |  | The minimum amount of memory in MiB to allocate to the MicroVM. |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- The AWS Lambda MicroVMs service encountered an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded a service quota for Lambda MicroVMs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceId` | string | no |  | The identifier of the resource that exceeded the quota. |
| `resourceType` | string | no |  | The type of the resource that exceeded the quota. |
| `serviceCode` | string | no |  | The service code of the exceeded service quota. |
| `quotaCode` | string | no |  | The quota code of the exceeded service quota. |

### SnapshotBuild

- Kind: structure
- Contains size information about a MicroVM image snapshot build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memorySnapshotSizeInBytes` | long | no |  | The size of the memory snapshot in bytes. |
| `codeInstallSizeInBytes` | long | no |  | The size of the installed code in bytes. |
| `diskSnapshotSizeInBytes` | long | no |  | The size of the disk snapshot in bytes. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Retry the request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `serviceCode` | string | no |  | The service code of the throttled service quota. |
| `quotaCode` | string | no |  | The quota code of the throttled service quota. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request throughput limit was exceeded. Retry the request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The exception type. |
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input does not satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `ManagedMicrovmImageVersion`: the model description of `status` says "The lifecycle status of the managed MicroVM image version. Valid values: AVAILABLE (the version is available for use) or DEPRECATED (the version is deprecated; do not use it for new MicroVM images)." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
