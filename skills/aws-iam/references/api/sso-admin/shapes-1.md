---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json
---

# AWS Single Sign-On Admin data types (sso-admin)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sso-admin`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json#L7288-L7294 (shape `RefreshTokenGrant`, lines 7288-7294 of the model file, verbatim):

```json
    "com.amazonaws.ssoadmin#RefreshTokenGrant": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>A structure that defines configuration settings for an application that supports the OAuth 2.0 Refresh Token Grant. For more, see <a href=\"https://datatracker.ietf.org/doc/html/rfc6749#section-1.5\">RFC 6749</a>.</p>"
      }
    },
```

## Options / Props

### AccessControlAttribute

- Kind: structure
- These are IAM Identity Center identity store attributes that you can configure for use in attributes-based access control (ABAC). You can create permissions policies that determine who can access your Amazon Web Services resources based upon the configured attribute values. When you enable ABAC and specify `AccessControlAttributes`, IAM Identity Center passes the attribute values of the authenticated user into IAM for use in policy evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[\p{L}\p{Z}\p{N}_.:\/=+\-@]+$` | The name of the attribute associated with your identities in your identity source. This is used to map a specified attribute in your identity source with an attribute in IAM Identity Center. |
| `Value` | [AccessControlAttributeValue](shapes-1.md#accesscontrolattributevalue) | yes |  | The value used for mapping a specified attribute to an identity source. |

### AccessControlAttributeValue

- Kind: structure
- The value used for mapping a specified attribute to an identity source. For more information, see [Attribute mappings](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html) in the IAM Identity Center User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | list<string> | yes | length 1..1 | The identity source to use when mapping a specified attribute to IAM Identity Center. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [AccessDeniedExceptionReason](shapes-1.md#accessdeniedexceptionreason) | no |  | The reason for the access denied exception. |

### AccessDeniedExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_AccessDeniedException` |  |

### AccountAssignment

- Kind: structure
- The assignment that indicates a principal's limited access to a specified Amazon Web Services account with a specified permission set.<br>Note:<br>The term principal here refers to a user or group that is defined in IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The identifier of the Amazon Web Services account. |
| `PermissionSetArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The entity type for which the assignment will be created. |
| `PrincipalId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM Identity Center Identity Store API Reference. |

### AccountAssignmentForPrincipal

- Kind: structure
- A structure that describes an assignment of an Amazon Web Services account to a principal and the permissions that principal has in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The account ID number of the Amazon Web Services account. |
| `PermissionSetArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the IAM Identity Center permission set assigned to this principal for this Amazon Web Services account. |
| `PrincipalId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the principal. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The type of the principal. |

### AccountAssignmentOperationStatus

