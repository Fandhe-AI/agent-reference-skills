---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json
---

# AmplifyBackend operations (amplifybackend)

## Signature / Usage

Operations of `amplifybackend` (sdkId `AmplifyBackend`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CloneBackend`, built from the `smithy.api#http` trait; no values or body.

```http
POST /backend/{AppId}/environments/{BackendEnvironmentName}/clone HTTP/1.1
```

## Options / Props

### `CloneBackend`

- This operation clones an existing backend.
- HTTP: `POST /backend/{AppId}/environments/{BackendEnvironmentName}/clone` (success 200)
- CLI: `aws amplifybackend clone-backend`
- boto3: `clone_backend` (client `amplifybackend`)
- IAM actions: `amplifybackend:CloneBackend`

Request (`CloneBackendRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `TargetEnvironmentName` | string | body | yes |  | The name of the destination backend environment to be created. |

Response (`CloneBackendResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateBackend`

- This operation creates a backend for an Amplify app. Backends are automatically created at the time of app creation.
- HTTP: `POST /backend` (success 200)
- CLI: `aws amplifybackend create-backend`
- boto3: `create_backend` (client `amplifybackend`)
- IAM actions: `amplifybackend:CreateBackend`

Request (`CreateBackendRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | body | yes |  | The app ID. |
| `AppName` | string | body | yes |  | The name of the app. |
| `BackendEnvironmentName` | string | body | yes |  | The name of the backend environment. |
| `ResourceConfig` | [ResourceConfig](shapes-1.md#resourceconfig) | body | no |  | The resource configuration for creating a backend. |
| `ResourceName` | string | body | no |  | The name of the resource. |

Response (`CreateBackendResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateBackendAPI`

- Creates a new backend API resource.
- HTTP: `POST /backend/{AppId}/api` (success 200)
- CLI: `aws amplifybackend create-backend-api`
- boto3: `create_backend_api` (client `amplifybackend`)
- IAM actions: `amplifybackend:CreateBackendAPI`

Request (`CreateBackendAPIRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | body | yes |  | The name of the backend environment. |
| `ResourceConfig` | [BackendAPIResourceConfig](shapes-1.md#backendapiresourceconfig) | body | yes |  | The resource configuration for this request. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`CreateBackendAPIResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateBackendAuth`

- Creates a new backend authentication resource.
- HTTP: `POST /backend/{AppId}/auth` (success 200)
- CLI: `aws amplifybackend create-backend-auth`
- boto3: `create_backend_auth` (client `amplifybackend`)
- IAM actions: `amplifybackend:CreateBackendAuth`

Request (`CreateBackendAuthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | body | yes |  | The name of the backend environment. |
| `ResourceConfig` | [CreateBackendAuthResourceConfig](shapes-1.md#createbackendauthresourceconfig) | body | yes |  | The resource configuration for this request object. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`CreateBackendAuthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateBackendConfig`

- Creates a config object for a backend.
- HTTP: `POST /backend/{AppId}/config` (success 200)
- CLI: `aws amplifybackend create-backend-config`
- boto3: `create_backend_config` (client `amplifybackend`)
- IAM actions: `amplifybackend:CreateBackendConfig`

Request (`CreateBackendConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendManagerAppId` | string | body | no |  | The app ID for the backend manager. |

Response (`CreateBackendConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `JobId` | string | body |  | The ID for the job. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateBackendStorage`

- Creates a backend storage resource.
- HTTP: `POST /backend/{AppId}/storage` (success 200)
- CLI: `aws amplifybackend create-backend-storage`
- boto3: `create_backend_storage` (client `amplifybackend`)
- IAM actions: `amplifybackend:CreateBackendStorage`

Request (`CreateBackendStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | body | yes |  | The name of the backend environment. |
| `ResourceConfig` | [CreateBackendStorageResourceConfig](shapes-1.md#createbackendstorageresourceconfig) | body | yes |  | The resource configuration for creating backend storage. |
| `ResourceName` | string | body | yes |  | The name of the storage resource. |

Response (`CreateBackendStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `JobId` | string | body |  | The ID for the job. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateToken`

- Generates a one-time challenge code to authenticate a user into your Amplify Admin UI.
- HTTP: `POST /backend/{AppId}/challenge` (success 200)
- CLI: `aws amplifybackend create-token`
- boto3: `create_token` (client `amplifybackend`)
- IAM actions: `amplifybackend:CreateToken`

Request (`CreateTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |

Response (`CreateTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `ChallengeCode` | string | body |  | One-time challenge code for authenticating into the Amplify Admin UI. |
| `SessionId` | string | body |  | A unique ID provided when creating a new challenge token. |
| `Ttl` | string | body |  | The expiry time for the one-time generated token code. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteBackend`

- Removes an existing environment from your Amplify project.
- HTTP: `POST /backend/{AppId}/environments/{BackendEnvironmentName}/remove` (success 200)
- CLI: `aws amplifybackend delete-backend`
- boto3: `delete_backend` (client `amplifybackend`)
- IAM actions: `amplifybackend:DeleteBackend`

Request (`DeleteBackendRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |

Response (`DeleteBackendResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteBackendAPI`

- Deletes an existing backend API resource.
- HTTP: `POST /backend/{AppId}/api/{BackendEnvironmentName}/remove` (success 200)
- CLI: `aws amplifybackend delete-backend-api`
- boto3: `delete_backend_api` (client `amplifybackend`)
- IAM actions: `amplifybackend:DeleteBackendAPI`

Request (`DeleteBackendAPIRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceConfig` | [BackendAPIResourceConfig](shapes-1.md#backendapiresourceconfig) | body | no |  | Defines the resource configuration for the data model in your Amplify project. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`DeleteBackendAPIResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteBackendAuth`

- Deletes an existing backend authentication resource.
- HTTP: `POST /backend/{AppId}/auth/{BackendEnvironmentName}/remove` (success 200)
- CLI: `aws amplifybackend delete-backend-auth`
- boto3: `delete_backend_auth` (client `amplifybackend`)
- IAM actions: `amplifybackend:DeleteBackendAuth`

Request (`DeleteBackendAuthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`DeleteBackendAuthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteBackendStorage`

- Removes the specified backend storage resource.
- HTTP: `POST /backend/{AppId}/storage/{BackendEnvironmentName}/remove` (success 200)
- CLI: `aws amplifybackend delete-backend-storage`
- boto3: `delete_backend_storage` (client `amplifybackend`)
- IAM actions: `amplifybackend:DeleteBackendStorage`

Request (`DeleteBackendStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceName` | string | body | yes |  | The name of the storage resource. |
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | body | yes |  | The name of the storage service. |

Response (`DeleteBackendStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `JobId` | string | body |  | The ID for the job. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteToken`

- Deletes the challenge token based on the given appId and sessionId.
- HTTP: `POST /backend/{AppId}/challenge/{SessionId}/remove` (success 200)
- CLI: `aws amplifybackend delete-token`
- boto3: `delete_token` (client `amplifybackend`)
- IAM actions: `amplifybackend:DeleteToken`

Request (`DeleteTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `SessionId` | string | uri | yes |  | The session ID. |

Response (`DeleteTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsSuccess` | boolean | body |  | Indicates whether the request succeeded or failed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GenerateBackendAPIModels`

- Generates a model schema for an existing backend API resource.
- HTTP: `POST /backend/{AppId}/api/{BackendEnvironmentName}/generateModels` (success 200)
- CLI: `aws amplifybackend generate-backend-api-models`
- boto3: `generate_backend_api_models` (client `amplifybackend`)
- IAM actions: `amplifybackend:GenerateBackendAPIModels`

Request (`GenerateBackendAPIModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`GenerateBackendAPIModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBackend`

- Provides project-level details for your Amplify UI project.
- HTTP: `POST /backend/{AppId}/details` (success 200)
- CLI: `aws amplifybackend get-backend`
- boto3: `get_backend` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetBackend`

Request (`GetBackendRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | body | no |  | The name of the backend environment. |

Response (`GetBackendResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AmplifyFeatureFlags` | string | body |  | A stringified version of the cli.json file for your Amplify project. |
| `AmplifyMetaConfig` | string | body |  | A stringified version of the current configs for your Amplify project. |
| `AppId` | string | body |  | The app ID. |
| `AppName` | string | body |  | The name of the app. |
| `BackendEnvironmentList` | list<string> | body |  | A list of backend environments in an array. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request failed, this is the returned error. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBackendAPI`

- Gets the details for a backend API.
- HTTP: `POST /backend/{AppId}/api/{BackendEnvironmentName}/details` (success 200)
- CLI: `aws amplifybackend get-backend-api`
- boto3: `get_backend_api` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetBackendAPI`

Request (`GetBackendAPIRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceConfig` | [BackendAPIResourceConfig](shapes-1.md#backendapiresourceconfig) | body | no |  | Defines the resource configuration for the data model in your Amplify project. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`GetBackendAPIResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `ResourceConfig` | [BackendAPIResourceConfig](shapes-1.md#backendapiresourceconfig) | body |  | The resource configuration for this response object. |
| `ResourceName` | string | body |  | The name of this resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBackendAPIModels`

- Gets a model introspection schema for an existing backend API resource.
- HTTP: `POST /backend/{AppId}/api/{BackendEnvironmentName}/getModels` (success 200)
- CLI: `aws amplifybackend get-backend-api-models`
- boto3: `get_backend_api_models` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetBackendAPIModels`

Request (`GetBackendAPIModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`GetBackendAPIModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Models` | string | body |  | Stringified JSON of the datastore model. |
| `Status` | [Status](shapes-1.md#status) | body |  | The current status of the request. |
| `ModelIntrospectionSchema` | string | body |  | Stringified JSON of the model introspection schema for an existing backend API resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBackendAuth`

- Gets a backend auth details.
- HTTP: `POST /backend/{AppId}/auth/{BackendEnvironmentName}/details` (success 200)
- CLI: `aws amplifybackend get-backend-auth`
- boto3: `get_backend_auth` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetBackendAuth`

Request (`GetBackendAuthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`GetBackendAuthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `ResourceConfig` | [CreateBackendAuthResourceConfig](shapes-1.md#createbackendauthresourceconfig) | body |  | The resource configuration for authorization requests to the backend of your Amplify project. |
| `ResourceName` | string | body |  | The name of this resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBackendJob`

- Returns information about a specific job.
- HTTP: `GET /backend/{AppId}/job/{BackendEnvironmentName}/{JobId}` (success 200)
- CLI: `aws amplifybackend get-backend-job`
- boto3: `get_backend_job` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetBackendJob`

Request (`GetBackendJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `JobId` | string | uri | yes |  | The ID for the job. |

Response (`GetBackendJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `CreateTime` | string | body |  | The time when the job was created. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |
| `UpdateTime` | string | body |  | The time when the job was last updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBackendStorage`

- Gets details for a backend storage resource.
- HTTP: `POST /backend/{AppId}/storage/{BackendEnvironmentName}/details` (success 200)
- CLI: `aws amplifybackend get-backend-storage`
- boto3: `get_backend_storage` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetBackendStorage`

Request (`GetBackendStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceName` | string | body | yes |  | The name of the storage resource. |

Response (`GetBackendStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `ResourceConfig` | [GetBackendStorageResourceConfig](shapes-1.md#getbackendstorageresourceconfig) | body |  | The resource configuration for the backend storage resource. |
| `ResourceName` | string | body |  | The name of the storage resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetToken`

- Gets the challenge token based on the given appId and sessionId.
- HTTP: `GET /backend/{AppId}/challenge/{SessionId}` (success 200)
- CLI: `aws amplifybackend get-token`
- boto3: `get_token` (client `amplifybackend`)
- IAM actions: `amplifybackend:GetToken`

Request (`GetTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `SessionId` | string | uri | yes |  | The session ID. |

Response (`GetTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `ChallengeCode` | string | body |  | The one-time challenge code for authenticating into the Amplify Admin UI. |
| `SessionId` | string | body |  | A unique ID provided when creating a new challenge token. |
| `Ttl` | string | body |  | The expiry time for the one-time generated token code. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ImportBackendAuth`

- Imports an existing backend authentication resource.
- HTTP: `POST /backend/{AppId}/auth/{BackendEnvironmentName}/import` (success 200)
- CLI: `aws amplifybackend import-backend-auth`
- boto3: `import_backend_auth` (client `amplifybackend`)
- IAM actions: `amplifybackend:ImportBackendAuth`

Request (`ImportBackendAuthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `IdentityPoolId` | string | body | no |  | The ID of the Amazon Cognito identity pool. |
| `NativeClientId` | string | body | yes |  | The ID of the Amazon Cognito native client. |
| `UserPoolId` | string | body | yes |  | The ID of the Amazon Cognito user pool. |
| `WebClientId` | string | body | yes |  | The ID of the Amazon Cognito web client. |

Response (`ImportBackendAuthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ImportBackendStorage`

- Imports an existing backend storage resource.
- HTTP: `POST /backend/{AppId}/storage/{BackendEnvironmentName}/import` (success 200)
- CLI: `aws amplifybackend import-backend-storage`
- boto3: `import_backend_storage` (client `amplifybackend`)
- IAM actions: `amplifybackend:ImportBackendStorage`

Request (`ImportBackendStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `BucketName` | string | body | no |  | The name of the S3 bucket. |
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | body | yes |  | The name of the storage service. |

Response (`ImportBackendStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `JobId` | string | body |  | The ID for the job. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListBackendJobs`

- Lists the jobs for the backend of an Amplify app.
- HTTP: `POST /backend/{AppId}/job/{BackendEnvironmentName}` (success 200)
- CLI: `aws amplifybackend list-backend-jobs`
- boto3: `list_backend_jobs` (client `amplifybackend`)
- IAM actions: `amplifybackend:ListBackendJobs`

Request (`ListBackendJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `JobId` | string | body | no |  | The ID for the job. |
| `MaxResults` | integer | body | no | range 1..25 | The maximum number of results that you want in the response. |
| `NextToken` | string | body | no |  | The token for the next set of results. |
| `Operation` | string | body | no |  | Filters the list of response objects to include only those with the specified operation name. |
| `Status` | string | body | no |  | Filters the list of response objects to include only those with the specified status. |

Response (`ListBackendJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Jobs` | list<[BackendJobRespObj](shapes-1.md#backendjobrespobj)> | body |  | An array of jobs and their properties. |
| `NextToken` | string | body |  | The token for the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListS3Buckets`

- The list of S3 buckets in your account.
- HTTP: `POST /s3Buckets` (success 200)
- CLI: `aws amplifybackend list-s3-buckets`
- boto3: `list_s3_buckets` (client `amplifybackend`)
- IAM actions: `amplifybackend:ListS3Buckets`

Request (`ListS3BucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | Reserved for future use. |

Response (`ListS3BucketsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Buckets` | list<[S3BucketInfo](shapes-1.md#s3bucketinfo)> | body |  | The list of S3 buckets. |
| `NextToken` | string | body |  | Reserved for future use. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `RemoveAllBackends`

- Removes all backend environments from your Amplify project.
- HTTP: `POST /backend/{AppId}/remove` (success 200)
- CLI: `aws amplifybackend remove-all-backends`
- boto3: `remove_all_backends` (client `amplifybackend`)
- IAM actions: `amplifybackend:RemoveAllBackends`

Request (`RemoveAllBackendsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `CleanAmplifyApp` | boolean | body | no |  | Cleans up the Amplify Console app if this value is set to true. |

Response (`RemoveAllBackendsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `RemoveBackendConfig`

- Removes the AWS resources required to access the Amplify Admin UI.
- HTTP: `POST /backend/{AppId}/config/remove` (success 200)
- CLI: `aws amplifybackend remove-backend-config`
- boto3: `remove_backend_config` (client `amplifybackend`)
- IAM actions: `amplifybackend:RemoveBackendConfig`

Request (`RemoveBackendConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |

Response (`RemoveBackendConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Error` | string | body |  | If the request fails, this error is returned. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateBackendAPI`

- Updates an existing backend API resource.
- HTTP: `POST /backend/{AppId}/api/{BackendEnvironmentName}` (success 200)
- CLI: `aws amplifybackend update-backend-api`
- boto3: `update_backend_api` (client `amplifybackend`)
- IAM actions: `amplifybackend:UpdateBackendAPI`

Request (`UpdateBackendAPIRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceConfig` | [BackendAPIResourceConfig](shapes-1.md#backendapiresourceconfig) | body | no |  | Defines the resource configuration for the data model in your Amplify project. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`UpdateBackendAPIResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateBackendAuth`

- Updates an existing backend authentication resource.
- HTTP: `POST /backend/{AppId}/auth/{BackendEnvironmentName}` (success 200)
- CLI: `aws amplifybackend update-backend-auth`
- boto3: `update_backend_auth` (client `amplifybackend`)
- IAM actions: `amplifybackend:UpdateBackendAuth`

Request (`UpdateBackendAuthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceConfig` | [UpdateBackendAuthResourceConfig](shapes-1.md#updatebackendauthresourceconfig) | body | yes |  | The resource configuration for this request object. |
| `ResourceName` | string | body | yes |  | The name of this resource. |

Response (`UpdateBackendAuthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateBackendConfig`

- Updates the AWS resources required to access the Amplify Admin UI.
- HTTP: `POST /backend/{AppId}/config/update` (success 200)
- CLI: `aws amplifybackend update-backend-config`
- boto3: `update_backend_config` (client `amplifybackend`)
- IAM actions: `amplifybackend:UpdateBackendConfig`

Request (`UpdateBackendConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `LoginAuthConfig` | [LoginAuthConfigReqObj](shapes-1.md#loginauthconfigreqobj) | body | no |  | Describes the Amazon Cognito configuration for Admin UI access. |

Response (`UpdateBackendConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendManagerAppId` | string | body |  | The app ID for the backend manager. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `LoginAuthConfig` | [LoginAuthConfigReqObj](shapes-1.md#loginauthconfigreqobj) | body |  | Describes the Amazon Cognito configurations for the Admin UI auth resource to log in with. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateBackendJob`

- Updates a specific job.
- HTTP: `POST /backend/{AppId}/job/{BackendEnvironmentName}/{JobId}` (success 200)
- CLI: `aws amplifybackend update-backend-job`
- boto3: `update_backend_job` (client `amplifybackend`)
- IAM actions: `amplifybackend:UpdateBackendJob`

Request (`UpdateBackendJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `JobId` | string | uri | yes |  | The ID for the job. |
| `Operation` | string | body | no |  | Filters the list of response objects to include only those with the specified operation name. |
| `Status` | string | body | no |  | Filters the list of response objects to include only those with the specified status. |

Response (`UpdateBackendJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `CreateTime` | string | body |  | The time when the job was created. |
| `Error` | string | body |  | If the request fails, this error is returned. |
| `JobId` | string | body |  | The ID for the job. |
| `Operation` | string | body |  | The name of the operation. |
| `Status` | string | body |  | The current status of the request. |
| `UpdateTime` | string | body |  | The time when the job was last updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateBackendStorage`

- Updates an existing backend storage resource.
- HTTP: `POST /backend/{AppId}/storage/{BackendEnvironmentName}` (success 200)
- CLI: `aws amplifybackend update-backend-storage`
- boto3: `update_backend_storage` (client `amplifybackend`)
- IAM actions: `amplifybackend:UpdateBackendStorage`

Request (`UpdateBackendStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppId` | string | uri | yes |  | The app ID. |
| `BackendEnvironmentName` | string | uri | yes |  | The name of the backend environment. |
| `ResourceConfig` | [UpdateBackendStorageResourceConfig](shapes-1.md#updatebackendstorageresourceconfig) | body | yes |  | The resource configuration for updating backend storage. |
| `ResourceName` | string | body | yes |  | The name of the storage resource. |

Response (`UpdateBackendStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body |  | The app ID. |
| `BackendEnvironmentName` | string | body |  | The name of the backend environment. |
| `JobId` | string | body |  | The ID for the job. |
| `Status` | string | body |  | The current status of the request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifybackend.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/amplifybackend/2020-08-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifybackend/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
