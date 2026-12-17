---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json
---

# Lambda Web operations (lambda-web)

## Signature / Usage

Operations of `lambda-web` (sdkId `Lambda Web`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateWebFunction`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /2025-03-07/web-functions HTTP/1.1
```

## Options / Props

### `CreateWebFunction`

- Creates a web function with an initial revision and endpoint. To create a web function, you provide the function name, revision configuration (code and service settings), and endpoint configuration.<br>To use this operation, you must have the `CreateWebFunction` permission on the web function. You don't need separate permissions for the initial revision or endpoint.
- HTTP: `PUT /2025-03-07/web-functions` (success 202)
- CLI: `aws lambda-web create-web-function`
- boto3: `create_web_function` (client `lambda-web`)
- IAM actions: `lambda:CreateWebFunction`, `lambda:PassNetworkConnector`, `lambda:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateWebFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | body | yes | length 1..256 | The name of the web function. The name can contain letters, numbers, hyphens (-), and underscores (\_), and can't begin or end with a hyphen or an underscore. The name is limited to 64 characters in length. |
| `revisionConfig` | [RevisionConfig](shapes-1.md#revisionconfig) | body | no |  | The configuration for the initial revision of the web function, including code and service settings. |
| `endpointConfig` | [EndpointConfig](shapes-1.md#endpointconfig) | body | no |  | The configuration for the initial endpoint of the web function. |
| `tags` | map<string, string> | body | no | length 0..200 | A map of tag keys and values to apply to the web function. |

Response (`CreateWebFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionName` | string | body | length 1..256 | The name of the web function. |
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `state` | [FunctionState](shapes-1.md#functionstate) | body |  | The current state of the web function. |
| `stateReason` | string | body |  | The reason for the current state of the web function. |
| `createdAt` | timestamp | body |  | The date and time the web function was created. |
| `updatedAt` | timestamp | body |  | The date and time the web function was last updated. |
| `revision` | [FunctionRevisionSummary](shapes-1.md#functionrevisionsummary) | body |  | A summary of the initial revision created with the web function. |
| `endpoint` | [FunctionEndpointSummary](shapes-1.md#functionendpointsummary) | body |  | A summary of the initial endpoint created with the web function. |
| `tags` | map<string, string> | body | length 0..200 | A map of tag keys and values associated with the web function. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWebFunctionEndpoint`

- Creates an endpoint for a web function. An endpoint exposes the web function over HTTPS and routes traffic to one or more revisions.<br>To use this operation, you must have the `CreateWebFunctionEndpoint` permission on the web function, not on the endpoint being created.
- HTTP: `PUT /2025-03-07/web-functions/{functionName}/endpoints` (success 202)
- CLI: `aws lambda-web create-web-function-endpoint`
- boto3: `create_web_function_endpoint` (client `lambda-web`)
- IAM actions: `lambda:CreateWebFunctionEndpoint`
- Idempotent

Request (`CreateWebFunctionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function to create the endpoint for.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `endpointName` | string | body | yes | length 1..256 | The name of the endpoint to create. The name can contain letters, numbers, hyphens (-), and underscores (\_), and can't begin or end with a hyphen or an underscore. The name is limited to 64 characters in length. |
| `description` | string | body | no | length 0..256 | A description of the endpoint. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | body | yes |  | The type of endpoint to create. Determines how traffic is served and routed across Regions.<br>Valid values:<br>- `HomeRegion` – Serves traffic from the Region where you created the web function.<br>- `MultiRegion` – Replicates across the Regions that you choose and routes each request to the nearest one.<br>- `PerRegion` – Creates a separate endpoint in each Region that you choose. |
| `authType` | [AuthType](shapes-1.md#authtype) | body | yes |  | The authorization type for the endpoint.<br>Valid values:<br>- `ApplicationManaged` – Your application handles authorization.<br>- `IamAuth` – Lambda uses IAM to authorize requests, which must be signed with Signature Version 4 (SigV4). |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | body | no |  | The auto-deployment mode for the endpoint. Controls whether the endpoint automatically serves the newest revision. If you don't specify a value, the default is `Disabled`, and this default is returned in the response.<br>Valid values:<br>- `LatestRevision` – The endpoint automatically serves the newest revision.<br>- `Disabled` – Revision routing stays fixed until you change it. |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | body | no | length 1..2 | A list of revision weights that determine how traffic is distributed across revisions. You can specify up to two revisions for canary or blue-green deployments. |
| `regions` | list<string> | body | no | length 1..100 | The list of Regions for the endpoint. Required when the endpoint type is `MultiRegion` or `PerRegion`: specify at least one Region other than the Region where you create the endpoint (the home Region). The home Region is added automatically if you don't include it; specifying only the home Region isn't allowed. When the endpoint type is `HomeRegion`, omit this field or specify only the home Region. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | body | no |  | The scaling configuration for the endpoint. There is no default value. If you don't specify a scaling configuration, it is absent from the response. |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | body | no |  | The throttling configuration for the endpoint. There is no default value. If you don't specify a throttling configuration, it is absent from the response. |

Response (`CreateWebFunctionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `endpointArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the endpoint. |
| `endpointName` | string | body | length 1..256 | The name of the endpoint. |
| `description` | string | body | length 0..256 | The description of the endpoint. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | body |  |  |
| `domainName` | string | body | length 4..256; pattern `^([a-z0-9-]+\.)+[a-z]+$` | The domain name assigned to the endpoint. |
| `authType` | [AuthType](shapes-1.md#authtype) | body |  |  |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | body |  |  |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | body | length 1..2 | The traffic distribution across revisions for the endpoint. Each entry maps a revision to a weight from 1 to 100. |
| `regions` | list<string> | body | length 1..100 | The Regions configured for the endpoint. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | body |  |  |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | body |  |  |
| `state` | [EndpointState](shapes-1.md#endpointstate) | body |  | The current state of the endpoint. |
| `stateReason` | string | body |  | The reason for the current state of the endpoint. |
| `updateStatus` | [EndpointUpdateStatus](shapes-1.md#endpointupdatestatus) | body |  |  |
| `updateStatusReason` | string | body |  | The reason for the endpoint's most recent update status. |
| `regionalEndpoints` | map<string, [RegionalEndpoint](shapes-1.md#regionalendpoint)> | body |  | The list of regional endpoint configurations. |
| `createdAt` | timestamp | body |  | The date and time the endpoint was created. |
| `updatedAt` | timestamp | body |  | The date and time the endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWebFunctionRevision`

- Creates an immutable revision for a web function. A revision represents a specific version of the function code and configuration.<br>To use this operation, you must have the `CreateWebFunctionRevision` permission on the web function, not on the revision being created.
- HTTP: `POST /2025-03-07/web-functions/{functionName}/revisions` (success 202)
- CLI: `aws lambda-web create-web-function-revision`
- boto3: `create_web_function_revision` (client `lambda-web`)
- IAM actions: `lambda:CreateWebFunctionRevision`, `lambda:PassNetworkConnector`, `iam:PassRole`

Request (`CreateWebFunctionRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `description` | string | body | no | length 0..256 | A description of the revision. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:(aws[a-z-]*):kms:[a-z0-9-]+:[0-9]{12}:key/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key used to encrypt the revision's code and environment variables. |
| `buildConfig` | [BuildConfig](shapes-1.md#buildconfig) | body | yes |  | The build configuration for the revision, including code location and runtime settings. |
| `serviceConfig` | [ServiceConfig](shapes-1.md#serviceconfig) | body | yes |  | The service configuration for the revision, including execution role, timeout, and concurrency settings. |

Response (`CreateWebFunctionRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `revisionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the revision. |
| `revisionId` | string | body | length 1..256 | The identifier of the revision. |
| `description` | string | body | length 0..256 | The description of the revision. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):kms:[a-z0-9-]+:[0-9]{12}:key/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the AWS KMS key used to encrypt the revision's code and environment variables. |
| `buildConfig` | [BuildConfig](shapes-1.md#buildconfig) | body |  |  |
| `serviceConfig` | [ServiceConfig](shapes-1.md#serviceconfig) | body |  |  |
| `state` | [RevisionState](shapes-1.md#revisionstate) | body |  | The current state of the revision. |
| `stateReason` | string | body |  | The reason for the current state of the revision. |
| `errors` | list<[RevisionError](shapes-1.md#revisionerror)> | body | length 1..50 | A list of errors encountered during revision creation. This field is absent when the revision has no errors. |
| `createdAt` | timestamp | body |  | The date and time the revision was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Removes the resource-based policy from a web function.
- HTTP: `DELETE /2025-03-07/resource-policy/{resourceArn}` (success 204)
- CLI: `aws lambda-web delete-resource-policy`
- boto3: `delete_resource_policy` (client `lambda-web`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..256; pattern `^arn:[^:]+:lambda:[^:]+:\d{12}:web-function/[^/]+$` | The Amazon Resource Name (ARN) of the web function. |
| `revisionId` | string | query `RevisionId` | no | pattern `^[0-9a-f-]{36}$` | The revision ID of the policy. Use this to prevent deleting a policy that has been updated since you last retrieved it. If you don't specify a value, the policy is deleted regardless of its current revision. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWebFunction`

- Deletes a web function and all of its associated revisions and endpoints.<br>To use this operation, you must have the `DeleteWebFunction` permission on the web function. You don't need the `DeleteWebFunctionRevision` or `DeleteWebFunctionEndpoint` permission.
- HTTP: `DELETE /2025-03-07/web-functions/{functionName}` (success 204)
- CLI: `aws lambda-web delete-web-function`
- boto3: `delete_web_function` (client `lambda-web`)
- IAM actions: `lambda:DeleteWebFunction`
- Idempotent

Request (`DeleteWebFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function to delete.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWebFunctionEndpoint`

- Deletes a web function endpoint.
- HTTP: `DELETE /2025-03-07/web-functions/{functionName}/endpoints/{endpointName}` (success 204)
- CLI: `aws lambda-web delete-web-function-endpoint`
- boto3: `delete_web_function_endpoint` (client `lambda-web`)
- IAM actions: `lambda:DeleteWebFunctionEndpoint`
- Idempotent

Request (`DeleteWebFunctionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `endpointName` | string | uri | yes | length 1..256 | The endpoint to delete.<br>You can specify either of the following:<br>- The endpoint name, for example `my-endpoint`.<br>- The endpoint ARN.<br>The length constraint applies only to the full ARN. If you specify only the endpoint name, it is limited to 64 characters in length. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWebFunctionRevision`

- Deletes a web function revision. You cannot delete a revision that is currently serving traffic on an endpoint.
- HTTP: `DELETE /2025-03-07/web-functions/{functionName}/revisions/{revisionId}` (success 204)
- CLI: `aws lambda-web delete-web-function-revision`
- boto3: `delete_web_function_revision` (client `lambda-web`)
- IAM actions: `lambda:DeleteWebFunctionRevision`
- Idempotent

Request (`DeleteWebFunctionRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `revisionId` | string | uri | yes | length 1..256 | The revision to delete.<br>You can specify either of the following:<br>- The revision identifier.<br>- The revision ARN.<br>The length constraint applies only to the full ARN. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Retrieves the resource-based policy attached to a web function.
- HTTP: `GET /2025-03-07/resource-policy/{resourceArn}`
- CLI: `aws lambda-web get-resource-policy`
- boto3: `get_resource_policy` (client `lambda-web`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..256; pattern `^arn:[^:]+:lambda:[^:]+:\d{12}:web-function/[^/]+$` | The Amazon Resource Name (ARN) of the web function. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..20480 | The JSON-formatted resource-based policy attached to the web function. |
| `revisionId` | string | body | pattern `^[0-9a-f-]{36}$` | The revision ID of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWebAccountSettings`

- Retrieves details about your AWS Lambda Web Functions account settings for the current AWS Region, including the quotas that apply to web functions and your current usage.
- HTTP: `GET /2025-03-07/web-account-settings`
- CLI: `aws lambda-web get-web-account-settings`
- boto3: `get_web_account_settings` (client `lambda-web`)
- IAM actions: `lambda:GetWebAccountSettings`
- Read-only

Request (`GetWebAccountSettingsRequest`):

(no members)

Response (`GetWebAccountSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountQuotas` | [AccountQuotas](shapes-1.md#accountquotas) | body |  | The quotas that apply to web functions in your account in the current AWS Region. |
| `accountUsage` | [AccountUsage](shapes-1.md#accountusage) | body |  | The current web function usage for your account in the current AWS Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetWebFunction`

- Retrieves details about a web function, including its current state and configuration.
- HTTP: `GET /2025-03-07/web-functions/{functionName}`
- CLI: `aws lambda-web get-web-function`
- boto3: `get_web_function` (client `lambda-web`)
- IAM actions: `lambda:GetWebFunction`
- Read-only

Request (`GetWebFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function to retrieve.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |

Response (`GetWebFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionName` | string | body | length 1..256 | The name of the web function. |
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `state` | [FunctionState](shapes-1.md#functionstate) | body |  | The current state of the web function. |
| `stateReason` | string | body |  | The reason for the current state of the web function. |
| `createdAt` | timestamp | body |  | The date and time the web function was created. |
| `updatedAt` | timestamp | body |  | The date and time the web function was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWebFunctionEndpoint`

- Retrieves details about a web function endpoint, including its current state, configuration, and domain name.
- HTTP: `GET /2025-03-07/web-functions/{functionName}/endpoints/{endpointName}`
- CLI: `aws lambda-web get-web-function-endpoint`
- boto3: `get_web_function_endpoint` (client `lambda-web`)
- IAM actions: `lambda:GetWebFunctionEndpoint`
- Read-only

Request (`GetWebFunctionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `endpointName` | string | uri | yes | length 1..256 | The endpoint to retrieve.<br>You can specify either of the following:<br>- The endpoint name, for example `my-endpoint`.<br>- The endpoint ARN.<br>The length constraint applies only to the full ARN. If you specify only the endpoint name, it is limited to 64 characters in length. |

Response (`GetWebFunctionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `endpointArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the endpoint. |
| `endpointName` | string | body | length 1..256 | The name of the endpoint. |
| `description` | string | body | length 0..256 | The description of the endpoint. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | body |  |  |
| `domainName` | string | body | length 4..256; pattern `^([a-z0-9-]+\.)+[a-z]+$` | The domain name assigned to the endpoint. |
| `authType` | [AuthType](shapes-1.md#authtype) | body |  |  |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | body |  |  |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | body | length 1..2 | The traffic distribution across revisions for the endpoint. Each entry maps a revision to a weight from 1 to 100. |
| `regions` | list<string> | body | length 1..100 | The Regions configured for the endpoint. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | body |  |  |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | body |  |  |
| `state` | [EndpointState](shapes-1.md#endpointstate) | body |  | The current state of the endpoint. |
| `stateReason` | string | body |  | The reason for the current state of the endpoint. |
| `updateStatus` | [EndpointUpdateStatus](shapes-1.md#endpointupdatestatus) | body |  |  |
| `updateStatusReason` | string | body |  | The reason for the endpoint's most recent update status. |
| `regionalEndpoints` | map<string, [RegionalEndpoint](shapes-1.md#regionalendpoint)> | body |  | The list of regional endpoint configurations. |
| `createdAt` | timestamp | body |  | The date and time the endpoint was created. |
| `updatedAt` | timestamp | body |  | The date and time the endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWebFunctionRevision`

- Retrieves details about a web function revision, including its state and configuration.
- HTTP: `GET /2025-03-07/web-functions/{functionName}/revisions/{revisionId}`
- CLI: `aws lambda-web get-web-function-revision`
- boto3: `get_web_function_revision` (client `lambda-web`)
- IAM actions: `lambda:GetWebFunctionRevision`
- Read-only

Request (`GetWebFunctionRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `revisionId` | string | uri | yes | length 1..256 | The revision to retrieve.<br>You can specify either of the following:<br>- The revision identifier.<br>- The revision ARN.<br>The length constraint applies only to the full ARN. |

Response (`GetWebFunctionRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `revisionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the revision. |
| `revisionId` | string | body | length 1..256 | The identifier of the revision. |
| `description` | string | body | length 0..256 | The description of the revision. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-z-]*):kms:[a-z0-9-]+:[0-9]{12}:key/[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the AWS KMS key used to encrypt the revision's code and environment variables. |
| `buildConfig` | [BuildConfig](shapes-1.md#buildconfig) | body |  |  |
| `serviceConfig` | [ServiceConfig](shapes-1.md#serviceconfig) | body |  |  |
| `state` | [RevisionState](shapes-1.md#revisionstate) | body |  | The current state of the revision. |
| `stateReason` | string | body |  | The reason for the current state of the revision. |
| `errors` | list<[RevisionError](shapes-1.md#revisionerror)> | body | length 1..50 | A list of errors encountered during revision creation. This field is absent when the revision has no errors. |
| `createdAt` | timestamp | body |  | The date and time the revision was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTags`

- Returns a list of tags applied to a web function.
- HTTP: `GET /2025-03-07/tags/{resource}`
- CLI: `aws lambda-web list-tags`
- boto3: `list_tags` (client `lambda-web`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resource` | string | uri | yes | length 1..256; pattern `^arn:[^:]+:lambda:[^:]+:\d{12}:web-function/[^/]+$` | The Amazon Resource Name (ARN) of the web function. |

Response (`ListTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | A map of tag keys and values associated with the web function. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWebFunctionEndpoints`

- Lists endpoints for a web function. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /2025-03-07/web-functions/{functionName}/list-endpoints`
- CLI: `aws lambda-web list-web-function-endpoints`
- boto3: `list_web_function_endpoints` (client `lambda-web`)
- IAM actions: `lambda:ListWebFunctionEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `endpoints`, pageSize `maxResults`
- Read-only

Request (`ListWebFunctionEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | A list of filters to apply to the results. Supported filter names: `authType`, `autoDeploymentMode`, `endpointType`, `state`, and `updateStatus`. If you don't specify a filter, the operation returns all endpoints for the web function. |
| `maxResults` | integer | body | no | range 1..50; model default `50` | The maximum number of results to return in a single call. Minimum value of 1, maximum value of 50. Default is 50. |
| `nextToken` | string | body | no | pattern `^[a-f0-9-]{36}$` | The pagination token that's returned by a previous request to retrieve the next page of results. |

Response (`ListWebFunctionEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoints` | list<[FunctionEndpointSummary](shapes-1.md#functionendpointsummary)> | body |  | A list of endpoint summaries for the web function. |
| `nextToken` | string | body | pattern `^[a-f0-9-]{36}$` | The pagination token that's included if more results are available. Use this value as the `nextToken` request parameter in a subsequent call to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWebFunctionRevisions`

- Lists revisions for a web function. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /2025-03-07/web-functions/{functionName}/list-revisions`
- CLI: `aws lambda-web list-web-function-revisions`
- boto3: `list_web_function_revisions` (client `lambda-web`)
- IAM actions: `lambda:ListWebFunctionRevisions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `revisions`, pageSize `maxResults`
- Read-only

Request (`ListWebFunctionRevisionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | A list of filters to apply to the results. The only supported filter name is `state`. If you don't specify a filter, the operation returns all revisions for the web function. |
| `maxResults` | integer | body | no | range 1..50; model default `50` | The maximum number of results to return in a single call. Minimum value of 1, maximum value of 50. Default is 50. |
| `nextToken` | string | body | no | pattern `^[a-f0-9-]{36}$` | The pagination token that's returned by a previous request to retrieve the next page of results. |

Response (`ListWebFunctionRevisionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revisions` | list<[FunctionRevisionSummary](shapes-1.md#functionrevisionsummary)> | body |  | A list of revision summaries for the web function. |
| `nextToken` | string | body | pattern `^[a-f0-9-]{36}$` | The pagination token that's included if more results are available. Use this value as the `nextToken` request parameter in a subsequent call to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWebFunctions`

- Lists web functions in your account. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /2025-03-07/web-functions`
- CLI: `aws lambda-web list-web-functions`
- boto3: `list_web_functions` (client `lambda-web`)
- IAM actions: `lambda:ListWebFunctions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `functions`, pageSize `maxResults`
- Read-only

Request (`ListWebFunctionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | A list of filters to apply to the results. The only supported filter name is `state`. If you don't specify a filter, the operation returns all web functions. |
| `maxResults` | integer | body | no | range 1..50; model default `50` | The maximum number of results to return in a single call. Minimum value of 1, maximum value of 50. Default is 50. |
| `nextToken` | string | body | no | pattern `^[a-f0-9-]{36}$` | The pagination token that's returned by a previous request to retrieve the next page of results. |

Response (`ListWebFunctionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functions` | list<[FunctionSummary](shapes-1.md#functionsummary)> | body |  | A list of web function summaries. |
| `nextToken` | string | body | pattern `^[a-f0-9-]{36}$` | The pagination token that's included if more results are available. Use this value as the `nextToken` request parameter in a subsequent call to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Adds or updates a resource-based policy on a web function. A resource-based policy grants permissions to other AWS accounts or services to perform actions on the web function.
- HTTP: `PUT /2025-03-07/resource-policy/{resourceArn}`
- CLI: `aws lambda-web put-resource-policy`
- boto3: `put_resource_policy` (client `lambda-web`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..256; pattern `^arn:[^:]+:lambda:[^:]+:\d{12}:web-function/[^/]+$` | The Amazon Resource Name (ARN) of the web function. |
| `policy` | string | body | yes | length 1..20480 | The JSON-formatted resource-based policy to attach to the web function. |
| `revisionId` | string | body | no | pattern `^[0-9a-f-]{36}$` | The revision ID of the existing policy. Use this to prevent conflicts when updating a policy concurrently. If you don't specify a value, the update proceeds without checking the current revision. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..20480 | The JSON-formatted resource-based policy attached to the web function. |
| `revisionId` | string | body | pattern `^[0-9a-f-]{36}$` | The revision ID of the policy. Use this value in subsequent `PutResourcePolicy` or `DeleteResourcePolicy` requests to prevent conflicts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags to a web function. If a tag key already exists, the existing value is overwritten with the new value.
- HTTP: `POST /2025-03-07/tags/{resource}` (success 204)
- CLI: `aws lambda-web tag-resource`
- boto3: `tag_resource` (client `lambda-web`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resource` | string | uri | yes | length 1..256; pattern `^arn:[^:]+:lambda:[^:]+:\d{12}:web-function/[^/]+$` | The Amazon Resource Name (ARN) of the web function. |
| `tags` | map<string, string> | body | yes | length 0..200 | A map of tag keys and values to add to the web function. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a web function.
- HTTP: `DELETE /2025-03-07/tags/{resource}` (success 204)
- CLI: `aws lambda-web untag-resource`
- boto3: `untag_resource` (client `lambda-web`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resource` | string | uri | yes | length 1..256; pattern `^arn:[^:]+:lambda:[^:]+:\d{12}:web-function/[^/]+$` | The Amazon Resource Name (ARN) of the web function. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | A list of tag keys to remove from the web function. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWebFunctionEndpoint`

- Updates the configuration of a web function endpoint. You can modify the authorization type, auto-deployment mode, revision weights, scaling, and throttling settings.
- HTTP: `PATCH /2025-03-07/web-functions/{functionName}/endpoints/{endpointName}` (success 202)
- CLI: `aws lambda-web update-web-function-endpoint`
- boto3: `update_web_function_endpoint` (client `lambda-web`)
- IAM actions: `lambda:UpdateWebFunctionEndpoint`
- Idempotent

Request (`UpdateWebFunctionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `functionName` | string | uri | yes | length 1..256 | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function`.<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length. |
| `endpointName` | string | uri | yes | length 1..256 | The endpoint to update.<br>You can specify either of the following:<br>- The endpoint name, for example `my-endpoint`.<br>- The endpoint ARN.<br>The length constraint applies only to the full ARN. If you specify only the endpoint name, it is limited to 64 characters in length. |
| `description` | string | body | no | length 0..256 | A description of the endpoint. Omit this field to keep the current description. |
| `authType` | [AuthType](shapes-1.md#authtype) | body | no |  | The authorization type for the endpoint. Omit this field to keep the current authorization type.<br>Valid values:<br>- `ApplicationManaged` – Your application handles authorization.<br>- `IamAuth` – Lambda uses IAM to authorize requests, which must be signed with Signature Version 4 (SigV4). |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | body | no |  | The auto-deployment mode for the endpoint. Omit this field to keep the current auto-deployment mode.<br>Valid values:<br>- `LatestRevision` – The endpoint automatically serves the newest revision.<br>- `Disabled` – Revision routing stays fixed until you change it. |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | body | no | length 1..2 | A list of revision weights that determine how traffic is distributed across revisions. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | body | no |  | The scaling configuration for the endpoint. Omit this field to keep the current scaling configuration. To clear a previously set `maxEnvironments` value, specify an empty object. |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | body | no |  | The throttling configuration for the endpoint. Omit this field to keep the current throttling configuration. To clear a previously set `rateLimit` value, specify an empty object. |

Response (`UpdateWebFunctionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `functionArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the web function. |
| `endpointArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the endpoint. |
| `endpointName` | string | body | length 1..256 | The name of the endpoint. |
| `description` | string | body | length 0..256 | The description of the endpoint. |
| `endpointType` | [EndpointType](shapes-1.md#endpointtype) | body |  |  |
| `domainName` | string | body | length 4..256; pattern `^([a-z0-9-]+\.)+[a-z]+$` | The domain name assigned to the endpoint. |
| `authType` | [AuthType](shapes-1.md#authtype) | body |  |  |
| `autoDeploymentMode` | [AutoDeploymentMode](shapes-1.md#autodeploymentmode) | body |  |  |
| `revisionWeights` | list<[RevisionWeight](shapes-1.md#revisionweight)> | body | length 1..2 | The traffic distribution across revisions for the endpoint. Each entry maps a revision to a weight from 1 to 100. |
| `regions` | list<string> | body | length 1..100 | The Regions configured for the endpoint. |
| `scalingConfig` | [ScalingConfig](shapes-1.md#scalingconfig) | body |  |  |
| `throttleConfig` | [ThrottleConfig](shapes-1.md#throttleconfig) | body |  |  |
| `state` | [EndpointState](shapes-1.md#endpointstate) | body |  | The current state of the endpoint. |
| `stateReason` | string | body |  | The reason for the current state of the endpoint. |
| `updateStatus` | [EndpointUpdateStatus](shapes-1.md#endpointupdatestatus) | body |  |  |
| `updateStatusReason` | string | body |  | The reason for the endpoint's most recent update status. |
| `regionalEndpoints` | map<string, [RegionalEndpoint](shapes-1.md#regionalendpoint)> | body |  | The list of regional endpoint configurations. |
| `createdAt` | timestamp | body |  | The date and time the endpoint was created. |
| `updatedAt` | timestamp | body |  | The date and time the endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lambda.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `DeleteResourcePolicy`: the entry lists `lambda:DeleteResourcePolicy`, `lambda:RemovePermission`; the actions table links `lambda:DeleteResourcePolicy` to https://docs.aws.amazon.com/lambda/latest/dg/API_DeleteResourcePolicy.html; `lambda:RemovePermission` to https://docs.aws.amazon.com/lambda/latest/dg/API_RemovePermission.html, so those actions are not shown; shown as "not listed" because no other action is documented for this operation | `GetResourcePolicy`: the entry lists `lambda:GetPolicy`, `lambda:GetResourcePolicy`; the actions table links `lambda:GetPolicy` to https://docs.aws.amazon.com/lambda/latest/dg/API_GetPolicy.html; `lambda:GetResourcePolicy` to https://docs.aws.amazon.com/lambda/latest/dg/API_GetResourcePolicy.html, so those actions are not shown; shown as "not listed" because no other action is documented for this operation | `ListTags`: the entry lists `lambda:ListTags`; the actions table links `lambda:ListTags` to https://docs.aws.amazon.com/lambda/latest/dg/API_ListTags.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `PutResourcePolicy`: the entry lists `lambda:AddPermission`, `lambda:PutResourcePolicy`, `lambda:RemovePermission`; the actions table links `lambda:AddPermission` to https://docs.aws.amazon.com/lambda/latest/dg/API_AddPermission.html; `lambda:PutResourcePolicy` to https://docs.aws.amazon.com/lambda/latest/dg/API_PutResourcePolicy.html; `lambda:RemovePermission` to https://docs.aws.amazon.com/lambda/latest/dg/API_RemovePermission.html, so those actions are not shown; shown as "not listed" because no other action is documented for this operation | `TagResource`: the entry lists `lambda:TagResource`; the actions table links `lambda:TagResource` to https://docs.aws.amazon.com/lambda/latest/dg/API_TagResources.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `UntagResource`: the entry lists `lambda:UntagResource`; the actions table links `lambda:UntagResource` to https://docs.aws.amazon.com/lambda/latest/dg/API_UntagResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lambda-web/2025-03-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
