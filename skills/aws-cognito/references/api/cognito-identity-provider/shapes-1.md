---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider data types (cognito-identity-provider) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cognito-identity-provider`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json#L9613-L9623 (shape `CustomEmailSenderLambdaVersionType`, lines 9613-9623 of the model file, verbatim):

```json
    "com.amazonaws.cognitoidentityprovider#CustomEmailSenderLambdaVersionType": {
      "type": "enum",
      "members": {
        "V1_0": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "V1_0"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when you don't have sufficient permissions to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccountRecoverySettingType

- Kind: structure
- The settings for user message delivery in forgot-password operations. Contains preference for email or SMS message delivery of password reset codes, or for admin-only password reset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryMechanisms` | list<[RecoveryOptionType](shapes-2.md#recoveryoptiontype)> | no | length 1..2 | The list of options and priorities for user message delivery in forgot-password operations. Sets or displays user pool preferences for email or SMS message priority, whether users should fall back to a second delivery method, and whether passwords should only be reset by administrators. |

### AccountTakeoverActionType

- Kind: structure
- The automated response to a risk level for adaptive authentication in full-function, or `ENFORCED`, mode. You can assign an action to each risk level that threat protection evaluates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Notify` | boolean | yes | model default `false` | Determines whether Amazon Cognito sends a user a notification message when your user pools assesses a user's session at the associated risk level. |
| `EventAction` | [AccountTakeoverEventActionType](shapes-1.md#accounttakeovereventactiontype) | yes |  | The action to take for the attempted account takeover action for the associated risk level. Valid values are as follows:<br>- `BLOCK`: Block the request.<br>- `MFA_IF_CONFIGURED`: Present an MFA challenge if possible. MFA is possible if the user pool has active MFA methods that the user can set up. For example, if the user pool only supports SMS message MFA but the user doesn't have a phone number attribute, MFA setup isn't possible. If MFA setup isn't possible, allow the request.<br>- `MFA_REQUIRED`: Present an MFA challenge if possible. Block the request if a user hasn't set up MFA. To sign in with required MFA, users must have an email address or phone number attribute, or a registered TOTP factor.<br>- `NO_ACTION`: Take no action. Permit sign-in. |

### AccountTakeoverActionsType

- Kind: structure
- A list of account-takeover actions for each level of risk that Amazon Cognito might assess with threat protection features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowAction` | [AccountTakeoverActionType](shapes-1.md#accounttakeoveractiontype) | no |  | The action that you assign to a low-risk assessment by threat protection. |
| `MediumAction` | [AccountTakeoverActionType](shapes-1.md#accounttakeoveractiontype) | no |  | The action that you assign to a medium-risk assessment by threat protection. |
| `HighAction` | [AccountTakeoverActionType](shapes-1.md#accounttakeoveractiontype) | no |  | The action that you assign to a high-risk assessment by threat protection. |

### AccountTakeoverEventActionType

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `MFA_IF_CONFIGURED` |  |
| `MFA_REQUIRED` |  |
| `NO_ACTION` |  |

### AccountTakeoverRiskConfigurationType

- Kind: structure
- The settings for automated responses and notification templates for adaptive authentication with threat protection features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotifyConfiguration` | [NotifyConfigurationType](shapes-1.md#notifyconfigurationtype) | no |  | The settings for composing and sending an email message when threat protection assesses a risk level with adaptive authentication. When you choose to notify users in `AccountTakeoverRiskConfiguration`, Amazon Cognito sends an email message using the method and template that you set with this data type. |
| `Actions` | [AccountTakeoverActionsType](shapes-1.md#accounttakeoveractionstype) | yes |  | A list of account-takeover actions for each level of risk that Amazon Cognito might assess with threat protection. |

### AcrLevelConfigType

- Kind: structure
- The configuration for a single authentication context class reference (ACR) level in a user pool. Each entry in an `AcrConfiguration` map associates a level (`Level1` through `Level4`) with this configuration, which provides the custom name that Amazon Cognito reports for that level in the `acr` token claim.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcrValue` | string | yes | length 1..64; pattern `^[\x21\x23-\x5B\x5D-\x7E]+$` | The custom name for this authentication context class reference (ACR) level. This value is the URI that Amazon Cognito reports in the `acr` token claim when a user meets this level. The name must be unique across all levels in the user pool, including default names. |

### AdminCreateUserConfigType

- Kind: structure
- The settings for administrator creation of users in a user pool. Contains settings for allowing user sign-up, customizing invitation messages to new users, and the amount of time before temporary passwords expire.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowAdminCreateUserOnly` | boolean | no | model default `false` | The setting for allowing self-service sign-up. When `true`, only administrators can create new user profiles. When `false`, users can register themselves and create a new user profile with the `SignUp` operation. |
| `UnusedAccountValidityDays` | integer | no | range 0..365; model default `0` | This parameter is no longer in use.<br>The password expiration limit in days for administrator-created users. When this time expires, the user can't sign in with their temporary password. To reset the account after that time limit, you must call `AdminCreateUser` again, specifying `RESEND` for the `MessageAction` parameter.<br>The default value for this parameter is 7. |
| `InviteMessageTemplate` | [MessageTemplateType](shapes-1.md#messagetemplatetype) | no |  | The template for the welcome message to new users. This template must include the `{####}` temporary password placeholder if you are creating users with passwords. If your users don't have passwords, you can omit the placeholder.<br>See also [Customizing User Invitation Messages](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-message-customizations.html#cognito-user-pool-settings-user-invitation-message-customization). |

### AdvancedSecurityAdditionalFlowsType

- Kind: structure
- Threat protection configuration options for additional authentication types in your user pool, including custom authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomAuthMode` | [AdvancedSecurityEnabledModeType](shapes-1.md#advancedsecurityenabledmodetype) | no |  | The operating mode of threat protection in custom authentication with [Custom authentication challenge Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html). |

### AdvancedSecurityEnabledModeType

- Kind: enum

| Value | Description |
|---|---|
| `AUDIT` |  |
| `ENFORCED` |  |

### AdvancedSecurityModeType

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `AUDIT` |  |
| `ENFORCED` |  |

### AliasAttributeType

- Kind: enum

| Value | Description |
|---|---|
| `phone_number` |  |
| `email` |  |
| `preferred_username` |  |

### AliasExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user tries to confirm the account with an email address or phone number that has already been supplied as an alias for a different user profile. This exception indicates that an account with this email address or phone already exists in a user pool that you've configured to use email address or phone number as a sign-in alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that Amazon Cognito sends to the user when the value of an alias attribute is already linked to another user profile. |

### AnalyticsConfigurationType

- Kind: structure
- The settings for Amazon Pinpoint analytics configuration. With an analytics configuration, your application can collect user-activity metrics for user notifications with a Amazon Pinpoint campaign.<br>Amazon Pinpoint isn't available in all Amazon Web Services Regions. For a list of available Regions, see [Amazon Cognito and Amazon Pinpoint Region availability](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-pinpoint-integration.html#cognito-user-pools-find-region-mappings).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | pattern `^[0-9a-fA-F]+$` | Your Amazon Pinpoint project ID. |
| `ApplicationArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of an Amazon Pinpoint project that you want to connect to your user pool app client. Amazon Cognito publishes events to the Amazon Pinpoint project that `ApplicationArn` declares. You can also configure your application to pass an endpoint ID in the `AnalyticsMetadata` parameter of sign-in operations. The endpoint ID is information about the destination for push notifications |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of an Identity and Access Management role that has the permissions required for Amazon Cognito to publish events to Amazon Pinpoint analytics. |
| `ExternalId` | string | no | length 0..131072 | The [external ID](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html) of the role that Amazon Cognito assumes to send analytics data to Amazon Pinpoint. |
| `UserDataShared` | boolean | no | model default `false` | If `UserDataShared` is `true`, Amazon Cognito includes user data in the events that it publishes to Amazon Pinpoint analytics. |

### AnalyticsMetadataType

- Kind: structure
- Information that your application adds to authentication requests. Applies an endpoint ID to the analytics data that your user pool sends to Amazon Pinpoint.<br>An endpoint ID uniquely identifies a mobile device, email address or phone number that can receive messages from Amazon Pinpoint analytics. For more information about Amazon Web Services Regions that can contain Amazon Pinpoint resources for use with Amazon Cognito user pools, see [Using Amazon Pinpoint analytics with Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-pinpoint-integration.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalyticsEndpointId` | string | no | length 0..131072 | The endpoint ID. Information that you want to pass to Amazon Pinpoint about where to send notifications. |

### AssetCategoryType

- Kind: enum

| Value | Description |
|---|---|
| `FAVICON_ICO` |  |
| `FAVICON_SVG` |  |
| `EMAIL_GRAPHIC` |  |
| `SMS_GRAPHIC` |  |
| `AUTH_APP_GRAPHIC` |  |
| `PASSWORD_GRAPHIC` |  |
| `PASSKEY_GRAPHIC` |  |
| `PAGE_HEADER_LOGO` |  |
| `PAGE_HEADER_BACKGROUND` |  |
| `PAGE_FOOTER_LOGO` |  |
| `PAGE_FOOTER_BACKGROUND` |  |
| `PAGE_BACKGROUND` |  |
| `FORM_BACKGROUND` |  |
| `FORM_LOGO` |  |
| `IDP_BUTTON_ICON` |  |

### AssetExtensionType

- Kind: enum

| Value | Description |
|---|---|
| `ICO` |  |
| `JPEG` |  |
| `PNG` |  |
| `SVG` |  |
| `WEBP` |  |

### AssetType

- Kind: structure
- An image file from a managed login branding style in a user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | [AssetCategoryType](shapes-1.md#assetcategorytype) | yes |  | The category that the image corresponds to in your managed login configuration. Managed login has asset categories for different types of logos, backgrounds, and icons. |
| `ColorMode` | [ColorSchemeModeType](shapes-1.md#colorschememodetype) | yes |  | The display-mode target of the asset: light, dark, or browser-adaptive. For example, Amazon Cognito displays a dark-mode image only when the browser or application is in dark mode, but displays a browser-adaptive file in all contexts. |
| `Extension` | [AssetExtensionType](shapes-1.md#assetextensiontype) | yes |  | The file type of the image file. |
| `Bytes` | blob | no | length 0..1000000 | The image file, in Base64-encoded binary. |
| `ResourceId` | string | no | length 1..40; pattern `^[\w\- ]+$` | The ID of the asset. |

### AttributeDataType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `Number` |  |
| `DateTime` |  |
| `Boolean` |  |

### AttributeType

- Kind: structure
- The name and value of a user attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r ]+$` | The name of the attribute, for example `email` or `custom:department`.<br>In some older user pools, the regex pattern for acceptable values of this parameter is `[\p{L}\p{M}\p{S}\p{N}\p{P}]+`. Older pools will eventually be updated to use the new pattern. Affected user pools are those created before May 2024 in US East (N. Virginia), US East (Ohio), US West (N. California), US West (Oregon), Asia Pacific (Mumbai), Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia Pacific (Singapore), Asia Pacific (Sydney), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), Middle East (Bahrain), and South America (São Paulo). |
| `Value` | string | no | length 0..2048; sensitive | The value of the attribute. |

### AuthEventType

- Kind: structure
- One authentication event that Amazon Cognito logged in a user pool with threat protection active. Contains user and device metadata and a risk assessment from your user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 0..131072 | The event ID. |
| `EventType` | [EventType](shapes-1.md#eventtype) | no |  | The type of authentication event. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `EventResponse` | [EventResponseType](shapes-1.md#eventresponsetype) | no |  | The event response. |
| `EventRisk` | [EventRiskType](shapes-1.md#eventrisktype) | no |  | The threat evaluation from your user pool about an event. Contains information about whether your user pool detected compromised credentials, whether the event triggered an automated response, and the level of risk. |
| `ChallengeResponses` | list<[ChallengeResponseType](shapes-1.md#challengeresponsetype)> | no |  | A list of the challenges that the user was requested to answer, for example `Password`, and the result, for example `Success`. |
| `EventContextData` | [EventContextDataType](shapes-1.md#eventcontextdatatype) | no |  | The user context data captured at the time of an event request. This value provides additional information about the client from which event the request is received. |
| `EventFeedback` | [EventFeedbackType](shapes-1.md#eventfeedbacktype) | no |  | The `UpdateAuthEventFeedback` or `AdminUpdateAuthEventFeedback` feedback that you or your user provided in response to the event. A value of `Valid` indicates that you disagreed with the level of risk that your user pool assigned, and evaluated a session to be valid, or likely safe. A value of `Invalid` indicates that you agreed with the user pool risk level and evaluated a session to be invalid, or likely malicious. |

### AuthFactorType

- Kind: enum

| Value | Description |
|---|---|
| `PASSWORD` |  |
| `EMAIL_OTP` |  |
| `SMS_OTP` |  |
| `WEB_AUTHN` |  |
| `SOFTWARE_TOKEN` |  |

### AuthFlowType

- Kind: enum

| Value | Description |
|---|---|
| `USER_SRP_AUTH` |  |
| `REFRESH_TOKEN_AUTH` |  |
| `REFRESH_TOKEN` |  |
| `CUSTOM_AUTH` |  |
| `ADMIN_NO_SRP_AUTH` |  |
| `USER_PASSWORD_AUTH` |  |
| `ADMIN_USER_PASSWORD_AUTH` |  |
| `USER_AUTH` |  |

### AuthenticationResultType

- Kind: structure
- The object that your application receives after authentication. Contains tokens and information for device authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | Your user's access token. |
| `ExpiresIn` | integer | no | model default `0` | The expiration period of the authentication result in seconds. |
| `TokenType` | string | no | length 0..131072 | The intended use of the token, for example `Bearer`. |
| `RefreshToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | Your user's refresh token. |
| `IdToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | Your user's ID token. |
| `NewDeviceMetadata` | [NewDeviceMetadataType](shapes-1.md#newdevicemetadatatype) | no |  | The new device metadata from an authentication result. |

### CIMDCacheActionType

- Kind: enum

| Value | Description |
|---|---|
| `REFRESH` |  |
| `INVALIDATE` |  |

### CIMDPolicySummaryType

- Kind: structure
- A summary of a Client ID Metadata Document (CIMD) policy, returned by .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that the CIMD policy is associated with. Amazon Cognito omits this value when the app client no longer exists. |
| `PolicyName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The friendly name of the CIMD policy. |
| `CacheDuration` | integer | no | range 86400..31556952 | The length of time, in seconds, that Amazon Cognito caches a client metadata document when the document's `Cache-Control` header doesn't set a `max-age` between one day and one year. When the header sets a `max-age` in that range, Amazon Cognito uses the header value instead. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### CIMDPolicyType

- Kind: structure
- The configuration of a Client ID Metadata Document (CIMD) policy, including its app client, name, cache duration, and URL patterns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the CIMD policy. |
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that the CIMD policy is associated with. Amazon Cognito omits this value when the app client no longer exists. |
| `PolicyName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The friendly name of the CIMD policy. |
| `CacheDuration` | integer | no | range 86400..31556952 | The length of time, in seconds, that Amazon Cognito caches a client metadata document when the document's `Cache-Control` header doesn't set a `max-age` between one day and one year. When the header sets a `max-age` in that range, Amazon Cognito uses the header value instead. |
| `URLPatterns` | list<string> | no | length 1..5 | The HTTPS URL patterns that a client ID metadata document URL must match. Each pattern contains at most one `*` wildcard. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### CachedCIMDURLDoesNotExistException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when Amazon Cognito doesn't have a cached client metadata document for the URL in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ChallengeName

- Kind: enum

| Value | Description |
|---|---|
| `Password` |  |
| `Mfa` |  |

### ChallengeNameType

- Kind: enum

| Value | Description |
|---|---|
| `SMS_MFA` |  |
| `EMAIL_OTP` |  |
| `SOFTWARE_TOKEN_MFA` |  |
| `SELECT_MFA_TYPE` |  |
| `MFA_SETUP` |  |
| `PASSWORD_VERIFIER` |  |
| `CUSTOM_CHALLENGE` |  |
| `SELECT_CHALLENGE` |  |
| `DEVICE_SRP_AUTH` |  |
| `DEVICE_PASSWORD_VERIFIER` |  |
| `ADMIN_NO_SRP_AUTH` |  |
| `NEW_PASSWORD_REQUIRED` |  |
| `SMS_OTP` |  |
| `PASSWORD` |  |
| `WEB_AUTHN` |  |
| `PASSWORD_SRP` |  |

### ChallengeResponse

- Kind: enum

| Value | Description |
|---|---|
| `Success` |  |
| `Failure` |  |

### ChallengeResponseType

- Kind: structure
- The responses to the challenge that you received in the previous request. Each challenge has its own required response parameters. The following examples are partial JSON request bodies that highlight challenge-response parameters.<br>Important:<br>You must provide a SECRET_HASH parameter in all challenge responses to an app client that has a client secret. Include a `DEVICE_KEY` for device authentication.<br>SELECT_CHALLENGE<br>`"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "USERNAME": "[username]", "ANSWER": "[Challenge name]"}`<br>Available challenges are `PASSWORD`, `PASSWORD_SRP`, `EMAIL_OTP`, `SMS_OTP`, and `WEB_AUTHN`.<br>Complete authentication in the `SELECT_CHALLENGE` response for `PASSWORD`, `PASSWORD_SRP`, and `WEB_AUTHN`:<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "WEB_AUTHN", "USERNAME": "[username]", "CREDENTIAL": "[AuthenticationResponseJSON]"}`<br>See [AuthenticationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-authenticationresponsejson).<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "PASSWORD", "USERNAME": "[username]", "PASSWORD": "[password]"}`<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "PASSWORD_SRP", "USERNAME": "[username]", "SRP_A": "[SRP_A]"}`<br>For `SMS_OTP` and `EMAIL_OTP`, respond with the username and answer. Your user pool will send a code for the user to submit in the next challenge response.<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "SMS_OTP", "USERNAME": "[username]"}`<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "EMAIL_OTP", "USERNAME": "[username]"}`<br>WEB_AUTHN<br>`"ChallengeName": "WEB_AUTHN", "ChallengeResponses": { "USERNAME": "[username]", "CREDENTIAL": "[AuthenticationResponseJSON]"}`<br>See [AuthenticationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-authenticationresponsejson).<br>PASSWORD<br>`"ChallengeName": "PASSWORD", "ChallengeResponses": { "USERNAME": "[username]", "PASSWORD": "[password]"}`<br>PASSWORD_SRP<br>`"ChallengeName": "PASSWORD_SRP", "ChallengeResponses": { "USERNAME": "[username]", "SRP_A": "[SRP_A]"}`<br>SMS_OTP<br>`"ChallengeName": "SMS_OTP", "ChallengeResponses": {"SMS_OTP_CODE": "[code]", "USERNAME": "[username]"}`<br>EMAIL_OTP<br>`"ChallengeName": "EMAIL_OTP", "ChallengeResponses": {"EMAIL_OTP_CODE": "[code]", "USERNAME": "[username]"}`<br>SMS_MFA<br>`"ChallengeName": "SMS_MFA", "ChallengeResponses": {"SMS_MFA_CODE": "[code]", "USERNAME": "[username]"}`<br>PASSWORD_VERIFIER<br>This challenge response is part of the SRP flow. Amazon Cognito requires that your application respond to this challenge within a few seconds. When the response time exceeds this period, your user pool returns a `NotAuthorizedException` error.<br>`"ChallengeName": "PASSWORD_VERIFIER", "ChallengeResponses": {"PASSWORD_CLAIM_SIGNATURE": "[claim_signature]", "PASSWORD_CLAIM_SECRET_BLOCK": "[secret_block]", "TIMESTAMP": [timestamp], "USERNAME": "[username]"}`<br>CUSTOM_CHALLENGE<br>`"ChallengeName": "CUSTOM_CHALLENGE", "ChallengeResponses": {"USERNAME": "[username]", "ANSWER": "[challenge_answer]"}`<br>NEW_PASSWORD_REQUIRED<br>`"ChallengeName": "NEW_PASSWORD_REQUIRED", "ChallengeResponses": {"NEW_PASSWORD": "[new_password]", "USERNAME": "[username]"}`<br>To set any required attributes that `InitiateAuth` returned in an `requiredAttributes` parameter, add `"userAttributes.[attribute_name]": "[attribute_value]"`. This parameter can also set values for writable attributes that aren't required by your user pool.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>SOFTWARE_TOKEN_MFA<br>`"ChallengeName": "SOFTWARE_TOKEN_MFA", "ChallengeResponses": {"USERNAME": "[username]", "SOFTWARE_TOKEN_MFA_CODE": [authenticator_code]}`<br>DEVICE_SRP_AUTH<br>`"ChallengeName": "DEVICE_SRP_AUTH", "ChallengeResponses": {"USERNAME": "[username]", "DEVICE_KEY": "[device_key]", "SRP_A": "[srp_a]"}`<br>DEVICE_PASSWORD_VERIFIER<br>`"ChallengeName": "DEVICE_PASSWORD_VERIFIER", "ChallengeResponses": {"DEVICE_KEY": "[device_key]", "PASSWORD_CLAIM_SIGNATURE": "[claim_signature]", "PASSWORD_CLAIM_SECRET_BLOCK": "[secret_block]", "TIMESTAMP": [timestamp], "USERNAME": "[username]"}`<br>MFA_SETUP<br>`"ChallengeName": "MFA_SETUP", "ChallengeResponses": {"USERNAME": "[username]"}, "SESSION": "[Session ID from VerifySoftwareToken]"`<br>SELECT_MFA_TYPE<br>`"ChallengeName": "SELECT_MFA_TYPE", "ChallengeResponses": {"USERNAME": "[username]", "ANSWER": "[SMS_MFA|EMAIL_MFA|SOFTWARE_TOKEN_MFA]"}`<br>For more information about `SECRET_HASH`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). For information about `DEVICE_KEY`, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChallengeName` | [ChallengeName](shapes-1.md#challengename) | no |  | The type of challenge that your previous authentication request returned in the parameter `ChallengeName`, for example `SMS_MFA`. |
| `ChallengeResponse` | [ChallengeResponse](shapes-1.md#challengeresponse) | no |  | The set of key-value pairs that provides a response to the requested challenge. |

### ClientAuthenticationResultType

- Kind: structure
- The access token and its metadata from a machine-to-machine (M2M) client credentials grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | The access token for the requested app client. Present this token to a resource server to authorize a request, using the scopes granted in the token. |
| `ExpiresIn` | integer | no | model default `0` | The number of seconds until the access token expires. |
| `TokenType` | string | no | length 0..131072 | The type of the token. For example, `Bearer`. |

### ClientMetadataURLType

- Kind: structure
- A client metadata document URL that Amazon Cognito has received for a Client ID Metadata Document (CIMD) policy, with its cache state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `URL` | string | yes | length 12..256; pattern `^https://[^\s]+$` | The client metadata document URL. |
| `CachedDate` | timestamp | no |  | The date and time when Amazon Cognito cached the client metadata document from this URL. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `ExpirationDate` | timestamp | no |  | The date and time when the cached client metadata document expires. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### ClientSSOSessionConfigType

- Kind: structure
- The SSO session settings for a user pool app client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxValidityMinutes` | integer | yes | range 0..129600 | The maximum amount of time, in minutes, that this app client silently reuses an existing SSO session, returning a new set of tokens without requiring the user to re-authenticate, measured from the user's last fresh authentication. The minimum value is `0` and the maximum value is `129600` (90 days). The default is `60`. A value of `0` means that this app client never silently reuses the SSO session and always re-authenticates the user. The SSO session record and its cookie are still created regardless of this value, and other app clients in the same user pool can still reuse the session. |

### ClientSecretDescriptorType

- Kind: structure
- Contains information about a client secret, including its unique identifier, value, and creation timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientSecretId` | string | no | length 1..128 | The unique identifier for the client secret. This identifier follows the format \<client-id>--\<epoch-create-time>. |
| `ClientSecretValue` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | The actual secret value. This is only returned when creating a new secret and only if Amazon Cognito generated the secret. For custom secrets that you provide, this field is not included in the response. |
| `ClientSecretCreateDate` | timestamp | no |  | The date and time when the client secret was created. |

### ClientTypeType

- Kind: enum

| Value | Description |
|---|---|
| `REGULAR` |  |
| `DCR` |  |

### CloudWatchLogsConfigurationType

- Kind: structure
- Configuration for the CloudWatch log group destination of user pool detailed activity logging, or of user activity log export with threat protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (arn) of a CloudWatch Logs log group where your user pool sends logs. The log group must not be encrypted with Key Management Service and must be in the same Amazon Web Services account as your user pool.<br>To send logs to log groups with a resource policy of a size greater than 5120 characters, configure a log group with a path that starts with `/aws/vendedlogs`. For more information, see [Enabling logging from certain Amazon Web Services services](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html). |

### CodeDeliveryDetailsType

- Kind: structure
- The delivery details for an email or SMS message that Amazon Cognito sent for authentication or verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | no | length 0..131072 | The email address or phone number destination where Amazon Cognito sent the code. |
| `DeliveryMedium` | [DeliveryMediumType](shapes-1.md#deliverymediumtype) | no |  | The method that Amazon Cognito used to send the code. |
| `AttributeName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r ]+$` | The name of the attribute that Amazon Cognito verifies with the code. |

### CodeDeliveryFailureException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a verification code fails to deliver successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message sent when a verification code fails to deliver successfully. |

### CodeMismatchException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown if the provided code doesn't match what the server was expecting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message provided when the code mismatch exception is thrown. |

### ColorSchemeModeType

- Kind: enum

| Value | Description |
|---|---|
| `LIGHT` |  |
| `DARK` |  |
| `DYNAMIC` |  |

### CompromisedCredentialsActionsType

- Kind: structure
- Settings for user pool actions when Amazon Cognito detects compromised credentials with threat protection in full-function `ENFORCED` mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventAction` | [CompromisedCredentialsEventActionType](shapes-1.md#compromisedcredentialseventactiontype) | yes |  | The action that Amazon Cognito takes when it detects compromised credentials. |

### CompromisedCredentialsEventActionType

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `NO_ACTION` |  |

### CompromisedCredentialsRiskConfigurationType

- Kind: structure
- Settings for compromised-credentials actions and authentication-event sources with threat protection in full-function `ENFORCED` mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventFilter` | list<[EventFilterType](shapes-1.md#eventfiltertype)> | no |  | Settings for the sign-in activity where you want to configure compromised-credentials actions. Defaults to all events. |
| `Actions` | [CompromisedCredentialsActionsType](shapes-1.md#compromisedcredentialsactionstype) | yes |  | Settings for the actions that you want your user pool to take when Amazon Cognito detects compromised credentials. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown if two or more modifications are happening concurrently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message provided when the concurrent exception is thrown. |

### ContextDataType

- Kind: structure
- Contextual user data used for evaluating the risk of an authentication event by user pool threat protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | yes | length 0..131072 | The source IP address of your user's device. |
| `ServerName` | string | yes | length 0..131072 | The name of your application's service endpoint. |
| `ServerPath` | string | yes | length 0..131072 | The path of your application's service endpoint. |
| `HttpHeaders` | list<[HttpHeader](shapes-1.md#httpheader)> | yes |  | The HTTP headers from your user's authentication request. |
| `EncodedData` | string | no | length 0..131072 | Encoded device-fingerprint details that your app collected with the Amazon Cognito context data collection library. For more information, see [Adding user device and session data to API requests](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-device-fingerprint). |

### CustomDomainConfigType

- Kind: structure
- The configuration for a custom domain, including the SSL certificate and TLS security policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of an Certificate Manager SSL certificate. You use this certificate for the subdomain of your custom domain. |
| `SecurityPolicy` | [SecurityPolicyType](shapes-2.md#securitypolicytype) | no |  | The security policy for the custom domain. Defines the minimum TLS version and cipher suites that Amazon CloudFront supports when communicating with clients. For specific guidance, see [Supported protocols and ciphers between viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html). Valid values are as follows:<br>- `TLS_V1_3_2025` (strictest): A post-quantum-ready policy requiring TLS 1.3. It provides the strongest security posture and is ideal for workloads where all clients and browsers are updated to the latest versions. [Supported protocols and ciphers for TLSv1.3_2025](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html).<br>- `TLS_V1_2_2021` (recommended): A post-quantum-ready policy which prefers TLS 1.3 but allows fallback to TLS 1.2 to accommodate older clients. It is the recommended minimum for typical commercial-grade consumer applications. [Supported protocols and ciphers for TLSv1.2_2021](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html).<br>- `TLS_V1` (strongly discouraged): Permits fallback to TLS 1.0. It offers the broadest compatibility, including support for legacy clients that are more than a decade old. This compatibility comes at the expense of allowing TLS versions and cryptographic algorithms that are no longer considered safe for commercial use. [Supported protocols and ciphers for TLSv1](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html). |

### CustomEmailLambdaVersionConfigType

- Kind: structure
- The properties of a custom email sender Lambda trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaVersion` | [CustomEmailSenderLambdaVersionType](shapes-1.md#customemailsenderlambdaversiontype) | yes |  | The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered versions add fields that support new features.<br>You must use a `LambdaVersion` of `V1_0` with a custom sender function. |
| `LambdaArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger. |

### CustomEmailSenderLambdaVersionType

- Kind: enum

| Value | Description |
|---|---|
| `V1_0` |  |

### CustomSMSLambdaVersionConfigType

- Kind: structure
- The properties of a custom SMS sender Lambda trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaVersion` | [CustomSMSSenderLambdaVersionType](shapes-1.md#customsmssenderlambdaversiontype) | yes |  | The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered versions add fields that support new features.<br>You must use a `LambdaVersion` of `V1_0` with a custom sender function. |
| `LambdaArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger. |

### CustomSMSSenderLambdaVersionType

- Kind: enum

| Value | Description |
|---|---|
| `V1_0` |  |

### DcrConfigurationType

- Kind: structure
- The dynamic client registration configuration for a user pool. Dynamic client registration lets applications register their own app clients at runtime through the registration endpoint of your user pool domain. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>Applications register app clients at the `/oauth2/register` endpoint of your user pool domain. In authenticated registration, the application sends an access token from your user pool that has the `aws.cognito/dcr/register` scope. In open registration, the application doesn't send a token.<br>When you include this configuration in an `UpdateUserPool` request, Amazon Cognito replaces the existing configuration with the one that you provide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableStatus` | [StatusType](shapes-2.md#statustype) | no |  | Specifies whether dynamic client registration is turned on for the user pool. If you provide a dynamic client registration configuration without this value, Amazon Cognito turns dynamic client registration on. |
| `OpenDcrEnabled` | boolean | no | model default `false` | Specifies whether open registration is turned on. When open registration is on, applications can register app clients without an initial access token. The default value is `false`. |
| `AuthenticatedGrantTypes` | list<[OAuthFlowType](shapes-1.md#oauthflowtype)> | no | length 0..3 | The OAuth grant types that an app client created through authenticated registration can request. If you don't set this value, authenticated registration permits the `code` and `client_credentials` grant types. If you set an empty list, Amazon Cognito rejects authenticated registration requests. Dynamic client registration supports the following values. Amazon Cognito accepts `implicit` in this list but ignores it.<br>code<br>Use a code grant flow, which provides an authorization code as the response. This code can be exchanged for access tokens with the `/oauth2/token` endpoint.<br>client_credentials<br>Issue the access token from the `/oauth2/token` endpoint directly to a non-person user using a combination of the client ID and client secret. |
| `OpenDcrGrantTypes` | list<[OAuthFlowType](shapes-1.md#oauthflowtype)> | no | length 0..3 | The OAuth grant types that an app client created through open registration can request. If you don't set this value, open registration permits only the `code` grant type. If you set an empty list, Amazon Cognito rejects open registration requests. If you add `client_credentials`, anyone can register an app client that requests machine-to-machine (M2M) access tokens, and you pay for the M2M token requests that those app clients make. Dynamic client registration supports the following values. Amazon Cognito accepts `implicit` in this list but ignores it.<br>code<br>Use a code grant flow, which provides an authorization code as the response. This code can be exchanged for access tokens with the `/oauth2/token` endpoint.<br>client_credentials<br>Issue the access token from the `/oauth2/token` endpoint directly to a non-person user using a combination of the client ID and client secret. |
| `AllowedScopes` | list<string> | no | length 0..50 | The scopes that an app client created through dynamic client registration can request, in addition to the standard OpenID Connect (OIDC) scopes. You can include custom scopes from your resource servers and `aws.cognito.signin.user.admin`. Registered app clients can request the OIDC scopes `openid`, `email`, `phone`, and `profile` without listing them here. If you don't set this value, registered app clients can request only the OIDC scopes. A registered app client can't request the `aws.cognito/dcr/register` scope, even if you include it in this list. |

### DefaultEmailOptionType

- Kind: enum

| Value | Description |
|---|---|
| `CONFIRM_WITH_LINK` |  |
| `CONFIRM_WITH_CODE` |  |

### DeletionProtectionType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### DeliveryMediumType

- Kind: enum

| Value | Description |
|---|---|
| `SMS` |  |
| `EMAIL` |  |

### DeviceConfigurationType

- Kind: structure
- The device-remembering configuration for a user pool.<br>Note:<br>When you provide a value for any property of `DeviceConfiguration`, you activate the device remembering for the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChallengeRequiredOnNewDevice` | boolean | no | model default `false` | When true, a remembered device can sign in with device authentication instead of SMS and time-based one-time password (TOTP) factors for multi-factor authentication (MFA).<br>Note:<br>Whether or not `ChallengeRequiredOnNewDevice` is true, users who sign in with devices that have not been confirmed or remembered must still provide a second factor in a user pool that requires MFA. |
| `DeviceOnlyRememberedOnUserPrompt` | boolean | no | model default `false` | When true, Amazon Cognito doesn't automatically remember a user's device when your app sends a `ConfirmDevice` API request. In your app, create a prompt for your user to choose whether they want to remember their device. Return the user's choice in an `UpdateDeviceStatus` API request.<br>When `DeviceOnlyRememberedOnUserPrompt` is `false`, Amazon Cognito immediately remembers devices that you register in a `ConfirmDevice` API request. |

### DeviceKeyExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user attempts to confirm a device with a device key that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DeviceRememberedStatusType

- Kind: enum

| Value | Description |
|---|---|
| `remembered` |  |
| `not_remembered` |  |

### DeviceSecretVerifierConfigType

- Kind: structure
- A Secure Remote Password (SRP) value that your application generates when you register a user's device. For more information, see [Getting a device key](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-getting-a-device-key).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PasswordVerifier` | string | no | length 0..131072 | A password verifier for a user's device. Used in SRP authentication. |
| `Salt` | string | no | length 0..131072 | The salt that you want to use in SRP authentication with the user's device. |

### DeviceType

- Kind: structure
- Information about a user's device that they've registered for device SRP authentication in your application. For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceKey` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The device key, for example `us-west-2_EXAMPLE-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `DeviceAttributes` | list<[AttributeType](shapes-1.md#attributetype)> | no |  | Metadata about a user's device, like name and last-access source IP. |
| `DeviceCreateDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `DeviceLastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `DeviceLastAuthenticatedDate` | timestamp | no |  | The date when the user last signed in with the device. |

### DomainDescriptionType

- Kind: structure
- A container for information about the user pool domain associated with the hosted UI and OAuth endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that the domain is attached to. |
| `AWSAccountId` | string | no | length 0..12; pattern `^[0-9]+$` | The Amazon Web Services account that you created the user pool in. |
| `Domain` | string | no | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The domain string. For custom domains, this is the fully-qualified domain name, such as `auth.example.com`. For Amazon Cognito prefix domains, this is the prefix alone, such as `auth`. |
| `S3Bucket` | string | no | length 3..1024; pattern `^[0-9A-Za-z\.\-_]*(?<!\.)$` | The Amazon S3 bucket where the static files for this domain are stored. |
| `CloudFrontDistribution` | string | no | length 0..131072 | The Amazon CloudFront endpoint that hosts your custom domain. |
| `Version` | string | no | length 1..20 | The app version. |
| `Status` | [DomainStatusType](shapes-1.md#domainstatustype) | no |  | The domain status. |
| `CustomDomainConfig` | [CustomDomainConfigType](shapes-1.md#customdomainconfigtype) | no |  | The configuration for a custom domain that hosts the sign-up and sign-in webpages for your application. |
| `ManagedLoginVersion` | integer | no |  | The version of managed login branding that you want to apply to your domain. A value of `1` indicates hosted UI (classic) branding and a version of `2` indicates managed login branding.<br>Managed login requires that your user pool be configured for any [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) other than `Lite`. |
| `Routing` | [RoutingType](shapes-2.md#routingtype) | no |  | The routing configuration for the domain, including failover settings for multi-region deployments. Currently only `Failover` configurations are allowed. |

### DomainStatusType

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### DuplicateProviderException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the provider is already supported by the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EmailConfigurationType

- Kind: structure
- The email configuration of your user pool. The email configuration type sets your preferred sending method, Amazon Web Services Region, and sender for messages from your user pool.<br>Note:<br>Amazon Cognito can send email messages with Amazon Simple Email Service resources in the Amazon Web Services Region where you created your user pool, and in alternate Regions in some cases. For more information on the supported Regions, see [Email settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of a verified email address or an address from a verified domain in Amazon SES. You can set a `SourceArn` email from a verified domain only with an API request. You can set a verified email address, but not an address in a verified domain, in the Amazon Cognito console. Amazon Cognito uses the email address that you provide in one of the following ways, depending on the value that you specify for the `EmailSendingAccount` parameter:<br>- If you specify `COGNITO_DEFAULT`, Amazon Cognito uses this address as the custom FROM address when it emails your users using its built-in email account.<br>- If you specify `DEVELOPER`, Amazon Cognito emails your users with this address by calling Amazon SES on your behalf.<br>The Region value of the `SourceArn` parameter must indicate a supported Amazon Web Services Region of your user pool. Typically, the Region in the `SourceArn` and the user pool Region are the same. For more information, see [Amazon SES email configuration regions](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html#user-pool-email-developer-region-mapping) in the [Amazon Cognito Developer Guide](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html). |
| `ReplyToEmailAddress` | string | no | pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+@[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The destination to which the receiver of the email should reply. |
| `EmailSendingAccount` | [EmailSendingAccountType](shapes-1.md#emailsendingaccounttype) | no |  | Specifies whether Amazon Cognito uses its built-in functionality to send your users email messages, or uses your Amazon Simple Email Service email configuration. Specify one of the following values:<br>COGNITO_DEFAULT<br>When Amazon Cognito emails your users, it uses its built-in email functionality. When you use the default option, Amazon Cognito allows only a limited number of emails each day for your user pool. For typical production environments, the default email limit is less than the required delivery volume. To achieve a higher delivery volume, specify DEVELOPER to use your Amazon SES email configuration.<br>To look up the email delivery limit for the default option, see [Limits](https://docs.aws.amazon.com/cognito/latest/developerguide/limits.html) in the Amazon Cognito Developer Guide.<br>The default FROM address is `no-reply@verificationemail.com`. To customize the FROM address, provide the Amazon Resource Name (ARN) of an Amazon SES verified email address for the `SourceArn` parameter.<br>DEVELOPER<br>When Amazon Cognito emails your users, it uses your Amazon SES configuration. Amazon Cognito calls Amazon SES on your behalf to send email from your verified email address. When you use this option, the email delivery limits are the same limits that apply to your Amazon SES verified email address in your Amazon Web Services account.<br>If you use this option, provide the ARN of an Amazon SES verified email address for the `SourceArn` parameter.<br>Before Amazon Cognito can email your users, it requires additional permissions to call Amazon SES on your behalf. When you update your user pool with this option, Amazon Cognito creates a service-linked role, which is a type of role in your Amazon Web Services account. This role contains the permissions that allow you to access Amazon SES and send email messages from your email address. For more information about the service-linked role that Amazon Cognito creates, see [Using Service-Linked Roles for Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/using-service-linked-roles.html) in the Amazon Cognito Developer Guide. |
| `From` | string | no | length 0..131072 | Either the sender’s email address or the sender’s name with their email address. For example, `testuser@example.com` or `Test User <testuser@example.com>`. This address appears before the body of the email. |
| `ConfigurationSet` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The set of configuration rules that can be applied to emails sent using Amazon Simple Email Service. A configuration set is applied to an email by including a reference to the configuration set in the headers of the email. Once applied, all of the rules in that configuration set are applied to the email. Configuration sets can be used to apply the following types of rules to emails:<br>Event publishing<br>Amazon Simple Email Service can track the number of send, delivery, open, click, bounce, and complaint events for each email sent. Use event publishing to send information about these events to other Amazon Web Services services such as and Amazon CloudWatch<br>IP pool management<br>When leasing dedicated IP addresses with Amazon Simple Email Service, you can create groups of IP addresses, called dedicated IP pools. You can then associate the dedicated IP pools with configuration sets. |

### EmailMfaConfigType

- Kind: structure
- Sets or shows configuration for user pool email message MFA and sign-in with one-time passwords (OTPs). Includes the subject and body of the email message template for sign-in and MFA messages. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*\{####\}[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | The template for the email messages that your user pool sends to users with codes for MFA and sign-in with email OTPs. The message must contain the `{####}` placeholder. In the message, Amazon Cognito replaces this placeholder with the code. If you don't provide this parameter, Amazon Cognito sends messages in the default format. |
| `Subject` | string | no | pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | The subject of the email messages that your user pool sends to users with codes for MFA and email OTP sign-in. |

### EmailMfaSettingsType

- Kind: structure
- User preferences for multi-factor authentication with email messages. Activates or deactivates email MFA and sets it as the preferred MFA method when multiple methods are available. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Specifies whether email message MFA is active for a user. When the value of this parameter is `Enabled`, the user will be prompted for MFA during all sign-in attempts, unless device tracking is turned on and the device has been trusted. |
| `PreferredMfa` | boolean | no | model default `false` | Specifies whether email message MFA is the user's preferred method. |

### EmailSendingAccountType

- Kind: enum

| Value | Description |
|---|---|
| `COGNITO_DEFAULT` |  |
| `DEVELOPER` |  |

### EnableSoftwareTokenMFAException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when there is a code mismatch and the service fails to configure the software token TOTP multi-factor authentication (MFA).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EncryptionKeyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KEY` |  |
| `CUSTOMER_MANAGED_KEY` |  |

### EumsSmsConfigurationType

- Kind: structure
- The configuration that Amazon Cognito uses to send SMS messages through Amazon Web Services End User Messaging SMS. Provide this structure in the `EumsSms` member of `SmsConfigurationType` to use Amazon Web Services End User Messaging SMS instead of Amazon SNS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallerArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of the IAM role that Amazon Cognito assumes to send SMS messages through Amazon Web Services End User Messaging SMS. The role must grant permission to call the `sms-voice:SendTextMessage` operation. |
| `ExternalId` | string | no | length 0..131072 | The external ID that Amazon Cognito includes when it assumes the `CallerArn` role. Use this value as a condition in the role trust policy to prevent the confused deputy problem. |
| `OriginationIdentity` | string | no | length 0..131072 | The origination identity that Amazon Web Services End User Messaging SMS uses to send messages to your users. This value can be one of the following:<br>- A phone number – A long code, toll-free number, or short code that is assigned to your account.<br>- A sender ID – An alphabetic name that identifies the message sender in supported countries.<br>- A phone pool – A group of phone numbers that Amazon Web Services End User Messaging SMS selects from when it sends messages.<br>You can provide an E.164 phone number or the ARN of the phone number, sender ID, or phone pool. Amazon Web Services End User Messaging SMS evaluates IAM authorization with the value that you provide. If the permissions policy of your `CallerArn` role scopes the `sms-voice:SendTextMessage` resource to a specific ARN, provide that same ARN. If the formats do not match, requests fail with an `InvalidSmsRoleAccessPolicyException`.<br>Depending on the destination country, you must provide an origination identity. For country-specific requirements, see [Supported countries and regions for SMS messaging](https://docs.aws.amazon.com/sms-voice/latest/userguide/phone-numbers-sms-by-country.html) in the Amazon Web Services End User Messaging SMS User Guide. |
| `ConfigurationSetName` | string | no | length 0..131072 | The name of the Amazon Web Services End User Messaging SMS configuration set that Amazon Cognito applies to messages, for logging and event destinations. If you omit this member, Amazon Cognito sends messages without applying a configuration set. |
| `InEntityId` | string | no | length 0..131072 | The principal entity ID required by India's Distributed Ledger Technology (DLT) regulations for SMS messages. |
| `InTemplateId` | string | no | length 0..131072 | The registered template ID for the message template required by India's DLT regulations for SMS messages. |
| `Region` | string | no | length 5..32 | The Amazon Web Services Region of the Amazon Web Services End User Messaging SMS resources that Amazon Cognito uses to send messages. Amazon Web Services End User Messaging SMS must be available in your user pool's Region.<br>If you omit this parameter, Amazon Cognito uses the same Region as your user pool. You can also set this parameter to your user pool's Region explicitly. Amazon Cognito rejects any other value with an `InvalidParameterException`. |

### EventContextDataType

- Kind: structure
- The context data that your application submitted in an authentication request with threat protection, as displayed in an `AdminListUserAuthEvents` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no | length 0..131072 | The source IP address of your user's device. |
| `DeviceName` | string | no | length 0..131072 | The user's device name. |
| `Timezone` | string | no | length 0..131072 | The user's time zone. |
| `City` | string | no | length 0..131072 | The user's city. |
| `Country` | string | no | length 0..131072 | The user's country. |

### EventFeedbackType

- Kind: structure
- The feedback that your application submitted to a threat protection event log, as displayed in an `AdminListUserAuthEvents` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeedbackValue` | [FeedbackValueType](shapes-1.md#feedbackvaluetype) | yes |  | Your feedback to the authentication event. When you provide a `FeedbackValue` value of `valid`, you tell Amazon Cognito that you trust a user session where Amazon Cognito has evaluated some level of risk. When you provide a `FeedbackValue` value of `invalid`, you tell Amazon Cognito that you don't trust a user session, or you don't believe that Amazon Cognito evaluated a high-enough risk level. |
| `Provider` | string | yes | length 0..131072 | The submitter of the event feedback. For example, if you submit event feedback in the Amazon Cognito console, this value is `Admin`. |
| `FeedbackDate` | timestamp | no |  | The date that you or your user submitted the feedback. |

### EventFilterType

- Kind: enum

| Value | Description |
|---|---|
| `SIGN_IN` |  |
| `PASSWORD_CHANGE` |  |
| `SIGN_UP` |  |

### EventResponseType

- Kind: enum

| Value | Description |
|---|---|
| `Pass` |  |
| `Fail` |  |
| `InProgress` |  |

### EventRiskType

- Kind: structure
- The risk evaluation by adaptive authentication, as displayed in an `AdminListUserAuthEvents` response. Contains evaluations of compromised-credentials detection and assessed risk level and action taken by adaptive authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RiskDecision` | [RiskDecisionType](shapes-2.md#riskdecisiontype) | no |  | The action taken by adaptive authentication. If `NoRisk`, your user pool took no action. If `AccountTakeover`, your user pool applied the adaptive authentication automated response that you configured. If `Block`, your user pool prevented the attempt. |
| `RiskLevel` | [RiskLevelType](shapes-2.md#riskleveltype) | no |  | The risk level that adaptive authentication assessed for the authentication event. |
| `CompromisedCredentialsDetected` | boolean | no |  | Indicates whether compromised credentials were detected during an authentication event. |

### EventSourceName

- Kind: enum

| Value | Description |
|---|---|
| `userNotification` |  |
| `userAuthEvents` |  |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `SignIn` |  |
| `SignUp` |  |
| `ForgotPassword` |  |
| `PasswordChange` |  |
| `ResendCode` |  |

### ExpiredCodeException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown if a code has expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the expired code exception is thrown. |

### ExplicitAuthFlowsType

- Kind: enum

| Value | Description |
|---|---|
| `ADMIN_NO_SRP_AUTH` |  |
| `CUSTOM_AUTH_FLOW_ONLY` |  |
| `USER_PASSWORD_AUTH` |  |
| `ALLOW_ADMIN_USER_PASSWORD_AUTH` |  |
| `ALLOW_CUSTOM_AUTH` |  |
| `ALLOW_USER_PASSWORD_AUTH` |  |
| `ALLOW_USER_SRP_AUTH` |  |
| `ALLOW_REFRESH_TOKEN_AUTH` |  |
| `ALLOW_USER_AUTH` |  |
| `ALLOW_TOKEN_EXCHANGE_DELEGATION` |  |
| `ALLOW_TOKEN_EXCHANGE_IMPERSONATION` |  |

### FailoverType

- Kind: structure
- Specifies failover configuration for multi-region user pool domains. Contains settings for the secondary region and health check configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondaryRegion` | string | yes | length 5..32 | The secondary Amazon Web Services Region to use for failover when the primary region becomes unavailable. |
| `PrimaryRoute53HealthCheckId` | string | yes | length 0..64 | The ID of the Amazon Web Services Route53 healthcheck that controls routing. If the healthcheck is healthy, traffic will be routed to the primary replica, and if the healthcheck is unhealthy, traffic will be routed to the secondary region. |

### FeatureType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### FeatureUnavailableInTierException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when a feature that you attempted to use or configure isn't included in your user pool's current feature plan. This can occur when:<br>- You configure a feature that your feature plan doesn't support.<br>- You make a request that uses a feature that requires a higher feature plan.<br>To resolve this issue, upgrade your user pool to a feature plan that includes the feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FeedbackValueType

- Kind: enum

| Value | Description |
|---|---|
| `Valid` |  |
| `Invalid` |  |

### FirehoseConfigurationType

- Kind: structure
- Configuration for the Amazon Data Firehose stream destination of user activity log export with threat protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of an Amazon Data Firehose stream that's the destination for threat protection log export. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when WAF doesn't allow your request based on a web ACL that's associated with your user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when WAF doesn't allow your request based on a web ACL that's associated with your user pool. |

### GroupExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito encounters a group that already exists in the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GroupType

- Kind: structure
- A user pool group. Contains details about the group and the way that it contributes to IAM role decisions with identity pools. Identity pools can make decisions about the IAM role to assign based on groups: users get credentials for the role associated with their highest-priority group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the group. |
| `Description` | string | no | length 0..2048 | A friendly description of the group. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of the IAM role associated with the group. If a group has the highest priority of a user's groups, users who authenticate with an identity pool get credentials for the `RoleArn` that's associated with the group. |
| `Precedence` | integer | no | range 0.. | A non-negative integer value that specifies the precedence of this group relative to the other groups that a user can belong to in the user pool. Zero is the highest precedence value. Groups with lower `Precedence` values take precedence over groups with higher ornull `Precedence` values. If a user belongs to two or more groups, it is the group with the lowest precedence value whose role ARN is given in the user's tokens for the `cognito:roles` and `cognito:preferred_role` claims.<br>Two groups can have the same `Precedence` value. If this happens, neither group takes precedence over the other. If two groups with the same `Precedence` have the same role ARN, that role is used in the `cognito:preferred_role` claim in tokens for users in each group. If the two groups have different role ARNs, the `cognito:preferred_role` claim isn't set in users' tokens.<br>The default `Precedence` value is `null`. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### HttpHeader

- Kind: structure
- The HTTP header in the `ContextData` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `headerName` | string | no | length 0..131072 | The header name. |
| `headerValue` | string | no | length 0..131072 | The header value. |

### IdentityProviderType

- Kind: structure
- A user pool identity provider (IdP). Contains information about a third-party IdP to a user pool, the attributes that it populates to user profiles, and the trust relationship between the IdP and your user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool associated with the IdP. |
| `ProviderName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | A friendly name for the IdP. |
| `ProviderType` | [IdentityProviderTypeType](shapes-1.md#identityprovidertypetype) | no |  | The type of IdP. Either SAML, OIDC, or a named social identity provider. |
| `ProviderDetails` | map<string, string> | no |  | The scopes, URLs, and identifiers for your external identity provider. The following examples describe the provider detail keys for each IdP type. These values and their schema are subject to change. Social IdP `authorize_scopes` values must match the values listed here.<br>OpenID Connect (OIDC)<br>Amazon Cognito accepts the following elements when it can't discover endpoint URLs from `oidc_issuer`: `attributes_url`, `authorize_url`, `jwks_uri`, `token_url`.<br>Create or update request: `"ProviderDetails": { "attributes_request_method": "GET", "attributes_url": "https://auth.example.com/userInfo", "authorize_scopes": "openid profile email", "authorize_url": "https://auth.example.com/authorize", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "jwks_uri": "https://auth.example.com/.well-known/jwks.json", "oidc_issuer": "https://auth.example.com", "token_url": "https://example.com/token" }`<br>Describe response: `"ProviderDetails": { "attributes_request_method": "GET", "attributes_url": "https://auth.example.com/userInfo", "attributes_url_add_attributes": "false", "authorize_scopes": "openid profile email", "authorize_url": "https://auth.example.com/authorize", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "jwks_uri": "https://auth.example.com/.well-known/jwks.json", "oidc_issuer": "https://auth.example.com", "token_url": "https://example.com/token" }`<br>SAML<br>Create or update request with Metadata URL: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "MetadataURL": "https://auth.example.com/sso/saml/metadata", "RequestSigningAlgorithm": "rsa-sha256" }`<br>Create or update request with Metadata file: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "MetadataFile": "[metadata XML]", "RequestSigningAlgorithm": "rsa-sha256" }`<br>The value of `MetadataFile` must be the plaintext metadata document with all quote (") characters escaped by backslashes.<br>Describe response: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "ActiveEncryptionCertificate": "[certificate]", "MetadataURL": "https://auth.example.com/sso/saml/metadata", "RequestSigningAlgorithm": "rsa-sha256", "SLORedirectBindingURI": "https://auth.example.com/slo/saml", "SSORedirectBindingURI": "https://auth.example.com/sso/saml" }`<br>LoginWithAmazon<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "profile postal_code", "client_id": "amzn1.application-oa2-client.1example23456789", "client_secret": "provider-app-client-secret"`<br>Describe response: `"ProviderDetails": { "attributes_url": "https://api.amazon.com/user/profile", "attributes_url_add_attributes": "false", "authorize_scopes": "profile postal_code", "authorize_url": "https://www.amazon.com/ap/oa", "client_id": "amzn1.application-oa2-client.1example23456789", "client_secret": "provider-app-client-secret", "token_request_method": "POST", "token_url": "https://api.amazon.com/auth/o2/token" }`<br>Google<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "email profile openid", "client_id": "1example23456789.apps.googleusercontent.com", "client_secret": "provider-app-client-secret" }`<br>Describe response: `"ProviderDetails": { "attributes_url": "https://people.googleapis.com/v1/people/me?personFields=", "attributes_url_add_attributes": "true", "authorize_scopes": "email profile openid", "authorize_url": "https://accounts.google.com/o/oauth2/v2/auth", "client_id": "1example23456789.apps.googleusercontent.com", "client_secret": "provider-app-client-secret", "oidc_issuer": "https://accounts.google.com", "token_request_method": "POST", "token_url": "https://www.googleapis.com/oauth2/v4/token" }`<br>SignInWithApple<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "email name", "client_id": "com.example.cognito", "private_key": "1EXAMPLE", "key_id": "2EXAMPLE", "team_id": "3EXAMPLE" }`<br>Describe response: `"ProviderDetails": { "attributes_url_add_attributes": "false", "authorize_scopes": "email name", "authorize_url": "https://appleid.apple.com/auth/authorize", "client_id": "com.example.cognito", "key_id": "1EXAMPLE", "oidc_issuer": "https://appleid.apple.com", "team_id": "2EXAMPLE", "token_request_method": "POST", "token_url": "https://appleid.apple.com/auth/token" }`<br>Facebook<br>Create or update request: `"ProviderDetails": { "api_version": "v17.0", "authorize_scopes": "public_profile, email", "client_id": "1example23456789", "client_secret": "provider-app-client-secret" }`<br>Describe response: `"ProviderDetails": { "api_version": "v17.0", "attributes_url": "https://graph.facebook.com/v17.0/me?fields=", "attributes_url_add_attributes": "true", "authorize_scopes": "public_profile, email", "authorize_url": "https://www.facebook.com/v17.0/dialog/oauth", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "token_request_method": "GET", "token_url": "https://graph.facebook.com/v17.0/oauth/access_token" }` |
| `AttributeMapping` | map<string, string> | no |  | A mapping of IdP attributes to standard and custom user pool attributes. |
| `IdpIdentifiers` | list<string> | no | length 0..50 | A list of IdP identifiers. IdP identifiers are strings that represent friendly names or domain names of IdPs, for example `MyIdP` or `auth.example.com`. You can choose to route user authorization requests to the right IdP with either IdP identifiers or IdP names. For more information, see `identity_provider` and `idp_identifier` at [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html#get-authorize-request-parameters). |
| `AcrMapping` | map<string, string> | no | length 0..4 | A mapping between the authentication context class reference (ACR) levels of your user pool and the ACR values of the external OpenID Connect (OIDC) identity provider (IdP), so that your application gets a consistent step-up experience regardless of which IdP authenticated the user. The map is keyed by level, from `Level1` through `Level4`. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### IdentityProviderTypeType

- Kind: enum

| Value | Description |
|---|---|
| `SAML` |  |
| `Facebook` |  |
| `Google` |  |
| `LoginWithAmazon` |  |
| `SignInWithApple` |  |
| `OIDC` |  |

### InboundFederationLambdaType

- Kind: structure
- The properties of an inbound federation Lambda trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaVersion` | [InboundFederationLambdaVersionType](shapes-1.md#inboundfederationlambdaversiontype) | yes |  | The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered versions add fields that support new features.<br>You must use a `LambdaVersion` of `V1_0` with an inbound federation function. |
| `LambdaArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger. |

### InboundFederationLambdaVersionType

- Kind: enum

| Value | Description |
|---|---|
| `V1_0` |  |

### InternalErrorException

- Kind: structure (error, server)
- This exception is thrown when Amazon Cognito encounters an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito throws an internal error exception. |

### InternalServerException

- Kind: structure (error, server)
- This exception is thrown when Amazon Cognito encounters an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidEmailRoleAccessPolicyException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito isn't allowed to use your email identity. HTTP status code: 400.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when you have an unverified email address or the identity policy isn't set on an email address that Amazon Cognito can access. |

### InvalidLambdaResponseException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito encounters an invalid Lambda response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito throws an invalid Lambda response exception. |

### InvalidOAuthFlowException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the specified OAuth flow is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the Amazon Cognito service encounters an invalid parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the Amazon Cognito service throws an invalid parameter exception. |
| `reasonCode` | string | no |  | The reason code of the exception. |

### InvalidPasswordException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito encounters an invalid password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito throws an invalid user password exception. |

### InvalidSmsRoleAccessPolicyException

- Kind: structure (error, client, HTTP 400)
- This exception is returned when the role provided for SMS configuration doesn't have permission to publish using Amazon SNS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the invalid SMS role access policy exception is thrown. |

### InvalidSmsRoleTrustRelationshipException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the trust relationship is not valid for the role provided for SMS configuration. This can happen if you don't trust `cognito-idp.amazonaws.com` or the external ID provided in the role does not match what is provided in the SMS configuration for the user pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the role trust relationship for the SMS message is not valid. |

### InvalidUserPoolConfigurationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the user pool configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the user pool configuration is not valid. |

### IssuedTokenTypeIdentifierType

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_TOKEN` |  |
| `ID_TOKEN` |  |

### IssuerConfigurationType

- Kind: structure
- Specifies the issuer configuration for a user pool. Contains settings that determine how tokens are issued and validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [IssuerType](shapes-1.md#issuertype) | no |  | The type of issuer configuration. Determines the token issuing behavior for the user pool.<br>ORIGINAL<br>The original issuer configuration for user pools. The issuer URL is hosted in the user pool’s region and provides OIDC endpoints specific to that region.<br>Original issuers have the format of `https://cognito-idp.[region].amazonaws.com/[userPoolId]`<br>UPDATED<br>Recommended for all user pools, including for multi-Region replication. Updated issuers host the same JWKS content in multiple regions, resulting in improved resilience and efficiency.<br>Updated issuers have the format of `https://issuer-cognito-idp.[region].amazonaws.com/[userPoolId]`, where region is the primary Amazon Web Services Region of your user pool. |

### IssuerType

- Kind: enum

| Value | Description |
|---|---|
| `ORIGINAL` |  |
| `UPDATED` |  |

### KeyConfigurationType

- Kind: structure
- Specifies the key configuration for a user pool. Contains settings for encryption keys used to secure user pool data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyType` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | no |  | The type of encryption key used for the user pool.<br>AWS_OWNED_KEY<br>A key owned by Amazon Web Services in Key Management Service.<br>CUSTOMER_MANAGED_KEY<br>A key managed by the customer in Key Management Service. You must use a multi-region key to enable multi-region replication for a user pool. |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the KMS key used for encryption. If not specified, Amazon Web Services managed keys are used. |

### LambdaConfigType

- Kind: structure
- A collection of user pool Lambda triggers. Amazon Cognito invokes triggers at several possible stages of user pool operations. Triggers can modify the outcome of the operations that invoked them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PreSignUp` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a [pre sign-up Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-sign-up.html) in a user pool. This trigger evaluates new users and can bypass confirmation, [link a federated user profile](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation-consolidate-users.html), or block sign-up requests. |
| `CustomMessage` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | A custom message Lambda trigger. This trigger is an opportunity to customize all SMS and email messages from your user pool. When a custom message trigger is active, your user pool routes all messages to a Lambda function that returns a runtime-customized message subject and body for your user pool to deliver to a user. |
| `PostConfirmation` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a [post confirmation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-post-confirmation.html) in a user pool. This trigger can take custom actions after a user confirms their user account and their email address or phone number. |
| `PreAuthentication` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a [pre authentication trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-authentication.html) in a user pool. This trigger can evaluate and modify user sign-in events. |
| `PostAuthentication` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a [post authentication Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-post-authentication.html) in a user pool. This trigger can take custom actions after a user signs in. |
| `DefineAuthChallenge` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a define auth challenge Lambda trigger, one of three triggers in the sequence of the [custom authentication challenge triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html). |
| `CreateAuthChallenge` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a create auth challenge Lambda trigger, one of three triggers in the sequence of the [custom authentication challenge triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html). |
| `VerifyAuthChallengeResponse` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a verify auth challenge Lambda trigger, one of three triggers in the sequence of the [custom authentication challenge triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html). |
| `PreTokenGeneration` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The legacy configuration of a [pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html) in a user pool.<br>Set this parameter for legacy purposes. If you also set an ARN in `PreTokenGenerationConfig`, its value must be identical to `PreTokenGeneration`. For new instances of pre token generation triggers, set the `LambdaArn` of `PreTokenGenerationConfig`. |
| `UserMigration` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The configuration of a [migrate user Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.html) in a user pool. This trigger can create user profiles when users sign in or attempt to reset their password with credentials that don't exist yet. |
| `PreTokenGenerationConfig` | [PreTokenGenerationVersionConfigType](shapes-2.md#pretokengenerationversionconfigtype) | no |  | The detailed configuration of a [pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html) in a user pool. If you also set an ARN in `PreTokenGeneration`, its value must be identical to `PreTokenGenerationConfig`. |
| `CustomSMSSender` | [CustomSMSLambdaVersionConfigType](shapes-1.md#customsmslambdaversionconfigtype) | no |  | The configuration of a custom SMS sender Lambda trigger. This trigger routes all SMS notifications from a user pool to a Lambda function that delivers the message using custom logic. |
| `CustomEmailSender` | [CustomEmailLambdaVersionConfigType](shapes-1.md#customemaillambdaversionconfigtype) | no |  | The configuration of a custom email sender Lambda trigger. This trigger routes all email notifications from a user pool to a Lambda function that delivers the message using custom logic. |
| `KMSKeyID` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The ARN of an [KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#master_keys). Amazon Cognito uses the key to encrypt codes and temporary passwords sent to custom sender Lambda triggers. |
| `InboundFederation` | [InboundFederationLambdaType](shapes-1.md#inboundfederationlambdatype) | no |  | The configuration of an inbound federation Lambda trigger. This trigger can transform federated user attributes during the authentication with external identity providers. |

### LimitClass

- Kind: enum

| Value | Description |
|---|---|
| `API_CATEGORY` |  |

### LimitDefinitionType

- Kind: structure
- The class and attributes that identify a specific limit at the account level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitClass` | [LimitClass](shapes-1.md#limitclass) | yes |  | The class of the limit. For API rate limits, this is `API_CATEGORY`. |
| `Attributes` | map<string, string> | yes |  | The attributes that identify the specific limit. For API rate limits, specify the `Category` key with a value like `UserAuthentication`, `UserFederation`, or `UserCreation`. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a user exceeds the limit for a requested Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito throws a limit exceeded exception. |

### LimitType

- Kind: structure
- The limit definition and current limit values for a provisioned limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitDefinition` | [LimitDefinitionType](shapes-1.md#limitdefinitiontype) | yes |  | The definition that identifies this limit, including the class and attributes. |
| `ProvisionedLimitValue` | integer | yes | model default `0` | The provisioned limit value, in requests per second (RPS). This is the rate that Amazon Cognito currently enforces for your account. |
| `FreeLimitValue` | integer | yes | model default `0` | The default (free) limit value, in requests per second (RPS). This is the rate included at no additional cost. |

### LogConfigurationType

- Kind: structure
- The configuration of user event logs to an external Amazon Web Services service like Amazon Data Firehose, Amazon S3, or Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogLevel` | [LogLevel](shapes-1.md#loglevel) | yes |  | The `errorlevel` selection of logs that a user pool sends for detailed activity logging. To send `userNotification` activity with [information about message delivery](https://docs.aws.amazon.com/cognito/latest/developerguide/exporting-quotas-and-usage.html), choose `ERROR` with `CloudWatchLogsConfiguration`. To send `userAuthEvents` activity with user logs from threat protection with the Plus feature plan, choose `INFO` with one of `CloudWatchLogsConfiguration`, `FirehoseConfiguration`, or `S3Configuration`. |
| `EventSource` | [EventSourceName](shapes-1.md#eventsourcename) | yes |  | The source of events that your user pool sends for logging. To send error-level logs about user notification activity, set to `userNotification`. To send info-level logs about threat-protection user activity in user pools with the Plus feature plan, set to `userAuthEvents`. |
| `CloudWatchLogsConfiguration` | [CloudWatchLogsConfigurationType](shapes-1.md#cloudwatchlogsconfigurationtype) | no |  | The CloudWatch log group destination of user pool detailed activity logs, or of user activity log export with threat protection. |
| `S3Configuration` | [S3ConfigurationType](shapes-2.md#s3configurationtype) | no |  | The Amazon S3 bucket destination of user activity log export with threat protection. To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html). |
| `FirehoseConfiguration` | [FirehoseConfigurationType](shapes-1.md#firehoseconfigurationtype) | no |  | The Amazon Data Firehose stream destination of user activity log export with threat protection. To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html). |

### LogDeliveryConfigurationType

- Kind: structure
- The logging parameters of a user pool, as returned in the response to a `GetLogDeliveryConfiguration` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you configured logging. |
| `LogConfigurations` | list<[LogConfigurationType](shapes-1.md#logconfigurationtype)> | yes | length 0..2 | A logging destination of a user pool. User pools can have multiple logging destinations for message-delivery and user-activity logs. |

### LogLevel

- Kind: enum

| Value | Description |
|---|---|
| `ERROR` |  |
| `INFO` |  |

### MFAMethodNotFoundException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when Amazon Cognito can't find a multi-factor authentication (MFA) method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when Amazon Cognito throws an MFA method not found exception. |

### MFAOptionType

- Kind: structure
- This data type is no longer supported. Applies only to SMS multi-factor authentication (MFA) configurations. Does not apply to time-based one-time password (TOTP) software token MFA configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryMedium` | [DeliveryMediumType](shapes-1.md#deliverymediumtype) | no |  | The delivery medium to send the MFA code. You can use this parameter to set only the `SMS` delivery medium value. |
| `AttributeName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r ]+$` | The attribute name of the MFA option type. The only valid value is `phone_number`. |

### ManagedLoginBrandingExistsException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when you attempt to apply a managed login branding style to an app client that already has an assigned style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ManagedLoginBrandingType

- Kind: structure
- A managed login branding style in a user pool. You can assign a style to multiple app clients, and a style can have no app clients.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagedLoginBrandingId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the managed login branding style. |
| `ManagedLoginBrandingName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | The friendly name of the branding style. Amazon Cognito returns this name in responses and displays it in the branding editor. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The user pool where the branding style is assigned. |
| `UseCognitoProvidedValues` | boolean | no | model default `false` | When true, applies the default branding style options. This option reverts to default style options that are managed by Amazon Cognito. You can modify them later in the branding editor.<br>When you specify `true` for this option, you must also omit values for `Settings` and `Assets` in the request. |
| `Settings` | document | no |  | A JSON file, encoded as a `Document` type, with the the settings that you want to apply to your style.<br>The following components are not currently implemented and reserved for future use:<br>- `signUp`<br>- `instructions`<br>- `sessionTimerDisplay`<br>- `languageSelector` (for localization, see [Managed login localization)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization) |
| `Assets` | list<[AssetType](shapes-1.md#assettype)> | no | length 0..40 | An array of image files that you want to apply to roles like backgrounds, logos, and icons. Each object must also indicate whether it is for dark mode, light mode, or browser-adaptive mode. |
| `CreationDate` | timestamp | no |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |

### MessageActionType

- Kind: enum

| Value | Description |
|---|---|
| `RESEND` |  |
| `SUPPRESS` |  |

### MessageTemplateType

- Kind: structure
- The message template structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMSMessage` | string | no | length 6..140; pattern `^(?s)` | The message template for SMS messages. |
| `EmailMessage` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | The message template for email messages. EmailMessage is allowed only if [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is DEVELOPER. |
| `EmailSubject` | string | no | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | The subject line for email messages. EmailSubject is allowed only if [EmailSendingAccount](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_EmailConfigurationType.html#CognitoUserPools-Type-EmailConfigurationType-EmailSendingAccount) is DEVELOPER. |

### NewDeviceMetadataType

- Kind: structure
- Information that your user pool responds with in `AuthenticationResult`when you configure it to remember devices and a user signs in with an unrecognized device. Amazon Cognito presents a new device key that you can use to set up [device authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) in a "Remember me on this device" authentication model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceKey` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The device key, an identifier used in generating the `DEVICE_PASSWORD_VERIFIER` for device SRP authentication. |
| `DeviceGroupKey` | string | no | length 0..131072 | The device group key, an identifier used in generating the `DEVICE_PASSWORD_VERIFIER` for device SRP authentication. |

### NotAuthorizedException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when a user isn't authorized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when the Amazon Cognito service returns a not authorized exception. |

### NotifyConfigurationType

- Kind: structure
- The configuration for Amazon SES email messages that threat protection sends to a user when your adaptive authentication automated response has a Notify action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | string | no | length 0..131072 | The email address that sends the email message. The address must be either individually verified with Amazon Simple Email Service, or from a domain that has been verified with Amazon SES. |
| `ReplyTo` | string | no | length 0..131072 | The reply-to email address of an email template. Can be an email address in the format `admin@example.com` or `Administrator <admin@example.com>`. |
| `SourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the identity that is associated with the sending authorization policy. This identity permits Amazon Cognito to send for the email address specified in the `From` parameter. |
| `BlockEmail` | [NotifyEmailType](shapes-1.md#notifyemailtype) | no |  | The template for the email message that your user pool sends when a detected risk event is blocked. |
| `NoActionEmail` | [NotifyEmailType](shapes-1.md#notifyemailtype) | no |  | The template for the email message that your user pool sends when no action is taken in response to a detected risk. |
| `MfaEmail` | [NotifyEmailType](shapes-1.md#notifyemailtype) | no |  | The template for the email message that your user pool sends when MFA is challenged in response to a detected risk. |

### NotifyEmailType

- Kind: structure
- The template for email messages that threat protection sends to a user when your threat protection automated response has a Notify action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | string | yes | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | The subject of the threat protection email notification. |
| `HtmlBody` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]+$` | The body of an email notification formatted in HTML. Choose an `HtmlBody` or a `TextBody` to send an HTML-formatted or plaintext message, respectively. |
| `TextBody` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]+$` | The body of an email notification formatted in plaintext. Choose an `HtmlBody` or a `TextBody` to send an HTML-formatted or plaintext message, respectively. |

### NumberAttributeConstraintsType

- Kind: structure
- The minimum and maximum values of an attribute that is of the number type, for example `custom:age`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinValue` | string | no | length 0..131072 | The minimum value of an attribute that is of the number data type. |
| `MaxValue` | string | no | length 0..131072 | The maximum length of a number attribute value. Must be a number less than or equal to `2^1023`, represented as a string with a length of 131072 characters or fewer. |

### OAuthFlowType

- Kind: enum

| Value | Description |
|---|---|
| `code` |  |
| `implicit` |  |
| `client_credentials` |  |

### OAuthTokenTypeType

- Kind: enum

| Value | Description |
|---|---|
| `Bearer` |  |
| `N_A` |  |

### OperationNotEnabledException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when an operation is not available in the current region or for the current user pool configuration. This can occur when attempting to perform operations that are not supported in secondary replica regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PasswordHashingAlgorithmType

- Kind: enum

| Value | Description |
|---|---|
| `BCRYPT` |  |
| `SCRYPT` |  |
| `ARGON2ID` |  |
| `PBKDF2_SHA256` |  |

### PasswordHistoryPolicyViolationException

- Kind: structure (error, client, HTTP 400)
- The message returned when a user's new password matches a previous password and doesn't comply with the password-history policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PasswordPolicyType

- Kind: structure
- The password policy settings for a user pool, including complexity, history, and length requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumLength` | integer | no | range 6..99 | The minimum length of the password in the policy that you have set. This value can't be less than 6. |
| `RequireUppercase` | boolean | no | model default `false` | The requirement in a password policy that users must include at least one uppercase letter in their password. |
| `RequireLowercase` | boolean | no | model default `false` | The requirement in a password policy that users must include at least one lowercase letter in their password. |
| `RequireNumbers` | boolean | no | model default `false` | The requirement in a password policy that users must include at least one number in their password. |
| `RequireSymbols` | boolean | no | model default `false` | The requirement in a password policy that users must include at least one symbol in their password. |
| `PasswordHistorySize` | integer | no | range 0..24 | The number of previous passwords that you want Amazon Cognito to restrict each user from reusing. Users can't set a password that matches any of `n` previous passwords, where `n` is the value of `PasswordHistorySize`. |
| `TemporaryPasswordValidityDays` | integer | no | range 0..365; model default `0` | The number of days a temporary password is valid in the password policy. If the user doesn't sign in during this time, an administrator must reset their password. Defaults to `7`. If you submit a value of `0`, Amazon Cognito treats it as a null value and sets `TemporaryPasswordValidityDays` to its default value.<br>Note:<br>When you set `TemporaryPasswordValidityDays` for a user pool, you can no longer set a value for the legacy `UnusedAccountValidityDays` parameter in that user pool. |

### PasswordResetRequiredException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when a password reset is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message returned when a password reset is required. |

### PreTokenGenerationLambdaVersionType

- Kind: enum

| Value | Description |
|---|---|
| `V1_0` |  |
| `V2_0` |  |
| `V3_0` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: the model description of the data type `MFAOptionType` says "This data type is no longer supported. Applies only to SMS multi-factor authentication (MFA) configurations. Does not apply to time-based one-time password (TOTP) software token MFA configurations.".

## Related

- [README](README.md)
