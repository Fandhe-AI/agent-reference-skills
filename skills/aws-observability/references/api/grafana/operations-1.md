---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json
---

# Amazon Managed Grafana operations (grafana)

## Signature / Usage

Operations of `grafana` (sdkId `grafana`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateLicense`, built from the `smithy.api#http` trait; no values or body.

```http
POST /workspaces/{workspaceId}/licenses/{licenseType} HTTP/1.1
```

## Options / Props

### `AssociateLicense`

- Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use `ENTERPRISE` for the `licenseType`, and pass in a valid Grafana Labs token for the `grafanaToken`. Upgrading to Grafana Enterprise incurs additional fees. For more information, see [Upgrade a workspace to Grafana Enterprise](https://docs.aws.amazon.com/grafana/latest/userguide/upgrade-to-Grafana-Enterprise.html).
- HTTP: `POST /workspaces/{workspaceId}/licenses/{licenseType}` (success 202)
- CLI: `aws grafana associate-license`
- boto3: `associate_license` (client `grafana`)
- IAM actions: `grafana:AssociateLicense`

Request (`AssociateLicenseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to associate the license with. |
| `licenseType` | string | uri | yes |  | The type of license to associate with the workspace.<br>Note:<br>Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials. |
| `grafanaToken` | string | header `Grafana-Token` | no | length 1..36 | A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs account. For more information, see [Link your account with Grafana Labs](https://docs.aws.amazon.com/grafana/latest/userguide/upgrade-to-Grafana-Enterprise.html#AMG-workspace-register-enterprise). |

Response (`AssociateLicenseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure containing data about the workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkspace`

- Creates a workspace. In a workspace, you can create Grafana dashboards and visualizations to analyze your metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server.<br>Don't use `CreateWorkspace` to modify an existing workspace. Instead, use [UpdateWorkspace](https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdateWorkspace.html).
- HTTP: `POST /workspaces` (success 202)
- CLI: `aws grafana create-workspace`
- boto3: `create_workspace` (client `grafana`)
- IAM actions: `grafana:CreateWorkspace`, `grafana:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountAccessType` | string | body | yes |  | Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If you specify `ORGANIZATION`, you must specify which organizational units the workspace can access in the `workspaceOrganizationalUnits` parameter. |
| `clientToken` | string | body | no | pattern `^[!-~]{1,64}$` | A unique, case-sensitive, user-provided identifier to ensure the idempotency of the request. |
| `organizationRoleName` | string | body | no | length 1..2048; sensitive | The name of an IAM role that already exists to use with Organizations to access Amazon Web Services data sources and notification channels in other accounts in an organization. |
| `permissionType` | string | body | yes |  | When creating a workspace through the Amazon Web Services API, CLI or Amazon Web Services CloudFormation, you must manage IAM roles and provision the permissions that the workspace needs to use Amazon Web Services data sources and notification channels.<br>You must also specify a `workspaceRoleArn` for a role that you will manage for the workspace to use when accessing those datasources and notification channels.<br>The ability for Amazon Managed Grafana to create and update IAM roles on behalf of the user is supported only in the Amazon Managed Grafana console, where this value may be set to `SERVICE_MANAGED`.<br>Note:<br>Use only the `CUSTOMER_MANAGED` permission type when creating a workspace with the API, CLI or Amazon Web Services CloudFormation.<br>For more information, see [Amazon Managed Grafana permissions and policies for Amazon Web Services data sources and notification channels](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-manage-permissions.html). |
| `stackSetName` | string | body | no |  | The name of the CloudFormation stack set to use to generate IAM roles to be used for this workspace. |
| `workspaceDataSources` | list<string> | body | no |  | This parameter is for internal use only, and should not be used. |
| `workspaceDescription` | string | body | no | length 0..2048; sensitive | A description for the workspace. This is used only to help you identify this workspace.<br>Pattern: `^[\\p{L}\\p{Z}\\p{N}\\p{P}]{0,2048}$` |
| `workspaceName` | string | body | no | pattern `^[a-zA-Z0-9-._~]{1,255}$`; sensitive | The name for the workspace. It does not have to be unique. |
| `workspaceNotificationDestinations` | list<string> | body | no |  | Specify the Amazon Web Services notification channels that you plan to use in this workspace. Specifying these data sources here enables Amazon Managed Grafana to create IAM roles and permissions that allow Amazon Managed Grafana to use these channels. |
| `workspaceOrganizationalUnits` | list<string> | body | no | sensitive | Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is in an account that is part of an organization. |
| `workspaceRoleArn` | string | body | no | length 1..2048; sensitive | Specified the IAM role that grants permissions to the Amazon Web Services resources that the workspace will view data from, including both data sources and notification channels. You are responsible for managing the permissions for this role as new data sources or notification channels are added. |
| `authenticationProviders` | list<string> | body | yes |  | Specifies whether this workspace uses SAML 2.0, IAM Identity Center, or both to authenticate users for using the Grafana console within a workspace. For more information, see [User authentication in Amazon Managed Grafana](https://docs.aws.amazon.com/grafana/latest/userguide/authentication-in-AMG.html). |
| `tags` | map<string, string> | body | no | length ..50 | The list of tags associated with the workspace. |
| `vpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | body | no |  | The configuration settings for an Amazon VPC that contains data sources for your Grafana workspace to connect to.<br>Note:<br>Connecting to a private VPC is not yet available in the Asia Pacific (Seoul) Region (ap-northeast-2). |
| `configuration` | string | body | no | length 2..65536 | The configuration string for the workspace that you create. For more information about the format and configuration options available, see [Working in your Grafana workspace](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-workspace.html). |
| `networkAccessControl` | [NetworkAccessConfiguration](shapes-1.md#networkaccessconfiguration) | body | no |  | Configuration for network access to your workspace.<br>When this is configured, only listed IP addresses and VPC endpoints will be able to access your workspace. Standard Grafana authentication and authorization will still be required.<br>If this is not configured, or is removed, then all IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be required. |
| `grafanaVersion` | string | body | no | length 1..255 | Specifies the version of Grafana to support in the new workspace. If not specified, defaults to the latest version (for example, 10.4).<br>To get a list of supported versions, use the `ListVersions` operation. |
| `ipAddressType` | string | body | no |  | Specifies whether the workspace supports IPv4 only, or IPv4 and IPv6. Valid values are `IPv4` and `DualStack`. For more information about IP address types, see [Network access control](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-nac.html). |
| `kmsKeyId` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The ID or ARN of the Key Management Service key to use for encrypting workspace data. |

Response (`CreateWorkspaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure containing data about the workspace that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkspaceApiKey`

- Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the workspace's HTTP API. See for available APIs and example requests.<br>Note:<br>In workspaces compatible with Grafana version 9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.
- HTTP: `POST /workspaces/{workspaceId}/apikeys` (success 200)
- CLI: `aws grafana create-workspace-api-key`
- boto3: `create_workspace_api_key` (client `grafana`)
- IAM actions: `grafana:CreateWorkspaceApiKey`

Request (`CreateWorkspaceApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `keyName` | string | body | yes | length 1..100 | Specifies the name of the key. Keynames must be unique to the workspace. |
| `keyRole` | string | body | yes |  | Specifies the permission level of the key.<br>Valid values: `ADMIN`\|`EDITOR`\|`VIEWER` |
| `secondsToLive` | integer | body | yes | range 1..2592000 | Specifies the time in seconds until the key expires. Keys can be valid for up to 30 days. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to create an API key. |

Response (`CreateWorkspaceApiKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `keyName` | string | body | length 1..100 | The name of the key that was created. |
| `key` | string | body | sensitive | The key token. Use this value as a bearer token to authenticate HTTP requests to the workspace. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace that the key is valid for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkspaceServiceAccount`

- Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run automated workloads. After creating the service account with the correct `GrafanaRole` for your use case, use `CreateWorkspaceServiceAccountToken` to create a token that can be used to authenticate and authorize Grafana HTTP API calls.<br>You can only create service accounts for workspaces that are compatible with Grafana version 9 and above.<br>Note:<br>For more information about service accounts, see [Service accounts](https://docs.aws.amazon.com/grafana/latest/userguide/service-accounts.html) in the Amazon Managed Grafana User Guide.<br>For more information about the Grafana HTTP APIs, see [Using Grafana HTTP APIs](https://docs.aws.amazon.com/grafana/latest/userguide/Using-Grafana-APIs.html) in the Amazon Managed Grafana User Guide.
- HTTP: `POST /workspaces/{workspaceId}/serviceaccounts` (success 200)
- CLI: `aws grafana create-workspace-service-account`
- boto3: `create_workspace_service_account` (client `grafana`)
- IAM actions: `grafana:CreateWorkspaceServiceAccount`

Request (`CreateWorkspaceServiceAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128 | A name for the service account. The name must be unique within the workspace, as it determines the ID associated with the service account. |
| `grafanaRole` | string | body | yes |  | The permission level to use for this service account.<br>Note:<br>For more information about the roles and the permissions each has, see [User roles](https://docs.aws.amazon.com/grafana/latest/userguide/Grafana-user-roles.html) in the Amazon Managed Grafana User Guide. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace within which to create the service account. |

Response (`CreateWorkspaceServiceAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The ID of the service account. |
| `name` | string | body |  | The name of the service account. |
| `grafanaRole` | string | body |  | The permission level given to the service account. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The workspace with which the service account is associated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkspaceServiceAccountToken`

- Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given [workspace service account](https://docs.aws.amazon.com/grafana/latest/userguide/service-accounts.html). The service account acts as a user for the API operations, and defines the permissions that are used by the API.<br>Important:<br>When you create the service account token, you will receive a key that is used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again.<br>If you do lose the key, you can delete the token and recreate it to receive a new key. This will disable the initial key.<br>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.
- HTTP: `POST /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens` (success 200)
- CLI: `aws grafana create-workspace-service-account-token`
- boto3: `create_workspace_service_account_token` (client `grafana`)
- IAM actions: `grafana:CreateWorkspaceServiceAccountToken`

Request (`CreateWorkspaceServiceAccountTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128 | A name for the token to create. |
| `secondsToLive` | integer | body | yes | range 1..2592000 | Sets how long the token will be valid, in seconds. You can set the time up to 30 days in the future. |
| `serviceAccountId` | string | uri | yes |  | The ID of the service account for which to create a token. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace the service account resides within. |

Response (`CreateWorkspaceServiceAccountTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceAccountToken` | [ServiceAccountTokenSummaryWithKey](shapes-1.md#serviceaccounttokensummarywithkey) | body |  | Information about the created token, including the key. Be sure to store the key securely. |
| `serviceAccountId` | string | body |  | The ID of the service account where the token was created. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace where the token was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkspace`

- Deletes an Amazon Managed Grafana workspace.
- HTTP: `DELETE /workspaces/{workspaceId}` (success 202)
- CLI: `aws grafana delete-workspace`
- boto3: `delete_workspace` (client `grafana`)
- IAM actions: `grafana:DeleteWorkspace`
- Idempotent

Request (`DeleteWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to delete. |

Response (`DeleteWorkspaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure containing information about the workspace that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkspaceApiKey`

- Deletes a Grafana API key for the workspace.<br>Note:<br>In workspaces compatible with Grafana version 9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.
- HTTP: `DELETE /workspaces/{workspaceId}/apikeys/{keyName}` (success 200)
- CLI: `aws grafana delete-workspace-api-key`
- boto3: `delete_workspace_api_key` (client `grafana`)
- IAM actions: `grafana:DeleteWorkspaceApiKey`

Request (`DeleteWorkspaceApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `keyName` | string | uri | yes | length 1..100 | The name of the API key to delete. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to delete. |

Response (`DeleteWorkspaceApiKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `keyName` | string | body | length 1..100 | The name of the key that was deleted. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace where the key was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkspaceServiceAccount`

- Deletes a workspace service account from the workspace.<br>This will delete any tokens created for the service account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are deleted.<br>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.
- HTTP: `DELETE /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}` (success 200)
- CLI: `aws grafana delete-workspace-service-account`
- boto3: `delete_workspace_service_account` (client `grafana`)
- IAM actions: `grafana:DeleteWorkspaceServiceAccount`

Request (`DeleteWorkspaceServiceAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceAccountId` | string | uri | yes |  | The ID of the service account to delete. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace where the service account resides. |

Response (`DeleteWorkspaceServiceAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceAccountId` | string | body |  | The ID of the service account deleted. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace where the service account was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkspaceServiceAccountToken`

- Deletes a token for the workspace service account.<br>This will disable the key associated with the token. If any automation is currently using the key, it will no longer be authenticated or authorized to perform actions with the Grafana HTTP APIs.<br>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.
- HTTP: `DELETE /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens/{tokenId}` (success 200)
- CLI: `aws grafana delete-workspace-service-account-token`
- boto3: `delete_workspace_service_account_token` (client `grafana`)
- IAM actions: `grafana:DeleteWorkspaceServiceAccountToken`

Request (`DeleteWorkspaceServiceAccountTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tokenId` | string | uri | yes |  | The ID of the token to delete. |
| `serviceAccountId` | string | uri | yes |  | The ID of the service account from which to delete the token. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace from which to delete the token. |

Response (`DeleteWorkspaceServiceAccountTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tokenId` | string | body |  | The ID of the token that was deleted. |
| `serviceAccountId` | string | body |  | The ID of the service account where the token was deleted. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace where the token was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeWorkspace`

- Displays information about one Amazon Managed Grafana workspace.
- HTTP: `GET /workspaces/{workspaceId}` (success 200)
- CLI: `aws grafana describe-workspace`
- boto3: `describe_workspace` (client `grafana`)
- IAM actions: `grafana:DescribeWorkspace`
- Read-only

Request (`DescribeWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to display information about. |

Response (`DescribeWorkspaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure containing information about the workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeWorkspaceAuthentication`

- Displays information about the authentication methods used in one Amazon Managed Grafana workspace.
- HTTP: `GET /workspaces/{workspaceId}/authentication` (success 200)
- CLI: `aws grafana describe-workspace-authentication`
- boto3: `describe_workspace_authentication` (client `grafana`)
- IAM actions: `grafana:DescribeWorkspaceAuthentication`
- Read-only

Request (`DescribeWorkspaceAuthenticationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to return authentication information about. |

Response (`DescribeWorkspaceAuthenticationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authentication` | [AuthenticationDescription](shapes-1.md#authenticationdescription) | body |  | A structure containing information about the authentication methods used in the workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeWorkspaceConfiguration`

- Gets the current configuration string for the given workspace.
- HTTP: `GET /workspaces/{workspaceId}/configuration` (success 200)
- CLI: `aws grafana describe-workspace-configuration`
- boto3: `describe_workspace_configuration` (client `grafana`)
- IAM actions: `grafana:DescribeWorkspaceConfiguration`

Request (`DescribeWorkspaceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to get configuration information for. |

Response (`DescribeWorkspaceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | string | body | length 2..65536 | The configuration string for the workspace that you requested. For more information about the format and configuration options available, see [Working in your Grafana workspace](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-workspace.html). |
| `grafanaVersion` | string | body | length 1..255 | The supported Grafana version for the workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DisassociateLicense`

- Removes the Grafana Enterprise license from a workspace.
- HTTP: `DELETE /workspaces/{workspaceId}/licenses/{licenseType}` (success 202)
- CLI: `aws grafana disassociate-license`
- boto3: `disassociate_license` (client `grafana`)
- IAM actions: `grafana:DisassociateLicense`

Request (`DisassociateLicenseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to remove the Grafana Enterprise license from. |
| `licenseType` | string | uri | yes |  | The type of license to remove from the workspace. |

Response (`DisassociateLicenseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure containing information about the workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPermissions`

- Lists the users and groups who have the Grafana `Admin` and `Editor` roles in this workspace. If you use this operation without specifying `userId` or `groupId`, the operation returns the roles of all users and groups. If you specify a `userId` or a `groupId`, only the roles for that user or group are returned. If you do this, you can specify only one `userId` or one `groupId`.
- HTTP: `GET /workspaces/{workspaceId}/permissions` (success 200)
- CLI: `aws grafana list-permissions`
- boto3: `list_permissions` (client `grafana`)
- IAM actions: `grafana:ListPermissions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `permissions`
- Read-only

Request (`ListPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to include in the response. |
| `nextToken` | string | query `nextToken` | no |  | The token to use when requesting the next set of results. You received this token from a previous `ListPermissions` operation. |
| `userType` | string | query `userType` | no |  | (Optional) If you specify `SSO_USER`, then only the permissions of IAM Identity Center users are returned. If you specify `SSO_GROUP`, only the permissions of IAM Identity Center groups are returned. |
| `userId` | string | query `userId` | no | length 1..47 | (Optional) Limits the results to only the user that matches this ID. |
| `groupId` | string | query `groupId` | no | length 1..47 | (Optional) Limits the results to only the group that matches this ID. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to list permissions for. This parameter is required. |

Response (`ListPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The token to use in a subsequent `ListPermissions` operation to return the next set of results. |
| `permissions` | list<[PermissionEntry](shapes-1.md#permissionentry)> | body |  | The permissions returned by the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- The `ListTagsForResource` operation returns the tags that are associated with the Amazon Managed Service for Grafana resource specified by the `resourceArn`. Currently, the only resource that can be tagged is a workspace.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws grafana list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `grafana`)
- IAM actions: `grafana:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource the list of tags are associated with. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..50 | The list of tags that are associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListVersions`

- Lists available versions of Grafana. These are available when calling `CreateWorkspace`. Optionally, include a workspace to list the versions to which it can be upgraded.
- HTTP: `GET /versions` (success 200)
- CLI: `aws grafana list-versions`
- boto3: `list_versions` (client `grafana`)
- IAM actions: `grafana:DescribeWorkspace`, `grafana:ListVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `grafanaVersions`
- Read-only

Request (`ListVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to include in the response. |
| `nextToken` | string | query `nextToken` | no |  | The token to use when requesting the next set of results. You receive this token from a previous `ListVersions` operation. |
| `workspaceId` | string | query `workspace-id` | no | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to list the available upgrade versions. If not included, lists all versions of Grafana that are supported for `CreateWorkspace`. |

Response (`ListVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The token to use in a subsequent `ListVersions` operation to return the next set of results. |
| `grafanaVersions` | list<string> | body |  | The Grafana versions available to create. If a workspace ID is included in the request, the Grafana versions to which this workspace can be upgraded. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkspaceServiceAccountTokens`

- Returns a list of tokens for a workspace service account.<br>Note:<br>This does not return the key for each token. You cannot access keys after they are created. To create a new key, delete the token and recreate it.<br>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.
- HTTP: `GET /workspaces/{workspaceId}/serviceaccounts/{serviceAccountId}/tokens` (success 200)
- CLI: `aws grafana list-workspace-service-account-tokens`
- boto3: `list_workspace_service_account_tokens` (client `grafana`)
- IAM actions: `grafana:ListWorkspaceServiceAccountTokens`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceAccountTokens`
- Read-only

Request (`ListWorkspaceServiceAccountTokensRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of tokens to include in the results. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of service accounts to return. (You receive this token from a previous `ListWorkspaceServiceAccountTokens` operation.) |
| `serviceAccountId` | string | uri | yes |  | The ID of the service account for which to return tokens. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace for which to return tokens. |

Response (`ListWorkspaceServiceAccountTokensResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The token to use when requesting the next set of service accounts. |
| `serviceAccountTokens` | list<[ServiceAccountTokenSummary](shapes-1.md#serviceaccounttokensummary)> | body |  | An array of structures containing information about the tokens. |
| `serviceAccountId` | string | body |  | The ID of the service account where the tokens reside. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace where the tokens reside. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkspaceServiceAccounts`

- Returns a list of service accounts for a workspace.<br>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.
- HTTP: `GET /workspaces/{workspaceId}/serviceaccounts` (success 200)
- CLI: `aws grafana list-workspace-service-accounts`
- boto3: `list_workspace_service_accounts` (client `grafana`)
- IAM actions: `grafana:ListWorkspaceServiceAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceAccounts`
- Read-only

Request (`ListWorkspaceServiceAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of service accounts to include in the results. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of service accounts to return. (You receive this token from a previous `ListWorkspaceServiceAccounts` operation.) |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The workspace for which to list service accounts. |

Response (`ListWorkspaceServiceAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | The token to use when requesting the next set of service accounts. |
| `serviceAccounts` | list<[ServiceAccountSummary](shapes-1.md#serviceaccountsummary)> | body |  | An array of structures containing information about the service accounts. |
| `workspaceId` | string | body | pattern `^g-[0-9a-f]{10}$` | The workspace to which the service accounts are associated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkspaces`

- Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each workspace. For more complete information about one workspace, use [DescribeWorkspace](https://docs.aws.amazon.com/grafana/latest/APIReference/API_DescribeWorkspace.html).
- HTTP: `GET /workspaces` (success 200)
- CLI: `aws grafana list-workspaces`
- boto3: `list_workspaces` (client `grafana`)
- IAM actions: `grafana:ListWorkspaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workspaces`
- Read-only

Request (`ListWorkspacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of workspaces to include in the results. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of workspaces to return. (You receive this token from a previous `ListWorkspaces` operation.) |

Response (`ListWorkspacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspaces` | list<[WorkspaceSummary](shapes-1.md#workspacesummary)> | body |  | An array of structures that contain some information about the workspaces in the account. |
| `nextToken` | string | body |  | The token to use when requesting the next set of workspaces. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- The `TagResource` operation associates tags with an Amazon Managed Grafana resource. Currently, the only resource that can be tagged is workspaces.<br>If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws grafana tag-resource`
- boto3: `tag_resource` (client `grafana`)
- IAM actions: `grafana:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource the tag is associated with. |
| `tags` | map<string, string> | body | yes | length ..50 | The list of tag keys and values to associate with the resource. You can associate tag keys only, tags (key and values) only or a combination of tag keys and tags. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- The `UntagResource` operation removes the association of the tag with the Amazon Managed Grafana resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws grafana untag-resource`
- boto3: `untag_resource` (client `grafana`)
- IAM actions: `grafana:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource the tag association is removed from. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The key values of the tag to be removed from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePermissions`

- Updates which users in a workspace have the Grafana `Admin` or `Editor` roles.
- HTTP: `PATCH /workspaces/{workspaceId}/permissions` (success 200)
- CLI: `aws grafana update-permissions`
- boto3: `update_permissions` (client `grafana`)
- IAM actions: `grafana:UpdatePermissions`

Request (`UpdatePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `updateInstructionBatch` | list<[UpdateInstruction](shapes-1.md#updateinstruction)> | body | yes | length 0..20 | An array of structures that contain the permission updates to make. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to update. |

Response (`UpdatePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[UpdateError](shapes-1.md#updateerror)> | body |  | An array of structures that contain the errors from the operation, if any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkspace`

- Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional parameters, the existing values of those parameters are not changed.<br>To modify the user authentication methods that the workspace uses, such as SAML or IAM Identity Center, use [UpdateWorkspaceAuthentication](https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdateWorkspaceAuthentication.html).<br>To modify which users in the workspace have the `Admin` and `Editor` Grafana roles, use [UpdatePermissions](https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdatePermissions.html).
- HTTP: `PUT /workspaces/{workspaceId}` (success 202)
- CLI: `aws grafana update-workspace`
- boto3: `update_workspace` (client `grafana`)
- IAM actions: `grafana:UpdateWorkspace`, `iam:PassRole`

Request (`UpdateWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountAccessType` | string | body | no |  | Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If you specify `ORGANIZATION`, you must specify which organizational units the workspace can access in the `workspaceOrganizationalUnits` parameter. |
| `organizationRoleName` | string | body | no | length 1..2048; sensitive | The name of an IAM role that already exists to use to access resources through Organizations. This can only be used with a workspace that has the `permissionType` set to `CUSTOMER_MANAGED`. |
| `permissionType` | string | body | no |  | Use this parameter if you want to change a workspace from `SERVICE_MANAGED` to `CUSTOMER_MANAGED`. This allows you to manage the permissions that the workspace uses to access datasources and notification channels. If the workspace is in a member Amazon Web Services account of an organization, and that account is not a delegated administrator account, and you want the workspace to access data sources in other Amazon Web Services accounts in the organization, you must choose `CUSTOMER_MANAGED`.<br>If you specify this as `CUSTOMER_MANAGED`, you must also specify a `workspaceRoleArn` that the workspace will use for accessing Amazon Web Services resources.<br>For more information on the role and permissions needed, see [Amazon Managed Grafana permissions and policies for Amazon Web Services data sources and notification channels](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-manage-permissions.html)<br>Note:<br>Do not use this to convert a `CUSTOMER_MANAGED` workspace to `SERVICE_MANAGED`. Do not include this parameter if you want to leave the workspace as `SERVICE_MANAGED`.<br>You can convert a `CUSTOMER_MANAGED` workspace to `SERVICE_MANAGED` using the Amazon Managed Grafana console. For more information, see [Managing permissions for data sources and notification channels](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-datasource-and-notification.html). |
| `stackSetName` | string | body | no |  | The name of the CloudFormation stack set to use to generate IAM roles to be used for this workspace. |
| `workspaceDataSources` | list<string> | body | no |  | This parameter is for internal use only, and should not be used. |
| `workspaceDescription` | string | body | no | length 0..2048; sensitive | A description for the workspace. This is used only to help you identify this workspace. |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to update. |
| `workspaceName` | string | body | no | pattern `^[a-zA-Z0-9-._~]{1,255}$`; sensitive | A new name for the workspace to update. |
| `workspaceNotificationDestinations` | list<string> | body | no |  | Specify the Amazon Web Services notification channels that you plan to use in this workspace. Specifying these data sources here enables Amazon Managed Grafana to create IAM roles and permissions that allow Amazon Managed Grafana to use these channels. |
| `workspaceOrganizationalUnits` | list<string> | body | no | sensitive | Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is in an account that is part of an organization. |
| `workspaceRoleArn` | string | body | no | length 1..2048; sensitive | Specifies an IAM role that grants permissions to Amazon Web Services resources that the workspace accesses, such as data sources and notification channels. If this workspace has `permissionType` `CUSTOMER_MANAGED`, then this role is required. |
| `vpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | body | no |  | The configuration settings for an Amazon VPC that contains data sources for your Grafana workspace to connect to. |
| `removeVpcConfiguration` | boolean | body | no |  | Whether to remove the VPC configuration from the workspace.<br>Setting this to `true` and providing a `vpcConfiguration` to set will return an error. |
| `networkAccessControl` | [NetworkAccessConfiguration](shapes-1.md#networkaccessconfiguration) | body | no |  | The configuration settings for network access to your workspace.<br>When this is configured, only listed IP addresses and VPC endpoints will be able to access your workspace. Standard Grafana authentication and authorization will still be required.<br>If this is not configured, or is removed, then all IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be required. |
| `removeNetworkAccessConfiguration` | boolean | body | no |  | Whether to remove the network access configuration from the workspace.<br>Setting this to `true` and providing a `networkAccessControl` to set will return an error.<br>If you remove this configuration by setting this to `true`, then all IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be required. |
| `ipAddressType` | string | body | no |  | Specifies whether the workspace supports IPv4 only, or IPv4 and IPv6. Valid values are `IPv4` and `DualStack`. For more information about IP address types, see [Network access control](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-nac.html). |

Response (`UpdateWorkspaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure containing data about the workspace that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkspaceAuthentication`

- Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the assertion attribute are to have the `Admin` and `Editor` roles in the workspace.<br>Note:<br>Changes to the authentication method for a workspace may take a few minutes to take effect.
- HTTP: `POST /workspaces/{workspaceId}/authentication` (success 200)
- CLI: `aws grafana update-workspace-authentication`
- boto3: `update_workspace_authentication` (client `grafana`)
- IAM actions: `grafana:UpdateWorkspaceAuthentication`

Request (`UpdateWorkspaceAuthenticationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to update the authentication for. |
| `authenticationProviders` | list<string> | body | yes |  | Specifies whether this workspace uses SAML 2.0, IAM Identity Center, or both to authenticate users for using the Grafana console within a workspace. For more information, see [User authentication in Amazon Managed Grafana](https://docs.aws.amazon.com/grafana/latest/userguide/authentication-in-AMG.html). |
| `samlConfiguration` | [SamlConfiguration](shapes-1.md#samlconfiguration) | body | no |  | If the workspace uses SAML, use this structure to map SAML assertion attributes to workspace user information and define which groups in the assertion attribute are to have the `Admin` and `Editor` roles in the workspace. |

Response (`UpdateWorkspaceAuthenticationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authentication` | [AuthenticationDescription](shapes-1.md#authenticationdescription) | body |  | A structure that describes the user authentication for this workspace after the update is made. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkspaceConfiguration`

- Updates the configuration string for the given workspace
- HTTP: `PUT /workspaces/{workspaceId}/configuration` (success 202)
- CLI: `aws grafana update-workspace-configuration`
- boto3: `update_workspace_configuration` (client `grafana`)
- IAM actions: `grafana:UpdateWorkspaceConfiguration`

Request (`UpdateWorkspaceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuration` | string | body | yes | length 2..65536 | The new configuration string for the workspace. For more information about the format and configuration options available, see [Working in your Grafana workspace](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-workspace.html). |
| `workspaceId` | string | uri | yes | pattern `^g-[0-9a-f]{10}$` | The ID of the workspace to update. |
| `grafanaVersion` | string | body | no | length 1..255 | Specifies the version of Grafana to support in the workspace. If not specified, keeps the current version of the workspace.<br>Can only be used to upgrade (for example, from 8.4 to 9.4), not downgrade (for example, from 9.4 to 8.4).<br>To know what versions are available to upgrade to for a specific workspace, see the [ListVersions](https://docs.aws.amazon.com/grafana/latest/APIReference/API_ListVersions.html) operation. |

Response (`UpdateWorkspaceConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/grafana/2020-08-18/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/grafana/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
