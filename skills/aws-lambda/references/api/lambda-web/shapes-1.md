---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json
---

# Lambda Web data types (lambda-web)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lambda-web`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json#L4597-L4610 (shape `TelemetryConfig`, lines 4597-4610 of the model file, verbatim):

```json
    "com.amazonaws.lambdaweb#TelemetryConfig": {
      "type": "structure",
      "members": {
        "loggingConfig": {
          "target": "com.amazonaws.lambdaweb#LoggingConfig",
          "traits": {
            "smithy.api#documentation": "<p>The logging configuration for the web function.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The telemetry configuration for a web function revision.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform this operation. Check the IAM policies for your identity and any resource-based policy on the web function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the access denied error. |

### AccountQuotas

- Kind: structure
- The quotas that apply to web functions in your account in the current AWS Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTotalArmVCpus` | integer | yes | range 0.. | The maximum total number of Arm vCPUs that you can allocate across all of your web functions in the current AWS Region. |
| `maxTotalRateLimit` | integer | yes | range 0.. | The maximum number of requests per second allowed across all of your web function endpoints in your account in the current AWS Region. |
| `maxRevisionsPerFunction` | integer | yes | range 0.. | The maximum number of revisions that a single web function can have. |
| `maxEndpointsPerFunction` | integer | yes | range 0.. | The maximum number of endpoints that a single web function can have. |

### AccountUsage