- Kind: structure
- The status of the creation or deletion operation of an assignment that a principal needs to access an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatusValues](shapes-1.md#statusvalues) | no |  | The status of the permission set provisioning process. |
| `RequestId` | string | no | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier for tracking the request operation that is generated by the universally unique identifier (UUID) workflow. |
| `FailureReason` | string | no | pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The message that contains an error or exception in case of an operation failure. |
| `TargetId` | string | no | length 12..12; pattern `^\d{12}$` | TargetID is an Amazon Web Services account identifier, (For example, 123456789012). |
| `TargetType` | [TargetType](shapes-1.md#targettype) | no |  | The entity type for which the assignment will be created. |
| `PermissionSetArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The entity type for which the assignment will be created. |
| `PrincipalId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM Identity Center Identity Store API Reference. |
| `CreatedDate` | timestamp | no |  | The date that the permission set was created. |

### AccountAssignmentOperationStatusMetadata

- Kind: structure
- Provides information about the AccountAssignment creation request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatusValues](shapes-1.md#statusvalues) | no |  | The status of the permission set provisioning process. |
| `RequestId` | string | no | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier for tracking the request operation that is generated by the universally unique identifier (UUID) workflow. |
| `CreatedDate` | timestamp | no |  | The date that the permission set was created. |

### Application

- Kind: structure
- A structure that describes an application that uses IAM Identity Center for access management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the application. |
| `ApplicationProviderArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | The ARN of the application provider for this application. |
| `Name` | string | no | length 1..100; pattern `^[\S\s]*$` | The name of the application. |
| `ApplicationAccount` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID number of the application. |
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center that is configured with this application. |
| `IdentityStoreArn` | string | no |  | The ARN of the identity store that is connected to the instance of IAM Identity Center. |
| `Status` | [ApplicationStatus](shapes-1.md#applicationstatus) | no |  | The current status of the application in this instance of IAM Identity Center. |
| `PortalOptions` | [PortalOptions](shapes-1.md#portaloptions) | no |  | A structure that describes the options for the access portal associated with this application. |
| `Description` | string | no | length 1..128 | The description of the application. |
| `CreatedDate` | timestamp | no |  | The date and time when the application was originally created. |
| `CreatedFrom` | string | no | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The Amazon Web Services Region where the application was created in IAM Identity Center. |

### ApplicationAssignment

- Kind: structure
- A structure that describes an assignment of a principal to an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the application that has principals assigned. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The unique identifier of the principal assigned to the application. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The type of the principal assigned to the application. |

### ApplicationAssignmentForPrincipal

- Kind: structure
- A structure that describes an application to which a principal is assigned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the application to which the specified principal is assigned. |
| `PrincipalId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The unique identifier of the principal assigned to the application. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The type of the principal assigned to the application. |

### ApplicationProvider

- Kind: structure
- A structure that describes a provider that can be used to connect an Amazon Web Services managed application or customer managed application to IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationProviderArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | The ARN of the application provider. |
| `FederationProtocol` | [FederationProtocol](shapes-1.md#federationprotocol) | no |  | The protocol that the application provider uses to perform federation. |
| `DisplayData` | [DisplayData](shapes-1.md#displaydata) | no |  | A structure that describes how IAM Identity Center represents the application provider in the portal. |
| `ResourceServerConfig` | [ResourceServerConfig](shapes-1.md#resourceserverconfig) | no |  | A structure that describes the application provider's resource server. |

### ApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ApplicationVisibility

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AttachedManagedPolicy

- Kind: structure
- A structure that stores a list of managed policy ARNs that describe the associated Amazon Web Services managed policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..100 | The name of the Amazon Web Services managed policy. |
| `Arn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:iam::aws:policy((/[A-Za-z0-9\.,\+@=_-]+)*)/([A-Za-z0-9\.,\+=@_-]+)$` | The ARN of the Amazon Web Services managed policy. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |

### AuthenticationMethod

- Kind: union
- A structure that describes an authentication method that can be used by an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iam` | [IamAuthenticationMethod](shapes-1.md#iamauthenticationmethod) | no |  | A structure that describes details for IAM authentication. |

### AuthenticationMethodItem

- Kind: structure
- A structure that describes an authentication method and its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationMethodType` | [AuthenticationMethodType](shapes-1.md#authenticationmethodtype) | no |  | The type of authentication that is used by this method. |
| `AuthenticationMethod` | [AuthenticationMethod](shapes-1.md#authenticationmethod) | no |  | A structure that describes an authentication method. The contents of this structure is determined by the `AuthenticationMethodType`. |

### AuthenticationMethodType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |

### AuthorizationCodeGrant

- Kind: structure
- A structure that defines configuration settings for an application that supports the OAuth 2.0 Authorization Code Grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedirectUris` | list<string> | no | length 1..10 | A list of URIs that are valid locations to redirect a user's browser after the user is authorized.<br>Note:<br>RedirectUris is required when the grant type is `authorization_code`. |

### AuthorizedTokenIssuer

- Kind: structure
- A structure that describes a trusted token issuer and associates it with a set of authorized audiences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedTokenIssuerArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the trusted token issuer. |
| `AuthorizedAudiences` | list<string> | no | length 1..10 | An array list of authorized audiences, or applications, that can consume the tokens generated by the associated trusted token issuer. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Occurs when a conflict with a previous successful write is detected. This generally occurs when the previous write did not have time to propagate to the host serving the current request. A retry (with appropriate backoff logic) is the recommended response to this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CustomerManagedPolicyReference

- Kind: structure
- Specifies the name and path of a customer managed policy. You must have an IAM policy that matches the name and path in each Amazon Web Services account where you want to deploy your permission set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM policy that you have configured in each account where you want to deploy your permission set. |
| `Path` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path to the IAM policy that you have configured in each account where you want to deploy your permission set. The default is `/`. For more information, see [Friendly names and paths](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-friendly-names) in the IAM User Guide. |

### DisplayData

- Kind: structure
- A structure that describes how the portal represents an application provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayName` | string | no | length 1..100 | The name of the application provider that appears in the portal. |
| `IconUrl` | string | no | length 1..768; pattern `^(http\|https):\/\/.*$` | A URL that points to an icon that represents the application provider. |
| `Description` | string | no | length 1..128 | The description of the application provider that appears in the portal. |

### EncryptionConfiguration

- Kind: structure
- A structure that specifies the KMS key type and KMS key ARN used to encrypt data in your IAM Identity Center instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyType` | [KmsKeyType](shapes-1.md#kmskeytype) | yes |  | The type of KMS key used for encryption. |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:kms:([a-z]{2,}(-[a-z0-9]+)+){1}:[0-9]{12}:key/(mrk-[a-f0-9]{32}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The ARN of the KMS key used to encrypt data. Required when KeyType is CUSTOMER_MANAGED_KEY. Cannot be specified when KeyType is AWS_OWNED_KMS_KEY. |

### EncryptionConfigurationDetails

- Kind: structure
- The encryption configuration of your IAM Identity Center instance, including the key type, KMS key ARN, and current encryption status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyType` | [KmsKeyType](shapes-1.md#kmskeytype) | no |  | The type of KMS key used for encryption. |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:kms:([a-z]{2,}(-[a-z0-9]+)+){1}:[0-9]{12}:key/(mrk-[a-f0-9]{32}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The ARN of the KMS key currently used to encrypt data in your IAM Identity Center instance. |
| `EncryptionStatus` | [KmsKeyStatus](shapes-1.md#kmskeystatus) | no |  | The current status of encryption configuration. |
| `EncryptionStatusReason` | string | no | pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Provides additional context about the current encryption status. This field is particularly useful when the encryption status is UPDATE_FAILED. When encryption configuration update fails, this field contains information about the cause, which may include KMS key access issues, key not found errors, invalid key configuration, key in an invalid state, or a disabled key. |

### FederationProtocol

- Kind: enum

| Value | Description |
|---|---|
| `SAML` |  |
| `OAUTH` |  |

### Grant

- Kind: union
- The Grant union represents the set of possible configuration options for the selected grant type. Exactly one member of the union must be specified, and must match the grant type selected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationCode` | [AuthorizationCodeGrant](shapes-1.md#authorizationcodegrant) | no |  | Configuration options for the `authorization_code` grant type. |
| `JwtBearer` | [JwtBearerGrant](shapes-1.md#jwtbearergrant) | no |  | Configuration options for the `urn:ietf:params:oauth:grant-type:jwt-bearer` grant type. |
| `RefreshToken` | [RefreshTokenGrant](shapes-1.md#refreshtokengrant) | no |  | Configuration options for the `refresh_token` grant type. |
| `TokenExchange` | [TokenExchangeGrant](shapes-1.md#tokenexchangegrant) | no |  | Configuration options for the `urn:ietf:params:oauth:grant-type:token-exchange` grant type. |

### GrantItem

- Kind: structure
- A structure that defines a single grant and its configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantType` | [GrantType](shapes-1.md#granttype) | yes |  | The type of the selected grant. |
| `Grant` | [Grant](shapes-1.md#grant) | yes |  | The configuration structure for the selected grant. |

### GrantType

- Kind: enum

| Value | Description |
|---|---|
| `authorization_code` |  |
| `refresh_token` |  |
| `urn:ietf:params:oauth:grant-type:jwt-bearer` |  |
| `urn:ietf:params:oauth:grant-type:token-exchange` |  |

### IamAuthenticationMethod

- Kind: structure
- A structure that describes details for authentication that uses IAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActorPolicy` | document | yes |  | An IAM policy document in JSON. |

### InstanceAccessControlAttributeConfiguration

- Kind: structure
- Specifies the attributes to add to your attribute-based access control (ABAC) configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessControlAttributes` | list<[AccessControlAttribute](shapes-1.md#accesscontrolattribute)> | yes | length 0..50 | Lists the attributes that are configured for ABAC in the specified IAM Identity Center instance. |

### InstanceAccessControlAttributeConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `CREATION_IN_PROGRESS` |  |
| `CREATION_FAILED` |  |

### InstanceMetadata

- Kind: structure
- Provides information about the IAM Identity Center instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `IdentityStoreId` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]*$` | The identifier of the identity store that is connected to the Identity Center instance. |
| `IdentityStoreArn` | string | no | length 62..93; pattern `^arn:aws(-[a-z]{1,5}){0,3}:identitystore::\d{12}:identitystore/(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The ARN of the identity store that is connected to the Identity Center instance. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID number of the owner of the Identity Center instance. |
| `Name` | string | no | length 0..255; pattern `^[\w+=,.@-]+$` | The name of the Identity Center instance. |
| `CreatedDate` | timestamp | no |  | The date and time that the Identity Center instance was created. |
| `Status` | [InstanceStatus](shapes-1.md#instancestatus) | no |  | The current status of this Identity Center instance. |
| `StatusReason` | string | no | pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Provides additional context about the current status of the IAM Identity Center instance. This field is particularly useful when an instance is in a non-ACTIVE state, such as CREATE_FAILED. When an instance creation fails, this field contains information about the cause, which may include issues with KMS key configuration or insufficient permissions. |
| `PrimaryRegion` | string | no | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The primary Region where the IAM Identity Center instance was originally enabled. The primary Region cannot be removed. |
| `Regions` | list<[RegionMetadata](shapes-1.md#regionmetadata)> | no |  | The list of Regions enabled in the IAM Identity Center instance, including Regions with ACTIVE, ADDING, or REMOVING status. |

### InstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `ACTIVE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure with an internal server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### JwksRetrievalOption

- Kind: enum

| Value | Description |
|---|---|
| `OPEN_ID_DISCOVERY` |  |

### JwtBearerGrant

- Kind: structure
- A structure that defines configuration settings for an application that supports the JWT Bearer Token Authorization Grant. The `AuthorizedAudience` field is the aud claim. For more information, see [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedTokenIssuers` | list<[AuthorizedTokenIssuer](shapes-1.md#authorizedtokenissuer)> | no | length 1..10 | A list of allowed token issuers trusted by the Identity Center instances for this application.<br>Note:<br>`AuthorizedTokenIssuers` is required when the grant type is `JwtBearerGrant`. |

### KmsKeyStatus

- Kind: enum

| Value | Description |
|---|---|
| `UPDATING` |  |
| `ENABLED` |  |
| `UPDATE_FAILED` |  |

### KmsKeyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KMS_KEY` |  |
| `CUSTOMER_MANAGED_KEY` |  |

### ListAccountAssignmentsFilter

- Kind: structure
- A structure that describes a filter for account assignments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID number of an Amazon Web Services account that filters the results in the response. |

### ListApplicationAssignmentsFilter

- Kind: structure
- A structure that describes a filter for application assignments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of an application. |

### ListApplicationsFilter

- Kind: structure
- A structure that describes a filter for applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationAccount` | string | no | length 12..12; pattern `^\d{12}$` | An Amazon Web Services account ID number that filters the results in the response. |
| `ApplicationProvider` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | The ARN of an application provider that can filter the results in the response. |

### NetworkConfigurationInfo

- Kind: structure
- The network access controls for your Identity Center instance. These controls restrict which networks can reach your instance and applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpceAccessRequired` | boolean | yes |  | Specifies whether access to your Identity Center instance and to applications must originate from a VPC endpoint. When this value is `true` and no other field is specified, access is allowed from any VPC in your organization, or from any VPC in the Amazon Web Services account for an account instance, and applies to all applications. When this value is `false`, no network access control is enforced and the values of `RestrictSourceVpcs`, `AllowSourceIps`, and `ExcludeApplicationArns` are cleared. |
| `RestrictSourceVpcs` | list<string> | no | length 0..50 | Limits access to the VPC endpoints in the VPCs that you specify. These VPCs must be in your organization, or in the Amazon Web Services account for an account instance. If you don't specify this value, access is allowed from any VPC in your organization or Amazon Web Services account. |
| `AllowSourceIps` | list<string> | no | length 0..50 | Allows access from the IPv4 or IPv6 CIDR blocks that you specify, in addition to the VPCs allowed by `RestrictSourceVpcs`. If you don't specify this value, no additional IP address ranges are allowed. |
| `ExcludeApplicationArns` | list<string> | no | length 0..50 | Exempts the applications that you specify from the network access control, so that access to them is unchanged. You can specify both Amazon Web Services managed applications and customer managed applications, and you can use wildcards. These applications are not restricted by `RestrictSourceVpcs` or `AllowSourceIps`. If you don't specify this value, the controls apply to all applications. |

### OidcJwtConfiguration

- Kind: structure
- A structure that describes configuration settings for a trusted token issuer that supports OpenID Connect (OIDC) and JSON Web Tokens (JWTs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssuerUrl` | string | yes | length 1..512; pattern `^https?:\/\/[-a-zA-Z0-9+&@\/%=~_\|!:,.;]*[-a-zA-Z0-9+&@\/%=~_\|]$` | The URL that IAM Identity Center uses for OpenID Discovery. OpenID Discovery is used to obtain the information required to verify the tokens that the trusted token issuer generates. |
| `ClaimAttributePath` | string | yes | length 1..255; pattern `^\p{L}+(?:(\.\|\_)\p{L}+){0,2}$` | The path of the source attribute in the JWT from the trusted token issuer. The attribute mapped by this JMESPath expression is compared against the attribute mapped by `IdentityStoreAttributePath` when a trusted token issuer token is exchanged for an IAM Identity Center token. |
| `IdentityStoreAttributePath` | string | yes | length 1..255; pattern `^\p{L}+(?:\.\p{L}+){0,2}$` | The path of the destination attribute in a JWT from IAM Identity Center. The attribute mapped by this JMESPath expression is compared against the attribute mapped by `ClaimAttributePath` when a trusted token issuer token is exchanged for an IAM Identity Center token. |
| `JwksRetrievalOption` | [JwksRetrievalOption](shapes-1.md#jwksretrievaloption) | yes |  | The method that the trusted token issuer can use to retrieve the JSON Web Key Set used to verify a JWT. |

### OidcJwtUpdateConfiguration

- Kind: structure
- A structure that describes updated configuration settings for a trusted token issuer that supports OpenID Connect (OIDC) and JSON Web Tokens (JWTs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClaimAttributePath` | string | no | length 1..255; pattern `^\p{L}+(?:(\.\|\_)\p{L}+){0,2}$` | The path of the source attribute in the JWT from the trusted token issuer. The attribute mapped by this JMESPath expression is compared against the attribute mapped by `IdentityStoreAttributePath` when a trusted token issuer token is exchanged for an IAM Identity Center token. |
| `IdentityStoreAttributePath` | string | no | length 1..255; pattern `^\p{L}+(?:\.\p{L}+){0,2}$` | The path of the destination attribute in a JWT from IAM Identity Center. The attribute mapped by this JMESPath expression is compared against the attribute mapped by `ClaimAttributePath` when a trusted token issuer token is exchanged for an IAM Identity Center token. |
| `JwksRetrievalOption` | [JwksRetrievalOption](shapes-1.md#jwksretrievaloption) | no |  | The method that the trusted token issuer can use to retrieve the JSON Web Key Set used to verify a JWT. |

### OperationStatusFilter

- Kind: structure
- Filters the operation status list based on the passed attribute value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatusValues](shapes-1.md#statusvalues) | no |  | Filters the list operations result based on the status attribute. |

### PermissionSet

- Kind: structure
- An entity that contains IAM policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..32; pattern `^[\w+=,.@-]+$` | The name of the permission set. |
| `PermissionSetArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `Description` | string | no | length 1..700; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the PermissionSet. |
| `CreatedDate` | timestamp | no |  | The date that the permission set was created. |
| `SessionDuration` | string | no | length 1..100; pattern `^(-?)P(?=\d\|T\d)(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)([DW]))?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)?$` | The length of time that the application user sessions are valid for in the ISO-8601 standard. |
| `RelayState` | string | no | length 1..240; pattern `^[a-zA-Z0-9&$@#\\\/%?=~\-_'"\|!:,.;*+\[\]\ \(\)\{\}]+$` | Used to redirect users within the application during the federation authentication process. |

### PermissionSetProvisioningStatus

- Kind: structure
- A structure that is used to provide the status of the provisioning operation for a specified permission set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatusValues](shapes-1.md#statusvalues) | no |  | The status of the permission set provisioning process. |
| `RequestId` | string | no | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier for tracking the request operation that is generated by the universally unique identifier (UUID) workflow. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The identifier of the Amazon Web Services account from which to list the assignments. |
| `PermissionSetArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set that is being provisioned. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `FailureReason` | string | no | pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The message that contains an error or exception in case of an operation failure. |
| `CreatedDate` | timestamp | no |  | The date that the permission set was created. |

### PermissionSetProvisioningStatusMetadata

- Kind: structure
- Provides information about the permission set provisioning status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatusValues](shapes-1.md#statusvalues) | no |  | The status of the permission set provisioning process. |
| `RequestId` | string | no | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier for tracking the request operation that is generated by the universally unique identifier (UUID) workflow. |
| `CreatedDate` | timestamp | no |  | The date that the permission set was created. |

### PermissionsBoundary

- Kind: structure
- Specifies the configuration of the Amazon Web Services managed or customer managed policy that you want to set as a permissions boundary. Specify either `CustomerManagedPolicyReference` to use the name and path of a customer managed policy, or `ManagedPolicyArn` to use the ARN of an Amazon Web Services managed policy. A permissions boundary represents the maximum permissions that any policy can grant your role. For more information, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.<br>Important:<br>Policies used as permissions boundaries don't provide permissions. You must also attach an IAM policy to the role. To learn how the effective permissions for a role are evaluated, see [IAM JSON policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerManagedPolicyReference` | [CustomerManagedPolicyReference](shapes-1.md#customermanagedpolicyreference) | no |  | Specifies the name and path of a customer managed policy. You must have an IAM policy that matches the name and path in each Amazon Web Services account where you want to deploy your permission set. |
| `ManagedPolicyArn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:iam::aws:policy((/[A-Za-z0-9\.,\+@=_-]+)*)/([A-Za-z0-9\.,\+=@_-]+)$` | The Amazon Web Services managed policy ARN that you want to attach to a permission set as a permissions boundary. |

### PortalOptions

- Kind: structure
- A structure that describes the options for the access portal associated with an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SignInOptions` | [SignInOptions](shapes-1.md#signinoptions) | no |  | A structure that describes the sign-in options for the access portal. |
| `Visibility` | [ApplicationVisibility](shapes-1.md#applicationvisibility) | no | model default `"ENABLED"` | Indicates whether this application is visible in the access portal. |

### PrincipalType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |

### ProvisionTargetType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_ACCOUNT` |  |
| `ALL_PROVISIONED_ACCOUNTS` |  |

### ProvisioningStatus

- Kind: enum

| Value | Description |
|---|---|
| `LATEST_PERMISSION_SET_PROVISIONED` |  |
| `LATEST_PERMISSION_SET_NOT_PROVISIONED` |  |

### RefreshTokenGrant

- Kind: structure
- A structure that defines configuration settings for an application that supports the OAuth 2.0 Refresh Token Grant. For more, see [RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-1.5).

(no members)

### RegionMetadata

- Kind: structure
- Contains information about an enabled Region of an IAM Identity Center instance, including the Region name, status, date added, and whether it is the primary Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The Amazon Web Services Region name. |
| `Status` | [RegionStatus](shapes-1.md#regionstatus) | no |  | The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region extension workflow is in progress), or REMOVING (Region removal workflow is in progress). |
| `AddedDate` | timestamp | no |  | The timestamp when the Region was added to the IAM Identity Center instance. For the primary Region, this is the instance creation time. |
| `IsPrimaryRegion` | boolean | no | model default `false` | Indicates whether this is the primary Region where the IAM Identity Center instance was originally enabled. The primary Region cannot be removed. |

### RegionScope

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT_REGION` |  |
| `ALL_REGIONS` |  |

### RegionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ADDING` |  |
| `REMOVING` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Indicates that a requested resource is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ResourceNotFoundExceptionReason](shapes-1.md#resourcenotfoundexceptionreason) | no |  | The reason for the resource not found exception. |

### ResourceNotFoundExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_NotFoundException` |  |

### ResourceServerConfig

- Kind: structure
- A structure that describes the configuration of a resource server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scopes` | map<string, [ResourceServerScopeDetails](shapes-1.md#resourceserverscopedetails)> | no |  | A list of the IAM Identity Center access scopes that are associated with this resource server. |

### ResourceServerScopeDetails

- Kind: structure
- A structure that describes details for an IAM Identity Center access scope that is associated with a resource server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LongDescription` | string | no | length 1..128 | The description of an access scope for a resource server. |
| `DetailedTitle` | string | no | length 1..128 | The title of an access scope for a resource server. |

### ScopeDetails

- Kind: structure
- A structure that describes an IAM Identity Center access scope and its authorized targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | string | yes | pattern `^([A-Za-z0-9_]{1,50})(:[A-Za-z0-9_]{1,50}){0,1}(:[A-Za-z0-9_]{1,50}){0,1}$` | The name of the access scope. |
| `AuthorizedTargets` | list<string> | no | length 1..10 | An array list of ARNs of applications. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Indicates that the principal has crossed the permitted number of resources that can be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SignInOptions

- Kind: structure
- A structure that describes the sign-in options for an application portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Origin` | [SignInOrigin](shapes-1.md#signinorigin) | yes |  | This determines how IAM Identity Center navigates the user to the target application. It can be one of the following values:<br>- `APPLICATION`: IAM Identity Center redirects the customer to the configured `ApplicationUrl`.<br>- `IDENTITY_CENTER`: IAM Identity Center uses SAML identity-provider initiated authentication to sign the customer directly into a SAML-based application. |
| `ApplicationUrl` | string | no | length 1..512; pattern `^http(s)?:\/\/[-a-zA-Z0-9+&@#\/%?=~_\|!:,.;]*[-a-zA-Z0-9+&bb@#\/%?=~_\|]$` | The URL that accepts authentication requests for an application. This is a required parameter if the `Origin` parameter is `APPLICATION`. |

### SignInOrigin

- Kind: enum

| Value | Description |
|---|---|
| `IDENTITY_CENTER` |  |
| `APPLICATION` |  |

### StatusValues

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |

### Tag

- Kind: structure
- A set of key-value pairs that are used to manage the resource. Tags can only be applied to permission sets and cannot be applied to corresponding roles that IAM Identity Center creates in Amazon Web Services accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key for the tag. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_ACCOUNT` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Indicates that the principal has crossed the throttling limits of the API operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ThrottlingExceptionReason](shapes-1.md#throttlingexceptionreason) | no |  | The reason for the throttling exception. |

### ThrottlingExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_ThrottlingException` |  |

### TokenExchangeGrant

- Kind: structure
- A structure that defines configuration settings for an application that supports the OAuth 2.0 Token Exchange Grant. For more information, see [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693).

(no members)

### TrustedTokenIssuerConfiguration

- Kind: union
- A structure that describes the configuration of a trusted token issuer. The structure and available settings are determined by the type of the trusted token issuer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OidcJwtConfiguration` | [OidcJwtConfiguration](shapes-1.md#oidcjwtconfiguration) | no |  | A structure that describes the settings for a trusted token issuer that works with OpenID Connect (OIDC) by using JSON Web Tokens (JWT). |

### TrustedTokenIssuerMetadata

- Kind: structure
- A structure that describes a trusted token issuer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedTokenIssuerArn` | string | no | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the trusted token issuer configuration in the instance of IAM Identity Center. |
| `Name` | string | no | length 1..255; pattern `^[\w+=,.@-]+$` | The name of the trusted token issuer configuration in the instance of IAM Identity Center. |
| `TrustedTokenIssuerType` | [TrustedTokenIssuerType](shapes-1.md#trustedtokenissuertype) | no |  | The type of trusted token issuer. |

### TrustedTokenIssuerType

- Kind: enum

| Value | Description |
|---|---|
| `OIDC_JWT` |  |

### TrustedTokenIssuerUpdateConfiguration

- Kind: union
- A structure that contains details to be updated for a trusted token issuer configuration. The structure and settings that you can include depend on the type of the trusted token issuer being updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OidcJwtConfiguration` | [OidcJwtUpdateConfiguration](shapes-1.md#oidcjwtupdateconfiguration) | no |  | A structure that describes an updated configuration for a trusted token issuer that uses OpenID Connect (OIDC) with JSON web tokens (JWT). |

### UpdateApplicationPortalOptions

- Kind: structure
- A structure that describes the options for the access portal associated with an application that can be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SignInOptions` | [SignInOptions](shapes-1.md#signinoptions) | no |  |  |

### UserBackgroundSessionApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed because it contains a syntax error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the validation exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_InvalidKeyUsageException` |  |
| `KMS_InvalidStateException` |  |
| `KMS_DisabledException` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
