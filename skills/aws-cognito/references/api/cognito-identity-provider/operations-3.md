---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider operations (cognito-identity-provider) (part 3/4)

## Signature / Usage

Operations of `cognito-identity-provider` (sdkId `Cognito Identity Provider`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetLogDeliveryConfiguration`

- Given a user pool ID, returns the logging configuration. User pools can export message-delivery error and threat-protection activity logs to external Amazon Web Services services. For more information, see [Exporting user pool logs](https://docs.aws.amazon.com/cognito/latest/developerguide/exporting-quotas-and-usage.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetLogDeliveryConfiguration`
- CLI: `aws cognito-idp get-log-delivery-configuration`
- boto3: `get_log_delivery_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetLogDeliveryConfiguration`

Request (`GetLogDeliveryConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that has the logging configuration that you want to view. |

Response (`GetLogDeliveryConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LogDeliveryConfiguration` | [LogDeliveryConfigurationType](shapes-1.md#logdeliveryconfigurationtype) |  | The logging configuration of the requested user pool. Includes types of logs configured and their destinations. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetProvisionedLimit`

- Returns the current provisioned limit for a specific API category.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetProvisionedLimit`
- CLI: `aws cognito-idp get-provisioned-limit`
- boto3: `get_provisioned_limit` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetProvisionedLimit`

Request (`GetProvisionedLimitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitDefinition` | [LimitDefinitionType](shapes-1.md#limitdefinitiontype) | yes |  | The limit to retrieve. Specify the limit class and the attributes that identify the limit. |

Response (`GetProvisionedLimitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Limit` | [LimitType](shapes-1.md#limittype) |  | The provisioned and default limit values for the requested limit. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetProvisionedLimit`, lines 13535-13558 of the model file, verbatim): Example get a provisioned limit

```json
          {
            "title": "Example get a provisioned limit",
            "documentation": "The following example returns the provisioned limit for the UserAuthentication API category.",
            "input": {
              "LimitDefinition": {
                "LimitClass": "API_CATEGORY",
                "Attributes": {
                  "Category": "UserAuthentication"
                }
              }
            },
            "output": {
              "Limit": {
                "LimitDefinition": {
                  "LimitClass": "API_CATEGORY",
                  "Attributes": {
                    "Category": "UserAuthentication"
                  }
                },
                "ProvisionedLimitValue": 120,
                "FreeLimitValue": 120
              }
            }
          }
```

### `GetSigningCertificate`

- Given a user pool ID, returns the signing certificate for SAML 2.0 federation.<br>Issued certificates are valid for 10 years from the date of issue. Amazon Cognito issues and assigns a new signing certificate annually. This renewal process returns a new value in the response to `GetSigningCertificate`, but doesn't invalidate the original certificate.<br>For more information, see [Signing SAML requests](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-signing-encryption.html#cognito-user-pools-SAML-signing).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetSigningCertificate`
- CLI: `aws cognito-idp get-signing-certificate`
- boto3: `get_signing_certificate` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetSigningCertificate`

Request (`GetSigningCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to view the signing certificate. |

Response (`GetSigningCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | string | length 0..131072 | The x.509 certificate that signs SAML 2.0 authentication requests for your user pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `GetTokensFromRefreshToken`

- Given a refresh token, issues new ID, access, and optionally refresh tokens for the user who owns the submitted token. This operation issues a new refresh token and invalidates the original refresh token after an optional grace period when refresh token rotation is enabled. If refresh token rotation is disabled, issues new ID and access tokens only.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetTokensFromRefreshToken`
- CLI: `aws cognito-idp get-tokens-from-refresh-token`
- boto3: `get_tokens_from_refresh_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetTokensFromRefreshToken`

Request (`GetTokensFromRefreshTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RefreshToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid refresh token that can authorize the request for new tokens. When refresh token rotation is active in the requested app client, this token is invalidated after the request is complete and after an optional grace period. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The app client that issued the refresh token to the user who wants to request new tokens. |
| `ClientSecret` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | The client secret of the requested app client, if the client has a secret. |
| `DeviceKey` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | When you enable device remembering, Amazon Cognito issues a device key that you can use for device authentication that bypasses multi-factor authentication (MFA). To implement `GetTokensFromRefreshToken` in a user pool with device remembering, you must capture the device key from the initial authentication request. If your application doesn't provide the key of a registered device, Amazon Cognito issues a new one. You must provide the confirmed device key in this request if device remembering is enabled in your user pool.<br>For more information about device remembering, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`GetTokensFromRefreshTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationResult` | [AuthenticationResultType](shapes-1.md#authenticationresulttype) |  |  |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`RefreshTokenReuseException`](shapes-2.md#refreshtokenreuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetUICustomization`

- Given a user pool ID or app client, returns information about classic hosted UI branding that you applied, if any. Returns user-pool level branding information if no app client branding is applied, or if you don't specify an app client ID. Returns an empty object if you haven't applied hosted UI branding to either the client or the user pool. For more information, see [Hosted UI (classic) branding](https://docs.aws.amazon.com/cognito/latest/developerguide/hosted-ui-classic-branding.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUICustomization`
- CLI: `aws cognito-idp get-ui-customization`
- boto3: `get_ui_customization` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetUICustomization`

Request (`GetUICustomizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to query for branding settings. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to query for branding settings. |

Response (`GetUICustomizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UICustomization` | [UICustomizationType](shapes-2.md#uicustomizationtype) |  | Information about the classic hosted UI custom CSS and logo-image branding that you applied to the user pool or app client. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetUser`

- Gets user attributes and and MFA settings for the currently signed-in user.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUser`
- CLI: `aws cognito-idp get-user`
- boto3: `get_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetUser`

Request (`GetUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`GetUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Username` | string | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you requested. |
| `UserAttributes` | list<[AttributeType](shapes-1.md#attributetype)> |  | An array of name-value pairs representing user attributes.<br>Custom attributes are prepended with the `custom:` prefix. |
| `MFAOptions` | list<[MFAOptionType](shapes-1.md#mfaoptiontype)> |  | This response parameter is no longer supported. It provides information only about SMS MFA configurations. It doesn't provide information about time-based one-time password (TOTP) software token MFA configurations. To look up information about either type of MFA configuration, use UserMFASettingList instead. |
| `PreferredMfaSetting` | string | length 0..131072 | The user's preferred MFA. Users can prefer SMS message, email message, or TOTP MFA. |
| `UserMFASettingList` | list<string> |  | The MFA options that are activated for the user. The possible values in this list are `SMS_MFA`, `EMAIL_OTP`, and `SOFTWARE_TOKEN_MFA`. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetUserAttributeVerificationCode`

- Given an attribute name, sends a user attribute verification code for the specified attribute name to the currently signed-in user.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUserAttributeVerificationCode`
- CLI: `aws cognito-idp get-user-attribute-verification-code`
- boto3: `get_user_attribute_verification_code` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetUserAttributeVerificationCode`

Request (`GetUserAttributeVerificationCodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `AttributeName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r ]+$` | The name of the attribute that the user wants to verify, for example `email`. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`GetUserAttributeVerificationCodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeDeliveryDetails` | [CodeDeliveryDetailsType](shapes-1.md#codedeliverydetailstype) |  | Information about the delivery destination of the user attribute verification code. |

Errors: [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetUserAuthFactors`

- Lists the authentication options for the currently signed-in user. Returns the following:<br>- The user's multi-factor authentication (MFA) preferences.<br>- The user's options for choice-based authentication with the `USER_AUTH` flow.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUserAuthFactors`
- CLI: `aws cognito-idp get-user-auth-factors`
- boto3: `get_user_auth_factors` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetUserAuthFactorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`GetUserAuthFactorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Username` | string | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user who is eligible for the authentication factors in the response. |
| `PreferredMfaSetting` | string | length 0..131072 | The challenge method that Amazon Cognito returns to the user in response to sign-in requests. Users can prefer SMS message, email message, or TOTP MFA. |
| `UserMFASettingList` | list<string> |  | The MFA options that are activated for the user. The possible values in this list are `SMS_MFA`, `EMAIL_OTP`, and `SOFTWARE_TOKEN_MFA`. |
| `ConfiguredUserAuthFactors` | list<[AuthFactorType](shapes-1.md#authfactortype)> | length 0..8 | The authentication types that are available to the user with `USER_AUTH` sign-in, for example `["PASSWORD", "WEB_AUTHN"]`.<br>`PASSWORD` can only be used as a first authentication factor. `SOFTWARE_TOKEN` can only be used as an MFA factor. `EMAIL_OTP`, `SMS_OTP`, and `WEB_AUTHN` can be used as either a first authentication factor or an MFA factor. `WEB_AUTHN` is available as an MFA factor only when passkey MFA is enabled at the user pool level. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetUserPoolClientSessionConfiguration`

- Retrieves the session configuration for a user pool app client. If you have never called `SetUserPoolClientSessionConfiguration` for the app client, this operation returns the default SSO session maximum validity of `60` minutes.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUserPoolClientSessionConfiguration`
- CLI: `aws cognito-idp get-user-pool-client-session-configuration`
- boto3: `get_user_pool_client_session_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetUserPoolClientSessionConfiguration`
- Read-only

Request (`GetUserPoolClientSessionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where you want to retrieve the session configuration. |

Response (`GetUserPoolClientSessionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolId` | string | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that the session configuration applies to. |
| `SSOSession` | [ClientSSOSessionConfigType](shapes-1.md#clientssosessionconfigtype) |  | The SSO session settings for the app client. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetUserPoolClientSessionConfiguration`, lines 14105-14119 of the model file, verbatim): Example get the session configuration of an app client

```json
          {
            "title": "Example get the session configuration of an app client",
            "documentation": "The following example returns the per-client session configuration, showing an SSO session validity of 43200 minutes (30 days).",
            "input": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "ClientId": "1example23456789"
            },
            "output": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "ClientId": "1example23456789",
              "SSOSession": {
                "MaxValidityMinutes": 43200
              }
            }
          }
```

### `GetUserPoolMfaConfig`

- Given a user pool ID, returns configuration for sign-in with WebAuthn authenticators and for multi-factor authentication (MFA). This operation describes the following:<br>- The WebAuthn relying party (RP) ID and user-verification settings.<br>- The required, optional, or disabled state of MFA for all user pool users.<br>- The message templates for email and SMS MFA.<br>- The enabled or disabled state of time-based one-time password (TOTP) MFA.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUserPoolMfaConfig`
- CLI: `aws cognito-idp get-user-pool-mfa-config`
- boto3: `get_user_pool_mfa_config` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetUserPoolMfaConfig`

Request (`GetUserPoolMfaConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to query WebAuthn and MFA configuration. |

Response (`GetUserPoolMfaConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SmsMfaConfiguration` | [SmsMfaConfigType](shapes-2.md#smsmfaconfigtype) |  | Shows user pool configuration for SMS message MFA. Includes the message template and the SMS message sending configuration for Amazon SNS. |
| `SoftwareTokenMfaConfiguration` | [SoftwareTokenMfaConfigType](shapes-2.md#softwaretokenmfaconfigtype) |  | Shows user pool configuration for time-based one-time password (TOTP) MFA. Includes TOTP enabled or disabled state. |
| `EmailMfaConfiguration` | [EmailMfaConfigType](shapes-1.md#emailmfaconfigtype) |  | Shows configuration for user pool email message MFA and sign-in with one-time passwords (OTPs). Includes the subject and body of the email message template for sign-in and MFA messages. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `MfaConfiguration` | [UserPoolMfaType](shapes-2.md#userpoolmfatype) |  | Displays the state of multi-factor authentication (MFA) as on, off, or optional. When `ON`, all users must set up MFA before they can sign in. When `OPTIONAL`, your application must make a client-side determination of whether a user wants to register an MFA device. For user pools with adaptive authentication with threat protection, choose `OPTIONAL`.<br>When `MfaConfiguration` is `OPTIONAL`, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA factor. |
| `WebAuthnConfiguration` | [WebAuthnConfigurationType](shapes-2.md#webauthnconfigurationtype) |  | Shows user pool configuration for sign-in with passkey authenticators such as biometric devices and security keys. Includes relying-party configuration, user-verification requirements, and whether passkeys can satisfy MFA requirements. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetUserPoolSessionConfiguration`

- Retrieves the session tracking configuration for a user pool, including whether session tracking is enabled and the pool-wide maximum number of active token sessions for each user. If you have never called `SetUserPoolSessionConfiguration` for the user pool, this operation returns the default values: `UserSessionTracking` as `DISABLED` and a `MaxPerUser` value of `20`.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetUserPoolSessionConfiguration`
- CLI: `aws cognito-idp get-user-pool-session-configuration`
- boto3: `get_user_pool_session_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetUserPoolSessionConfiguration`
- Read-only

Request (`GetUserPoolSessionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to retrieve the session configuration. |

Response (`GetUserPoolSessionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolId` | string | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that the session configuration applies to. |
| `UserSessionTracking` | [UserSessionTrackingType](shapes-2.md#usersessiontrackingtype) |  | Indicates whether session tracking is enabled for the user pool. |
| `TokenSession` | [UserPoolTokenSessionConfigType](shapes-2.md#userpooltokensessionconfigtype) |  | The pool-wide token session settings for the user pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetUserPoolSessionConfiguration`, lines 14285-14298 of the model file, verbatim): Example get the session configuration of a user pool

```json
          {
            "title": "Example get the session configuration of a user pool",
            "documentation": "The following example returns the pool-level session configuration, showing that session tracking is enabled with a maximum of 20 concurrent token sessions per user.",
            "input": {
              "UserPoolId": "us-east-1_EXAMPLE"
            },
            "output": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "UserSessionTracking": "ENABLED",
              "TokenSession": {
                "MaxPerUser": 20
              }
            }
          }
```

### `GlobalSignOut`

- Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this operation when your user signs out of your app. This results in the following behavior.<br>- Amazon Cognito no longer accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more information, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Amazon Cognito returns an `Access Token has been revoked` error when your app attempts to authorize a user pools API request with a revoked access token that contains the scope `aws.cognito.signin.user.admin`.<br>- Amazon Cognito no longer accepts a signed-out user's ID token in a [GetId](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetId.html) request to an identity pool with `ServerSideTokenCheck` enabled for its user pool IdP configuration in [CognitoIdentityProvider](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_CognitoIdentityProvider.html).<br>- Amazon Cognito no longer accepts a signed-out user's refresh tokens in refresh requests.<br>Other requests might be valid until your user's token expires. This operation doesn't clear the [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) session cookie. To clear the session for a user who signed in with managed login or the classic hosted UI, direct their browser session to the [logout endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GlobalSignOut`
- CLI: `aws cognito-idp global-sign-out`
- boto3: `global_sign_out` (client `cognito-idp`)
- IAM actions: `cognito-idp:GlobalSignOut`

Request (`GlobalSignOutRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`GlobalSignOutResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception)

### `InitiateAuth`

- Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon Cognito might respond with an additional challenge or an `AuthenticationResult` that contains the outcome of a successful authentication. You can't sign in a user with a federated IdP with `InitiateAuth`. For more information, see [Authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html).<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.InitiateAuth`
- CLI: `aws cognito-idp initiate-auth`
- boto3: `initiate_auth` (client `cognito-idp`)
- IAM actions: `cognito-idp:InitiateAuth`

Request (`InitiateAuthRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthFlow` | [AuthFlowType](shapes-1.md#authflowtype) | yes |  | The authentication flow that you want to initiate. Each `AuthFlow` has linked `AuthParameters` that you must submit. The following are some example flows.<br>USER_AUTH<br>The entry point for [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice) with passwords, one-time passwords, and WebAuthn authenticators. Request a preferred authentication type or review available authentication types. From the offered authentication types, select one in a challenge response and then authenticate with that method in an additional challenge response. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>USER_SRP_AUTH<br>Username-password authentication with the Secure Remote Password (SRP) protocol. For more information, see [Use SRP password verification in custom authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow.html#Using-SRP-password-verification-in-custom-authentication-flow).<br>REFRESH_TOKEN_AUTH and REFRESH_TOKEN<br>Receive new ID and access tokens when you pass a `REFRESH_TOKEN` parameter with a valid refresh token as the value. For more information, see [Using the refresh token](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html).<br>CUSTOM_AUTH<br>Custom authentication with Lambda triggers. For more information, see [Custom authentication challenge Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html).<br>USER_PASSWORD_AUTH<br>Client-side username-password authentication with the password sent directly in the request. For more information about client-side and server-side authentication, see [SDK authorization models](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html).<br>`ADMIN_USER_PASSWORD_AUTH` is a flow type of `AdminInitiateAuth` and isn't valid for InitiateAuth. `ADMIN_NO_SRP_AUTH` is a legacy server-side username-password flow and isn't valid for InitiateAuth. |
| `AuthParameters` | map<string, string> | no | sensitive | The authentication parameters. These are inputs corresponding to the `AuthFlow` that you're invoking.<br>The following are some authentication flows and their parameters. Add a `SECRET_HASH` parameter if your app client has a client secret. Add `DEVICE_KEY` if you want to bypass multi-factor authentication with a remembered device.<br>USER_AUTH<br>- `USERNAME` (required)<br>- `PREFERRED_CHALLENGE`. If you don't provide a value for `PREFERRED_CHALLENGE`, Amazon Cognito responds with the `AvailableChallenges` parameter that specifies the available sign-in methods.<br>- `TARGET_ACR_VALUES`. An optional, space-separated list of the authentication context class reference (ACR) level URIs that you want the user to reach. List the levels in priority order, from highest to lowest. Amazon Cognito attempts the highest-priority level that the user can satisfy, and falls back through the list. Amazon Cognito ignores any value that it doesn't recognize. If none of the requested values are valid, Amazon Cognito returns an error.<br>Requesting step-up authentication with this parameter requires the Essentials or Plus feature plan. On a lower feature plan, InitiateAuth returns a FeatureUnavailableInTierException. `USERNAME` is required. When you provide an `ACCESS_TOKEN`, you must also provide `TARGET_ACR_VALUES`. Amazon Cognito returns an error if you provide an `ACCESS_TOKEN` without `TARGET_ACR_VALUES`. The `USERNAME` that you provide must match the user that the `ACCESS_TOKEN` was issued for.<br>For more information about step-up authentication and how Amazon Cognito handles multi-factor authentication requirements, see [Step-up authentication with ACR and AMR](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html) in the Amazon Cognito Developer Guide.<br>- `MAX_AGE`. An optional integer that sets the maximum number of seconds allowed since the user last authenticated. If the user's most recent authentication is older than this value, Amazon Cognito discards the authentication-methods credit from any access token that you provide and processes the request as a fresh authentication toward the target level. The access token itself remains valid.<br>USER_SRP_AUTH<br>- `USERNAME` (required)<br>- `SRP_A` (required)<br>USER_PASSWORD_AUTH<br>- `USERNAME` (required)<br>- `PASSWORD` (required)<br>REFRESH_TOKEN_AUTH/REFRESH_TOKEN<br>- `REFRESH_TOKEN`(required)<br>CUSTOM_AUTH<br>- `USERNAME` (required)<br>- `ChallengeName: SRP_A` (when doing SRP authentication before custom challenges)<br>- `SRP_A: (An SRP_A value)` (when doing SRP authentication before custom challenges)<br>For more information about `SECRET_HASH`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). For information about `DEVICE_KEY`, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>The `ClientMetadata` value is passed as input to the functions for only the following triggers:<br>- Pre signup<br>- Pre authentication<br>- User migration<br>This request also invokes the functions for the following triggers, but doesn't pass `ClientMetadata`:<br>- Post authentication<br>- Custom message<br>- Pre token generation<br>- Create auth challenge<br>- Define auth challenge<br>- Custom email sender<br>- Custom SMS sender<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that your user wants to sign in to. |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `Session` | string | no | length 20..4096; sensitive | The optional session ID from a `ConfirmSignUp` API request. You can sign in a user directly from the sign-up process with the `USER_AUTH` authentication flow. When you pass the session ID to `InitiateAuth`, Amazon Cognito assumes the SMS or email message one-time verification password from `ConfirmSignUp` as the primary authentication factor. You're not required to submit this code a second time. This option is only valid for users who have confirmed their sign-up and are signing in for the first time within the authentication flow session duration of the session ID. |

Response (`InitiateAuthResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChallengeName` | [ChallengeNameType](shapes-1.md#challengenametype) |  | The name of an additional authentication challenge that you must respond to.<br>Possible challenges include the following:<br>Note:<br>All of the following challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH` in the parameters. Include a `DEVICE_KEY` for device authentication.<br>- `WEB_AUTHN`: Respond to the challenge with the results of a successful authentication with a WebAuthn authenticator, or passkey, as `CREDENTIAL`. Examples of WebAuthn authenticators include biometric devices and security keys.<br>- `PASSWORD`: Respond with the user's password as `PASSWORD`.<br>- `PASSWORD_SRP`: Respond with the initial SRP secret as `SRP_A`.<br>- `SELECT_CHALLENGE`: Respond with a challenge selection as `ANSWER`. It must be one of the challenge types in the `AvailableChallenges` response parameter. Add the parameters of the selected challenge, for example `USERNAME` and `SMS_OTP`.<br>- `SMS_MFA`: Respond with the code that your user pool delivered in an SMS message, as `SMS_MFA_CODE`<br>- `EMAIL_MFA`: Respond with the code that your user pool delivered in an email message, as `EMAIL_MFA_CODE`<br>- `EMAIL_OTP`: Respond with the code that your user pool delivered in an email message, as `EMAIL_OTP_CODE` .<br>- `SMS_OTP`: Respond with the code that your user pool delivered in an SMS message, as `SMS_OTP_CODE`.<br>- `PASSWORD_VERIFIER`: Respond with the second stage of SRP secrets as `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP`.<br>- `CUSTOM_CHALLENGE`: This is returned if your custom authentication flow determines that the user should pass another challenge before tokens are issued. The parameters of the challenge are determined by your Lambda function and issued in the `ChallengeParameters` of a challenge response.<br>- `DEVICE_SRP_AUTH`: Respond with the initial parameters of device SRP authentication. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `DEVICE_PASSWORD_VERIFIER`: Respond with `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP` after client-side SRP calculations. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `NEW_PASSWORD_REQUIRED`: For users who are required to change their passwords after successful first login. Respond to this challenge with `NEW_PASSWORD` and any required attributes that Amazon Cognito returned in the `requiredAttributes` parameter. You can also set values for attributes that aren't required by your user pool and that your app client can write.<br>Amazon Cognito only returns this challenge for users who have temporary passwords. When you create passwordless users, you must provide values for all required attributes.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>- `MFA_SETUP`: For users who are required to setup an MFA factor before they can sign in. The MFA types activated for the user pool will be listed in the challenge parameters `MFAS_CAN_SETUP` value.<br>To set up time-based one-time password (TOTP) MFA, use the session returned in this challenge from `InitiateAuth` or `AdminInitiateAuth` as an input to `AssociateSoftwareToken`. Then, use the session returned by `VerifySoftwareToken` as an input to `RespondToAuthChallenge` or `AdminRespondToAuthChallenge` with challenge name `MFA_SETUP` to complete sign-in.<br>To set up SMS or email MFA, collect a `phone_number` or `email` attribute for the user. Then restart the authentication flow with an `InitiateAuth` or `AdminInitiateAuth` request. |
| `Session` | string | length 20..4096; sensitive | The session identifier that links a challenge response to the initial authentication request. If the user must pass another challenge, Amazon Cognito returns a session ID and challenge parameters. |
| `ChallengeParameters` | map<string, string> |  | The required parameters of the `ChallengeName` challenge.<br>All challenges require `USERNAME`. They also require `SECRET_HASH` if your app client has a client secret. |
| `AuthenticationResult` | [AuthenticationResultType](shapes-1.md#authenticationresulttype) |  | The result of a successful and complete authentication request. This result is only returned if the user doesn't need to pass another challenge. If they must pass another challenge before they get tokens, Amazon Cognito returns a challenge in `ChallengeName`, `ChallengeParameters`, and `Session` response parameters. |
| `AvailableChallenges` | list<[ChallengeNameType](shapes-1.md#challengenametype)> |  | This response parameter lists the available authentication challenges that users can select from in [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice). For example, they might be able to choose between passkey authentication, a one-time password from an SMS message, and a traditional password. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `InitiatePointInTimeRecovery`

- Initiates a point-in-time recovery of a user pool to a time in the past that you specify. This operation is the first step of a recovery and doesn't change your user pool data. Amazon Cognito pauses write operations in the user pool and generates a recovery preview, which might not be available immediately. The preview shows the number of entities that the recovery creates, updates, and deletes. To check the status of the recovery and review the preview, make a request. When the status is `PREVIEW_GENERATED`, apply the recovery with a request or discard it with a request. The time that it takes to generate the recovery preview doesn't depend on the size of your user pool.<br>Important:<br>Point-in-time recovery is a disaster recovery feature. Use it to recover from accidental or unauthorized changes that affect your user data, for example the deletion or corruption of many users. Don't use point-in-time recovery to remove users that were created recently or to revert changes to individual users. To delete or update individual users, use operations like and .<br>While a recovery is in progress, Amazon Cognito blocks operations that write to the user pool, for example user sign-up, user creation, and attribute updates. Sign-in and read operations continue to work, with the following exceptions:<br>- Users who must set a new password, set up MFA, or respond to a TOTP MFA challenge can't complete sign-in. Sign-in with the `NEW_PASSWORD_REQUIRED`, `MFA_SETUP`, and `SOFTWARE_TOKEN_MFA` challenges fails until the recovery ends.<br>- Federated users can sign in only if they have previously signed in to the user pool and their attributes from the external identity provider haven't changed.<br>- You can't create or start user import jobs. Start your import jobs after the recovery ends.<br>If you don't start or cancel the recovery within 24 hours after you initiate it, the recovery preview expires. Amazon Cognito then resumes write operations and doesn't change your user pool data. The 24-hour period includes the time that Amazon Cognito takes to generate the recovery preview.<br>A point-in-time recovery restores user data, including user profiles and attributes, group memberships, passwords, MFA settings, and passkeys. It doesn't restore user pool configuration, for example app clients, the attribute schema, encryption settings, or multi-Region replication settings. Users who changed their password after the recovery point keep their current password.<br>The following requirements and limits apply to point-in-time recovery:<br>- Your user pool must be on the Essentials or Plus [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html). With the Essentials feature plan, you can recover your user pool to a point in time up to 1 day in the past. With the Plus feature plan, you can recover up to 14 days in the past. Your user pool must have been on the required feature plan at the recovery point. For example, to recover to a point in time 14 days ago, your user pool must have been on the Plus feature plan for the past 14 days.<br>- The recovery point must be at least 15 minutes in the past and can't be earlier than the creation time of the user pool.<br>- A user pool can have only one active recovery at a time.<br>- An Amazon Web Services account can have up to five active recoveries at a time across all of its user pools. An organization in Amazon Web Services Organizations can have up to ten active recoveries at a time across all of its accounts.<br>- You can complete one recovery of a user pool in a 24-hour period.<br>- You can create up to three recovery previews of a user pool, ten recovery previews in an Amazon Web Services account, and 15 recovery previews in an organization in Amazon Web Services Organizations in a 24-hour period. You can create up to ten recovery previews of a user pool in a 30-day period.<br>- You can't initiate a recovery while a user import job is in progress in your user pool. Wait for the import job to complete, or stop it with a request, and then initiate the recovery.<br>- In a user pool with multi-Region replication, you can initiate a recovery only in the primary Amazon Web Services Region, and only after replication is complete.<br>- If your user pool uses a customer managed key in KMS for encryption, the key must remain enabled and accessible to Amazon Cognito for the duration of the recovery.<br>- Some user pools don't support point-in-time recovery, for example some older user pools and user pools that contain user data with characters or formats that point-in-time recovery doesn't support. If your user pool doesn't support it, Amazon Cognito returns an error when you initiate a recovery. To get help with this limitation, contact Amazon Web Services Support.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.InitiatePointInTimeRecovery`
- CLI: `aws cognito-idp initiate-point-in-time-recovery`
- boto3: `initiate_point_in_time_recovery` (client `cognito-idp`)
- IAM actions: `cognito-idp:InitiatePointInTimeRecovery`

Request (`InitiatePointInTimeRecoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to recover. |
| `RestoreTimestamp` | timestamp | yes |  | The point in time that you want to recover your user pool to. Amazon Cognito reverts changes to user data that occurred after this time. The recovery point must be at least 15 minutes in the past and within the recovery period of your user pool feature plan: up to 1 day in the past with the Essentials feature plan, or up to 14 days in the past with the Plus feature plan. |

Response (`InitiatePointInTimeRecoveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Restoration` | [RestorationType](shapes-2.md#restorationtype) |  | The details of the recovery that you initiated. Includes the recovery ID that you can use in later requests to describe, start, or cancel the recovery. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListCIMDPolicies`

- Lists the Client ID Metadata Document (CIMD) policies in a user pool.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListCIMDPolicies`
- CLI: `aws cognito-idp list-cimd-policies`
- boto3: `list_cimd_policies` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListCIMDPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CIMDPolicies`, pageSize `MaxResults`

Request (`ListCIMDPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool whose CIMD policies you want to list. |
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of CIMD policies that you want Amazon Cognito to return in the response. |

Response (`ListCIMDPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |
| `CIMDPolicies` | list<[CIMDPolicySummaryType](shapes-1.md#cimdpolicysummarytype)> |  | A summary of each CIMD policy in the user pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListClientMetadataURLs`

- Lists the client ID metadata document URLs that Amazon Cognito has received for a Client ID Metadata Document (CIMD) policy, with the cache state of each URL.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListClientMetadataURLs`
- CLI: `aws cognito-idp list-client-metadata-urls`
- boto3: `list_client_metadata_urls` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListClientMetadataURLs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClientMetadataURLs`, pageSize `MaxResults`

Request (`ListClientMetadataURLsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the CIMD policy. |
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy whose client metadata document URLs you want to list. |
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of URLs that you want Amazon Cognito to return in the response. |

Response (`ListClientMetadataURLsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |
| `ClientMetadataURLs` | list<[ClientMetadataURLType](shapes-1.md#clientmetadataurltype)> | length 0..60 | The client metadata document URLs for the CIMD policy, with the cache state of each URL. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDevices`

- Lists the devices that Amazon Cognito has registered to the currently signed-in user. For more information about device authentication, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListDevices`
- CLI: `aws cognito-idp list-devices`
- boto3: `list_devices` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListDevices`

Request (`ListDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `Limit` | integer | no | range 0..60 | The maximum number of devices that you want Amazon Cognito to return in the response. |
| `PaginationToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListDevicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Devices` | list<[DeviceType](shapes-1.md#devicetype)> |  | An array of devices and their details. Each entry that's returned includes device information, last-accessed and created dates, and the device key. |
| `PaginationToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `ListGroups`

- Given a user pool ID, returns user pool groups and their details.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListGroups`
- CLI: `aws cognito-idp list-groups`
- boto3: `list_groups` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Groups`, pageSize `Limit`

Request (`ListGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list user groups. |
| `Limit` | integer | no | range 0..60 | The maximum number of groups that you want Amazon Cognito to return in the response. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Groups` | list<[GroupType](shapes-1.md#grouptype)> |  | An array of groups and their details. Each entry that's returned includes description, precedence, and IAM role values. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListIdentityProviders`

- Given a user pool ID, returns information about configured identity providers (IdPs). For more information about IdPs, see [Third-party IdP sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListIdentityProviders`
- CLI: `aws cognito-idp list-identity-providers`
- boto3: `list_identity_providers` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListIdentityProviders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Providers`, pageSize `MaxResults`

Request (`ListIdentityProvidersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list IdPs. |
| `MaxResults` | integer | no | range 0..60 | The maximum number of IdPs that you want Amazon Cognito to return in the response. |
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListIdentityProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Providers` | list<[ProviderDescription](shapes-2.md#providerdescription)> | length 0..50 | An array of the IdPs in your user pool. For each, the response includes identifiers, the IdP name and type, and trust-relationship details like the issuer URL. |
| `NextToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListPointInTimeRecoveries`

- Lists the point-in-time recoveries of a user pool, including the active recovery and past recoveries. The response lists the most recent recoveries first and doesn't include recovery previews. To get the recovery preview of a recovery, make a request.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListPointInTimeRecoveries`
- CLI: `aws cognito-idp list-point-in-time-recoveries`
- boto3: `list_point_in_time_recoveries` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListPointInTimeRecoveries`

Request (`ListPointInTimeRecoveriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list point-in-time recoveries. |
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of recoveries that you want Amazon Cognito to return in the response. Valid values are 1 through 60. The default value is 60. |

Response (`ListPointInTimeRecoveriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Restorations` | list<[RestorationDescriptionType](shapes-2.md#restorationdescriptiontype)> |  | A summary of each requested recovery, including its ID, status, and the point in time that it restores the user pool to. |
| `NextToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListResourceServers`

- Given a user pool ID, returns all resource servers and their details. For more information about resource servers, see [Access control with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListResourceServers`
- CLI: `aws cognito-idp list-resource-servers`
- boto3: `list_resource_servers` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListResourceServers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceServers`, pageSize `MaxResults`

Request (`ListResourceServersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list resource servers. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of resource servers that you want Amazon Cognito to return in the response. |
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListResourceServersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceServers` | list<[ResourceServerType](shapes-2.md#resourceservertype)> |  | An array of resource servers and the details of their configuration. For each, the response includes names, identifiers, and custom scopes. |
| `NextToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTagsForResource`

- Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see [Tagging resources](https://docs.aws.amazon.com/cognito/latest/developerguide/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListTagsForResource`
- CLI: `aws cognito-idp list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) of the user pool that the tags are assigned to. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> |  | The tags that are assigned to the user pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTerms`

- Returns details about all terms documents for the requested user pool.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListTerms`
- CLI: `aws cognito-idp list-terms`
- boto3: `list_terms` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListTerms`

Request (`ListTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list terms documents. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of terms documents that you want Amazon Cognito to return in the response. |
| `NextToken` | string | no | length 0..131072 | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Terms` | list<[TermsDescriptionType](shapes-2.md#termsdescriptiontype)> |  | A summary of the requested terms documents. Includes unique identifiers for later changes to the terms documents. |
| `NextToken` | string | length 0..131072 | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListUserImportJobs`

- Given a user pool ID, returns user import jobs and their details. Import jobs are retained in user pool configuration so that you can stage, stop, start, review, and delete them. For more information about user import, see [Importing users from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUserImportJobs`
- CLI: `aws cognito-idp list-user-import-jobs`
- boto3: `list_user_import_jobs` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUserImportJobs`

Request (`ListUserImportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list import jobs. |
| `MaxResults` | integer | yes | range 1..60 | The maximum number of import jobs that you want Amazon Cognito to return in the response. |
| `PaginationToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListUserImportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserImportJobs` | list<[UserImportJobType](shapes-2.md#userimportjobtype)> | length 1..50 | An array of user import jobs from the requested user pool. For each, the response includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload. |
| `PaginationToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListUserPoolClientSecrets`

- Lists all client secrets associated with a user pool app client. Returns metadata about the secrets. The response does not include pagination tokens as there are only 2 secrets at any given time and we return both with every ListUserPoolClientSecrets call. For security reasons, the response never reveals the actual secret value in ClientSecretValue.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUserPoolClientSecrets`
- CLI: `aws cognito-idp list-user-pool-client-secrets`
- boto3: `list_user_pool_client_secrets` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUserPoolClientSecrets`

Request (`ListUserPoolClientSecretsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client whose secrets you want to list. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListUserPoolClientSecretsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientSecrets` | list<[ClientSecretDescriptorType](shapes-1.md#clientsecretdescriptortype)> |  | A list of client secret descriptors containing the identifier and creation date for each secret. For security reasons, the response never reveals the actual secret value in ClientSecretValue. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListUserPoolClients`

- Given a user pool ID, lists app clients. App clients are sets of rules for the access that you want a user pool to grant to one application. For more information, see [App clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUserPoolClients`
- CLI: `aws cognito-idp list-user-pool-clients`
- boto3: `list_user_pool_clients` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUserPoolClients`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `UserPoolClients`, pageSize `MaxResults`

Request (`ListUserPoolClientsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to list user pool clients. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of app clients that you want Amazon Cognito to return in the response. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `ClientType` | [ClientTypeType](shapes-1.md#clienttypetype) | no |  | Returns only app clients of this type. For dynamic client registration (`DCR`) and other app clients, the following values are valid.<br>REGULAR<br>An app client not created through dynamic client registration.<br>DCR<br>An app client created through dynamic client registration.<br>If you omit `ClientType`, the response includes app clients of all types. When you set this filter, a page of results can contain fewer app clients than `MaxResults`, or none, while the response still includes a `NextToken`. Continue to request pages until the response has no `NextToken`. The app clients in the response don't include their type. To get the type of an app client, call `DescribeUserPoolClient`. |

Response (`ListUserPoolClientsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolClients` | list<[UserPoolClientDescription](shapes-2.md#userpoolclientdescription)> |  | An array of app clients and their details. Includes app client ID and name. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListUserPoolReplicas`

- Lists all replicas for a user pool, including both primary and secondary replicas. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUserPoolReplicas`
- CLI: `aws cognito-idp list-user-pool-replicas`
- boto3: `list_user_pool_replicas` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUserPoolReplicas`

Request (`ListUserPoolReplicasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool for which to list replicas. |
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | A pagination token for retrieving the next page of results. If this parameter is omitted, the operation returns the first page of results. |

Response (`ListUserPoolReplicasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolReplicas` | list<[UserPoolReplicaType](shapes-2.md#userpoolreplicatype)> |  | A list of user pool replicas, including information about their status, role, and Region. |
| `NextToken` | string | length 1..; pattern `^[\S]+$` | A pagination token for retrieving the next page of results. If this value is null, there are no more results to retrieve. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListUserPoolReplicas`, lines 16815-16837 of the model file, verbatim): Example list the replicas of a user pool

```json
          {
            "title": "Example list the replicas of a user pool",
            "documentation": "The following example lists the replicas of a user pool that has a replica in the ap-south-1 Region.",
            "input": {
              "UserPoolId": "eu-north-1_abcd12345"
            },
            "output": {
              "UserPoolReplicas": [
                {
                  "RegionName": "ap-south-1",
                  "Status": "CREATING",
                  "Role": "SECONDARY",
                  "UserPoolArn": "arn:aws:cognito-idp:ap-south-1:123456789012:userpool/eu-north-1_abcd12345"
                },
                {
                  "RegionName": "eu-north-1",
                  "Status": "ACTIVE",
                  "Role": "PRIMARY",
                  "UserPoolArn": "arn:aws:cognito-idp:eu-north-1:123456789012:userpool/eu-north-1_abcd12345"
                }
              ]
            }
          }
```

### `ListUserPools`

- Lists user pools and their details in the current Amazon Web Services account.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUserPools`
- CLI: `aws cognito-idp list-user-pools`
- boto3: `list_user_pools` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUserPools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `UserPools`, pageSize `MaxResults`

Request (`ListUserPoolsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `MaxResults` | integer | yes | range 1..60 | The maximum number of user pools that you want Amazon Cognito to return in the response. |

Response (`ListUserPoolsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPools` | list<[UserPoolDescriptionType](shapes-2.md#userpooldescriptiontype)> |  | An array of user pools and their configuration details. |
| `NextToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListUserSessions`

- Lists the active sessions for the currently signed-in user. Amazon Cognito authorizes this operation with the user's access token and returns all of the user's active sessions across every app client in the user pool, including both token sessions and SSO sessions. The `IsCurrentSession` field identifies the session that the calling access token belongs to. The results are eventually consistent, and new sessions are typically included within a few seconds.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUserSessions`
- CLI: `aws cognito-idp list-user-sessions`
- boto3: `list_user_sessions` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUserSessions`
- Read-only

Request (`ListUserSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the user whose sessions you want to list. Amazon Cognito derives the user pool and username from this token. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | A pagination token that Amazon Cognito returned in a previous response. Use this value to retrieve the next page of results if a `NextToken` was included in a prior response. |

Response (`ListUserSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Sessions` | list<[SessionDescriptionType](shapes-2.md#sessiondescriptiontype)> | length 0..125 | A list of the user's active sessions. Each element describes one token session or SSO session. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

Example from the model (`smithy.api#examples` of `ListUserSessions`, lines 17016-17054 of the model file, verbatim): Example list a user's own active sessions

```json
          {
            "title": "Example list a user's own active sessions",
            "documentation": "The following example lists the active sessions for the user who owns the provided access token. The IsCurrentSession field identifies the session that the access token belongs to.",
            "input": {
              "AccessToken": "eyJra456defEXAMPLE"
            },
            "output": {
              "Sessions": [
                {
                  "SessionId": "tknb8c4d0e6f2g8h4j0k6m2n8p4q",
                  "SessionType": "TOKEN",
                  "ClientId": "1example23456789",
                  "CreateDate": 1792454400.117,
                  "LastActiveDate": 1792540800.234,
                  "DeviceType": "Chrome 125 / macOS 15.0",
                  "LastIPAddress": "192.0.2.42",
                  "LastLocation": {
                    "City": "Seattle",
                    "Country": "United States"
                  },
                  "IsCurrentSession": true
                },
                {
                  "SessionId": "tknm5k9p2q7r4s8t1v6w3x0y5z2b",
                  "SessionType": "TOKEN",
                  "ClientId": "1example23456789",
                  "CreateDate": 1792195200.351,
                  "LastActiveDate": 1792281600.468,
                  "DeviceType": "Chrome 125 / Windows 11",
                  "LastIPAddress": "198.51.100.17",
                  "LastLocation": {
                    "City": "Portland",
                    "Country": "United States"
                  },
                  "IsCurrentSession": false
                }
              ]
            }
          }
```

### `ListUsers`

- Given a user pool ID, returns a list of users and their basic details in a user pool.<br>This operation is eventually consistent. You might experience a delay before results are up-to-date. To validate the existence or configuration of an individual user, use `AdminGetUser`.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUsers`
- CLI: `aws cognito-idp list-users`
- boto3: `list_users` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUsers`
- Paginated: inputToken `PaginationToken`, outputToken `PaginationToken`, items `Users`, pageSize `Limit`

Request (`ListUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to display or search for users. |
| `AttributesToGet` | list<string> | no |  | A JSON array of user attribute names, for example `given_name`, that you want Amazon Cognito to include in the response for each user. When you don't provide an `AttributesToGet` parameter, Amazon Cognito returns all attributes for each user.<br>Use `AttributesToGet` with required attributes in your user pool, or in conjunction with `Filter`. Amazon Cognito returns an error if not all users in the results have set a value for the attribute you request. Attributes that you can't filter on, including custom attributes, must have a value set in every user profile before an `AttributesToGet` parameter returns results. |
| `Limit` | integer | no | range 0..60 | The maximum number of users that you want Amazon Cognito to return in the response. In some SDK contexts, this operation might return fewer items than you specify in the `Limit` parameter without having reached the end of the full list. If the response contains a `PaginationToken`, then there are more results. |
| `PaginationToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `Filter` | string | no | length 0..256 | A filter string of the form `"AttributeName Filter-Type "AttributeValue"`. Quotation marks within the filter string must be escaped using the backslash (`\`) character. For example, `"family_name = \"Reddy\""`.<br>- AttributeName: The name of the attribute to search for. You can only search for one attribute at a time.<br>- Filter-Type: For an exact match, use `=`, for example, "`given_name = \"Jon\"`". For a prefix ("starts with") match, use `^=`, for example, "`given_name ^= \"Jon\"`".<br>- AttributeValue: The attribute value that must be matched for each user.<br>If the filter string is empty, `ListUsers` returns all users in the user pool.<br>You can only search for the following standard attributes:<br>- `username` (case-sensitive)<br>- `email`<br>- `phone_number`<br>- `name`<br>- `given_name`<br>- `family_name`<br>- `preferred_username`<br>- `cognito:user_status` (called Status in the Console) (case-insensitive)<br>- `status (called Enabled in the Console) (case-sensitive)`<br>- `sub`<br>Custom attributes aren't searchable.<br>Note:<br>You can also list users with a client-side filter. The server-side filter matches no more than one attribute. For an advanced search, use a client-side filter with the `--query` parameter of the `list-users` action in the CLI. When you use a client-side filter, ListUsers returns a paginated list of zero or more users. You can receive multiple pages in a row with zero results. Repeat the query with each pagination token that is returned until you receive a null pagination token value, and then review the combined result.<br>For more information about server-side and client-side filtering, see [FilteringCLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html) in the [Command Line Interface User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html).<br>For more information, see [Searching for Users Using the ListUsers API](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-manage-user-accounts.html#cognito-user-pools-searching-for-users-using-listusers-api) and [Examples of Using the ListUsers API](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-manage-user-accounts.html#cognito-user-pools-searching-for-users-listusers-api-examples) in the Amazon Cognito Developer Guide. |

Response (`ListUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[UserType](shapes-2.md#usertype)> |  | An array of user pool users who match your query, and their attributes. Between different requests, you might observe variations in the sequence that users in this response object are sorted into. The sort order of users isn't guaranteed to follow a single pattern, but the paginated list from a single chain of requests won't return duplicates. |
| `PaginationToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListUsers`, lines 17132-17201 of the model file, verbatim): A ListUsers request for the next 3 users whose email address starts with "testuser."

```json
          {
            "title": "A ListUsers request for the next 3 users whose email address starts with \"testuser.\"",
            "documentation": "This request submits a value for all possible parameters for ListUsers. By iterating the PaginationToken, you can page through and collect all users in a user pool.",
            "input": {
              "AttributesToGet": [
                "email",
                "sub"
              ],
              "Filter": "\"email\"^=\"testuser\"",
              "Limit": 3,
              "PaginationToken": "abcd1234EXAMPLE",
              "UserPoolId": "us-east-1_EXAMPLE"
            },
            "output": {
              "PaginationToken": "efgh5678EXAMPLE",
              "Users": [
                {
                  "Attributes": [
                    {
                      "Name": "sub",
                      "Value": "eaad0219-2117-439f-8d46-4db20e59268f"
                    },
                    {
                      "Name": "email",
                      "Value": "testuser@example.com"
                    }
                  ],
                  "Enabled": true,
                  "UserCreateDate": 1682955829.578,
                  "UserLastModifiedDate": 1689030181.63,
                  "UserStatus": "CONFIRMED",
                  "Username": "testuser"
                },
                {
                  "Attributes": [
                    {
                      "Name": "sub",
                      "Value": "3b994cfd-0b07-4581-be46-3c82f9a70c90"
                    },
                    {
                      "Name": "email",
                      "Value": "testuser2@example.com"
                    }
                  ],
                  "Enabled": true,
                  "UserCreateDate": 1684427979.201,
                  "UserLastModifiedDate": 1684427979.201,
                  "UserStatus": "UNCONFIRMED",
                  "Username": "testuser2"
                },
                {
                  "Attributes": [
                    {
                      "Name": "sub",
                      "Value": "5929e0d1-4c34-42d1-9b79-a5ecacfe66f7"
                    },
                    {
                      "Name": "email",
                      "Value": "testuser3@example.com"
                    }
                  ],
                  "Enabled": true,
                  "UserCreateDate": 1684427823.641,
                  "UserLastModifiedDate": 1684427823.641,
                  "UserStatus": "UNCONFIRMED",
                  "Username": "testuser3@example.com"
                }
              ]
            }
          }
```

### `ListUsersInGroup`

- Given a user pool ID and a group name, returns a list of users in the group. For more information about user pool groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListUsersInGroup`
- CLI: `aws cognito-idp list-users-in-group`
- boto3: `list_users_in_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:ListUsersInGroup`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Users`, pageSize `Limit`

Request (`ListUsersInGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to view the membership of the requested group. |
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group that you want to query for user membership. |
| `Limit` | integer | no | range 0..60 | The maximum number of groups that you want Amazon Cognito to return in the response. In some SDK contexts, this operation might return fewer items than you specify in the `Limit` parameter without having reached the end of the full list. If the response contains a `PaginationToken`, then there are more results. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`ListUsersInGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[UserType](shapes-2.md#usertype)> |  | An array of users who are members in the group, and their attributes. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListWebAuthnCredentials`

- Generates a list of the currently signed-in user's registered passkey, or WebAuthn, credentials.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ListWebAuthnCredentials`
- CLI: `aws cognito-idp list-web-authn-credentials`
- boto3: `list_web_authn_credentials` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListWebAuthnCredentialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |
| `MaxResults` | integer | no | range 0..20 | The maximum number of the user's passkey credentials that you want to return. |

Response (`ListWebAuthnCredentialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | list<[WebAuthnCredentialDescription](shapes-2.md#webauthncredentialdescription)> |  | A list of registered passkeys for a user. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ResendConfirmationCode`

- Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito sends confirmation codes to the user attribute in the `AutoVerifiedAttributes` property of your user pool. When you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API operation.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ResendConfirmationCode`
- CLI: `aws cognito-idp resend-confirmation-code`
- boto3: `resend_confirmation_code` (client `cognito-idp`)
- IAM actions: `cognito-idp:ResendConfirmationCode`

Request (`ResendConfirmationCodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the user pool app client where the user signed up. |
| `SecretHash` | string | no | length 1..128; pattern `^[\w+=/]+$`; sensitive | A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and username plus the client ID in the message. For more information about `SecretHash`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`ResendConfirmationCodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeDeliveryDetails` | [CodeDeliveryDetailsType](shapes-1.md#codedeliverydetailstype) |  | Information about the phone number or email address that Amazon Cognito sent the confirmation code to. |

Errors: [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `RespondToAuthChallenge`

- Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device authentication that bypasses MFA, or for a custom authentication challenge. A `RespondToAuthChallenge` API request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a response to an authentication challenge vary with the type of challenge.<br>For more information about custom authentication challenges, see [Custom authentication challenge Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html).<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.RespondToAuthChallenge`
- CLI: `aws cognito-idp respond-to-auth-challenge`
- boto3: `respond_to_auth_challenge` (client `cognito-idp`)
- IAM actions: `cognito-idp:RespondToAuthChallenge`

Request (`RespondToAuthChallengeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where the user is signing in. |
| `ChallengeName` | [ChallengeNameType](shapes-1.md#challengenametype) | yes |  | The name of the challenge that you are responding to.<br>Note:<br>You can't respond to an `ADMIN_NO_SRP_AUTH` challenge with this operation.<br>Possible challenges include the following:<br>Note:<br>All of the following challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH` in the parameters. Include a `DEVICE_KEY` for device authentication.<br>- `WEB_AUTHN`: Respond to the challenge with the results of a successful authentication with a WebAuthn authenticator, or passkey, as `CREDENTIAL`. Examples of WebAuthn authenticators include biometric devices and security keys.<br>- `PASSWORD`: Respond with the user's password as `PASSWORD`.<br>- `PASSWORD_SRP`: Respond with the initial SRP secret as `SRP_A`.<br>- `SELECT_CHALLENGE`: Respond with a challenge selection as `ANSWER`. It must be one of the challenge types in the `AvailableChallenges` response parameter. Add the parameters of the selected challenge, for example `USERNAME` and `SMS_OTP`.<br>- `SMS_MFA`: Respond with the code that your user pool delivered in an SMS message, as `SMS_MFA_CODE`<br>- `EMAIL_MFA`: Respond with the code that your user pool delivered in an email message, as `EMAIL_MFA_CODE`<br>- `EMAIL_OTP`: Respond with the code that your user pool delivered in an email message, as `EMAIL_OTP_CODE` .<br>- `SMS_OTP`: Respond with the code that your user pool delivered in an SMS message, as `SMS_OTP_CODE`.<br>- `PASSWORD_VERIFIER`: Respond with the second stage of SRP secrets as `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP`.<br>- `CUSTOM_CHALLENGE`: This is returned if your custom authentication flow determines that the user should pass another challenge before tokens are issued. The parameters of the challenge are determined by your Lambda function and issued in the `ChallengeParameters` of a challenge response.<br>- `DEVICE_SRP_AUTH`: Respond with the initial parameters of device SRP authentication. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `DEVICE_PASSWORD_VERIFIER`: Respond with `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP` after client-side SRP calculations. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `NEW_PASSWORD_REQUIRED`: For users who are required to change their passwords after successful first login. Respond to this challenge with `NEW_PASSWORD` and any required attributes that Amazon Cognito returned in the `requiredAttributes` parameter. You can also set values for attributes that aren't required by your user pool and that your app client can write.<br>Amazon Cognito only returns this challenge for users who have temporary passwords. When you create passwordless users, you must provide values for all required attributes.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>- `MFA_SETUP`: For users who are required to setup an MFA factor before they can sign in. The MFA types activated for the user pool will be listed in the challenge parameters `MFAS_CAN_SETUP` value.<br>To set up time-based one-time password (TOTP) MFA, use the session returned in this challenge from `InitiateAuth` or `AdminInitiateAuth` as an input to `AssociateSoftwareToken`. Then, use the session returned by `VerifySoftwareToken` as an input to `RespondToAuthChallenge` or `AdminRespondToAuthChallenge` with challenge name `MFA_SETUP` to complete sign-in.<br>To set up SMS or email MFA, collect a `phone_number` or `email` attribute for the user. Then restart the authentication flow with an `InitiateAuth` or `AdminInitiateAuth` request. |
| `Session` | string | no | length 20..4096; sensitive | The session identifier that maintains the state of authentication requests and challenge responses. If an `AdminInitiateAuth` or `AdminRespondToAuthChallenge` API request results in a determination that your application must pass another challenge, Amazon Cognito returns a session with other challenge parameters. Send this session identifier, unmodified, to the next `AdminRespondToAuthChallenge` request. |
| `ChallengeResponses` | map<string, string> | no | sensitive | The responses to the challenge that you received in the previous request. Each challenge has its own required response parameters. The following examples are partial JSON request bodies that highlight challenge-response parameters.<br>Important:<br>You must provide a SECRET_HASH parameter in all challenge responses to an app client that has a client secret. Include a `DEVICE_KEY` for device authentication.<br>SELECT_CHALLENGE<br>`"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "USERNAME": "[username]", "ANSWER": "[Challenge name]"}`<br>Available challenges are `PASSWORD`, `PASSWORD_SRP`, `EMAIL_OTP`, `SMS_OTP`, and `WEB_AUTHN`.<br>Complete authentication in the `SELECT_CHALLENGE` response for `PASSWORD`, `PASSWORD_SRP`, and `WEB_AUTHN`:<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "WEB_AUTHN", "USERNAME": "[username]", "CREDENTIAL": "[AuthenticationResponseJSON]"}`<br>See [AuthenticationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-authenticationresponsejson).<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "PASSWORD", "USERNAME": "[username]", "PASSWORD": "[password]"}`<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "PASSWORD_SRP", "USERNAME": "[username]", "SRP_A": "[SRP_A]"}`<br>For `SMS_OTP` and `EMAIL_OTP`, respond with the username and answer. Your user pool will send a code for the user to submit in the next challenge response.<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "SMS_OTP", "USERNAME": "[username]"}`<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "EMAIL_OTP", "USERNAME": "[username]"}`<br>WEB_AUTHN<br>`"ChallengeName": "WEB_AUTHN", "ChallengeResponses": { "USERNAME": "[username]", "CREDENTIAL": "[AuthenticationResponseJSON]"}`<br>See [AuthenticationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-authenticationresponsejson).<br>PASSWORD<br>`"ChallengeName": "PASSWORD", "ChallengeResponses": { "USERNAME": "[username]", "PASSWORD": "[password]"}`<br>PASSWORD_SRP<br>`"ChallengeName": "PASSWORD_SRP", "ChallengeResponses": { "USERNAME": "[username]", "SRP_A": "[SRP_A]"}`<br>SMS_OTP<br>`"ChallengeName": "SMS_OTP", "ChallengeResponses": {"SMS_OTP_CODE": "[code]", "USERNAME": "[username]"}`<br>EMAIL_OTP<br>`"ChallengeName": "EMAIL_OTP", "ChallengeResponses": {"EMAIL_OTP_CODE": "[code]", "USERNAME": "[username]"}`<br>SMS_MFA<br>`"ChallengeName": "SMS_MFA", "ChallengeResponses": {"SMS_MFA_CODE": "[code]", "USERNAME": "[username]"}`<br>PASSWORD_VERIFIER<br>This challenge response is part of the SRP flow. Amazon Cognito requires that your application respond to this challenge within a few seconds. When the response time exceeds this period, your user pool returns a `NotAuthorizedException` error.<br>`"ChallengeName": "PASSWORD_VERIFIER", "ChallengeResponses": {"PASSWORD_CLAIM_SIGNATURE": "[claim_signature]", "PASSWORD_CLAIM_SECRET_BLOCK": "[secret_block]", "TIMESTAMP": [timestamp], "USERNAME": "[username]"}`<br>CUSTOM_CHALLENGE<br>`"ChallengeName": "CUSTOM_CHALLENGE", "ChallengeResponses": {"USERNAME": "[username]", "ANSWER": "[challenge_answer]"}`<br>NEW_PASSWORD_REQUIRED<br>`"ChallengeName": "NEW_PASSWORD_REQUIRED", "ChallengeResponses": {"NEW_PASSWORD": "[new_password]", "USERNAME": "[username]"}`<br>To set any required attributes that `InitiateAuth` returned in an `requiredAttributes` parameter, add `"userAttributes.[attribute_name]": "[attribute_value]"`. This parameter can also set values for writable attributes that aren't required by your user pool.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>SOFTWARE_TOKEN_MFA<br>`"ChallengeName": "SOFTWARE_TOKEN_MFA", "ChallengeResponses": {"USERNAME": "[username]", "SOFTWARE_TOKEN_MFA_CODE": [authenticator_code]}`<br>DEVICE_SRP_AUTH<br>`"ChallengeName": "DEVICE_SRP_AUTH", "ChallengeResponses": {"USERNAME": "[username]", "DEVICE_KEY": "[device_key]", "SRP_A": "[srp_a]"}`<br>DEVICE_PASSWORD_VERIFIER<br>`"ChallengeName": "DEVICE_PASSWORD_VERIFIER", "ChallengeResponses": {"DEVICE_KEY": "[device_key]", "PASSWORD_CLAIM_SIGNATURE": "[claim_signature]", "PASSWORD_CLAIM_SECRET_BLOCK": "[secret_block]", "TIMESTAMP": [timestamp], "USERNAME": "[username]"}`<br>MFA_SETUP<br>`"ChallengeName": "MFA_SETUP", "ChallengeResponses": {"USERNAME": "[username]"}, "SESSION": "[Session ID from VerifySoftwareToken]"`<br>SELECT_MFA_TYPE<br>`"ChallengeName": "SELECT_MFA_TYPE", "ChallengeResponses": {"USERNAME": "[username]", "ANSWER": "[SMS_MFA\|EMAIL_MFA\|SOFTWARE_TOKEN_MFA]"}`<br>For more information about `SECRET_HASH`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). For information about `DEVICE_KEY`, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`RespondToAuthChallengeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChallengeName` | [ChallengeNameType](shapes-1.md#challengenametype) |  | The name of the next challenge that you must respond to.<br>Possible challenges include the following:<br>Note:<br>All of the following challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH` in the parameters. Include a `DEVICE_KEY` for device authentication.<br>- `WEB_AUTHN`: Respond to the challenge with the results of a successful authentication with a WebAuthn authenticator, or passkey, as `CREDENTIAL`. Examples of WebAuthn authenticators include biometric devices and security keys.<br>- `PASSWORD`: Respond with the user's password as `PASSWORD`.<br>- `PASSWORD_SRP`: Respond with the initial SRP secret as `SRP_A`.<br>- `SELECT_CHALLENGE`: Respond with a challenge selection as `ANSWER`. It must be one of the challenge types in the `AvailableChallenges` response parameter. Add the parameters of the selected challenge, for example `USERNAME` and `SMS_OTP`.<br>- `SMS_MFA`: Respond with the code that your user pool delivered in an SMS message, as `SMS_MFA_CODE`<br>- `EMAIL_MFA`: Respond with the code that your user pool delivered in an email message, as `EMAIL_MFA_CODE`<br>- `EMAIL_OTP`: Respond with the code that your user pool delivered in an email message, as `EMAIL_OTP_CODE` .<br>- `SMS_OTP`: Respond with the code that your user pool delivered in an SMS message, as `SMS_OTP_CODE`.<br>- `PASSWORD_VERIFIER`: Respond with the second stage of SRP secrets as `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP`.<br>- `CUSTOM_CHALLENGE`: This is returned if your custom authentication flow determines that the user should pass another challenge before tokens are issued. The parameters of the challenge are determined by your Lambda function and issued in the `ChallengeParameters` of a challenge response.<br>- `DEVICE_SRP_AUTH`: Respond with the initial parameters of device SRP authentication. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `DEVICE_PASSWORD_VERIFIER`: Respond with `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP` after client-side SRP calculations. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `NEW_PASSWORD_REQUIRED`: For users who are required to change their passwords after successful first login. Respond to this challenge with `NEW_PASSWORD` and any required attributes that Amazon Cognito returned in the `requiredAttributes` parameter. You can also set values for attributes that aren't required by your user pool and that your app client can write.<br>Amazon Cognito only returns this challenge for users who have temporary passwords. When you create passwordless users, you must provide values for all required attributes.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>- `MFA_SETUP`: For users who are required to setup an MFA factor before they can sign in. The MFA types activated for the user pool will be listed in the challenge parameters `MFAS_CAN_SETUP` value.<br>To set up time-based one-time password (TOTP) MFA, use the session returned in this challenge from `InitiateAuth` or `AdminInitiateAuth` as an input to `AssociateSoftwareToken`. Then, use the session returned by `VerifySoftwareToken` as an input to `RespondToAuthChallenge` or `AdminRespondToAuthChallenge` with challenge name `MFA_SETUP` to complete sign-in.<br>To set up SMS or email MFA, collect a `phone_number` or `email` attribute for the user. Then restart the authentication flow with an `InitiateAuth` or `AdminInitiateAuth` request. |
| `Session` | string | length 20..4096; sensitive | The session identifier that maintains the state of authentication requests and challenge responses. If an `InitiateAuth` or `RespondToAuthChallenge` API request results in a determination that your application must pass another challenge, Amazon Cognito returns a session with other challenge parameters. Send this session identifier, unmodified, to the next `RespondToAuthChallenge` request. |
| `ChallengeParameters` | map<string, string> |  | The parameters that define your response to the next challenge. |
| `AuthenticationResult` | [AuthenticationResultType](shapes-1.md#authenticationresulttype) |  | The outcome of a successful authentication process. After your application has passed all challenges, Amazon Cognito returns an `AuthenticationResult` with the JSON web tokens (JWTs) that indicate successful sign-in. |
| `AvailableChallenges` | list<[ChallengeNameType](shapes-1.md#challengenametype)> |  | This response parameter lists the available authentication challenges that users can select from in [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice). For example, they might be able to choose between passkey authentication, a one-time password from an SMS message, and a traditional password. |

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`ExpiredCodeException`](shapes-1.md#expiredcodeexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`MFAMethodNotFoundException`](shapes-1.md#mfamethodnotfoundexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordHistoryPolicyViolationException`](shapes-1.md#passwordhistorypolicyviolationexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`SoftwareTokenMFANotFoundException`](shapes-2.md#softwaretokenmfanotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `RevokeToken`

- Revokes all of the access tokens generated by, and at the same time as, the specified refresh token. After a token is revoked, you can't use the revoked token to access Amazon Cognito user APIs, or to authorize access to your resource server.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.RevokeToken`
- CLI: `aws cognito-idp revoke-token`
- boto3: `revoke_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:RevokeToken`

Request (`RevokeTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Token` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | The refresh token that you want to revoke. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where the token that you want to revoke was issued. |
| `ClientSecret` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | The client secret of the requested app client, if the client has a secret. |
| `RevokeAssociatedSessions` | [RevokeAssociatedSessionsType](shapes-2.md#revokeassociatedsessionstype) | no |  | Specifies whether to also revoke the SSO session that is linked to the token session being revoked. `NONE`, the default, revokes only the token session that is associated with the refresh token. `LINKED` also revokes the parent SSO session that the token session came through; the other token sessions that came through that SSO session aren't revoked. `LINKED` has no effect when session tracking is disabled or when the token session has no parent SSO session. |

Response (`RevokeTokenResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception), [`UnsupportedTokenTypeException`](shapes-2.md#unsupportedtokentypeexception)

### `RevokeUserSession`

- Revokes a specific session for the currently signed-in user. Amazon Cognito authorizes this operation with the user's access token, revokes all refresh and access tokens that are associated with the session, and deletes the session record. You can't revoke the session that the calling access token belongs to.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.RevokeUserSession`
- CLI: `aws cognito-idp revoke-user-session`
- boto3: `revoke_user_session` (client `cognito-idp`)
- IAM actions: `cognito-idp:RevokeUserSession`

Request (`RevokeUserSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the user. Amazon Cognito uses this token to authorize the request and to identify the user. |
| `SessionId` | string | yes | length 28..28; pattern `^(tkn\|sso)[a-z0-9]{25}$` | The ID of the session to revoke. This is a 28-character string of lowercase letters and digits, prefixed with `tkn` for a token session or `sso` for an SSO session. This value can't identify the caller's own current session. |
| `RevokeAssociatedSessions` | [RevokeAssociatedSessionsType](shapes-2.md#revokeassociatedsessionstype) | no |  | Specifies whether to also revoke the sessions that are linked to the targeted session. `NONE`, the default, revokes only the targeted session. `LINKED` also revokes the directly linked session or sessions, interpreted relative to the type of the targeted session: revoking a token session also revokes the parent SSO session it came through, and revoking an SSO session also revokes the token sessions that came through it. The set of linked sessions is eventually consistent, so associated sessions are typically revoked within a few seconds. |

Response (`RevokeUserSessionResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

Example from the model (`smithy.api#examples` of `RevokeUserSession`, lines 19453-19462 of the model file, verbatim): Example revoke one of a user's own sessions

```json
          {
            "title": "Example revoke one of a user's own sessions",
            "documentation": "The following example revokes a single token session that belongs to the user who owns the provided access token, such as signing out a lost or stolen device. Only the targeted session is revoked.",
            "input": {
              "AccessToken": "eyJra456defEXAMPLE",
              "SessionId": "tknm5k9p2q7r4s8t1v6w3x0y5z2b",
              "RevokeAssociatedSessions": "NONE"
            },
            "output": {}
          }
```

### `SetLogDeliveryConfiguration`

- Sets up or modifies the logging configuration of a user pool. User pools can export user notification logs and, when threat protection is active, user-activity logs. For more information, see [Exporting user pool logs](https://docs.aws.amazon.com/cognito/latest/developerguide/exporting-quotas-and-usage.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetLogDeliveryConfiguration`
- CLI: `aws cognito-idp set-log-delivery-configuration`
- boto3: `set_log_delivery_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetLogDeliveryConfiguration`

Request (`SetLogDeliveryConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to configure logging. |
| `LogConfigurations` | list<[LogConfigurationType](shapes-1.md#logconfigurationtype)> | yes | length 0..2 | A collection of the logging configurations for a user pool. |

Response (`SetLogDeliveryConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LogDeliveryConfiguration` | [LogDeliveryConfigurationType](shapes-1.md#logdeliveryconfigurationtype) |  | The logging configuration that you applied to the requested user pool. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SetRiskConfiguration`

- Configures threat protection for a user pool or app client. Sets configuration for the following.<br>- Responses to risks with adaptive authentication<br>- Responses to vulnerable passwords with compromised-credentials detection<br>- Notifications to users who have had risky activity detected<br>- IP-address denylist and allowlist<br>To set the risk configuration for the user pool to defaults, send this request with only the `UserPoolId` parameter. To reset the threat protection settings of an app client to be inherited from the user pool, send `UserPoolId` and `ClientId` parameters only. To change threat protection to audit-only or off, update the value of `UserPoolAddOns` in an `UpdateUserPool` request. To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html).<br>In secondary regions for user pools with multi-region replication, only the `SourceARN` and `From` attributes of `NotifyConfiguration` can be modified to configure region-specific SES integration. All other risk configuration settings must match the existing values to maintain consistency across replicas.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetRiskConfiguration`
- CLI: `aws cognito-idp set-risk-configuration`
- boto3: `set_risk_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetRiskConfiguration`

Request (`SetRiskConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to set a risk configuration. If you include `UserPoolId` in your request, don't include `ClientId`. When the client ID is null, the same risk configuration is applied to all the clients in the userPool. When you include both `ClientId` and `UserPoolId`, Amazon Cognito maps the configuration to the app client only. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where you want to set a risk configuration. If `ClientId` is null, then the risk configuration is mapped to `UserPoolId`. When the client ID is null, the same risk configuration is applied to all the clients in the userPool.<br>When you include a `ClientId` parameter, Amazon Cognito maps the configuration to the app client. When you include both `ClientId` and `UserPoolId`, Amazon Cognito maps the configuration to the app client only. |
| `CompromisedCredentialsRiskConfiguration` | [CompromisedCredentialsRiskConfigurationType](shapes-1.md#compromisedcredentialsriskconfigurationtype) | no |  | The configuration of automated reactions to detected compromised credentials. Includes settings for blocking future sign-in requests and for the types of password-submission events you want to monitor. |
| `AccountTakeoverRiskConfiguration` | [AccountTakeoverRiskConfigurationType](shapes-1.md#accounttakeoverriskconfigurationtype) | no |  | The settings for automated responses and notification templates for adaptive authentication with threat protection. |
| `RiskExceptionConfiguration` | [RiskExceptionConfigurationType](shapes-2.md#riskexceptionconfigurationtype) | no |  | A set of IP-address overrides to threat protection. You can set up IP-address always-block and always-allow lists. |

Response (`SetRiskConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RiskConfiguration` | [RiskConfigurationType](shapes-2.md#riskconfigurationtype) |  | The API response that contains the risk configuration that you set and the timestamp of the most recent change. |

Errors: [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserPoolAddOnNotEnabledException`](shapes-2.md#userpooladdonnotenabledexception)

### `SetUICustomization`

- Configures UI branding settings for domains with the hosted UI (classic) branding version. Your user pool must have a domain. Configure a domain with .<br>Set the default configuration for all clients with a `ClientId` of `ALL`. When the `ClientId` value is an app client ID, the settings you pass in this request apply to that app client and override the default `ALL` configuration.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetUICustomization`
- CLI: `aws cognito-idp set-ui-customization`
- boto3: `set_ui_customization` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetUICustomization`

Request (`SetUICustomizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to apply branding to the classic hosted UI. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to customize. To apply a default style to all app clients not configured with client-level branding, set this parameter value to `ALL`. |
| `CSS` | string | no | length 0..131072 | A plaintext CSS file that contains the custom fields that you want to apply to your user pool or app client. To download a template, go to the Amazon Cognito console. Navigate to your user pool App clients tab, select Login pages, edit Hosted UI (classic) style, and select the link to `CSS template.css`. |
| `ImageFile` | blob | no | length 0..131072 | The image that you want to set as your login in the classic hosted UI, as a Base64-formatted binary object. |

Response (`SetUICustomizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UICustomization` | [UICustomizationType](shapes-2.md#uicustomizationtype) |  | Information about the hosted UI branding that you applied. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SetUserMFAPreference`

- Set the user's multi-factor authentication (MFA) method preference, including which MFA factors are activated and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to authenticate a user if multiple factors are activated. If multiple options are activated and no preference is set, a challenge to choose an MFA option will be returned during sign-in. If an MFA type is activated for a user, the user will be prompted for MFA during all sign-in attempts unless device tracking is turned on and the device has been trusted. If you want MFA to be applied selectively based on the assessed risk level of sign-in attempts, deactivate MFA for users and turn on Adaptive Authentication for the user pool.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetUserMFAPreference`
- CLI: `aws cognito-idp set-user-mfa-preference`
- boto3: `set_user_mfa_preference` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetUserMFAPreference`

Request (`SetUserMFAPreferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMSMfaSettings` | [SMSMfaSettingsType](shapes-2.md#smsmfasettingstype) | no |  | User preferences for SMS message MFA. Activates or deactivates SMS MFA and sets it as the preferred MFA method when multiple methods are available. |
| `SoftwareTokenMfaSettings` | [SoftwareTokenMfaSettingsType](shapes-2.md#softwaretokenmfasettingstype) | no |  | User preferences for time-based one-time password (TOTP) MFA. Activates or deactivates TOTP MFA and sets it as the preferred MFA method when multiple methods are available. Users must register a TOTP authenticator before they set this as their preferred MFA method. |
| `EmailMfaSettings` | [EmailMfaSettingsType](shapes-1.md#emailmfasettingstype) | no |  | User preferences for email message MFA. Activates or deactivates email MFA and sets it as the preferred MFA method when multiple methods are available. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `WebAuthnMfaSettings` | [WebAuthnMfaSettingsType](shapes-2.md#webauthnmfasettingstype) | no |  | User preferences for passkey MFA. Activates or deactivates passkey MFA for the user. When activated, passkey authentication requires user verification, and passkey sign-in is available when MFA is required. To activate this setting, the `FactorConfiguration` of your user pool `WebAuthnConfiguration` must be `MULTI_FACTOR_WITH_USER_VERIFICATION`. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`SetUserMFAPreferenceResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `SetUserPoolClientSessionConfiguration`

- Sets the session configuration for a user pool app client. The configurable client-level setting is the maximum validity period for silent reuse of an SSO session. This operation performs a full replacement of the client-level session configuration; every request parameter is required, and session tracking must be enabled for the user pool. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a `FeatureUnavailableInTierException`.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetUserPoolClientSessionConfiguration`
- CLI: `aws cognito-idp set-user-pool-client-session-configuration`
- boto3: `set_user_pool_client_session_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetUserPoolClientSessionConfiguration`

Request (`SetUserPoolClientSessionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to configure. |
| `SSOSession` | [ClientSSOSessionConfigType](shapes-1.md#clientssosessionconfigtype) | yes |  | The SSO session settings for the app client. |

Response (`SetUserPoolClientSessionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolId` | string | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that the session configuration was applied to. |
| `SSOSession` | [ClientSSOSessionConfigType](shapes-1.md#clientssosessionconfigtype) |  | The SSO session settings that were applied to the app client. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `SetUserPoolClientSessionConfiguration`, lines 20419-20436 of the model file, verbatim): Example set the SSO session validity for an app client

```json
          {
            "title": "Example set the SSO session validity for an app client",
            "documentation": "The following example configures an app client to silently reuse an SSO session for up to 43200 minutes (30 days) since the last authentication before requiring the user to sign in again.",
            "input": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "ClientId": "1example23456789",
              "SSOSession": {
                "MaxValidityMinutes": 43200
              }
            },
            "output": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "ClientId": "1example23456789",
              "SSOSession": {
                "MaxValidityMinutes": 43200
              }
            }
          }
```

### `SetUserPoolMfaConfig`

- Sets user pool multi-factor authentication (MFA) and passkey configuration. For more information about user pool MFA, see [Adding MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html). For more information about WebAuthn passkeys see [Authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passkey).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetUserPoolMfaConfig`
- CLI: `aws cognito-idp set-user-pool-mfa-config`
- boto3: `set_user_pool_mfa_config` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetUserPoolMfaConfig`, `iam:PassRole`

Request (`SetUserPoolMfaConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The user pool ID. |
| `SmsMfaConfiguration` | [SmsMfaConfigType](shapes-2.md#smsmfaconfigtype) | no |  | Configures user pool SMS messages for MFA. Sets the message template and the SMS message sending configuration for Amazon SNS. |
| `SoftwareTokenMfaConfiguration` | [SoftwareTokenMfaConfigType](shapes-2.md#softwaretokenmfaconfigtype) | no |  | Configures a user pool for time-based one-time password (TOTP) MFA. Enables or disables TOTP. |
| `EmailMfaConfiguration` | [EmailMfaConfigType](shapes-1.md#emailmfaconfigtype) | no |  | Sets configuration for user pool email message MFA and sign-in with one-time passwords (OTPs). Includes the subject and body of the email message template for sign-in and MFA messages. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `MfaConfiguration` | [UserPoolMfaType](shapes-2.md#userpoolmfatype) | no |  | Sets multi-factor authentication (MFA) to be on, off, or optional. When `ON`, all users must set up MFA before they can sign in. When `OPTIONAL`, your application must make a client-side determination of whether a user wants to register an MFA device. For user pools with adaptive authentication with threat protection, choose `OPTIONAL`.<br>When `MfaConfiguration` is `OPTIONAL`, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA factor. |
| `WebAuthnConfiguration` | [WebAuthnConfigurationType](shapes-2.md#webauthnconfigurationtype) | no |  | The configuration of your user pool for passkey, or WebAuthn, authentication and registration. Includes relying-party configuration, user-verification requirements, and whether passkeys can satisfy MFA requirements. |

Response (`SetUserPoolMfaConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SmsMfaConfiguration` | [SmsMfaConfigType](shapes-2.md#smsmfaconfigtype) |  | Shows user pool SMS message configuration for MFA and sign-in with SMS-message OTPs. Includes the message template and the SMS message sending configuration for Amazon SNS. |
| `SoftwareTokenMfaConfiguration` | [SoftwareTokenMfaConfigType](shapes-2.md#softwaretokenmfaconfigtype) |  | Shows user pool configuration for time-based one-time password (TOTP) MFA. Includes TOTP enabled or disabled state. |
| `EmailMfaConfiguration` | [EmailMfaConfigType](shapes-1.md#emailmfaconfigtype) |  | Shows configuration for user pool email message MFA and sign-in with one-time passwords (OTPs). Includes the subject and body of the email message template for sign-in and MFA messages. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `MfaConfiguration` | [UserPoolMfaType](shapes-2.md#userpoolmfatype) |  | Displays multi-factor authentication (MFA) as on, off, or optional. When `ON`, all users must set up MFA before they can sign in. When `OPTIONAL`, your application must make a client-side determination of whether a user wants to register an MFA device. For user pools with adaptive authentication with threat protection, choose `OPTIONAL`.<br>When `MfaConfiguration` is `OPTIONAL`, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA factor. |
| `WebAuthnConfiguration` | [WebAuthnConfigurationType](shapes-2.md#webauthnconfigurationtype) |  | The configuration of your user pool for passkey, or WebAuthn, sign-in with authenticators such as biometric and security-key devices. Includes relying-party configuration and settings for user-verification requirements. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SetUserPoolSessionConfiguration`

- Enables or disables session tracking for a user pool, and sets the pool-wide maximum number of active token sessions that each user can have. This operation performs a full replacement of the pool-level session configuration; every request parameter is required. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a `FeatureUnavailableInTierException`.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetUserPoolSessionConfiguration`
- CLI: `aws cognito-idp set-user-pool-session-configuration`
- boto3: `set_user_pool_session_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetUserPoolSessionConfiguration`

Request (`SetUserPoolSessionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to configure session tracking. |
| `UserSessionTracking` | [UserSessionTrackingType](shapes-2.md#usersessiontrackingtype) | yes |  | Specifies whether Amazon Cognito tracks sessions for users in the user pool. Set this value to `ENABLED` to turn on server-side session tracking, or `DISABLED` to turn it off. When you set this value to `DISABLED` while the user pool remains active, existing client-level session configurations are retained but dormant, and are reactivated when you enable tracking again. |
| `TokenSession` | [UserPoolTokenSessionConfigType](shapes-2.md#userpooltokensessionconfigtype) | yes |  | The pool-wide token session settings to apply. |

Response (`SetUserPoolSessionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolId` | string | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that the session configuration was applied to. |
| `UserSessionTracking` | [UserSessionTrackingType](shapes-2.md#usersessiontrackingtype) |  | The session tracking setting that was applied to the user pool. |
| `TokenSession` | [UserPoolTokenSessionConfigType](shapes-2.md#userpooltokensessionconfigtype) |  | The pool-wide token session settings that were applied. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `SetUserPoolSessionConfiguration`, lines 20659-20676 of the model file, verbatim): Example enable session tracking for a user pool

```json
          {
            "title": "Example enable session tracking for a user pool",
            "documentation": "The following example enables server-side session tracking for a user pool and sets the pool-wide maximum to 20 concurrent token sessions per user.",
            "input": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "UserSessionTracking": "ENABLED",
              "TokenSession": {
                "MaxPerUser": 20
              }
            },
            "output": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "UserSessionTracking": "ENABLED",
              "TokenSession": {
                "MaxPerUser": 20
              }
            }
          }
```

### `SetUserSettings`

- This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token or email MFA.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SetUserSettings`
- CLI: `aws cognito-idp set-user-settings`
- boto3: `set_user_settings` (client `cognito-idp`)
- IAM actions: `cognito-idp:SetUserSettings`

Request (`SetUserSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `MFAOptions` | list<[MFAOptionType](shapes-1.md#mfaoptiontype)> | yes |  | You can use this parameter only to set an SMS configuration that uses SMS for delivery. |

Response (`SetUserSettingsResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `SignUp`

- Registers a user with an app client and requests a user name, password, and user attributes in the user pool.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>You might receive a `LimitExceeded` exception in response to this request if you have exceeded a rate quota for email or SMS messages, and if your user pool automatically verifies email addresses or phone numbers. When you get this exception in the response, the user is successfully created and is in an `UNCONFIRMED` state.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.SignUp`
- CLI: `aws cognito-idp sign-up`
- boto3: `sign_up` (client `cognito-idp`)
- IAM actions: `cognito-idp:SignUp`

Request (`SignUpRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where the user wants to sign up. |
| `SecretHash` | string | no | length 1..128; pattern `^[\w+=/]+$`; sensitive | A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and username plus the client ID in the message. For more information about `SecretHash`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The username of the user that you want to sign up. The value of this parameter is typically a username, but can be any alias attribute in your user pool. |
| `Password` | string | no | length 0..256; pattern `^[\S]+$`; sensitive | The user's proposed password. The password must comply with the [password requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users-passwords.html) of your user pool.<br>Users can sign up without a password when your user pool supports passwordless sign-in with email or SMS OTPs. To create a user with no password, omit this parameter or submit a blank value. You can only create a passwordless user when passwordless sign-in is available. |
| `UserAttributes` | list<[AttributeType](shapes-1.md#attributetype)> | no |  | An array of name-value pairs representing user attributes.<br>For custom attributes, include a `custom:` prefix in the attribute name, for example `custom:department`. |
| `ValidationData` | list<[AttributeType](shapes-1.md#attributetype)> | no |  | Temporary user attributes that contribute to the outcomes of your pre sign-up Lambda trigger. This set of key-value pairs are for custom validation of information that you collect from your users but don't need to retain.<br>Your Lambda function can analyze this additional data and act on it. Your function can automatically confirm and verify select users or perform external API operations like logging user attributes and validation data to Amazon CloudWatch Logs.<br>For more information about the pre sign-up Lambda trigger, see [Pre sign-up Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-sign-up.html). |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`SignUpResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserConfirmed` | boolean | model default `false` | Indicates whether the user was automatically confirmed. You can auto-confirm users with a [pre sign-up Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-sign-up.html). |
| `CodeDeliveryDetails` | [CodeDeliveryDetailsType](shapes-1.md#codedeliverydetailstype) |  | In user pools that automatically verify and confirm new users, Amazon Cognito sends users a message with a code or link that confirms ownership of the phone number or email address that they entered. The `CodeDeliveryDetails` object is information about the delivery destination for that link or code. |
| `UserSub` | string | length 0..131072 | The unique identifier of the new user, for example `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Session` | string | length 20..4096; sensitive | A session Id that you can pass to `ConfirmSignUp` when you want to immediately sign in your user with the `USER_AUTH` flow after they complete sign-up. |

Errors: [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UsernameExistsException`](shapes-2.md#usernameexistsexception)

### `StartPointInTimeRecovery`

- Applies a point-in-time recovery to a user pool. Before you start a recovery, review the recovery preview in the response to a request. You can start a recovery when its status is `PREVIEW_GENERATED`.<br>When you start a recovery, Amazon Cognito sets its status to `RESTORING` and restores user data in the user pool to its state at the recovery point. Write operations in the user pool remain paused until the recovery is complete. Sign-in and read operations continue to work. When the status of the recovery changes to `RESTORE_COMPLETED`, Amazon Cognito resumes write operations.<br>You can't cancel a recovery after you start it.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.StartPointInTimeRecovery`
- CLI: `aws cognito-idp start-point-in-time-recovery`
- boto3: `start_point_in_time_recovery` (client `cognito-idp`)
- IAM actions: `cognito-idp:StartPointInTimeRecovery`

Request (`StartPointInTimeRecoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the recovery that you want to start. |
| `RestoreId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}$` | The ID of the recovery that you want to start. Amazon Cognito returns this ID in the response to an `InitiatePointInTimeRecovery` request. |

Response (`StartPointInTimeRecoveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Restoration` | [RestorationType](shapes-2.md#restorationtype) |  | The details of the recovery that you started, including its status. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `SetUserSettings` says "This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token or email MFA.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/cognito-idp/2016-04-18/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `InitiatePointInTimeRecovery` says "use operations like and ."; the Amazon Cognito user pools API Reference (InitiatePointInTimeRecovery) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiatePointInTimeRecovery.html, retrieved 2026-12-26) states "To delete or update individual users, use operations like AdminDeleteUser and AdminUpdateUserAttributes."; the model text drops the operation names there; the API Reference page of this operation names `AdminDeleteUser` and `AdminUpdateUserAttributes`. The table keeps the model text.
- Source inconsistency: the model documentation of `SetUICustomization` says "Configure a domain with ."; the Amazon Cognito user pools API Reference (SetUICustomization) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetUICustomization.html, retrieved 2026-12-26) states "Configure a domain with CreateUserPoolDomain."; the model text drops the operation name there; the API Reference page of this operation names `CreateUserPoolDomain`. The table keeps the model text.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
