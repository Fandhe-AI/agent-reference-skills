---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json
---

# Lambda MicroVMs operations (lambda-microvms)

## Signature / Usage

Operations of `lambda-microvms` (sdkId `Lambda Microvms`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateMicrovmAuthToken`, built from the `smithy.api#http` trait; no values or body.

```http
POST /2025-09-09/microvms/{microvmIdentifier}/auth-token HTTP/1.1
```

## Options / Props

### `CreateMicrovmAuthToken`

- Creates an authentication token for accessing a running MicroVM. The token grants access to the specified ports on the MicroVM endpoint.
- HTTP: `POST /2025-09-09/microvms/{microvmIdentifier}/auth-token` (success 200)
- CLI: `aws lambda-microvms create-microvm-auth-token`
- boto3: `create_microvm_auth_token` (client `lambda-microvms`)
- IAM actions: `lambda:CreateMicrovmAuthToken`

Request (`CreateMicrovmAuthTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `microvmIdentifier` | string | uri | yes | length 1..256 | The ID of the MicroVM to create an authentication token for. |
| `expirationInMinutes` | integer | body | yes | range 1.. | The duration in minutes before the authentication token expires. Maximum: 60 minutes. |
| `allowedPorts` | list<[PortSpecification](shapes-1.md#portspecification)> | body | yes | length 1.. | The list of port specifications that the authentication token grants access to on the MicroVM. |

Response (`CreateMicrovmAuthTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authToken` | map<string, string> | body | length 1..10 | A map containing the authentication token. Use the value at key "X-aws-proxy-auth" as the header value when connecting to the MicroVM endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMicrovmImage`

- Creates a MicroVM image from the specified code artifact and base image. The build is asynchronous — the image transitions from CREATING to CREATED on success, or CREATE_FAILED on failure. Use GetMicrovmImage to poll for completion.
- HTTP: `POST /2025-09-09/microvm-images` (success 201)
- CLI: `aws lambda-microvms create-microvm-image`
- boto3: `create_microvm_image` (client `lambda-microvms`)
- IAM actions: `lambda:CreateMicrovmImage`, `lambda:PassNetworkConnector`, `lambda:TagResource`, `iam:PassRole`

Request (`CreateMicrovmImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `baseImageArn` | string | body | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the Lambda-managed base MicroVM image to build upon. Use ListManagedMicrovmImages to discover available base images. |
| `baseImageVersion` | string | body | no | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image to use. |
| `buildRoleArn` | string | body | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role assumed during the image build process. This role must have permissions to access the code artifact and any required resources. |
| `description` | string | body | no |  | A description of the MicroVM image. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | body | yes |  | The code artifact containing the application code and metadata for the MicroVM image. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | The logging configuration for build-time and runtime logs. Specify {"cloudWatch": {"logGroup": "..."}} to stream logs to a custom CloudWatch log group, or {"disabled": {}} to turn off logging. |
| `egressNetworkConnectors` | list<string> | body | no | length ..1; length ..10 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body | no |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | body | no | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | body | no |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | body | no |  |  |
| `environmentVariables` | map<string, string> | body | no | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | body | no | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. You must have permission to use the key. Specify the key in one of the following formats:<br>- Key ARN<br>- Alias ARN<br>If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the MicroVM image. Must be unique within the AWS account. |
| `tags` | map<string, string> | body | no |  | A set of key-value pairs that you can attach to the resource. Use tags to categorize resources for cost allocation, access control (ABAC), and organization. |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token, the operation returns the successful response without performing any further actions. |

Response (`CreateMicrovmImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the created MicroVM image. |
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the MicroVM image. |
| `state` | [MicrovmImageState](shapes-1.md#microvmimagestate) | body |  | The current state of the MicroVM image. |
| `latestActiveImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The latest active version of the MicroVM image. |
| `latestFailedImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The latest failed version of the MicroVM image, if any. |
| `createdAt` | timestamp | body |  | The timestamp when the MicroVM image was created. |
| `baseImageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the base MicroVM image. |
| `baseImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image. |
| `buildRoleArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM build role. |
| `description` | string | body |  | The description of the MicroVM image. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | body |  | The code artifact containing the application code and metadata for the MicroVM image. |
| `logging` | [Logging](shapes-1.md#logging) | body |  | The logging configuration for build-time and runtime logs. Specify {"cloudWatch": {"logGroup": "..."}} to stream logs to a custom CloudWatch log group, or {"disabled": {}} to turn off logging. |
| `egressNetworkConnectors` | list<string> | body | length ..1; length ..10 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | body | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | body |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | body |  |  |
| `environmentVariables` | map<string, string> | body | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | body | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `tags` | map<string, string> | body |  | A set of key-value pairs that you can attach to the resource. Use tags to categorize resources for cost allocation, access control (ABAC), and organization. |
| `updatedAt` | timestamp | body |  | The timestamp when the MicroVM image was last updated. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMicrovmShellAuthToken`

- Creates a shell authentication token for interactive shell access to a running MicroVM. The MicroVM must have been run with the SHELL_INGRESS network connector attached.
- HTTP: `POST /2025-09-09/microvms/{microvmIdentifier}/shell-auth-token` (success 200)
- CLI: `aws lambda-microvms create-microvm-shell-auth-token`
- boto3: `create_microvm_shell_auth_token` (client `lambda-microvms`)
- IAM actions: `lambda:CreateMicrovmShellAuthToken`

Request (`CreateMicrovmShellAuthTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `microvmIdentifier` | string | uri | yes | length 1..256 | The ID of the MicroVM to create a shell authentication token for. |
| `expirationInMinutes` | integer | body | yes | range 1.. | The duration in minutes before the shell authentication token expires. |

Response (`CreateMicrovmShellAuthTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authToken` | map<string, string> | body | length 1..10 | The generated shell authentication token key-value pairs for accessing the MicroVM. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMicrovmImage`

- Deletes a MicroVM image. This operation is idempotent; deleting an image that has already been deleted succeeds without error.
- HTTP: `DELETE /2025-09-09/microvm-images/{imageIdentifier}` (success 200)
- CLI: `aws lambda-microvms delete-microvm-image`
- boto3: `delete_microvm_image` (client `lambda-microvms`)
- IAM actions: `lambda:DeleteMicrovmImage`
- Idempotent

Request (`DeleteMicrovmImageInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image to delete. |

Response (`DeleteMicrovmImageOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `imageIdentifier` | string | body | length 1..256 | The identifier of the deleted MicroVM image. |
| `state` | [MicrovmImageState](shapes-1.md#microvmimagestate) | body |  | The current state of the MicroVM image after deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMicrovmImageVersion`

- Deletes a specific version of a MicroVM image. This operation is idempotent; deleting a version that has already been deleted succeeds without error.
- HTTP: `DELETE /2025-09-09/microvm-images/{imageIdentifier}/versions/{imageVersion}` (success 200)
- CLI: `aws lambda-microvms delete-microvm-image-version`
- boto3: `delete_microvm_image_version` (client `lambda-microvms`)
- IAM actions: `lambda:DeleteMicrovmImageVersion`
- Idempotent

Request (`DeleteMicrovmImageVersionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image. |
| `imageVersion` | string | uri | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image to delete. |

Response (`DeleteMicrovmImageVersionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `imageIdentifier` | string | body | length 1..256 | The identifier of the MicroVM image. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version that was deleted. |
| `state` | [MicrovmImageVersionState](shapes-1.md#microvmimageversionstate) | body |  | The current state of the MicroVM image version after deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMicrovm`

- Retrieves the details of a specific MicroVM, including its state, endpoint, image information, and configuration. The state field is eventually consistent — determine readiness by connecting to the endpoint.
- HTTP: `GET /2025-09-09/microvms/{microvmIdentifier}` (success 200)
- CLI: `aws lambda-microvms get-microvm`
- boto3: `get_microvm` (client `lambda-microvms`)
- IAM actions: `lambda:GetMicrovm`
- Read-only

Request (`GetMicrovmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `microvmIdentifier` | string | uri | yes | length 1..256 | The ID of the MicroVM to retrieve. |

Response (`GetMicrovmResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `microvmId` | string | body | length 1..256 | The unique identifier of the MicroVM. |
| `state` | [MicrovmState](shapes-1.md#microvmstate) | body |  | The current lifecycle state of the MicroVM. |
| `endpoint` | string | body | length 1..2048 | The HTTPS endpoint URL for communicating with the MicroVM. Include a valid authentication token in the X-aws-proxy-auth header when sending requests. |
| `imageArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9-]+:lambda:[a-z0-9-]*:[a-z0-9]*:microvm-image:.+$` | The ARN of the MicroVM image used to run this MicroVM. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image used to run this MicroVM. |
| `executionRoleArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM execution role assumed by the MicroVM. |
| `idlePolicy` | [IdlePolicy](shapes-1.md#idlepolicy) | body |  | The idle policy configuration of the MicroVM, controlling auto-suspend and auto-resume behavior. |
| `maximumDurationInSeconds` | integer | body |  | The maximum duration in seconds that the MicroVM can exist before being terminated by the platform. |
| `startedAt` | timestamp | body |  | The timestamp when the MicroVM first started. |
| `terminatedAt` | timestamp | body |  | The timestamp when the MicroVM terminated. |
| `stateReason` | string | body | length 1..2048; pattern `^[^\s]+$` | The reason for why the MicroVM is in the current state. |
| `kmsKeyIdentifier` | string | body | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts your MicroVM configuration at rest. If you don't specify a key, your MicroVM uses an Amazon Web Services owned key. |
| `ingressNetworkConnectors` | list<string> | body | length ..10 | The list of ingress network connectors configured for the MicroVM. |
| `egressNetworkConnectors` | list<string> | body | length ..10 | The list of egress network connectors available to the MicroVM at runtime. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMicrovmImage`

- Retrieves the details of a MicroVM image, including its state, versions, and configuration.
- HTTP: `GET /2025-09-09/microvm-images/{imageIdentifier}` (success 200)
- CLI: `aws lambda-microvms get-microvm-image`
- boto3: `get_microvm_image` (client `lambda-microvms`)
- IAM actions: `lambda:GetMicrovmImage`
- Read-only

Request (`GetMicrovmImageInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image to retrieve. |

Response (`GetMicrovmImageOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the MicroVM image. |
| `state` | [MicrovmImageState](shapes-1.md#microvmimagestate) | body |  | The current state of the MicroVM image. |
| `latestActiveImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The latest active version of the MicroVM image. |
| `latestFailedImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The latest failed version of the MicroVM image, if any. |
| `createdAt` | timestamp | body |  | The timestamp when the MicroVM image was created. |
| `tags` | map<string, string> | body |  | A set of key-value pairs that you can attach to the resource. Use tags to categorize resources for cost allocation, access control (ABAC), and organization. |
| `updatedAt` | timestamp | body |  | The timestamp when the MicroVM image was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMicrovmImageBuild`

- Retrieves the details of a specific MicroVM image build, including its state, target architecture, and snapshot information.
- HTTP: `GET /2025-09-09/microvm-images/{imageIdentifier}/versions/{imageVersion}/builds/{buildId}` (success 200)
- CLI: `aws lambda-microvms get-microvm-image-build`
- boto3: `get_microvm_image_build` (client `lambda-microvms`)
- IAM actions: `lambda:GetMicrovmImageBuild`
- Read-only

Request (`GetMicrovmImageBuildInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image. |
| `imageVersion` | string | uri | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |
| `buildId` | string | uri | yes | length 1..2048; pattern `^[^\s]+$` | The unique identifier of the build to retrieve. |

Response (`GetMicrovmImageBuildOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |
| `buildId` | string | body | length 1..2048; pattern `^[^\s]+$` | The build request ID. |
| `buildState` | [BuildState](shapes-1.md#buildstate) | body |  | The current state of the build. |
| `architecture` | [Architecture](shapes-1.md#architecture) | body |  | The target CPU architecture for the build. Supported value: ARM_64. |
| `chipset` | [Chipset](shapes-1.md#chipset) | body |  | The target chipset for the build. |
| `chipsetGeneration` | string | body | length 1..2048; pattern `^[^\s]+$` | The target chipset generation for the build. |
| `stateReason` | string | body |  | The reason for the build state, if applicable. |
| `createdAt` | timestamp | body |  | The timestamp when the build was created. |
| `snapshotBuild` | [SnapshotBuild](shapes-1.md#snapshotbuild) | body |  | The snapshot build details, including memory and disk snapshot sizes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMicrovmImageVersion`

- Retrieves the details of a specific version of a MicroVM image, including its configuration, state, and build information.
- HTTP: `GET /2025-09-09/microvm-images/{imageIdentifier}/versions/{imageVersion}` (success 200)
- CLI: `aws lambda-microvms get-microvm-image-version`
- boto3: `get_microvm_image_version` (client `lambda-microvms`)
- IAM actions: `lambda:GetMicrovmImageVersion`
- Read-only

Request (`GetMicrovmImageVersionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image. |
| `imageVersion` | string | uri | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image to retrieve. |

Response (`GetMicrovmImageVersionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `baseImageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the base MicroVM image used. |
| `baseImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image. |
| `buildRoleArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM build role. |
| `description` | string | body |  | The description of the version. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | body |  | The code artifact for this version. |
| `logging` | [Logging](shapes-1.md#logging) | body |  | The logging configuration for this version. |
| `egressNetworkConnectors` | list<string> | body | length ..1; length ..10 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | body | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | body |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | body |  |  |
| `environmentVariables` | map<string, string> | body | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | body | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `imageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |
| `state` | [MicrovmImageVersionState](shapes-1.md#microvmimageversionstate) | body |  | The current state of the version. |
| `status` | [MicrovmImageVersionStatus](shapes-1.md#microvmimageversionstatus) | body |  | The availability status of the version: ACTIVE (can be used by RunMicrovm) or INACTIVE (blocked from launching new MicroVMs). |
| `createdAt` | timestamp | body |  | The timestamp when the version was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the version was last updated. |
| `stateReason` | string | body |  | The reason for the current state. For example, one or more builds failed. |
| `tags` | map<string, string> | body |  | Key-value pairs associated with the version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedMicrovmImageVersions`

- Lists versions of a managed MicroVM image. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2025-09-09/managed-microvm-images/{imageIdentifier}/versions` (success 200)
- CLI: `aws lambda-microvms list-managed-microvm-image-versions`
- boto3: `list_managed_microvm_image_versions` (client `lambda-microvms`)
- IAM actions: `lambda:ListManagedMicrovmImageVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListManagedMicrovmImageVersionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call. Use this token to retrieve the next page of results. |
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the managed MicroVM image to list versions for. |

Response (`ListManagedMicrovmImageVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |
| `items` | list<[ManagedMicrovmImageVersion](shapes-1.md#managedmicrovmimageversion)> | body |  | The list of managed MicroVM image versions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedMicrovmImages`

- Lists AWS managed MicroVM images available for use as base images. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2025-09-09/managed-microvm-images` (success 200)
- CLI: `aws lambda-microvms list-managed-microvm-images`
- boto3: `list_managed_microvm_images` (client `lambda-microvms`)
- IAM actions: `lambda:ListManagedMicrovmImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListManagedMicrovmImagesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call. Use this token to retrieve the next page of results. |

Response (`ListManagedMicrovmImagesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |
| `items` | list<[ManagedMicrovmImageSummary](shapes-1.md#managedmicrovmimagesummary)> | body |  | The list of managed MicroVM images. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMicrovmImageBuilds`

- Lists builds for a MicroVM image version with optional filtering by architecture and chipset. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2025-09-09/microvm-images/{imageIdentifier}/versions/{imageVersion}/builds` (success 200)
- CLI: `aws lambda-microvms list-microvm-image-builds`
- boto3: `list_microvm_image_builds` (client `lambda-microvms`)
- IAM actions: `lambda:ListMicrovmImageBuilds`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListMicrovmImageBuildsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call. Use this token to retrieve the next page of results. |
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image. |
| `imageVersion` | string | uri | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image to list builds for. |
| `architecture` | [Architecture](shapes-1.md#architecture) | query `architecture` | no |  | Filters builds by target CPU architecture. |
| `chipset` | [Chipset](shapes-1.md#chipset) | query `chipset` | no |  | Filters builds by target chipset. |
| `chipsetGeneration` | string | query `chipsetGeneration` | no | length 1..2048; pattern `^[^\s]+$` | Filters builds by target chipset generation. |

Response (`ListMicrovmImageBuildsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |
| `items` | list<[MicrovmImageBuildSummary](shapes-1.md#microvmimagebuildsummary)> | body |  | The list of MicroVM image builds. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMicrovmImageVersions`

- Lists versions of a MicroVM image. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2025-09-09/microvm-images/{imageIdentifier}/versions` (success 200)
- CLI: `aws lambda-microvms list-microvm-image-versions`
- boto3: `list_microvm_image_versions` (client `lambda-microvms`)
- IAM actions: `lambda:ListMicrovmImageVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListMicrovmImageVersionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call. Use this token to retrieve the next page of results. |
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image to list versions for. |

Response (`ListMicrovmImageVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |
| `items` | list<[MicrovmImageVersionSummary](shapes-1.md#microvmimageversionsummary)> | body |  | The list of MicroVM image versions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMicrovmImages`

- Lists MicroVM images in the account with optional name filtering. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2025-09-09/microvm-images` (success 200)
- CLI: `aws lambda-microvms list-microvm-images`
- boto3: `list_microvm_images` (client `lambda-microvms`)
- IAM actions: `lambda:ListMicrovmImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListMicrovmImagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call. Use this token to retrieve the next page of results. |
| `nameFilter` | string | query `nameFilter` | no | length 1..2048; pattern `^[^\s]+$` | Filters images whose name contains the specified string. |

Response (`ListMicrovmImagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |
| `items` | list<[MicrovmImageSummary](shapes-1.md#microvmimagesummary)> | body |  | The list of MicroVM images. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMicrovms`

- Lists MicroVMs in the account with optional filtering by image and version. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2025-09-09/microvms` (success 200)
- CLI: `aws lambda-microvms list-microvms`
- boto3: `list_microvms` (client `lambda-microvms`)
- IAM actions: `lambda:ListMicrovms`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListMicrovmsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call. Use this token to retrieve the next page of results. |
| `imageIdentifier` | string | query `imageIdentifier` | no | length 1..256 | Optional filter to list only MicroVMs running the specified image. |
| `imageVersion` | string | query `imageVersion` | no |  | Optional filter to list only MicroVMs running the specified image version. |

Response (`ListMicrovmsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |
| `items` | list<[MicrovmItem](shapes-1.md#microvmitem)> | body |  | The list of MicroVMs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTags`

- Lists the tags associated with a Lambda MicroVM resource.
- HTTP: `GET /2017-03-31/tags/{Resource}` (success 200)
- CLI: `aws lambda-microvms list-tags`
- boto3: `list_tags` (client `lambda-microvms`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | uri | yes | length 1..10000; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?\|layer:([a-zA-Z0-9-_]+)\|code-signing-config:csc-[a-z0-9]{17}\|event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|(capacity-provider\|network-connector\|microvm-image):[a-zA-Z0-9-_]+)$` | The ARN of the resource to list tags for. |

Response (`ListTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The key-value pairs of tags associated with the resource. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ResumeMicrovm`

- Resumes a suspended MicroVM, restoring it to RUNNING state with all state intact. The MicroVM must be in SUSPENDED state.
- HTTP: `POST /2025-09-09/microvms/{microvmIdentifier}/resume` (success 200)
- CLI: `aws lambda-microvms resume-microvm`
- boto3: `resume_microvm` (client `lambda-microvms`)
- IAM actions: `lambda:ResumeMicrovm`
- Idempotent

Request (`ResumeMicrovmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `microvmIdentifier` | string | uri | yes | length 1..256 | The ID of the MicroVM to resume. |

Response (`ResumeMicrovmResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RunMicrovm`

- Runs a new MicroVM from the specified image. The MicroVM starts in PENDING state and transitions to RUNNING once provisioning completes. To connect, generate an authentication token using CreateMicrovmAuthToken.
- HTTP: `POST /2025-09-09/microvms` (success 200)
- CLI: `aws lambda-microvms run-microvm`
- boto3: `run_microvm` (client `lambda-microvms`)
- IAM actions: `lambda:PassNetworkConnector`, `lambda:RunMicrovm`, `iam:PassRole`

Request (`RunMicrovmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ingressNetworkConnectors` | list<string> | body | no | length ..10 | The list of ingress network connectors to configure for the MicroVM. |
| `egressNetworkConnectors` | list<string> | body | no | length ..10 | The list of egress network connectors available to the MicroVM at runtime. |
| `imageIdentifier` | string | body | yes | length 1..256 | The identifier (ARN or ID) of the MicroVM image to run. |
| `imageVersion` | string | body | no | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image to run. |
| `executionRoleArn` | string | body | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role to be assumed by the MicroVM during execution. |
| `idlePolicy` | [IdlePolicy](shapes-1.md#idlepolicy) | body | no |  | Configuration to control auto-suspend and auto-resume behavior. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | The logging configuration for this MicroVM instance. Specify {"cloudWatch": {"logGroup": "..."}} to stream application logs to a custom CloudWatch log group, or {"disabled": {}} to turn off logging. |
| `kmsKeyIdentifier` | string | body | no | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts your MicroVM configuration at rest. To use this operation, you must have permission to use the key. Specify the key ARN or the alias ARN.<br>If you don't specify a key, your MicroVM uses an Amazon Web Services owned key. |
| `runHookPayload` | string | body | no | length ..4096; sensitive | Per-MicroVM initialization data delivered as the request body of the /run lifecycle hook. Use to pass tenant-specific configuration such as session IDs or secret references. Maximum: 16,384 bytes. |
| `maximumDurationInSeconds` | integer | body | no | range 1..28800 | The maximum duration in seconds that the MicroVM can exist before being terminated by the platform. Valid range: 1–28,800 (8 hours). |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier you provide to ensure the idempotency of the request. |

Response (`RunMicrovmResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `microvmId` | string | body | length 1..256 | The unique identifier of the MicroVM. |
| `state` | [MicrovmState](shapes-1.md#microvmstate) | body |  | The current lifecycle state of the MicroVM. |
| `endpoint` | string | body | length 1..2048 | The HTTPS endpoint URL for communicating with the MicroVM. Include a valid authentication token in the X-aws-proxy-auth header when sending requests. |
| `imageArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9-]+:lambda:[a-z0-9-]*:[a-z0-9]*:microvm-image:.+$` | The ARN of the MicroVM image used to run this MicroVM. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image used to run this MicroVM. |
| `executionRoleArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM execution role assumed by the MicroVM. |
| `idlePolicy` | [IdlePolicy](shapes-1.md#idlepolicy) | body |  | The idle policy configuration of the MicroVM. |
| `maximumDurationInSeconds` | integer | body |  | The maximum duration in seconds that the MicroVM can exist. |
| `startedAt` | timestamp | body |  | The timestamp when the MicroVM first started. |
| `terminatedAt` | timestamp | body |  | The timestamp when the MicroVM terminated. |
| `stateReason` | string | body | length 1..2048; pattern `^[^\s]+$` | The reason for why the MicroVM is in the current state. |
| `kmsKeyIdentifier` | string | body | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts your MicroVM configuration at rest. If you don't specify a key, your MicroVM uses an Amazon Web Services owned key. |
| `ingressNetworkConnectors` | list<string> | body | length ..10 | The list of ingress network connectors configured for the MicroVM. |
| `egressNetworkConnectors` | list<string> | body | length ..10 | The list of egress network connectors available to the MicroVM at runtime. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SuspendMicrovm`

- Suspends a running MicroVM, preserving its full memory and disk state. The MicroVM transitions through SUSPENDING to SUSPENDED. To restore, call ResumeMicrovm or send traffic to the endpoint if autoResumeEnabled is true.
- HTTP: `POST /2025-09-09/microvms/{microvmIdentifier}/suspend` (success 200)
- CLI: `aws lambda-microvms suspend-microvm`
- boto3: `suspend_microvm` (client `lambda-microvms`)
- IAM actions: `lambda:SuspendMicrovm`
- Idempotent

Request (`SuspendMicrovmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `microvmIdentifier` | string | uri | yes | length 1..256 | The ID of the MicroVM to suspend. |

Response (`SuspendMicrovmResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags to a Lambda MicroVM resource.
- HTTP: `POST /2017-03-31/tags/{Resource}` (success 204)
- CLI: `aws lambda-microvms tag-resource`
- boto3: `tag_resource` (client `lambda-microvms`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | uri | yes | length 1..10000; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?\|layer:([a-zA-Z0-9-_]+)\|code-signing-config:csc-[a-z0-9]{17}\|event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|(capacity-provider\|network-connector\|microvm-image):[a-zA-Z0-9-_]+)$` | The ARN of the resource to tag. |
| `Tags` | map<string, string> | body | yes |  | The key-value pairs of tags to add to the resource. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TerminateMicrovm`

- Terminates a MicroVM. This operation is idempotent; terminating a MicroVM that has already been terminated succeeds without error.
- HTTP: `DELETE /2025-09-09/microvms/{microvmIdentifier}` (success 200)
- CLI: `aws lambda-microvms terminate-microvm`
- boto3: `terminate_microvm` (client `lambda-microvms`)
- IAM actions: `lambda:TerminateMicrovm`
- Idempotent

Request (`TerminateMicrovmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `microvmIdentifier` | string | uri | yes | length 1..256 | The ID of the MicroVM to terminate. |

Response (`TerminateMicrovmResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a Lambda MicroVM resource.
- HTTP: `DELETE /2017-03-31/tags/{Resource}` (success 204)
- CLI: `aws lambda-microvms untag-resource`
- boto3: `untag_resource` (client `lambda-microvms`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | uri | yes | length 1..10000; pattern `^arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:(function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?\|layer:([a-zA-Z0-9-_]+)\|code-signing-config:csc-[a-z0-9]{17}\|event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|(capacity-provider\|network-connector\|microvm-image):[a-zA-Z0-9-_]+)$` | The ARN of the resource to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The list of tag keys to remove from the resource. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateMicrovmImage`

- Updates the configuration of a MicroVM image and triggers a new version build. This operation uses PUT semantics — all required fields (codeArtifact, baseImageArn, buildRoleArn) must be provided with every request.
- HTTP: `PUT /2025-09-09/microvm-images/{imageIdentifier}` (success 200)
- CLI: `aws lambda-microvms update-microvm-image`
- boto3: `update_microvm_image` (client `lambda-microvms`)
- IAM actions: `lambda:PassNetworkConnector`, `lambda:UpdateMicrovmImage`, `iam:PassRole`
- Idempotent

Request (`UpdateMicrovmImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `baseImageArn` | string | body | yes | length 1..2048; pattern `^[^\s]+$` | The ARN of the base MicroVM image. |
| `baseImageVersion` | string | body | no | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image to use. |
| `buildRoleArn` | string | body | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM build role. |
| `description` | string | body | no |  | The description of the MicroVM image. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | body | yes |  | The code artifact containing the application code and metadata for the MicroVM image. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | The logging configuration for build-time and runtime logs. Specify {"cloudWatch": {"logGroup": "..."}} to stream logs to a custom CloudWatch log group, or {"disabled": {}} to turn off logging. |
| `egressNetworkConnectors` | list<string> | body | no | length ..1; length ..10 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body | no |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | body | no | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | body | no |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | body | no |  |  |
| `environmentVariables` | map<string, string> | body | no | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | body | no | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. You must have permission to use the key. Specify the key in one of the following formats:<br>- Key ARN<br>- Alias ARN<br>If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image to update. |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier you provide to ensure the idempotency of the request. |

Response (`UpdateMicrovmImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `imageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the MicroVM image. |
| `state` | [MicrovmImageState](shapes-1.md#microvmimagestate) | body |  | The current state of the MicroVM image. |
| `latestActiveImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The latest active version of the MicroVM image. |
| `latestFailedImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The latest failed version of the MicroVM image, if any. |
| `createdAt` | timestamp | body |  | The timestamp when the MicroVM image was created. |
| `baseImageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the base MicroVM image. |
| `baseImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image. |
| `buildRoleArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM build role. |
| `description` | string | body |  | The description of the MicroVM image. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | body |  | The code artifact containing the application code and metadata for the MicroVM image. |
| `logging` | [Logging](shapes-1.md#logging) | body |  | The logging configuration for build-time and runtime logs. Specify {"cloudWatch": {"logGroup": "..."}} to stream logs to a custom CloudWatch log group, or {"disabled": {}} to turn off logging. |
| `egressNetworkConnectors` | list<string> | body | length ..1; length ..10 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | body | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | body |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | body |  |  |
| `environmentVariables` | map<string, string> | body | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | body | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `updatedAt` | timestamp | body |  | The timestamp when the MicroVM image was last updated. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateMicrovmImageVersion`

- Updates the status of a specific MicroVM image version.
- HTTP: `PATCH /2025-09-09/microvm-images/{imageIdentifier}/versions/{imageVersion}` (success 200)
- CLI: `aws lambda-microvms update-microvm-image-version`
- boto3: `update_microvm_image_version` (client `lambda-microvms`)
- IAM actions: `lambda:UpdateMicrovmImageVersion`

Request (`UpdateMicrovmImageVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageIdentifier` | string | uri | yes | length 1..256 | The unique identifier (ARN or ID) of the MicroVM image. |
| `imageVersion` | string | uri | yes | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image to update. |
| `status` | [MicrovmImageVersionStatus](shapes-1.md#microvmimageversionstatus) | body | yes |  | The new status to set for the MicroVM image version. |

Response (`UpdateMicrovmImageVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `baseImageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the base MicroVM image used. |
| `baseImageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The specific version of the base MicroVM image. |
| `buildRoleArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM build role. |
| `description` | string | body |  | The description of the version. |
| `codeArtifact` | [CodeArtifact](shapes-1.md#codeartifact) | body |  | The code artifact for this version. |
| `logging` | [Logging](shapes-1.md#logging) | body |  | The logging configuration for this version. |
| `egressNetworkConnectors` | list<string> | body | length ..1; length ..10 | The list of egress network connectors available to the MicroVM at image build time. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body |  | The list of supported CPU configurations for the MicroVM. |
| `resources` | list<[Resources](shapes-1.md#resources)> | body | length ..1 | The resource requirements for the MicroVM. |
| `additionalOsCapabilities` | list<[Capability](shapes-1.md#capability)> | body |  | Additional OS capabilities granted to the MicroVM runtime environment. |
| `hooks` | [Hooks](shapes-1.md#hooks) | body |  |  |
| `environmentVariables` | map<string, string> | body | length ..100 | Environment variables set in the MicroVM runtime environment. |
| `kmsKeyIdentifier` | string | body | length 1..2048; pattern `^(arn:aws[a-z-]*:kms:[a-z0-9-]+:[0-9]{12}:(key\|alias)/[a-zA-Z0-9:/_-]+\|alias/[a-zA-Z0-9:/_-]+\|[a-zA-Z0-9-]+)$` | The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key. |
| `imageArn` | string | body | length 1..2048; pattern `^[^\s]+$` | The ARN of the MicroVM image. |
| `imageVersion` | string | body | length 1..2048; pattern `^[^\s]+$` | The version of the MicroVM image. |
| `state` | [MicrovmImageVersionState](shapes-1.md#microvmimageversionstate) | body |  | The current state of the version. |
| `status` | [MicrovmImageVersionStatus](shapes-1.md#microvmimageversionstatus) | body |  | The availability status of the version: ACTIVE (can be used by RunMicrovm) or INACTIVE (blocked from launching new MicroVMs). |
| `createdAt` | timestamp | body |  | The timestamp when the version was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the version was last updated. |
| `stateReason` | string | body |  | The reason for the current state. For example, one or more builds failed. |
| `tags` | map<string, string> | body |  | Key-value pairs associated with the version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `ListTags`: the entry lists `lambda:ListTags`; the actions table links `lambda:ListTags` to https://docs.aws.amazon.com/lambda/latest/dg/API_ListTags.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `TagResource`: the entry lists `lambda:TagResource`; the actions table links `lambda:TagResource` to https://docs.aws.amazon.com/lambda/latest/dg/API_TagResources.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `UntagResource`: the entry lists `lambda:UntagResource`; the actions table links `lambda:UntagResource` to https://docs.aws.amazon.com/lambda/latest/dg/API_UntagResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lambda-microvms/2025-09-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-microvms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
