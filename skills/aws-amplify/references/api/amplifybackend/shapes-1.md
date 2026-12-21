---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json
---

# AmplifyBackend data types (amplifybackend)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `amplifybackend`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json#L5086-L5092 (shape `ResourceConfig`, lines 5086-5092 of the model file, verbatim):

```json
    "com.amazonaws.amplifybackend#ResourceConfig": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Defines the resource configuration for the data model in your Amplify project.</p>"
      }
    },
```

## Options / Props

### AdditionalConstraintsElement

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRE_DIGIT` |  |
| `REQUIRE_LOWERCASE` |  |
| `REQUIRE_SYMBOL` |  |
| `REQUIRE_UPPERCASE` |  |

### AuthResources

- Kind: enum

| Value | Description |
|---|---|
| `USER_POOL_ONLY` |  |
| `IDENTITY_POOL_AND_USER_POOL` |  |

### AuthenticatedElement

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `CREATE_AND_UPDATE` |  |
| `DELETE` |  |

### BackendAPIAppSyncAuthSettings

- Kind: structure
- The authentication settings for accessing provisioned data models in your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CognitoUserPoolId` | string | no |  | The Amazon Cognito user pool ID, if Amazon Cognito was used as an authentication setting to access your data models. |
| `Description` | string | no |  | The API key description for API_KEY, if it was used as an authentication mechanism to access your data models. |
| `ExpirationTime` | double | no |  | The API key expiration time for API_KEY, if it was used as an authentication mechanism to access your data models. |
| `OpenIDAuthTTL` | string | no |  | The expiry time for the OpenID authentication mechanism. |
| `OpenIDClientId` | string | no |  | The clientID for openID, if openID was used as an authentication setting to access your data models. |
| `OpenIDIatTTL` | string | no |  | The expiry time for the OpenID authentication mechanism. |
| `OpenIDIssueURL` | string | no |  | The openID issuer URL, if openID was used as an authentication setting to access your data models. |
| `OpenIDProviderName` | string | no |  | The OpenID provider name, if OpenID was used as an authentication mechanism to access your data models. |

### BackendAPIAuthType

