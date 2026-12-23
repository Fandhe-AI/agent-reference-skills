---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/license-manager-user-subscriptions/service/2018-05-10/license-manager-user-subscriptions-2018-05-10.json
---

# AWS License Manager User Subscriptions data types (license-manager-user-subscriptions)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `license-manager-user-subscriptions`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/license-manager-user-subscriptions/service/2018-05-10/license-manager-user-subscriptions-2018-05-10.json#L4-L15 (shape `AccessDeniedException`, lines 4-15 of the model file, verbatim):

```json
    "com.amazonaws.licensemanagerusersubscriptions#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have sufficient access to perform this action.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ActiveDirectoryIdentityProvider

- Kind: structure
- Details about an Active Directory identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^(d\|sd)-[0-9a-f]{10}$` | The directory ID for an Active Directory identity provider. |
| `ActiveDirectorySettings` | [ActiveDirectorySettings](shapes-1.md#activedirectorysettings) | no |  | The `ActiveDirectorySettings` resource contains details about the Active Directory, including network access details such as domain name and IP addresses, and the credential provider for user administration. |
| `ActiveDirectoryType` | string | no |  | The type of Active Directory – either a self-managed Active Directory or an Amazon Web Services Managed Active Directory. |
| `IsSharedActiveDirectory` | boolean | no |  | Whether this directory is shared from an Amazon Web Services Managed Active Directory. The default value is false. |

### ActiveDirectorySettings

- Kind: structure
- Contains network access and credential details that are needed for user administration in the Active Directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no |  | The domain name for the Active Directory. |
| `DomainIpv4List` | list<string> | no | length 1..2 | A list of domain IPv4 addresses that are used for the Active Directory. |
| `DomainIpv6List` | list<string> | no | length 1..2 | A list of domain IPv6 addresses that are used for the Active Directory. |
| `DomainCredentialsProvider` | [CredentialsProvider](shapes-1.md#credentialsprovider) | no |  | Points to the `CredentialsProvider` resource that contains information about the credential provider for user administration. |
| `DomainNetworkSettings` | [DomainNetworkSettings](shapes-1.md#domainnetworksettings) | no |  | The `DomainNetworkSettings` resource contains an array of subnets that apply for the Active Directory. |

### ConflictException

- Kind: structure (error, server)
- The request couldn't be completed because it conflicted with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CredentialsProvider

- Kind: union
- Contains information about the credential provider for user administration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretsManagerCredentialsProvider` | [SecretsManagerCredentialsProvider](shapes-1.md#secretsmanagercredentialsprovider) | no |  | Identifies the Secrets Manager secret that contains credentials needed for user administration in the Active Directory. |

### DomainNetworkSettings

- Kind: structure
- Contains network settings for the Active Directory domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subnets` | list<string> | yes | length 1.. | Contains a list of subnets that apply for the Active Directory domain. |

### Filter

- Kind: structure
- A filter name and value pair that is used to return more specific results from a describe or list operation. You can use filters can be used to match a set of resources by specific criteria, such as tags, attributes, or IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | string | no |  | The name of an attribute to use as a filter. |
| `Operation` | string | no |  | The type of search (For example, eq, geq, leq) |
| `Value` | string | no |  | Value of the filter. |

### IdentityProvider

- Kind: union
- Refers to an identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryIdentityProvider` | [ActiveDirectoryIdentityProvider](shapes-1.md#activedirectoryidentityprovider) | no |  | The `ActiveDirectoryIdentityProvider` resource contains settings and other details about a specific Active Directory identity provider. |

### IdentityProviderSummary

- Kind: structure
- Describes an identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | yes |  | The `IdentityProvider` resource contains information about an identity provider. |
| `Settings` | [Settings](shapes-1.md#settings) | yes |  | The `Settings` resource contains details about the registered identity provider’s product related configuration settings, such as the subnets to provision VPC endpoints. |
| `Product` | string | yes |  | The name of the user-based subscription product. |
| `Status` | string | yes |  | The status of the identity provider. |
| `IdentityProviderArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the identity provider. |
| `FailureMessage` | string | no |  | The failure message associated with an identity provider. |
| `OwnerAccountId` | string | no |  | The AWS Account ID of the owner of this resource. |

### InstanceSummary

- Kind: structure
- Describes an EC2 instance providing user-based subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the EC2 instance, which provides user-based subscriptions. |
| `Status` | string | yes |  | The status of an EC2 instance resource. |
| `Products` | list<string> | yes |  | A list of provided user-based subscription products. |
| `LastStatusCheckDate` | string | no |  | The date of the last status check. |
| `StatusMessage` | string | no |  | The status message for an EC2 instance. |
| `OwnerAccountId` | string | no |  | The AWS Account ID of the owner of this resource. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | no |  | The `IdentityProvider` resource specifies details about the identity provider. |

### InstanceUserSummary

- Kind: structure
- Describes users of an EC2 instance providing user-based subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes |  | The user name from the identity provider for the user. |
| `InstanceId` | string | yes |  | The ID of the EC2 instance that provides user-based subscriptions. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | yes |  | The `IdentityProvider` resource specifies details about the identity provider. |
| `Status` | string | yes |  | The status of a user associated with an EC2 instance. |
| `InstanceUserArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) that identifies the instance user. |
| `StatusMessage` | string | no |  | The status message for users of an EC2 instance. |
| `Domain` | string | no |  | The domain name of the Active Directory that contains the user information for the product subscription. |
| `AssociationDate` | string | no |  | The date a user was associated with an EC2 instance. |
| `DisassociationDate` | string | no |  | The date a user was disassociated from an EC2 instance. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An exception occurred with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LicenseServer

- Kind: structure
- Information about a Remote Desktop Services (RDS) license server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisioningStatus` | string | no |  | The current state of the provisioning process for the RDS license server. |
| `HealthStatus` | string | no |  | The health status of the RDS license server. |
| `Ipv4Address` | string | no |  | A list of domain IPv4 addresses that are used for the RDS license server. |
| `Ipv6Address` | string | no |  | A list of domain IPv6 addresses that are used for the RDS license server. |

### LicenseServerEndpoint

- Kind: structure
- Contains details about a network endpoint for a Remote Desktop Services (RDS) license server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderArn` | string | no |  | The Amazon Resource Name (ARN) of the identity provider that's associated with the RDS license server endpoint. |
| `ServerType` | string | no |  | The type of license server. |
| `ServerEndpoint` | [ServerEndpoint](shapes-1.md#serverendpoint) | no |  | The `ServerEndpoint` resource contains the network address of the RDS license server endpoint. |
| `StatusMessage` | string | no |  | The message associated with the provisioning status, if there is one. |
| `LicenseServerEndpointId` | string | no |  | The ID of the license server endpoint. |
| `LicenseServerEndpointArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The ARN of the `ServerEndpoint` resource for the RDS license server. |
| `LicenseServerEndpointProvisioningStatus` | string | no |  | The current state of the provisioning process for the RDS license server endpoint |
| `LicenseServers` | list<[LicenseServer](shapes-1.md#licenseserver)> | no |  | An array of `LicenseServer` resources that represent the license servers that are accessed through this endpoint. |
| `CreationTime` | timestamp | no |  | The timestamp when License Manager created the license server endpoint. |

### LicenseServerSettings

- Kind: structure
- The settings to configure your license server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerType` | string | yes |  | The type of license server. |
| `ServerSettings` | [ServerSettings](shapes-1.md#serversettings) | yes |  | The `ServerSettings` resource contains the settings for your server. |

### ProductUserSummary

- Kind: structure
- A summary of the user-based subscription products for a specific user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes |  | The user name from the identity provider for this product user. |
| `Product` | string | yes |  | The name of the user-based subscription product. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | yes |  | An object that specifies details for the identity provider. |
| `Status` | string | yes |  | The status of a product for this user. |
| `ProductUserArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) for this product user. |
| `StatusMessage` | string | no |  | The status message for a product for this user. |
| `Domain` | string | no |  | The domain name of the Active Directory that contains the user information for the product subscription. |
| `SubscriptionStartDate` | string | no |  | The start date of a subscription. |
| `SubscriptionEndDate` | string | no |  | The end date of a subscription. |
| `LicenseExpirationDate` | string | no |  | The expiration date of the license associated with this subscription, in ISO 8601 UTC format (for example, `2025-03-15T00:00:00Z`).<br>This field applies only to subscriptions that use license server endpoints, such as Remote Desktop Services (RDS) Subscriber Access License (SAL). It returns `null` for products that don't use license-based subscriptions. |

### RdsSalSettings

- Kind: structure
- Server settings that are specific to a Remote Desktop Services (RDS) license server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RdsSalCredentialsProvider` | [CredentialsProvider](shapes-1.md#credentialsprovider) | yes |  | The `CredentialsProvider` resource contains a reference to the credentials provider that's used for RDS license server user administration. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SecretsManagerCredentialsProvider

- Kind: structure
- Contains a credentials secret that's stored in Secrets Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | no | length 1.. | The ID of the Secrets Manager secret that contains credentials. |

### ServerEndpoint

- Kind: structure
- A network endpoint through which you can access one or more servers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | no |  | The network address of the endpoint. |

### ServerSettings

- Kind: union
- Contains settings for a specific server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RdsSalSettings` | [RdsSalSettings](shapes-1.md#rdssalsettings) | no |  | The `RdsSalSettings` resource contains settings to configure a specific Remote Desktop Services (RDS) license server. |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- The request failed because a service quota is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Settings

- Kind: structure
- The registered identity provider’s product related configuration settings such as the subnets to provision VPC endpoints, and the security group ID that is associated with the VPC endpoints. The security group should permit inbound TCP port 1688 communication from resources in the VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subnets` | list<string> | yes | length 1.. | The subnets defined for the registered identity provider. |
| `SecurityGroupId` | string | yes | length 5..200; pattern `^sg-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | A security group ID that allows inbound TCP port 1688 communication between resources in your VPC and the VPC endpoint for activation servers. |

### ThrottlingException

- Kind: structure (error, client)
- The request was denied because of request throttling. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateSettings

- Kind: structure
- Updates the registered identity provider’s product related configuration settings such as the subnets to provision VPC endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddSubnets` | list<string> | yes |  | The ID of one or more subnets in which License Manager will create a VPC endpoint for products that require connectivity to activation servers. |
| `RemoveSubnets` | list<string> | yes |  | The ID of one or more subnets to remove. |
| `SecurityGroupId` | string | no | length 5..200; pattern `^sg-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | A security group ID that allows inbound TCP port 1688 communication between resources in your VPC and the VPC endpoints for activation servers. |

### ValidationException

- Kind: structure (error, client)
- A parameter is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/license-manager-user-subscriptions/service/2018-05-10/license-manager-user-subscriptions-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
