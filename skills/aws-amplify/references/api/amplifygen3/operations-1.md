---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json
---

# AWS Amplify Gen 3 operations (amplifygen3) (part 1/2)

## Signature / Usage

Operations of `amplifygen3` (sdkId `AmplifyGen3`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptForkPullRequestDeployment`, built from the `smithy.api#http` trait; no values or body.

```http
POST /apps/{AppName}/fork-pr-authorizations HTTP/1.1
```

## Options / Props

### `AcceptForkPullRequestDeployment`

- Accepts a deployment for a specific commit from a forked-repository pull request. Each commit must be accepted before it can be deployed to a preview environment.
- HTTP: `POST /apps/{AppName}/fork-pr-authorizations`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `accept_fork_pull_request_deployment` (client `amplifygen3`)
- IAM actions: `amplifygen3:AcceptForkPullRequestDeployment`
- Idempotent

Request (`AcceptForkPullRequestDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | yes | length 1..40 | The name of the environment. |
| `CommitSha` | string | body | yes | length 40..40; pattern `^[0-9a-f]{40}$` | The full commit SHA in the forked-repository pull request to accept. |
| `PullRequestNumber` | string | body | no | length 1..16; pattern `^[0-9]+$` | The number of the forked-repository pull request. |

Response (`AcceptForkPullRequestDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Outcome` | [ForkPullRequestAcceptanceOutcome](shapes-1.md#forkpullrequestacceptanceoutcome) | body |  | The outcome of the request. Indicates whether the commit was newly accepted or had already been accepted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CancelGradualRollout`

- Cancels an in-progress gradual rollout for an alias of an environment and returns traffic to the previous deployment.
- HTTP: `POST /apps/{AppName}/environments/{EnvironmentName}/aliases/{AliasName}/rollout/cancel`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `cancel_gradual_rollout` (client `amplifygen3`)
- IAM actions: `amplifygen3:CancelGradualRollout`

Request (`CancelGradualRolloutRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `AliasName` | string | uri | yes | length 2..128; pattern `^[a-z0-9][a-z0-9-]*[a-z0-9]$` | The name of the alias. |

Response (`CancelGradualRolloutResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateApp`

- Creates a new Amplify Gen 3 app.
- HTTP: `POST /apps`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateApp`, `amplifygen3:TagResource`, `iam:PassRole`

Request (`CreateAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | body | yes | length 1..40 | The name of the app. |
| `SourceConfig` | [AppSourceConfigRequest](shapes-1.md#appsourceconfigrequest) | body | no |  | The source repository configuration for the app. |
| `Web` | [AppWebConfigRequest](shapes-1.md#appwebconfigrequest) | body | no |  | The web hosting settings for the app. |
| `Backend` | [AppBackendRequest](shapes-1.md#appbackendrequest) | body | no |  | The backend settings for the app. Omit this for a frontend-only app. |
| `DefaultEnvironmentsConfiguration` | list<[DefaultEnvironmentConfiguration](shapes-1.md#defaultenvironmentconfiguration)> | body | yes | length 2..2 | The settings for the Production and Preview environments that Amplify creates for the app. Specify one entry for each environment. |
| `Tags` | map<string, string> | body | no |  | The tags to apply to the resource. |

Response (`CreateAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the app. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDeployment`

- Creates a deployment for an environment of a Gen 3 app.
- HTTP: `POST /apps/{AppName}/environments/{EnvironmentName}/deployments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_deployment` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateDeployment`, `amplifygen3:TagResource`

Request (`CreateDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `SourceConfig` | [DeploymentSourceConfigRequest](shapes-2.md#deploymentsourceconfigrequest) | body | no |  | The source to deploy. |
| `Description` | string | body | no | length 0..256 | The description of the deployment. |
| `Tags` | map<string, string> | body | no |  | The tags to apply to the resource. |
| `BranchArn` | string | body | no | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch to deploy to. This applies only to an app with a backend. The branch must belong to the same app and environment. In the Production environment, it must be the production branch. If you omit this, Amplify chooses the branch and creates it if it doesn't exist. |
| `PublishableKeyAction` | [PublishableKeyAction](shapes-1.md#publishablekeyaction) | body | no |  | Specifies what the deployment does with the branch's publishable key, for an app with a backend. CREATE_NEW creates a new key that this deployment and later deployments use. The previous key stays active until you revoke it with RevokeApiKey. REUSE, the default, uses the branch's current key. |

Response (`CreateDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |
| `DeploymentArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the deployment. |
| `Status` | [DeploymentStatus](shapes-1.md#deploymentstatus) | body |  | The status of the deployment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`RoleNotAssumableException`](shapes-2.md#rolenotassumableexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDomainAssociation`

- Creates a domain association that connects a custom domain to a Gen 3 app.
- HTTP: `POST /apps/{AppName}/domains` (success 201)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_domain_association` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateDomainAssociation`, `amplifygen3:TagResource`

Request (`CreateDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `DomainName` | string | body | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |
| `Routing` | [Routing](shapes-2.md#routing) | body | yes |  | The routing configuration for the domain. |
| `DnsManagementType` | [DnsManagementType](shapes-1.md#dnsmanagementtype) | body | yes |  | How DNS records for the domain are managed. |
| `Tags` | map<string, string> | body | no |  | The tags to apply to the resource. |

Response (`CreateDomainAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainAssociationArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the domain association. |
| `DomainStatus` | [DomainAssociationStatus](shapes-1.md#domainassociationstatus) | body |  | The status of the domain association. |
| `DnsRecords` | list<[DnsRecord](shapes-1.md#dnsrecord)> | body |  | The DNS records that must be configured for the domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateEnvironment`

- Creates an environment for a Gen 3 app.
- HTTP: `POST /apps/{AppName}/environments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_environment` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateEnvironment`, `amplifygen3:TagResource`, `iam:PassRole`

Request (`CreateEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | yes | length 1..40 | The name of the environment. |
| `EnvironmentRoleArn` | string | body | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role for the environment. |
| `EnvironmentRolePermissionMode` | [EnvironmentRolePermissionMode](shapes-1.md#environmentrolepermissionmode) | body | no |  | The permission mode for the environment's IAM role. |
| `SourceConfig` | [EnvironmentSourceConfigRequest](shapes-1.md#environmentsourceconfigrequest) | body | no |  | The source configuration for the environment. |
| `GradualRolloutConfig` | [GradualRolloutConfig](shapes-2.md#gradualrolloutconfig) | body | no |  | The gradual rollout settings for the environment. |
| `Tags` | map<string, string> | body | no |  | The tags to apply to the resource. |
| `Web` | [EnvironmentWebConfigRequest](shapes-2.md#environmentwebconfigrequest) | body | no |  | The web hosting settings for the environment. |
| `NetworkConfig` | [EnvironmentNetworkConfigRequest](shapes-1.md#environmentnetworkconfigrequest) | body | no |  | The VPC network configuration for the environment. |
| `Backend` | [EnvironmentBackendConfigRequest](shapes-1.md#environmentbackendconfigrequest) | body | no |  | The backend settings for the environment. You can specify this only when the app has a backend. If you omit this, the default authentication settings and the plan's default database settings are used. |

Response (`CreateEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIntegrationConfiguration`

- Creates an integration configuration that makes an external resource available to app environments. Amplify Gen 3 handles IAM permissions and credential management automatically, so there are no role assumptions in your application code.
- HTTP: `POST /integration-configurations`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_integration_configuration` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateIntegrationConfiguration`, `amplifygen3:TagResource`
- Idempotent

Request (`CreateIntegrationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IntegrationName` | string | body | yes | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |
| `IntegrationTypeId` | string | body | yes | length 1..256 | The ID of the integration type. |
| `ResourceConfiguration` | [ResourceConfiguration](shapes-2.md#resourceconfiguration) | body | no |  | The resource configuration for the integration. |
| `Tags` | map<string, string> | body | no |  | The tags to apply to the resource. |
| `EnvironmentVariables` | list<[IntegrationEnvironmentVariableInput](shapes-1.md#integrationenvironmentvariableinput)> | body | no | length ..50 | The environment variables. |

Response (`CreateIntegrationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the integration configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIntegrationConnection`

- Creates a connection between an integration configuration and an environment.
- HTTP: `POST /integration-connections`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_integration_connection` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateIntegrationConnection`

Request (`CreateIntegrationConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IntegrationArn` | string | body | yes | length 1..2048 | The Amazon Resource Name (ARN) of the integration configuration to connect. |
| `EnvironmentArn` | string | body | yes | length 1..512 | The Amazon Resource Name (ARN) of the environment to connect the integration to. |

Response (`CreateIntegrationConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionId` | string | body | length 1..64 | The ID of the integration connection. |
| `IntegrationName` | string | body | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateNetworkConnector`

- Creates a network connector that provides a Gen 3 app with access to a virtual private cloud (VPC).
- HTTP: `POST /network-connectors`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_network_connector` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateNetworkConnector`, `amplifygen3:TagResource`, `iam:PassRole`

Request (`CreateNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkConnectorName` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |
| `SubnetIds` | list<string> | body | yes | length 1..16 | The IDs of the subnets for the network connector. The network connector uses the virtual private cloud (VPC) that the subnets belong to. |
| `SecurityGroupIds` | list<string> | body | yes | length 1..5 | The IDs of the security groups for the network connector. |
| `NetworkConnectorRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role for the network connector. |
| `Tags` | map<string, string> | body | no |  | The tags to apply to the resource. |

Response (`CreateNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [NetworkConnectorStatus](shapes-1.md#networkconnectorstatus) | body |  | The status of the network connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSourceUpload`

- Creates a source upload and returns a presigned URL for uploading application source artifacts from .zip files.
- HTTP: `POST /source-uploads`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_source_upload` (client `amplifygen3`)
- IAM actions: `amplifygen3:CreateSourceUpload`

Request (`CreateSourceUploadRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ZipUpload` | [ZipUploadRequest](shapes-2.md#zipuploadrequest) | body | yes |  | The .zip file to upload as the source. |

Response (`CreateSourceUploadResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SourceUploadId` | string | body | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |
| `ZipUpload` | [ZipUpload](shapes-2.md#zipupload) | body |  | The upload details, including the presigned URL for uploading the .zip file. |
| `UploadExpiresAt` | timestamp | body |  | The time at which the upload expires. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAlias`

- Deletes an alias for an environment of a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/environments/{EnvironmentName}/aliases/{AliasName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_alias` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteAlias`
- Idempotent

Request (`DeleteAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `AliasName` | string | uri | yes | length 2..128; pattern `^[a-z0-9][a-z0-9-]*[a-z0-9]$` | The name of the alias. |

Response (`DeleteAliasResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteApp`

- Deletes a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteApp`
- Idempotent

Request (`DeleteAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |

Response (`DeleteAppResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteBackendFromApp`

- Removes the backend from an app. The app remains as a frontend-only app. The request returns after the backend is detached from the app, and the backend and its branches are deleted asynchronously. This permanently deletes the backend's data. If the app has no backend, the request succeeds.
- HTTP: `DELETE /apps/{AppName}/backend`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_backend_from_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteBackendFromApp`
- Idempotent

Request (`DeleteBackendFromAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |

Response (`DeleteBackendFromAppResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteBranch`

- Deletes a branch of an environment and its data. The deletion happens asynchronously. You can't delete the production branch. You can delete other branches even while deployments use them.
- HTTP: `DELETE /apps/{AppName}/environments/{EnvironmentName}/branches/{BranchName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_branch` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteBranch`
- Idempotent

Request (`DeleteBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `BranchName` | string | uri | yes | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch to delete. |

Response (`DeleteBranchResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDeployment`

- Deletes a deployment for an environment of a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/environments/{EnvironmentName}/deployments/{DeploymentId}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_deployment` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteDeployment`
- Idempotent

Request (`DeleteDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `DeploymentId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |

Response (`DeleteDeploymentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDomainAssociation`

- Deletes a domain association for a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/domains/{DomainName}` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_domain_association` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteDomainAssociation`
- Idempotent

Request (`DeleteDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `DomainName` | string | uri | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |

Response (`DeleteDomainAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [DomainAssociationStatus](shapes-1.md#domainassociationstatus) | body |  | The status of the domain association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteEnvironment`

- Deletes an environment for a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/environments/{EnvironmentName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_environment` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |

Response (`DeleteEnvironmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteEnvironmentVariables`

- Deletes environment variables for an environment of a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/environments/{EnvironmentName}/environment-variables`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_environment_variables` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteEnvironmentVariables`
- Idempotent

Request (`DeleteEnvironmentVariablesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `Keys` | list<string> | query `keys` | yes | length 1.. | The keys of the environment variables to delete. |

Response (`DeleteEnvironmentVariablesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteGitConnection`

- Deletes a Git connection, so that the service can no longer access repositories through it. This operation doesn't remove the app installation or authorization from your Git provider account. To remove them, use your Git provider's settings. If the connection doesn't exist, the operation succeeds and does nothing.
- HTTP: `DELETE /git-connections/connections` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_git_connection` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteGitConnection`
- Idempotent

Request (`DeleteGitConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | query `provider` | yes |  | The Git provider. |
| `Owner` | string | query `owner` | yes | length 1..255 | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, specify the user or organization name.<br>- For GitLab, specify the user name.<br>To get this value, call ListGitConnections. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIdentityProviderConfig`

- Deletes the identity provider configuration for a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/identity-provider-config`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_identity_provider_config` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteIdentityProviderConfig`
- Idempotent

Request (`DeleteIdentityProviderConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |

Response (`DeleteIdentityProviderConfigResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIntegrationConfiguration`

- Deletes an integration configuration.
- HTTP: `DELETE /integration-configurations/{IntegrationName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_integration_configuration` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteIntegrationConfiguration`
- Idempotent

Request (`DeleteIntegrationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IntegrationName` | string | uri | yes | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |

Response (`DeleteIntegrationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIntegrationConnection`

- Deletes an integration connection.
- HTTP: `DELETE /integration-connections/{ConnectionId}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_integration_connection` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteIntegrationConnection`
- Idempotent

Request (`DeleteIntegrationConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes | length 1..64 | The ID of the integration connection. |

Response (`DeleteIntegrationConnectionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteNetworkConnector`

- Deletes a network connector.
- HTTP: `DELETE /network-connectors/{NetworkConnectorName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_network_connector` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteNetworkConnector`
- Idempotent

Request (`DeleteNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkConnectorName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |

Response (`DeleteNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [NetworkConnectorStatus](shapes-1.md#networkconnectorstatus) | body |  | The status of the network connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSourceUpload`

- Deletes a source upload.
- HTTP: `DELETE /source-uploads/{SourceUploadId}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_source_upload` (client `amplifygen3`)
- IAM actions: `amplifygen3:DeleteSourceUpload`
- Idempotent

Request (`DeleteSourceUploadRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceUploadId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisableAccessControl`

- Disables access control for an environment of a Gen 3 app.
- HTTP: `DELETE /apps/{AppName}/environments/{EnvironmentName}/access-control`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `disable_access_control` (client `amplifygen3`)
- IAM actions: `amplifygen3:DisableAccessControl`
- Idempotent

Request (`DisableAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |

Response (`DisableAccessControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `EnableAccessControl`

- Enables access control for an environment of a Gen 3 app so that only authorized users can access it.
- HTTP: `POST /apps/{AppName}/environments/{EnvironmentName}/access-control`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `enable_access_control` (client `amplifygen3`)
- IAM actions: `amplifygen3:EnableAccessControl`

Request (`EnableAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `Scope` | [AccessControlScope](shapes-1.md#accesscontrolscope) | body | no |  | The scope that the access control configuration applies to. |
| `Rule` | [AccessControlRule](shapes-1.md#accesscontrolrule) | body | no |  | The rule that determines which users are granted access. |
| `ClientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`EnableAccessControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [AccessControlStatus](shapes-1.md#accesscontrolstatus) | body |  | The status of the access control configuration. |
| `StatusReason` | string | body |  | The reason for the status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAccessControl`

- Retrieves the access control configuration for an environment of a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/access-control`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_access_control` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetAccessControl`
- Read-only

Request (`GetAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |

Response (`GetAccessControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | body | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | length 1..40 | The name of the environment. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | body |  | The type of identity provider. |
| `Scope` | [AccessControlScope](shapes-1.md#accesscontrolscope) | body |  | The scope that the access control configuration applies to. |
| `Rule` | [AccessControlRule](shapes-1.md#accesscontrolrule) | body |  | The rule that determines which users are granted access. |
| `Status` | [AccessControlStatus](shapes-1.md#accesscontrolstatus) | body |  | The status of the access control configuration. |
| `StatusReason` | string | body |  | The reason for the status. |
| `EnabledAt` | timestamp | body |  | The time at which access control was enabled for the environment. |
| `UpdatedAt` | timestamp | body |  | The time at which the access control configuration was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAlias`

- Retrieves an alias for an environment of a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/aliases/{AliasName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_alias` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetAlias`
- Read-only

Request (`GetAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `AliasName` | string | uri | yes | length 2..128; pattern `^[a-z0-9][a-z0-9-]*[a-z0-9]$` | The name of the alias. |

Response (`GetAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | body | length 2..128; pattern `^[a-z0-9][a-z0-9-]*[a-z0-9]$` | The name of the alias. |
| `AliasArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the alias. |
| `Type` | [AliasType](shapes-1.md#aliastype) | body |  | The type of the alias. |
| `Url` | string | body | length 1..2048 | The URL of the alias. |
| `RoutingConfig` | list<[RoutingConfigEntry](shapes-2.md#routingconfigentry)> | body | length 1..1 | The traffic routing configuration. |
| `GradualRolloutConfig` | [GradualRolloutConfig](shapes-2.md#gradualrolloutconfig) | body |  | The gradual rollout settings. |
| `GradualRolloutState` | [GradualRolloutState](shapes-2.md#gradualrolloutstate) | body |  | The current state of the gradual rollout. |
| `CreatedAt` | timestamp | body |  | The time at which the alias was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the alias was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetApiKey`

- Returns an API key for a branch, including the key value. The key value is a credential. Store it securely and don't log it.
- HTTP: `GET /branches/api-keys/{ApiKeyId}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_api_key` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetApiKey`
- Read-only

Request (`GetApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BranchArn` | string | query `branchArn` | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch that the API key belongs to. |
| `ApiKeyId` | string | uri | yes | length 1..64 | The ID of the API key to return. |

Response (`GetApiKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiKey` | string | body | length 1..4096; sensitive | The value of the API key. The key value is a credential. Store it securely and don't log it. |
| `ApiKeyId` | string | body | length 1..64 | The ID of the API key. Use the ID to identify the key when you list or revoke keys. |
| `CreatedAt` | timestamp | body |  | The time at which the API key was created. The value is in ISO-8601 format. |
| `Status` | [ApiKeyStatus](shapes-1.md#apikeystatus) | body |  | The status of the API key. |
| `UpdatedAt` | timestamp | body |  | The time at which the API key was last updated. The value is in ISO-8601 format. For a key that was never updated, this is the same as the creation time. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetApp`

- Retrieves a Gen 3 app.
- HTTP: `GET /apps/{AppName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetApp`
- Read-only

Request (`GetAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |

Response (`GetAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | body | length 1..40 | The name of the app. |
| `AppArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the app. |
| `SourceConfig` | [AppSourceConfig](shapes-1.md#appsourceconfig) | body |  | The source configuration for the app. |
| `Web` | [AppWebConfig](shapes-1.md#appwebconfig) | body |  | The web hosting settings for the app. |
| `Backend` | [AppBackend](shapes-1.md#appbackend) | body |  | The backend settings for the app. Present only when the app has a backend. |
| `WafConfigs` | list<[WafConfig](shapes-2.md#wafconfig)> | body | length 1..1 | A list of the app's AWS WAF configurations. Omitted when the app has no web ACL association. |
| `CreatedAt` | timestamp | body |  | The time at which the app was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the app was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetBranch`

- Returns information about a branch of an environment.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/branches/{BranchName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_branch` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetBranch`
- Read-only

Request (`GetBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `BranchName` | string | uri | yes | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch. |

Response (`GetBranchResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | body | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | length 1..40 | The name of the environment. |
| `BranchName` | string | body | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch. |
| `BranchArn` | string | body | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch. |
| `GitBranchName` | string | body | length 1..1024 | The name of the Git branch that the branch was created for. Present only for a branch that was created for a Git branch. |
| `CreatedAt` | timestamp | body |  | The time at which the branch was created. The value is in ISO-8601 format. |
| `Backend` | [BranchBackend](shapes-1.md#branchbackend) | body |  | The backend of the branch. If Amplify can't read the state of the backend, the request fails. |
| `SourceBranch` | [RestoreSourceBranch](shapes-2.md#restoresourcebranch) | body |  | The branch that this branch was restored from, and the point in time it was restored to. Present only for a branch that was created by RestoreBranch. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDeployment`

- Retrieves a deployment for an environment of a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/deployments/{DeploymentId}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_deployment` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetDeployment`
- Read-only

Request (`GetDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `DeploymentId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |

Response (`GetDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | body | length 1..40 | The name of the app. |
| `DeploymentId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |
| `DeploymentArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the deployment. |
| `EnvironmentName` | string | body | length 1..40 | The name of the environment. |
| `SourceConfig` | [DeploymentSourceConfig](shapes-2.md#deploymentsourceconfig) | body |  | The source configuration for the deployment. |
| `Description` | string | body | length 0..256 | The description of the deployment. |
| `Status` | [DeploymentStatus](shapes-1.md#deploymentstatus) | body |  | The status of the deployment. |
| `DomainName` | string | body | length 1..256 | The fully qualified domain name. |
| `Aliases` | list<[AliasSummary](shapes-2.md#aliassummary)> | body |  | The aliases. |
| `EnvironmentVariables` | list<[EnvironmentVariableOutput](shapes-1.md#environmentvariableoutput)> | body |  | The environment variables. |
| `CreatedAt` | timestamp | body |  | The time at which the deployment was created. The value is in ISO-8601 format. |
| `StartedAt` | timestamp | body |  | The time at which processing started. The value is in ISO-8601 format. |
| `EndedAt` | timestamp | body |  | The time at which processing ended. The value is in ISO-8601 format. |
| `ExpiredAt` | timestamp | body |  | The time at which the deployment expired. The value is in ISO-8601 format. |
| `StatusReason` | string | body | length ..1000 | The reason for the status. |
| `StatusReasonCode` | [DeploymentStatusReasonCode](shapes-1.md#deploymentstatusreasoncode) | body |  | A code that identifies the reason for the status. |
| `SessionPolicy` | string | body | length ..2048 | The IAM session policy, as a JSON document, that the app's runtime was scoped to for this deployment. |
| `Branch` | [DeploymentBranch](shapes-1.md#deploymentbranch) | body |  | The branch that the deployment ran against. Present after the deployment's branch exists. |
| `Backend` | [DeploymentBackend](shapes-1.md#deploymentbackend) | body |  | The backend settings that the deployment captured when it was created. Present only when the app has a backend. |
| `Steps` | [DeploymentSteps](shapes-1.md#deploymentsteps) | body |  | The steps of the deployment. Each step that applies to the deployment is present from the time that the deployment is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDomainAssociation`

- Retrieves a domain association for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/domains/{DomainName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_domain_association` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetDomainAssociation`
- Read-only

Request (`GetDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `DomainName` | string | uri | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |

Response (`GetDomainAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainAssociationArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the domain association. |
| `DomainName` | string | body | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |
| `AppName` | string | body | length 1..40 | The name of the app. |
| `Routing` | [Routing](shapes-2.md#routing) | body |  | The routing configuration for the domain. |
| `DnsManagementType` | [DnsManagementType](shapes-1.md#dnsmanagementtype) | body |  | How DNS records for the domain are managed. |
| `DomainStatus` | [DomainAssociationStatus](shapes-1.md#domainassociationstatus) | body |  | The status of the domain association. |
| `StatusReasonCode` | [DomainStatusReasonCode](shapes-1.md#domainstatusreasoncode) | body |  | A code that identifies the reason for the status. |
| `StatusMessage` | string | body |  | A message describing the status. |
| `OwnershipVerificationStatus` | [OwnershipVerificationStatus](shapes-1.md#ownershipverificationstatus) | body |  | The status of domain ownership verification. |
| `CertificateStatus` | [CertificateStatus](shapes-1.md#certificatestatus) | body |  | The status of the domain's TLS certificate. |
| `DnsRecords` | list<[DnsRecord](shapes-1.md#dnsrecord)> | body |  | The DNS records that must be configured for the domain. |
| `CreatedAt` | timestamp | body |  | The time at which the domain association was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the domain association was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDomainConnectUrl`

- Retrieves a signed URL you can use to configure DNS for a custom domain through a supported registrar.
- HTTP: `GET /apps/{AppName}/domains/{DomainName}/domain-connect`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_domain_connect_url` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetDomainConnectUrl`
- Read-only

Request (`GetDomainConnectUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `DomainName` | string | uri | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The domain name. |
| `CallbackUrl` | string | query `callbackUrl` | no | length 1..2048; pattern `^https://[^\s\p{C}]+$` | The URL to return to after the registrar setup completes. |

Response (`GetDomainConnectUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DomainConnectStatus](shapes-1.md#domainconnectstatus) | body |  | Whether one-click setup is available for the domain's registrar. |
| `SignedRedirectUrl` | string | body | length 1..2048 | The signed URL that starts the registrar setup. Present only when one-click setup is available. |
| `ProviderId` | string | body | length 1..256 | The identifier of the domain's registrar. |
| `ProviderDisplayName` | string | body | length 1..256 | The display name of the domain's registrar. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetEnvironment`

- Retrieves an environment for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_environment` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetEnvironment`
- Read-only

Request (`GetEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |

Response (`GetEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | body | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | length 1..40 | The name of the environment. |
| `EnvironmentArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the environment. |
| `Type` | [EnvironmentType](shapes-1.md#environmenttype) | body |  | The type of the environment. |
| `EnvironmentRoleArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role for the environment. |
| `EnvironmentRolePermissionMode` | [EnvironmentRolePermissionMode](shapes-1.md#environmentrolepermissionmode) | body |  | The permission mode for the environment's IAM role. |
| `SourceConfig` | [EnvironmentSourceConfig](shapes-1.md#environmentsourceconfig) | body |  | The source configuration for the environment. |
| `WafLogConfigs` | list<[WafLogConfig](shapes-2.md#waflogconfig)> | body | length 1..1 | A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration. |
| `GradualRolloutConfig` | [GradualRolloutConfig](shapes-2.md#gradualrolloutconfig) | body |  | The gradual rollout settings. |
| `Web` | [EnvironmentWebConfig](shapes-2.md#environmentwebconfig) | body |  | The web hosting settings for the environment. |
| `Backend` | [EnvironmentBackend](shapes-1.md#environmentbackend) | body |  | The backend settings for the environment. Database is present only when the app has a backend. Auth is present whenever it is stored. |
| `NetworkConfig` | [EnvironmentNetworkConfig](shapes-1.md#environmentnetworkconfig) | body |  | The VPC network configuration for the environment. |
| `CreatedAt` | timestamp | body |  | The time at which the environment was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the environment was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetEnvironmentsForNetworkConnector`

- Returns a list of the environments that have a network connector.
- HTTP: `GET /network-connectors/{NetworkConnectorName}/environments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_environments_for_network_connector` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetEnvironmentsForNetworkConnector`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConnectorReferences`, pageSize `MaxResults`
- Read-only

Request (`GetEnvironmentsForNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkConnectorName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`GetEnvironmentsForNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorReferences` | list<[ConnectorReferenceSummary](shapes-1.md#connectorreferencesummary)> | body |  | The environments that use the network connector. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFile`

- Gets the contents of a file from a repository branch. Files can be up to 1 MiB. The AWS Management Console uses this operation when you create an app from a repository. To view files in detail, use your Git provider.
- HTTP: `GET /git-connections/file`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_file` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetFile`
- Read-only

Request (`GetFileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | query `provider` | yes |  | The Git provider. |
| `Owner` | string | query `owner` | yes | length 1..255 | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, specify the user or organization name.<br>- For GitLab, specify the user name.<br>To get this value, call ListGitConnections. |
| `RepositoryName` | string | query `repositoryName` | no | length 1..255 | The name of the repository, which is the last segment of RepositoryPath. |
| `RepositoryPath` | string | query `repositoryPath` | yes | length 1..1024 | The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories. |
| `FilePath` | string | query `filePath` | yes | length 1..4096 | The path of the file, relative to the root of the repository, for example package.json. |
| `Branch` | string | query `branch` | yes | length 1..1024 | The name of the branch to read from. |

Response (`GetFileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FilePath` | string | body |  | The path of the file that was returned. |
| `Content` | blob | body |  | The contents of the file. |
| `Sha` | string | body |  | The Git object ID (blob SHA) of the file's contents. It changes whenever the file's contents change. |
| `Size` | long | body |  | The size of the file, in bytes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`GitConnectionDisconnectedException`](shapes-1.md#gitconnectiondisconnectedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFolder`

- Lists the files and subfolders directly inside a folder of a repository branch. The AWS Management Console uses this operation when you create an app from a repository. To browse a repository in detail, use your Git provider.
- HTTP: `GET /git-connections/folder`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_folder` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetFolder`
- Read-only

Request (`GetFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | query `provider` | yes |  | The Git provider. |
| `Owner` | string | query `owner` | yes | length 1..255 | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, specify the user or organization name.<br>- For GitLab, specify the user name.<br>To get this value, call ListGitConnections. |
| `RepositoryName` | string | query `repositoryName` | no | length 1..255 | The name of the repository, which is the last segment of RepositoryPath. |
| `RepositoryPath` | string | query `repositoryPath` | yes | length 1..1024 | The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories. |
| `FolderPath` | string | query `folderPath` | yes | length 1..4096 | The path of the folder, relative to the root of the repository, for example src/app. To list the root of the repository, use /. |
| `Branch` | string | query `branch` | yes | length 1..1024 | The name of the branch to read from. |

Response (`GetFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FolderPath` | string | body |  | The path of the folder that was listed. |
| `SubFolders` | list<[FolderReference](shapes-1.md#folderreference)> | body |  | The folders directly inside the folder. |
| `Files` | list<[FileReference](shapes-1.md#filereference)> | body |  | The files directly inside the folder. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`GitConnectionDisconnectedException`](shapes-1.md#gitconnectiondisconnectedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIdentityProviderConfig`

- Retrieves the identity provider configuration for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/identity-provider-config`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_identity_provider_config` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetIdentityProviderConfig`
- Read-only

Request (`GetIdentityProviderConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |

Response (`GetIdentityProviderConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | body | length 1..40 | The name of the app. |
| `IdentityProviderName` | string | body | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9_-]*$` | The name of the identity provider. |
| `IdentityProviderConfig` | [IdentityProviderConfig](shapes-1.md#identityproviderconfig) | body |  | The identity provider configuration. |
| `Status` | [IdentityProviderStatus](shapes-1.md#identityproviderstatus) | body |  | The status of the identity provider configuration. |
| `StatusReason` | string | body |  | The reason for the status. |
| `CreatedAt` | timestamp | body |  | The time at which the identity provider configuration was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the identity provider configuration was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIntegrationConfiguration`

- Retrieves an integration configuration.
- HTTP: `GET /integration-configurations/{IntegrationName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_integration_configuration` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetIntegrationConfiguration`
- Read-only

Request (`GetIntegrationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IntegrationName` | string | uri | yes | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |

Response (`GetIntegrationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntegrationName` | string | body | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |
| `IntegrationArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the integration. |
| `IntegrationTypeId` | string | body | length 1..256 | The ID of the integration type. |
| `ResourceConfiguration` | [ResourceConfiguration](shapes-2.md#resourceconfiguration) | body |  | The resource configuration for the integration. |
| `CreatedAt` | timestamp | body |  | The time at which the integration configuration was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the integration configuration was last updated. The value is in ISO-8601 format. |
| `EnvironmentVariables` | list<[IntegrationEnvironmentVariable](shapes-1.md#integrationenvironmentvariable)> | body |  | The environment variables. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIntegrationConnection`

- Retrieves an integration connection.
- HTTP: `GET /integration-connections/{ConnectionId}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_integration_connection` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetIntegrationConnection`
- Read-only

Request (`GetIntegrationConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes | length 1..64 | The ID of the integration connection. |

Response (`GetIntegrationConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionId` | string | body | length 1..64 | The ID of the integration connection. |
| `IntegrationName` | string | body | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |
| `IntegrationArn` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the integration. |
| `EnvironmentArn` | string | body | length 1..512 | The Amazon Resource Name (ARN) of the environment. |
| `CreatedAt` | timestamp | body |  | The time at which the integration connection was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the integration connection was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetNetworkConnector`

- Retrieves a network connector.
- HTTP: `GET /network-connectors/{NetworkConnectorName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_network_connector` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetNetworkConnector`
- Read-only

Request (`GetNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkConnectorName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |

Response (`GetNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkConnectorName` | string | body | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |
| `NetworkConnectorArn` | string | body | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the network connector. |
| `SubnetIds` | list<string> | body | length 1..16 | The IDs of the subnets. |
| `SecurityGroupIds` | list<string> | body | length 1..5 | The IDs of the security groups. |
| `NetworkConnectorRoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role for the network connector. |
| `Status` | [NetworkConnectorStatus](shapes-1.md#networkconnectorstatus) | body |  | The status of the network connector. |
| `StatusReason` | string | body |  | The reason for the status. |
| `CreatedAt` | timestamp | body |  | The time at which the network connector was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | body |  | The time at which the network connector was last updated. The value is in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRestoreWindow`

- Returns the point-in-time restore window for the production branch. The window is the range of times that you can specify in a RestoreBranch request. The latest restorable time advances continuously. If no restore window is available yet, for example because the production branch has no completed deployment, the response omits both times.
- HTTP: `GET /branches/restore-window`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_restore_window` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetRestoreWindow`
- Read-only

Request (`GetRestoreWindowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BranchArn` | string | query `branchArn` | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored. |

Response (`GetRestoreWindowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EarliestRestorableTime` | timestamp | body |  | The earliest time that you can restore the production branch to. Absent when no restore window is available yet. |
| `LatestRestorableTime` | timestamp | body |  | The latest time that you can restore the production branch to. Absent when no restore window is available yet. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSourceUpload`

- Retrieves a source upload.
- HTTP: `GET /source-uploads/{SourceUploadId}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_source_upload` (client `amplifygen3`)
- IAM actions: `amplifygen3:GetSourceUpload`
- Read-only

Request (`GetSourceUploadRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceUploadId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |

Response (`GetSourceUploadResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SourceUploadId` | string | body | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |
| `ZipUpload` | [ZipUpload](shapes-2.md#zipupload) | body |  | The .zip file upload information. |
| `CreatedAt` | timestamp | body |  | The time at which the source upload was created. The value is in ISO-8601 format. |
| `UploadExpiresAt` | timestamp | body |  | The time at which the upload expires. The value is in ISO-8601 format. |
| `SizeInBytes` | long | body | range 0.. | The size of the source upload, in bytes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAccessControls`

- Returns a list of the access control configurations for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/access-controls`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_access_controls` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListAccessControls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AccessControls`, pageSize `MaxResults`
- Read-only

Request (`ListAccessControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListAccessControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessControls` | list<[AccessControlSummary](shapes-1.md#accesscontrolsummary)> | body |  | The access control configurations. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAliases`

- Returns a list of the aliases for an environment of a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/aliases`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_aliases` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListAliases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Aliases`, pageSize `MaxResults`
- Read-only

Request (`ListAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |

Response (`ListAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Aliases` | list<[AliasSummary](shapes-2.md#aliassummary)> | body |  | The aliases. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListApiKeys`

- Returns a list of the API keys for a branch. The response includes only the metadata for each key, not the key value. To get the value of a key, use GetApiKey.
- HTTP: `GET /branches/api-keys`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_api_keys` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListApiKeys`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ApiKeys`, pageSize `MaxResults`
- Read-only

Request (`ListApiKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BranchArn` | string | query `branchArn` | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch to list the API keys for. |
| `Status` | [ApiKeyStatus](shapes-1.md#apikeystatus) | query `status` | no |  | The status to filter by. If you specify a status, the response includes only the keys that have that status. If you omit this, the response includes keys in every status. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListApiKeysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiKeys` | list<[ApiKeySummary](shapes-1.md#apikeysummary)> | body | length ..1000 | The API keys for the branch. Each item includes the key's metadata, not its value. |
| `NextToken` | string | body | length 1..2000 | The pagination token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListApps`

- Returns a list of the existing Gen 3 apps.
- HTTP: `GET /apps`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_apps` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Apps`, pageSize `MaxResults`
- Read-only

Request (`ListAppsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListAppsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Apps` | list<[AppSummary](shapes-1.md#appsummary)> | body |  | The Gen 3 apps. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListBranches`

- Returns a list of the branches for an environment.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/branches`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_branches` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListBranches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Branches`, pageSize `MaxResults`
- Read-only

Request (`ListBranchesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |

Response (`ListBranchesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Branches` | list<[BranchSummary](shapes-2.md#branchsummary)> | body | length ..1000 | The branches for the environment. |
| `NextToken` | string | body | length 1..2000 | The pagination token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDeploymentsForApp`

- Returns a list of the deployments for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/deployments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_deployments_for_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListDeploymentsForApp`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Deployments`, pageSize `MaxResults`
- Read-only

Request (`ListDeploymentsForAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListDeploymentsForAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Deployments` | list<[DeploymentSummary](shapes-2.md#deploymentsummary)> | body |  | The deployments. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDeploymentsForEnvironment`

- Returns a list of the deployments for an environment of a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/deployments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_deployments_for_environment` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListDeploymentsForEnvironment`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Deployments`, pageSize `MaxResults`
- Read-only

Request (`ListDeploymentsForEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListDeploymentsForEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Deployments` | list<[DeploymentSummary](shapes-2.md#deploymentsummary)> | body |  | The deployments. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDomainAssociationsForAccount`

- Returns a list of the domain associations for all Gen 3 apps in the account.
- HTTP: `GET /domains`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_domain_associations_for_account` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListDomainAssociationsForAccount`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DomainAssociations`, pageSize `MaxResults`
- Read-only

Request (`ListDomainAssociationsForAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListDomainAssociationsForAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainAssociations` | list<[DomainAssociationAccountSummary](shapes-2.md#domainassociationaccountsummary)> | body |  | The domain associations. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDomainAssociationsForApp`

- Returns a list of the domain associations for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/domains`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_domain_associations_for_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListDomainAssociationsForApp`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DomainAssociations`, pageSize `MaxResults`
- Read-only

Request (`ListDomainAssociationsForAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListDomainAssociationsForAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainAssociations` | list<[DomainAssociationSummary](shapes-2.md#domainassociationsummary)> | body |  | The domain associations. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListEnvironmentVariables`

- Returns a list of the environment variables for an environment of a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments/{EnvironmentName}/environment-variables`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environment_variables` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListEnvironmentVariables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EnvironmentVariables`, pageSize `MaxResults`
- Read-only

Request (`ListEnvironmentVariablesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListEnvironmentVariablesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentVariables` | list<[EnvironmentVariableOutput](shapes-1.md#environmentvariableoutput)> | body |  | The environment variables. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/amplifygen3/2025-09-18/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
