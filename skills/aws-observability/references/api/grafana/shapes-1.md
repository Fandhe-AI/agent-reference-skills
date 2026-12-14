---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json
---

# Amazon Managed Grafana data types (grafana)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `grafana`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json#L1273-L1286 (shape `AwsSsoAuthentication`, lines 1273-1286 of the model file, verbatim):

```json
    "com.amazonaws.grafana#AwsSsoAuthentication": {
      "type": "structure",
      "members": {
        "ssoClientId": {
          "target": "com.amazonaws.grafana#SSOClientId",
          "traits": {
            "smithy.api#documentation": "<p>The ID of the IAM Identity Center-managed application that is created by Amazon Managed Grafana.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A structure containing information about how this workspace works with IAM Identity Center. </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AssertionAttributes

- Kind: structure
- A structure that defines which attributes in the IdP assertion are to be used to define information about the users authenticated by the IdP to use the workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..256 | The name of the attribute within the SAML assertion to use as the user full "friendly" names for SAML users. |
| `login` | string | no | length 1..256 | The name of the attribute within the SAML assertion to use as the login names for SAML users. |
| `email` | string | no | length 1..256 | The name of the attribute within the SAML assertion to use as the email names for SAML users. |
| `groups` | string | no | length 1..256 | The name of the attribute within the SAML assertion to use as the user full "friendly" names for user groups. |
| `role` | string | no | length 1..256 | The name of the attribute within the SAML assertion to use as the user roles. |
| `org` | string | no | length 1..256 | The name of the attribute within the SAML assertion to use as the user full "friendly" names for the users' organizations. |

### AuthenticationDescription

- Kind: structure
- A structure containing information about the user authentication methods used by the workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providers` | list<string> | yes |  | Specifies whether this workspace uses IAM Identity Center, SAML, or both methods to authenticate users to use the Grafana console in the Amazon Managed Grafana workspace. |
| `saml` | [SamlAuthentication](shapes-1.md#samlauthentication) | no |  | A structure containing information about how this workspace works with SAML, including what attributes within the assertion are to be mapped to user information in the workspace. |
| `awsSso` | [AwsSsoAuthentication](shapes-1.md#awsssoauthentication) | no |  | A structure containing information about how this workspace works with IAM Identity Center. |

### AuthenticationSummary

- Kind: structure
- A structure that describes whether the workspace uses SAML, IAM Identity Center, or both methods for user authentication, and whether that authentication is fully configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providers` | list<string> | yes |  | Specifies whether the workspace uses SAML, IAM Identity Center, or both methods for user authentication. |
| `samlConfigurationStatus` | string | no |  | Specifies whether the workplace's user authentication method is fully configured. |

### AwsSsoAuthentication

- Kind: structure
- A structure containing information about how this workspace works with IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ssoClientId` | string | no |  | The ID of the IAM Identity Center-managed application that is created by Amazon Managed Grafana. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A resource was in an inconsistent state during an update or a deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `resourceId` | string | yes |  | The ID of the resource that is associated with the error. |
| `resourceType` | string | yes |  | The type of the resource that is associated with the error. |

### IdpMetadata

- Kind: union
- A structure containing the identity provider (IdP) metadata used to integrate the identity provider with this workspace. You can specify the metadata either by providing a URL to its location in the `url` parameter, or by specifying the full metadata in XML format in the `xml` parameter. Specifying both will cause an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no | length 1..2048 | The URL of the location containing the IdP metadata. |
| `xml` | string | no |  | The full IdP metadata, in XML format. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Unexpected error while processing the request. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `retryAfterSeconds` | integer | no |  | How long to wait before you retry this operation. |

### NetworkAccessConfiguration

- Kind: structure
- The configuration settings for in-bound network access to your workspace.<br>When this is configured, only listed IP addresses and VPC endpoints will be able to access your workspace. Standard Grafana authentication and authorization are still required.<br>Access is granted to a caller that is in either the IP address list or the VPC endpoint list - they do not need to be in both.<br>If this is not configured, or is removed, then all IP addresses and VPC endpoints are allowed. Standard Grafana authentication and authorization are still required.<br>Note:<br>While both `prefixListIds` and `vpceIds` are required, you can pass in an empty array of strings for either parameter if you do not want to allow any of that type.<br>If both are passed as empty arrays, no traffic is allowed to the workspace, because only explicitly allowed connections are accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefixListIds` | list<string> | yes |  | An array of prefix list IDs. A prefix list is a list of CIDR ranges of IP addresses. The IP addresses specified are allowed to access your workspace. If the list is not included in the configuration (passed an empty array) then no IP addresses are allowed to access the workspace. You create a prefix list using the Amazon VPC console.<br>Prefix list IDs have the format `pl-1a2b3c4d`.<br>For more information about prefix lists, see [Group CIDR blocks using managed prefix lists](https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html)in the Amazon Virtual Private Cloud User Guide. |
| `vpceIds` | list<string> | yes |  | An array of Amazon VPC endpoint IDs for the workspace. You can create VPC endpoints to your Amazon Managed Grafana workspace for access from within a VPC. If a `NetworkAccessConfiguration` is specified then only VPC endpoints specified here are allowed to access the workspace. If you pass in an empty array of strings, then no VPCs are allowed to access the workspace.<br>VPC endpoint IDs have the format `vpce-1a2b3c4d`.<br>For more information about creating an interface VPC endpoint, see [Interface VPC endpoints](https://docs.aws.amazon.com/grafana/latest/userguide/VPC-endpoints) in the Amazon Managed Grafana User Guide.<br>Note:<br>The only VPC endpoints that can be specified here are interface VPC endpoints for Grafana workspaces (using the `com.amazonaws.[region].grafana-workspace` service endpoint). Other VPC endpoints are ignored. |

### PermissionEntry

- Kind: structure
- A structure containing the identity of one user or group and the `Admin`, `Editor`, or `Viewer` role that they have.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [User](shapes-1.md#user) | yes |  | A structure with the ID of the user or group with this role. |
| `role` | string | yes |  | Specifies whether the user or group has the `Admin`, `Editor`, or `Viewer` role. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The value of a parameter in the request caused an error. |
| `resourceId` | string | yes |  | The ID of the resource that is associated with the error. |
| `resourceType` | string | yes |  | The type of the resource that is associated with the error. |

### RoleValues

- Kind: structure
- This structure defines which groups defined in the SAML assertion attribute are to be mapped to the Grafana `Admin` and `Editor` roles in the workspace. SAML authenticated users not part of `Admin` or `Editor` role groups have `Viewer` permission over the workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `editor` | list<string> | no | sensitive | A list of groups from the SAML assertion attribute to grant the Grafana `Editor` role to. |
| `admin` | list<string> | no | sensitive | A list of groups from the SAML assertion attribute to grant the Grafana `Admin` role to. |

### SamlAuthentication

- Kind: structure
- A structure containing information about how this workspace works with SAML.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Specifies whether the workspace's SAML configuration is complete. |
| `configuration` | [SamlConfiguration](shapes-1.md#samlconfiguration) | no |  | A structure containing details about how this workspace works with SAML. |

### SamlConfiguration

- Kind: structure
- A structure containing information about how this workspace works with SAML.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idpMetadata` | [IdpMetadata](shapes-1.md#idpmetadata) | yes |  | A structure containing the identity provider (IdP) metadata used to integrate the identity provider with this workspace. |
| `assertionAttributes` | [AssertionAttributes](shapes-1.md#assertionattributes) | no |  | A structure that defines which attributes in the SAML assertion are to be used to define information about the users authenticated by that IdP to use the workspace. |
| `roleValues` | [RoleValues](shapes-1.md#rolevalues) | no |  | A structure containing arrays that map group names in the SAML assertion to the Grafana `Admin` and `Editor` roles in the workspace. |
| `allowedOrganizations` | list<string> | no |  | Lists which organizations defined in the SAML assertion are allowed to use the Amazon Managed Grafana workspace. If this is empty, all organizations in the assertion attribute have access. |
| `loginValidityDuration` | integer | no | model default `0` | How long a sign-on session by a SAML user is valid, before the user has to sign on again. |

### ServiceAccountSummary

- Kind: structure
- A structure that contains the information about one service account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique ID of the service account. |
| `name` | string | yes |  | The name of the service account. |
| `isDisabled` | string | yes |  | Returns true if the service account is disabled. Service accounts can be disabled and enabled in the Amazon Managed Grafana console. |
| `grafanaRole` | string | yes |  | The role of the service account, which sets the permission level used when calling Grafana APIs. |

### ServiceAccountTokenSummary

- Kind: structure
- A structure that contains the information about a service account token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique ID of the service account token. |
| `name` | string | yes |  | The name of the service account token. |
| `createdAt` | timestamp | yes |  | When the service account token was created. |
| `expiresAt` | timestamp | yes |  | When the service account token will expire. |
| `lastUsedAt` | timestamp | no |  | The last time the token was used to authorize a Grafana HTTP API. |

### ServiceAccountTokenSummaryWithKey

- Kind: structure
- A structure that contains the information about a service account token.<br>This structure is returned when creating the token. It is important to store the `key` that is returned, as it is not retrievable at a later time.<br>If you lose the key, you can delete and recreate the token, which will create a new key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique ID of the service account token. |
| `name` | string | yes |  | The name of the service account token. |
| `key` | string | yes | sensitive | The key for the service account token. Used when making calls to the Grafana HTTP APIs to authenticate and authorize the requests. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `resourceId` | string | yes |  | The ID of the resource that is associated with the error. |
| `resourceType` | string | yes |  | The type of the resource that is associated with the error. |
| `serviceCode` | string | yes |  | The value of a parameter in the request caused an error. |
| `quotaCode` | string | yes |  | The ID of the service quota that was exceeded. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because of request throttling. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `serviceCode` | string | no |  | The ID of the service that is associated with the error. |
| `quotaCode` | string | no |  | The ID of the service quota that was exceeded. |
| `retryAfterSeconds` | integer | no |  | The value of a parameter in the request caused an error. |

### UpdateError

- Kind: structure
- A structure containing information about one error encountered while performing an [UpdatePermissions](https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdatePermissions.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | integer | yes | range 100..999 | The error code. |
| `message` | string | yes |  | The message for this error. |
| `causedBy` | [UpdateInstruction](shapes-1.md#updateinstruction) | yes |  | Specifies which permission update caused the error. |

### UpdateInstruction

- Kind: structure
- Contains the instructions for one Grafana role permission update in a [UpdatePermissions](https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdatePermissions.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | yes |  | Specifies whether this update is to add or revoke role permissions. |
| `role` | string | yes |  | The role to add or revoke for the user or the group specified in `users`. |
| `users` | list<[User](shapes-1.md#user)> | yes |  | A structure that specifies the user or group to add or revoke the role for. |

### User

- Kind: structure
- A structure that specifies one user or group in the workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..47 | The ID of the user or group.<br>Pattern: `^([0-9a-fA-F]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` |
| `type` | string | yes |  | Specifies whether this is a single user or a group. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The value of a parameter in the request caused an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `reason` | string | yes |  | The reason that the operation failed. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of fields that might be associated with the error. |

### ValidationExceptionField

- Kind: structure
- A structure that contains information about a request parameter that caused an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that caused the validation error. |
| `message` | string | yes |  | A message describing why this field couldn't be validated. |

### VpcConfiguration

- Kind: structure
- The configuration settings for an Amazon VPC that contains data sources for your Grafana workspace to connect to.<br>Note:<br>Provided `securityGroupIds` and `subnetIds` must be part of the same VPC.<br>Connecting to a private VPC is not yet available in the Asia Pacific (Seoul) Region (ap-northeast-2).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroupIds` | list<string> | yes | length 1..5 | The list of Amazon EC2 security group IDs attached to the Amazon VPC for your Grafana workspace to connect. Duplicates not allowed. |
| `subnetIds` | list<string> | yes | length 2..6 | The list of Amazon EC2 subnet IDs created in the Amazon VPC for your Grafana workspace to connect. Duplicates not allowed. |

### WorkspaceDescription

- Kind: structure
- A structure containing information about an Amazon Managed Grafana workspace in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountAccessType` | string | no |  | Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If this is `ORGANIZATION`, the `workspaceOrganizationalUnits` parameter specifies which organizational units the workspace can access. |
| `created` | timestamp | yes |  | The date that the workspace was created. |
| `dataSources` | list<string> | yes |  | Specifies the Amazon Web Services data sources that have been configured to have IAM roles and permissions created to allow Amazon Managed Grafana to read data from these sources.<br>This list is only used when the workspace was created through the Amazon Web Services console, and the `permissionType` is `SERVICE_MANAGED`. |
| `description` | string | no | length 0..2048; sensitive | The user-defined description of the workspace. |
| `endpoint` | string | yes | length 1..2048 | The URL that users can use to access the Grafana console in the workspace. |
| `grafanaVersion` | string | yes | length 1..255 | The version of Grafana supported in this workspace. |
| `id` | string | yes | pattern `^g-[0-9a-f]{10}$` | The unique ID of this workspace. |
| `modified` | timestamp | yes |  | The most recent date that the workspace was modified. |
| `name` | string | no | pattern `^[a-zA-Z0-9-._~]{1,255}$`; sensitive | The name of the workspace. |
| `organizationRoleName` | string | no | length 1..2048; sensitive | The name of the IAM role that is used to access resources through Organizations. |
| `notificationDestinations` | list<string> | no |  | The Amazon Web Services notification channels that Amazon Managed Grafana can automatically create IAM roles and permissions for, to allow Amazon Managed Grafana to use these channels. |
| `organizationalUnits` | list<string> | no | sensitive | Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is in an account that is part of an organization. |
| `permissionType` | string | no |  | If this is `SERVICE_MANAGED`, and the workplace was created through the Amazon Managed Grafana console, then Amazon Managed Grafana automatically creates the IAM roles and provisions the permissions that the workspace needs to use Amazon Web Services data sources and notification channels.<br>If this is `CUSTOMER_MANAGED`, you must manage those roles and permissions yourself.<br>If you are working with a workspace in a member account of an organization and that account is not a delegated administrator account, and you want the workspace to access data sources in other Amazon Web Services accounts in the organization, this parameter must be set to `CUSTOMER_MANAGED`.<br>For more information about converting between customer and service managed, see [Managing permissions for data sources and notification channels](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-datasource-and-notification.html). For more information about the roles and permissions that must be managed for customer managed workspaces, see [Amazon Managed Grafana permissions and policies for Amazon Web Services data sources and notification channels](https://docs.aws.amazon.com/grafana/latest/userguide/AMG-manage-permissions.html) |
| `stackSetName` | string | no |  | The name of the CloudFormation stack set that is used to generate IAM roles to be used for this workspace. |
| `status` | string | yes |  | The current status of the workspace. |
| `workspaceRoleArn` | string | no | length 1..2048; sensitive | The IAM role that grants permissions to the Amazon Web Services resources that the workspace will view data from. This role must already exist. |
| `licenseType` | string | no |  | Specifies whether this workspace has a full Grafana Enterprise license.<br>Note:<br>Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials. |
| `freeTrialConsumed` | boolean | no |  | Specifies whether this workspace has already fully used its free trial for Grafana Enterprise.<br>Note:<br>Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials. |
| `licenseExpiration` | timestamp | no |  | If this workspace has a full Grafana Enterprise license purchased through Amazon Web Services Marketplace, this specifies when the license ends and will need to be renewed. Purchasing the Enterprise plugins option through Amazon Managed Grafana does not have an expiration. It is valid until the license is removed. |
| `freeTrialExpiration` | timestamp | no |  | If this workspace is currently in the free trial period for Grafana Enterprise, this value specifies when that free trial ends.<br>Note:<br>Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials. |
| `authentication` | [AuthenticationSummary](shapes-1.md#authenticationsummary) | yes |  | A structure that describes whether the workspace uses SAML, IAM Identity Center, or both methods for user authentication. |
| `tags` | map<string, string> | no | length ..50 | The list of tags associated with the workspace. |
| `vpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | no |  | The configuration for connecting to data sources in a private VPC (Amazon Virtual Private Cloud). |
| `networkAccessControl` | [NetworkAccessConfiguration](shapes-1.md#networkaccessconfiguration) | no |  | The configuration settings for network access to your workspace. |
| `grafanaToken` | string | no | length 1..36 | The token that ties this workspace to a Grafana Labs account. For more information, see [Link your account with Grafana Labs](https://docs.aws.amazon.com/grafana/latest/userguide/upgrade-to-Grafana-Enterprise.html#AMG-workspace-register-enterprise). |
| `ipAddressType` | string | no |  | The type of IP addresses supported for connection to the workspace. Valid values are `IPv4` and `DualStack`. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The ID or ARN of the Key Management Service key used for encrypting workspace data. |
| `degradedWorkspaceReason` | string | no | length 1..255 | If the workspace is in the `DEGRADED` status, this field describes the reason the workspace is degraded. |

### WorkspaceSummary

- Kind: structure
- A structure that contains some information about one workspace in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `created` | timestamp | yes |  | The date that the workspace was created. |
| `description` | string | no | length 0..2048; sensitive | The customer-entered description of the workspace. |
| `endpoint` | string | yes | length 1..2048 | The URL endpoint to use to access the Grafana console in the workspace. |
| `grafanaVersion` | string | yes | length 1..255 | The Grafana version that the workspace is running. |
| `id` | string | yes | pattern `^g-[0-9a-f]{10}$` | The unique ID of the workspace. |
| `modified` | timestamp | yes |  | The most recent date that the workspace was modified. |
| `name` | string | no | pattern `^[a-zA-Z0-9-._~]{1,255}$`; sensitive | The name of the workspace. |
| `notificationDestinations` | list<string> | no |  | The Amazon Web Services notification channels that Amazon Managed Grafana can automatically create IAM roles and permissions for, which allows Amazon Managed Grafana to use these channels. |
| `status` | string | yes |  | The current status of the workspace. |
| `authentication` | [AuthenticationSummary](shapes-1.md#authenticationsummary) | yes |  | A structure containing information about the authentication methods used in the workspace. |
| `tags` | map<string, string> | no | length ..50 | The list of tags associated with the workspace. |
| `licenseType` | string | no |  | Specifies whether this workspace has a full Grafana Enterprise license.<br>Note:<br>Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials. |
| `grafanaToken` | string | no | length 1..36 | The token that ties this workspace to a Grafana Labs account. For more information, see [Link your account with Grafana Labs](https://docs.aws.amazon.com/grafana/latest/userguide/upgrade-to-Grafana-Enterprise.html#AMG-workspace-register-enterprise). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
