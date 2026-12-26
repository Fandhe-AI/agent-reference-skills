---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider data types (cognito-identity-provider) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cognito-identity-provider`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json#L18821-L18831 (shape `ResourceServerManagedByType`, lines 18821-18831 of the model file, verbatim):

```json
    "com.amazonaws.cognitoidentityprovider#ResourceServerManagedByType": {
      "type": "enum",
      "members": {
        "COGNITO": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "COGNITO"
          }
        }
      }
    },
```

## Options / Props

### AdminResetUserPasswordMessageActionType

- Kind: enum

| Value | Description |
|---|---|
| `SEND` |  |
| `SUPPRESS` |  |

### ManagedLoginBrandingAssociationType

- Kind: structure
- The assignment between a managed login branding style and a user pool app client. The app client displays the style that it's assigned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the branding style and the app client. |
| `ManagedLoginBrandingId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the branding style that the app client displays. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that displays the branding style. |
| `CreationDate` | timestamp | yes |  | The date and time when the app client was assigned the branding style. When you move an app client from one style to another, this is the date and time of the move. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601. |

### ManagedLoginBrandingsDescriptionType

- Kind: structure
- A summary of a managed login branding style. Doesn't include the style's settings and assets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagedLoginBrandingId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the branding style. |
| `ManagedLoginBrandingName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The friendly name of the branding style. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the branding style. |
| `UseCognitoProvidedValues` | boolean | no | model default `false` | Specifies whether the style applies the default branding style options that are managed by Amazon Cognito. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### PreTokenGenerationVersionConfigType

- Kind: structure
- The properties of a pre token generation Lambda trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaVersion` | [PreTokenGenerationLambdaVersionType](shapes-1.md#pretokengenerationlambdaversiontype) | yes |  | The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered versions add fields that support new features. |
| `LambdaArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger.<br>This parameter and the `PreTokenGeneration` property of `LambdaConfig` have the same value. For new instances of pre token generation triggers, set `LambdaArn`. |

### PreconditionNotMetException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a precondition is not met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when a precondition is not met. |

### PreventUserExistenceErrorTypes

- Kind: enum

| Value | Description |
|---|---|
| `LEGACY` |  |
| `ENABLED` |  |

### ProviderDescription

- Kind: structure
- The details of a user pool identity provider (IdP), including name and type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the IdP, for example `MySAMLProvider`. |
| `ProviderType` | [IdentityProviderTypeType](shapes-1.md#identityprovidertypetype) | no |  | The type of the provider, for example `SAML`. Amazon Cognito supports SAML 2.0, OIDC, and social IdPs. User pools list supported social IdPs by name in this response parameter: Facebook, Google, Login with Amazon, and Sign in with Apple. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### ProviderUserIdentifierType

- Kind: structure
- The characteristics of a source or destination user for linking a federated user profile to a local user profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the provider, such as Facebook, Google, or Login with Amazon. |
| `ProviderAttributeName` | string | no | length 0..131072 | The name of the provider attribute to link to, such as `NameID`. |
| `ProviderAttributeValue` | string | no | length 0..131072 | The value of the provider attribute to link to, such as `xxxxx_account`. |

### RecoveryOptionNameType

- Kind: enum

| Value | Description |
|---|---|
| `verified_email` |  |
| `verified_phone_number` |  |
| `admin_only` |  |

### RecoveryOptionType

- Kind: structure
- A recovery option for a user. The `AccountRecoverySettingType` data type is an array of this object. Each `RecoveryOptionType` has a priority property that determines whether it is a primary or secondary option.<br>For example, if `verified_email` has a priority of `1` and `verified_phone_number` has a priority of `2`, your user pool sends account-recovery messages to a verified email address but falls back to an SMS message if the user has a verified phone number. The `admin_only` option prevents self-service account recovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | yes | range 1..2 | Your priority preference for using the specified attribute in account recovery. The highest priority is `1`. |
| `Name` | [RecoveryOptionNameType](shapes-2.md#recoveryoptionnametype) | yes |  | The recovery method that this object sets a recovery option for. |

### RefreshTokenReuseException

- Kind: structure (error, client, HTTP 400)
- This exception is throw when your application requests token refresh with a refresh token that has been invalidated by refresh-token rotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RefreshTokenRotationType

- Kind: structure
- The configuration of your app client for refresh token rotation. When enabled, your app client issues new ID, access, and refresh tokens when users renew their sessions with refresh tokens. When disabled, token refresh issues only ID and access tokens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [FeatureType](shapes-1.md#featuretype) | yes |  | The state of refresh token rotation for the current app client. |
| `RetryGracePeriodSeconds` | integer | no | range 0..60 | When you request a token refresh with `GetTokensFromRefreshToken`, the original refresh token that you're rotating out can remain valid for a period of time of up to 60 seconds. This allows for client-side retries. When `RetryGracePeriodSeconds` is `0`, the grace period is disabled and a successful request immediately invalidates the submitted refresh token. |

### ReplicaRoleType

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `SECONDARY` |  |

### ReplicaStatusType

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `DELETING` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when the Amazon Cognito service can't find the requested resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the Amazon Cognito service returns a resource not found exception. |

### ResourceServerManagedByType

- Kind: enum

| Value | Description |
|---|---|
| `COGNITO` |  |

### ResourceServerScopeType

- Kind: structure
- One custom scope associated with a user pool resource server. This data type is a member of `ResourceServerScopeType`. For more information, see [Scopes, M2M, and API authorization with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScopeName` | string | yes | length 1..256; pattern `^[\x21\x23-\x2E\x30-\x5B\x5D-\x7E]+$` | The name of the scope. Amazon Cognito renders custom scopes in the format `resourceServerIdentifier/ScopeName`. For example, if this parameter is `exampleScope` in the resource server with the identifier `exampleResourceServer`, you request and receive the scope `exampleResourceServer/exampleScope`. |
| `ScopeDescription` | string | yes | length 1..256 | A friendly description of a custom scope. |

### ResourceServerType

- Kind: structure
- The details of a resource server configuration and associated custom scopes in a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the resource server configuration. |
| `Identifier` | string | no | length 1..256; pattern `^[\x21\x23-\x5B\x5D-\x7E]+$` | A unique resource server identifier for the resource server. The identifier can be an API friendly name like `solar-system-data`. You can also set an API URL like `https://solar-system-data-api.example.com` as your identifier.<br>Amazon Cognito represents scopes in the access token in the format `$resource-server-identifier/$scope`. Longer scope-identifier strings increase the size of your access tokens. |
| `Name` | string | no | length 1..256; pattern `^[\w\s+=,.@-]+$` | The name of the resource server. |
| `Scopes` | list<[ResourceServerScopeType](shapes-2.md#resourceserverscopetype)> | no | length 0..100 | A list of scopes that are defined for the resource server. |
| `ManagedBy` | [ResourceServerManagedByType](shapes-2.md#resourceservermanagedbytype) | no |  | This value is reserved for resource servers that Amazon Cognito manages. Resource servers that you create don't have this value. |

### RestorationDescriptionType

- Kind: structure
- A summary of a point-in-time recovery of a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestoreId` | string | no | length 36..36; pattern `^[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}$` | The ID of the recovery. |
| `RestoreStatus` | [RestoreStatusType](shapes-2.md#restorestatustype) | no |  | The status of the recovery. For a description of each status, see the `RestoreStatus` parameter of `RestorationType`. |
| `RestoreTimestamp` | timestamp | no |  | The point in time that the recovery restores the user pool to. |

### RestorationType

- Kind: structure
- The details of a point-in-time recovery of a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestoreId` | string | no | length 36..36; pattern `^[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}$` | The ID of the recovery. Use this ID in requests to describe, start, or cancel the recovery. |
| `RestoreStatus` | [RestoreStatusType](shapes-2.md#restorestatustype) | no |  | The status of the recovery. Can be one of the following values.<br>PREVIEW_GENERATING<br>Amazon Cognito is generating the recovery preview, which might not be available immediately. Write operations in the user pool are paused.<br>PREVIEW_GENERATED<br>The recovery preview is ready for review. Write operations in the user pool are paused. Within 24 hours after you initiate the recovery, apply it with a `StartPointInTimeRecovery` request or discard it with a `CancelPointInTimeRecovery` request.<br>PREVIEW_CANCELLED<br>You canceled the recovery. Amazon Cognito resumed write operations and didn't change your user pool data.<br>PREVIEW_GENERATION_FAILED<br>Amazon Cognito couldn't generate the recovery preview. Amazon Cognito resumed write operations and didn't change your user pool data. You can initiate a new recovery.<br>PREVIEW_EXPIRED<br>You didn't start or cancel the recovery within 24 hours after you initiated it. Amazon Cognito resumed write operations and didn't change your user pool data.<br>RESTORING<br>Amazon Cognito is restoring user data in the user pool to its state at the recovery point. Write operations in the user pool are paused.<br>RESTORE_COMPLETED<br>Amazon Cognito restored your user pool to its state at the recovery point and resumed write operations.<br>TEMPORARY_INTERNAL_ERROR_SEE_SUPPORT_CASE<br>The recovery encountered an internal error. Write operations in the user pool remain paused. Amazon Web Services Support contacts you through a support case to resolve the issue.<br>AWS_ABORTED<br>Amazon Cognito stopped the recovery because of an internal failure. Write operations in the user pool remain paused, and you can't cancel or retry the recovery. Amazon Web Services Support contacts you through a support case to resolve the issue. |
| `RestoreTimestamp` | timestamp | no |  | The point in time that the recovery restores the user pool to. |
| `TriggerTimestamp` | timestamp | no |  | The end of the period of changes that the recovery reverts. This time is shortly after the time that you initiated the recovery. The recovery reverts changes to user data that occurred between `RestoreTimestamp` and `TriggerTimestamp`. |
| `RestorePreview` | list<[RestorePreviewType](shapes-2.md#restorepreviewtype)> | no |  | The recovery preview. For each type of entity, the preview shows the number of entities that the recovery creates, updates, and deletes. The preview doesn't include user data. Amazon Cognito returns the preview when it's available. |

### RestorePreviewType

- Kind: structure
- The number of entities of one type that a point-in-time recovery creates, updates, and deletes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entity` | string | no | length 0..131072 | The type of user pool entity that the recovery changes. Can be one of the following values.<br>Users<br>User profiles, including their attributes.<br>Groups<br>User pool groups.<br>User MFAs<br>The MFA settings of users.<br>Passkeys<br>The passkeys that users registered. |
| `CreateCount` | long | no | model default `0` | The number of entities of this type that the recovery creates. These entities existed at the recovery point and were deleted after it. |
| `UpdateCount` | long | no | model default `0` | The number of entities of this type that the recovery reverts to their state at the recovery point. These entities were modified after the recovery point. |
| `DeleteCount` | long | no | model default `0` | The number of entities of this type that the recovery deletes. These entities were created after the recovery point. |

### RestoreStatusType

- Kind: enum

| Value | Description |
|---|---|
| `PREVIEW_GENERATING` |  |
| `PREVIEW_GENERATED` |  |
| `PREVIEW_CANCELLED` |  |
| `PREVIEW_GENERATION_FAILED` |  |
| `PREVIEW_EXPIRED` |  |
| `RESTORING` |  |
| `RESTORE_COMPLETED` |  |
| `TEMPORARY_INTERNAL_ERROR_SEE_SUPPORT_CASE` |  |
| `AWS_ABORTED` |  |

### RevokeAssociatedSessionsType

- Kind: enum
- Controls whether revoking a session also revokes the sessions that are linked to it. `NONE` revokes only the targeted session. `LINKED` also revokes the directly linked session or sessions, interpreted relative to the type of the targeted session: revoking a token session also revokes the parent SSO session it came through, and revoking an SSO session also revokes the token sessions that came through it. The set of linked sessions is eventually consistent, so associated sessions are typically revoked within a few seconds.

| Value | Description |
|---|---|
| `NONE` |  |
| `LINKED` |  |

### RiskConfigurationType

- Kind: structure
- The settings of risk configuration for threat protection with threat protection in a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that has the risk configuration applied. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The app client where this configuration is applied. When this parameter isn't present, the risk configuration applies to all user pool app clients that don't have client-level settings. |
| `CompromisedCredentialsRiskConfiguration` | [CompromisedCredentialsRiskConfigurationType](shapes-1.md#compromisedcredentialsriskconfigurationtype) | no |  | Settings for compromised-credentials actions and authentication types with threat protection in full-function `ENFORCED` mode. |
| `AccountTakeoverRiskConfiguration` | [AccountTakeoverRiskConfigurationType](shapes-1.md#accounttakeoverriskconfigurationtype) | no |  | The settings for automated responses and notification templates for adaptive authentication with threat protection. |
| `RiskExceptionConfiguration` | [RiskExceptionConfigurationType](shapes-2.md#riskexceptionconfigurationtype) | no |  | Exceptions to the risk evaluation configuration, including always-allow and always-block IP address ranges. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### RiskDecisionType

- Kind: enum

| Value | Description |
|---|---|
| `NoRisk` |  |
| `AccountTakeover` |  |
| `Block` |  |

### RiskExceptionConfigurationType

- Kind: structure
- Exceptions to the risk evaluation configuration, including always-allow and always-block IP address ranges.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockedIPRangeList` | list<string> | no | length 0..200 | An always-block IP address list. Overrides the risk decision and always blocks authentication requests. This parameter is displayed and set in CIDR notation. |
| `SkippedIPRangeList` | list<string> | no | length 0..200 | An always-allow IP address list. Risk detection isn't performed on the IP addresses in this range list. This parameter is displayed and set in CIDR notation. |

### RiskLevelType

- Kind: enum

| Value | Description |
|---|---|
| `Low` |  |
| `Medium` |  |
| `High` |  |

### RoutingType

- Kind: structure
- Specifies routing configuration for user pool domains. Contains failover settings for multi-region deployments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Failover` | [FailoverType](shapes-1.md#failovertype) | no |  | The failover configuration that specifies the secondary region and health check settings. |

### S3ConfigurationType

- Kind: structure
- Configuration for the Amazon S3 bucket destination of user activity log export with threat protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | no | length 3..1024; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:::[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of an Amazon S3 bucket that's the destination for threat protection log export. |

### SMSMfaSettingsType

- Kind: structure
- A user's preference for using SMS message multi-factor authentication (MFA). Turns SMS MFA on and off, and can set SMS as preferred when other MFA options are available. You can't turn off SMS MFA for any of your users when MFA is required in your user pool; you can only set the type that your user prefers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Specifies whether SMS message MFA is activated. If an MFA type is activated for a user, the user will be prompted for MFA during all sign-in attempts, unless device tracking is turned on and the device has been trusted. |
| `PreferredMfa` | boolean | no | model default `false` | Specifies whether SMS is the preferred MFA method. If true, your user pool prompts the specified user for a code delivered by SMS message after username-password sign-in succeeds. |

### SchemaAttributeType

- Kind: structure
- A list of the user attributes and their properties in your user pool. The attribute schema contains standard attributes, custom attributes with a `custom:` prefix, and developer attributes with a `dev:` prefix. For more information, see [User pool attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html).<br>Developer-only `dev:` attributes are a legacy feature of user pools, and are read-only to all app clients. You can create and update developer-only attributes only with IAM-authenticated API operations. Use app client read/write permissions instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..20; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of your user pool attribute. When you create or update a user pool, adding a schema attribute creates a custom or developer-only attribute. When you add an attribute with a `Name` value of `MyAttribute`, Amazon Cognito creates the custom attribute `custom:MyAttribute`. When `DeveloperOnlyAttribute` is `true`, Amazon Cognito creates your attribute as `dev:MyAttribute`. In an operation that describes a user pool, Amazon Cognito returns this value as `value` for standard attributes, `custom:value` for custom attributes, and `dev:value` for developer-only attributes.. |
| `AttributeDataType` | [AttributeDataType](shapes-1.md#attributedatatype) | no |  | The data format of the values for your attribute. When you choose an `AttributeDataType`, Amazon Cognito validates the input against the data type. A custom attribute value in your user's ID token is always a string, for example `"custom:isMember" : "true"` or `"custom:YearsAsMember" : "12"`. |
| `DeveloperOnlyAttribute` | boolean | no |  | Note:<br>You should use [WriteAttributes](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UserPoolClientType.html#CognitoUserPools-Type-UserPoolClientType-WriteAttributes) in the user pool client to control how attributes can be mutated for new use cases instead of using `DeveloperOnlyAttribute`.<br>Specifies whether the attribute type is developer only. This attribute can only be modified by an administrator. Users won't be able to modify this attribute using their access token. For example, `DeveloperOnlyAttribute` can be modified using AdminUpdateUserAttributes but can't be updated using UpdateUserAttributes. |
| `Mutable` | boolean | no |  | Specifies whether the value of the attribute can be changed.<br>Any user pool attribute whose value you map from an IdP attribute must be mutable, with a parameter value of `true`. Amazon Cognito updates mapped attributes when users sign in to your application through an IdP. If an attribute is immutable, Amazon Cognito throws an error when it attempts to update the attribute. For more information, see [Specifying Identity Provider Attribute Mappings for Your User Pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-specifying-attribute-mapping.html). |
| `Required` | boolean | no |  | Specifies whether a user pool attribute is required. If the attribute is required and the user doesn't provide a value, registration or sign-in will fail. |
| `NumberAttributeConstraints` | [NumberAttributeConstraintsType](shapes-1.md#numberattributeconstraintstype) | no |  | Specifies the constraints for an attribute of the number type. |
| `StringAttributeConstraints` | [StringAttributeConstraintsType](shapes-2.md#stringattributeconstraintstype) | no |  | Specifies the constraints for an attribute of the string type. |

### ScopeDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified scope doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SecurityPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `TLS_V1` |  |
| `TLS_V1_2_2021` |  |
| `TLS_V1_3_2025` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 400)
- The request exceeded your account's service quota. To increase your limit, use or submit a Service Quotas increase request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SessionDescriptionType

- Kind: structure
- Describes an active user session. Amazon Cognito returns this type in the responses of `ListUserSessions` and `AdminListUserSessions`, for both token sessions and SSO sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | no | length 28..28; pattern `^(tkn\|sso)[a-z0-9]{25}$` | The unique identifier for the session. This is a 28-character string of lowercase letters and digits, prefixed with `tkn` for a token session or `sso` for an SSO session. |
| `SessionType` | [SessionTypeType](shapes-2.md#sessiontypetype) | no |  | The type of the session. Valid values are `TOKEN` and `SSO`. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that the session belongs to. |
| `CreateDate` | timestamp | no |  | The date and time when the session was created. |
| `LastActiveDate` | timestamp | no |  | The date and time of the most recent activity on the session. For a token session, this is the most recent token refresh or rotation; a new authentication creates a new token session rather than updating an existing one. For an SSO session, this is the most recent authentication, token grant, or token rotation. |
| `DeviceType` | string | no | length 0..1024 | A description of the device associated with the most recent activity on the session, derived from the parsed user agent (operating system and browser or app). Amazon Cognito overwrites this value on each sign-in, refresh, and rotation. The value can be `unknown`. The maximum length is 1,024 characters. |
| `LastIPAddress` | string | no | length 0..128; sensitive | The IP address associated with the most recent activity on the session. Amazon Cognito overwrites this value on each refresh and rotation. The maximum length is 128 characters. |
| `LastLocation` | [SessionLocationType](shapes-2.md#sessionlocationtype) | no |  | The geographic location of the most recent activity on the session, derived from the IP address. |
| `OriginSessionId` | string | no | length 28..28; pattern `^(tkn\|sso)[a-z0-9]{25}$` | For a token session, the ID of the SSO session that the token session originated from. This value is null for sessions that were initiated through the API and didn't come through an SSO session. Amazon Cognito returns this value for token sessions only. |
| `IsCurrentSession` | boolean | no |  | Specifies whether this session matches the access token supplied in the request. This value is always `false` for the `AdminListUserSessions` operation, which doesn't take an access token. |

### SessionLocationType

- Kind: structure
- The geographic location of the most recent activity on a session, derived from the IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `City` | string | no | length 0..256 | The city of the most recent activity on the session, derived from the IP address. This value can be null if geo-IP resolution fails. The maximum length is 256 characters. |
| `Country` | string | no | length 0..256 | The country of the most recent activity on the session, derived from the IP address and returned in English (for example, `United States`). This is a country name as returned by the geo-IP database, not an ISO country code, and can be `unknown` if geo-IP resolution fails. |

### SessionTypeType

- Kind: enum
- The type of a user session. `TOKEN` identifies a token session, which represents an app's authenticated session for a user and is tied to a refresh token. `SSO` identifies an SSO session, which is a single sign-on (SSO) session that records an authentication through managed login and can let the user sign in to other apps without re-authenticating.

| Value | Description |
|---|---|
| `TOKEN` |  |
| `SSO` |  |

### SignInPolicyType

- Kind: structure
- The policy for allowed types of authentication in a user pool. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedFirstAuthFactors` | list<[AuthFactorType](shapes-1.md#authfactortype)> | no | length 1..5 | The sign-in methods that a user pool supports as the first factor. You can permit users to start authentication with a standard username and password, or with other one-time password and hardware factors.<br>Note:<br>`SOFTWARE_TOKEN` is not currently supported as a first auth factor. Do not include this value in `AllowedFirstAuthFactors`. |

### SmsConfigurationType

- Kind: structure
- User pool configuration for delivery of SMS messages with Amazon Simple Notification Service. To send SMS messages with Amazon SNS in the Amazon Web Services Region that you want, the Amazon Cognito user pool uses an Identity and Access Management (IAM) role in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnsCallerArn` | string | no | length 0..2048; pattern `^(arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?)?$`; model default `""` | The Amazon Resource Name (ARN) of the Amazon SNS caller. This is the ARN of the IAM role in your Amazon Web Services account that Amazon Cognito will use to send SMS messages. SMS messages are subject to a [spending limit](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-email-phone-verification.html). |
| `ExternalId` | string | no | length 0..131072 | The external ID provides additional security for your IAM role. You can use an `ExternalId` with the IAM role that you use with Amazon SNS to send SMS messages for your user pool. If you provide an `ExternalId`, your Amazon Cognito user pool includes it in the request to assume your IAM role. You can configure the role trust policy to require that Amazon Cognito, and any principal, provide the `ExternalID`. If you use the Amazon Cognito Management Console to create a role for SMS multi-factor authentication (MFA), Amazon Cognito creates a role with the required permissions and a trust policy that demonstrates use of the `ExternalId`.<br>For more information about the `ExternalId` of a role, see [How to use an external ID when granting access to your Amazon Web Services resources to a third party](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html). |
| `SnsRegion` | string | no | length 5..32 | The Amazon Web Services Region to use with Amazon SNS integration. You can choose the same Region as your user pool, or a supported Legacy Amazon SNS alternate Region.<br>Amazon Cognito resources in the Asia Pacific (Seoul) Amazon Web Services Region must use your Amazon SNS configuration in the Asia Pacific (Tokyo) Region. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html). |
| `EumsSms` | [EumsSmsConfigurationType](shapes-1.md#eumssmsconfigurationtype) | no |  | The configuration for sending SMS messages through Amazon Web Services End User Messaging SMS, as an alternative to Amazon SNS. In a user pool, provide either the Amazon SNS configuration (`SnsCallerArn`) or this configuration, but not both. In Amazon Web Services Regions where Amazon SNS is not available, this configuration is required. |

### SmsMfaConfigType

- Kind: structure
- The configuration of multi-factor authentication (MFA) with SMS messages in a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SmsAuthenticationMessage` | string | no | length 6..140; pattern `\{####\}` | The SMS authentication message that will be sent to users with the code they must sign in with. The message must contain the `{####}` placeholder. Your user pool replaces the placeholder with the MFA code. If this parameter isn't provided, your user pool sends a default message. |
| `SmsConfiguration` | [SmsConfigurationType](shapes-2.md#smsconfigurationtype) | no |  | User pool configuration for delivery of SMS messages with Amazon Simple Notification Service. To send SMS messages with Amazon SNS in the Amazon Web Services Region that you want, the Amazon Cognito user pool uses an Identity and Access Management (IAM) role in your Amazon Web Services account.<br>You can set `SmsConfiguration` in `CreateUserPool` and `UpdateUserPool`, or in `SetUserPoolMfaConfig`. |

### SoftwareTokenMFANotFoundException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the software token time-based one-time password (TOTP) multi-factor authentication (MFA) isn't activated for the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SoftwareTokenMfaConfigType

- Kind: structure
- Settings for time-based one-time password (TOTP) multi-factor authentication (MFA) in a user pool. Enables and disables availability of this feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | The activation state of TOTP MFA. |

### SoftwareTokenMfaSettingsType

- Kind: structure
- A user's preference for using time-based one-time password (TOTP) multi-factor authentication (MFA). Turns TOTP MFA on and off, and can set TOTP as preferred when other MFA options are available. You can't turn off TOTP MFA for any of your users when MFA is required in your user pool; you can only set the type that your user prefers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Specifies whether software token MFA is activated. If an MFA type is activated for a user, the user will be prompted for MFA during all sign-in attempts, unless device tracking is turned on and the device has been trusted. |
| `PreferredMfa` | boolean | no | model default `false` | Specifies whether software token MFA is the preferred MFA method. |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### StringAttributeConstraintsType

- Kind: structure
- The minimum and maximum length values of an attribute that is of the string type, for example `custom:department`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinLength` | string | no | length 0..131072 | The minimum length of a string attribute value. |
| `MaxLength` | string | no | length 0..131072 | The maximum length of a string attribute value. Must be a number less than or equal to `2^1023`, represented as a string with a length of 131072 characters or fewer. |

### TermsAssociationType

- Kind: structure
- The assignment between a set of terms documents and a user pool app client. The sign-up page of managed login for the app client displays links to the documents that it's assigned. For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents and the app client. |
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents that the app client displays. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that displays the terms documents. |
| `CreationDate` | timestamp | yes |  | The date and time when the app client was assigned the terms documents. When you move an app client from one set of terms documents to another with the same `TermsName`, this is the date and time of the move. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601. |

### TermsDescriptionType

- Kind: structure
- The details of a set of terms documents. For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the requested terms documents. |
| `TermsName` | string | yes | pattern `^(terms-of-use\|privacy-policy)$` | The type and friendly name of the requested terms documents. |
| `Enforcement` | [TermsEnforcementType](shapes-2.md#termsenforcementtype) | yes |  | This parameter is reserved for future use and currently accepts one value. |
| `CreationDate` | timestamp | yes |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `LastModifiedDate` | timestamp | yes |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### TermsEnforcementType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |

### TermsExistsException

- Kind: structure (error, client, HTTP 400)
- Terms document names must be unique to the app client. This exception is thrown when you attempt to create terms documents with a duplicate `TermsName`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TermsSourceType

- Kind: enum

| Value | Description |
|---|---|
| `LINK` |  |

### TermsType

- Kind: structure
- The details of a set of terms documents. For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents. |
| `ClientId` | string | no | length 0..128; pattern `^[\w+-]*$`; model default `""` | The ID of the app client that displays the terms documents. When the terms documents have no app client, Amazon Cognito returns an empty string. |
| `TermsName` | string | yes | pattern `^(terms-of-use\|privacy-policy)$` | The type and friendly name of the terms documents. |
| `TermsSource` | [TermsSourceType](shapes-2.md#termssourcetype) | yes |  | This parameter is reserved for future use and currently accepts one value. |
| `Enforcement` | [TermsEnforcementType](shapes-2.md#termsenforcementtype) | yes |  | This parameter is reserved for future use and currently accepts one value. |
| `Links` | map<string, string> | yes | length 1..13 | A map of URLs to languages. For each localized language that will view the requested `TermsName`, assign a URL. A selection of `cognito:default` displays for all languages that don't have a language-specific URL.<br>For example, `"cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"`. |
| `CreationDate` | timestamp | yes |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `LastModifiedDate` | timestamp | yes |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### TierChangeNotAllowedException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when you've attempted to change your feature plan but the operation isn't permitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TimeUnitsType

- Kind: enum

| Value | Description |
|---|---|
| `seconds` |  |
| `minutes` |  |
| `hours` |  |
| `days` |  |

### TokenTypeIdentifierType

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_TOKEN` |  |
| `ID_TOKEN` |  |
| `SAML2` |  |

### TokenValidityUnitsType

- Kind: structure
- The time units that, with `IdTokenValidity`, `AccessTokenValidity`, and `RefreshTokenValidity`, set and display the duration of ID, access, and refresh tokens for an app client. You can assign a separate token validity unit to each type of token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | [TimeUnitsType](shapes-2.md#timeunitstype) | no |  | A time unit for the value that you set in the `AccessTokenValidity` parameter. The default `AccessTokenValidity` time unit is `hours`. `AccessTokenValidity` duration can range from five minutes to one day. |
| `IdToken` | [TimeUnitsType](shapes-2.md#timeunitstype) | no |  | A time unit for the value that you set in the `IdTokenValidity` parameter. The default `IdTokenValidity` time unit is `hours`. `IdTokenValidity` duration can range from five minutes to one day. |
| `RefreshToken` | [TimeUnitsType](shapes-2.md#timeunitstype) | no |  | A time unit for the value that you set in the `RefreshTokenValidity` parameter. The default `RefreshTokenValidity` time unit is `days`. `RefreshTokenValidity` duration can range from 60 minutes to 10 years. |

### TooManyFailedAttemptsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the user has made too many failed attempts for a given action, such as sign-in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito returns a `TooManyFailedAttempts` exception. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- This exception is thrown when the user has made too many requests for a given operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the Amazon Cognito service returns a too many requests exception. |

### UICustomizationType

- Kind: structure
- A container for the UI customization information for the hosted UI in a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool with hosted UI customizations. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The app client ID for your UI customization. When this value isn't present, the customization applies to all user pool app clients that don't have client-level settings.. |
| `ImageUrl` | string | no |  | A URL path to the hosted logo image of your UI customization. |
| `CSS` | string | no | length 0..131072 | The CSS values in the UI customization. |
| `CSSVersion` | string | no |  | The CSS version number. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- Exception that is thrown when the request isn't authorized. This can happen due to an invalid access token in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnexpectedLambdaException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito encounters an unexpected exception with Lambda.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito returns an unexpected Lambda exception. |

### UnsupportedIdentityProviderException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified identifier isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- Exception that is thrown when you attempt to perform an operation that isn't enabled for the user pool client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedTokenTypeException

- Kind: structure (error, client, HTTP 400)
- Exception that is thrown when an unsupported token is passed to an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedUserStateException

- Kind: structure (error, client, HTTP 400)
- The request failed because the user is in an unsupported state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the user is in an unsupported state. |

### UpdateReplicaStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### UserAttributeUpdateSettingsType

- Kind: structure
- The settings for updates to user attributes. These settings include the property `AttributesRequireVerificationBeforeUpdate`, a user-pool setting that tells Amazon Cognito how to handle changes to the value of your users' email address and phone number attributes. For more information, see [Verifying updates to email addresses and phone numbers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-email-phone-verification.html#user-pool-settings-verifications-verify-attribute-updates).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributesRequireVerificationBeforeUpdate` | list<[VerifiedAttributeType](shapes-2.md#verifiedattributetype)> | no |  | Requires that your user verifies their email address, phone number, or both before Amazon Cognito updates the value of that attribute. When you update a user attribute that has this option activated, Amazon Cognito sends a verification message to the new phone number or email address. Amazon Cognito doesn’t change the value of the attribute until your user responds to the verification message and confirms the new value.<br>When `AttributesRequireVerificationBeforeUpdate` is false, your user pool doesn't require that your users verify attribute changes before Amazon Cognito updates them. In a user pool where `AttributesRequireVerificationBeforeUpdate` is false, API operations that change attribute values can immediately update a user’s `email` or `phone_number` attribute. |

### UserContextDataType

- Kind: structure
- Contextual data, such as the user's device fingerprint, IP address, or location, used for evaluating the risk of an unexpected event by Amazon Cognito threat protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no | length 0..131072 | The source IP address of your user's device. |
| `EncodedData` | string | no | length 0..131072 | Encoded device-fingerprint details that your app collected with the Amazon Cognito context data collection library. For more information, see [Adding user device and session data to API requests](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-device-fingerprint). |

### UserImportInProgressException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when you're trying to modify a user pool while a user import job is in progress for that pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the user pool has an import job running. |

### UserImportJobStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Created` |  |
| `Pending` |  |
| `InProgress` |  |
| `Stopping` |  |
| `Expired` |  |
| `Stopped` |  |
| `Failed` |  |
| `Succeeded` |  |

### UserImportJobType

- Kind: structure
- A user import job in a user pool. Describes the status of user import with a CSV file. For more information, see [Importing users into user pools from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The friendly name of the user import job. |
| `JobId` | string | no | length 1..55; pattern `^import-[0-9a-zA-Z-]+$` | The ID of the user import job. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that the users are being imported into. |
| `PreSignedUrl` | string | no | length 0..2048 | The pre-signed URL target for uploading the CSV file. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `StartDate` | timestamp | no |  | The date when the user import job was started. |
| `CompletionDate` | timestamp | no |  | The date when the user import job was completed. |
| `Status` | [UserImportJobStatusType](shapes-2.md#userimportjobstatustype) | no |  | The status of the user import job. One of the following:<br>- `Created` - The job was created but not started.<br>- `Pending` - A transition state. You have started the job, but it has not begun importing users yet.<br>- `InProgress` - The job has started, and users are being imported.<br>- `Stopping` - You have stopped the job, but the job has not stopped importing users yet.<br>- `Stopped` - You have stopped the job, and the job has stopped importing users.<br>- `Succeeded` - The job has completed successfully.<br>- `Failed` - The job has stopped due to an error.<br>- `Expired` - You created a job, but did not start the job within 24-48 hours. All data associated with the job was deleted, and the job can't be started. |
| `CloudWatchLogsRoleArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The role Amazon Resource Name (ARN) for the Amazon CloudWatch Logging role for the user import job. For more information, see "Creating the CloudWatch Logs IAM Role" in the Amazon Cognito Developer Guide. |
| `ImportedUsers` | long | no | model default `0` | The number of users that were successfully imported. |
| `SkippedUsers` | long | no | model default `0` | The number of users that were skipped. |
| `FailedUsers` | long | no | model default `0` | The number of users that couldn't be imported. |
| `CompletionMessage` | string | no | length 1..128; pattern `^[\w]+$` | The message returned when the user import job is completed. |
| `PasswordHashingAlgorithm` | [PasswordHashingAlgorithmType](shapes-1.md#passwordhashingalgorithmtype) | no |  | The password hashing algorithm used to generate the hashes in the CSV file for this import job.<br>Valid values: `BCRYPT` \| `SCRYPT` \| `ARGON2ID` \| `PBKDF2_SHA256` |

### UserLambdaValidationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the Amazon Cognito service encounters a user validation exception with the Lambda service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the Amazon Cognito service returns a user validation exception with the Lambda service. |

### UserNotConfirmedException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user isn't confirmed successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when a user isn't confirmed successfully. |

### UserNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when a user isn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when a user isn't found. |

### UserPoolAddOnNotEnabledException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when user pool add-ons aren't enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserPoolAddOnsType

- Kind: structure
- Contains settings for activation of threat protection, including the operating mode and additional authentication types. To log user security information but take no action, set to `AUDIT`. To configure automatic security responses to potentially unwanted traffic to your user pool, set to `ENFORCED`.<br>For more information, see [Adding advanced security to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-advanced-security.html). To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdvancedSecurityMode` | [AdvancedSecurityModeType](shapes-1.md#advancedsecuritymodetype) | yes |  | The operating mode of threat protection for standard authentication types in your user pool, including username-password and secure remote password (SRP) authentication. |
| `AdvancedSecurityAdditionalFlows` | [AdvancedSecurityAdditionalFlowsType](shapes-1.md#advancedsecurityadditionalflowstype) | no |  | Threat protection configuration options for additional authentication types in your user pool, including custom authentication. |

### UserPoolClientDescription

- Kind: structure
- A short description of a user pool app client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The app client ID. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that's associated with the app client. |
| `ClientName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The app client name. |

### UserPoolClientType

- Kind: structure
- The configuration of a user pool client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool associated with the app client. |
| `ClientName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The name of the app client. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client. |
| `ClientSecret` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | The app client secret. Amazon Cognito returns this value only for the secret that it generated when you created the app client, and only until you delete that secret. Amazon Cognito doesn't return this value in the following cases:<br>- You provided a custom `ClientSecret` when you created the app client.<br>- You deleted the app client's original secret with `DeleteUserPoolClientSecret`.<br>- Amazon Cognito manages the app client's secret in Amazon Web Services Secrets Manager. Amazon Cognito returns `ClientSecretArn` instead.<br>Amazon Cognito never returns a secret that you added with `AddUserPoolClientSecret` in this field. When an app client has two active secrets, this field contains the original secret. |
| `ClientSecretArn` | string | no | length 20..2048; pattern `^arn\:(aws\|aws-us-gov\|aws-eusc)\:secretsmanager\:([\d\w\-]+):(\d{12})\:secret\/[\w+=\/,.@\-]+$` | The Amazon Resource Name (ARN) of the [Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) secret that stores this app client's secret, when Amazon Cognito manages the secret in Secrets Manager. Retrieve the secret from Secrets Manager by this ARN. The `SecretString` value is a JSON object with `userPoolId`, `userPoolClientId`, and `clientSecretValue` fields. Use `clientSecretValue` as the app client secret. Amazon Cognito returns this ARN instead of `ClientSecret` for app clients whose secret it manages in Secrets Manager. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `RefreshTokenValidity` | integer | no | range 0..315360000; model default `0` | The refresh token time limit. After this limit expires, your user can't use their refresh token. To specify the time unit for `RefreshTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `RefreshTokenValidity` as `10` and `TokenValidityUnits` as `days`, your user can refresh their session and retrieve new access and ID tokens for 10 days.<br>The default time unit for `RefreshTokenValidity` in an API request is days. You can't set `RefreshTokenValidity` to 0. If you do, Amazon Cognito overrides the value with the default value of 30 days. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your refresh tokens are valid for 30 days. |
| `AccessTokenValidity` | integer | no | range 1..86400 | The access token time limit. After this limit expires, your user can't use their access token. To specify the time unit for `AccessTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `AccessTokenValidity` to `10` and `TokenValidityUnits` to `hours`, your user can authorize access with their access token for 10 hours.<br>The default time unit for `AccessTokenValidity` in an API request is hours. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your access tokens are valid for one hour. |
| `IdTokenValidity` | integer | no | range 1..86400 | The ID token time limit. After this limit expires, your user can't use their ID token. To specify the time unit for `IdTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `IdTokenValidity` as `10` and `TokenValidityUnits` as `hours`, your user can authenticate their session with their ID token for 10 hours.<br>The default time unit for `IdTokenValidity` in an API request is hours. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your ID tokens are valid for one hour. |
| `TokenValidityUnits` | [TokenValidityUnitsType](shapes-2.md#tokenvalidityunitstype) | no |  | The time units that, with `IdTokenValidity`, `AccessTokenValidity`, and `RefreshTokenValidity`, set and display the duration of ID, access, and refresh tokens for an app client. You can assign a separate token validity unit to each type of token. |
| `ReadAttributes` | list<string> | no |  | The list of user attributes that you want your app client to have read access to. After your user authenticates in your app, their access token authorizes them to read their own attribute value for any attribute in this list.<br>When you don't specify the `ReadAttributes` for your app client, your app can read the values of `email_verified`, `phone_number_verified`, and the standard attributes of your user pool. When your user pool app client has read access to these default attributes, `ReadAttributes` doesn't return any information. Amazon Cognito only populates `ReadAttributes` in the API response if you have specified your own custom set of read attributes. |
| `WriteAttributes` | list<string> | no |  | The list of user attributes that you want your app client to have write access to. After your user authenticates in your app, their access token authorizes them to set or modify their own attribute value for any attribute in this list.<br>When you don't specify the `WriteAttributes` for your app client, your app can write the values of all standard and custom attributes of your user pool. When your user pool has write access to these default attributes, `WriteAttributes` doesn't return any information. Amazon Cognito only populates `WriteAttributes` in the API response if you have specified your own custom set of write attributes.<br>User attributes are shared by all app clients in a user pool. A value that a user writes through one app client appears in the tokens that every app client issues for that user. If you use an attribute for authorization decisions, for example as a principal tag in an identity pool, remove that attribute from the `WriteAttributes` of every app client in your user pool. For more information, see [Using attributes for access control](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html).<br>If your app client allows users to sign in through an IdP, this array must include all attributes that you have mapped to IdP attributes. Amazon Cognito updates mapped attributes when users sign in to your application through an IdP. If your app client does not have write access to a mapped attribute, Amazon Cognito throws an error when it tries to update the attribute. For more information, see [Specifying IdP Attribute Mappings for Your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-specifying-attribute-mapping.html). |
| `ExplicitAuthFlows` | list<[ExplicitAuthFlowsType](shapes-1.md#explicitauthflowstype)> | no |  | The [authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html) that you want your user pool client to support. For each app client in your user pool, you can sign in your users with any combination of one or more flows, including with a user name and Secure Remote Password (SRP), a user name and password, or a custom authentication process that you define with Lambda functions.<br>Note:<br>If you don't specify a value for `ExplicitAuthFlows`, your app client supports `ALLOW_REFRESH_TOKEN_AUTH`, `ALLOW_USER_SRP_AUTH`, and `ALLOW_CUSTOM_AUTH`.<br>The values for authentication flow options include the following.<br>- `ALLOW_USER_AUTH`: Enable selection-based sign-in with `USER_AUTH`. This setting covers username-password, secure remote password (SRP), passwordless, and passkey authentication. This authentiation flow can do username-password and SRP authentication without other `ExplicitAuthFlows` permitting them. For example users can complete an SRP challenge through `USER_AUTH` without the flow `USER_SRP_AUTH` being active for the app client. This flow doesn't include `CUSTOM_AUTH`.<br>To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>- `ALLOW_ADMIN_USER_PASSWORD_AUTH`: Enable admin based user password authentication flow `ADMIN_USER_PASSWORD_AUTH`. This setting replaces the `ADMIN_NO_SRP_AUTH` setting. With this authentication flow, your app passes a user name and password to Amazon Cognito in the request, instead of using the Secure Remote Password (SRP) protocol to securely transmit the password.<br>- `ALLOW_CUSTOM_AUTH`: Enable Lambda trigger based authentication.<br>- `ALLOW_USER_PASSWORD_AUTH`: Enable user password-based authentication. In this flow, Amazon Cognito receives the password in the request instead of using the SRP protocol to verify passwords.<br>- `ALLOW_USER_SRP_AUTH`: Enable SRP-based authentication.<br>- `ALLOW_REFRESH_TOKEN_AUTH`: Enable authflow to refresh tokens.<br>- `ALLOW_TOKEN_EXCHANGE_IMPERSONATION` – Use this flow to request `GetDerivedToken` token exchanges without an `ActorToken`. The issued token represents the subject user directly.<br>- `ALLOW_TOKEN_EXCHANGE_DELEGATION` – Use this flow to request `GetDerivedToken` token exchanges that include an `ActorToken`. The issued token carries an `act` claim that identifies the intermediary acting on the behalf of the subject.<br>In some environments, you will see the values `ADMIN_NO_SRP_AUTH`, `CUSTOM_AUTH_FLOW_ONLY`, or `USER_PASSWORD_AUTH`. You can't assign these legacy `ExplicitAuthFlows` values to user pool clients at the same time as values that begin with `ALLOW_`, like `ALLOW_USER_SRP_AUTH`. |
| `SupportedIdentityProviders` | list<string> | no |  | A list of provider names for the identity providers (IdPs) that are supported on this client. The following are supported: `COGNITO`, `Facebook`, `Google`, `SignInWithApple`, and `LoginWithAmazon`. You can also specify the names that you configured for the SAML and OIDC IdPs in your user pool, for example `MySAMLIdP` or `MyOIDCIdP`.<br>This parameter sets the IdPs that [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) will display on the login page for your app client. The removal of `COGNITO` from this list doesn't prevent authentication operations for local users with the user pools API in an Amazon Web Services SDK. The only way to prevent SDK-based authentication is to block access with a [WAF rule](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html). |
| `CallbackURLs` | list<string> | no | length 0..100 | A list of allowed redirect (callback) URLs for the IdPs.<br>A redirect URI must:<br>- Be an absolute URI.<br>- Be registered with the authorization server.<br>- Not include a fragment component.<br>See [OAuth 2.0 - Redirection Endpoint](https://tools.ietf.org/html/rfc6749#section-3.1.2).<br>Amazon Cognito requires HTTPS over HTTP for callback URLs to `http://localhost`, `http://127.0.0.1` and `http://[::1]`. These callback URLs are for testing purposes only. You can specify custom TCP ports for your callback URLs.<br>App callback URLs such as myapp://example are also supported. |
| `LogoutURLs` | list<string> | no | length 0..100 | A list of allowed logout URLs for the IdPs. |
| `DefaultRedirectURI` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The default redirect URI. Must be in the `CallbackURLs` list.<br>A redirect URI must:<br>- Be an absolute URI.<br>- Be registered with the authorization server.<br>- Not include a fragment component.<br>See [OAuth 2.0 - Redirection Endpoint](https://tools.ietf.org/html/rfc6749#section-3.1.2).<br>Amazon Cognito requires HTTPS over HTTP for callback URLs to `http://localhost`, `http://127.0.0.1` and `http://[::1]`. These callback URLs are for testing purposes only. You can specify custom TCP ports for your callback URLs.<br>App callback URLs such as myapp://example are also supported. |
| `AllowedOAuthFlows` | list<[OAuthFlowType](shapes-1.md#oauthflowtype)> | no | length 0..3 | The OAuth grant types that you want your app client to generate. To create an app client that generates client credentials grants, you must add `client_credentials` as the only allowed OAuth flow.<br>code<br>Use a code grant flow, which provides an authorization code as the response. This code can be exchanged for access tokens with the `/oauth2/token` endpoint.<br>implicit<br>Issue the access token (and, optionally, ID token, based on scopes) directly to your user.<br>client_credentials<br>Issue the access token from the `/oauth2/token` endpoint directly to a non-person user using a combination of the client ID and client secret. |
| `AllowedOAuthScopes` | list<string> | no | length 0..50 | The OAuth 2.0 scopes that you want your app client to support. Can include standard OAuth scopes like `phone`, `email`, `openid`, and `profile`. Can also include the `aws.cognito.signin.user.admin` scope that authorizes user profile self-service operations and custom scopes from resource servers. |
| `AllowedOAuthFlowsUserPoolClient` | boolean | no |  | Set to `true` to use OAuth 2.0 authorization server features in your app client.<br>This parameter must have a value of `true` before you can configure the following features in your app client.<br>- `CallBackURLs`: Callback URLs.<br>- `LogoutURLs`: Sign-out redirect URLs.<br>- `AllowedOAuthScopes`: OAuth 2.0 scopes.<br>- `AllowedOAuthFlows`: Support for authorization code, implicit, and client credentials OAuth 2.0 grants.<br>To use authorization server features, configure one of these features in the Amazon Cognito console or set `AllowedOAuthFlowsUserPoolClient` to `true` in a `CreateUserPoolClient` or `UpdateUserPoolClient` API request. If you don't set a value for `AllowedOAuthFlowsUserPoolClient` in a request with the CLI or SDKs, it defaults to `false`. When `false`, only SDK-based API sign-in is permitted. |
| `AnalyticsConfiguration` | [AnalyticsConfigurationType](shapes-1.md#analyticsconfigurationtype) | no |  | The user pool analytics configuration for collecting metrics and sending them to your Amazon Pinpoint campaign.<br>Note:<br>In Amazon Web Services Regions where Amazon Pinpoint isn't available, user pools only support sending events to Amazon Pinpoint projects in Amazon Web Services Region us-east-1. In Regions where Amazon Pinpoint is available, user pools support sending events to Amazon Pinpoint projects within that same Region. |
| `PreventUserExistenceErrors` | [PreventUserExistenceErrorTypes](shapes-2.md#preventuserexistenceerrortypes) | no |  | When `ENABLED`, suppresses messages that might indicate a valid user exists when someone attempts sign-in. This parameters sets your preference for the errors and responses that you want Amazon Cognito APIs to return during authentication, account confirmation, and password recovery when the user doesn't exist in the user pool. When set to `ENABLED` and the user doesn't exist, authentication returns an error indicating either the username or password was incorrect. Account confirmation and password recovery return a response indicating a code was sent to a simulated destination. When set to `LEGACY`, those APIs return a `UserNotFoundException` exception if the user doesn't exist in the user pool.<br>Defaults to `LEGACY`. |
| `EnableTokenRevocation` | boolean | no |  | Indicates whether token revocation is activated for the user pool client. When you create a new user pool client, token revocation is activated by default. |
| `EnablePropagateAdditionalUserContextData` | boolean | no |  | When `EnablePropagateAdditionalUserContextData` is true, Amazon Cognito accepts an `IpAddress` value that you send in the `UserContextData` parameter. The `UserContextData` parameter sends information to Amazon Cognito threat protection for risk analysis. You can send `UserContextData` when you sign in Amazon Cognito native users with the `InitiateAuth` and `RespondToAuthChallenge` API operations.<br>When `EnablePropagateAdditionalUserContextData` is false, you can't send your user's source IP address to Amazon Cognito threat protection with unauthenticated API operations. `EnablePropagateAdditionalUserContextData` doesn't affect whether you can send a source IP address in a `ContextData` parameter with the authenticated API operations `AdminInitiateAuth` and `AdminRespondToAuthChallenge`.<br>You can only activate `EnablePropagateAdditionalUserContextData` in an app client that has a client secret. For more information about propagation of user context data, see [Adding user device and session data to API requests](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-device-fingerprint). |
| `AuthSessionValidity` | integer | no | range 3..15 | Amazon Cognito creates a session token for each API request in an authentication flow. `AuthSessionValidity` is the duration, in minutes, of that session token. Your user pool native user must respond to each authentication challenge before the session expires. |
| `RefreshTokenRotation` | [RefreshTokenRotationType](shapes-2.md#refreshtokenrotationtype) | no |  | The configuration of your app client for refresh token rotation. When enabled, your app client issues new ID, access, and refresh tokens when users renew their sessions with refresh tokens. When disabled, token refresh issues only ID and access tokens. |
| `ClientType` | [ClientTypeType](shapes-1.md#clienttypetype) | no |  | How the app client was created.<br>REGULAR<br>The app client wasn't created through dynamic client registration. For example, you created it with `CreateUserPoolClient`.<br>DCR<br>An application registered the app client through dynamic client registration. These app clients don't support client secret operations such as `AddUserPoolClientSecret`, and they can't hold the `aws.cognito/dcr/register` scope. |

### UserPoolDescriptionType

- Kind: structure
- A short description of a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The user pool ID. |
| `Name` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The user pool name. |
| `LambdaConfig` | [LambdaConfigType](shapes-1.md#lambdaconfigtype) | no |  | A collection of user pool Lambda triggers. Amazon Cognito invokes triggers at several possible stages of user pool operations. Triggers can modify the outcome of the operations that invoked them. |
| `Status` | [StatusType](shapes-2.md#statustype) | no | deprecated: This property is no longer available. | The user pool status. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `ReplicaRegions` | list<string> | no |  | A list of Amazon Web Services Regions where replicas of this user pool exist. |

### UserPoolMfaType

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `ON` |  |
| `OPTIONAL` |  |

### UserPoolPolicyType

- Kind: structure
- A list of user pool policies. Contains the policy that sets password-complexity requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PasswordPolicy` | [PasswordPolicyType](shapes-1.md#passwordpolicytype) | no |  | The password policy settings for a user pool, including complexity, history, and length requirements. |
| `SignInPolicy` | [SignInPolicyType](shapes-2.md#signinpolicytype) | no |  | The policy for allowed types of authentication in a user pool. |

### UserPoolReplicaType

- Kind: structure
- Contains information about a replica user pool, including Region, status, role, and ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no | length 5..32 | The Amazon Web Services Region where the replica is located. |
| `Status` | [ReplicaStatusType](shapes-2.md#replicastatustype) | no |  | The current status of the replica.<br>CREATING<br>The replica is being created.<br>INACTIVE<br>The replica has been created, but is not accepting requests for end-users. Administrator configuration operations are supported.<br>ACTIVE<br>The replica is available for both end-user and administrator operations.<br>DELETING<br>The replica is being deleted. |
| `Role` | [ReplicaRoleType](shapes-2.md#replicaroletype) | no |  | The role of the user pool replica that determines which API operations are enabled.<br>PRIMARY<br>The primary replica supports all end user and administrator operations.<br>SECONDARY<br>The secondary replica supports a limited set of end user and administrator operations. Generally, only administrator operations that set configurations specific to the replica, and only end-user operations that do not create or change attributes of a user are supported. |
| `UserPoolArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the replica user pool. |

### UserPoolTaggingException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user pool tag can't be set or updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserPoolTierType

- Kind: enum

| Value | Description |
|---|---|
| `LITE` |  |
| `ESSENTIALS` |  |
| `PLUS` |  |

### UserPoolTokenSessionConfigType

- Kind: structure
- The pool-wide token session settings for a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPerUser` | integer | yes | range 1..100 | The maximum number of active token sessions that a user can have across the user pool. The minimum value is `1` and the maximum value is `100`. The default is `20`. When a user reaches this limit, the next successful authentication automatically evicts that user's least recently used token session before it creates the new session. Lowering this value doesn't evict existing sessions on its own; the user is brought back within the limit on their next sign-in. |

### UserPoolType

- Kind: structure
- The configuration of a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool. |
| `Name` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The name of the user pool. |
| `Policies` | [UserPoolPolicyType](shapes-2.md#userpoolpolicytype) | no |  | A list of user pool policies. Contains the policy that sets password-complexity requirements. |
| `DeletionProtection` | [DeletionProtectionType](shapes-1.md#deletionprotectiontype) | no |  | When active, `DeletionProtection` prevents accidental deletion of your user pool. Before you can delete a user pool that you have protected against deletion, you must deactivate this feature.<br>When you try to delete a protected user pool in a `DeleteUserPool` API request, Amazon Cognito returns an `InvalidParameterException` error. To delete a protected user pool, send a new `DeleteUserPool` request after you deactivate deletion protection in an `UpdateUserPool` API request. |
| `LambdaConfig` | [LambdaConfigType](shapes-1.md#lambdaconfigtype) | no |  | A collection of user pool Lambda triggers. Amazon Cognito invokes triggers at several possible stages of user pool operations. Triggers can modify the outcome of the operations that invoked them. |
| `Status` | [StatusType](shapes-2.md#statustype) | no | deprecated: This property is no longer available. | This parameter is no longer used. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `SchemaAttributes` | list<[SchemaAttributeType](shapes-2.md#schemaattributetype)> | no | length 1..50 | A list of the user attributes and their properties in your user pool. The attribute schema contains standard attributes, custom attributes with a `custom:` prefix, and developer attributes with a `dev:` prefix. For more information, see [User pool attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html).<br>Developer-only attributes are a legacy feature of user pools, and are read-only to all app clients. You can create and update developer-only attributes only with IAM-authenticated API operations. Use app client read/write permissions instead. |
| `AutoVerifiedAttributes` | list<[VerifiedAttributeType](shapes-2.md#verifiedattributetype)> | no |  | The attributes that are auto-verified in a user pool. |
| `AliasAttributes` | list<[AliasAttributeType](shapes-1.md#aliasattributetype)> | no |  | Attributes supported as an alias for this user pool. An alias is an attribute that users can enter as an alternative username. Possible values: phone_number, email, or preferred_username. |
| `UsernameAttributes` | list<[UsernameAttributeType](shapes-2.md#usernameattributetype)> | no |  | Specifies whether a user can use an email address or phone number as a username when they sign up. |
| `SmsVerificationMessage` | string | no | length 6..140; pattern `\{####\}` | This parameter is no longer used. |
| `EmailVerificationMessage` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*\{####\}[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | This parameter is no longer used. |
| `EmailVerificationSubject` | string | no | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | This parameter is no longer used. |
| `VerificationMessageTemplate` | [VerificationMessageTemplateType](shapes-2.md#verificationmessagetemplatetype) | no |  | The template for the verification message that your user pool delivers to users who set an email address or phone number attribute. |
| `SmsAuthenticationMessage` | string | no | length 6..140; pattern `\{####\}` | The contents of the SMS authentication message. |
| `UserAttributeUpdateSettings` | [UserAttributeUpdateSettingsType](shapes-2.md#userattributeupdatesettingstype) | no |  | The settings for updates to user attributes. These settings include the property `AttributesRequireVerificationBeforeUpdate`, a user-pool setting that tells Amazon Cognito how to handle changes to the value of your users' email address and phone number attributes. For more information, see [Verifying updates to email addresses and phone numbers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-email-phone-verification.html#user-pool-settings-verifications-verify-attribute-updates). |
| `MfaConfiguration` | [UserPoolMfaType](shapes-2.md#userpoolmfatype) | no |  | Can be one of the following values:<br>- `OFF` - MFA tokens aren't required and can't be specified during user registration.<br>- `ON` - MFA tokens are required for all user registrations. You can only specify required when you're initially creating a user pool.<br>- `OPTIONAL` - Users have the option when registering to create an MFA token. |
| `DeviceConfiguration` | [DeviceConfigurationType](shapes-1.md#deviceconfigurationtype) | no |  | The device-remembering configuration for a user pool. A null value indicates that you have deactivated device remembering in your user pool.<br>Note:<br>When you provide a value for any `DeviceConfiguration` field, you activate the Amazon Cognito device-remembering feature. |
| `EstimatedNumberOfUsers` | integer | no | model default `0` | A number estimating the size of the user pool. |
| `EmailConfiguration` | [EmailConfigurationType](shapes-1.md#emailconfigurationtype) | no |  | The email configuration of your user pool. The email configuration type sets your preferred sending method, Amazon Web Services Region, and sender for messages from your user pool. |
| `SmsConfiguration` | [SmsConfigurationType](shapes-2.md#smsconfigurationtype) | no |  | User pool configuration for delivery of SMS messages with Amazon Simple Notification Service. To send SMS messages with Amazon SNS in the Amazon Web Services Region that you want, the Amazon Cognito user pool uses an Identity and Access Management (IAM) role in your Amazon Web Services account. |
| `UserPoolTags` | map<string, string> | no |  | The tags that are assigned to the user pool. A tag is a label that you can apply to user pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria. |
| `SmsConfigurationFailure` | string | no | length 0..131072 | The reason why the SMS configuration can't send the messages to your users.<br>This message might include comma-separated values to describe why your SMS configuration can't send messages to user pool end users.<br>InvalidSmsRoleAccessPolicyException<br>The Identity and Access Management role that Amazon Cognito uses to send SMS messages isn't properly configured. For more information, see [SmsConfigurationType](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SmsConfigurationType.html).<br>SNSSandbox<br>The Amazon Web Services account is in the SNS SMS Sandbox and messages will only reach verified end users. This parameter won’t get populated with SNSSandbox if the user creating the user pool doesn’t have SNS permissions. To learn how to move your Amazon Web Services account out of the sandbox, see [Moving out of the SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox-moving-to-production.html). |
| `EmailConfigurationFailure` | string | no | length 0..131072 | Deprecated. Review error codes from API requests with `EventSource:cognito-idp.amazonaws.com` in CloudTrail for information about problems with user pool email configuration. |
| `Domain` | string | no | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The domain prefix, if the user pool has a domain associated with it. |
| `CustomDomain` | string | no | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | A custom domain name that you provide to Amazon Cognito. This parameter applies only if you use a custom domain to host the sign-up and sign-in pages for your application. An example of a custom domain name might be `auth.example.com`.<br>For more information about adding a custom domain to your user pool, see [Using Your Own Domain for the Hosted UI](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html). |
| `AdminCreateUserConfig` | [AdminCreateUserConfigType](shapes-1.md#admincreateuserconfigtype) | no |  | The configuration for `AdminCreateUser` requests. |
| `UserPoolAddOns` | [UserPoolAddOnsType](shapes-2.md#userpooladdonstype) | no |  | Contains settings for activation of threat protection, including the operating mode and additional authentication types. To log user security information but take no action, set to `AUDIT`. To configure automatic security responses to potentially unwanted traffic to your user pool, set to `ENFORCED`.<br>For more information, see [Adding advanced security to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-advanced-security.html). To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html). |
| `DcrConfiguration` | [DcrConfigurationType](shapes-1.md#dcrconfigurationtype) | no |  | The dynamic client registration configuration for the user pool. With dynamic client registration, applications can register their own app clients at runtime through the registration endpoint of your user pool domain. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `UsernameConfiguration` | [UsernameConfigurationType](shapes-2.md#usernameconfigurationtype) | no |  | Case sensitivity of the username input for the selected sign-in option. When case sensitivity is set to `False` (case insensitive), users can sign in with any combination of capital and lowercase letters. For example, `username`, `USERNAME`, or `UserName`, or for email, `email@example.com` or `EMaiL@eXamplE.Com`. For most use cases, set case sensitivity to `False` (case insensitive) as a best practice. When usernames and email addresses are case insensitive, Amazon Cognito treats any variation in case as the same user, and prevents a case variation from being assigned to the same attribute for a different user. |
| `Arn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the user pool. |
| `AccountRecoverySetting` | [AccountRecoverySettingType](shapes-1.md#accountrecoverysettingtype) | no |  | The available verified method a user can use to recover their password when they call `ForgotPassword`. You can use this setting to define a preferred method when a user has more than one method available. With this setting, SMS doesn't qualify for a valid password recovery mechanism if the user also has SMS multi-factor authentication (MFA) activated. In the absence of this setting, Amazon Cognito uses the legacy behavior to determine the recovery method where SMS is preferred through email. |
| `UserPoolTier` | [UserPoolTierType](shapes-2.md#userpooltiertype) | no |  | The user pool [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html), or tier. This parameter determines the eligibility of the user pool for features like managed login, access-token customization, and threat protection. Defaults to `ESSENTIALS`. |
| `KeyConfiguration` | [KeyConfigurationType](shapes-1.md#keyconfigurationtype) | no |  | The key configuration for the user pool, including encryption settings. |
| `IssuerConfiguration` | [IssuerConfigurationType](shapes-1.md#issuerconfigurationtype) | no |  | The issuer configuration for the user pool, including token issuing settings. |
| `AcrConfiguration` | map<string, [AcrLevelConfigType](shapes-1.md#acrlevelconfigtype)> | no | length 0..4 | The names of the authentication context class reference (ACR) levels for the user pool. Amazon Cognito always returns the effective configuration, with default names merged in for any level that you haven't customized.<br>Configuring custom ACR level names requires the Essentials or Plus feature plan. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |

### UserSessionTrackingType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### UserStatusType

- Kind: enum

| Value | Description |
|---|---|
| `UNCONFIRMED` |  |
| `CONFIRMED` |  |
| `ARCHIVED` |  |
| `COMPROMISED` |  |
| `UNKNOWN` |  |
| `RESET_REQUIRED` |  |
| `FORCE_CHANGE_PASSWORD` |  |
| `EXTERNAL_PROVIDER` |  |

### UserType

- Kind: structure
- A user profile in a Amazon Cognito user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The user's username. |
| `Attributes` | list<[AttributeType](shapes-1.md#attributetype)> | no |  | Names and values of a user's attributes, for example `email`. |
| `UserCreateDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `UserLastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `Enabled` | boolean | no | model default `false` | Indicates whether the user's account is enabled or disabled. |
| `UserStatus` | [UserStatusType](shapes-2.md#userstatustype) | no |  | The user status. This can be one of the following:<br>- `UNCONFIRMED`: User has been created but not confirmed.<br>- `CONFIRMED`: User has been confirmed.<br>- `EXTERNAL_PROVIDER`: User signed in with a third-party IdP.<br>- `RESET_REQUIRED`: User is confirmed, but the user must request a code and reset their password before they can sign in.<br>- `FORCE_CHANGE_PASSWORD`: The user is confirmed and the user can sign in using a temporary password, but on first sign-in, the user must change their password to a new value before doing anything else.<br>The statuses `ARCHIVED`, `UNKNOWN`, and `COMPROMISED` are no longer used. |
| `MFAOptions` | list<[MFAOptionType](shapes-1.md#mfaoptiontype)> | no |  | The user's MFA configuration. |

### UserVerificationType

- Kind: enum

| Value | Description |
|---|---|
| `required` |  |
| `preferred` |  |

### UsernameAttributeType

- Kind: enum

| Value | Description |
|---|---|
| `phone_number` |  |
| `email` |  |

### UsernameConfigurationType

- Kind: structure
- The configuration of a user pool for username case sensitivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CaseSensitive` | boolean | yes |  | Specifies whether user name case sensitivity will be applied for all users in the user pool through Amazon Cognito APIs. For most use cases, set case sensitivity to `False` (case insensitive) as a best practice. When usernames and email addresses are case insensitive, users can sign in as the same user when they enter a different capitalization of their user name.<br>Valid values include:<br>true<br>Enables case sensitivity for all username input. When this option is set to `true`, users must sign in using the exact capitalization of their given username, such as “UserName”. This is the default value.<br>false<br>Enables case insensitivity for all username input. For example, when this option is set to `false`, users can sign in using `username`, `USERNAME`, or `UserName`. This option also enables both `preferred_username` and `email` alias to be case insensitive, in addition to the `username` attribute. |

### UsernameExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito encounters a user name that already exists in the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito throws a user name exists exception. |

### VerificationMessageTemplateType

- Kind: structure
- The template for the verification message that your user pool delivers to users who set an email address or phone number attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SmsMessage` | string | no | length 6..140; pattern `\{####\}` | The template for SMS messages that Amazon Cognito sends to your users. |
| `EmailMessage` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*\{####\}[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | The template for email messages that Amazon Cognito sends to your users. You can set an `EmailMessage` template only if the value of [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`. When your [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`, your user pool sends email messages with your own Amazon SES configuration. |
| `EmailSubject` | string | no | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | The subject line for the email message template. You can set an `EmailSubject` template only if the value of [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`. When your [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`, your user pool sends email messages with your own Amazon SES configuration. |
| `EmailMessageByLink` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*\{##[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*##\}[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | The email message template for sending a confirmation link to the user. You can set an `EmailMessageByLink` template only if the value of [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`. When your [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`, your user pool sends email messages with your own Amazon SES configuration. |
| `EmailSubjectByLink` | string | no | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | The subject line for the email message template for sending a confirmation link to the user. You can set an `EmailSubjectByLink` template only if the value of [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`. When your [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is `DEVELOPER`, your user pool sends email messages with your own Amazon SES configuration. |
| `DefaultEmailOption` | [DefaultEmailOptionType](shapes-1.md#defaultemailoptiontype) | no |  | The configuration of verification emails to contain a clickable link or a verification code.<br>For link, your template body must contain link text in the format `{##Click here##}`. "Click here" in the example is a customizable string. For code, your template body must contain a code placeholder in the format `{####}`. |

### VerifiedAttributeType

- Kind: enum

| Value | Description |
|---|---|
| `phone_number` |  |
| `email` |  |

### VerifySoftwareTokenResponseType

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `ERROR` |  |

### WebAuthnChallengeNotFoundException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the challenge from `StartWebAuthn` registration has expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WebAuthnClientMismatchException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the access token is for a different client than the one in the original `StartWebAuthnRegistration` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WebAuthnConfigurationMissingException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user pool doesn't have a configured relying party id or a user pool domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WebAuthnConfigurationType

- Kind: structure
- Settings for authentication (MFA) with passkey, or webauthN, biometric and security-key devices in a user pool. Configures the following:<br>- Configuration for requiring user-verification support in passkeys.<br>- The user pool relying-party ID. This is the domain, typically your user pool domain, that user's passkey providers should trust as a receiver of passkey authentication.<br>- The providers that you want to allow as origins for passkey authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelyingPartyId` | string | no | length 1..127 | Sets or displays the authentication domain, typically your user pool domain, that passkey providers must use as a relying party (RP) in their configuration.<br>Under the following conditions, the passkey relying party ID must be the fully-qualified domain name of your custom domain:<br>- The user pool is configured for passkey authentication.<br>- The user pool has a custom domain, whether or not it also has a prefix domain.<br>- Your application performs authentication with managed login or the classic hosted UI. |
| `UserVerification` | [UserVerificationType](shapes-2.md#userverificationtype) | no |  | When `required`, users can only register and sign in users with passkeys that are capable of [user verification](https://www.w3.org/TR/webauthn-2/#enum-userVerificationRequirement). When `preferred`, your user pool doesn't require the use of authenticators with user verification but encourages it. |
| `FactorConfiguration` | [WebAuthnFactorConfigurationType](shapes-2.md#webauthnfactorconfigurationtype) | no |  | Sets whether passkeys can be used as multi-factor authentication (MFA). When set to `MULTI_FACTOR_WITH_USER_VERIFICATION`, passkey authentication with user verification satisfies MFA requirements. When set to `SINGLE_FACTOR` or not set, passkeys are a single authentication factor. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |

### WebAuthnCredentialDescription

- Kind: structure
- The details of a passkey, or webauthN, biometric or security-key authentication factor for a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CredentialId` | string | yes | length 0..131072 | The unique identifier of the passkey credential. |
| `FriendlyCredentialName` | string | yes | length 0..131072 | An automatically-generated friendly name for the passkey credential. |
| `RelyingPartyId` | string | yes | length 0..131072 | The relying-party ID of the provider for the passkey credential. |
| `AuthenticatorAttachment` | string | no |  | The general category of the passkey authenticator. Can be a platform, or on-device authenticator like a built-in fingerprint scanner, or a cross-platform device that's not attached to the device like a Bluetooth security key. |
| `AuthenticatorTransports` | list<string> | yes |  | Information about the transport methods of the passkey credential, for example USB or Bluetooth Low Energy. |
| `CreatedAt` | timestamp | yes |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### WebAuthnCredentialNotSupportedException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user presents passkey credentials from an unsupported device or provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WebAuthnFactorConfigurationType

- Kind: enum
- The configuration of passkey authentication as a single factor or a multi-factor authentication (MFA) method. When set to `MULTI_FACTOR_WITH_USER_VERIFICATION`, your user pool requires passkey authenticators to perform [user verification](https://www.w3.org/TR/webauthn-2/#user-verification), for example a biometric or PIN. User verification combined with the passkey constitutes multi-factor authentication. When set to `SINGLE_FACTOR`, passkeys are a single authentication factor.

| Value | Description |
|---|---|
| `SINGLE_FACTOR` |  |
| `MULTI_FACTOR_WITH_USER_VERIFICATION` |  |

### WebAuthnMfaSettingsType

- Kind: structure
- A user's preference for using passkey, or WebAuthn, multi-factor authentication (MFA). Turns passkey MFA on and off for the user. Unlike other MFA settings types, this type doesn't include a `PreferredMfa` option because passkey MFA applies only when passkey is the first authentication factor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Specifies whether passkey MFA is activated for a user. When activated, the user's passkey authentication requires user verification, and passkey sign-in is available when MFA is required. The user must also have at least one other MFA method such as SMS, TOTP, or email activated to prevent account lockout. |

### WebAuthnNotEnabledException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the passkey feature isn't enabled for the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WebAuthnOriginNotAllowedException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the passkey credential's registration origin does not align with the user pool relying party id.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WebAuthnRelyingPartyMismatchException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the given passkey credential is associated with a different relying party ID than the user pool relying party ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `UserPoolDescriptionType`: `Status` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is no longer available.").
- Deprecated: members of the data type `UserPoolType`: `Status` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is no longer available."); the model description of `EmailConfigurationFailure` says "Deprecated. Review error codes from API requests with EventSource:cognito-idp.amazonaws.com in CloudTrail for information about problems with user pool email configuration.".

## Related

- [README](README.md)