- Kind: structure
- Describes the auth types for your configured data models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [Mode](shapes-1.md#mode) | no |  | Describes the authentication mode. |
| `Settings` | [BackendAPIAppSyncAuthSettings](shapes-1.md#backendapiappsyncauthsettings) | no |  | Describes settings for the authentication mode. |

### BackendAPIConflictResolution

- Kind: structure
- Describes the conflict resolution configuration for your data model configured in your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolutionStrategy` | [ResolutionStrategy](shapes-1.md#resolutionstrategy) | no |  | The strategy for conflict resolution. |

### BackendAPIResourceConfig

- Kind: structure
- The resource config for the data model, configured as a part of the Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalAuthTypes` | list<[BackendAPIAuthType](shapes-1.md#backendapiauthtype)> | no |  | Additional authentication methods used to interact with your data models. |
| `ApiName` | string | no |  | The API name used to interact with the data model, configured as a part of your Amplify project. |
| `ConflictResolution` | [BackendAPIConflictResolution](shapes-1.md#backendapiconflictresolution) | no |  | The conflict resolution strategy for your data stored in the data models. |
| `DefaultAuthType` | [BackendAPIAuthType](shapes-1.md#backendapiauthtype) | no |  | The default authentication type for interacting with the configured data models in your Amplify project. |
| `Service` | string | no |  | The service used to provision and interact with the data model. |
| `TransformSchema` | string | no |  | The definition of the data model in the annotated transform of the GraphQL schema. |

### BackendAuthAppleProviderConfig

- Kind: structure
- Describes Apple social federation configurations for allowing your app users to sign in using OAuth.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | no |  | Describes the client_id (also called Services ID) that comes from Apple. |
| `KeyId` | string | no |  | Describes the key_id that comes from Apple. |
| `PrivateKey` | string | no |  | Describes the private_key that comes from Apple. |
| `TeamId` | string | no |  | Describes the team_id that comes from Apple. |

### BackendAuthSocialProviderConfig

- Kind: structure
- Describes third-party social federation configurations for allowing your app users to sign in using OAuth.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | no |  | Describes the client_id, which can be obtained from the third-party social federation provider. |
| `ClientSecret` | string | no |  | Describes the client_secret, which can be obtained from third-party social federation providers. |

### BackendJobRespObj

- Kind: structure
- The response object for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | yes |  | The app ID. |
| `BackendEnvironmentName` | string | yes |  | The name of the backend environment. |
| `CreateTime` | string | no |  | The time when the job was created. |
| `Error` | string | no |  | If the request fails, this error is returned. |
| `JobId` | string | no |  | The ID for the job. |
| `Operation` | string | no |  | The name of the operation. |
| `Status` | string | no |  | The current status of the request. |
| `UpdateTime` | string | no |  | The time when the job was last updated. |

### BackendStoragePermissions

- Kind: structure
- Describes the read, write, and delete permissions users have against your storage S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authenticated` | list<[AuthenticatedElement](shapes-1.md#authenticatedelement)> | yes |  | Lists all authenticated user read, write, and delete permissions for your S3 bucket. |
| `UnAuthenticated` | list<[UnAuthenticatedElement](shapes-1.md#unauthenticatedelement)> | no |  | Lists all unauthenticated user read, write, and delete permissions for your S3 bucket. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- An error returned if a request is not formed properly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | An error message to inform that the request failed. |

### CreateBackendAuthForgotPasswordConfig

- Kind: structure
- (DEPRECATED) Describes the forgot password policy for authenticating into the Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryMethod` | [DeliveryMethod](shapes-1.md#deliverymethod) | yes |  | (DEPRECATED) Describes which mode to use (either SMS or email) to deliver messages to app users who want to recover their password. |
| `EmailSettings` | [EmailSettings](shapes-1.md#emailsettings) | no | sensitive | (DEPRECATED) The configuration for the email sent when an app user forgets their password. |
| `SmsSettings` | [SmsSettings](shapes-1.md#smssettings) | no | sensitive | (DEPRECATED) The configuration for the SMS message sent when an app user forgets their password. |

### CreateBackendAuthIdentityPoolConfig

- Kind: structure
- Describes authorization configurations for the auth resources, configured as a part of your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolName` | string | yes |  | Name of the Amazon Cognito identity pool used for authorization. |
| `UnauthenticatedLogin` | boolean | yes |  | Set to true or false based on whether you want to enable guest authorization to your Amplify app. |

### CreateBackendAuthMFAConfig

- Kind: structure
- Describes whether to apply multi-factor authentication policies for your Amazon Cognito user pool configured as a part of your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MFAMode` | [MFAMode](shapes-1.md#mfamode) | yes |  | Describes whether MFA should be [ON, OFF, or OPTIONAL] for authentication in your Amplify project. |
| `Settings` | [Settings](shapes-1.md#settings) | no |  | Describes the configuration settings and methods for your Amplify app users to use MFA. |

### CreateBackendAuthOAuthConfig

- Kind: structure
- Creates the OAuth configuration for your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainPrefix` | string | no |  | The domain prefix for your Amplify app. |
| `OAuthGrantType` | [OAuthGrantType](shapes-1.md#oauthgranttype) | yes |  | The OAuth grant type that you use to allow app users to authenticate from your Amplify app. |
| `OAuthScopes` | list<[OAuthScopesElement](shapes-1.md#oauthscopeselement)> | yes |  | List of OAuth-related flows used to allow your app users to authenticate from your Amplify app. |
| `RedirectSignInURIs` | list<string> | yes |  | The redirected URI for signing in to your Amplify app. |
| `RedirectSignOutURIs` | list<string> | yes |  | Redirect URLs that OAuth uses when a user signs out of an Amplify app. |
| `SocialProviderSettings` | [SocialProviderSettings](shapes-1.md#socialprovidersettings) | no |  | The settings for using social providers to access your Amplify app. |

### CreateBackendAuthPasswordPolicyConfig

- Kind: structure
- The password policy configuration for the backend to your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalConstraints` | list<[AdditionalConstraintsElement](shapes-1.md#additionalconstraintselement)> | no |  | Additional constraints for the password used to access the backend of your Amplify project. |
| `MinimumLength` | double | yes |  | The minimum length of the password used to access the backend of your Amplify project. |

### CreateBackendAuthResourceConfig

- Kind: structure
- Defines the resource configuration when creating an auth resource in your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthResources` | [AuthResources](shapes-1.md#authresources) | yes |  | Defines whether you want to configure only authentication or both authentication and authorization settings. |
| `IdentityPoolConfigs` | [CreateBackendAuthIdentityPoolConfig](shapes-1.md#createbackendauthidentitypoolconfig) | no |  | Describes the authorization configuration for the Amazon Cognito identity pool, provisioned as a part of your auth resource in the Amplify project. |
| `Service` | [Service](shapes-1.md#service) | yes |  | Defines the service name to use when configuring an authentication resource in your Amplify project. |
| `UserPoolConfigs` | [CreateBackendAuthUserPoolConfig](shapes-1.md#createbackendauthuserpoolconfig) | yes |  | Describes authentication configuration for the Amazon Cognito user pool, provisioned as a part of your auth resource in the Amplify project. |

### CreateBackendAuthUserPoolConfig

- Kind: structure
- Describes the Amazon Cognito user pool configuration for the auth resource to be configured for your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForgotPassword` | [CreateBackendAuthForgotPasswordConfig](shapes-1.md#createbackendauthforgotpasswordconfig) | no |  | (DEPRECATED) Describes the forgotten password policy for your Amazon Cognito user pool, configured as a part of your Amplify project. |
| `Mfa` | [CreateBackendAuthMFAConfig](shapes-1.md#createbackendauthmfaconfig) | no |  | Describes whether to apply multi-factor authentication policies for your Amazon Cognito user pool configured as a part of your Amplify project. |
| `OAuth` | [CreateBackendAuthOAuthConfig](shapes-1.md#createbackendauthoauthconfig) | no |  | Describes the OAuth policy and rules for your Amazon Cognito user pool, configured as a part of your Amplify project. |
| `PasswordPolicy` | [CreateBackendAuthPasswordPolicyConfig](shapes-1.md#createbackendauthpasswordpolicyconfig) | no |  | Describes the password policy for your Amazon Cognito user pool, configured as a part of your Amplify project. |
| `RequiredSignUpAttributes` | list<[RequiredSignUpAttributesElement](shapes-1.md#requiredsignupattributeselement)> | yes |  | The required attributes to sign up new users in the user pool. |
| `SignInMethod` | [SignInMethod](shapes-1.md#signinmethod) | yes |  | Describes the sign-in methods that your Amplify app users use to log in using the Amazon Cognito user pool, configured as a part of your Amplify project. |
| `UserPoolName` | string | yes |  | The Amazon Cognito user pool name. |
| `VerificationMessage` | [CreateBackendAuthVerificationMessageConfig](shapes-1.md#createbackendauthverificationmessageconfig) | no |  | Describes the email or SMS verification message for your Amazon Cognito user pool, configured as a part of your Amplify project. |

### CreateBackendAuthVerificationMessageConfig

- Kind: structure
- Creates an email or SMS verification message for the auth resource configured for your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryMethod` | [DeliveryMethod](shapes-1.md#deliverymethod) | yes |  | The type of verification message to send. |
| `EmailSettings` | [EmailSettings](shapes-1.md#emailsettings) | no | sensitive | The settings for the email message. |
| `SmsSettings` | [SmsSettings](shapes-1.md#smssettings) | no | sensitive | The settings for the SMS message. |

### CreateBackendStorageResourceConfig

- Kind: structure
- The resource configuration for creating backend storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no |  | The name of the S3 bucket. |
| `Permissions` | [BackendStoragePermissions](shapes-1.md#backendstoragepermissions) | yes |  | The authorization configuration for the storage S3 bucket. |
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | yes |  | The name of the storage service. |

### DeliveryMethod

- Kind: enum
- The type of verification message to send.

| Value | Description |
|---|---|
| `EMAIL` |  |
| `SMS` |  |

### EmailSettings

- Kind: structure
- The configuration for the email sent when an app user forgets their password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailMessage` | string | no |  | The contents of the email message. |
| `EmailSubject` | string | no |  | The contents of the subject line of the email message. |

### GatewayTimeoutException

- Kind: structure (error, server, HTTP 504)
- An error returned if there's a temporary issue with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | An error message to inform that the request failed. |

### GetBackendStorageResourceConfig

- Kind: structure
- The details for a backend storage resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no |  | The name of the S3 bucket. |
| `Imported` | boolean | yes |  | Returns True if the storage resource has been imported. |
| `Permissions` | [BackendStoragePermissions](shapes-1.md#backendstoragepermissions) | no |  | The authorization configuration for the storage S3 bucket. |
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | yes |  | The name of the storage service. |

### LoginAuthConfigReqObj

- Kind: structure
- The request object for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsCognitoIdentityPoolId` | string | no |  | The Amazon Cognito identity pool ID used for the Amplify Admin UI login authorization. |
| `AwsCognitoRegion` | string | no |  | The AWS Region for the Amplify Admin UI login. |
| `AwsUserPoolsId` | string | no |  | The Amazon Cognito user pool ID used for Amplify Admin UI login authentication. |
| `AwsUserPoolsWebClientId` | string | no |  | The web client ID for the Amazon Cognito user pools. |

### MFAMode

- Kind: enum

| Value | Description |
|---|---|
| `ON` |  |
| `OFF` |  |
| `OPTIONAL` |  |

### MfaTypesElement

- Kind: enum

| Value | Description |
|---|---|
| `SMS` |  |
| `TOTP` |  |

### Mode

- Kind: enum

| Value | Description |
|---|---|
| `API_KEY` |  |
| `AWS_IAM` |  |
| `AMAZON_COGNITO_USER_POOLS` |  |
| `OPENID_CONNECT` |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- An error returned when a specific resource type is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | An error message to inform that the request has failed. |
| `ResourceType` | string | no |  | The type of resource that is not found. |

### OAuthGrantType

- Kind: enum

| Value | Description |
|---|---|
| `CODE` |  |
| `IMPLICIT` |  |

### OAuthScopesElement

- Kind: enum

| Value | Description |
|---|---|
| `PHONE` |  |
| `EMAIL` |  |
| `OPENID` |  |
| `PROFILE` |  |
| `AWS_COGNITO_SIGNIN_USER_ADMIN` |  |

### RequiredSignUpAttributesElement

- Kind: enum

| Value | Description |
|---|---|
| `ADDRESS` |  |
| `BIRTHDATE` |  |
| `EMAIL` |  |
| `FAMILY_NAME` |  |
| `GENDER` |  |
| `GIVEN_NAME` |  |
| `LOCALE` |  |
| `MIDDLE_NAME` |  |
| `NAME` |  |
| `NICKNAME` |  |
| `PHONE_NUMBER` |  |
| `PICTURE` |  |
| `PREFERRED_USERNAME` |  |
| `PROFILE` |  |
| `UPDATED_AT` |  |
| `WEBSITE` |  |
| `ZONE_INFO` |  |

### ResolutionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `OPTIMISTIC_CONCURRENCY` |  |
| `LAMBDA` |  |
| `AUTOMERGE` |  |
| `NONE` |  |

### ResourceConfig

- Kind: structure
- Defines the resource configuration for the data model in your Amplify project.

(no members)

### S3BucketInfo

- Kind: structure
- Describes the metadata of the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | string | no |  | The creation date of the S3 bucket. |
| `Name` | string | no |  | The name of the S3 bucket. |

### Service

- Kind: enum

| Value | Description |
|---|---|
| `COGNITO` |  |

### ServiceName

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### Settings

- Kind: structure
- The settings of your MFA configuration for the backend of your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MfaTypes` | list<[MfaTypesElement](shapes-1.md#mfatypeselement)> | no |  | The supported MFA types. |
| `SmsMessage` | string | no |  | The body of the SMS message. |

### SignInMethod

- Kind: enum

| Value | Description |
|---|---|
| `EMAIL` |  |
| `EMAIL_AND_PHONE_NUMBER` |  |
| `PHONE_NUMBER` |  |
| `USERNAME` |  |

### SmsSettings

- Kind: structure
- SMS settings for authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SmsMessage` | string | no |  | The contents of the SMS message. |

### SocialProviderSettings

- Kind: structure
- The settings for using the social identity providers for access to your Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Facebook` | [BackendAuthSocialProviderConfig](shapes-1.md#backendauthsocialproviderconfig) | no | sensitive |  |
| `Google` | [BackendAuthSocialProviderConfig](shapes-1.md#backendauthsocialproviderconfig) | no | sensitive |  |
| `LoginWithAmazon` | [BackendAuthSocialProviderConfig](shapes-1.md#backendauthsocialproviderconfig) | no | sensitive |  |
| `SignInWithApple` | [BackendAuthAppleProviderConfig](shapes-1.md#backendauthappleproviderconfig) | no | sensitive |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `LATEST` |  |
| `STALE` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- An error that is returned when a limit of a specific type has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitType` | string | no |  | The type of limit that was exceeded. |
| `Message` | string | no |  | An error message to inform that the request has failed. |

### UnAuthenticatedElement

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `CREATE_AND_UPDATE` |  |
| `DELETE` |  |

### UpdateBackendAuthForgotPasswordConfig

- Kind: structure
- (DEPRECATED) Describes the forgot password policy for authenticating into the Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryMethod` | [DeliveryMethod](shapes-1.md#deliverymethod) | no |  | (DEPRECATED) Describes which mode to use (either SMS or email) to deliver messages to app users that want to recover their password. |
| `EmailSettings` | [EmailSettings](shapes-1.md#emailsettings) | no | sensitive | (DEPRECATED) The configuration for the email sent when an app user forgets their password. |
| `SmsSettings` | [SmsSettings](shapes-1.md#smssettings) | no | sensitive | (DEPRECATED) The configuration for the SMS message sent when an Amplify app user forgets their password. |

### UpdateBackendAuthIdentityPoolConfig

- Kind: structure
- Describes the authorization configuration for the Amazon Cognito identity pool, provisioned as a part of your auth resource in the Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnauthenticatedLogin` | boolean | no |  | A boolean value that can be set to allow or disallow guest-level authorization into your Amplify app. |

### UpdateBackendAuthMFAConfig

- Kind: structure
- Updates the multi-factor authentication (MFA) configuration for the backend of your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MFAMode` | [MFAMode](shapes-1.md#mfamode) | no |  | The MFA mode for the backend of your Amplify project. |
| `Settings` | [Settings](shapes-1.md#settings) | no |  | The settings of your MFA configuration for the backend of your Amplify project. |

### UpdateBackendAuthOAuthConfig

- Kind: structure
- The OAuth configurations for authenticating users into your Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainPrefix` | string | no |  | The Amazon Cognito domain prefix used to create a hosted UI for authentication. |
| `OAuthGrantType` | [OAuthGrantType](shapes-1.md#oauthgranttype) | no |  | The OAuth grant type to allow app users to authenticate from your Amplify app. |
| `OAuthScopes` | list<[OAuthScopesElement](shapes-1.md#oauthscopeselement)> | no |  | The list of OAuth-related flows that can allow users to authenticate from your Amplify app. |
| `RedirectSignInURIs` | list<string> | no |  | Redirect URLs that OAuth uses when a user signs in to an Amplify app. |
| `RedirectSignOutURIs` | list<string> | no |  | Redirect URLs that OAuth uses when a user signs out of an Amplify app. |
| `SocialProviderSettings` | [SocialProviderSettings](shapes-1.md#socialprovidersettings) | no |  | Describes third-party social federation configurations for allowing your users to sign in with OAuth. |

### UpdateBackendAuthPasswordPolicyConfig

- Kind: structure
- Describes the password policy for your Amazon Cognito user pool configured as a part of your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalConstraints` | list<[AdditionalConstraintsElement](shapes-1.md#additionalconstraintselement)> | no |  | Describes additional constraints on password requirements to sign in to the auth resource, configured as a part of your Amplify project. |
| `MinimumLength` | double | no |  | Describes the minimum length of the password required to sign in to the auth resource, configured as a part of your Amplify project. |

### UpdateBackendAuthResourceConfig

- Kind: structure
- Defines the resource configuration when updating an authentication resource in your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthResources` | [AuthResources](shapes-1.md#authresources) | yes |  | Defines the service name to use when configuring an authentication resource in your Amplify project. |
| `IdentityPoolConfigs` | [UpdateBackendAuthIdentityPoolConfig](shapes-1.md#updatebackendauthidentitypoolconfig) | no |  | Describes the authorization configuration for the Amazon Cognito identity pool, provisioned as a part of your auth resource in the Amplify project. |
| `Service` | [Service](shapes-1.md#service) | yes |  | Defines the service name to use when configuring an authentication resource in your Amplify project. |
| `UserPoolConfigs` | [UpdateBackendAuthUserPoolConfig](shapes-1.md#updatebackendauthuserpoolconfig) | yes |  | Describes the authentication configuration for the Amazon Cognito user pool, provisioned as a part of your auth resource in the Amplify project. |

### UpdateBackendAuthUserPoolConfig

- Kind: structure
- Describes the Amazon Cognito user pool configuration for the authorization resource to be configured for your Amplify project on an update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForgotPassword` | [UpdateBackendAuthForgotPasswordConfig](shapes-1.md#updatebackendauthforgotpasswordconfig) | no |  | (DEPRECATED) Describes the forgot password policy for your Amazon Cognito user pool, configured as a part of your Amplify project. |
| `Mfa` | [UpdateBackendAuthMFAConfig](shapes-1.md#updatebackendauthmfaconfig) | no |  | Describes whether to apply multi-factor authentication policies for your Amazon Cognito user pool configured as a part of your Amplify project. |
| `OAuth` | [UpdateBackendAuthOAuthConfig](shapes-1.md#updatebackendauthoauthconfig) | no |  | Describes the OAuth policy and rules for your Amazon Cognito user pool, configured as a part of your Amplify project. |
| `PasswordPolicy` | [UpdateBackendAuthPasswordPolicyConfig](shapes-1.md#updatebackendauthpasswordpolicyconfig) | no |  | Describes the password policy for your Amazon Cognito user pool, configured as a part of your Amplify project. |
| `VerificationMessage` | [UpdateBackendAuthVerificationMessageConfig](shapes-1.md#updatebackendauthverificationmessageconfig) | no |  | Describes the email or SMS verification message for your Amazon Cognito user pool, configured as a part of your Amplify project. |

### UpdateBackendAuthVerificationMessageConfig

- Kind: structure
- Updates the configuration of the email or SMS message for the auth resource configured for your Amplify project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryMethod` | [DeliveryMethod](shapes-1.md#deliverymethod) | yes |  | The type of verification message to send. |
| `EmailSettings` | [EmailSettings](shapes-1.md#emailsettings) | no | sensitive | The settings for the email message. |
| `SmsSettings` | [SmsSettings](shapes-1.md#smssettings) | no | sensitive | The settings for the SMS message. |

### UpdateBackendStorageResourceConfig

- Kind: structure
- The resource configuration for updating backend storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Permissions` | [BackendStoragePermissions](shapes-1.md#backendstoragepermissions) | yes |  | The authorization configuration for the storage S3 bucket. |
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | yes |  | The name of the storage service. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: the model description of the data type `CreateBackendAuthForgotPasswordConfig` says "(DEPRECATED) Describes the forgot password policy for authenticating into the Amplify app." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `CreateBackendAuthForgotPasswordConfig`: the model description of `DeliveryMethod` says "(DEPRECATED) Describes which mode to use (either SMS or email) to deliver messages to app users who want to recover their password."; the model description of `EmailSettings` says "(DEPRECATED) The configuration for the email sent when an app user forgets their password."; the model description of `SmsSettings` says "(DEPRECATED) The configuration for the SMS message sent when an app user forgets their password." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `CreateBackendAuthUserPoolConfig`: the model description of `ForgotPassword` says "(DEPRECATED) Describes the forgotten password policy for your Amazon Cognito user pool, configured as a part of your Amplify project." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `UpdateBackendAuthForgotPasswordConfig` says "(DEPRECATED) Describes the forgot password policy for authenticating into the Amplify app." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `UpdateBackendAuthForgotPasswordConfig`: the model description of `DeliveryMethod` says "(DEPRECATED) Describes which mode to use (either SMS or email) to deliver messages to app users that want to recover their password."; the model description of `EmailSettings` says "(DEPRECATED) The configuration for the email sent when an app user forgets their password."; the model description of `SmsSettings` says "(DEPRECATED) The configuration for the SMS message sent when an Amplify app user forgets their password." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `UpdateBackendAuthUserPoolConfig`: the model description of `ForgotPassword` says "(DEPRECATED) Describes the forgot password policy for your Amazon Cognito user pool, configured as a part of your Amplify project." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