- Kind: structure
- Contains your current web function usage for the current AWS Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionCount` | integer | yes | range 0.. | The number of web functions in your account in the current AWS Region. This count includes web functions in all states, not only functions in the `Active` state. |

### ApplicationLogLevel

- Kind: enum
- The log level for application logs. Lambda sends logs at the selected level and at all more severe levels. Possible values, from least to most severe:<br>- `TRACE` – The most detailed information, for tracing code paths.<br>- `DEBUG` – Detailed information for debugging.<br>- `INFO` – General information about application progress.<br>- `WARN` – Potential issues that don't prevent the application from running.<br>- `ERROR` – Errors that prevent an operation from completing.<br>- `FATAL` – Severe errors that cause the application to stop.

| Value | Description |
|---|---|
| `TRACE` |  |
| `DEBUG` |  |
| `INFO` |  |
| `WARN` |  |
| `ERROR` |  |
| `FATAL` |  |

### AuthType

- Kind: enum
- The authorization type for a web function endpoint.<br>Valid values:<br>- `ApplicationManaged` – Your application handles authorization.<br>- `IamAuth` – Lambda uses IAM to authorize requests, which must be signed with Signature Version 4 (SigV4).

| Value | Description |
|---|---|
| `ApplicationManaged` |  |
| `IamAuth` |  |

### AutoDeploymentMode

- Kind: enum
- The auto-deployment mode for a web function endpoint.<br>Valid values:<br>- `LatestRevision` – The endpoint automatically serves the newest revision.<br>- `Disabled` – Revision routing stays fixed until you change it.

| Value | Description |
|---|---|
| `LatestRevision` |  |
| `Disabled` |  |

### BuildConfig

- Kind: structure
- The build configuration for a web function revision, including code location and runtime settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConfig` | [CodeConfig](shapes-1.md#codeconfig) | yes |  | The code configuration specifying where the deployment artifact is stored. |
| `runtimeConfig` | [RuntimeConfig](shapes-1.md#runtimeconfig) | yes |  | The runtime configuration for the revision. |

### CodeConfig

- Kind: structure
- The code configuration specifying the location of the deployment artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Object` | [S3Object](shapes-1.md#s3object) | yes |  | The Amazon S3 location of the deployment artifact. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. For example, the resource is being modified by another request, you tried to delete a revision that is serving traffic on an endpoint, or the policy revision ID that you specified doesn't match the current policy. Resolve the conflict and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the conflict. |
| `resourceId` | string | no |  | The identifier of the resource in conflict. |
| `resourceType` | string | no |  | The type of the resource in conflict. |

### EndpointConfig

- Kind: structure
- The configuration for a web function endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointName` | string | yes | length 1..256 | The name of the endpoint. The name can contain letters, numbers, hyphens (-), and underscores (\_), and can't begin or end with a hyphen or an underscore. The name is limited to 64 characters in length. |
| `description` | string | no | length 0..256 | A description of the endpoint. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | yes |  | The type of endpoint. Determines how traffic is served and routed across Regions.<br>Valid values:<br>- `HomeRegion` – Serves traffic from the Region where you created the web function.<br>- `MultiRegion` – Replicates across the Regions that you choose and routes each request to the nearest one.<br>- `PerRegion` – Creates a separate endpoint in each Region that you choose. |
| `authType` | [AuthType](shapes-1.md#authtype) | yes |  | The authorization type for the endpoint.<br>Valid values:<br>- `ApplicationManaged` – Your application handles authorization.<br>- `IamAuth` – Lambda uses IAM to authorize requests, which must be signed with Signature Version 4 (SigV4). |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | no |  | The auto-deployment mode for the endpoint. If you don't specify a value, the default is `Disabled`, and this default is returned in the response.<br>Valid values:<br>- `LatestRevision` – The endpoint automatically serves the newest revision.<br>- `Disabled` – Revision routing stays fixed until you change it. |
| `regions` | list<string> | no | length 1..100 | The list of Regions for the endpoint. Required when the endpoint type is `MultiRegion` or `PerRegion`: specify at least one Region other than the Region where you create the endpoint (the home Region). The home Region is added automatically if you don't include it; specifying only the home Region isn't allowed. When the endpoint type is `HomeRegion`, omit this field or specify only the home Region. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | no |  | The scaling configuration for the endpoint. |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | no |  | The throttling configuration for the endpoint. |

### EndpointState

- Kind: enum
- The state of a web function endpoint. Possible values:<br>- `Pending` – The endpoint is being created.<br>- `Active` – The endpoint is ready to receive traffic.<br>- `Failed` – Endpoint creation or update failed.<br>- `Deleting` – The endpoint is being deleted.

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Failed` |  |
| `Deleting` |  |

### EndpointType

- Kind: enum
- The type of a web function endpoint.<br>Valid values:<br>- `HomeRegion` – Serves traffic from the Region where you created the web function.<br>- `MultiRegion` – Replicates across the Regions that you choose and routes each request to the nearest one.<br>- `PerRegion` – Creates a separate endpoint in each Region that you choose.

| Value | Description |
|---|---|
| `HomeRegion` |  |
| `MultiRegion` |  |
| `PerRegion` |  |

### EndpointUpdateStatus

- Kind: enum
- The status of the most recent update to an endpoint. Possible values:<br>- `InProgress` – The update is in progress.<br>- `Successful` – The update completed successfully.<br>- `Failed` – The update failed.

| Value | Description |
|---|---|
| `InProgress` |  |
| `Successful` |  |
| `Failed` |  |

### Filter

- Kind: structure
- A filter to apply when listing resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]+$` | The name of the filter field. |
| `values` | list<string> | yes | length 1..10 | The values to match for the filter. |

### FunctionEndpointSummary

- Kind: structure
- A summary of a web function endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the endpoint. |
| `endpointName` | string | yes | length 1..256 | The name of the endpoint. |
| `description` | string | no | length 0..256 | A description of the endpoint. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | yes |  | The type of the endpoint. |
| `domainName` | string | yes | length 4..256; pattern `^([a-z0-9-]+\.)+[a-z]+$` | The domain name of the endpoint. |
| `authType` | [AuthType](shapes-1.md#authtype) | yes |  | The authorization type for the endpoint. |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | yes |  | The auto-deployment mode for the endpoint. |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | yes | length 1..2 | The revision weights for the endpoint. |
| `regions` | list<string> | yes | length 1..100 | The list of Regions for the endpoint. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | no |  | The scaling configuration for the endpoint. This field is absent if the endpoint has no scaling configuration. |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | no |  | The throttling configuration for the endpoint. This field is absent if the endpoint has no throttling configuration. |
| `state` | [EndpointState](shapes-1.md#endpointstate) | yes |  | The current state of the endpoint. |
| `stateReason` | string | yes |  | The reason for the current state of the endpoint. |
| `updateStatus` | [EndpointUpdateStatus](shapes-1.md#endpointupdatestatus) | no |  | The status of the most recent update to the endpoint. |
| `updateStatusReason` | string | no |  | The reason for the current update status of the endpoint. |
| `createdAt` | timestamp | yes |  | The date and time the endpoint was created. |
| `updatedAt` | timestamp | yes |  | The date and time the endpoint was last updated. |

### FunctionRevisionSummary

- Kind: structure
- A summary of a web function revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the revision. |
| `revisionId` | string | yes | length 1..256 | The identifier of the revision. |
| `description` | string | no | length 0..256 | A description of the revision. |
| `state` | [RevisionState](shapes-1.md#revisionstate) | yes |  | The current state of the revision. |
| `stateReason` | string | yes |  | The reason for the current state of the revision. |
| `createdAt` | timestamp | yes |  | The date and time the revision was created. |

### FunctionState

- Kind: enum
- The state of a web function. Possible values:<br>- `Pending` – The function is being created.<br>- `Active` – The function is ready to use.<br>- `Failed` – Function creation or update failed.<br>- `Deleting` – The function is being deleted.

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Failed` |  |
| `Deleting` |  |

### FunctionSummary

- Kind: structure
- A summary of a web function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionName` | string | yes | length 1..256 | The name of the web function. |
| `functionArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `state` | [FunctionState](shapes-1.md#functionstate) | yes |  | The current state of the web function. |
| `stateReason` | string | yes |  | The reason for the current state of the web function. |
| `createdAt` | timestamp | yes |  | The date and time the web function was created. |
| `updatedAt` | timestamp | yes |  | The date and time the web function was last updated. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an internal error in the service. Retry the request. If the error persists, open a support case.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message describing the internal error. |

### LoggingConfig

- Kind: structure
- The logging configuration for a web function revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroup` | string | no | length 1..500; pattern `^[a-zA-Z0-9\.\-_/#]+$` | The name of the Amazon CloudWatch Logs log group the web function sends logs to. If you don't specify a value, the default is `/aws/lambda/web/{functionName}`, and this default is returned in the response. |
| `applicationLogLevel` | [ApplicationLogLevel](shapes-1.md#applicationloglevel) | no |  | The log level for application logs emitted by the web function. If you don't specify a value, the default is `INFO`, and this default is returned in the response. |
| `systemLogLevel` | [SystemLogLevel](shapes-1.md#systemloglevel) | no |  | The log level for system logs emitted by the Lambda runtime. If you don't specify a value, the default is `INFO`, and this default is returned in the response. |

### RegionalEndpoint

- Kind: structure
- Represents the endpoint configuration and state in a specific Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 4..256; pattern `^([a-z0-9-]+\.)+[a-z]+$` | The domain name of the regional endpoint. |
| `authType` | [AuthType](shapes-1.md#authtype) | yes |  | The authorization type for the regional endpoint. |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | yes | length 1..2 | The revision weights for the regional endpoint. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | no |  | The scaling configuration for the regional endpoint. This field is absent if the endpoint has no scaling configuration. |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | no |  | The throttling configuration for the regional endpoint. This field is absent if the endpoint has no throttling configuration. |
| `state` | [EndpointState](shapes-1.md#endpointstate) | yes |  | The current state of the regional endpoint. |
| `stateReason` | string | yes |  | The reason for the current state of the regional endpoint. |
| `updateStatus` | [EndpointUpdateStatus](shapes-1.md#endpointupdatestatus) | no |  | The status of the most recent update to the regional endpoint. |
| `updateStatusReason` | string | no |  | The reason for the current update status of the regional endpoint. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified web function, revision, endpoint, or resource-based policy doesn't exist. Verify the resource identifier and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the resource not found error. |
| `resourceId` | string | no |  | The identifier of the resource that was not found. |
| `resourceType` | string | no |  | The type of the resource that was not found. |

### RevisionConfig

- Kind: structure
- The configuration for a web function revision, including code build settings and service configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..256 | A description of the revision. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:(aws[a-z-]*):kms:[a-z0-9-]+:[0-9]{12}:key/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key used to encrypt the revision's code and environment variables. |
| `buildConfig` | [BuildConfig](shapes-1.md#buildconfig) | yes |  | The build configuration for the revision. |
| `serviceConfig` | [ServiceConfig](shapes-1.md#serviceconfig) | yes |  | The service configuration for the revision. |

### RevisionError

- Kind: structure
- A single error encountered while creating or reading a web function revision. The error describes the affected attribute, an error code, and a human-readable message. This structure is present only when the revision has errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | yes | length 1..64 | The name of the revision attribute that the error applies to. |
| `errorCode` | string | yes | length 1..64 | A short, machine-readable code that identifies the error. |
| `errorMessage` | string | yes | length 1..2048 | A human-readable message describing the error. |

### RevisionState

- Kind: enum
- The state of a web function revision. Possible values:<br>- `Pending` – The revision is being built.<br>- `Active` – The revision is ready to serve traffic.<br>- `Failed` – The revision build failed.

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Failed` |  |

### RevisionWeight

- Kind: structure
- Specifies a revision and its traffic weight for an endpoint. You can assign weights to up to two revisions to split traffic for canary or blue-green deployments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | yes | length 1..256 | The identifier of the revision. |
| `weight` | integer | yes | range 1..100 | The percentage of traffic to route to this revision. Minimum value of 1, maximum value of 100. |

### RuntimeConfig

- Kind: structure
- The runtime configuration for a web function revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtime` | string | yes | length 1..30; pattern `^[a-z][a-z0-9]*(\.[a-z0-9]+)*$` | The runtime identifier for the web function (for example, a Node.js runtime identifier). |

### S3Object

- Kind: structure
- The Amazon S3 location of a deployment artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^([a-z0-9][a-z0-9\.\-]{1,61}[a-z0-9])$` | The name of the Amazon S3 bucket. |
| `key` | string | yes | length 1..1024 | The Amazon S3 object key. |
| `versionId` | string | no | length 1..1024 | The version ID of the Amazon S3 object. |

### ScalingConfig

- Kind: structure
- The scaling configuration for a web function endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxEnvironments` | integer | no | range 2..10000 | The maximum number of concurrent execution environments for the endpoint. Minimum value of 2, maximum value of 10000. There is no default value. If you don't specify a value, the scaling configuration is absent from the response. On an update, omit `scalingConfig` to keep the current value, or specify an empty object to clear a previously set value. |

### ServiceConfig

- Kind: structure
- The service configuration for a web function revision, including execution role, timeout, VPC network access, concurrency, and telemetry settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws[a-z-]*):iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The ARN of the IAM role that the web function assumes when it runs. This role provides permissions to access AWS services and resources. |
| `timeoutSeconds` | integer | no | range 3..900; model default `30` | The amount of time (in seconds) that Lambda allows the web function to run before stopping it. Minimum value of 3, maximum value of 900. If you don't specify a value, the default is 30, and this default is returned in the response. |
| `egressNetworkConnectorArn` | string | no | length 1..2048; pattern `^arn:(aws[a-z-]*):lambda:[a-z0-9-]+:[0-9]{12}:network-connector:[a-zA-Z0-9_-]+:[0-9]+$` | The Amazon Resource Name (ARN) of the Lambda network connector that gives the web function access to resources in your VPC. You must specify the fully qualified ARN, including the connector version, which pins the revision to that version. If the network connector is deleted, invocations of revisions that reference it fail. Revisions that specify a network connector support only `HomeRegion` endpoints, not `MultiRegion` or `PerRegion`. |
| `maxConcurrencyPerEnvironment` | integer | no | range 1..128; model default `64` | The maximum number of concurrent requests handled per execution environment. Minimum value of 1, maximum value of 128. If you don't specify a value, the default is 64, and this default is returned in the response. |
| `environmentVariables` | map<string, string> | no | sensitive | A map of environment variable key-value pairs available to the web function at runtime. Environment variable values are sensitive. |
| `telemetryConfig` | [TelemetryConfig](shapes-1.md#telemetryconfig) | no |  | The telemetry configuration for the web function, including logging settings. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota, such as the maximum number of web functions in your account or the maximum number of revisions or endpoints per web function. Request a quota increase or reduce usage and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the quota that was exceeded. |
| `resourceId` | string | no |  | The identifier of the resource that exceeded the quota. |
| `resourceType` | string | no |  | The type of resource that exceeded the quota. |
| `serviceCode` | string | no |  | The service code of the service that owns the quota. |
| `quotaCode` | string | no |  | The quota code of the exceeded quota. |

### SystemLogLevel

- Kind: enum
- The log level for system logs from the Lambda runtime. Lambda sends logs at the selected level and at all more severe levels. Possible values, from least to most severe:<br>- `DEBUG` – Detailed information about the runtime, for debugging.<br>- `INFO` – General information about the runtime, such as the start and end of execution.<br>- `WARN` – Potential issues detected by the runtime.

| Value | Description |
|---|---|
| `DEBUG` |  |
| `INFO` |  |
| `WARN` |  |

### TelemetryConfig

- Kind: structure
- The telemetry configuration for a web function revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loggingConfig` | [LoggingConfig](shapes-1.md#loggingconfig) | no |  | The logging configuration for the web function. |

### ThrottleConfig

- Kind: structure
- The throttling configuration for a web function endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rateLimit` | integer | no | range 0.. | The maximum request rate per second for the endpoint. The value must be one of the following supported values: `0`, `100`, `200`, `300`, `400`, `500`, `600`, `700`, `800`, `900`, `1000`, `2000`, `3000`, `4000`, `5000`, `6000`, `7000`, `8000`, `9000`, or `10000`. The maximum effective value is also bounded by your account-level maximum total rate limit. There is no default value. If you don't specify a value, the throttling configuration is absent from the response. On an update, omit `throttleConfig` to keep the current value, or specify an empty object to clear a previously set value. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because it exceeded the request rate that Lambda allows for your account. Reduce the frequency of requests and retry with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the throttling error. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |
| `serviceCode` | string | no |  | The service code of the throttled service. |
| `quotaCode` | string | no |  | The quota code that was exceeded, if applicable. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed validation because a parameter was missing, malformed, or outside the allowed range. Check the request parameters and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the validation error. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
