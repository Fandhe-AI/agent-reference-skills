---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json
---

# AWS Lambda Core operations (lambda-core)

## Signature / Usage

Operations of `lambda-core` (sdkId `Lambda Core`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateNetworkConnector`

- Creates a network connector that enables Lambda compute resources to route outbound traffic through your Amazon VPC. The network connector provisions elastic network interfaces (ENIs) in the subnets you specify, providing a managed network path to private resources such as databases, caches, and internal APIs.<br>This operation is asynchronous. The network connector starts in `PENDING` state while ENIs are provisioned in your VPC (provisioning typically takes up to 10 minutes). Use `GetNetworkConnector` to poll the connector state until it reaches `ACTIVE`. Once active, you can attach the connector to supported Lambda compute resources — such as MicroVMs and WebFunctions — at run time. For how to attach a connector, see the documentation for the specific compute type.<br>This operation is idempotent when you provide a `ClientToken` — if you retry a request that completed successfully using the same client token, the operation returns the existing connector without creating a duplicate.
- HTTP: `POST /2026-04-04/network-connectors` (success 202)
- CLI: `aws lambda-core create-network-connector`
- boto3: `create_network_connector` (client `lambda-core`)
- IAM actions: `lambda:CreateNetworkConnector`, `lambda:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | A unique name for the network connector within your account and Region. You can use the name to identify the connector in subsequent API calls. |
| `Configuration` | [NetworkConnectorConfiguration](shapes-1.md#networkconnectorconfiguration) | body | yes |  | The network configuration for the connector. Specify a `VpcEgressConfiguration` to enable outbound traffic routing through your VPC. |
| `OperatorRole` | string | body | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Lambda assumes to manage elastic network interfaces in your VPC. This role must have permissions for `ec2:CreateNetworkInterface`, `ec2:DeleteNetworkInterface`, and related describe operations. |
| `ClientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token, the API returns the existing connector without creating a duplicate. |
| `Tags` | map<string, string> | body | no |  | A map of key-value pairs to associate with the network connector for organization, cost allocation, or access control. |

Response (`CreateNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The Amazon Resource Name (ARN) of the network connector. |
| `Name` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | The name of the network connector. |
| `Id` | string | body | length 1..140 | The unique identifier of the network connector. |
| `VersionArn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of the connector version created by this request, including the immutable version suffix. |
| `Version` | long | body | range 1.. | The version number assigned to the connector. A newly created connector starts at version 1. |
| `Configuration` | [NetworkConnectorConfiguration](shapes-1.md#networkconnectorconfiguration) | body |  | The network configuration of the connector, including VPC subnets and security groups. |
| `OperatorRole` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Lambda uses to manage the underlying ENI resources for this connector. |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | body |  | The current state of the network connector. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NetworkConnectorLimitExceededException`](shapes-1.md#networkconnectorlimitexceededexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateRuntime`

- Creates a customer-managed runtime, a resource providing a centrally managed execution environment for your Lambda functions. The runtime resource is the parent of the runtime version and runtime alias child resources.
- HTTP: `POST /2026-10-01/runtimes` (success 202)
- CLI: `aws lambda-core create-runtime`
- boto3: `create_runtime` (client `lambda-core`)
- IAM actions: `lambda:CreateRuntime`, `lambda:TagResource`
- Idempotent

Request (`CreateRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 2..128; pattern `^[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name of the runtime to create. |
| `Tags` | map<string, string> | body | no |  | A map of tag keys and values to associate with the runtime. |
| `Description` | string | body | no | length 0..1024 | A description of the runtime. |
| `LicenseInfo` | string | body | no | length 0..1024 | The license information for the runtime. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body | no |  | The runtime lifecycle for the runtime (optional). Use this to schedule runtime deprecation. |

Response (`CreateRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime. |
| `Name` | string | body | length 2..128; pattern `^[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name of the runtime. |
| `Description` | string | body | length 0..1024 | The description of the runtime. |
| `LicenseInfo` | string | body | length 0..1024 | The license information for the runtime. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body |  | The runtime lifecycle for the runtime. Used to schedule runtime deprecation. |
| `Created` | string | body | length 1..64 | The date and time when the runtime was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateRuntime`, lines 383-402 of the model file, verbatim): Create a runtime

```json
          {
            "title": "Create a runtime",
            "documentation": "Creates a customer-managed runtime resource.",
            "input": {
              "Name": "php8",
              "Description": "PHP 8 custom runtime",
              "LicenseInfo": "MIT",
              "Tags": {
                "team": "runtimes"
              }
            },
            "output": {
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8",
              "Name": "php8",
              "Description": "PHP 8 custom runtime",
              "LicenseInfo": "MIT",
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-01T12:00:00.000Z"
            }
          }
```

### `CreateRuntimeAlias`

- Creates a new customer-managed runtime alias. The alias is a named pointer to a runtime version. Functions consume the customer-managed runtime through the runtime alias.
- HTTP: `POST /2026-10-01/runtimes/{RuntimeName}/aliases` (success 201)
- CLI: `aws lambda-core create-runtime-alias`
- boto3: `create_runtime_alias` (client `lambda-core`)
- IAM actions: `lambda:CreateRuntimeAlias`
- Idempotent

Request (`CreateRuntimeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime to create an alias for. |
| `RuntimeVersion` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version the alias points to. |
| `Name` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name to assign to the new runtime alias. |
| `Description` | string | body | no | length 0..1024; pattern `^[^\p{C}]*$` | A description of the runtime alias. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body | no |  | The runtime lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required. |

Response (`CreateRuntimeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime alias. |
| `RuntimeVersion` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version the alias points to. |
| `RuntimeVersionArn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version the alias points to. |
| `State` | [RuntimeAliasState](shapes-1.md#runtimealiasstate) | body |  | The current state of the runtime alias. |
| `Description` | string | body | length 0..1024; pattern `^[^\p{C}]*$` | A description of the runtime alias. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body |  | The runtime lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required. |
| `Created` | string | body | length 1..64 | The date and time when the runtime alias was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime alias was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateRuntimeAlias`, lines 458-477 of the model file, verbatim): Create a runtime alias

```json
          {
            "title": "Create a runtime alias",
            "documentation": "Creates an alias that points at a published runtime version.",
            "input": {
              "RuntimeName": "php8",
              "Name": "latest",
              "RuntimeVersion": "v1",
              "Description": "Points at the newest published version"
            },
            "output": {
              "Name": "latest",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/alias/latest",
              "RuntimeVersion": "v1",
              "RuntimeVersionArn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
              "State": "CREATING",
              "Description": "Points at the newest published version",
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-01T12:00:00.000Z"
            }
          }
```

### `CreateRuntimeVersion`

- Creates a new runtime version. A runtime version defines the function execution environment by referencing a container image. Runtime versions are immutable. To update the runtime, create a new runtime version and migrate functions by updating the runtime aliases to point to the new runtime version.
- HTTP: `POST /2026-10-01/runtimes/{RuntimeName}/versions` (success 201)
- CLI: `aws lambda-core create-runtime-version`
- boto3: `create_runtime_version` (client `lambda-core`)
- IAM actions: `lambda:CreateRuntimeVersion`
- Idempotent

Request (`CreateRuntimeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime to create a version for. |
| `ImageUri` | string | body | yes |  | The URI of the container image used to define the function execution environment for this runtime version. |
| `Name` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name to assign to the new runtime version. |
| `ReleaseNotes` | string | body | no |  | The release notes to associate with the runtime version. |
| `DryRun` | boolean | body | no | model default `false` | When set to true, the request is validated without creating a new runtime version. Use this to check that the request would succeed. No runtime version is created and no changes are made. |

Response (`CreateRuntimeVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version. |
| `ResolvedUri` | string | body |  | The resolved image URI of the runtime version. |
| `State` | [RuntimeVersionState](shapes-1.md#runtimeversionstate) | body |  | The current state of the runtime version. |
| `ReleaseNotes` | string | body |  | The release notes associated with the runtime version. |
| `Platforms` | list<[Platform](shapes-1.md#platform)> | body |  | The platforms (architecture and OS combinations) available for the runtime version. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | body |  | The compatibility matrix of the runtime version. |
| `Created` | string | body | length 1..64 | The date and time when the runtime version was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime version was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateRuntimeVersion`, lines 828-863 of the model file, verbatim): Create a runtime version

```json
          {
            "title": "Create a runtime version",
            "documentation": "Creates a new runtime version from a container image.",
            "input": {
              "RuntimeName": "php8",
              "Name": "v1",
              "ImageUri": "123456789012.dkr.ecr.us-west-2.amazonaws.com/php8:latest",
              "ReleaseNotes": "Initial release"
            },
            "output": {
              "Name": "v1",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
              "ResolvedUri": "123456789012.dkr.ecr.us-west-2.amazonaws.com/php8@sha256:1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b",
              "State": "CREATING",
              "ReleaseNotes": "Initial release",
              "Platforms": [
                {
                  "Architecture": "arm64",
                  "Os": "linux",
                  "Digest": "sha256:1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b"
                }
              ],
              "Compatibility": {
                "IntegrationModels": [
                  "RuntimeAPI"
                ],
                "Architectures": [
                  "arm64",
                  "x86_64"
                ],
                "ManagedInstances": "Supported"
              },
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-01T12:00:00.000Z"
            }
          }
```

### `DeleteNetworkConnector`

- Initiates deletion of a network connector. The connector transitions to `DELETING` state while elastic network interfaces are cleaned up asynchronously. After deletion completes, subsequent calls to `GetNetworkConnector` return `ResourceNotFoundException`.<br>This operation is idempotent — calling delete on a connector that is already deleting or has been deleted succeeds without error. You can delete connectors in `ACTIVE` or `FAILED` states. Before deleting a connector, ensure that no Lambda compute resources are using it, as they will lose VPC egress connectivity immediately.<br>Deleting with an unqualified identifier removes the connector and all of its versions. To remove a single historical version, supply its version-qualified ARN; the connector and its remaining versions are unaffected. You can't delete the latest version on its own — delete the connector to remove it.
- HTTP: `DELETE /2026-04-04/network-connectors/{Identifier}` (success 202)
- CLI: `aws lambda-core delete-network-connector`
- boto3: `delete_network_connector` (client `lambda-core`)
- IAM actions: `lambda:DeleteNetworkConnector`
- Idempotent

Request (`DeleteNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | length 1..140 | The identifier of the network connector to delete. Provide an unqualified ARN (or an ID or name) to delete the entire connector and all of its versions, or a version-qualified ARN — one that includes the immutable version suffix — to delete a specific historical version. You can't delete the latest version with a version-qualified identifier; delete the connector instead. |

Response (`DeleteNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The Amazon Resource Name (ARN) of the network connector. |
| `Name` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | The name of the network connector. |
| `Id` | string | body | length 1..140 | The unique identifier of the network connector. |
| `VersionArn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of the connector version affected by this request, including the immutable version suffix. |
| `Version` | long | body | range 1.. | The version number of the connector version affected by this request. |
| `Configuration` | [NetworkConnectorConfiguration](shapes-1.md#networkconnectorconfiguration) | body |  | The network configuration of the connector, including VPC subnets and security groups. |
| `OperatorRole` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Lambda uses to manage the underlying ENI resources for this connector. |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | body |  | The current state of the network connector. The State field is typically `DELETING` after this call. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRuntime`

- Schedules a customer-managed runtime to be deleted. Runtimes scheduled for deletion enter the PENDING_DELETION state and can be restored during the scheduled deletion window. Runtime versions and aliases must be deleted or scheduled for deletion before deleting the runtime. Function invokes fail for functions using runtime versions or aliases that are deleted or pending deletion.
- HTTP: `DELETE /2026-10-01/runtimes/{RuntimeName}` (success 202)
- CLI: `aws lambda-core delete-runtime`
- boto3: `delete_runtime` (client `lambda-core`)
- IAM actions: `lambda:DeleteRuntime`
- Idempotent

Request (`DeleteRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime to delete. |
| `RecoveryWindowInDays` | integer | header `x-amzn-runtime-recovery-window-in-days` | no | range 7..30 | Optional. The waiting period, in days (7-30), before the runtime is permanently deleted. |

Response (`DeleteRuntimeResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteRuntime`, lines 1222-1229 of the model file, verbatim): Delete a runtime

```json
          {
            "title": "Delete a runtime",
            "documentation": "Schedules a customer-managed runtime to be deleted.",
            "input": {
              "RuntimeName": "php8"
            },
            "output": {}
          }
```

### `DeleteRuntimeAlias`

- Schedules a runtime alias to be deleted. Runtime aliases scheduled for deletion enter the PENDING_DELETION state and can be restored during the scheduled deletion window. Function invokes fail for functions using runtime aliases that are deleted or pending deletion.
- HTTP: `DELETE /2026-10-01/runtimes/{RuntimeName}/aliases/{Name}` (success 202)
- CLI: `aws lambda-core delete-runtime-alias`
- boto3: `delete_runtime_alias` (client `lambda-core`)
- IAM actions: `lambda:DeleteRuntimeAlias`
- Idempotent

Request (`DeleteRuntimeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `Name` | string | uri | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias to delete. |
| `RecoveryWindowInDays` | integer | header `x-amzn-runtime-recovery-window-in-days` | no | range 7..30 | Optional. The waiting period, in days (7-30), before the runtime alias is permanently deleted. |

Response (`DeleteRuntimeAliasResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteRuntimeAlias`, lines 1279-1287 of the model file, verbatim): Delete a runtime alias

```json
          {
            "title": "Delete a runtime alias",
            "documentation": "Schedules a runtime alias to be deleted.",
            "input": {
              "RuntimeName": "php8",
              "Name": "latest"
            },
            "output": {}
          }
```

### `DeleteRuntimeVersion`

- Schedules a runtime version to be deleted. Runtime versions scheduled for deletion enter the PENDING_DELETION state and can be restored during the scheduled deletion window. Function invokes fail for functions using a runtime version that is deleted or pending deletion.
- HTTP: `DELETE /2026-10-01/runtimes/{RuntimeName}/versions/{Name}` (success 202)
- CLI: `aws lambda-core delete-runtime-version`
- boto3: `delete_runtime_version` (client `lambda-core`)
- IAM actions: `lambda:DeleteRuntimeVersion`
- Idempotent

Request (`DeleteRuntimeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `Name` | string | uri | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version to delete. |
| `RecoveryWindowInDays` | integer | header `x-amzn-runtime-recovery-window-in-days` | no | range 7..30 | Optional. The waiting period, in days (7-30), before the runtime version is permanently deleted. |

Response (`DeleteRuntimeVersionResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteRuntimeVersion`, lines 1442-1450 of the model file, verbatim): Delete a runtime version

```json
          {
            "title": "Delete a runtime version",
            "documentation": "Schedules a runtime version to be deleted.",
            "input": {
              "RuntimeName": "php8",
              "Name": "v1"
            },
            "output": {}
          }
```

### `GetNetworkConnector`

- Retrieves the current configuration, state, and metadata of a network connector. The `Identifier` parameter accepts the connector ID, name, or full ARN. Use this operation to poll connector state after creation or update, or to inspect the current VPC configuration and any failure reasons.<br>The response includes the full connector configuration, current state, and — if the connector has been updated — the `LastUpdateStatus` and `LastUpdateStatusReasonCode` fields that indicate whether the most recent update succeeded or failed.
- HTTP: `GET /2026-04-04/network-connectors/{Identifier}` (success 200)
- CLI: `aws lambda-core get-network-connector`
- boto3: `get_network_connector` (client `lambda-core`)
- IAM actions: `lambda:GetNetworkConnector`
- Read-only

Request (`GetNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | length 1..140 | The identifier of the network connector to retrieve. You can specify the connector ID, name, or ARN. Provide an unqualified ARN (or an ID or name) to retrieve the connector's latest version, or a version-qualified ARN — one that includes the immutable version suffix — to retrieve a specific historical version. |

Response (`GetNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The Amazon Resource Name (ARN) of the network connector. |
| `Name` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | The name of the network connector. |
| `Id` | string | body | length 1..140 | The unique identifier of the network connector. |
| `VersionArn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of the specific connector version returned by this request, including the immutable version suffix. This is populated only when you supply a version-qualified identifier. On a standard (unqualified) request, this field is not populated; the connector's latest active version is returned instead through the `LatestVersionArn` and `LatestVersion` fields described below. |
| `Version` | long | body | range 1.. | The version number of the network connector. On a standard (unqualified) request, this is the connector's current version; each configuration update increments it. When you supply a version-qualified identifier, this is the specific version you requested. |
| `LatestVersionArn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of the connector's latest active version, including the immutable version suffix. This field is returned only on a standard (unqualified) request; when you supply a version-qualified identifier it is not returned, and `VersionArn` is returned instead. |
| `LatestVersion` | long | body | range 1.. | The version number of the connector's latest active version. Each configuration update creates a new immutable version; this attribute exposes the most recent one. This field is returned only on a standard (unqualified) request. |
| `Configuration` | [NetworkConnectorConfiguration](shapes-1.md#networkconnectorconfiguration) | body |  | The network configuration of the connector, including VPC subnets and security groups. |
| `OperatorRole` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Lambda uses to manage the underlying ENI resources for this connector. |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | body |  | The current state of the network connector. |
| `StateReason` | string | body |  | A human-readable explanation of the current state, populated when the state is `FAILED` or `DELETE_FAILED`. |
| `StateReasonCode` | [NetworkConnectorStateReasonCode](shapes-1.md#networkconnectorstatereasoncode) | body |  | A machine-readable code indicating the reason for the current state. Use this for programmatic error handling. |
| `LastUpdateStatus` | [NetworkConnectorLastUpdateStatus](shapes-1.md#networkconnectorlastupdatestatus) | body |  | The status of the most recent update operation (`Successful`, `Failed`, or `InProgress`). |
| `LastUpdateStatusReason` | string | body |  | A human-readable explanation of the last update status. |
| `LastUpdateStatusReasonCode` | [NetworkConnectorLastUpdateStatusReasonCode](shapes-1.md#networkconnectorlastupdatestatusreasoncode) | body |  | A machine-readable code indicating the reason for the last update status. Use this for programmatic error handling. |
| `LastModified` | timestamp | body |  | The date and time when the connector configuration was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRuntime`

- Retrieves the configuration and metadata of a runtime.
- HTTP: `GET /2026-10-01/runtimes/{RuntimeName}` (success 200)
- CLI: `aws lambda-core get-runtime`
- boto3: `get_runtime` (client `lambda-core`)
- IAM actions: `lambda:GetRuntime`
- Read-only

Request (`GetRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime to retrieve. |

Response (`GetRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime. |
| `Name` | string | body | length 2..128; pattern `^[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name of the runtime. |
| `Description` | string | body | length 0..1024 | The description of the runtime. |
| `LicenseInfo` | string | body | length 0..1024 | The license information for the runtime. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body |  | The runtime lifecycle for the runtime. Used to schedule runtime deprecation. |
| `State` | [RuntimeState](shapes-1.md#runtimestate) | body |  | The current state of the runtime. |
| `PendingDeletionAt` | string | body | length 1..64 | Present only when State is PENDING_DELETION. The date and time at which the runtime will be permanently deleted. |
| `Created` | string | body | length 1..64 | The date and time when the runtime was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime was last modified. |
| `Id` | string | body |  | The unique identifier of the runtime. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetRuntime`, lines 1824-1841 of the model file, verbatim): Get a runtime

```json
          {
            "title": "Get a runtime",
            "documentation": "Retrieves the metadata for a runtime by name.",
            "input": {
              "RuntimeName": "php8"
            },
            "output": {
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8",
              "Name": "php8",
              "Description": "PHP 8 custom runtime",
              "LicenseInfo": "MIT",
              "ReleaseLifecycle": {
                "ReleaseState": "GA"
              },
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-02T09:30:00.000Z"
            }
          }
```

### `GetRuntimeAlias`

- Retrieves the configuration, state, and metadata of a runtime alias.
- HTTP: `GET /2026-10-01/runtimes/{RuntimeName}/aliases/{Name}` (success 200)
- CLI: `aws lambda-core get-runtime-alias`
- boto3: `get_runtime_alias` (client `lambda-core`)
- IAM actions: `lambda:GetRuntimeAlias`
- Read-only

Request (`GetRuntimeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `Name` | string | uri | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias to retrieve. |

Response (`GetRuntimeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime alias. |
| `RuntimeVersion` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version the alias points to. |
| `RuntimeVersionArn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version the alias points to. |
| `State` | [RuntimeAliasState](shapes-1.md#runtimealiasstate) | body |  | The current state of the runtime alias. |
| `PendingDeletionAt` | string | body | length 1..64 | Present only when State is PENDING_DELETION. The date and time at which the runtime alias will be permanently deleted. |
| `Description` | string | body | length 0..1024; pattern `^[^\p{C}]*$` | A description of the runtime alias. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | body |  | The compatibility matrix of the runtime version the alias points to. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body |  | The runtime lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required. |
| `Created` | string | body | length 1..64 | The date and time when the runtime alias was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime alias was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetRuntimeAlias`, lines 1888-1918 of the model file, verbatim): Get a runtime alias

```json
          {
            "title": "Get a runtime alias",
            "documentation": "Retrieves an alias, including the version it currently points at and its compatibility matrix.",
            "input": {
              "RuntimeName": "php8",
              "Name": "latest"
            },
            "output": {
              "Name": "latest",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/alias/latest",
              "RuntimeVersion": "v1",
              "RuntimeVersionArn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
              "State": "ACTIVE",
              "Description": "Points at the newest published version",
              "Compatibility": {
                "IntegrationModels": [
                  "RuntimeAPI"
                ],
                "Architectures": [
                  "arm64",
                  "x86_64"
                ],
                "ManagedInstances": "Supported"
              },
              "ReleaseLifecycle": {
                "ReleaseState": "GA"
              },
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-02T09:30:00.000Z"
            }
          }
```

### `GetRuntimeVersion`

- Retrieves the configuration, state, and metadata of a runtime version.
- HTTP: `GET /2026-10-01/runtimes/{RuntimeName}/versions/{Name}` (success 200)
- CLI: `aws lambda-core get-runtime-version`
- boto3: `get_runtime_version` (client `lambda-core`)
- IAM actions: `lambda:GetRuntimeVersion`
- Read-only

Request (`GetRuntimeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `Name` | string | uri | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version to retrieve. |

Response (`GetRuntimeVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version. |
| `ResolvedUri` | string | body |  | The resolved image URI of the runtime version. |
| `State` | [RuntimeVersionState](shapes-1.md#runtimeversionstate) | body |  | The current state of the runtime version. |
| `PendingDeletionAt` | string | body | length 1..64 | Present only when State is PENDING_DELETION. The date and time at which the runtime version will be permanently deleted. |
| `ReleaseNotes` | string | body |  | The release notes associated with the runtime version. |
| `Platforms` | list<[Platform](shapes-1.md#platform)> | body |  | The platforms (architecture and OS combinations) available for the runtime version. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | body |  | The compatibility matrix of the runtime version. |
| `Created` | string | body | length 1..64 | The date and time when the runtime version was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime version was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetRuntimeVersion`, lines 2260-2298 of the model file, verbatim): Get a runtime version

```json
          {
            "title": "Get a runtime version",
            "documentation": "Retrieves a runtime version, including its resolved image URI, per-architecture platforms, and compatibility matrix.",
            "input": {
              "RuntimeName": "php8",
              "Name": "v1"
            },
            "output": {
              "Name": "v1",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
              "ResolvedUri": "123456789012.dkr.ecr.us-west-2.amazonaws.com/php8@sha256:1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b",
              "State": "ACTIVE",
              "ReleaseNotes": "Initial release",
              "Platforms": [
                {
                  "Architecture": "arm64",
                  "Os": "linux",
                  "Digest": "sha256:1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b"
                },
                {
                  "Architecture": "x86_64",
                  "Os": "linux",
                  "Digest": "sha256:2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c"
                }
              ],
              "Compatibility": {
                "IntegrationModels": [
                  "RuntimeAPI"
                ],
                "Architectures": [
                  "arm64",
                  "x86_64"
                ],
                "ManagedInstances": "Supported"
              },
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-01T12:00:00.000Z"
            }
          }
```

### `ListNetworkConnectorVersions`

- Returns a paginated list of the versions of a network connector. Each configuration update creates a new immutable version; this operation lists those versions for the connector you specify. You can optionally filter results by version state. Use the `Marker` parameter from a previous response to retrieve the next page of results.<br>Each item in the response includes the version-qualified ARN, version number, current state, and last modified timestamp for that version. To retrieve the current (latest) configuration of the connector, use `GetNetworkConnector`; to inspect a specific version, call `GetNetworkConnector` with a version-qualified identifier.
- HTTP: `GET /2026-04-04/network-connectors/{Identifier}/versions` (success 200)
- CLI: `aws lambda-core list-network-connector-versions`
- boto3: `list_network_connector_versions` (client `lambda-core`)
- IAM actions: `lambda:ListNetworkConnectorVersions`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `NetworkConnectorVersions`
- Read-only

Request (`ListNetworkConnectorVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | length 1..140 | The identifier of the network connector whose versions you want to list. You can specify the connector ID, name, or full ARN. Specify an unqualified identifier — this operation lists all versions of the connector, not a specific version. |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | query `State` | no |  | Optional filter to return only versions in the specified state (for example, `ACTIVE` or `FAILED`). |
| `Marker` | string | query `Marker` | no |  | The pagination token from a previous `ListNetworkConnectorVersions` response. Use this value to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..100 | The maximum number of versions to return per page. Valid range: 1 to 100. |

Response (`ListNetworkConnectorVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkConnectorVersions` | list<[NetworkConnectorVersionSummary](shapes-1.md#networkconnectorversionsummary)> | body | length 0..100 | A list of connector version summaries for the current page of results. |
| `NextMarker` | string | body |  | The pagination token to include in a subsequent request to retrieve the next page. This value is null when there are no more results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListNetworkConnectors`

- Returns a paginated list of network connectors in your account for the current Region. You can optionally filter results by connector state. Use the `Marker` parameter from a previous response to retrieve the next page of results.<br>Each item in the response includes the connector ARN, name, ID, type, current state, and last modified timestamp. To retrieve full configuration details for a specific connector, use `GetNetworkConnector`.
- HTTP: `GET /2026-04-04/network-connectors` (success 200)
- CLI: `aws lambda-core list-network-connectors`
- boto3: `list_network_connectors` (client `lambda-core`)
- IAM actions: `lambda:ListNetworkConnectors`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, pageSize `MaxItems`, items `NetworkConnectors`
- Read-only

Request (`ListNetworkConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | query `State` | no |  | Optional filter to return only connectors in the specified state (for example, `ACTIVE` or `FAILED`). |
| `Marker` | string | query `Marker` | no |  | The pagination token from a previous `ListNetworkConnectors` response. Use this value to retrieve the next page of results. |
| `MaxItems` | integer | query `MaxItems` | no | range 1..100 | The maximum number of connectors to return per page. Valid range: 1 to 100. |

Response (`ListNetworkConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkConnectors` | list<[NetworkConnectorSummary](shapes-1.md#networkconnectorsummary)> | body | length 0..50 | A list of network connector summaries for the current page of results. |
| `NextMarker` | string | body |  | The pagination token to include in a subsequent request to retrieve the next page. This value is null when there are no more results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListRuntimeAliases`

- Returns a paginated list of aliases for the specified runtime.
- HTTP: `GET /2026-10-01/runtimes/{RuntimeName}/aliases` (success 200)
- CLI: `aws lambda-core list-runtime-aliases`
- boto3: `list_runtime_aliases` (client `lambda-core`)
- IAM actions: `lambda:ListRuntimeAliases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListRuntimeAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime whose aliases to list. |
| `NextToken` | string | query `nextToken` | no |  | The pagination token from a previous response. Use it to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of runtime aliases to return per page. Valid range: 1 to 100. |

Response (`ListRuntimeAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[RuntimeAliasInfo](shapes-1.md#runtimealiasinfo)> | body |  | The list of runtime aliases for the current page of results. |
| `NextToken` | string | body |  | The pagination token to include in a subsequent request to retrieve the next page of results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListRuntimeAliases`, lines 3657-3678 of the model file, verbatim): List runtime aliases

```json
          {
            "title": "List runtime aliases",
            "documentation": "Lists the aliases defined on a runtime.",
            "input": {
              "RuntimeName": "php8",
              "MaxResults": 10
            },
            "output": {
              "Items": [
                {
                  "Name": "latest",
                  "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/alias/latest",
                  "RuntimeVersion": "v1",
                  "RuntimeVersionArn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
                  "State": "ACTIVE",
                  "Description": "Points at the newest published version",
                  "Created": "2026-10-01T12:00:00.000Z",
                  "LastModified": "2026-10-02T09:30:00.000Z"
                }
              ]
            }
          }
```

### `ListRuntimeVersions`

- Returns a paginated list of versions for the specified runtime.
- HTTP: `GET /2026-10-01/runtimes/{RuntimeName}/versions` (success 200)
- CLI: `aws lambda-core list-runtime-versions`
- boto3: `list_runtime_versions` (client `lambda-core`)
- IAM actions: `lambda:ListRuntimeVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListRuntimeVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime whose versions to list. |
| `NextToken` | string | query `nextToken` | no |  | The pagination token from a previous response. Use it to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of runtime versions to return per page. Valid range: 1 to 100. |

Response (`ListRuntimeVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[RuntimeVersionInfo](shapes-1.md#runtimeversioninfo)> | body |  | The list of runtime versions for the current page of results. |
| `NextToken` | string | body |  | The pagination token to include in a subsequent request to retrieve the next page of results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListRuntimeVersions`, lines 3808-3828 of the model file, verbatim): List runtime versions

```json
          {
            "title": "List runtime versions",
            "documentation": "Lists the versions published for a runtime.",
            "input": {
              "RuntimeName": "php8",
              "MaxResults": 10
            },
            "output": {
              "Items": [
                {
                  "Name": "v1",
                  "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
                  "ResolvedUri": "123456789012.dkr.ecr.us-west-2.amazonaws.com/php8@sha256:1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b",
                  "State": "ACTIVE",
                  "ReleaseNotes": "Initial release",
                  "Created": "2026-10-01T12:00:00.000Z",
                  "LastModified": "2026-10-01T12:00:00.000Z"
                }
              ]
            }
          }
```

### `ListRuntimes`

- Returns a paginated list of runtimes in your account for the current Region.
- HTTP: `GET /2026-10-01/runtimes` (success 200)
- CLI: `aws lambda-core list-runtimes`
- boto3: `list_runtimes` (client `lambda-core`)
- IAM actions: `lambda:ListRuntimes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListRuntimesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The pagination token from a previous response. Use it to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of runtimes to return per page. Valid range: 1 to 100. |

Response (`ListRuntimesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The pagination token to include in a subsequent request to retrieve the next page of results. |
| `Items` | list<[RuntimeInfo](shapes-1.md#runtimeinfo)> | body |  | The list of runtimes for the current page of results. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListRuntimes`, lines 3950-3971 of the model file, verbatim): List runtimes

```json
          {
            "title": "List runtimes",
            "documentation": "Lists the runtimes in the account and region.",
            "input": {
              "MaxResults": 10
            },
            "output": {
              "Items": [
                {
                  "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8",
                  "Name": "php8",
                  "Description": "PHP 8 custom runtime",
                  "LicenseInfo": "MIT",
                  "ReleaseLifecycle": {
                    "ReleaseState": "GA"
                  },
                  "Created": "2026-10-01T12:00:00.000Z",
                  "LastModified": "2026-10-02T09:30:00.000Z"
                }
              ]
            }
          }
```

### `RestoreRuntime`

- Cancels a pending scheduled deletion, returning the resource to the ACTIVE state. Scope is determined by the RuntimeName path parameter plus an optional, mutually exclusive RuntimeVersion or RuntimeAlias query parameter: with neither, the runtime itself is restored; with RuntimeVersion, the named runtime version; with RuntimeAlias, the named runtime alias. Restoring a resource that is already ACTIVE is a no-op success. Restore only works while the target is PENDING_DELETION; once the scheduled deletion has begun executing (DELETING) or has completed, the call fails.
- HTTP: `POST /2026-10-01/runtimes/{RuntimeName}/restore` (success 200)
- CLI: `aws lambda-core restore-runtime`
- boto3: `restore_runtime` (client `lambda-core`)
- IAM actions: `lambda:RestoreRuntime`
- Idempotent

Request (`RestoreRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime to restore. When RuntimeVersion or RuntimeAlias is specified, the runtime that owns the runtime version or runtime alias to restore. |
| `RuntimeVersion` | string | query `RuntimeVersion` | no | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | Optional. Restores the named RuntimeVersion under RuntimeName. Mutually exclusive with RuntimeAlias; supplying both is rejected with InvalidParameterValueException. |
| `RuntimeAlias` | string | query `RuntimeAlias` | no | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | Optional. Restores the named RuntimeAlias under RuntimeName. Mutually exclusive with RuntimeVersion; supplying both is rejected with InvalidParameterValueException. |

Response (`RestoreRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuntimeName` | string | body | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `RuntimeVersion` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | Echoed back only when the request supplied a RuntimeVersion qualifier. |
| `RuntimeAlias` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | Echoed back only when the request supplied a RuntimeAlias qualifier. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The fully qualified ARN of the resource that was restored (runtime, version, or alias). |
| `State` | [RuntimeState](shapes-1.md#runtimestate) | body |  | The state of the restored resource, ACTIVE on success. |
| `LastModified` | string | body | length 1..64 | The date and time when the restored resource was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `RestoreRuntime`, lines 5275-5289 of the model file, verbatim): Restore a runtime alias that is scheduled for deletion

```json
          {
            "title": "Restore a runtime alias that is scheduled for deletion",
            "documentation": "Cancels a pending deletion for an alias, returning it to ACTIVE.",
            "input": {
              "RuntimeName": "php8",
              "RuntimeAlias": "release"
            },
            "output": {
              "RuntimeName": "php8",
              "RuntimeAlias": "release",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/alias/release",
              "State": "ACTIVE",
              "LastModified": "2026-10-02T19:40:00.000Z"
            }
          },
```

Example from the model (`smithy.api#examples` of `RestoreRuntime`, lines 5290-5302 of the model file, verbatim): Restore a customer-managed runtime that is scheduled for deletion

```json
          {
            "title": "Restore a customer-managed runtime that is scheduled for deletion",
            "documentation": "Cancels a pending deletion for the runtime, returning it to ACTIVE.",
            "input": {
              "RuntimeName": "php8"
            },
            "output": {
              "RuntimeName": "php8",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8",
              "State": "ACTIVE",
              "LastModified": "2026-10-02T19:41:00.000Z"
            }
          }
```

### `UpdateNetworkConnector`

- Updates the VPC configuration or operator role of an existing network connector. You can modify the subnet IDs, security group IDs, network protocol, or operator role. The connector must be in `ACTIVE` state to accept updates.<br>This operation is asynchronous. The connector remains in `ACTIVE` state during the update — existing workloads that reference this connector are not disrupted. Use `GetNetworkConnector` to monitor the `LastUpdateStatus` field, which transitions through `InProgress` to `Successful` or `Failed`. If the update fails, the `LastUpdateStatusReasonCode` field provides a specific error code for troubleshooting. This operation is idempotent when you provide a `ClientToken`.<br>Each successful configuration change creates a new immutable version. A connector can have a limited number of versions; once that limit is reached, further updates fail with `NetworkConnectorLimitExceededException` until you delete older versions.
- HTTP: `PUT /2026-04-04/network-connectors/{Identifier}` (success 202)
- CLI: `aws lambda-core update-network-connector`
- boto3: `update_network_connector` (client `lambda-core`)
- IAM actions: `lambda:UpdateNetworkConnector`, `iam:PassRole`

Request (`UpdateNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | length 1..140 | The identifier of the network connector to update. You can specify the connector ID, name, or full ARN. |
| `Configuration` | [NetworkConnectorConfiguration](shapes-1.md#networkconnectorconfiguration) | body | no |  | The updated network configuration for the connector. Provide the full `VpcEgressConfiguration` including all subnet IDs and security group IDs — this replaces the existing configuration. |
| `OperatorRole` | string | body | no | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The updated ARN of the IAM role that Lambda assumes to manage ENIs. Use this to change the operator role without recreating the connector. |
| `ClientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier to ensure idempotency of the update request. |

Response (`UpdateNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The Amazon Resource Name (ARN) of the network connector. |
| `Name` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)\|[a-zA-Z0-9_-]{1,64}$` | The name of the network connector. |
| `Id` | string | body | length 1..140 | The unique identifier of the network connector. |
| `VersionArn` | string | body | length 1..140; pattern `^(arn:aws[a-zA-Z-]*:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:network-connector:[a-zA-Z0-9-_]+(:[1-9][0-9]*)?)$` | The qualified ARN of the connector version resulting from this update, including the immutable version suffix. |
| `Version` | long | body | range 1.. | The version number of the connector version resulting from this update. A configuration change creates a new, incremented version; a no-op update returns the current version number. |
| `OperatorRole` | string | body | length 0..10000; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Lambda uses to manage the underlying ENI resources for this connector. |
| `Configuration` | [NetworkConnectorConfiguration](shapes-1.md#networkconnectorconfiguration) | body |  | The network configuration of the connector, including VPC subnets and security groups. |
| `State` | [NetworkConnectorState](shapes-1.md#networkconnectorstate) | body |  | The current state of the network connector. |
| `LastUpdateStatus` | [NetworkConnectorLastUpdateStatus](shapes-1.md#networkconnectorlastupdatestatus) | body |  | The status of this update operation (typically `InProgress` immediately after the call). |
| `LastUpdateStatusReason` | string | body |  | A human-readable explanation of the update status. |
| `LastModified` | timestamp | body |  | The timestamp of this update. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NetworkConnectorLimitExceededException`](shapes-1.md#networkconnectorlimitexceededexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateRuntime`

- Updates the properties of an existing customer-managed runtime, such as its description, license information, or lifecycle information.
- HTTP: `PUT /2026-10-01/runtimes/{RuntimeName}` (success 200)
- CLI: `aws lambda-core update-runtime`
- boto3: `update_runtime` (client `lambda-core`)
- IAM actions: `lambda:UpdateRuntime`
- Idempotent

Request (`UpdateRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime to update. |
| `Description` | string | body | no | length 0..1024 | The updated description of the runtime. |
| `LicenseInfo` | string | body | no | length 0..1024 | The updated license information for the runtime. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body | no |  | The runtime lifecycle for the runtime. Optional. Used to schedule runtime deprecation. Omitting or providing an empty object removes the existing lifecycle. |

Response (`UpdateRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime. |
| `Name` | string | body | length 2..128; pattern `^[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name of the runtime. |
| `Description` | string | body | length 0..1024 | The description of the runtime. |
| `LicenseInfo` | string | body | length 0..1024 | The license information for the runtime. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body |  | The runtime lifecycle for the runtime. Used to schedule runtime deprecation. |
| `Created` | string | body | length 1..64 | The date and time when the runtime was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateRuntime`, lines 6845-6866 of the model file, verbatim): Update a runtime

```json
          {
            "title": "Update a runtime",
            "documentation": "Updates a runtime's description and declares it generally available.",
            "input": {
              "RuntimeName": "php8",
              "Description": "PHP 8 custom runtime (updated)",
              "ReleaseLifecycle": {
                "ReleaseState": "GA"
              }
            },
            "output": {
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8",
              "Name": "php8",
              "Description": "PHP 8 custom runtime (updated)",
              "LicenseInfo": "MIT",
              "ReleaseLifecycle": {
                "ReleaseState": "GA"
              },
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-02T09:30:00.000Z"
            }
          }
```

### `UpdateRuntimeAlias`

- Updates an existing runtime alias to point to a different runtime version or to change its description or lifecycle information.
- HTTP: `PUT /2026-10-01/runtimes/{RuntimeName}/aliases/{Name}` (success 200)
- CLI: `aws lambda-core update-runtime-alias`
- boto3: `update_runtime_alias` (client `lambda-core`)
- IAM actions: `lambda:UpdateRuntimeAlias`
- Idempotent

Request (`UpdateRuntimeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `Name` | string | uri | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias to update. |
| `RuntimeVersion` | string | body | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version the alias should point to. |
| `Description` | string | body | no | length 0..1024; pattern `^[^\p{C}]*$` | A description of the runtime alias. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body | no |  | The lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required. Omitting or providing an empty object removes the existing lifecycle override. |

Response (`UpdateRuntimeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuntimeName` | string | body | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name of the runtime. |
| `Name` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime alias. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime alias. |
| `RuntimeVersion` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version the alias points to. |
| `RuntimeVersionArn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version the alias points to. |
| `State` | [RuntimeAliasState](shapes-1.md#runtimealiasstate) | body |  | The current state of the runtime alias. |
| `Description` | string | body | length 0..1024; pattern `^[^\p{C}]*$` | A description of the runtime alias. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | body |  | The compatibility matrix of the runtime version the alias points to. |
| `ReleaseLifecycle` | [RuntimeReleaseLifecycle](shapes-1.md#runtimereleaselifecycle) | body |  | The runtime lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required. |
| `Created` | string | body | length 1..64 | The date and time when the runtime alias was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime alias was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateRuntimeAlias`, lines 6916-6935 of the model file, verbatim): Update a runtime alias

```json
          {
            "title": "Update a runtime alias",
            "documentation": "Repoints an alias at a different runtime version.",
            "input": {
              "RuntimeName": "php8",
              "Name": "latest",
              "RuntimeVersion": "v2"
            },
            "output": {
              "RuntimeName": "php8",
              "Name": "latest",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/alias/latest",
              "RuntimeVersion": "v2",
              "RuntimeVersionArn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v2",
              "State": "UPDATING",
              "Description": "Points at the newest published version",
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-03T08:15:00.000Z"
            }
          }
```

### `UpdateRuntimeVersion`

- Updates the runtime version release notes. The runtime version must be in the ACTIVE state. The runtime version image is immutable. To change the runtime contents, create a new runtime version.
- HTTP: `PATCH /2026-10-01/runtimes/{RuntimeName}/versions/{Name}` (success 200)
- CLI: `aws lambda-core update-runtime-version`
- boto3: `update_runtime_version` (client `lambda-core`)
- IAM actions: `lambda:UpdateRuntimeVersion`
- Idempotent

Request (`UpdateRuntimeVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuntimeName` | string | uri | yes | length 2..2048; pattern `^(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]$` | The name or ARN of the runtime. |
| `Name` | string | uri | yes | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version to update. |
| `ReleaseNotes` | string | body | yes |  | The release notes to associate with the runtime version. |

Response (`UpdateRuntimeVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..128; pattern `^[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?$` | The name of the runtime version. |
| `Arn` | string | body | length 48..2048; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9](/(version\|alias)/[^/]{1,128})?$` | The Amazon Resource Name (ARN) of the runtime version. |
| `ResolvedUri` | string | body |  | The resolved image URI of the runtime version. |
| `State` | [RuntimeVersionState](shapes-1.md#runtimeversionstate) | body |  | The current state of the runtime version. |
| `ReleaseNotes` | string | body |  | The release notes associated with the runtime version. |
| `Platforms` | list<[Platform](shapes-1.md#platform)> | body |  | The platforms (architecture and OS combinations) available for the runtime version. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | body |  | The compatibility matrix of the runtime version. |
| `Created` | string | body | length 1..64 | The date and time when the runtime version was created. |
| `LastModified` | string | body | length 1..64 | The date and time when the runtime version was last modified. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateRuntimeVersion`, lines 7291-7308 of the model file, verbatim): Update a runtime version's release notes

```json
          {
            "title": "Update a runtime version's release notes",
            "documentation": "Updates the release notes of an ACTIVE runtime version.",
            "input": {
              "RuntimeName": "php8",
              "Name": "v1",
              "ReleaseNotes": "Patched OpenSSL to 3.0.14"
            },
            "output": {
              "Name": "v1",
              "Arn": "arn:aws:lambda:us-west-2:123456789012:runtime/php8/version/v1",
              "ResolvedUri": "123456789012.dkr.ecr.us-west-2.amazonaws.com/php8@sha256:1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b",
              "State": "ACTIVE",
              "ReleaseNotes": "Patched OpenSSL to 3.0.14",
              "Created": "2026-10-01T12:00:00.000Z",
              "LastModified": "2026-10-03T08:15:00.000Z"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `CreateRuntime`: the model description of `ReleaseLifecycle` says "The runtime lifecycle for the runtime (optional). Use this to schedule runtime deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `CreateRuntime`: the model description of `ReleaseLifecycle` says "The runtime lifecycle for the runtime. Used to schedule runtime deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `GetRuntime`: the model description of `ReleaseLifecycle` says "The runtime lifecycle for the runtime. Used to schedule runtime deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `UpdateRuntime`: the model description of `ReleaseLifecycle` says "The runtime lifecycle for the runtime. Optional. Used to schedule runtime deprecation. Omitting or providing an empty object removes the existing lifecycle." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `UpdateRuntime`: the model description of `ReleaseLifecycle` says "The runtime lifecycle for the runtime. Used to schedule runtime deprecation." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lambda-core/2026-04-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-core/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
